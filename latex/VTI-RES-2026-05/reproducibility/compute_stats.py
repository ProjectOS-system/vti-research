#!/usr/bin/env python3
"""
Deterministic statistical engine for VTI-RES-2026-05 Batteries B1-B6.
100% Python 3 stdlib (zero external packages):
- Exact Clopper-Pearson 95% CI via regularized incomplete beta bisection
- Wilson 95% score CI
- Exact Fisher two-sided test (hypergeometric) & exact McNemar/binomial test
- Holm-Bonferroni step-down multiplicity correction
- Paired bootstrap CI for speedup ratios
- Cohen's kappa for cross-implementation parity (B6)
"""

import json
import math
import random
import sys


def _betacf(a: float, b: float, x: float) -> float:
    max_iter = 200
    eps = 3.0e-12
    fpmin = 1.0e-30
    qab = a + b
    qap = a + 1.0
    qam = a - 1.0
    c = 1.0
    d = 1.0 - qab * x / qap
    if abs(d) < fpmin:
        d = fpmin
    d = 1.0 / d
    h = d
    for m in range(1, max_iter + 1):
        m2 = 2 * m
        aa = m * (b - m) * x / ((qam + m2) * (a + m2))
        d = 1.0 + aa * d
        if abs(d) < fpmin:
            d = fpmin
        c = 1.0 + aa / c
        if abs(c) < fpmin:
            c = fpmin
        d = 1.0 / d
        h *= d * c
        aa = -(a + m) * (qab + m) * x / ((a + m2) * (qap + m2))
        d = 1.0 + aa * d
        if abs(d) < fpmin:
            d = fpmin
        c = 1.0 + aa / c
        if abs(c) < fpmin:
            c = fpmin
        d = 1.0 / d
        delta = d * c
        h *= delta
        if abs(delta - 1.0) < eps:
            break
    return h


def reg_inc_beta(x: float, a: float, b: float) -> float:
    if x <= 0.0:
        return 0.0
    if x >= 1.0:
        return 1.0
    bt = math.exp(
        math.lgamma(a + b)
        - math.lgamma(a)
        - math.lgamma(b)
        + a * math.log(x)
        + b * math.log(1.0 - x)
    )
    if x < (a + 1.0) / (a + b + 2.0):
        return bt * _betacf(a, b, x) / a
    return 1.0 - bt * _betacf(b, a, 1.0 - x) / b


def beta_ppf(q: float, a: float, b: float) -> float:
    if q <= 0.0:
        return 0.0
    if q >= 1.0:
        return 1.0
    lo, hi = 0.0, 1.0
    for _ in range(80):
        mid = 0.5 * (lo + hi)
        if reg_inc_beta(mid, a, b) < q:
            lo = mid
        else:
            hi = mid
    return 0.5 * (lo + hi)


def clopper_pearson_ci(k: int, n: int, alpha: float = 0.05) -> dict:
    if n <= 0:
        return {"k": k, "n": n, "p_hat": 0.0, "lower": 0.0, "upper": 1.0}
    lo = 0.0 if k == 0 else beta_ppf(alpha / 2.0, float(k), float(n - k + 1))
    hi = 1.0 if k == n else beta_ppf(1.0 - alpha / 2.0, float(k + 1), float(n - k))
    return {
        "k": int(k),
        "n": int(n),
        "p_hat": round(k / n, 8),
        "lower": round(lo, 8),
        "upper": round(hi, 8),
    }


def wilson_ci(k: int, n: int, z: float = 1.959963984540054) -> dict:
    if n <= 0:
        return {"k": k, "n": n, "p_hat": 0.0, "lower": 0.0, "upper": 1.0}
    p = k / n
    z2 = z * z
    denom = 1.0 + z2 / n
    center = (p + z2 / (2.0 * n)) / denom
    half = (z * math.sqrt((p * (1.0 - p) + z2 / (4.0 * n)) / n)) / denom
    return {
        "k": int(k),
        "n": int(n),
        "p_hat": round(p, 8),
        "lower": round(max(0.0, center - half), 8),
        "upper": round(min(1.0, center + half), 8),
    }


def fisher_exact_two_sided(a: int, b: int, c: int, d: int) -> float:
    """Exact two-sided Fisher test using arbitrary-precision integer combinatorics (zero float tolerance)."""
    from fractions import Fraction
    n = a + b + c + d
    if n == 0:
        return 1.0
    row1 = a + b
    row2 = c + d
    col1 = a + c
    denom = math.comb(n, col1)
    num_obs = math.comb(row1, a) * math.comb(row2, c)
    lo = max(0, row1 + col1 - n)
    hi = min(row1, col1)
    tail_num = 0
    for x in range(lo, hi + 1):
        num_x = math.comb(row1, x) * math.comb(row2, col1 - x)
        if num_x <= num_obs:
            tail_num += num_x
    return float(min(Fraction(1, 1), Fraction(tail_num, denom)))


def mcnemar_exact_two_sided(b: int, c: int) -> float:
    """Exact two-sided McNemar test on discordant pairs (b, c) using exact integer combinatorics."""
    from fractions import Fraction
    n_disc = b + c
    if n_disc == 0:
        return 1.0
    k = min(b, c)
    tail_num = 2 * sum(math.comb(n_disc, i) for i in range(0, k + 1))
    denom = 1 << n_disc
    return float(min(Fraction(1, 1), Fraction(tail_num, denom)))


def holm_bonferroni(items: list, alpha: float = 0.05) -> list:
    m = len(items)
    if m == 0:
        return []
    indexed = sorted(enumerate(items), key=lambda kv: kv[1]["p_raw"])
    adjusted = [0.0] * m
    running_max = 0.0
    for rank, (orig_idx, item) in enumerate(indexed):
        factor = m - rank
        p_adj = min(1.0, max(running_max, item["p_raw"] * factor))
        running_max = p_adj
        adjusted[orig_idx] = p_adj
    out = []
    for i, item in enumerate(items):
        out.append({
            "name": item["name"],
            "p_raw": item["p_raw"],
            "p_holm": adjusted[i],
            "significant_005": adjusted[i] < alpha,
        })
    return out


def paired_bootstrap_ratio_ci(fast_ms: list, slow_ms: list, n_boot: int = 2000, seed: int = 20261122) -> dict:
    n = min(len(fast_ms), len(slow_ms))
    if n == 0:
        return {"mean_speedup": 0.0, "ci95_lower": 0.0, "ci95_upper": 0.0}
    rng = random.Random(seed)
    ratios = []
    for _ in range(n_boot):
        s_fast = 0.0
        s_slow = 0.0
        for _ in range(n):
            idx = rng.randrange(n)
            s_fast += fast_ms[idx]
            s_slow += slow_ms[idx]
        ratios.append(s_slow / max(1e-9, s_fast))
    ratios.sort()
    mean_r = sum(slow_ms[:n]) / max(1e-9, sum(fast_ms[:n]))
    lo = ratios[int(0.025 * n_boot)]
    hi = ratios[min(n_boot - 1, int(0.975 * n_boot))]
    return {
        "n_pairs": n,
        "n_boot": n_boot,
        "mean_speedup": round(mean_r, 4),
        "ci95_lower": round(lo, 4),
        "ci95_upper": round(hi, 4),
    }


def cohens_kappa(labels_a: list, labels_b: list) -> dict:
    n = min(len(labels_a), len(labels_b))
    if n == 0:
        return {"n": 0, "po": 0.0, "pe": 0.0, "kappa": 0.0}
    agree = sum(1 for i in range(n) if labels_a[i] == labels_b[i])
    po = agree / n
    cats = set(labels_a[:n]) | set(labels_b[:n])
    pe = 0.0
    for c in cats:
        pa = sum(1 for x in labels_a[:n] if x == c) / n
        pb = sum(1 for x in labels_b[:n] if x == c) / n
        pe += pa * pb
    if abs(1.0 - pe) < 1e-12:
        kappa = 1.0 if po == 1.0 else 0.0
    else:
        kappa = (po - pe) / (1.0 - pe)
    return {
        "n": n,
        "agree": agree,
        "po": round(po, 6),
        "pe": round(pe, 6),
        "kappa": round(kappa, 6),
        "clopper_pearson_agreement_ci95": clopper_pearson_ci(agree, n),
    }


def main():
    if len(sys.argv) >= 2 and sys.argv[1] == "--self-test":
        from fractions import Fraction
        # Exact rational oracle checks for B3-B5 contingency tables and paired McNemar
        assert fisher_exact_two_sided(0, 60, 60, 0) == float(Fraction(2, math.comb(120, 60)))
        assert fisher_exact_two_sided(0, 30, 30, 0) == float(Fraction(2, math.comb(60, 30)))
        assert fisher_exact_two_sided(0, 25, 25, 0) == float(Fraction(2, math.comb(50, 25)))
        assert fisher_exact_two_sided(0, 20, 20, 0) == float(Fraction(2, math.comb(40, 20)))
        assert mcnemar_exact_two_sided(0, 30) == float(Fraction(2, 1 << 30))
        assert mcnemar_exact_two_sided(0, 60) == float(Fraction(2, 1 << 60))
        assert mcnemar_exact_two_sided(0, 25) == float(Fraction(2, 1 << 25))
        assert mcnemar_exact_two_sided(0, 20) == float(Fraction(2, 1 << 20))
        print("COMPUTE_STATS_EXACT_INTEGER_SELF_TEST_OK")
        return
    if len(sys.argv) >= 3 and sys.argv[1] == "--input":
        with open(sys.argv[2], "r", encoding="utf-8-sig") as f:
            payload = json.load(f)
    else:
        payload = json.load(sys.stdin)
    op = payload.get("op")
    if op == "summary":
        out = {}
        for k, item in payload.get("binomial_cp", {}).items():
            out[k] = clopper_pearson_ci(item["k"], item["n"])
        out_w = {}
        for k, item in payload.get("binomial_wilson", {}).items():
            out_w[k] = wilson_ci(item["k"], item["n"])
        out_f = []
        tables_f = {}
        for item in payload.get("fisher_tests", []):
            p = fisher_exact_two_sided(item["a"], item["b"], item["c"], item["d"])
            out_f.append({"name": item["name"], "p_raw": p})
            tables_f[item["name"]] = [[int(item["a"]), int(item["b"])], [int(item["c"]), int(item["d"])]]
        out_holm = holm_bonferroni(out_f)
        for row in out_holm:
            row["contingency_table"] = tables_f.get(row["name"])
        out_m = []
        pairs_m = {}
        for item in payload.get("mcnemar_tests", []):
            p = mcnemar_exact_two_sided(item["b"], item["c"])
            out_m.append({"name": item["name"], "p_raw": p})
            pairs_m[item["name"]] = {"discordant_b": int(item["b"]), "discordant_c": int(item["c"])}
        out_m_holm = holm_bonferroni(out_m)
        for row in out_m_holm:
            row.update(pairs_m.get(row["name"], {}))
        out_boot = {}
        for k, item in payload.get("bootstrap_ratios", {}).items():
            out_boot[k] = paired_bootstrap_ratio_ci(item["fast"], item["slow"])
        out_kappa = {}
        for k, item in payload.get("kappas", {}).items():
            out_kappa[k] = cohens_kappa(item["a"], item["b"])
        res = {
            "ci_convention": "two_sided_95pct_alpha_0_05",
            "exact_arithmetic": "python_math_comb_fractions_zero_float_tolerance",
            "clopper_pearson": out,
            "wilson": out_w,
            "fisher_holm": out_holm,
            "bootstrap_ratios": out_boot,
            "kappas": out_kappa,
        }
        if out_m_holm:
            res["mcnemar_paired_holm"] = out_m_holm
        print(json.dumps(res, indent=2))
    else:
        raise ValueError("Unsupported op")


if __name__ == "__main__":
    main()
