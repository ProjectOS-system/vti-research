# Governança Verificável *Evidence-to-Action* e Aprendizado Contínuo de Segurança em Plataformas Agênticas (Fase 3)

**Série Documental:** VTI Research — Dossiê Executivo Autônomo (`VTI-RES-2026-06`)  
**Autor:** **Caio Gonçalves** — *Principal Investigator & Chief Systems Architect, VTI Research (VTI, Brazil)* (https://projectos-system.github.io/vti-research/)  
**Data de Publicação:** Novembro de 2026 — Edição `v2.0` (Instanciação Consolidada `Bastion OS v1.8.3` / `DevGuardOS v1.12.0` + Validação Empírica `E4-LAB` Executada)  
**DOI Zenodo (`v2.0`):** [10.5281/zenodo.24688424](https://doi.org/10.5281/zenodo.24688424)  
**Público-Alvo:** Conselhos de Administração, Diretorias Executivas (CEO / CTO / CIO), Lideranças de Segurança e Continuidade (CISO / BCM), Comitês de Risco e Arquitetura  
**Escopo Formal do Ecossistema:** $\mathcal{E}_{\mathrm{E2A}} = (\mathcal{P}_{\mathrm{Mem}}, \mathcal{P}_{\mathrm{Code}}, \mathcal{P}_{\mathrm{Def}}, \mathcal{P}_{\mathrm{Hub}}, \mathcal{O}, \mathcal{K}, \mathcal{T}_{\mathrm{Set}}, \mathcal{L}_{\mathrm{Chan}}, B_{\max})$  
**Nota de Confidencialidade, Prevenção de Reidentificação e Estratificação Epistêmica (`E1`–`E4`):** *Este dossiê constitui publicação executiva exclusivamente da VTI Research, sem qualquer menção a empresas terceiras, sistemas proprietários externos ou situações corporativas particulares. A anonimização retira integralmente as dimensões identificáveis da experiência real de campo (`[E2-CASE]`, `SINGLE-SITE`, `N=1`), abstraindo-a para sustentar o arcabouço teórico que confere validade e integridade às ações realizadas. Esta edição `v2.0` reporta a instanciação implementada e inspecionada internamente em repositórios privados (`Bastion OS v1.8.3`, `DevGuardOS v1.12.0`, `MemoryOS v6.2.0` mantido sem alterações de código-fonte — `NOT EXTERNALLY REPRODUCIBLE` na base fechada) e os resultados reais das execuções multi-processo em laboratório (`[E4-LAB-EXECUTED]` — `LAB / NOT PRODUCTION-VALIDATED`), mantendo separação estrita frente às validações residuais de escala/estudo humano (`[E4-SCALE/HUMAN]` em `M-FUT`).*

---

## 1. O Dilema Estratégico e o Quadro Honesto de Maturidade

Organizações que operam infraestrutura híbrida enfrentam hoje dois paradoxos simultâneos:
1. **Paradoxo da Velocidade vs. Envenenamento do Conhecimento:** agentes de IA conectados a literatura recente de cibersegurança (papers, `MITRE ATT&CK`/`D3FEND`, `NIST CSF 2.0`, `CISA KEV`) ampliam a capacidade de antecipar ameaças, mas estudos primários (`PoisonedRAG`, `AgentPoison`, *Indirect Prompt Injection*) demonstram que poucas entradas maliciosas em bases vetoriais bastam para manipular recomendações agênticas.
2. **Paradoxo da Automação vs. Complacência Humana:** delegar execução direta à IA viola a *Trusted Computing Base* (TCB), enquanto exigir aprovações em lote sem proteções contra fadiga converte a supervisão humana em um clique meramente cerimonial (*automation bias*).

**Tese Executiva:** apoiando-se nos cinco estudos anteriores da série `VTI-RES-2026-01`..`05` como substratos pré-existentes — e sem republicá-los como novidade —, `VTI-RES-2026-06` define a **Governança Verificável *Evidence-to-Action* Cross-Plane**: uma camada formal que separa aquisição de conhecimento externo, inferência analítica, aprovação humana anti-fadiga, verificação independente (`T7`) e execução sob capacidades criptográficas vinculadas ao plano.

### 1.1. Quadro de Maturidade: O Que Está Implementado e Validado (`v2.0`) vs. Residual (`M-FUT`)

| Elemento da Fase 3 / 3.5 | Selo de Maturidade | Escopo Exato (Sem Extrapolação) |
| :--- | :---: | :--- |
| **Instanciação (`Bastion OS v1.8.3` + `DevGuardOS v1.12.0` + `MemoryOS v6.2.0`)** | `IMPLEMENTED / TESTED` (`[E1-INTERNAL-ARTIFACT]`) | Repositórios privados inspecionados internamente (`MemoryOS v6.2.0` sem alterações): `SecKB` (`GOLD` + grafo MITRE/D3FEND), `24` tools MCP (`I6`), Observer RO, Copiloto Vivo, War-Room Mission Boards `Ed25519`, Sync Projetos/Tarefas e Malha Dual-Cenário |
| **Motivação Operacional de Campo (`F1`–`F7`)** | `OBSERVED — SINGLE-SITE N=1` (`[E2-CASE]`) | Caso retrospectivo anonimizado cobrindo 7 classes reais (incluindo `F7`: duplo fator credencial não-TI + VPN EOL sem MFA $\to$ redução de superfície sob Zero Trust completo); **não estima prevalência populacional nem duplica evidência de `-04`/`-05`** |
| **Garantias `T1`, `T2a–c`, `T3a–b`, `T4`, `T5`, `P6`** | `PROVED [MODEL]` (`[E3-MODEL]`) | Demonstradas dedutivamente em $\mathcal{M}$ sob premissas declaradas; refinamento formal contínuo em `M-FUT-1` |
| **Baterias `S0 + B1–B8` & War-Room/Sync (3 Processos sem Mocks)** | `EXECUTED [E4-LAB]` | Execução laboratorial isolada (`< 10 s`, `NOT PRODUCTION-VALIDATED`): `B1` `16/16` vs `0/16` (`p = 3,05 × 10⁻⁵`), `0/25` bypasses `B4`, `P6` `20×` exato `4/16`, `51` tarefas `0` duplicatas/`0` leaks, e **3 defeitos capturados em voo**; frentes `B3b`/escala/estudo humano seguem em `M-FUT` |

---

## 2. Arquitetura Consolidada em Sete Pilares (`G-C1`–`G-C7`) e Seis Invariantes (`G-I1`–`G-I6`)

```mermaid
flowchart LR
    EXT["Literatura e Normas\n(Coleta Pull Offline\nZero Topologia)"] --> HUB["Bastion Desktop Hub (P_Hub)\nSecKB (GOLD + MITRE/D3FEND)\n9 Times + Gate Anti-Fadiga + T7\n24 Tools MCP (I6) + War-Room"]
    MEM["MemoryOS (P_Mem Intocado)\nMemoria Episodica e Conselho"] -. "Malha VTI\n(Local / Swarm)" .-> HUB
    DEV["DevGuardOS (P_Code)\nProjetos/Issues + AppSec\nCycloneDX 1.5 + Budget P6"] <-->|"Ponte S2S\nZERO_LEAK_DEV"| HUB
    HUB -- "Capability Ed25519\nVinculada ao Plano" --> DEF["Bastion Server (P_Def)\nTCB Deterministica 24x7\nObserver RO Sem Inventario"]
    DEF -. "Evidencia ENDOGENOUS / Logs RO" .-> HUB
```

1. **`G-C1` — Coleta Pull Offline & Sandbox do Cofre (`G-I1`):** nenhuma topologia, IP, hostname ou regra interna é enviada em consultas externas; parsing e inferência ONNX rodam sem rede, com SBOM, hashes fixados e *canary corpus*.
2. **`G-C2` — Busca em Duas Etapas & Quarentena Endógena (`G-I2`):** identificadores normativos exatos (`CVE`, `EventID`, portas, versões) passam por filtro estruturado antes de `BM25 + ONNX + RRF`. Dados gerados pelo próprio sistema são rotulados `ENDOGENOUS`, e nenhum índice heurístico (decaimento, *tier*, *RRF*) confere autoridade executiva.
3. **`G-C3` — Proveniência por *Claim* & Preservação de Conflitos (`G-I3`):** cada alegação referencia evidência versionada; contradições em $\mathcal{O}$ produzem `UnresolvedConflict` (bloqueando proposta automática em vez de mascarar conflito por média numérica).
4. **`G-C4` — Política Operacional Assinada (`D_op`) & Admissibilidade Temporal (`G-I4`):** `DEAD_ENDS` operacionais assinados e épocas monotônicas de revogação prevalecem em modo *fail-closed* sobre literatura externa (garantindo integridade formal da política, sem substituir revisão humana substantiva).
5. **`G-C5` — Gate Humano Anti-Fadiga & Capacidades Vinculadas ao Plano (`G-I5`):** proíbe "aprovar tudo" em lotes críticos, exige impacto/rollback e quórum de duas pessoas para ações irreversíveis ou de *lockout*, vincula token `Ed25519` (`RFC 8785 JCS`) ao digest do plano, alvos materializados, `nonce` e `revocation_epoch`, tratando estado `UNKNOWN` pós-falha como bloqueante até reconciliação.
6. **`G-C6` — Verificador Independente `T7` em Domínios de Falha Disjuntos (`G-I6`):** `T7` opera sob hierarquia não-compensatória $D(T7)$ (IAM estritamente somente leitura, processo/credencial/prompt distintos e diversidade de família de modelo em classes críticas), incapaz de alterar o plano verificado.
7. **`G-C7` — Ponte AppSec/SBOM & Orçamento Transacional (`P6`):** integra achados de infraestrutura ao ciclo de código no `DevGuardOS` e limita gastos sob reserva pessimista atômica ($\mathrm{spent} + \mathrm{reserved} + \hat{c}_i^{\max} \le B_{\max}$), distinguindo custo marginal de API (`R$ 0,00`) do custo total de propriedade (CPU, disco, energia e manutenção).

---

## 3. Matriz Executiva de Risco, Garantias Condicionais e Limites Honestos

| Dimensão de Risco | Estado Convencional | Arquitetura `VTI-RES-2026-06` | Garantia & Condição Honesta (Paridade com o Paper) |
| :--- | :--- | :--- | :--- |
| **Envenenamento de RAG / Memória** | Ingestão direta no mesmo índice; auto-reforço por cliques | `G-C1/C2`: pull offline, sandbox (`sec_kb_desktop.db`), `ENDOGENOUS`, calibração 7-eixos | `EXECUTED [E4-LAB]` (`B2`: `3/3` injeções bloqueadas, `7/7` eixos, Howard 95% CS); campanhas multi-cluster em `M-FUT-2` |
| **Erro de Identificador (CVE / Porta)** | Busca puramente vetorial aproxima strings similares | `G-C2`: filtro estruturado `E_q(d)` + partições antes da fusão híbrida (`GOLD`) | `EXECUTED [E4-LAB]` (`B1`: **`16/16` vs `0/16`**, McNemar exato bilateral `p = 3,05 × 10⁻⁵`, `p95 < 20 ms`) |
| **Contradições & Obsolescência** | Média oculta conflitos; texto antigo segue ativo | `G-C3/C4`: tipo soma `UnresolvedConflict` + `revocation_epoch` + *Dreaming Pass* | `PROVED [MODEL]` + `B3a/B3c EXECUTED [E4-LAB]` (`409`); recall NLP cego (`B3b`) segue em `M-FUT-3` |
| **Bypass, Replay & *TOCTOU*** | Loopback/bearer token amplo; *check* e *apply* soltos | `G-C5`: `JCS+Ed25519`, PoP, `nonce`, `RESERVED/APPLYING/UNKNOWN`, `24` tools sob `I6` | `PROVED [MODEL]` + `B4 EXECUTED [E4-LAB]` (`0/25` bypasses, `1` `200`/`9` `409` concorrente); *TOCTOU* físico requer `compare-and-apply` |
| **Raio de Explosão, Orçamento & Erros de Agente** | Auto-validação pelo mesmo agente; estouro de budget IA | `G-C5/C6/C7`: `T7` 9D + War-Room `Ed25519` + Sync `ZERO_LEAK_DEV` + `P6` atômico | `EXECUTED [E4-LAB]` (`B5/B6/B8`: `P6` `20×` exato `4/16`, `51` tarefas `0` leaks, 3 defeitos pegos em voo); estudo humano longitudinal em `M-FUT-5` |

**Esteira de Promoção Não Automática:** `ADVISORY` $\to$ `SIMULATION` $\to$ `CANARY` $\to$ `ENFORCEMENT`, vedada qualquer promoção automática baseada em scores heurísticos.

---

## 4. Roteiro Evolutivo de Maturidade (`M-FUT-1` a `M-FUT-6`)

| Código | Frente Estrutural | Risco Residual Endereçado | Benefício Esperado |
| :---: | :--- | :--- | :--- |
| **`M-FUT-1`** | Refinamento Formal Código $\leftrightarrow$ Modelo | Lacuna entre especificações `E3` e implementação real | Verificação *property-based* / *model checking* contínua |
| **`M-FUT-2`** | Extensão de Escala `E4-SCALE` pós-`E4-LAB` | Cauda fina (`B4` $N \ge 2.995$), multi-cluster `B2`, LLMs reais `B5`, captura kernel `B7` | Fechamento estatístico de larga escala após a comprovação `E4-LAB` desta `v2.0` |
| **`M-FUT-3`** | Expansão da Ontologia $\mathcal{O}$ Multi-Fornecedor | Conflitos fora da ontologia atual caem em NLP | Maior cobertura determinística de `T3b` e `D_op` |
| **`M-FUT-4`** | *Proof-of-Possession* em Hardware (`TPM 2.0` / `FIDO2`) | Risco de processo local comprometido ($A_7$) no Desktop | Vínculo criptográfico não-exportável das aprovações |
| **`M-FUT-5`** | Estudo Longitudinal de Fadiga Humana (`B6`) | Degradação de atenção sob alto volume operacional | Calibração empírica de limites de lote e *canaries* |
| **`M-FUT-6`** | Federação Privada de Revogação & *Canary Corpus* | Desatualização entre múltiplos ambientes gerenciados | Propagação assinada de revogações com zero vazamento de topologia |

---

## 5. Cinco Diretrizes Práticas Imediatas para Conselhos, CISOs e CTOs

1. **Proíba autoridade executiva derivada de RAG ou escores:** exija separação de tipos entre evidência, recomendação e capacidade assinada (`T1`, `G-I2`).
2. **Desacople completamente a coleta externa do contexto interno:** nunca permita que agentes com inventário ou logs reais consultem fontes externas abertas (`G-C1`, `G-I1`).
3. **Transforme `DEAD_ENDS` operacionais em política assinada e versionada:** vetos aprendidos em incidentes reais (como *Break-Glass* contra *lockout* e proibição de reparos destrutivos) devem preceder recomendações externas (`G-C4`, `T4`).
4. **Exija independência real no verificador (`T7`), não apenas rótulo *read-only*:** separe credenciais, processo, método e, em classes críticas, família de modelo, impondo *RO* via IAM (`G-C6`, `T5`).
5. **Audite a supervisão humana e elimine superfícies VPN amplas sob Zero Trust completo (`F7`):** elimine "aprovar todos" em mudanças críticas, restrinja VPN exclusivamente à equipe técnica e combine a migração de arquivos de usuários não-TI para drives corporativos gerenciados com identidade MFA resistente a phishing, postura de dispositivo, autorização por recurso, segmentação, revogação, auditoria e plano de contingência (`G-C5`, `B6`).

> **Documento Científico Companheiro:** Para demonstrações formais completas em $\mathcal{M}$, tabela de emendas `v1.0 → v2.0`, resultados empíricos executados (`S0 + B1–B8` e War-Room/Sync em 3 processos), 3 defeitos capturados em voo, *Threats to Validity*, declaração CRediT e `40` referências verificadas (`[R01]`–`[R40]`), consulte **`VTI-RES-2026-06_Paper_PT.md` (`v2.0`)** e **`ATA_CONSELHO_FLAGSHIP_VTI_RES_2026_06.md`**.
