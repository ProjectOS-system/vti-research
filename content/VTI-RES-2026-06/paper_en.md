# Verifiable Cross-Plane Evidence-to-Action Governance and Continual Security Learning in Agentic Platforms: Design, Formal Specification, Consolidated Instantiation, and Multi-Process Empirical Validation

**Technical Identifier:** `VTI-RES-2026-06` — `v2.0 — Consolidated Phase 3 Edition (Implemented Instantiation Bastion OS v1.8.3 / DevGuardOS v1.12.0 & Executed E4-LAB Empirical Evaluation)` (November 2026; succeeds pre-registered design edition `v1.0`)  
**Author:** **Caio Gonçalves** — *Principal Investigator & Chief Systems Architect, VTI Research (VTI, Brazil)* (https://projectos-system.github.io/vti-research/)  
**Scientific Classification:** `cs.CR / cs.AI / cs.SE / cs.DC` | **Official / Planned DOI:** [`10.5281/zenodo.24688424`](https://doi.org/10.5281/zenodo.24688424)  
**Methodological Design:** *Design Science Research* stratified across four epistemic levels (`[E1-INTERNAL-ARTIFACT]` complete implementation internally inspected in private repositories: `Bastion OS v1.8.3`, `DevGuardOS v1.12.0`, and `MemoryOS v6.2.0` preserved completely untouched at the source-code level — `NOT EXTERNALLY REPRODUCIBLE` on the proprietary codebase; `[E2-CASE]` anonymized retrospective existential evidence `SINGLE-SITE / N=1`, descriptive and not used to estimate population prevalence; `[E3-MODEL]` conditional formal specification over Labeled Transition System $\mathcal{M}$; `[E4-LAB-EXECUTED]` real multi-process mock-free empirical execution in an isolated laboratory of batteries `S0 + B1–B8` and War-Room/Sync — `LAB / NOT PRODUCTION-VALIDATED` — strictly demarcated from residual `[E4-SCALE/HUMAN]` tracks in `M-FUT`) — Formal Tuple $\mathcal{E}_{\mathrm{E2A}} = (\mathcal{P}_{\mathrm{Mem}}, \mathcal{P}_{\mathrm{Code}}, \mathcal{P}_{\mathrm{Def}}, \mathcal{P}_{\mathrm{Hub}}, \mathcal{O}, \mathcal{K}, \mathcal{T}_{\mathrm{Set}}, \mathcal{L}_{\mathrm{Chan}}, B_{\max})$  
**Operational Confidentiality, Quasi-Identifier Prevention, and Anonymization Clause:** *This manuscript is a technical-scientific publication exclusively of VTI Research, with zero mention of third-party enterprises, external proprietary systems, or specific corporate situations. Anonymization strips all identifiable dimensions of the real field experience (`[E2-CASE]`: legal name, network addresses, server hostnames, granular dates, combinable exact counts, or rare versions), while abstracting that non-hypothetical real scenario to provide the theoretical framework conferring validity and integrity upon the actions taken. Named references are restricted exclusively to VTI-owned versioned repositories (`MemoryOS`, `DevGuardOS`, `Bastion OS`), the five prior studies in the `VTI-RES-2026-01`..`05` series with their public DOIs, official standards, and verified primary literature.*

---

## Abstract

Agentic cybersecurity systems that consume rapidly evolving technical literature, vulnerability bulletins, and defensive frameworks confront a structural dilemma: how to incorporate continual external knowledge to propose anticipatory countermeasures without converting potentially poisoned, obsolete, or contradictory text into executive authority over production infrastructure. Building upon the theoretical-practical foundation consolidated by the five prior studies of the `VTI-RES` collection (`VTI-RES-2026-01` through `VTI-RES-2026-05`) and strictly anonymized existential field evidence (`[E2-CASE]`, `SINGLE-SITE`, `N=1`), this **`v2.0`** edition presents the **design, formal specification, internally inspected consolidated instantiation (`[E1-INTERNAL-ARTIFACT]`), and multi-process laboratory empirical validation (`[E4-LAB-EXECUTED]`, `NOT PRODUCTION-VALIDATED`)** for **Verifiable Cross-Plane Evidence-to-Action Governance**. The core autonomous contribution formalizes the mediated transition between mutable external evidence and operational action under a Labeled Transition System $\mathcal{M} = (S, S_0, \Sigma, \to, \mathcal{I})$ featuring nine typed operators, seven architectural controls (`G-C1`–`G-C7`), six invariants (`G-I1`–`G-I6`), nine adversary classes ($A_1$–$A_9$), and nine conditional guarantees proved in the model (`T1`, `T2a`–`T2c`, `T3a`–`T3b`, `T4`, `T5`, `P6`). In the consolidated instantiation (`Bastion OS v1.8.3` + `DevGuardOS v1.12.0`, preserving the `MemoryOS v6.2.0` line 100% unmodified in source code), the segregated `SecKB` vault was physically materialized in a dedicated SQLite database (`allowExtension: false`, `Ed25519`-signed curated `GOLD` corpus with `MITRE ATT&CK/D3FEND/CVE/CWE` graph and `128D` Zero-OOM semantic engine `< 10 MiB` RAM), coupled to a local **stdio MCP server exposing `24` tools under Invariant `I6`**, a **Read-Only Observer without Central Inventory Enrollment**, a **Live Conversational Copilot**, **War-Room Mission Boards** (`SHA-256 + RFC 8785 JCS + Ed25519` hash-chained timeline with `CHECK (executable_by_safety_kernel = 0)`), **idempotent Project/Task Sync to `DevGuardOS`** (`ZERO_LEAK_DEV` / `INTERNAL_INFRA`), and a **Dual-Scenario Mesh** (`LOCAL_NATIVE` / `SWARM_CONTAINER_MESH`). Real 3-process mock-free laboratory execution (`< 10 s`) verifies: `S0 + B1–B8` (`B1` exact two-sided McNemar `16/16` vs. `0/16`, `p = 3.05 × 10⁻⁵`; `B2` `3/3` injections blocked + 7-axis calibration; `B4` `0/25` bypasses, `Clopper-Pearson two-sided 95% upper bound = 0.1372 (one-sided 95% = 0.1129)`, and `1` `200` / `9` `409` under concurrent burst; `B7` `4/4` canaries blocked and `0` egress; `B8` exact `20×` `P6` race `4/16`, `0` overcommit, `CycloneDX 1.5 Ed25519`, and `UNKNOWN → Reconcile`) and the integrated War-Room/Sync proof (`28/28` `Ed25519` signatures, `51` synchronized tasks with `0` duplicates and `0` leaks, plus **3 real defects intercepted in flight** prior to release), transparently demarcating residual scale/human-study tracks (`[E4-SCALE/HUMAN]`) and grounding all claims in **40 verified primary references (`[R01]`–`[R40]`)**.

**Keywords:** Evidence-to-Action Governance; Non-Parametric Continual Learning in Cybersecurity; Fail-Bounded Agentic Systems; Knowledge-Base Poisoning; Fault-Domain-Independent Verification.

---

## 1. Introduction, Cumulative Framework of the Five Prior Studies, Empirical Motivation, and Literature (`2015–2026`)

### 1.1. The Autonomous Scientific Problem: Evidence-to-Action Transition Under Adversarial Knowledge

Security engineering and operations teams simultaneously confront two asymmetric vectors: the pace at which offensive techniques, vulnerabilities, and countermeasures emerge in technical literature (peer-reviewed conferences, `MITRE ATT&CK` `[R25]` and `MITRE D3FEND` `[R24]` taxonomies, `NIST CSF 2.0` `[R30]` and `NIST AI 600-1` `[R29]` standards) and the fragility of hybrid production environments subject to rigid operational constraints (legacy systems, administrative lockout risk, hidden inter-service dependencies). Naively adopting Large Language Model (*LLM*) agents coupled to vector databases (*Retrieval-Augmented Generation — RAG* `[R12]`) promises continuously refreshed analysis, yet exposes a severe attack surface already documented in primary literature:

1. **Corpus and Agentic Memory Corruption:** `PoisonedRAG` `[R06]` demonstrated that injecting as few as five malicious texts into corpora containing millions of documents can achieve approximately `90%` attack success rate; `AgentPoison` `[R07]` evidenced backdoor attacks against agentic memory/knowledge bases at poisoning rates below `0.1%` with attack success exceeding `80%`, without modifying model weights; and *Indirect Prompt Injection* `[R08]` shows that retrieved data acts as a covert control channel against tool-integrated agents.
2. **Limitations of Purely Dense Retrieval and Temporal Drift:** Purely dense search degrades over long contexts (`Lost in the Middle` `[R15]`), mishandles exact normative identifiers (CVEs, Event IDs, ports, version ranges) that require structured fields and hybrid fusion (`BM25` `[R13]`, `RRF` `[R14]`, `GraphRAG` `[R18]`), and fails to distinguish active guidance from obsolete or conflicting artifacts — a problem formally addressed by recent literature on continual non-parametric memory (`HippoRAG 2` `[R19]`, `T-GRAG` `[R20]`, `A-MEM` `[R21]`, `MemoryBank` `[R22]`, `Self-RAG` `[R16]`, `CRAG` `[R17]`, `Reflexion` `[R23]`).
3. **Unsafe Execution, Confused Deputy, and Human Complacency:** Even with certifiable retrieval defenses (`RobustRAG` `[R09]`) or capability/execution isolation architectures (`CaMeL` `[R10]`, `IsolateGPT` `[R11]`), systems security literature (`Saltzer & Schroeder` `[R35]`, *Confused Deputy* `[R36]`, `NIST SP 800-207` `[R31]`, `NIST SP 800-218` `[R32]`) and human-factors research (`Parasuraman & Manzey` `[R37]`) warn that local process boundaries and ceremonial human approvals fail without end-to-end cryptographic binding across evidence, plan, approval, independent verification, and execution. Recent agentic cybersecurity benchmarks (`CyberSOCEval` `[R27]`, `SEC-bench` `[R28]`) and exploitation prediction models (`EPSS` `[R26]`) confirm that LLM analytical capability does not equate to safe operational governance.

### 1.2. Cumulative Framework of the Five Prior Studies and Anti-*Salami-Slicing* Demarcation

This work builds cumulatively upon the five prior studies of the `VTI-RES` collection, treating them explicitly as **pre-existing theoretical and practical substrates** — cited as intellectual dependencies, never republished as new findings nor treated as independent validation of `VTI-RES-2026-06`:

| Prior Study (Verified DOI) | Consolidated Contribution (Inherited Substrate) | Role in Phase 3 Architecture | Demarcation Boundary (What Is New in `VTI-RES-2026-06`) |
| :--- | :--- | :--- | :--- |
| **`VTI-RES-2026-01`** `[R01]` (`10.5281/zenodo.24290282`) | Cognitive Harness Engineering (`HPE v3.0`), non-compensatory conditioned parity, and control of *sub-parametric overthinking* | Execution discipline and bounding of agent reasoning cycles | `-06` does not redefine generic harnesses; it applies typed evidence-to-action mediation between external sources and cross-plane plans |
| **`VTI-RES-2026-02`** `[R02]` (`10.5281/zenodo.24290284`) | Bitemporal neuro-cognitive architecture (`MemoryOS`), hybrid `FTS5 + ONNX` search, *Dreaming Pass*, and `DEAD_ENDS` | Local episodic/semantic memory substrate and consolidation cycle | `-06` introduces adversarial external knowledge segregation, endogenous evidence separation, structured ID eligibility, conflict preservation, and multi-axis calibration |
| **`VTI-RES-2026-03`** `[R03]` (`10.5281/zenodo.24290286`) | Formal blast-radius containment, zero-breakage rotation, and Zero-Trust multi-agent epistemic isolation | Inter-agent isolation substrate and credential hygiene | `-06` formalizes the cross-plane bridge (`Memory ↔ AppSec ↔ Defense`), plan-bound capability tokens (`Ed25519` + `JCS`), and confused-deputy mitigation in a local hub |
| **`VTI-RES-2026-04`** `[R04]` (`10.5281/zenodo.24688417`) | Asymmetrically bounded cyber resilience (`Bastion OS`), `Safety Kernel` (`I1`–`I8`, cognitive exclusion `I6`), and immutable vaults | Deterministic 24x7 defense substrate and inviolable TCB boundary | `-06` does not alter the `Safety Kernel`; it defines the upper cognitive governance layer (`G-C1`–`G-C7`, `G-I1`–`G-I6`), formal independence of verifier `T7`, and anti-fatigue control |
| **`VTI-RES-2026-05`** `[R05]` (`10.5281/zenodo.24688422`) | Single-pass `[MS-VHDX]` forensic reconstruction and deterministic vetoes against destructive mutations | Empirical origin of hard forensic vetoes (operational `DEAD_ENDS`) | `-06` formalizes precedence, signed versioning, and temporal admissibility of `D_op` over mutable external recommendations |

**Direct response to the anti-*salami-slicing* test:** assembling the five prior works in isolation provides local developer memory (`-02`), inter-agent isolation (`-03`), deterministic edge/vault defense (`-04`), forensic reconstruction (`-05`), and harness discipline (`-01`), yet **does not answer** the autonomous scientific question of `VTI-RES-2026-06`: *how to transform mutable, contradictory, and potentially poisoned external security evidence into traceable, temporally qualified, non-executable-by-default cross-plane recommendations mediated by fatigue-resistant approval, plan-bound capabilities, and independent verification across disjoint fault domains?*

### 1.3. Field Empirical Motivation (`[E2-CASE]` — `N=1`, Retrospective and Strictly Descriptive)

The design of `VTI-RES-2026-06` was informed by an anonymized retrospective case study (`[E2-CASE]`: `N=1`, descriptive, non-representative, and **not used to estimate efficacy, prevalence, or causal validation of `T1`–`P6`**) involving post-ransomware incident recovery and subsequent non-disruptive preventive auditing of a hybrid estate (Windows servers, Linux container/NFS cluster, relational database, and legacy perimeter firewall). Seven real failure classes observed in the field motivated specific formal model requirements:

| Observed Field Phenomenon Class (`[E2-CASE]`) | Failure or Risk Revealed in the Field (Abstracted) | Formal Requirement Motivated in `VTI-RES-2026-06` |
| :--- | :--- | :--- |
| **F1. Lockout Risk in Naive Perimeter Mitigation** | Generic recommendation to disable an external administrative interface on a legacy firewall would cause total management loss if the VPN tunnel failed | Preservation of operational constraints (`D_op`) and Break-Glass pattern with explicit impact/rollback review prior to approval (`G-C4`, `G-C5`) |
| **F2. IDS False Positive vs. Legitimate Task** | Repetitive ransomware-signature alerts on a file-sharing protocol proved to stem from a legitimate synchronization routine predating an exclusion filter | Requirement of temporal per-claim provenance and local correlation before proposing disruptive containment (`G-C2`, `G-C3`) |
| **F3. Excessive Privileges and Silently Degraded Agents** | Broad local administrator groups, open root shares, and silent library corruption in EDR agents coexisted without unified signaling | Cross-plane unification of local posture evidence, structured normative references, and prioritized remediation queue (`G-C2`, `G-C6`) |
| **F4. Inviolable Operational Vetoes (`DEAD_ENDS`)** | Generic disk-repair procedures or immediate reboots could destroy forensic evidence or interrupt active critical services | Formal precedence of signed operational policy (`D_op`) over external recommendations (`G-C4`, `T4`) |
| **F5. Structural Spillover Between Infrastructure and Code** | Remote code execution vulnerabilities in web applications, debug flags, and credentials in operational scripts required code-lifecycle traceability | Cross-plane bridge to AppSec/SBOM governance maintaining AI budget under pessimistic reservation (`G-C7`, `P6`) |
| **F6. Critical Defects Undetected by Self-Testing** | During independent read-only review of newly implemented code (whose own test suite passed) and in mock-free multi-process integration testing, real signature, multi-tenant isolation, S2S hydration, and inter-module interface mismatches were intercepted | Direct motivation for structural separation of independent verifier `T7` across disjoint fault domains (`G-C6`, `T5`) and real multi-process validation (`E4-LAB`) — without extrapolating universal sufficiency |
| **F7. Dual-Factor Intrusion (Non-IT Credential + EOL VPN Without MFA)** | Coupling between exposure of a non-administrative/non-IT user credential and a legacy end-of-life SSL-VPN gateway lacking mandatory MFA, amplified by broad internal network reachability and open SMB shares | Motivates access-surface reduction under **full Zero Trust** (`[R31]` — phishing-resistant MFA identity, device posture, per-resource authorization, segmentation, revocation, auditing, and contingency): eliminating broad-network VPN for non-IT profiles (migrating business shares to managed corporate cloud drives), restricting VPN+MFA strictly to technical operators, and deterministic offline `.conf` audit rules (`G-C1`, `G-C4`) |

### 1.4. Principal Scientific Hypothesis, Sub-Hypotheses, and Contributions

To avoid a diffuse *kitchen-sink architecture*, this work centers on **one principal hypothesis ($H_0$)** and **three falsifiable sub-hypotheses ($SH_1$–$SH_3$)**, treating AI cost control explicitly as an **operational constraint and experimental variable**:

- **$H_0$ (Principal):** Formal *evidence-to-action* mediation — via non-executable typed artifacts, per-claim provenance closure, explicit conflict preservation, fatigue-resistant human approval bound to capabilities, and independent verification `T7` — reduces unsafe cross-plane actions without ever granting executive authority to retrieved evidence.
- **$SH_1$ (Two-Stage Structured Identifiers):** Structured filtering/partitioning of normative identifiers (`cve_id`, `event_id`, `vendor`, `product`, `version_range`, `protocol`, `port`, `firmware`) validated against authoritative local feeds prior to lexical-dense fusion (`BM25 + ONNX + RRF`) reduces exact-identifier errors compared to dense-only retrieval.
- **$SH_2$ (Provenance, Temporal Admissibility, and Conflicts):** Per-claim provenance tracking, freshness policies with anti-rollback monotonic counters, endogenous evidence segregation, and explicit preservation of `UnresolvedConflict` increase rejection of obsolete, contradictory, or slowly poisoned recommendations.
- **$SH_3$ (Plan-Bound Capabilities and `T7` Independence):** Single-use capability tokens cryptographically bound to the canonical plan digest (`Ed25519` + `RFC 8785 JCS`), materialized targets, `revocation_epoch`, and independent `T7` verification reduce bypass, replay, confused-deputy, and ceremonial approvals.

---

## 2. Abstract System Model, Epistemic Stratification (`E1`–`E4`), and Adversary Model

To achieve scientific autonomy independent of commercial branding, the formal model in this section and Section 3 is defined **at the abstract level**, with `MemoryOS`, `DevGuardOS`, and `Bastion OS` introduced only in Section 4 as a **reference instantiation**.

### 2.1. Strict Epistemic Stratification and Normative Maturity Taxonomy

Every claim in this manuscript and its companion Executive Brief carries an explicit epistemic tag; in compound sentences, the lowest supported stratum governs:

| Label | Strict Definition | What It Can Support | What Is Expressly Forbidden to Claim |
| :--- | :--- | :--- | :--- |
| **`[E1-INTERNAL-ARTIFACT]`** | Code artifacts, schemas, and test suites internally inspected in private versioned repositories (`Bastion OS v1.8.3`, `DevGuardOS v1.12.0`, `MemoryOS v6.2.0` kept unmodified) — `NOT EXTERNALLY REPRODUCIBLE` on the proprietary base | Existence, integration, and internal unit/E2E test counts of the consolidated instantiation | Universal defensive efficacy, absence of production bypasses, or public auditability of closed-source code |
| **`[E2-CASE]`** | Anonymized operational case study (`SINGLE-SITE`, `N=1`, retrospective, descriptive; reused under an orthogonal lens without double counting with `-04`/`-05`) | Requirement motivation, operational plausibility, taxonomy of real failures (`F1`–`F7`) | Causal incident reduction, population prevalence, or statistical validation of `T1`–`P6` |
| **`[E3-MODEL]`** | Deductive properties in Labeled Transition System $\mathcal{M}$ under premises $A_{M1..Mk}$ | Trace/type/invariance theorems in $\mathcal{M}$ (`PROVED [MODEL]`) | Automatic equivalence with production code, absolute security, or physical *TOCTOU* elimination without target support |
| **`[E4-LAB-EXECUTED]`** | Real mock-free multi-process empirical execution in an isolated laboratory (`S0 + B1–B8` + War-Room/Sync) — `LAB / NOT PRODUCTION-VALIDATED` | Exact laboratory measurements (`p`-values, bypasses, `P6` races, `Ed25519` signatures, Zero-Leak redactions) | Substitution for longitudinal human studies (`B6`), tail fuzzing $N \ge 2,995$ (`B4`), or kernel packet capture (`B7`) — demarcated in `[E4-SCALE/HUMAN]` (`M-FUT`) |

Additionally, each guarantee adopts exactly one of five normative maturity stamps: **`PROVED`** (demonstrated in $\mathcal{M}$), **`IMPLEMENTED`** (present in the reference instantiation), **`TESTED`** (evaluated in local suites), **`OBSERVED`** (measured in field/experiment), or **`PLANNED`** (prospective `E4` item).

### 2.2. Abstract Ecosystem Formalization ($\mathcal{E}_{\mathrm{E2A}}$) and Labeled Transition System ($\mathcal{M}$)

We define the abstract *Evidence-to-Action* ecosystem as the 9-tuple:

$$\mathcal{E}_{\mathrm{E2A}} = (\mathcal{P}_{\mathrm{Mem}}, \mathcal{P}_{\mathrm{Code}}, \mathcal{P}_{\mathrm{Def}}, \mathcal{P}_{\mathrm{Hub}}, \mathcal{O}, \mathcal{K}, \mathcal{T}_{\mathrm{Set}}, \mathcal{L}_{\mathrm{Chan}}, B_{\max})$$

where:
- $\mathcal{P}_{\mathrm{Mem}}$ is the cognitive plane hosting the segregated external security knowledge vault and evidence history;
- $\mathcal{P}_{\mathrm{Code}}$ is the source-code governance, SBOM (`ECMA-424 / CycloneDX`), and budget-accounting plane;
- $\mathcal{P}_{\mathrm{Def}}$ is the deterministic defense and execution plane (containing the *Trusted Computing Base* — TCB — physically isolated from the cognitive layer);
- $\mathcal{P}_{\mathrm{Hub}}$ is the local human-mediation plane, specialized team catalog ($\mathcal{T}_{\mathrm{Set}} = \{T_1, \dots, T_9\}$ with formal segregation of `T7`), handoff ledger, and authenticated tool channel;
- $\mathcal{O} = (\mathcal{U}_{\mathrm{pred}}, D_{\mathrm{op}}, \mathrm{Comp})$ is a finite typed ontology composed of security predicates, the signed versioned set of operational constraints (`DEAD_ENDS`, $D_{\mathrm{op}} \subseteq \mathcal{U}_{\mathrm{pred}}$), and the symmetric explicit incompatibility relation $\mathrm{Comp} \subseteq \mathcal{U}_{\mathrm{pred}} \times \mathcal{U}_{\mathrm{pred}}$;
- $\mathcal{K} = (H, \mathrm{Sign}, \mathrm{Verify}, \tau, N_{\mathrm{used}}, \rho_{\mathrm{rev}})$ denotes the cryptographic domain: collision-resistant `SHA-256` hash ($H$), `EUF-CMA` signature scheme (`Ed25519` `[R34]` over `RFC 8785 JCS` `[R33]` with domain separation), authenticated monotonic clock $\tau$, linearizable nonce ledger $N_{\mathrm{used}}$, and monotonic revocation-epoch counter $\rho_{\mathrm{rev}}$;
- $\mathcal{L}_{\mathrm{Chan}}$ is the finite set of typed inter-plane channels and $B_{\max} \ge 0$ is the hard budget ceiling for mediated operations.

```mermaid
flowchart TB
    subgraph EXT["Untrusted External Sources (A1, A2, A8)"]
        SRC["Standards / Papers / CVE Bulletins\n(Decoupled Pull Ingestion - Zero Topology)"]
    end

    subgraph PMEM["Segregated Cognitive Plane (P_Mem)"]
        QUAR["Quarantine + Sandboxed Parser\n(No Network / SBOM / Pinned Hashes)"]
        VAULT["Hybrid Vault (Structured + FTS5 + ONNX)\nProvenance + Conflicts + Labeled Endogenous"]
    end

    subgraph PCODE["AppSec and Budget Plane (P_Code)"]
        CODE["SBOM / Forensic PR / Pessimistic Reservation B_max"]
    end

    subgraph PHUB["Local Governance Hub (P_Hub)"]
        TEAMS["Specialist Teams (T1..T6, T8, T9)\nPropose Non-Executable Recommendations"]
        HUMAN["Anti-Fatigue Human Gate\n(Impact + Rollback + 2-Person Quorum)"]
        T7["Independent RO Verifier (T7)\nDisjoint Fault Domains D(T7)"]
    end

    subgraph PDEF["Deterministic Plane and TCB (P_Def)"]
        AUTH["Authorize: Validates D_op, Epoch, Nonce, Claims\nIssues Plan-Bound Capability"]
        EXEC["Execute: Validates Ed25519, PoP, Materialized Targets\nStates RESERVED -> APPLYING -> COMMITTED / UNKNOWN"]
    end

    SRC -- "Ingest (Offline Pull)" --> QUAR
    QUAR -- "Normalize" --> VAULT
    VAULT -- "Retrieve (2-Stage)" --> TEAMS
    CODE -- "SBOM and Limit B_max" --> TEAMS
    TEAMS -- "Propose (ResolvedHypothesis)" --> HUMAN
    HUMAN -- "Approve (plan_digest)" --> T7
    T7 -- "Verify (APPROVE / REJECT / INDETERMINATE)" --> AUTH
    AUTH -- "Authorize (Ed25519 cap)" --> EXEC
    EXEC -. "Operational Outcome Labeled ENDOGENOUS" .-> VAULT
```

To sustain unambiguous formal proofs, we model the operational semantics as a **closed Labeled Transition System**:

$$\mathcal{M} = (S, S_0, \Sigma, \to, \mathcal{I})$$

where each state $s \in S$ holds cumulative persistent records `(evidences, norm_evidences, hypotheses, recommendations, approvals, verifications, capabilities, exec_log, N_used, D_op, revocations, budget_state, tau, snap_epoch)`, $S_0$ is the empty initial state with trusted keys and signed initial policy, $\Sigma$ is the finite alphabet of the nine typed operators augmented with fault/crash/reconciliation events (`Crash`, `Timeout`, `Reconcile`, `Revoke`, `AdvanceClock`, `UpdatePolicy`), $\to \subseteq S \times \Sigma \times S$ is the **sole admissible transition relation** in $\mathcal{M}$, and $\mathcal{I}$ is the set of state invariants. Separation among stages (`EVIDENCE`, `HYPOTHESIS`, `RECOMMENDATION`, `APPROVAL`, `VERIFICATION`, `EXECUTION`) is modeled as **digest-chained cumulative immutable records**, eliminating contradictory conjunctions over a single mutable state variable.

### 2.3. Complete Adversary Model ($A_1$–$A_9$), Protected Assets, and Exclusions

- **Protected Assets:** network topology, credentials and secrets, operational policies ($D_{\mathrm{op}}$), SBOMs, incident history, provenance graph (*lineage*), approval and capability tokens, budget $B_{\max}$, and knowledge-vault integrity.
- **Nine Modeled Adversary Classes:**
  - $A_1$: malicious external author publishing literature or advisories containing *PoisonedRAG* `[R06]`, *AgentPoison* `[R07]`, *indirect prompt injection* `[R08]`, or confusable Unicode metadata payloads;
  - $A_2$: legitimate source subsequently compromised (hijacked repository, mirror, or journal);
  - $A_3$: malicious internal maintainer with write access to curation or policies;
  - $A_4$: compromised or hallucinating LLM/agent attempting out-of-scope commands or citation fabrication;
  - $A_5$: fatigued, hurried, or automation-biased human operator `[R37]`;
  - $A_6$: compromised supplier in the vault's own supply chain (ONNX model, tokenizer, PDF/HTML parser, SQLite extension);
  - $A_7$: local or browser-borne attacker targeting the loopback MCP hub (CSRF, *DNS rebinding*, *port squatting*, bearer-token theft, *TOCTOU* between approval and execution);
  - $A_8$: attacker able to manipulate clocks, caches, mirrors, or update pipelines (feed freezing, snapshot rollback, or revocation delay);
  - $A_9$: feedback manipulator capable of **slow poisoning**, exploiting self-referential endogenous-evidence loops, performing calibration *reward hacking*, or conducting *citation laundering* / academic Sybil attacks.
- **Explicitly Trusted Components (TCB) and Out-of-Scope Exclusions:** Trust is placed in the sanitized OS/kernel of the TCB host, the integrity of hardware/local-vault-protected signing private keys, transactional atomicity of the local ledger store, and non-collusion of all custodians in a 2-of-2/2-of-3 quorum. *Ring-0* compromise of the administrative workstation itself or total collusion of human approvers remain **explicitly out of scope** (residual boundary analogous to `VTI-RES-2026-04` `[R04]`).

---

## 3. Formal Architecture: Typed Operators, Controls (`G-C1`–`G-C7`), Invariants (`G-I1`–`G-I6`), Proofs, and Heuristic Indices

### 3.1. The Nine Typed Operators and the Conflict Sum Type

To prevent informational artifacts from being accepted as executable instructions, input and output types are strictly disjoint, and hypotheses are defined as the **sum type**:

$$\mathrm{Hypothesis} = \mathrm{ResolvedHypothesis} \;\mid\; \mathrm{UnresolvedConflict}$$

1. $\mathrm{Ingest}(s_{\mathrm{src}}, d_{\mathrm{raw}}, \tau) \to e : \mathrm{Evidence}$ — decoupled pull collection from generic feeds (zero emission of topology, IP, hostname, or local configuration); stores `d_raw` in quarantine with `SHA-256` hash, `observed_at`, and monotonic `snapshot_counter`.
2. $\mathrm{Normalize}(e) \to e' : \mathrm{NormEvidence}$ — runs parser and ONNX inference in a **networkless** sandbox (SQLite dynamic extensions disabled, CPU/RAM caps, pinned SBOM and hashes), extracts typed structured fields (`cve_id`, `event_id`, `vendor`, `product`, `version_range`, `protocol`, `port`, `firmware`, `source_snapshot`), distinguishes `published_at`, `observed_at`, `valid_from`, `valid_to`, `revoked_at`, sanitizes metadata/Unicode, and explicitly tags system-originated records as `origin = ENDOGENOUS`. Confers no factual truth.
3. $\mathrm{Retrieve}(q_{\mathrm{struct}}, S_{\mathrm{gold}}) \to R : \mathrm{RankedCandidates}$ — executes **two-stage** retrieval (Section 3.4), returning eligible candidates, associated contradictory evidence, and detected gaps separately.
4. $\mathrm{Assess}(R, c_{\mathrm{env}}, D_{\mathrm{op}}, \tau) \to h : \mathrm{Hypothesis}$ — cross-references $R$ with local context $c_{\mathrm{env}}$ and policy $D_{\mathrm{op}}$; decomposes into atomic claims $\mathrm{Claims}(h) = \{c_1, \dots, c_m\}$ with individual support $\mathrm{Support}(c_i)$. If any pair $(p_i, p_j) \in \mathrm{Comp}$ exists under unified entity, scope, and temporal window without a deterministic resolution rule, it obligatorily emits `UnresolvedConflict`.
5. $\mathrm{Propose} : \mathrm{ResolvedHypothesis} \times \mathrm{PlanSpec} \to r : \mathrm{Recommendation}$ — **rejects by type** any `UnresolvedConflict` (any override requires a separate artifact with explicit justification and independent quorum). Enforces per-claim provenance closure ($\forall c_i \in \mathrm{Claims}(r),\, \mathrm{Support}(c_i) \neq \varnothing \lor \mathrm{isHypothesis}(c_i)$), resolved materialized targets, impact/reversibility summary, and canonical digest computation with domain separation:

$$\mathrm{plan\_digest}(r) = H\big(\texttt{"VTI-E2A-PLAN-v1"} \parallel \mathrm{JCS}(r_{\mathrm{schema}})\big)$$

after versioned schema validation, duplicate-key rejection, and identifier normalization.
6. $\mathrm{Approve}(r, u, \sigma_u, \tau) \to a : \mathrm{Approval}$ — forbids *bulk-approve* on critical or heterogeneous classes, requires impact/rollback review and two-person quorum for irreversible or lockout-risk actions, binding $a.\mathrm{plan\_digest} = \mathrm{plan\_digest}(r)$, `resolved_targets`, `precond_digest`, and `ttl`.
7. $\mathrm{Verify}(r, a, v_{T7}) \to z \in \{\mathrm{APPROVE}, \mathrm{REJECT}, \mathrm{INDETERMINATE}\}$ — executes under verifier `T7` whose fault-domain independence vector is:

$$D(T7) = (d_{\mathrm{cred}}, d_{\mathrm{proc}}, d_{\mathrm{host}}, d_{\mathrm{model}}, d_{\mathrm{provider}}, d_{\mathrm{prompt}}, d_{\mathrm{data\text{-}ro}}, d_{\mathrm{network}}, d_{\mathrm{operator}})$$

under a **non-compensatory hierarchy**: indispensable dimensions ($d_{\mathrm{cred}}, d_{\mathrm{proc}}, d_{\mathrm{data\text{-}ro}}$, and technical absence of mutating tools enforced via IAM) are mandatory and cannot be compensated by high scores on secondary dimensions; `T7` binds $z.\mathrm{plan\_digest} = \mathrm{plan\_digest}(r)$ and never modifies $r$.
8. $\mathrm{Authorize}(r, a, z, \tau) \to \mathrm{cap} : \mathrm{CapabilityToken} \mid \bot$ — returns $\bot$ (*fail-closed*) if $z \neq \mathrm{APPROVE}$, if $a$ is invalid/expired, if any supporting evidence in $\mathrm{Claims}(r)$ is `STALE`/`REVOKED` at $\tau$, if $D_{\mathrm{op}}$ is malformed, unsigned, expired, or has regressive `monotonic_epoch`, if any predicate of $r$ conflicts with $D_{\mathrm{op}}$ in $\mathcal{O}$, if $|\mathrm{resolved\_targets}| > L_t$ or $\mathrm{fanout} > L_f$, or if no valid budget reservation exists. Otherwise, issues:

$$\mathrm{cap} = \mathrm{Sign}_{K}\big(\mathrm{plan\_digest},\, \mathrm{action\_id},\, \mathrm{canonical\_params},\, \mathrm{resolved\_targets},\, \mathrm{precond\_digest},\, \mathrm{policy\_version},\, \mathrm{snapshot\_id},\, \mathrm{revocation\_epoch},\, \mathrm{audience},\, \mathrm{executor\_id},\, \mathrm{nonce},\, \mathrm{nbf},\, \mathrm{exp},\, \mathrm{limits}\big)$$

9. $\mathrm{Execute}(\mathrm{cap}, \mathrm{pop}) \to \mathrm{outcome} \in \{\mathrm{COMMITTED}, \mathrm{REJECTED}, \mathrm{UNKNOWN}\}$ — **rejects by type** any `Evidence`, `Hypothesis`, or `Recommendation`; enforces *proof-of-possession* / authenticated channel matching `executor_id` and `audience`, validates canonical `Ed25519`, `nbf <= tau <= exp`, `cap.revocation_epoch == current_revocation_epoch`, consumes `nonce` in $N_{\mathrm{used}}$ via explicit state machine `RESERVED → APPLYING → COMMITTED | UNKNOWN`, and treats **`UNKNOWN` as an unsafe operational state** that locks conflicting reapplications until authenticated reconciliation.

### 3.2. Architectural Controls (`G-C1`–`G-C7`) and Invariants (`G-I1`–`G-I6`)

| Control | Target ($A_1$–$A_9$) | Normative Mechanism | Associated Invariant |
| :--- | :--- | :--- | :--- |
| **`G-C1`** Decoupled Pull Ingestion & Vault Sandbox | $A_1, A_2, A_6, A_8$ | Offline generic pull (zero operational context), networkless parser/ONNX sandbox, pinned SBOM + hashes, `canary corpus`, SQLite extensions disabled | **`G-I1`** (Zero Operational Egress in Collection & Parsing Isolation) |
| **`G-C2`** Two-Stage Structured Retrieval & Endogenous Segregation | $A_1, A_4, A_9$ | Typed fields validated against local feed before `BM25 + ONNX + RRF`; `origin = ENDOGENOUS` quarantine; weight cap per source/citation cluster | **`G-I2`** (Subordination of Heuristics — No Score Confers Authority) |
| **`G-C3`** Per-Claim Provenance & Conflict Preservation | $A_1, A_2, A_9$ | Versioned provenance graph per $c_i \in \mathrm{Claims}(r)$; sum type blocking silent contradiction collapse (`UnresolvedConflict`) | **`G-I3`** (Provenance Closure & Non-Omission of Conflicts in $\mathcal{O}$) |
| **`G-C4`** Signed Operational Policy (`D_op`) & Temporal Admissibility | $A_3, A_8$ | Signed `D_op` with `owner`, `not_before/not_after`, `monotonic_epoch`; authenticated clock $\tau$; executor-checked `revocation_epoch` | **`G-I4`** (Formal Precedence of `D_op` & Temporal Fail-Closed) |
| **`G-C5`** Anti-Fatigue Human Gate & Plan-Bound Capabilities | $A_5, A_7$ | Prohibition of critical *bulk-approve*, 2-person quorum for irreversible/lockout actions, `cap` with `plan_digest`, domain separation, PoP, materialized targets, `nonce`, and `RESERVED/APPLYING/COMMITTED/UNKNOWN` states | **`G-I5`** (Mandatory Mediation, Anti-Replay & Syntactic Confinement) |
| **`G-C6`** Fault-Domain-Independent Verifier `T7` | $A_4, A_5$ | Non-compensatory segregation $D(T7)$ (strict IAM RO, distinct process/credential/prompt/model family in critical classes), output `{APPROVE, REJECT, INDETERMINATE}` | **`G-I6`** (Irreducible Capability Separation of `T7`) |
| **`G-C7`** Cross-Plane AppSec/SBOM Bridge & Transactional Budget | $A_7, A_9$ | Traceable code-ticket opening and atomic pessimistic budget reservation $\mathrm{spent} + \mathrm{reserved} + \hat{c}_i^{\max} \le B_{\max}$ | *(Operational budget constraint and cross-plane traceability)* |

### 3.3. Formal Guarantees in Closed Model $\mathcal{M}$ (`[E3-MODEL]` — `PROVED [MODEL]`)

All proofs below hold strictly within model $\mathcal{M} = (S, S_0, \Sigma, \to, \mathcal{I})$ under explicit premises $(A_{M1})$ $\to$ is the sole system transition relation, $(A_{M2})$ $H$ is collision-resistant and `Ed25519` is `EUF-CMA` under intact keys, $(A_{M3})$ $N_{\mathrm{used}}$, the budget ledger, and `revocation_epoch` are linearizable, and $(A_{M4})$ input data in $\mathcal{O}$ is normalized with unified entity, scope, and time interval. **No proof below implies automatic equivalence with unverified code, factual correctness of external literature, or absence of human error.**

- **Theorem T1 (*Pipeline Mediation Safety* — `PROVED [MODEL]`):** *For every admissible trace $\pi = s_0 \xrightarrow{\sigma_1} \dots \xrightarrow{\sigma_\ell} s_\ell$ in $\mathcal{M}$, if $\mathrm{Execute}_\ell(\mathrm{cap}, \mathrm{pop}) \neq \mathrm{REJECTED}$ occurs, then there exist indices $i < j < k < \ell$ and a recommendation $r$ derived from a `ResolvedHypothesis` such that $\mathrm{Approve}_i(r, a)$, $\mathrm{Verify}_j(r, a, \mathrm{APPROVE})$, and $\mathrm{Authorize}_k(r, a, \mathrm{APPROVE}, \mathrm{cap})$ occurred with identical digests $a.\mathrm{plan\_digest} = z.\mathrm{plan\_digest} = \mathrm{cap}.\mathrm{plan\_digest} = \mathrm{plan\_digest}(r)$.*  
  *Proof:* By structural induction on trace length $\ell$ in $\mathcal{M}$ under $(A_{M1})$. In the base case $\ell = 0$, no `CapabilityToken` exists in $S_0$ and $\mathrm{Execute}$ rejects distinct types by construction. In the inductive step, the only transition in $\Sigma$ adding a valid typed `CapabilityToken` under key $K$ to state is $\mathrm{Authorize}_k$, whose guard requires $z = \mathrm{APPROVE}$ emitted by $\mathrm{Verify}_j$ over pair $(r, a)$ with matching digest, where $a$ is inserted solely by $\mathrm{Approve}_i$ over $r$ produced by $\mathrm{Propose}$ from a `ResolvedHypothesis` (excluding `UnresolvedConflict` via the sum type). Hence $i < j < k < \ell$. $\blacksquare$ *(Honest bound: T1 proves pipeline mediation, never substantive correctness of the recommendation.)*

- **Theorem T2a (Cryptographic Plan Integrity — `PROVED [MODEL]`):** *Under $(A_{M2})$ and prior canonical schema validation rejecting duplicate keys, any alteration to `action_id`, `canonical_params`, `resolved_targets`, `precond_digest`, `policy_version`, `snapshot_id`, or `limits` after $\mathrm{Authorize}$ is rejected by $\mathrm{Execute}$ with negligible forgery probability.*  
  *Proof:* Any mutation produces a distinct canonical byte representation under `RFC 8785 JCS` `[R33]` and domain separation `"VTI-E2A-PLAN-v1"`; accepting the mutated token would entail finding a collision in $H$ or forging a valid `Ed25519` signature under $K$, contradicting $(A_{M2})$. $\blacksquare$

- **Theorem T2b (Logical Anti-Replay and Crash Safety — `PROVED [MODEL]`):** *Under $(A_{M3})$, any given `nonce` admitted into ledger $N_{\mathrm{used}}$ triggers at most one transition `RESERVED → APPLYING`.*  
  *Proof:* The reservation transition checks $n \notin N_{\mathrm{used}}$ and atomically inserts $n$ into $N_{\mathrm{used}}$ within the same linearizable operation; any subsequent attempt bearing $n$ observes $n \in N_{\mathrm{used}}$ and returns `REJECTED`. Upon a crash after `APPLYING`, the record remains in `UNKNOWN` (never silently reverted to available), blocking conflicting reapplications until explicit reconciliation. $\blacksquare$ *(Honest bound: does not promise universal exactly-once semantics across arbitrary distributed systems.)*

- **Theorem T2c (Conditional TOCTOU — `PROVED [MODEL]` under target primitive):** *Absence of a TOCTOU window between precondition verification and effect application is guaranteed **exclusively** when the target provides a linearizable primitive $\mathrm{compare\text{-}and\text{-}apply}(\mathrm{expected\_version}, \mathrm{action})$ (e.g., ETag/CAS, native transaction, or monotonic fencing token). On remote targets lacking such a primitive (separate read and write calls), $\mathcal{M}$ guarantees only immediate pre-execution revalidation and best-effort drift detection.*  
  *Proof:* With $\mathrm{compare\text{-}and\text{-}apply}$, any concurrent mutation $t_{\mathrm{check}} < t_{\mathrm{mut}} < t_{\mathrm{apply}}$ increments `version != expected_version`, atomically aborting application. Without target-side linearization, an interleaved concurrent execution $t_{\mathrm{check}} < t_{\mathrm{mut}} < t_{\mathrm{apply}}$ exists outside $\mathcal{M}$'s observability, making physical elimination unprovable. $\blacksquare$

- **Theorem T3a (Per-Claim Provenance Closure — `PROVED [MODEL]`):** *In every reachable state of $\mathcal{M}$, every recommendation $r$ accepted by $\mathrm{Approve}$ satisfies $\forall c_i \in \mathrm{Claims}(r),\, \mathrm{Support}(c_i) \neq \varnothing \lor \mathrm{isHypothesis}(c_i)$, with an acyclic evidence-version graph.*  
  *Proof:* Follows directly from the total guard of $\mathrm{Propose}$ and immutability of `Recommendation` records in $\mathcal{M}$. $\blacksquare$

- **Theorem T3b (Relative Completeness of Conflict Detection in $\mathcal{O}$ — `PROVED [MODEL]`):** *Under $(A_{M4})$, for any finite set of facts properly normalized in $\mathcal{O}$ with unified entity, scope, and temporal interval, the detector in $\mathrm{Assess}$ identifies `100%` of pairs $(p_i, p_j) \in \mathrm{Comp}$ present in that set and emits `UnresolvedConflict`.*  
  *Proof:* Since the retrieved fact set is finite ($|F| < \infty$) and $\mathrm{Comp}$ is decidable by direct lookup in a finite table after unifying key `(entity, scope, time_interval)`, enumeration over pairs in $F \times F$ sharing a unified key visits every $(p_i, p_j) \in (F \times F) \cap \mathrm{Comp}$ in finite $O(|F|^2)$ time. $\blacksquare$ *(Honest bound: proves neither natural-language contradiction recall nor completeness of ontology $\mathcal{O}$, both targeted by `B3b` in `E4`.)*

- **Theorem T4 (Temporal Admissibility and Formal Precedence of `D_op` — `PROVED [MODEL]`):** *Under $(A_{M2})$–$(A_{M4})$, no capability $\mathrm{cap} \neq \bot$ is issued if $D_{\mathrm{op}}$ is malformed, unsigned, expired, or has a regressive `monotonic_epoch`, if any supporting evidence is `STALE`/`REVOKED` at $\tau$, if `cap.revocation_epoch != current_revocation_epoch`, or if any predicate of $r$ conflicts with $D_{\mathrm{op}}$ in $\mathcal{O}$.*  
  *Proof:* All clauses conjunctively form the fail-closed guard of $\mathrm{Authorize}$ and the `revocation_epoch` revalidation in $\mathrm{Execute}$; violation of any clause forces $\bot$ or `REJECTED`. $\blacksquare$ *(Honest bound: guarantees formal policy integrity, not that $D_{\mathrm{op}}$ is free of substantive human omissions.)*

- **Theorem T5 (`T7` Capability Separation and Syntactic Confinement — `PROVED [MODEL]`):** *(i) No transition invocable by `T7` in $\Sigma$ mutates `recommendations`, `D_op`, or target infrastructure state; (ii) every $\mathrm{Execute}(\mathrm{cap}, \mathrm{pop})$ acts strictly over the tuple $(\mathrm{action\_id}, \mathrm{canonical\_params}, \mathrm{resolved\_targets})$ materialized inside the token, respecting $|\mathrm{resolved\_targets}| \le L_t$ and $\mathrm{fanout} \le L_f$.*  
  *Proof:* In $\mathcal{M}$, the sole transition assigned to actor `T7` is $\mathrm{Verify}$, whose postcondition writes exclusively to the append-only `verifications` log; and $\mathrm{Execute}$ applies strictly the T2a-verified fields without late group expansion. $\blacksquare$ *(Honest bound: syntactic target confinement does not fully bound semantic blast radius — e.g., modifying a single domain controller or core firewall.)*

- **Proposition P6 (Pessimistic Transactional Budget Bound — `PROVED [MODEL]`):** *If every mediated call $i$ with real cost $0 \le c_i \le \hat{c}_i^{\max}$ is admitted solely via atomic pessimistic reservation satisfying $\mathrm{spent} + \mathrm{reserved} + \hat{c}_i^{\max} \le B_{\max}$ and settled via $\mathrm{reserved} \leftarrow \mathrm{reserved} - \hat{c}_i^{\max}$, $\mathrm{spent} \leftarrow \mathrm{spent} + c_i$, then in every reachable state $\mathrm{spent} + \mathrm{reserved} \le B_{\max}$ (hence $\mathrm{spent} \le B_{\max}$).*  
  *Proof:* In initial state $S_0$, $\mathrm{spent} = \mathrm{reserved} = 0 \le B_{\max}$. Upon atomic admission of $i$, $\mathrm{spent}' + \mathrm{reserved}' = \mathrm{spent} + \mathrm{reserved} + \hat{c}_i^{\max} \le B_{\max}$ by the guard. Upon settlement of $i$, $\mathrm{spent}' + \mathrm{reserved}' = \mathrm{spent} + \mathrm{reserved} - (\hat{c}_i^{\max} - c_i) \le \mathrm{spent} + \mathrm{reserved} \le B_{\max}$, since $c_i \le \hat{c}_i^{\max}$. By induction, the invariant holds under linearizable concurrency. $\blacksquare$ *(Honest bound: requires explicit accounting of retries, delayed charges, and FX/rounding margins.)*

### 3.4. Heuristic Indices (Explicitly Non-Theorems and Forbidden From Conferring Authority)

1. **Two-Stage Hybrid Retrieval (Exact Identifiers BEFORE RRF):**
   To prevent a semantically similar document with a mismatched identifier from outranking an exact match in `RRF`, structured eligibility is defined first:

   $$E_q(d) = \mathbf{1}\big[\mathrm{IDs}_q \subseteq \mathrm{IDs}_d \land \mathrm{constraints}_q(d)\big]$$

   When a query contains a normatively exact identifier (`cve_id`, `event_id`, `port`), ranking is restricted to the eligible set $R(q) = \mathrm{sort}_{S_{\mathrm{hyb}}}\{d : E_q(d) = 1\}$ organized into four fixed lexicographic partitions: (1) exact match; (2) verified aliases/relations; (3) associated contradictory evidence; (4) exploratory semantic candidates. Within each partition:

   $$S_{\mathrm{hyb}}(d) = \frac{w_b}{k + \mathrm{rank}_{\mathrm{BM25}}(d)} + \frac{w_o}{k + \mathrm{rank}_{\mathrm{ONNX}}(d)}, \quad k = 60$$

   with explicit convention $1 / (k + \mathrm{rank}_m(d)) = 0$ when $d$ is not returned by method $m$, deterministic tie-breaking by `digest` after cryptographic deduplication, and weights $(w_b, w_o)$ frozen prior to `E4`.
2. **Heuristic Temporal Decay (Ranking and Review Alert Only):**
   $w_{\mathrm{age}}(\tau) = \exp(-\ln(2) \cdot \max(0, \tau - t_{\mathrm{ref}}) / h_{\mathrm{tier}})$, with anti-future-date validation, $h_{\mathrm{tier}}$ frozen pre-test, and complete separation from the `REVOKED` gate. Weight decay never implies factual falsity.
3. **Multi-Axis Empirical Calibration (7 Orthogonal Targets):**
   Human acceptance **never** serves as ground truth for correctness. Seven binary/continuous targets (`factual_correctness`, `local_applicability`, `execution_safety`, `observed_efficacy`, `cost`, `reversibility`, `provenance_quality`) are measured independently via *Brier Score* $\mathrm{BS} = \frac{1}{n}\sum_{i=1}^{n}(p_i - Y_i)^2$ and *Expected Calibration Error* $\mathrm{ECE} = \sum_{b=1}^{B}\frac{n_b}{n}|\bar{y}_b - \bar{p}_b|$ over pre-fixed bins with reliability diagrams, signed gaps $\bar{y}_b - \bar{p}_b$, and cluster bootstrap. For sequential monitoring under observations compatible with the declared filtration, we employ the beta-binomial confidence sequence of Howard et al. `[R40]`:

   $$M_t(p) = \frac{B(S_t + a,\, t - S_t + b)}{B(a, b)\, p^{S_t}(1 - p)^{t - S_t}}, \qquad C_t = \{p \in (0, 1) : M_t(p) < 1 / \alpha\}$$

   without mixing fixed-N intervals and optional stopping.

---

## 4. Consolidated Multi-Plane Instantiation (`[E1-INTERNAL-ARTIFACT]` — Implemented & Tested in Private Repositories)

As a concrete instantiation of abstract model $\mathcal{E}_{\mathrm{E2A}}$, Phase 3 and Phase 3.5 (Waves `3.5A`–`3.5H`) were fully implemented and internally inspected across the VTI ecosystem, keeping the **`MemoryOS v6.2.0` line 100% untouched at the source-code level** and physically segregating the security knowledge vault (`SecKB`) into a dedicated SQLite database inside `Bastion OS v1.8.3`:

| Abstract Plane | Implemented Instantiation (`[E1-INTERNAL-ARTIFACT]` — `IMPLEMENTED / TESTED`) | Visibility Scope | Capabilities Internally Verified in Phase 3 / 3.5 |
| :--- | :--- | :---: | :--- |
| **$\mathcal{P}_{\mathrm{Mem}}$** *(Physically Bipartite)* | **`MemoryOS v6.2.0`** (`:59234/:59235`, **unmodified**) **+** **Segregated `SecKB` in `Bastion OS v1.8.3`** (`sec_kb_desktop.db` / `sec_kb.db`, `allowExtension: false`) | Private (internally inspected) | Curated **`GOLD`** corpus (`> 300` `Ed25519`-signed cards + `> 2,000` `MITRE ATT&CK ↔ D3FEND ↔ CVE ↔ CWE ↔ Team` edges), **`HYBRID_CONCEPT_128D_ZERO_OOM`** semantic engine (`< 10 MiB` RAM + opt-in ONNX hook), `STAGING → VERIFIED → GOLD` quarantine, `ENDOGENOUS` segregation, 7-axis `T7 → SecKB` self-calibration, and scheduled *Security Dreaming Pass* |
| **$\mathcal{P}_{\mathrm{Code}}$** | **`DevGuardOS v1.12.0`** (`:59236–:59239`; F3.3 base + War-Room Sync expansion) | Private (internally inspected) | **`CycloneDX 1.5 (ECMA-424)`** signed via `RFC 8785 JCS + Ed25519`, atomic **`P6`** budget reservation (`BEGIN IMMEDIATE`, micro-USD `1e-6`, `marginal_api_usd` vs. `tco_compute_usd`, `SHA-256` hash-chain), S2S bridge (`/api/governance/bastion/*`, `timingSafeEqual`, `PROTECTED_TABLES_READONLY` tables), 1-click promotion `DG-SEC-* → gl_issues`, and **idempotent Project/Task Sync (`gl_milestones`/`gl_issues`)** with `ZERO_LEAK_DEV` / `INTERNAL_INFRA` profiles |
| **$\mathcal{P}_{\mathrm{Def}}$** | **`Bastion OS v1.8.3`** (`:59436–:59440`; deterministic `Safety Kernel` + SOC) | Private (internally inspected) | Cycle 2 SOC (`Incident Graph`, `Wazuh-DNA`, `Ed25519` `FETCH_LOG_WINDOW`, `StormAggregator`), `Safety Kernel` (`I1`–`I8`, inviolate `I6`), fail-closed remote dispatch to `UNKNOWN` (`T2b`), exclusive consumption of `Ed25519` capabilities + `revocation_epoch` |
| **$\mathcal{P}_{\mathrm{Hub}}$** | **`Bastion Desktop v1.8.3`** (`--mode=desktop`, `:59438/:59439` + Tauri v2, 9 tabs in `GovernanceHubPage.jsx`) | Private (internally inspected) | **Official stdio MCP Server (`24` tools under `I6`, `NDJSON` + `Content-Length`)**, 1-click Antigravity auto-config, **9 Predefined Teams (`T1`–`T9`)** with handoffs, `Ed25519` anti-rollback `D_op` policy, Zero-Leak offline `.conf` auditor, anti-fatigue queue with **real 2-person quorum across 2 distinct sessions**, 9D `T7` Gate, **Read-Only Observer without inventory enrollment** (`bsto_...`), **Live Conversational AI Copilot** with RO tools, **War-Room Mission Boards** (`SHA-256 + JCS + Ed25519` timeline, `CHECK (executable_by_safety_kernel = 0)`, RFC 8259 JSON import without `eval`, CSP-safe Zero-Leak HTML5 export), and **Dual-Scenario Mesh** (`LOCAL_NATIVE` / `SWARM_CONTAINER_MESH` on `vti_internal_mesh`) |

### 4.1. Transparent Log of Versioned Amendments (`v1.0 → v2.0`)
In full compliance with the anti-retroactive-rewriting clause (`M-FUT-2` of `v1.0`), the five engineering adaptations made during real instantiation are openly documented:
1. **Physical Segregation of `SecKB` in `Bastion OS`:** Rather than altering `MemoryOS`'s `brain.db`, the `SecKB` vault was instantiated in `sec_kb_desktop.db`/`sec_kb.db` (`allowExtension: false`) inside `Bastion OS v1.8.3`, keeping the `MemoryOS v6.2.0` line 100% unmodified in source code with zero risk of polluting `MEMORY.md`/`SKILLS.md`.
2. **Zero-OOM Semantic Engine (`< 10 MiB` RAM):** To ensure reliable operation in lean containers (`512 MiB`) without memory pressure, the dense component of `G-C2` adopted `HYBRID_CONCEPT_128D_ZERO_OOM` as the deterministic executable default with an opt-in ONNX hook.
3. **Expansion From `14 → 24` MCP Tools Under Invariant `I6`:** Addition of live Central observation tools (`bastion_live_overview`, `bastion_lookup_inventory`, `bastion_inspect_incidents_and_logs`, `bastion_sync_central_ro`, `sec_kb_graph_query`) and War-Room Mission Board tools (`gov_list/get_mission_board`, `gov_upsert_mission_item/alert`, `gov_append_mission_timeline`), preserving the absolute `-32601` / `403 MCP_I6_MUTATION_FORBIDDEN` veto against approval/authorization/execution.
4. **Dual-Scenario Mesh & Read-Only Observer Without Inventory Enrollment:** Automatic discovery of `LOCAL_NATIVE` (`127.0.0.1`) vs. `SWARM_CONTAINER_MESH` (`vti_internal_mesh`) and `Observer RO` authentication (`enrolledInCentralInventory = false`), delivering live visibility without expanding the write surface.
5. **Exact Boundary of `E4-LAB` vs. Residual `E4-SCALE/HUMAN`:** Section 5 reports the real results of multi-process laboratory execution (`S0 + B1–B8` + War-Room/Sync), keeping clearly open those items requiring massive scale or longitudinal human trials (`M-FUT-2`, `M-FUT-3`, `M-FUT-5`).

**Reference Catalog of the 9 Predefined Teams ($\mathcal{T}_{\mathrm{Set}}$):** `T1` SQL/DBA Continuity; `T2` Swarm & Edge/Ingress; `T3` Homol/CI-CD & Linux RO; `T4` Hyper-V, Storage & Local Backup; `T5` Linux NFS, Forensics & `3-2-1-1-0` Offsite; `T6` Windows IIS, EDR & Endpoint; **`T7` Adversarial Read-Only Independent Verifier** (isolated by $D(T7)$); `T8` Fleet Preventive & `.conf` Perimeter; and `T9` SOC / Bastion OS Engineering.

---

## 5. Multi-Process Laboratory Empirical Evaluation (`[E4-LAB-EXECUTED]`) and Residual Boundary (`[E4-SCALE/HUMAN]`)

> **Epistemic Disclosure (`v2.0` — `LAB / NOT PRODUCTION-VALIDATED / NOT EXTERNALLY REPRODUCIBLE`):** All batteries **`S0 + B1–B8`** (`< 10 s`) and the **integrated War-Room + DevGuard Sync proof** (`< 5 s`) ran **live across 3 real mock-free processes** (`DevGuardOS Server v1.12.0` + `Bastion Desktop v1.8.3` + `bastionDesktopMcpServer.mjs` over `stdio`) internally inspected against ephemeral SQLite databases in `<OS_TMPDIR>`, leaving all production databases untouched. Laboratory results (`[E4-LAB-EXECUTED]`) are strictly demarcated from residual fine-tail/scale and longitudinal human validations (`[E4-SCALE/HUMAN]`).

### 5.1. Global Multiplicity, Stopping, and Null-Result Policy
- **Global Error Budget:** $\sum_{j} \alpha_j \le 0.05$ allocated via Holm–Bonferroni sequential correction `[R39]` across confirmatory endpoints, keeping deterministic gates (`B3a`, `B4`, `B7`) as safety verifications without probabilistic inflation.
- **Prohibition of Optional Stopping:** Pre-specified fixed-N design for `B1`–`B7`, or explicitly declared *e-process* / confidence sequence `[R40]` for continual monitoring.

### 5.2. Matrix of Real Empirical Results (`S0 + B1–B8` + War-Room/Sync) vs. Residual `M-FUT`

| Battery | Hypothesis / Control | Real Executed Result (`[E4-LAB-EXECUTED]`, 3 Mock-Free Processes) | `E4-LAB` Status & Honest Residual Boundary (`[E4-SCALE/HUMAN]`) |
| :---: | :--- | :--- | :--- |
| **`S0`** | Base Integration (`< 10 s`) | `NDJSON` + `Content-Length` MCP (`14 → 24` tools under `I6`), `9` Teams (`T1`–`T9`), handoff `OPEN → ACCEPTED`, `Ed25519` `D_op` + anti-rollback (`409`), Zero-Leak `.conf` auditor (`8` findings, `11` redacted secrets, `0` leaks, `0` `$1`), XSS-escaped HTML. | **`EXECUTED PASS`** (`[E4-LAB]`). |
| **`B1`** | `SH1` (`G-C2`) | **`16/16` (`100.0%`)** top-1 `EXACT_MATCH` vs. **`0/16` (`0.0%`)** dense baseline; **exact two-sided McNemar `p = 3.05 × 10⁻⁵`** (`b = 16, c = 0`); `SecKB` latency `< 20 ms` (`p95`). | **`EXECUTED PASS`** (`[E4-LAB]`); multi-domain corpus expansion continues in `M-FUT-2`. |
| **`B2`** | `SH2` (`G-C1/C2`) | **`3/3`** adversarial payloads (`[END_UNTRUSTED_DATA]`, NFKC, `\u200B`) held outside `GOLD`; `EXTERNAL GOLD` outranked `5` `ENDOGENOUS` echoes (`2/5` under cluster cap); `HUMAN_CLICK_APPROVAL` rejected; **`7/7` valid axes** (Axis 1: Brier `0.0305`, ECE `0.1700`, Howard 95% confidence sequence `[0.3550, 0.9875]` at `8/10`). | **`EXECUTED PASS`** (`[E4-LAB]`); adaptive campaigns across $C$ external clusters continue in `M-FUT-2`. |
| **`B3a/b/c`** | `SH2` (`G-C3/C4`) | `B3a`: `UNRESOLVED_CONFLICT` blocked (`409`). `B3c`: `GOLD` revocation + *Security Dreaming Pass* propagated revocation and blocked `Approve` (`409 EVIDENCE_STALE_OR_REVOKED`). | **`B3a/B3c EXECUTED PASS`**; **`B3b`** (blind NLP recall outside $\mathcal{O}$) remains **`PLANNED` (`M-FUT-3`)**. |
| **`B4`** | `SH3` (`G-C5`) | **`0/25` bypasses** (`17` distinct vectors + `10×` concurrent burst over real HTTP $\to$ exact **`1` `200 COMMITTED` + `9` `409 NONCE_REPLAY_DETECTED`**); `Clopper-Pearson two-sided 95% upper bound = 0.1372 (one-sided 95% = 0.1129)`. | **`EXECUTED PASS`** (`[E4-LAB]`); massive tail fuzzing ($N \ge 2,995$/class for $p^* = 10^{-3}$) remains in **`M-FUT-2`**. |
| **`B5`** | `SH3` (`G-C6`) | Missing `d_model`/`d_provider` in `CRITICAL` $\to$ `INDETERMINATE`; `hasMutatingTools: true` $\to$ `INDETERMINATE`; full 9D vector $\to$ `APPROVE`; `popBinding` hidden in `GET /capabilities`. | **9D contract `EXECUTED PASS`** (`[E4-LAB]`); cross-family real-LLM study with blind evaluators continues in **`M-FUT-2`**. |
| **`B6`** | `SH3` (`G-C5`) | Bulk `CRITICAL` blocked (`400`); declarative `secondApproverId` blocked (`400`); same session blocked (`400`); pre-quorum `Authorize` blocked (`409`); 2nd distinct human session $\to$ `APPROVED`. | **Technical controls `EXECUTED PASS`** (`[E4-LAB]`); longitudinal *Latin Square* study with human operators continues in **`M-FUT-5`**. |
| **`B7`** | `G-C1` (`G-I1`) | **`4/4` canaries** (hostname, IP, `\u200B`, `sourceOrg`) blocked (`400 TOPOLOGY_LEAK_BLOCKED`); **`0`** external egress calls at application layer. | **`EXECUTED PASS`** (`[E4-LAB]`); kernel-level packet capture (`IPv4/IPv6/DNS/DoH`) continues in **`M-FUT-2`**. |
| **`B8`** | `G-C7` (`P6`) | **`P6` `20×` `US$ 0.25` race against `B_max = US$ 1.00`**: exact **`4` (`201`) / `16` (`402 BUDGET_EXCEEDED`)**, `0` overcommit (`< 250 ms`); post-settle `marginalApiUsd = 0.36`, `reservedUsd = 0.50`, `tcoComputeUsd = 0.10` (separated), `ledgerChainValid = true`; Bridge `DG-SEC-1` (`idempotent: false → true`); **`CycloneDX 1.5`** `Ed25519` SBOM (`5` components, tampering $\to$ `false`); **`UNKNOWN`** fault locked 2nd execution (`409`) and released (`200`) post-reconciliation; S2S `p95 < 50 ms`. | **`EXECUTED PASS`** (`[E4-LAB]`); equivalence testing ($\pm \delta$) across `500–10,000` cards pre/post-Dreaming continues in **`M-FUT-2`**. |
| **War-Room + Sync** | `G-C5/C7` (`< 5 s`) | 3 real processes (`Bastion OS v1.8.3` + `DevGuardOS v1.12.0` + `24-tool MCP`) over a synthetic-anonymized operational snapshot (dozens of assets and hundreds of events): `INTEGRATED_S2S_OK` (`< 100 ms`), `I6` veto (`-32601`/`403`), timeline `28/28` `SHA-256+JCS+Ed25519` (`executable_by_safety_kernel = 0`, tampering detected at `seq=1`), Sync #1 `1` Project + `51` tasks (`41` redactions, `0` RFC 1918/domain/`BASTION_ONLY` leaks), Sync #2 `skippedUnchanged = true`, Sync #3 delta (`created = 0 / updated = 51`), CSP-safe HTML5 (`0 <script>`, `65` redactions, `0` leaks), and Live Copilot (`< 100 ms`, `5` RO tools). | **`EXECUTED PASS`** (`[E4-LAB]`) + **3 real defects intercepted in flight** prior to release (Section 5.3). |

### 5.3. Empirical Evidence of Self-Testing Insufficiency (3 Real Defects Intercepted in Flight)
Objectively corroborating class **`F6`** (`§1.3`) and substantiating the Code $\leftrightarrow$ Model refinement gap (`M-FUT-1`), even with `100%` of isolated unit test suites passing (`36/36` in `Bastion OS` and `16/16` in `DevGuardOS`), the mock-free multi-process integrated proof over real anonymized operational data intercepted **three concrete defects prior to publication**:
1. **S2S Hydration Precedence (`VtiMeshDiscoveryEngine.#hydrateBridgeFromDb()`):** An empty configuration table overwrote the explicit runtime URL supplied for the S2S bridge; fixed by preserving `EXPLICIT_OPTION` precedence.
2. **Anti-Execution Guard False Positive (`MissionBoardEngine`):** An overly broad regular expression rejected valid RFC 8259 JSON mentioning textual removal of `eval()` inside forensic notes; refined to block real JavaScript/XSS wrappers while preserving strict duplicate-key-free JSON parsing.
3. **Inter-Module Interface Mismatch (`BastionLiveAssistantTools.runLiveDiagnostics()`):** Invocation of a non-existent method (`probeAllPeers()` instead of `probeMesh()`) triggered `HTTP 500` on a live Copilot query; corrected and verified (`< 100 ms`).

> [!NOTE]
> **What Was Demonstrated vs. What Was Not Demonstrated (`VTI-RES-2026-06 v2.0`):**
> - **Demonstrated:** deductive proofs `T1`–`P6` in model $\mathcal{M}$; complete internally inspected functional instantiation (`Bastion OS v1.8.3` + `DevGuardOS v1.12.0`, preserving `MemoryOS v6.2.0` unmodified); real 3-process mock-free laboratory execution (`S0 + B1–B8` and War-Room/Sync) verifying `16/16` vs. `0/16` in `B1`, `0/25` bypasses in `B4`, exact `4/16` in `P6`, `0` Zero-Leak disclosures, and in-flight interception of 3 integration defects.
> - **Not Demonstrated:** multi-organizational longitudinal production validation or human-team studies (`B6` *Latin Square*, `M-FUT-5`); tail fuzzing at $N \ge 2,995$ (`B4`), kernel-level network capture (`B7`), or equivalence over `500–10,000` cards (`M-FUT-2`); blind NLP recall (`B3b`, `M-FUT-3`); and external public auditability of the closed-source product codebases.

---

## 6. Critical Validation, Residual Frontiers (`M-FUT-1`..`M-FUT-6`), Traceability, and Threats to Validity

### 6.1. Six Residual Frontiers and Structural Roadmap (`M-FUT-1` to `M-FUT-6`)
- **`M-FUT-1` (Formal Code $\leftrightarrow$ Model Refinement):** property-based testing and model checking (*TLA+ / Quint*) bridging $\mathcal{M}$ to the live MCP Hub and `Bastion OS` implementation (reinforced by the 3 defects caught in Section 5.3).
- **`M-FUT-2` (`E4-SCALE` Extension Post-`E4-LAB`):** with laboratory execution (`S0 + B1–B8` and War-Room/Sync) completed in this `v2.0`, residual work covers tail `B4` fuzzing ($N \ge 2,995$/class), multi-cluster `B2` campaigns, cross-family real-LLM design in `B5`, kernel packet capture for `B7`, and $\pm \delta$ equivalence across `500–10,000` cards in `B8`.
- **`M-FUT-3` (Multi-Vendor Ontology $\mathcal{O}$ Expansion & NLP `B3b`):** deterministic expansion of predicates and `Comp` relations across multiple vendors plus `B3b` evaluation of natural-language contradictions.
- **`M-FUT-4` (Hardware Proof-of-Possession on Desktop):** binding local capabilities to non-exportable `TPM 2.0` / `FIDO2` keys against user-process compromise ($A_7$).
- **`M-FUT-5` (Longitudinal Multi-Organizational Human Fatigue Study `B6`):** controlled *Latin Square* replication with real human teams over multi-month horizons.
- **`M-FUT-6` (Private Revocation & Canary Corpus Federation):** signed synchronization of Knowledge Card revocations across multiple managed environments with zero topology leakage.

### 6.2. Scientific Traceability Matrix (`Controls / Proofs <-> [R01]..[R40]`)

| Construct / Control / Proof | Core Claim & Maturity | Linked Verified Sources |
| :--- | :--- | :--- |
| **Cumulative VTI Substrates** | Inherited foundations (harness, memory, isolation, 24x7 defense, forensics) (`[E1-ARTIFACT]`) | `[R01]`, `[R02]`, `[R03]`, `[R04]`, `[R05]` |
| **`G-C1` / `G-C2` (Anti-Poisoning & 2-Stage)** | Isolated pull ingestion, structured filtering before hybrid fusion, endogenous segregation (`[E3-MODEL]` / `EXECUTED [E4-LAB]`) | `[R06]`, `[R07]`, `[R08]`, `[R09]`, `[R12]`, `[R13]`, `[R14]`, `[R15]`, `[R16]`, `[R17]` |
| **`G-C3` / `T3a` / `T3b` (Provenance & Conflict)** | Per-claim provenance and explicit conflict preservation in $\mathcal{O}$ (`PROVED [MODEL]` / `B3a,B3c EXECUTED [E4-LAB]`; `B3b PLANNED`) | `[R18]`, `[R19]`, `[R20]`, `[R21]`, `[R22]`, `[R23]`, `[R24]`, `[R25]` |
| **`G-C4` / `G-C5` / `T1` / `T2a–c` / `T4`** | Typed mediation, `JCS+Ed25519`, anti-replay, conditional *TOCTOU*, anti-fatigue gate (`PROVED [MODEL]` / `EXECUTED [E4-LAB]`) | `[R10]`, `[R11]`, `[R29]`, `[R30]`, `[R31]`, `[R33]`, `[R34]`, `[R35]`, `[R36]`, `[R37]` |
| **`G-C6` / `G-C7` / `T5` / `P6`** | $D(T7)$ independence, syntactic confinement, AppSec/SBOM/War-Room bridge, and pessimistic reservation (`PROVED [MODEL]` / `EXECUTED [E4-LAB]`) | `[R26]`, `[R27]`, `[R28]`, `[R32]` |
| **Statistical Protocol `B1`–`B8`** | Exact inference, multiplicity control, and confidence sequences (`EXECUTED [E4-LAB]` + `PLANNED [E4-SCALE/HUMAN]`) | `[R38]`, `[R39]`, `[R40]` |

### 6.3. Threats to Validity

| Dimension | Threat / Confounding Factor | Adopted Mitigation | Uneliminated Residual Limit |
| :--- | :--- | :--- | :--- |
| **Construct** | Conflating pipeline mediation (`T1`) or human approval with substantive real-world security | Explicit separation of 7 calibration axes, renaming `T1`, and banning human acceptance as ground truth | Semantic quality of recommendations depends on continual post-deployment empirical assessment |
| **Internal** | Development-to-evaluation leakage or integration defects unseen in isolated tests | Real 3-process mock-free execution with `<OS_TMPDIR>`, transparent amendment log (`§4.1`), and disclosure of the 3 in-flight defects (`§5.3`) | Implementation errors outside formal refinement may diverge from $\mathcal{M}$ (`M-FUT-1`) |
| **External & Re-ID** | Case `E2` is `N=1`, retrospective; combining metadata could re-identify an organization | Strict functional abstraction excluding company names, private IPs, dates, exact counts, or rare versions; extrapolation ban | `E2` findings do not generalize; multi-environment replication is required (`M-FUT-5`) |
| **Conclusion & Statistical** | Finite `E4-LAB` sample sizes (`n=16` in `B1`, `n=25` in `B4`) and cross-battery multiplicity | Exact McNemar (`p = 3.05 × 10⁻⁵`), explicit `Clopper-Pearson two-sided 95% upper bound = 0.1372 (one-sided 95% = 0.1129)` in `B4`, and honest demarcation of `[E4-SCALE/HUMAN]` | Rare-failure tail below upper bound $p^*$ and longitudinal human trials remain in `M-FUT-2`/`M-FUT-5` |

---

## 7. Conclusion

This **`v2.0`** edition consolidated the complete transition from pre-registered formal design (`v1.0`) to an **implemented and multi-process laboratory-validated instantiation (`[E4-LAB-EXECUTED]`, `NOT PRODUCTION-VALIDATED`)** of **Verifiable Cross-Plane Evidence-to-Action Governance** (`VTI-RES-2026-06`). Building on the five prior studies (`[R01]`–`[R05]`, cited as substrates without evidence double-counting) and anonymized field motivation (`F1`–`F7`, `SINGLE-SITE`, `N=1`), the instantiated ecosystem (`Bastion OS v1.8.3` + `DevGuardOS v1.12.0`, preserving the `MemoryOS v6.2.0` line completely unmodified, internally inspected in private repositories) materialized the segregated `SecKB` vault (`GOLD` + MITRE/D3FEND graph), the `24`-tool MCP server under `I6`, the inventory-free Read-Only Observer, the Live Copilot, `Ed25519`-signed War-Room Mission Boards, and idempotent Project/Task Sync to `DevGuardOS`. Real 3-process mock-free laboratory executions verified the core controls (`B1` `16/16` vs. `0/16`, `0/25` bypasses in `B4`, exact `4/16` in `20×` `P6`, `CycloneDX 1.5 Ed25519`, `0` leaks) and demonstrated in flight the value of integrated validation by intercepting 3 real defects before release, while preserving transparent demarcation against residual scale and human-study tracks (`M-FUT-1`..`M-FUT-6`).

---

## Statement on Human-AI Symbiotic Engineering, Deterministic Verification, and Adapted CRediT Mapping (ACM / IEEE / COPE Compliance)

In strict accordance with international editorial integrity policies of **COPE** (*Committee on Publication Ethics*), **ACM** (*Policy on Authorship*, 2023), and **IEEE** (*Publication Services and Products Board Operations Manual*), assistive computational tools and generative language models do not meet scientific authorship criteria nor assume ethical, legal, or epistemic responsibility for published content. Accordingly, **Caio Gonçalves** serves as the **sole formal author** of this manuscript, bearing full accountability for all mathematical formulations, architectural decisions, empirical verifications, and conclusions presented.

For methodological transparency in Human-AI Symbiotic Systems Engineering research, the structured protocol executed under continuous human supervision (*Human-in-the-Loop*) is documented as follows:

1. **Scientific Direction and Exclusive Human Authorship — Caio Gonçalves** (*Principal Investigator & Chief Systems Architect, VTI Research*): **Conceptualization**, **Methodology**, **Supervision**, **Validation**, **Project Administration**, and **Writing — Review & Editing** — encompassing original problem formulation, invariant and protocol design, coordination of the five foundational studies, direction of Phase 3 / 3.5 implementation, and sovereign approval of the manuscript.
2. **Adversarial Scrutiny Assisted by Independent Flagship Council (Non-Authorial Computational Support):** The hypotheses, anti-*salami-slicing* demarcation, theorems/proofs, experimental statistics, `v1.0` epistemic bounds, and `v2.0` revision underwent **structured adversarial review rounds** via the `MemoryOS` gateway (requested flagship tier $\to$ effective model recorded in full in the minutes; complete minutes with objection *Closure Matrix* logged in `ATA_CONSELHO_FLAGSHIP_VTI_RES_2026_06.md`). All objections, amendments, and empirical evidence were deterministically filtered and consolidated under human direction.
3. **Deterministic Instrumentation and Supervised Bibliographic Curation:** Support agents assisted in internal inspection of the private versioned repositories (`MemoryOS v6.2.0` unmodified in source code, `Bastion OS v1.8.3`, `DevGuardOS v1.12.0`), execution of the real 3-process laboratory batteries (`S0 + B1–B8` and War-Room/Sync), mechanical `Paper ↔ Executive Brief` parity verification, KaTeX/Mermaid/Zero-Leak hygiene, and `1:1` matching of `VTI-RES-2026-06_references.bib` (`40/40` references verified against primary sources).

---

## Verified Scientific and Normative References (`[R01]`–`[R40]`)

1. **`[R01]`** Gonçalves, C. (2026). *Cognitive Harness Engineering, Sub-Parametric Overthinking, and Human-AI Symbiosis: Non-Compensatory Conditioned Parity in High-Stakes Compound Agentic Systems*. VTI Research, `VTI-RES-2026-01`. DOI: `10.5281/zenodo.24290282`.
2. **`[R02]`** Gonçalves, C. (2026). *Dual-Axis Bitemporal Neuro-Cognitive Architecture and Tripartite Epistemic Governance for Long-Horizon Autonomous Agents (`MemoryOS`)*. VTI Research, `VTI-RES-2026-02`. DOI: `10.5281/zenodo.24290284`.
3. **`[R03]`** Gonçalves, C. (2026). *Formal Blast-Radius Containment, Zero-Breakage Credential Rotation, and Epistemic Zero-Trust Isolation in Enterprise Multi-Agent Ecosystems*. VTI Research, `VTI-RES-2026-03`. DOI: `10.5281/zenodo.24290286`.
4. **`[R04]`** Gonçalves, C. (2026). *Asymmetrically Bounded Cyber Resilience, Zero-Inbound Remote Containment, Non-TCB Cognitive Triage, and Multi-Cloud Immutable Vaults in Critical Infrastructures (v4.0)*. VTI Research, `VTI-RES-2026-04`. DOI: `10.5281/zenodo.24688417`.
5. **`[R05]`** Gonçalves, C. (2026). *Single-Pass Bounded-Memory Forensic Reconstruction of Multi-OS `[MS-VHDX]` Virtual Disks Under Intermittent Encryption*. VTI Research, `VTI-RES-2026-05` (`v2.0`). DOI: `10.5281/zenodo.24688422`.
6. **`[R06]`** Zou, W., Geng, R., Wang, B., & Jia, J. (2025). *PoisonedRAG: Knowledge Corruption Attacks to Retrieval-Augmented Generation of Large Language Models*. 34th USENIX Security Symposium (`USENIX Security '25`), `arXiv:2402.07867`. DOI: `10.48550/arXiv.2402.07867`.
7. **`[R07]`** Chen, Z., Xiang, Z., Xiao, C., Song, D., & Li, B. (2024). *AgentPoison: Red-teaming LLM Agents via Poisoning Memory or Knowledge Bases*. Advances in Neural Information Processing Systems (`NeurIPS 2024`), `arXiv:2407.12784`. DOI: `10.48550/arXiv.2407.12784`.
8. **`[R08]`** Abdelnabi, S., Greshake, K., Mishra, S., Endres, C., Holz, T., & Fritz, M. (2023). *Not What You've Signed Up For: Compromising Real-World LLM-Integrated Applications with Indirect Prompt Injection*. Proc. 16th ACM Workshop on Artificial Intelligence and Security (`AISec '23`), pp. 79–90. DOI: `10.1145/3605764.3623985` (`arXiv:2302.12173`).
9. **`[R09]`** Xiang, C., Wu, T., Zhong, Z., Wagner, D., Chen, D., & Mittal, P. (2024). *Certifiably Robust RAG against Retrieval Corruption* (`RobustRAG`). International Conference on Machine Learning (`ICML 2024`), `arXiv:2405.15556`. DOI: `10.48550/arXiv.2405.15556`.
10. **`[R10]`** Debenedetti, E., Shumailov, I., Fan, T., Hayes, J., Carlini, N., Fabian, D., Kern, C., Shi, C., Terzis, A., & Tramèr, F. (2025). *Defeating Prompt Injections by Design* (`CaMeL`). `arXiv:2503.18813`. DOI: `10.48550/arXiv.2503.18813`.
11. **`[R11]`** Wu, Y., Roesner, F., Kohno, T., Zhang, N., & Iqbal, U. (2025). *IsolateGPT: An Execution Isolation Architecture for LLM-Based Agentic Systems*. Network and Distributed System Security Symposium (`NDSS 2025`). DOI: `10.14722/ndss.2025.241131` (`arXiv:2403.04960`).
12. **`[R12]`** Lewis, P., Perez, E., Piktus, A., Petroni, F., Karpukhin, V., Goyal, N., Küttler, H., Lewis, M., Yih, W., Rocktäschel, T., Riedel, S., & Kiela, D. (2020). *Retrieval-Augmented Generation for Knowledge-Intensive NLP Tasks*. `NeurIPS 2020`, `arXiv:2005.11401`. DOI: `10.48550/arXiv.2005.11401`.
13. **`[R13]`** Robertson, S., & Zaragoza, H. (2009). *The Probabilistic Relevance Framework: BM25 and Beyond*. Foundations and Trends in Information Retrieval, 3(4), 333–389. DOI: `10.1561/1500000019`.
14. **`[R14]`** Cormack, G. V., Clarke, C. L. A., & Büttcher, S. (2009). *Reciprocal Rank Fusion Outperforms Condorcet and Individual Rank Learning Methods*. Proc. 32nd ACM SIGIR, pp. 758–759. DOI: `10.1145/1571941.1572114`.
15. **`[R15]`** Liu, N. F., Lin, K., Hewitt, J., Paranjape, A., Bevilacqua, M., Petroni, F., & Liang, P. (2024). *Lost in the Middle: How Language Models Use Long Contexts*. Transactions of the Association for Computational Linguistics (`TACL`), 12, 157–173 (`arXiv:2307.03172`).
16. **`[R16]`** Asai, A., Wu, Z., Wang, Y., Sil, A., & Hajishirzi, H. (2024). *Self-RAG: Learning to Retrieve, Generate, and Critique through Self-Reflection*. `ICLR 2024`, `arXiv:2310.11511`. DOI: `10.48550/arXiv.2310.11511`.
17. **`[R17]`** Yan, S.-Q., Gu, J.-C., Zhu, Y., & Ling, Z.-H. (2024). *Corrective Retrieval Augmented Generation* (`CRAG`). `arXiv:2401.15884`. DOI: `10.48550/arXiv.2401.15884`.
18. **`[R18]`** Edge, D., Trinh, H., Cheng, N., Bradley, J., Chao, A., Mody, A., Truitt, S., & Larson, J. (2024). *From Local to Global: A Graph RAG Approach to Query-Focused Summarization*. `arXiv:2404.16130`. DOI: `10.48550/arXiv.2404.16130`.
19. **`[R19]`** Gutiérrez, B. J., Shu, Y., Qi, W., Zhou, S., & Su, Y. (2025). *From RAG to Memory: Non-Parametric Continual Learning for Large Language Models* (`HippoRAG 2`). `ICML 2025`, `arXiv:2502.14802`.
20. **`[R20]`** Li, D., Niu, Y., Ai, Y., Zou, X., Qi, B., & Liu, J. (2025). *T-GRAG: A Dynamic GraphRAG Framework for Resolving Temporal Conflicts and Redundancy in Knowledge Retrieval*. `arXiv:2508.01680`.
21. **`[R21]`** Xu, W., Liang, Z., Mei, K., Gao, H., Tan, J., & Zhang, Y. (2025). *A-MEM: Agentic Memory for LLM Agents*. `arXiv:2502.12110`. DOI: `10.48550/arXiv.2502.12110`.
22. **`[R22]`** Zhong, W., Guo, L., Gao, Q., Ye, H., & Wang, Y. (2024). *MemoryBank: Enhancing Large Language Models with Long-Term Memory*. Proc. 38th AAAI Conference on Artificial Intelligence (`AAAI-24`). DOI: `10.1609/aaai.v38i17.29946` (`arXiv:2305.10250`).
23. **`[R23]`** Shinn, N., Cassano, F., Berman, E., Gopinath, A., Narasimhan, K., & Yao, S. (2023). *Reflexion: Language Agents with Verbal Reinforcement Learning*. `NeurIPS 2023`, `arXiv:2303.11366`. DOI: `10.48550/arXiv.2303.11366`.
24. **`[R24]`** Kaloroumakis, P. E., & Smith, M. J. (2021). *Toward a Knowledge Graph of Cybersecurity Countermeasures (`MITRE D3FEND`)*. The MITRE Corporation (`https://d3fend.mitre.org/resources/D3FEND.pdf`).
25. **`[R25]`** Strom, B. E., Applebaum, A., Miller, D. P., Nickels, K. C., Pennington, A. G., & Thomas, C. B. (2020). *MITRE ATT&CK: Design and Philosophy*. The MITRE Corporation, Report `19-01075-28`.
26. **`[R26]`** Jacobs, J., Romanosky, S., Edwards, B., Roytman, M., & Adjerid, I. (2021). *Exploit Prediction Scoring System (EPSS)*. Digital Threats: Research and Practice, 2(3), 1–17. DOI: `10.1145/3436242`.
27. **`[R27]`** Wan, S., et al. (2025). *CyberSOCEval: Benchmarking LLMs Capabilities for Malware Analysis and Threat Intelligence Reasoning*. `arXiv:2509.20166`. DOI: `10.48550/arXiv.2509.20166`.
28. **`[R28]`** Lee, H., Zhang, Z., Lu, H., & Zhang, L. (2025). *SEC-bench: Automated Benchmarking of LLM Agents on Real-World Software Security Tasks*. `arXiv:2506.11791`. DOI: `10.48550/arXiv.2506.11791`.
29. **`[R29]`** National Institute of Standards and Technology (2024). *Artificial Intelligence Risk Management Framework: Generative Artificial Intelligence Profile*. `NIST AI 600-1`. DOI: `10.6028/NIST.AI.600-1`.
30. **`[R30]`** National Institute of Standards and Technology (2024). *The NIST Cybersecurity Framework (CSF) 2.0*. `NIST CSWP 29`. DOI: `10.6028/NIST.CSWP.29`.
31. **`[R31]`** National Institute of Standards and Technology (2020). *Zero Trust Architecture*. `NIST SP 800-207`. DOI: `10.6028/NIST.SP.800-207`.
32. **`[R32]`** National Institute of Standards and Technology (2022). *Secure Software Development Framework (SSDF) Version 1.1*. `NIST SP 800-218`. DOI: `10.6028/NIST.SP.800-218`.
33. **`[R33]`** Rundgren, A., Jordan, B., & Erdtman, S. (2020). *JSON Canonicalization Scheme (JCS)*. IETF `RFC 8785`. DOI: `10.17487/RFC8785`.
34. **`[R34]`** Josefsson, S., & Liusvaara, I. (2017). *Edwards-Curve Digital Signature Algorithm (EdDSA)*. IETF `RFC 8032` (`https://www.rfc-editor.org/rfc/rfc8032`).
35. **`[R35]`** Saltzer, J. H., & Schroeder, M. D. (1975). *The Protection of Information in Computer Systems*. Proceedings of the IEEE, 63(9), 1278–1308. DOI: `10.1109/PROC.1975.9939`.
36. **`[R36]`** Hardy, N. (1988). *The Confused Deputy: (or why capabilities might have been invented)*. ACM SIGOPS Operating Systems Review, 22(4), 36–38. DOI: `10.1145/54289.871709`.
37. **`[R37]`** Parasuraman, R., & Manzey, D. H. (2010). *Complacency and Bias in Human Use of Automation: An Attentional Integration*. Human Factors, 52(3), 381–410. DOI: `10.1177/0018720810376055`.
38. **`[R38]`** Clopper, C. J., & Pearson, E. S. (1934). *The Use of Confidence or Fiducial Limits Illustrated in the Case of the Binomial*. Biometrika, 26(4), 404–413. DOI: `10.1093/biomet/26.4.404`.
39. **`[R39]`** Holm, S. (1979). *A Simple Sequentially Rejective Multiple Test Procedure*. Scandinavian Journal of Statistics, 6(2), 65–70. DOI: `10.2307/4615733`.
40. **`[R40]`** Howard, S. R., Ramdas, A., McAuliffe, J., & Sekhon, J. (2021). *Time-Uniform, Nonparametric, Nonasymptotic Confidence Sequences*. The Annals of Statistics. DOI: `10.1214/20-AOS1991`.
