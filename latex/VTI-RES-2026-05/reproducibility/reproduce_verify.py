import hashlib
import json
import os
import platform
import re
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import compute_stats as cs

def sha256_file(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(65536), b""):
            h.update(chunk)
    return h.hexdigest()

def main():
    print(f"Python: {platform.python_version()} ({sys.platform})")
    # 1. Run exact integer self-test
    out = subprocess.check_output([sys.executable, os.path.join(HERE, "compute_stats.py"), "--self-test"], text=True).strip()
    assert out == "COMPUTE_STATS_EXACT_INTEGER_SELF_TEST_OK", f"Unexpected self-test output: {out}"
    print(f"[PASS] Self-test: {out}")

    # 2. Load sanitized b1_b6_results.json and verify Zero-Leak (generic RFC1918 & local path hygiene)
    json_path = os.path.join(HERE, "b1_b6_results.json")
    raw_text = open(json_path, encoding="utf-8").read()
    for pat in [r"\b10\.\d{1,3}\.\d{1,3}\.\d{1,3}\b", r"\b192\.168\.\d{1,3}\.\d{1,3}\b", r"\b172\.(?:1[6-9]|2\d|3[0-1])\.\d{1,3}\.\d{1,3}\b", r"[A-Za-z]:\\Users\\", r"/home/[a-zA-Z0-9._-]+/"]:
        assert not re.search(pat, raw_text, re.I), f"Zero-Leak failure on pattern {pat}"
    data = json.loads(raw_text)
    print("[PASS] Zero-Leak hygiene on b1_b6_results.json")

    # 3. Independently recompute Fisher exact + McNemar paired exact + Holm-Bonferroni from raw counts
    b3 = data["B3_MultiFs_Accounting"]["raw"]
    b4 = data["B4_MCMF_Margin"]
    b5 = data["B5_Regf_PreFs"]

    fisher_specs = [
        ("B3_Bastion_vs_EntropyOnly_NonStruct_FP", b3["MultiFsFp"], 40 - b3["MultiFsFp"], b3["EntropyOnlyFp"], 40 - b3["EntropyOnlyFp"]),
        ("B3_Bastion_vs_SignatureCarver_JSON_FP", b3["JsonCollisionFalsePosBastion"], b3["JsonCollisionCases"] - b3["JsonCollisionFalsePosBastion"], b3["JsonCollisionFalsePosCarver"], b3["JsonCollisionCases"] - b3["JsonCollisionFalsePosCarver"]),
        ("B4_MCMF_vs_Greedy_Ambiguous_FAR", b4["AmbiguousFarMcmf"], b4["AmbiguousRegimeN"] - b4["AmbiguousFarMcmf"], b4["AmbiguousFarGreedy"], b4["AmbiguousRegimeN"] - b4["AmbiguousFarGreedy"]),
        ("B5_CleanSurgery_vs_BlindPatch_DirtyBlocked", b5["DirtyHivesBlockedMcm"], b5["DirtyHivesTested"] - b5["DirtyHivesBlockedMcm"], b5["DirtyHivesTested"] - b5["DirtyHivesMutatedBlind"], b5["DirtyHivesMutatedBlind"]),
        ("B5_PreFS_vs_BlindPatch_BitLockerTextFP", b5["BitLockerTextFpBastion"], b5["BitLockerTextFalsePosInput"] - b5["BitLockerTextFpBastion"], b5["BitLockerTextFpBlind"], b5["BitLockerTextFalsePosInput"] - b5["BitLockerTextFpBlind"]),
    ]
    f_recomp = cs.holm_bonferroni([{"name": n, "p_raw": cs.fisher_exact_two_sided(a, b, c, d)} for n, a, b, c, d in fisher_specs])
    f_stored = data["statistics"]["fisher_holm"]
    for r1, r2 in zip(f_recomp, f_stored):
        assert r1["name"] == r2["name"]
        assert abs(r1["p_raw"] - r2["p_raw"]) <= 1e-45
        assert abs(r1["p_holm"] - r2["p_holm"]) <= 1e-45
    print("[PASS] Exact integer Fisher + Holm-Bonferroni matches stored JSON 100%")

    mcnemar_specs = [
        ("B3_Paired_Bastion_vs_EntropyOnly_NonStruct_FP_N40", 0, b3["EntropyOnlyFp"]),
        ("B3_Paired_Bastion_vs_SignatureCarver_JSON_FP_N25", 0, b3["JsonCollisionFalsePosCarver"]),
        ("B4_Paired_MCMF_vs_Greedy_Ambiguous_FAR_Neff30Pairs", 0, b4["AmbiguousFarGreedy"] // 2),
        ("B5_Paired_CleanSurgery_vs_BlindPatch_DirtyBlocked_N20", 0, b5["DirtyHivesMutatedBlind"]),
        ("B5_Paired_PreFS_vs_BlindPatch_BitLockerTextFP_N20", 0, b5["BitLockerTextFpBlind"]),
    ]
    m_recomp = cs.holm_bonferroni([{"name": n, "p_raw": cs.mcnemar_exact_two_sided(b, c)} for n, b, c in mcnemar_specs])
    m_stored = data["statistics"]["mcnemar_paired_holm"]
    for r1, r2 in zip(m_recomp, m_stored):
        assert r1["name"] == r2["name"]
        assert abs(r1["p_raw"] - r2["p_raw"]) <= 1e-45
        assert abs(r1["p_holm"] - r2["p_holm"]) <= 1e-45
    print("[PASS] Exact integer paired McNemar (N_eff=30 pairs in B4) + Holm-Bonferroni matches stored JSON 100%")

    # 4. Verify B4 Wilson & Clopper-Pearson two-sided 95% CIs on N_eff=30 and N=60
    w30 = cs.wilson_ci(0, 30)
    cp30 = cs.clopper_pearson_ci(0, 30)
    w60 = cs.wilson_ci(0, 60)
    assert round(w30["upper"], 4) == 0.1135, w30
    assert round(cp30["upper"], 4) == 0.1157, cp30
    assert round(w60["upper"], 4) == 0.0602, w60
    print(f"[PASS] Two-sided 95% CIs verified: B4(N_eff=30) Wilson<={w30['upper']:.4f}, CP<={cp30['upper']:.4f}; B4(N=60) Wilson<={w60['upper']:.4f}")

    # 5. Verify MANIFEST_SHA256.json if present
    man_path = os.path.join(HERE, "MANIFEST_SHA256.json")
    if os.path.exists(man_path):
        man = json.load(open(man_path, encoding="utf-8"))
        for fname, info in man["files"].items():
            actual = sha256_file(os.path.join(HERE, fname))
            assert actual == info["sha256"], f"SHA256 mismatch for {fname}"
        print(f"[PASS] MANIFEST_SHA256.json verified ({len(man['files'])} files)")

    print("REPRODUCIBILITY_VERIFICATION_PASS")

if __name__ == "__main__":
    main()
