# Reproducibility Package — `VTI-RES-2026-05` (`v2.0`)

This public reproducibility package enables independent verification of all statistical estimators, exact integer combinatorics tests (two-sided paired McNemar primary analysis and secondary two-sided Fisher exact test), Holm–Bonferroni multiplicity adjustments ($m = 5$, $\alpha = 0.05$), two-sided 95% Clopper–Pearson/Wilson confidence intervals, paired bootstrap speedup ratios, and Cohen's $\kappa$ values reported in **`VTI-RES-2026-05` (`v2.0`)**.

> **Scope & Boundary Notice:** The statistical engine (`compute_stats.py`) and sanitized benchmark output (`b1_b6_results.json`) are publicly released under `CC BY 4.0` for full external verification. The proprietary forensic product executables (`Recuperar-VHDX-v3.0.6.ps1` and `bastion-rescue-universal.py`) reside in a private repository (`[E1-INTERNAL-CI]`) and are not distributed in this archive.

## Contents

- `compute_stats.py`: Zero-dependency Python 3 statistical verifier using arbitrary-precision integer combinatorics (`math.comb` + `fractions.Fraction`) for exact Fisher and exact paired McNemar tests (zero floating-point tail tolerance).
- `b1_b6_results.json`: Sanitized laboratory benchmark dataset (`seed = 20261122`, synthetic `.vhdx` images in `<OS_TMPDIR>`, zero private hostnames/paths/PII) including complete $2\times 2$ contingency tables and discordant pair counts.
- `reproduce_verify.py`: End-to-end automated verifier that runs `compute_stats.py --self-test`, recomputes every table in `b1_b6_results.json` from raw counts, verifies exact numerical agreement, checks Zero-Leak hygiene, and validates `MANIFEST_SHA256.json`.
- `MANIFEST_SHA256.json`: SHA-256 integrity manifest for all files in this reproducibility bundle.

## Clean-Environment Verification Command

Requires **Python 3.9+** (standard library only, zero `pip` packages):

```bash
python compute_stats.py --self-test
python reproduce_verify.py
```

Expected exit code: `0` (`REPRODUCIBILITY_VERIFICATION_PASS`).

## Statistical Convention Summary

- **Confidence Interval Convention:** All Clopper–Pearson and Wilson confidence intervals reported in tables are **two-sided 95% ($\alpha = 0.05$)**.
- **Primary Paired Multiplicity Family ($m = 5$, Holm–Bonferroni):** Two-sided exact McNemar test on discordant pairs $(b, c)$ under the conservative independent paired unit $N_{\mathrm{eff}} = 30$ pairs for `B4` ($p_{\mathrm{raw}} = 2^{-29} = 1.863 \times 10^{-9}$, $p_{\mathrm{holm}} = 9.313 \times 10^{-9}$).
- **Secondary/Descriptive Contingency Family ($m = 5$, Holm–Bonferroni):** Two-sided exact Fisher test via exact integer combinatorics (`B4` `[[0, 60], [60, 0]]`: $p_{\mathrm{raw}} = 2 / \binom{120}{60} = 2.070 \times 10^{-35}$, $p_{\mathrm{holm}} = 1.035 \times 10^{-34}$), reported explicitly as secondary/descriptive and never counted as independent evidence beyond the 30 pairs.

## License

Released under [Creative Commons Attribution 4.0 International (`CC BY 4.0`)](../../LICENSE).
