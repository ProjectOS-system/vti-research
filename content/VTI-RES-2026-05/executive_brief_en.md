# Single-Pass Bounded-Memory Forensic Reconstruction of Multi-OS `[MS-VHDX]` Virtual Disks Under Intermittent Encryption

**Document Series:** VTI Research — Standalone Executive Brief (`VTI-RES-2026-05`)  
**Author:** **Caio Gonçalves** — *Principal Investigator & Chief Systems Architect, VTI Research (VTI, Brazil)* (https://projectos-system.github.io/vti-research/)  
**Official Study DOI (`v1.0`):** [`10.5281/zenodo.24688422`](https://doi.org/10.5281/zenodo.24688422)  
**Publication Date:** November 2026 — Edition `v2.0` (Revised with Anonymized Field Evidence and Exact Integer Statistics)  
**Target Audience:** Boards of Directors, Executive Leadership (CEO / CTO / CIO), Security, Incident Response & Continuity Leaders (CISO / DFIR / BCM), Risk & Architecture Committees  
**Formal Ecosystem Scope:** Deterministic Machine $\mathcal{E}_{\mathrm{Rec}} = (\mathcal{V}_{\mathrm{src}}, B_{\mathrm{ram}}, \mathcal{F}, \mathcal{O}, \mathcal{G}_{\mathrm{veto}}, \mathcal{P}_{\mathrm{prov}}, \mathcal{V}_{\mathrm{out}})$  
**Note on Confidentiality, Epistemic Proportionality (`E1`–`E4`), and Scientific Integrity:** *This executive brief is an independent publication of VTI Research containing zero third-party company names, private server hostnames, or private operational details, strictly preserving parity with `VTI-RES-2026-05 v2.0`. All empirical measurements (`B1`–`B6`) derive from synthetic `.vhdx` images in `<OS_TMPDIR>`, complemented by strictly anonymized existential field validation (`E2`, `SINGLE-SITE / N=1`). The statistical verification package (`compute_stats.py`, `b1_b6_results.json`, `reproduce_verify.py`, `REPRODUCING.md`, and `MANIFEST_SHA256.json`) is publicly released under `CC BY 4.0`, while the proprietary executables (`Recuperar-VHDX-v3.0.6.ps1` and `bastion-rescue-universal.py`) reside in a private repository (`[E1-INTERNAL-CI]`). Known frozen `v3.0.6` limits — silent skipping on `eh_depth > 0` (`L10747`, `M-FUT-1`), the `25/30` ($\kappa = 0.6667$) `HardVetoes` divergence (`M-FUT-2`), the `L14070` (`bBytes < 33554432L`) guard on `32 MiB` blocks, and the `IFEO`/`bcdHive`/`softwareHive` scope boundary in `P4` — are reported in full.*

---

## 1. The Strategic Dilemma of Post-Intermittent-Encryption Virtual Disk Recovery

When ransomware campaigns apply **intermittent encryption** (*First-N* / *skip-step*) against Hyper-V hypervisors, the first megabytes of `[MS-VHDX]` containers (`Header`, `Region Table`, `BAT`, and circular log) are destroyed in seconds, paralyzing entire virtual machines even when most internal `32 MiB` data blocks remain intact in plaintext. Conventional rescue workflows fail across three executive paradoxes:

1. **The Memory and Time Crisis Paradox:** Forensic utilities requiring multiple random passes or unbounded RAM indexing rapidly exhaust memory in emergency rescue environments (*WinPE* / *Linux Live*) while incurring quadratic $O(K \cdot M \cdot n)$ cost when validating tens of thousands of candidate-inode pairs against per-inode seeded `CRC-32C` checksums.
2. **The Silent Hallucination Paradox on Ambiguous Blocks and Unwritten Extents:** Entropy-only heuristics or blind magic-byte carving mistake magic strings inside JSON/log payloads for real binary headers, misclassify allocated but never-written `ext4` extents (`unwritten`) as physical losses, and make arbitrary guesses when two orphan blocks are indistinguishable — silently corrupting restored databases and filesystems.
3. **The Destructive Boot, *In-Place* Utility & Identity Repair Paradox:** Running blind automated repairs — especially destructive *in-place* utilities (`chkdsk /f`, `SpotFix`, `fsck.ext4 -y`, `xfs_repair`) — destroys original block offsets, corrupts dirty `regf` registry hives (`seq1 != seq2`), destroys `DPAPI`/`BitLocker` key protectors, or triggers catastrophic *USN Rollback* by bringing reconstructed `Active Directory` domain controllers (`NTDS.dit`) online without isolation.

### 1.1. Central Thesis and Tri-Monographic Demarcation (`-04 v4.0` vs. `-05 v2.0` vs. `-06 v2.0`)

| Companion Monograph (Anti-*Salami-Slicing* & No Double-Counting) | Owning Paper | Exclusive Scope |
| :--- | :---: | :--- |
| **24×7 Prevention, Zero-Inbound Containment, `BVLT1`/`M12` Vaults & Tier-1 SOC** | **`VTI-RES-2026-04` (`v4.0`)** | 8-tuple $\mathcal{E}$, $C_1$–$C_{13}$, $I_1$–$I_8$, `B1`–`B20` (exposes only logical interface `O1`–`O4` in §3.3.4). |
| **Single-Pass `[MS-VHDX]` Forensics, `GF(2)`, `MCMF`, DBMS Pages & Windows Hives** | **`VTI-RES-2026-05` (`v2.0`)** | Exclusive owner of $\mathcal{E}_{\mathrm{Rec}}$, `T1`–`P4`, `B1`–`B6`, and field extensions `§4.4`. |
| **Cross-Plane Evidence-to-Action Governance, `SecKB`, 9D Gate `T7` & MCP** | **`VTI-RES-2026-06` (`v2.0`, DOI `10.5281/zenodo.24688424`)** | $\mathcal{M}$, `T1`–`P6`, `S0 + B1–B8`. **Strict rule:** the shared anonymized `SINGLE-SITE / N=1` field case is never double-counted as independent replications across monographs. |

---

## 2. Seven-Operator Architecture ($\mathcal{O}$) and Six Formal Invariants ($I_{R1}$–$I_{R6}$)

```mermaid
flowchart LR
    VSRC["V_src: Read-Only VHDX"] -->|"O_Log: RAM Circular Replay"| PASS1["O_Pass1: Single Pass + Linear Index"]
    PASS1 -->|"O_GF2: ShiftZero_n O(1)"| PROBE["O_Probe: Multi-FS + 8192-bit Fixed Point"]
    PROBE -->|"O_MCMF: Residual SPFA + Delta Guard"| SURG["O_Surg: Pre-FS Gates + regf + Boot Score"]
    SURG -->|"Veto or Accept"| PASS2["O_Pass2: Zero-Seek-Back Write -> V_out + P_prov"]
```

1. **Evidence Immutability, Destructive-Repair Veto & Single-Pass Zero-Seek-Back ($I_{R1}, I_{R2}$ — $O_{\mathrm{Lin}}, O_{\mathrm{Log}}, O_{\mathrm{Pass1}}, O_{\mathrm{Pass2}}$):** Source $\mathcal{V}_{\mathrm{src}}$ is never modified (`ISO/IEC 27037`), preceded in field triage by quadruple lineage verification ($O_{\mathrm{Lin}}$) and an absolute veto on `chkdsk /f`, `SpotFix`, `fsck.ext4 -y`, and `xfs_repair`. The `[MS-VHDX]` circular log replays in RAM (rejecting truncated logs), indexing scans sequentially in one pass, and clone $\mathcal{V}_{\mathrm{out}}$ writes sequentially without BAT seek-back (`260.32–269.34 MiB` CLR+PS5.1 Working Set in `B2`, reconciled against `221.18 MiB` analytical index + `96 MiB` cache at `100 GiB`), under sequential `1-a-1` draining (`< 15 ms` latency watchdog) on degraded shared storage.
2. **Exact Algebraic `GF(2)` `CRC-32C` Acceleration (`T1`, $I_{R4}$ — $O_{\mathrm{GF2}}$):** Exploits `Castagnoli` polynomial linearity (`4x256` words, `4 KiB`) with exact affine adjustments for `ext4` (`xorout=0`) and `iSCSI` (`init=xorout=0xFFFFFFFF`), achieving **`0/10,000` divergences** in both regimes and **`168.73x`** ratio-of-means speedup (`paired bootstrap 95% CI [144.58x, 193.88x]`) in `B1`.
3. **4-Way Physical-Virtual Accounting & Multi-FS Support (`T2` scoped, $I_{R3}$ — $O_{\mathrm{Probe}}$):** Partitions mapped, encrypted, zeroed, and orphan blocks while preserving `ext4` `unwritten` extents (`rawLen > 32768`) with `0/200` accounting errors (`B3`), tagging `XFS` as `READONLY`, and rejecting JSON `FileHead` collisions (`TN = 40`: `25` JSON + `10` zeros + `5` random vs. `TN = 15` in baselines; `0/25` JSON FPs vs. `25/25`, `F1 = 1.000`, primary paired McNemar `p_holm = 2.384e-07`, secondary Fisher `p_holm = 6.329e-14`). *Explicit caveat:* in `v3.0.6`, a read error on an `ext4` index node `eh_depth > 0` (`L10747`) skips the subtree without emitting `INDETERMINATE` (`M-FUT-1`).
4. **Ambiguity-Vetoed Bipartite `MCMF` Bijection (`P3`, $I_{R5}$ — $O_{\mathrm{MCMF}}$):** Computes residual margin $\Delta_u$ via SPFA inside single components `n <= 8192` (capturing arbitrary alternating cycles while separating `> 8192` partitioning as local heuristic and disclosing guard `L14070` `bBytes < 33554432L` on `32 MiB` blocks), blocking ties under `AMBIGUOUS_BAT_MAPPING` with **`0/60` false assignments** verified in exact arbitrary-precision integer arithmetic (`math.comb` + `Fraction`, zero float tolerance): **conservative primary paired analysis ($N_{\mathrm{eff}} = 30$ coupled pairs): two-sided exact McNemar `(0, 30)` `p_raw = 1.863e-09`, `p_holm = 9.313e-09`, two-sided 95% `Wilson [0.0000, 0.1135]`, `CP [0.0000, 0.1157]`**; secondary/descriptive `N = 60` vertices (explicitly not independent of the 30 pairs): two-sided 95% `Wilson [0.0000, 0.0602]`, exact Fisher `p_raw = 2.070e-35`, `p_holm = 1.035e-34` (correcting the `v1.0` `+ 1e-12` float artifact that included 28 extra tail tables).
5. **Transactional `regf` Surgery & Pre-FS Gates (`P4`, $I_{R6}$ — $O_{\mathrm{Surg}}$):** Blocks `100%` of dirty `regf` hives (`seq1 != seq2`, `20/20`), verifies and preserves `seq1 == seq2` unchanged, keeps `cbData` invariant on `samHive` (explicitly noting that auxiliary reallocation in `softwareHive` `L5851–5898`, `IFEO` `cbData` zeroing `L5936`, and `bcdHive` `lf/lh/ri` edits `L6000–6010` fall outside the invariant-`cbData` premise), atomically recomputes the `508`-byte `XOR-32` checksum and saves a `DPAPI` backup on clean hives (`20/20`), and fires hard vetoes on `BitLocker` (`-FVE-FS-` with `0/20` ELF FPs), `LUKS`, and `AD DS NTDS.dit` (`30/30`, primary McNemar `p_holm = 3.815e-06`, secondary Fisher `p_holm = 4.353e-11`). `BootReadinessScore` (`0..100`) is strictly a **deterministic heuristic index** capped at `<= 39` under any `HardVeto`.

---

## 3. Executive Risk Matrix, Exact `B1`–`B6` Results & Open Gap `B6` (`25/30`)

| Forensic Dimension | Conventional Tooling | Under $\mathcal{E}_{\mathrm{Rec}}$ (`VTI-RES-2026-05 v2.0`) | Exact Empirical Evidence (`B1`–`B6`, Two-Sided 95% CI) & Limit |
| :--- | :--- | :--- | :--- |
| **`CRC-32C` (`ext4`) Validation Cost** | Sequential $O(K \cdot M \cdot n)$ re-hashing per candidate | `GF(2)` `O(1)` decoupling (`ShiftZero_n`) | **`0/10,000`** errors (`ext4` + `iSCSI`), **`168.73x`** ratio of means (`bootstrap 95% CI [144.58x, 193.88x]`, `B1`). |
| **Memory & I/O on Large Images** | Multiple random passes or RAM exhaustion | Single-pass read/write with zero BAT seek-back + `1-a-1` `< 15 ms` discipline | **`260.32–269.34 MiB`** CLR WS (`233.40–249.58 MiB` Private) vs. `221.18 MiB` analytical `100 GiB`; truncated log rejected (`B2`). |
| **False Positives & Unwritten Extents** | Blind carving / entropy mistakes JSON & unwritten zeros | 4-way accounting (`T2` scoped to readable `0xF30A`) + Multi-FS | **`0/200`** accounting errors, **`F1 = 1.000` (`TP=60, FP=0, FN=0, TN=40`)**; primary McNemar `(0, 25)` **`p_holm = 2.384e-07`**; secondary Fisher `6.329e-14` (`MagicCarver`) & `2.214e-10` (`EntropyOnly`) (`B3`). |
| **Silent Guessing in the `BAT`** | Greedy assignment with no separation margin | Residual SPFA `SSAP/MCMF` (`<= 8192`) vs. `HEURISTIC_WINDOWED` (`> 8192`) | **`0/60`** FAR; **primary paired $N_{\mathrm{eff}} = 30$ pairs: McNemar `p_holm = 9.313e-09`, `Wilson [0.0000, 0.1135]`, `CP [0.0000, 0.1157]`**; secondary `N=60` `Wilson [0.0000, 0.0602]`, Fisher `1.035e-34`; `0/100` `NegRandom` (`B4`). |
| **`regf` Surgery, `BitLocker` & `AD DS`** | Blind patching corrupts dirty hives & causes USN Rollback | `seq1==seq2` preserved, `cbData`, `508 B` `XOR-32`, `DPAPI` & Pre-FS Hard Vetoes | **`20/20`** clean, **`20/20`** dirty vetoed, **`30/30`** Pre-FS vetoed, `0/20` ELF `"-FVE-FS-"` FPs; primary McNemar **`p_holm = 3.815e-06`**, secondary Fisher `4.353e-11` (`B5`). |
| **Cross-OS Parity (`PS/C#` $\leftrightarrow$ `Py`)** | Silent divergence between Windows and Linux scripts | Cross-audit `N=30` (`osFamily`, Pre-FS, `HardVetoes`) | **`30/30`** on `osFamily`/Pre-FS ($\kappa=1.000$); **`25/30`** (`two-sided 95% CP [0.6528, 0.9436]`, $\kappa=0.6667$) on `HardVetoes` (`M-FUT-2`). |

> **What Was Demonstrated vs. What Was Not Demonstrated (`v2.0`):** *Demonstrated:* proofs `T1`, scoped `T2`, `P3` (`n <= 8192`), `P4`; exact-integer reproducible lab benchmarks `B1`–`B6` (`compute_stats.py`, `b1_b6_results.json`, `reproduce_verify.py` public under `CC BY 4.0`); and anonymized existential field evidence (`E2`, `SINGLE-SITE / N=1`) grounding the five operational extensions (`§4.4`). *Not Demonstrated:* external `e2fsprogs`/SleuthKit validation or physical `>= 100 GiB` images (`M-FUT-3`); full cross-OS parity $H_6$ (`25/30`, `M-FUT-2`); unconditional `eh_depth > 0` soundness in `v3.0.6` (`L10747`, `M-FUT-1`); automated `softwareHive`/`IFEO`/`bcdHive` tests; or public audit of private rescue executables (`[E1-INTERNAL-CI]`). Note on `< 1%` certification with `0` failures: one-sided 95% requires $n \ge 299$ (Rule of Three $\approx 300$), whereas homogeneous two-sided 95% requires $n \ge 368$ (Clopper–Pearson) or $n \ge 381$ (Wilson).

### 3.1. Epistemic Decision Pipeline & Promotion Control
Every reconstructed clone receives a per-block 7-state provenance map $\mathcal{P}_{\mathrm{prov}}$ and a heuristic `BootReadinessScore`; automatic boot promotion is locked (`score <= 39`) whenever any `INFERRED_AMBIGUOUS`, `HardVeto` (`BitLocker`, `LUKS`, `NTDS.dit`, `DIRTY_HVLE_WINPE_REQUIRED`, `FIXED_VHD_DYNAMIC_SOLVER_FORBIDDEN`), or `XFS` (`READONLY`) partition is present.

---

## 4. Evolutionary Maturity Roadmap (`M-FUT-1` to `M-FUT-6`)

| Code | Evolutionary Track (`v3.1+`) | Residual Risk Addressed | Expected Operational Benefit |
| :---: | :--- | :--- | :--- |
| **`M-FUT-1`** | **Tri-State (`INDETERMINATE`) Propagation at `L10747` (`eh_depth > 0`)** | Silent subtree skip on `0xF30A` index-node I/O failure. | Unconditional closure of Theorem 2 with zero structural false negatives. |
| **`M-FUT-2`** | **Normative Unification of `AMBIGUOUS_BAT_MAPPING` (`C#/PS L14050, L14070` $\leftrightarrow$ `Py`)** | `5/30` divergence (`B6`, $\kappa=0.6667$) in Scenario 2 and `L14070` (`< 32 MiB`) guard. | `30/30` (`100%`) cross-platform decision convergence across Windows & Linux. |
| **`M-FUT-3`** | **External `e2fsprogs`/`RFC 3720` Test Vectors & Physical `100 GiB` Scale** | Internal-oracle reliance in `B1` and analytical projection in `B2`. | Independent `CRC-32C` cross-validation and direct `100 GiB` RAM measurement. |
| **`M-FUT-4`** | **Explicit Inter-Window Cut Signaling (`> 8192` Nodes)** | Loss of global alternating-cycle guarantee under heuristic windowing. | Auditable separation of `CERTIFIED_GLOBAL` vs. `HEURISTIC_WINDOWED` in reports. |
| **`M-FUT-5`** | **Crash-Consistency Fault Injection & Deep `ReFS`/`Btrfs` Suites** | Mid-write power loss between BAT and payload; narrower `ReFS`/`Btrfs` coverage. | Verified reconstruction robustness under power interruption and broader Multi-FS testing. |
| **`M-FUT-6`** | **Auxiliary Hybrid-Hibernation Detection (`hiberfil.sys` / Fast Startup)** | Dirty OS state residing outside `regf` hives. | Preventive warning prior to mounting or repairing hibernated Windows volumes. |

---

## 5. Practical Governance Directives for Boards, CISOs, and DFIR Teams

1. **Forbid Source Evidence Writes, `chkdsk /f`, and `fsck.ext4 -y` on Master Disks:** Every post-ransomware rescue must operate strictly read-only on original `.vhdx` files (`ISO/IEC 27037`), preceded by quadruple lineage triage ($O_{\mathrm{Lin}}$, rejecting stale clones, orphan `.avhdx` chains, double-encrypted `2X` copies, and `Fixed VHD` disks), and imposing an absolute veto on `chkdsk /f`, `SpotFix`, `fsck.ext4 -y`, and `xfs_repair` prior to validated logical extraction.
2. **Reject Repairs Lacking Ambiguity Guards (`AMBIGUOUS_BAT_MAPPING`) and Patched Datadirs:** Never auto-promote disks when `BootReadinessScore <= 39`; for relational databases (`InnoDB`/`PostgreSQL`/`SQL Server`), resolve `32 MiB` blocks via native page signatures (leveraging cross-layer redundancy such as `Lucene 9` `.cfs`/`.si` where applicable) and mandate rebuild into a **clean `initdb` + logical gate (`pg_dump`/`mysqldump`/`DBCC CHECKDB`, `0` FK violations)**.
3. **Enforce Hard Vetoes on `NTDS.dit`, Dirty `regf`, and Surgical Windows Hive Parity:** Reconstructed `Active Directory` domain controllers must trigger `ACTIVE_DIRECTORY_DC_DETECTED` to prevent *USN Rollback*; extended surgical Windows hive rebuilds (`SOFTWARE`/`SYSTEM`/`NTUSER.DAT`) must preserve `Service SIDs` (`netprofm`, `NlaSvc`, `sppsvc`, `TrustedInstaller`), **`REG_LINK`** symlinks (`Wow6432Node`), `CBS\Packages`, `Start=4` orphaned AV neutralization, `BAD_MZ` + `SHA-256` DLL audits, and *file-infector* (`exefile`) scanning.
4. **Clearly Separate Mathematical Guarantees from Heuristics and Known Defects (`M-FUT-1`/`M-FUT-2`):** Transparently account for `L10747` (`eh_depth > 0`), `B6` (`25/30`), and `L14070` (`32 MiB`) in prototype `v3.0.6`, and mandate sequential `1-a-1` draining with a `< 15 ms` latency watchdog on degraded shared storage.
5. **Adopt the Trilogy `VTI-RES-2026-04` + `-05` + `-06` in Corporate Resilience Policy:** Pair 24×7 defense and immutable vaults (`2026-04 v4.0`), single-pass forensic reconstruction (`2026-05 v2.0`), and cross-plane Evidence-to-Action governance with independent verifier `T7` (`2026-06 v2.0`).

> **Companion Scientific Papers:** For complete formal proofs (`T1`, scoped `T2`, `P3`, `P4`), exact-integer `B1`–`B6` statistics (primary paired McNemar + secondary Fisher, Holm–Bonferroni, homogeneous two-sided 95% CIs, `bootstrap 2000`, Cohen's $\kappa$), anonymized field validation (`§4.4`), *Threats to Validity*, and **28 verified primary references (`[R01]`–`[R28]`)**, see **`VTI-RES-2026-05` (`v2.0`, DOI `v2.0`: `10.5281/zenodo.24688422`)**. See also **`VTI-RES-2026-04` (`v4.0`, DOI `v4.0`: `10.5281/zenodo.24688417`)** and **`VTI-RES-2026-06` (`v2.0`, DOI `10.5281/zenodo.24688424`)**.
