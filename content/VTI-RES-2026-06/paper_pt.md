# Governança Verificável *Evidence-to-Action* Cross-Plane e Aprendizado Contínuo de Segurança em Plataformas Agênticas: Design, Especificação Formal, Instanciação Consolidada e Validação Empírica Multi-Processo

**Identificador Técnico:** `VTI-RES-2026-06` — `v2.0 — Edição Consolidada da Fase 3 (Instanciação Implementada Bastion OS v1.8.3 / DevGuardOS v1.12.0 & Avaliação Empírica E4-LAB Executada)` (Novembro de 2026; sucede `v1.0` de design pré-registrado)  
**Autor:** **Caio Gonçalves** — *Principal Investigator & Chief Systems Architect, VTI Research (VTI, Brazil)* (https://projectos-system.github.io/vti-research/)  
**Classificação Científica:** `cs.CR / cs.AI / cs.SE / cs.DC` | **DOI Oficial / Previsto:** [`10.5281/zenodo.24688424`](https://doi.org/10.5281/zenodo.24688424)  
**Desenho Metodológico:** *Design Science Research* estratificada em quatro níveis epistêmicos (`[E1-INTERNAL-ARTIFACT]` implementação completa inspecionada internamente em repositórios privados: `Bastion OS v1.8.3`, `DevGuardOS v1.12.0` e `MemoryOS v6.2.0` mantido integralmente sem alterações de código-fonte — `NOT EXTERNALLY REPRODUCIBLE` na base proprietária; `[E2-CASE]` evidência retrospectiva existencial anonimizada `SINGLE-SITE / N=1`, descritiva e não utilizada para estimar prevalência populacional; `[E3-MODEL]` especificação formal condicional sobre Sistema de Transição Rotulado $\mathcal{M}$; `[E4-LAB-EXECUTED]` execução empírica real multi-processo sem mocks em laboratório isolado das baterias `S0 + B1–B8` e War-Room/Sync — `LAB / NOT PRODUCTION-VALIDATED` — estritamente demarcada das frentes residuais `[E4-SCALE/HUMAN]` em `M-FUT`) — Tupla Formal $\mathcal{E}_{\mathrm{E2A}} = (\mathcal{P}_{\mathrm{Mem}}, \mathcal{P}_{\mathrm{Code}}, \mathcal{P}_{\mathrm{Def}}, \mathcal{P}_{\mathrm{Hub}}, \mathcal{O}, \mathcal{K}, \mathcal{T}_{\mathrm{Set}}, \mathcal{L}_{\mathrm{Chan}}, B_{\max})$  
**Cláusula de Confidencialidade Operacional, Prevenção de Quase-Identificadores e Anonimização:** *Este manuscrito constitui publicação técnico-científica exclusivamente da VTI Research, sem qualquer menção a empresas terceiras, sistemas proprietários externos ou situações corporativas particulares. A anonimização retira integralmente todas as dimensões identificáveis da experiência real de campo (`[E2-CASE]`: razão social, endereços de rede, nomes de servidores, datas granulares, contagens exatas combináveis ou versões raras), ao mesmo tempo em que abstrai esse cenário real não hipotético para fornecer o arcabouço teórico que confere validade e integridade às ações realizadas. Citam-se nominalmente exclusivamente repositórios próprios versionados (`MemoryOS`, `DevGuardOS`, `Bastion OS`), os cinco trabalhos anteriores da série `VTI-RES-2026-01`..`05` com seus DOIs públicos, normas oficiais e literatura primária verificada.*

---

## Resumo

Sistemas agênticos de cibersegurança que consomem literatura técnica, boletins de vulnerabilidades e frameworks defensivos em rápida evolução enfrentam um dilema estrutural: incorporar conhecimento externo contínuo para propor contramedidas antecipatórias sem converter texto potencialmente envenenado, obsoleto ou contraditório em autoridade executiva sobre infraestrutura produtiva. Fundamentando-se no arcabouço teórico-prático consolidado pelos cinco estudos anteriores da coleção `VTI-RES` (`VTI-RES-2026-01` a `VTI-RES-2026-05`) e na evidência existencial de campo estritamente anonimizada (`[E2-CASE]`, `SINGLE-SITE`, `N=1`), esta edição **`v2.0`** apresenta o **design, a especificação formal, a instanciação consolidada inspecionada internamente (`[E1-INTERNAL-ARTIFACT]`) e a validação empírica executada em laboratório multi-processo (`[E4-LAB-EXECUTED]`, `NOT PRODUCTION-VALIDATED`)** para a **Governança Verificável *Evidence-to-Action* Cross-Plane**. A contribuição autônoma central formaliza a passagem mediada entre evidência externa mutável e ação operacional sob um Sistema de Transição Rotulado $\mathcal{M} = (S, S_0, \Sigma, \to, \mathcal{I})$ com nove operadores tipados, sete controles arquiteturais (`G-C1`–`G-C7`), seis invariantes (`G-I1`–`G-I6`), nove classes de adversários ($A_1$–$A_9$) e nove garantias condicionais demonstradas no modelo (`T1`, `T2a`–`T2c`, `T3a`–`T3b`, `T4`, `T5`, `P6`). Na instanciação consolidada (`Bastion OS v1.8.3` + `DevGuardOS v1.12.0`, mantendo a linha `MemoryOS v6.2.0` integralmente sem modificações de código-fonte), o cofre segregado `SecKB` foi materializado fisicamente em banco SQLite dedicado (`allowExtension: false`, corpus curado `GOLD` assinado `Ed25519` com grafo `MITRE ATT&CK/D3FEND/CVE/CWE` e motor semântico 128D Zero-OOM `< 10 MiB` RAM), acoplado a um servidor **MCP stdio local de `24` tools sob Invariante `I6`**, **Observador RO sem ingresso no inventário**, **Copiloto Conversacional Vivo**, **War-Room Mission Boards** (timeline encadeada `SHA-256 + RFC 8785 JCS + Ed25519` com `CHECK (executable_by_safety_kernel = 0)`), **Sync idempotente de Projetos/Tarefas no `DevGuardOS`** (`ZERO_LEAK_DEV` / `INTERNAL_INFRA`) e **Malha Dual-Cenário** (`LOCAL_NATIVE` / `SWARM_CONTAINER_MESH`). A execução real em 3 processos sem mocks em laboratório (`< 10 s`) comprova: `S0 + B1–B8` (`B1` McNemar exato bilateral `16/16` vs `0/16`, `p = 3,05 × 10⁻⁵`; `B2` `3/3` injeções bloqueadas + calibração 7-eixos; `B4` `0/25` bypasses e `1` `200` / `9` `409` sob rajada concorrente; `B7` `4/4` canários bloqueados e `0` egress; `B8` corrida `P6` `20×` exata `4/16`, `0` overcommit, `CycloneDX 1.5 Ed25519` e `UNKNOWN → Reconcile`) e a prova integrada War-Room/Sync (`28/28` assinaturas `Ed25519`, `51` tarefas sincronizadas com `0` duplicatas e `0` vazamentos, além de **3 defeitos reais capturados em voo** antes do release), demarcando abertamente as frentes residuais de escala/estudo humano (`[E4-SCALE/HUMAN]`) e **40 referências verificadas (`[R01]`–`[R40]`)**.

**Palavras-chave:** Governança *Evidence-to-Action*; Aprendizado Contínuo Não-Paramétrico em Cibersegurança; Sistemas Agênticos *Fail-Bounded*; Envenenamento de Base de Conhecimento; Verificação Independente de Domínios de Falha.

---

## 1. Introdução, Arcabouço dos Cinco Estudos Anteriores, Motivação Empírica e Literatura (`2015–2026`)

### 1.1. O Problema Científico Autônomo: Passagem *Evidence-to-Action* sob Conhecimento Adversarial

Equipes de engenharia e operações de segurança lidam simultaneamente com dois vetores assimétricos: a velocidade de surgimento de técnicas ofensivas, vulnerabilidades e contramedidas na literatura técnica (conferências revisadas por pares, taxonomias `MITRE ATT&CK` `[R25]` e `MITRE D3FEND` `[R24]`, normas `NIST CSF 2.0` `[R30]` e `NIST AI 600-1` `[R29]`) e a fragilidade de ambientes produtivos híbridos sujeitos a restrições operacionais rígidas (sistemas legados, risco de *lockout* administrativo, dependências ocultas entre serviços). A adoção ingênua de agentes baseados em Modelos de Linguagem de Grande Porte (*LLMs*) acoplados a bases vetoriais (*Retrieval-Augmented Generation — RAG* `[R12]`) promete manter análises constantemente atualizadas, mas expõe uma superfície de ataque severa já demonstrada na literatura primária:

1. **Corrupção de Corpus e Memória Agêntica:** `PoisonedRAG` `[R06]` demonstrou que a injeção de apenas cinco textos maliciosos em corpora com milhões de documentos pode induzir cerca de `90%` de taxa de sucesso de ataque; `AgentPoison` `[R07]` evidenciou ataques de *backdoor* em memória/bases de conhecimento agênticas com taxa de envenenamento inferior a `0,1%` e taxa de sucesso superior a `80%`, sem modificar pesos do modelo; e ataques de *Indirect Prompt Injection* `[R08]` mostram que dados recuperados operam como canal de controle encoberto contra agentes integrados a ferramentas.
2. **Limitações de Recuperação Puramente Vetorial e Deriva Temporal:** buscas puramente densas sofrem degradação em contextos longos (`Lost in the Middle` `[R15]`), erram identificadores normativos exatos (CVEs, *Event IDs*, portas, faixas de versão) que demandam campos estruturados e fusão híbrida (`BM25` `[R13]`, `RRF` `[R14]`, `GraphRAG` `[R18]`), e não distinguem recomendações vigentes de artefatos obsoletos ou conflitantes — problema formalmente abordado pela literatura recente de memória não-paramétrica contínua (`HippoRAG 2` `[R19]`, `T-GRAG` `[R20]`, `A-MEM` `[R21]`, `MemoryBank` `[R22]`, `Self-RAG` `[R16]`, `CRAG` `[R17]`, `Reflexion` `[R23]`).
3. **Execução Insegura, *Confused Deputy* e Complacência Humana:** mesmo com defesas de recuperação certificáveis (`RobustRAG` `[R09]`) ou arquiteturas de isolamento de capacidades e execução (`CaMeL` `[R10]`, `IsolateGPT` `[R11]`), a literatura de segurança de sistemas (`Saltzer & Schroeder` `[R35]`, *Confused Deputy* `[R36]`, `NIST SP 800-207` `[R31]`, `NIST SP 800-218` `[R32]`) e fatores humanos (`Parasuraman & Manzey` `[R37]`) alerta que fronteiras locais de processo e aprovações humanas cerimoniais falham quando não há vinculação criptográfica fim a fim entre evidência, plano, aprovação, verificação independente e execução. Benchmarks recentes de cibersegurança agêntica (`CyberSOCEval` `[R27]`, `SEC-bench` `[R28]`) e modelos de predição de exploração (`EPSS` `[R26]`) confirmam que capacidade analítica de LLMs não equivale a governança operacional segura.

### 1.2. Arcabouço Cumulativo dos Cinco Estudos Anteriores e Demarcação Anti-*Salami-Slicing*

Este trabalho constrói-se de modo cumulativo sobre os cinco estudos anteriores da coleção `VTI-RES`, tratando-os explicitamente como **substratos teóricos e práticos pré-existentes** — citados como dependências intelectuais, jamais republicados como descobertas novas nem tratados como validação independente de `VTI-RES-2026-06`:

| Estudo Anterior (DOI Verificado) | Contribuição Consolidada (Substrato Herdado) | Papel na Arquitetura da Fase 3 | Fronteira de Demarcação (O que é Novo em `VTI-RES-2026-06`) |
| :--- | :--- | :--- | :--- |
| **`VTI-RES-2026-01`** `[R01]` (`10.5281/zenodo.24290282`) | Engenharia de *Harness* Cognitivo (`HPE v3.0`), paridade condicionada não-compensatória e controle de *sub-parametric overthinking* | Disciplina de execução e limitação de ciclos de raciocínio dos agentes | `-06` não redefine *harness* genérico; aplica mediação tipada *evidence-to-action* entre fontes externas e planos cross-plane |
| **`VTI-RES-2026-02`** `[R02]` (`10.5281/zenodo.24290284`) | Arquitetura neuro-cognitiva bitemporal (`MemoryOS`), busca híbrida `FTS5 + ONNX`, *Dreaming Pass* e `DEAD_ENDS` | Substrato de memória episódica/semântica local e ciclo de consolidação | `-06` introduz segregação de conhecimento externo adversarial, separação de evidência endógena, elegibilidade estruturada de IDs, preservação de conflitos e calibração multi-eixo |
| **`VTI-RES-2026-03`** `[R03]` (`10.5281/zenodo.24290286`) | Contenção formal de raio de explosão, rotação sem interrupção e isolamento epistêmico Zero-Trust multiagente | Substrato de isolamento entre agentes e higiene de credenciais | `-06` formaliza a ponte cross-plane (`Memória ↔ AppSec ↔ Defesa`), tokens de capacidade vinculados ao plano (`Ed25519` + `JCS`) e mitigação de *confused deputy* em hub local |
| **`VTI-RES-2026-04`** `[R04]` (`10.5281/zenodo.24688417`) | Resiliência cibernética assimetricamente limitada (`Bastion OS`), `Safety Kernel` (`I1`–`I8`, exclusão cognitiva `I6`) e cofres imutáveis | Substrato determinístico 24x7 de defesa e fronteira TCB inviolável | `-06` não altera o `Safety Kernel`; define a camada superior de governança cognitiva (`G-C1`–`G-C7`, `G-I1`–`G-I6`), independência formal do verificador `T7` e controle anti-fadiga |
| **`VTI-RES-2026-05`** `[R05]` (`10.5281/zenodo.24688422`) | Reconstrução forense em passagem única `[MS-VHDX]` e vetos determinísticos contra mutações destrutivas | Origem empírica de vetos forenses rígidos (`DEAD_ENDS` operacionais) | `-06` formaliza a precedência, versionamento assinado e admissibilidade temporal de `D_op` sobre recomendações externas mutáveis |

**Resposta direta ao teste anti-*salami-slicing*:** reunir isoladamente os cinco trabalhos anteriores fornece memória local de desenvolvedor (`-02`), isolamento entre agentes (`-03`), defesa determinística de borda/cofre (`-04`), reconstrução forense (`-05`) e disciplina de *harness* (`-01`), mas **não responde** à pergunta científica autônoma de `VTI-RES-2026-06`: *como transformar evidência externa de segurança — mutável, contraditória e potencialmente envenenada — em recomendações cross-plane rastreáveis, temporalmente qualificadas e não executáveis por padrão, mediadas por aprovação resistente à fadiga, capacidades vinculadas ao plano e verificação independente em domínios de falha disjuntos?*

### 1.3. Motivação Empírica de Campo (`[E2-CASE]` — `N=1`, Retrospectivo e Estritamente Descritivo)

O desenho de `VTI-RES-2026-06` foi informado por um estudo de caso retrospectivo anonimizado (`[E2-CASE]`: `N=1`, descritivo, não representativo e **não utilizado para estimar eficácia, prevalência ou validação causal de `T1`–`P6`**) envolvendo a recuperação pós-incidente de ransomware e a subsequente auditoria preventiva não disruptiva de um parque híbrido (servidores Windows, Linux em cluster de contêineres/NFS, banco de dados relacional e firewall de perímetro legado). Seis classes de falhas reais observadas em campo motivaram requisitos específicos do modelo formal:

| Classe de Fenômeno Observado (`[E2-CASE]`) | Falha ou Risco Revelado em Campo (Abstraído) | Requisito Formal Motivado em `VTI-RES-2026-06` |
| :--- | :--- | :--- |
| **F1. Risco de *Lockout* em Mitigação Ingênua de Perímetro** | Recomendação genérica de encerrar interface administrativa externa em firewall legado criaria perda total de gerenciamento caso o túnel VPN falhasse | Preservação de restrições operacionais (`D_op`) e padrão *Break-Glass* com revisão de impacto/rollback explícitos antes da aprovação (`G-C4`, `G-C5`) |
| **F2. Falso Positivo de IDS vs. Tarefa Legítima** | Alertas repetitivos de assinatura ransomware em protocolo de compartilhamento revelaram-se causados por rotina legítima de sincronização anterior a um filtro de exclusão | Exigência de proveniência temporal por *claim* e correlação local antes de propor contenção disruptiva (`G-C2`, `G-C3`) |
| **F3. Privilégios Excessivos e Agentes Silenciosamente Degradados** | Grupos amplos em administradores locais, compartilhamentos raiz abertos e corrupção silenciosa de bibliotecas de agentes EDR coexistiram sem sinalização unificada | Unificação cross-plane entre evidência de postura local, referências normativas estruturadas e fila de remediação priorizada (`G-C2`, `G-C6`) |
| **F4. Vetos Operacionais Invioláveis (`DEAD_ENDS`)** | Procedimentos genéricos de reparo de disco ou reinicialização imediata poderiam destruir evidência forense ou interromper serviços críticos ativos | Precedência formal de política operacional assinada (`D_op`) sobre recomendações externas (`G-C4`, `T4`) |
| **F5. Vazamento Estrutural Entre Infraestrutura e Código** | Vulnerabilidades de execução remota em aplicações web, flags de depuração e credenciais em scripts operacionais exigiram rastreabilidade no ciclo de código | Ponte cross-plane para governança AppSec/SBOM mantendo orçamento de IA sob reserva pessimista (`G-C7`, `P6`) |
| **F6. Defeitos Críticos Não Detectados por Auto-Teste** | Durante revisão independente somente leitura de código recém-implementado (com suíte própria passando) e em prova integrada multi-processo sem mocks, interceptaram-se falhas reais de assinatura, isolamento multi-tenant, hidratação S2S e descasamento de interface inter-módulo | Motivação direta para a separação estrutural do verificador independente `T7` em domínios de falha disjuntos (`G-C6`, `T5`) e validação multi-processo real (`E4-LAB`) — sem extrapolar suficiência universal |
| **F7. Duplo Fator de Intrusão (Credencial Não-TI + VPN EOL sem MFA)** | Acoplamento entre exposição de credencial de usuário não administrativo/não-TI e gateway SSL-VPN legado (EOL) sem MFA obrigatório, amplificado por acesso amplo à rede interna e compartilhamentos SMB abertos | Motiva a redução de superfície de acesso sob **Zero Trust completo** (`[R31]` — identidade com MFA resistente a phishing, postura de dispositivo, autorização por recurso, segmentação, revogação, auditoria e contingência): eliminar VPN de rede ampla para perfis não-TI (migrando compartilhamentos de negócio para drives corporativos em nuvem gerenciada), restringindo VPN+MFA a operadores técnicos, e regras determinísticas de auditoria offline `.conf` (`G-C1`, `G-C4`) |

### 1.4. Hipótese Científica Principal, Sub-Hipóteses e Contribuições

Para evitar uma arquitetura dispersa (*kitchen-sink architecture*), o trabalho concentra-se em **uma hipótese principal ($H_0$)** e **três sub-hipóteses falsificáveis ($SH_1$–$SH_3$)**, tratando o controle de custo de IA explicitamente como **restrição operacional e variável experimental**:

- **$H_0$ (Principal):** A mediação formal *evidence-to-action* — mediante artefatos tipados não executáveis, fechamento de proveniência por *claim*, preservação explícita de conflitos, aprovação humana resistente à fadiga vinculada a capacidades e verificação independente `T7` — reduz ações cross-plane inseguras sem jamais conferir autoridade executiva à evidência recuperada.
- **$SH_1$ (Identificadores Estruturados em Duas Etapas):** A filtragem/particionamento estruturado de identificadores normativos (`cve_id`, `event_id`, `vendor`, `product`, `version_range`, `protocol`, `port`, `firmware`) validados contra feeds locais autoritativos antes da fusão lexical-densa (`BM25 + ONNX + RRF`) reduz erros em identificadores exatos frente à recuperação vetorial isolada.
- **$SH_2$ (Proveniência, Admissibilidade Temporal e Conflitos):** O rastreamento de proveniência por *claim*, políticas de frescor com contadores monotônicos anti-rollback, segregação de evidência endógena e preservação explícita do estado `UnresolvedConflict` aumentam a rejeição de recomendações obsoletas, contraditórias ou submetidas a envenenamento lento.
- **$SH_3$ (Capacidades Vinculadas ao Plano e Independência `T7`):** Tokens de capacidade de uso único vinculados criptograficamente ao digest canônico do plano (`Ed25519` + `RFC 8785 JCS`), alvos materializados, `revocation_epoch` e verificação independente `T7` reduzem *bypass*, *replay*, *confused deputy* e aprovações cerimoniais.

---

## 2. Modelo de Sistema Abstrato, Estratificação Epistêmica (`E1`–`E4`) e Modelo de Adversário

Para cumprir autonomia científica independente de marcas comerciais, o modelo formal desta seção e da Seção 3 é definido **em nível abstrato**, sendo os sistemas `MemoryOS`, `DevGuardOS` e `Bastion OS` apresentados apenas na Seção 4 como **instanciação de referência**.

### 2.1. Estratificação Epistêmica Estrita e Taxonomia Normativa de Maturidade

Toda alegação deste manuscrito e de seu *Executive Brief* companheiro recebe rótulo epistêmico explícito, prevalecendo em sentenças compostas o menor estrato sustentado:

| Rótulo | Definição Estrita | O Que Pode Sustentar | O Que é Expressamente Proibido Alegar |
| :--- | :--- | :--- | :--- |
| **`[E1-INTERNAL-ARTIFACT]`** | Artefatos de código, schemas e suítes inspecionados internamente em repositórios privados versionados (`Bastion OS v1.8.3`, `DevGuardOS v1.12.0`, `MemoryOS v6.2.0` mantido sem alterações) — `NOT EXTERNALLY REPRODUCIBLE` na base proprietária | Existência, integração e contagem interna de testes unitários/E2E da instanciação consolidada | Eficácia defensiva universal, ausência de bypass em produção ou auditabilidade pública de código fechado |
| **`[E2-CASE]`** | Estudo de caso operacional anonimizado (`SINGLE-SITE`, `N=1`, retrospectivo, descritivo; reutilizado sob lente ortogonal sem dupla contagem com `-04`/`-05`) | Motivação de requisitos, plausibilidade operacional, taxonomia de falhas reais (`F1`–`F7`) | Redução causal de incidentes, prevalência populacional ou validação estatística de `T1`–`P6` |
| **`[E3-MODEL]`** | Propriedades dedutivas no Sistema de Transição Rotulado $\mathcal{M}$ sob premissas $A_{M1..Mk}$ | Teoremas de traço/tipo/invariância em $\mathcal{M}$ (`PROVED [MODEL]`) | Equivalência automática com o código real, segurança absoluta ou eliminação de *TOCTOU* físico sem suporte do alvo |
| **`[E4-LAB-EXECUTED]`** | Execução empírica real multi-processo sem mocks em laboratório isolado (`S0 + B1–B8` + War-Room/Sync) — `LAB / NOT PRODUCTION-VALIDATED` | Resultados exatos aferidos em laboratório (`p`-valores, bypasses, corridas `P6`, assinaturas `Ed25519`, redações Zero-Leak) | Substituição de estudos longitudinais humanos (`B6`), fuzzing em cauda $N \ge 2.995$ (`B4`) ou captura de pacotes em kernel (`B7`) — demarcados em `[E4-SCALE/HUMAN]` (`M-FUT`) |

Adicionalmente, cada garantia adota exatamente um dos cinco selos normativos de maturidade: **`PROVED`** (demonstrada em $\mathcal{M}$), **`IMPLEMENTED`** (presente na instanciação de referência), **`TESTED`** (avaliada em testes locais), **`OBSERVED`** (resultado medido em campo/experimento) ou **`PLANNED`** (item prospectivo de `E4`).

### 2.2. Formalização Abstrata do Ecossistema ($\mathcal{E}_{\mathrm{E2A}}$) e Sistema de Transição Rotulado ($\mathcal{M}$)

Definimos o ecossistema abstrato *Evidence-to-Action* como a 9-tupla:

$$\mathcal{E}_{\mathrm{E2A}} = (\mathcal{P}_{\mathrm{Mem}}, \mathcal{P}_{\mathrm{Code}}, \mathcal{P}_{\mathrm{Def}}, \mathcal{P}_{\mathrm{Hub}}, \mathcal{O}, \mathcal{K}, \mathcal{T}_{\mathrm{Set}}, \mathcal{L}_{\mathrm{Chan}}, B_{\max})$$

onde:
- $\mathcal{P}_{\mathrm{Mem}}$ é o plano cognitivo que hospeda o cofre segregado de conhecimento externo de segurança e o histórico de evidências;
- $\mathcal{P}_{\mathrm{Code}}$ é o plano de governança de código-fonte, SBOM (`ECMA-424 / CycloneDX`) e contabilização orçamentária;
- $\mathcal{P}_{\mathrm{Def}}$ é o plano determinístico de defesa e execução (contendo a *Trusted Computing Base* — TCB — fisicamente isolada da camada cognitiva);
- $\mathcal{P}_{\mathrm{Hub}}$ é o plano local de mediação humana, catálogo de equipes especializadas ($\mathcal{T}_{\mathrm{Set}} = \{T_1, \dots, T_9\}$ com segregação formal de `T7`), registro de *handoffs* e canal autenticado de ferramentas;
- $\mathcal{O} = (\mathcal{U}_{\mathrm{pred}}, D_{\mathrm{op}}, \mathrm{Comp})$ é uma ontologia finita tipada composta por predicados de segurança, pelo conjunto versionado e assinado de restrições operacionais (`DEAD_ENDS`, $D_{\mathrm{op}} \subseteq \mathcal{U}_{\mathrm{pred}}$) e pela relação simétrica de incompatibilidade explícita $\mathrm{Comp} \subseteq \mathcal{U}_{\mathrm{pred}} \times \mathcal{U}_{\mathrm{pred}}$;
- $\mathcal{K} = (H, \mathrm{Sign}, \mathrm{Verify}, \tau, N_{\mathrm{used}}, \rho_{\mathrm{rev}})$ representa o domínio criptográfico: hash resistente a colisões `SHA-256` ($H$), esquema de assinatura `EUF-CMA` (`Ed25519` `[R34]` sobre `RFC 8785 JCS` `[R33]` com *domain separation*), relógio monotônico autenticado $\tau$, ledger linearizável de nonces $N_{\mathrm{used}}$ e contador monotônico de época de revogação $\rho_{\mathrm{rev}}$;
- $\mathcal{L}_{\mathrm{Chan}}$ é o conjunto finito de canais tipados entre planos e $B_{\max} \ge 0$ é o teto orçamentário rígido para operações mediadas.

```mermaid
flowchart TB
    subgraph EXT["Fontes Externas Nao Confiaveis (A1, A2, A8)"]
        SRC["Normas / Papers / Boletins CVE\n(Ingestao Pull Desacoplada - Zero Topologia)"]
    end

    subgraph PMEM["Plano Cognitivo Segregado (P_Mem)"]
        QUAR["Quarentena + Parser Sandboxed\n(Sem Rede / SBOM / Hashes Fixados)"]
        VAULT["Cofre Hibrido (Estruturado + FTS5 + ONNX)\nProveniencia + Conflitos + Endogeno Rotulado"]
    end

    subgraph PCODE["Plano AppSec e Orcamento (P_Code)"]
        CODE["SBOM / PR Forense / Reserva Pessimista B_max"]
    end

    subgraph PHUB["Hub de Governanca Local (P_Hub)"]
        TEAMS["Equipes Especialistas (T1..T6, T8, T9)\nPropoem Recomendacoes Nao Executaveis"]
        HUMAN["Gate Humano Anti-Fadiga\n(Impacto + Rollback + Quorum 2-Pessoas)"]
        T7["Verificador Independente RO (T7)\nDominios de Falha Disjuntos D(T7)"]
    end

    subgraph PDEF["Plano Deterministico e TCB (P_Def)"]
        AUTH["Authorize: Valida D_op, Epoch, Nonce, Claims\nEmite Capability Vinculada ao Plano"]
        EXEC["Execute: Valida Ed25519, PoP, Target Materializado\nEstados RESERVED -> APPLYING -> COMMITTED / UNKNOWN"]
    end

    SRC -- "Ingest (Pull Offline)" --> QUAR
    QUAR -- "Normalize" --> VAULT
    VAULT -- "Retrieve (2 Etapas)" --> TEAMS
    CODE -- "SBOM e Limite B_max" --> TEAMS
    TEAMS -- "Propose (ResolvedHypothesis)" --> HUMAN
    HUMAN -- "Approve (plan_digest)" --> T7
    T7 -- "Verify (APPROVE / REJECT / INDETERMINATE)" --> AUTH
    AUTH -- "Authorize (cap Ed25519)" --> EXEC
    EXEC -. "Resultado Operacional Rotulado ENDOGENOUS" .-> VAULT
```

Para sustentar demonstrações formais sem ambiguidade, modelamos a semântica operacional como um **Sistema de Transição Rotulado fechado**:

$$\mathcal{M} = (S, S_0, \Sigma, \to, \mathcal{I})$$

onde cada estado $s \in S$ contém os registros persistentes cumulativos `(evidences, norm_evidences, hypotheses, recommendations, approvals, verifications, capabilities, exec_log, N_used, D_op, revocations, budget_state, tau, snap_epoch)`, $S_0$ é o estado inicial vazio com chaves confiáveis e política inicial assinada, $\Sigma$ é o alfabeto finito dos nove operadores tipados acrescido de eventos de falha/crash/reconciliação (`Crash`, `Timeout`, `Reconcile`, `Revoke`, `AdvanceClock`, `UpdatePolicy`), $\to \subseteq S \times \Sigma \times S$ é a **única relação de transição admissível** em $\mathcal{M}$, e $\mathcal{I}$ é o conjunto de invariantes de estado. A distinção entre estágios (`EVIDENCE`, `HYPOTHESIS`, `RECOMMENDATION`, `APPROVAL`, `VERIFICATION`, `EXECUTION`) é modelada como **registros imutáveis cumulativos encadeados por digest**, eliminando qualquer conjunção contraditória sobre uma variável única de estado.

### 2.3. Modelo de Adversário Completo ($A_1$–$A_9$), Ativos e Exclusões

- **Ativos Protegidos:** topologia de rede, credenciais e segredos, políticas operacionais ($D_{\mathrm{op}}$), SBOMs, histórico de incidentes, grafo de proveniência (*lineage*), tokens de aprovação e capacidade, orçamento $B_{\max}$ e integridade do cofre de conhecimento.
- **Nove Classes de Adversários Modeladas:**
  - $A_1$: autor externo malicioso que publica literatura ou *advisories* com payloads de *PoisonedRAG* `[R06]`, *AgentPoison* `[R07]`, *indirect prompt injection* `[R08]` ou metadados Unicode confusáveis;
  - $A_2$: fonte legítima posteriormente comprometida (repositório, espelho ou periódico invadido);
  - $A_3$: mantenedor interno malicioso com acesso de edição a curadoria ou políticas;
  - $A_4$: agente ou modelo LLM comprometido/alucinando que tenta gerar comandos fora de escopo ou falsificar citações;
  - $A_5$: operador humano fatigado, apressado ou sujeito a viés de automação `[R37]`;
  - $A_6$: fornecedor comprometido na cadeia de suprimentos do próprio cofre (modelo ONNX, tokenizador, parser de PDF/HTML, extensão SQLite);
  - $A_7$: atacante local ou via navegador visando o hub MCP loopback (CSRF, *DNS rebinding*, *port squatting*, roubo de *bearer token*, *TOCTOU* entre aprovação e execução);
  - $A_8$: atacante capaz de manipular relógio, cache, espelho ou pipeline de atualização (congelamento de feeds, *rollback* de snapshot ou atraso de revogação);
  - $A_9$: manipulador de realimentação capaz de conduzir **envenenamento lento**, explorar circuitos autorreferenciais de evidência endógena, praticar *reward hacking* sobre a calibração ou *citation laundering* / ataques Sybil acadêmicos.
- **Componentes Explicitamente Confiados (TCB) e Exclusões Fora de Escopo:** confia-se no kernel/SO higienizado do host da TCB, na integridade das chaves privadas de assinatura protegidas por hardware/cofre local, na atomicidade do armazenamento transacional do ledger local e na não-colusão simultânea de todos os custodiantes em quórum 2-de-2/2-de-3. Comprometimento *ring-0* da própria estação administrativa ou colusão total dos aprovadores humanos permanecem **explicitamente fora de escopo** (fronteira residual análoga a `VTI-RES-2026-04` `[R04]`).

---

## 3. Arquitetura Formal: Operadores Tipados, Controles (`G-C1`–`G-C7`), Invariantes (`G-I1`–`G-I6`), Provas e Índices Heurísticos

### 3.1. Os Nove Operadores Tipados e o Tipo Soma de Conflito

Para impedir que artefatos informacionais sejam aceitos como instruções executáveis, os tipos de entrada e saída são estritamente disjuntos, e hipóteses são definidas como o **tipo soma**:

$$\mathrm{Hypothesis} = \mathrm{ResolvedHypothesis} \;\mid\; \mathrm{UnresolvedConflict}$$

1. $\mathrm{Ingest}(s_{\mathrm{src}}, d_{\mathrm{raw}}, \tau) \to e : \mathrm{Evidence}$ — coleta *pull* desacoplada de feeds genéricos (zero envio de topologia, IP, hostname ou configuração local), armazena `d_raw` em quarentena com hash `SHA-256`, `observed_at` e `snapshot_counter` monotônico.
2. $\mathrm{Normalize}(e) \to e' : \mathrm{NormEvidence}$ — executa parser e inferência ONNX em sandbox **sem rede** (extensões dinâmicas SQLite desabilitadas, limites de CPU/RAM, SBOM e hashes fixados), extrai campos estruturados tipados (`cve_id`, `event_id`, `vendor`, `product`, `version_range`, `protocol`, `port`, `firmware`, `source_snapshot`), distingue `published_at`, `observed_at`, `valid_from`, `valid_to`, `revoked_at`, sanitiza metadados/Unicode e rotula explicitamente dados originados do próprio sistema como `origin = ENDOGENOUS`. Não confere veracidade.
3. $\mathrm{Retrieve}(q_{\mathrm{struct}}, S_{\mathrm{gold}}) \to R : \mathrm{RankedCandidates}$ — executa recuperação em **duas etapas** (Seção 3.4) retornando separadamente candidatos elegíveis, evidências contraditórias associadas e lacunas detectadas.
4. $\mathrm{Assess}(R, c_{\mathrm{env}}, D_{\mathrm{op}}, \tau) \to h : \mathrm{Hypothesis}$ — cruza $R$ com contexto local $c_{\mathrm{env}}$ e política $D_{\mathrm{op}}$; decompõe em alegações unitárias $\mathrm{Claims}(h) = \{c_1, \dots, c_m\}$ com suporte individual $\mathrm{Support}(c_i)$. Se existir par $(p_i, p_j) \in \mathrm{Comp}$ com entidade, escopo e janela temporal unificados sem regra determinística de resolução, emite obrigatoriamente `UnresolvedConflict`.
5. $\mathrm{Propose} : \mathrm{ResolvedHypothesis} \times \mathrm{PlanSpec} \to r : \mathrm{Recommendation}$ — **rejeita por tipo** qualquer `UnresolvedConflict` (qualquer *override* exige artefato separado com justificativa e quórum próprio). Exige fechamento de proveniência por *claim* ($\forall c_i \in \mathrm{Claims}(r),\, \mathrm{Support}(c_i) \neq \varnothing \lor \mathrm{isHypothesis}(c_i)$), alvos resolvidos e materializados, resumo de impacto/reversibilidade e cálculo de digest canônico com *domain separation*:

$$\mathrm{plan\_digest}(r) = H\big(\texttt{"VTI-E2A-PLAN-v1"} \parallel \mathrm{JCS}(r_{\mathrm{schema}})\big)$$

após validação de schema versionado, rejeição de chaves duplicadas e normalização de identificadores.
6. $\mathrm{Approve}(r, u, \sigma_u, \tau) \to a : \mathrm{Approval}$ — proíbe *bulk-approve* em classes críticas ou heterogêneas, exige resumo de impacto/rollback e quórum de duas pessoas para ações irreversíveis ou com risco de *lockout*, vinculando $a.\mathrm{plan\_digest} = \mathrm{plan\_digest}(r)$, `resolved_targets`, `precond_digest` e `ttl`.
7. $\mathrm{Verify}(r, a, v_{T7}) \to z \in \{\mathrm{APPROVE}, \mathrm{REJECT}, \mathrm{INDETERMINATE}\}$ — executa sob verificador `T7` cujo vetor de independência de domínios de falha é:

$$D(T7) = (d_{\mathrm{cred}}, d_{\mathrm{proc}}, d_{\mathrm{host}}, d_{\mathrm{model}}, d_{\mathrm{provider}}, d_{\mathrm{prompt}}, d_{\mathrm{data\text{-}ro}}, d_{\mathrm{network}}, d_{\mathrm{operator}})$$

com **hierarquia não-compensatória**: dimensões indispensáveis ($d_{\mathrm{cred}}, d_{\mathrm{proc}}, d_{\mathrm{data\text{-}ro}}$ e ausência técnica de ferramentas mutantes via IAM) são mandatórias e não podem ser compensadas por alta pontuação em dimensões secundárias; `T7` vincula $z.\mathrm{plan\_digest} = \mathrm{plan\_digest}(r)$ e jamais modifica $r$.
8. $\mathrm{Authorize}(r, a, z, \tau) \to \mathrm{cap} : \mathrm{CapabilityToken} \mid \bot$ — retorna $\bot$ (*fail-closed*) se $z \neq \mathrm{APPROVE}$, se $a$ for inválido/expirado, se qualquer evidência de $\mathrm{Claims}(r)$ estiver `STALE`/`REVOKED` em $\tau$, se $D_{\mathrm{op}}$ estiver malformada, não assinada, vencida ou com `monotonic_epoch` regressivo, se algum predicado de $r$ conflitar com $D_{\mathrm{op}}$ em $\mathcal{O}$, se $|\mathrm{resolved\_targets}| > L_t$ ou $\mathrm{fanout} > L_f$, ou se não houver reserva orçamentária válida. Em caso positivo, emite:

$$\mathrm{cap} = \mathrm{Sign}_{K}\big(\mathrm{plan\_digest},\, \mathrm{action\_id},\, \mathrm{canonical\_params},\, \mathrm{resolved\_targets},\, \mathrm{precond\_digest},\, \mathrm{policy\_version},\, \mathrm{snapshot\_id},\, \mathrm{revocation\_epoch},\, \mathrm{audience},\, \mathrm{executor\_id},\, \mathrm{nonce},\, \mathrm{nbf},\, \mathrm{exp},\, \mathrm{limits}\big)$$

9. $\mathrm{Execute}(\mathrm{cap}, \mathrm{pop}) \to \mathrm{outcome} \in \{\mathrm{COMMITTED}, \mathrm{REJECTED}, \mathrm{UNKNOWN}\}$ — **rejeita por tipo** qualquer `Evidence`, `Hypothesis` ou `Recommendation`; exige *proof-of-possession* / canal autenticado do `executor_id` e `audience`, valida `Ed25519` canônico, `nbf <= tau <= exp`, `cap.revocation_epoch == current_revocation_epoch`, consome `nonce` em $N_{\mathrm{used}}$ segundo máquina de estados explícita `RESERVED → APPLYING → COMMITTED | UNKNOWN`, e trata **`UNKNOWN` como estado operacional inseguro** que bloqueia reaplicações conflitantes até reconciliação autenticada.

### 3.2. Controles Arquiteturais (`G-C1`–`G-C7`) e Invariantes (`G-I1`–`G-I6`)

| Controle | Alvo ($A_1$–$A_9$) | Mecanismo Normativo | Invariante Associada |
| :--- | :--- | :--- | :--- |
| **`G-C1`** Ingestão Pull Desacoplada & Sandbox do Vault | $A_1, A_2, A_6, A_8$ | Coleta genérica offline (zero contexto operacional), parser/ONNX em sandbox sem rede, SBOM + hashes fixados, `canary corpus`, extensões SQLite desabilitadas | **`G-I1`** (Zero Egress Operacional na Coleta & Isolamento de Parsing) |
| **`G-C2`** Recuperação Estruturada 2-Etapas & Segregação Endógena | $A_1, A_4, A_9$ | Campos tipados validados em feed local antes de `BM25 + ONNX + RRF`; quarentena `origin = ENDOGENOUS`; teto de peso por fonte/cluster de citações | **`G-I2`** (Subordinação de Heurísticas — Nenhum Score Confere Autoridade) |
| **`G-C3`** Proveniência por *Claim* & Preservação de Conflitos | $A_1, A_2, A_9$ | Grafo de proveniência versionado por $c_i \in \mathrm{Claims}(r)$; tipo soma impedindo colapso silencioso de contradições (`UnresolvedConflict`) | **`G-I3`** (Fechamento de Proveniência & Não-Omissão de Conflito em $\mathcal{O}$) |
| **`G-C4`** Política Operacional Assinada (`D_op`) & Admissibilidade Temporal | $A_3, A_8$ | `D_op` assinada com `owner`, `not_before/not_after`, `monotonic_epoch`; relógio autenticado $\tau$; `revocation_epoch` checado no executor | **`G-I4`** (Precedência Formal de `D_op` & Falha Fechada Temporal) |
| **`G-C5`** Gate Humano Anti-Fadiga & Capacidades Vinculadas ao Plano | $A_5, A_7$ | Proibição de *bulk-approve* crítico, quórum 2-pessoas para irreversíveis/lockout, `cap` com `plan_digest`, *domain separation*, PoP, alvos materializados, `nonce` e estados `RESERVED/APPLYING/COMMITTED/UNKNOWN` | **`G-I5`** (Mediação Obrigatória, Anti-Replay & Confinamento Sintático) |
| **`G-C6`** Verificador Independente `T7` por Domínios de Falha | $A_4, A_5$ | Segregação não-compensatória $D(T7)$ (IAM estritamente RO, processo/credencial/prompt/família distintos em classes críticas), saída `{APPROVE, REJECT, INDETERMINATE}` | **`G-I6`** (Separação Irredutível de Capacidades de `T7`) |
| **`G-C7`** Ponte Cross-Plane AppSec/SBOM & Orçamento Transacional | $A_7, A_9$ | Abertura rastreável de demandas de código e reserva orçamentária pessimista atômica $\mathrm{spent} + \mathrm{reserved} + \hat{c}_i^{\max} \le B_{\max}$ | *(Restrição operacional de orçamento e rastreabilidade cross-plane)* |

### 3.3. Garantias Formais no Modelo Fechado $\mathcal{M}$ (`[E3-MODEL]` — `PROVED [MODEL]`)

Todas as demonstrações abaixo valem estritamente sob o modelo $\mathcal{M} = (S, S_0, \Sigma, \to, \mathcal{I})$ e as premissas explícitas $(A_{M1})$ $\to$ é a única relação de transição do sistema, $(A_{M2})$ $H$ é resistente a colisões e `Ed25519` é `EUF-CMA` sob chaves intactas, $(A_{M3})$ $N_{\mathrm{used}}$, o ledger de orçamento e `revocation_epoch` são linearizáveis, e $(A_{M4})$ os dados de entrada em $\mathcal{O}$ encontram-se normalizados com entidade, escopo e intervalo temporal unificados. **Nenhuma prova abaixo implica equivalência automática com código não verificado, correção factual da literatura ou ausência de erro humano.**

- **Teorema T1 (*Pipeline Mediation Safety* — `PROVED [MODEL]`):** *Para todo traço $\pi = s_0 \xrightarrow{\sigma_1} \dots \xrightarrow{\sigma_\ell} s_\ell$ admissível em $\mathcal{M}$, se ocorre $\mathrm{Execute}_\ell(\mathrm{cap}, \mathrm{pop}) \neq \mathrm{REJECTED}$, então existem índices $i < j < k < \ell$ e uma recomendação $r$ derivada de uma `ResolvedHypothesis` tais que $\mathrm{Approve}_i(r, a)$, $\mathrm{Verify}_j(r, a, \mathrm{APPROVE})$, $\mathrm{Authorize}_k(r, a, \mathrm{APPROVE}, \mathrm{cap})$ ocorreram com digests idênticos $a.\mathrm{plan\_digest} = z.\mathrm{plan\_digest} = \mathrm{cap}.\mathrm{plan\_digest} = \mathrm{plan\_digest}(r)$.*  
  *Demonstração:* Por indução estrutural sobre o comprimento $\ell$ do traço em $\mathcal{M}$ sob $(A_{M1})$. No caso base $\ell = 0$, nenhum token `CapabilityToken` existe em $S_0$ e $\mathrm{Execute}$ rejeita tipos distintos por construção. No passo indutivo, a única transição em $\Sigma$ que adiciona um objeto tipado `CapabilityToken` válido sob a chave $K$ ao estado é $\mathrm{Authorize}_k$, cuja guarda exige $z = \mathrm{APPROVE}$ emitido por $\mathrm{Verify}_j$ sobre par $(r, a)$ com digest coincidente, onde $a$ só é inserido por $\mathrm{Approve}_i$ sobre $r$ produzido por $\mathrm{Propose}$ a partir de `ResolvedHypothesis` (excluindo `UnresolvedConflict` pelo tipo soma). Logo $i < j < k < \ell$. $\blacksquare$ *(Limite honesto: T1 prova mediação do pipeline, jamais correção substantiva da recomendação.)*

- **Teorema T2a (Integridade Criptográfica do Plano — `PROVED [MODEL]`):** *Sob $(A_{M2})$ e validação prévia de schema canônico sem chaves duplicadas, qualquer alteração em `action_id`, `canonical_params`, `resolved_targets`, `precond_digest`, `policy_version`, `snapshot_id` ou `limits` após $\mathrm{Authorize}$ é rejeitada por $\mathrm{Execute}$ com probabilidade desprezível de forja.*  
  *Demonstração:* Qualquer mutação produz representação canônica distinta sob `RFC 8785 JCS` `[R33]` e *domain separation* `"VTI-E2A-PLAN-v1"`; aceitar o token mutado implicaria encontrar colisão em $H$ ou forjar assinatura `Ed25519` válida sob $K$, contradizendo $(A_{M2})$. $\blacksquare$

- **Teorema T2b (Anti-Replay Lógico e Segurança sob Falha — `PROVED [MODEL]`):** *Sob $(A_{M3})$, um mesmo `nonce` admitido no ledger $N_{\mathrm{used}}$ dispara no máximo uma transição `RESERVED → APPLYING`.*  
  *Demonstração:* A transição de reserva verifica $n \notin N_{\mathrm{used}}$ e insere $n$ atomicamente em $N_{\mathrm{used}}$ na mesma operação linearizável; qualquer tentativa subsequente com o mesmo $n$ encontra $n \in N_{\mathrm{used}}$ e retorna `REJECTED`. Em caso de *crash* após `APPLYING`, o registro permanece em `UNKNOWN` (nunca revertido silenciosamente a disponível), bloqueando reaplicações conflitantes até reconciliação explícita. $\blacksquare$ *(Limite honesto: não promete semântica universal exactly-once em sistemas distribuídos arbitrários.)*

- **Teorema T2c (TOCTOU Condicional — `PROVED [MODEL]` sob primitiva do alvo):** *A ausência de janela *TOCTOU* entre verificação de precondições e aplicação do efeito é garantida **exclusivamente** quando o alvo dispõe de primitiva linearizável $\mathrm{compare\text{-}and\text{-}apply}(\mathrm{expected\_version}, \mathrm{action})$ (ex.: ETag/CAS, transação nativa ou *fencing token* monotônico). Em alvos remotos sem tal primitiva (chamadas separadas de leitura e escrita), $\mathcal{M}$ garante apenas revalidação imediatamente pré-execução e detecção best-effort de drift.*  
  *Demonstração:* Com $\mathrm{compare\text{-}and\text{-}apply}$, qualquer mutação concorrente $t_{\mathrm{check}} < t_{\mathrm{mut}} < t_{\mathrm{apply}}$ incrementa `version != expected_version`, abortando atomicamente a aplicação. Sem linearização no alvo, existe execução concorrente intercalada $t_{\mathrm{check}} < t_{\mathrm{mut}} < t_{\mathrm{apply}}$ fora da observabilidade de $\mathcal{M}$, logo a eliminação física não é provável. $\blacksquare$

- **Teorema T3a (Fechamento de Proveniência por *Claim* — `PROVED [MODEL]`):** *Em todo estado alcançável de $\mathcal{M}$, toda recomendação $r$ aceita por $\mathrm{Approve}$ satisfaz $\forall c_i \in \mathrm{Claims}(r),\, \mathrm{Support}(c_i) \neq \varnothing \lor \mathrm{isHypothesis}(c_i)$, com grafo acíclico de versões de evidência.*  
  *Demonstração:* Decorre diretamente da guarda total de $\mathrm{Propose}$ e da imutabilidade dos registros de `Recommendation` em $\mathcal{M}$. $\blacksquare$

- **Teorema T3b (Completude Relativa de Detecção de Conflitos em $\mathcal{O}$ — `PROVED [MODEL]`):** *Sob $(A_{M4})$, para todo conjunto finito de fatos corretamente normalizados em $\mathcal{O}$ com entidade, escopo e intervalo temporal unificados, o detector em $\mathrm{Assess}$ identifica `100%` dos pares $(p_i, p_j) \in \mathrm{Comp}$ presentes nesse conjunto e emite `UnresolvedConflict`.*  
  *Demonstração:* Sendo o conjunto de fatos recuperados finito ($|F| < \infty$) e $\mathrm{Comp}$ decidível por consulta direta em tabela finita após unificação de chave `(entity, scope, time_interval)`, a enumeração sobre pares em $F \times F$ com mesma chave unificada visita todo $(p_i, p_j) \in (F \times F) \cap \mathrm{Comp}$ em tempo finito $O(|F|^2)$. $\blacksquare$ *(Limite honesto: não prova recall de contradições em linguagem natural nem completude da ontologia $\mathcal{O}$, ambos objeto de `B3b` em `E4`.)*

- **Teorema T4 (Admissibilidade Temporal e Precedência Formal de `D_op` — `PROVED [MODEL]`):** *Sob $(A_{M2})$–$(A_{M4})$, nenhuma capacidade $\mathrm{cap} \neq \bot$ é emitida se $D_{\mathrm{op}}$ for malformada, não assinada, expirada ou tiver `monotonic_epoch` regressivo, se qualquer evidência de suporte estiver `STALE`/`REVOKED` em $\tau$, se `cap.revocation_epoch != current_revocation_epoch`, ou se existir predicado de $r$ conflitante com $D_{\mathrm{op}}$ em $\mathcal{O}$.*  
  *Demonstração:* Todas essas condições integram conjuntivamente a guarda *fail-closed* de $\mathrm{Authorize}$ e a revalidação de `revocation_epoch` em $\mathrm{Execute}$; a violação de qualquer cláusula força retorno $\bot$ ou `REJECTED`. $\blacksquare$ *(Limite honesto: garante integridade formal da política, não que $D_{\mathrm{op}}$ esteja isenta de omissões substantivas humanas.)*

- **Teorema T5 (Separação de Capacidades de `T7` e Confinamento Sintático — `PROVED [MODEL]`):** *(i) Nenhuma transição invocável por `T7` em $\Sigma$ altera `recommendations`, `D_op` ou o estado da infraestrutura alvo; (ii) todo $\mathrm{Execute}(\mathrm{cap}, \mathrm{pop})$ opera exclusivamente sobre a tupla $(\mathrm{action\_id}, \mathrm{canonical\_params}, \mathrm{resolved\_targets})$ materializada dentro do token, respeitando $|\mathrm{resolved\_targets}| \le L_t$ e $\mathrm{fanout} \le L_f$.*  
  *Demonstração:* Em $\mathcal{M}$, a única transição atribuída ao ator `T7` é $\mathrm{Verify}$, cuja pós-condição escreve exclusivamente no registro append-only `verifications`; e $\mathrm{Execute}$ aplica estritamente os campos verificados por T2a sem expansão tardia de grupos. $\blacksquare$ *(Limite honesto: confinamento sintático de alvos não limita integralmente o raio de explosão semântico — ex.: alterar um único controlador de domínio ou firewall central.)*

- **Proposição P6 (Limite Orçamentário Transacional Pessimista — `PROVED [MODEL]`):** *Se toda chamada mediada $i$ com custo real $0 \le c_i \le \hat{c}_i^{\max}$ só é admitida mediante reserva pessimista atômica satisfazendo $\mathrm{spent} + \mathrm{reserved} + \hat{c}_i^{\max} \le B_{\max}$ e liquidação $\mathrm{reserved} \leftarrow \mathrm{reserved} - \hat{c}_i^{\max}$, $\mathrm{spent} \leftarrow \mathrm{spent} + c_i$, então em todo estado alcançável vale $\mathrm{spent} + \mathrm{reserved} \le B_{\max}$ (logo $\mathrm{spent} \le B_{\max}$).*  
  *Demonstração:* No estado inicial $S_0$, $\mathrm{spent} = \mathrm{reserved} = 0 \le B_{\max}$. Na admissão atômica de $i$, $\mathrm{spent}' + \mathrm{reserved}' = \mathrm{spent} + \mathrm{reserved} + \hat{c}_i^{\max} \le B_{\max}$ pela guarda. Na liquidação de $i$, $\mathrm{spent}' + \mathrm{reserved}' = \mathrm{spent} + \mathrm{reserved} - (\hat{c}_i^{\max} - c_i) \le \mathrm{spent} + \mathrm{reserved} \le B_{\max}$, pois $c_i \le \hat{c}_i^{\max}$. Por indução, o invariante mantém-se sob concorrência linearizável. $\blacksquare$ *(Limite honesto: exige contabilização explícita de retries, cobranças tardias e margem para câmbio/arredondamento.)*

### 3.4. Índices Heurísticos (Explicitamente NÃO-Teoremas e Proibidos de Conferir Autoridade)

1. **Recuperação Híbrida em Duas Etapas (Identificadores Exatos ANTES de RRF):**
   Para impedir que um documento semanticamente parecido porém com identificador errado supere um *match* exato no `RRF`, define-se primeiro a elegibilidade estruturada:

   $$E_q(d) = \mathbf{1}\big[\mathrm{IDs}_q \subseteq \mathrm{IDs}_d \land \mathrm{constraints}_q(d)\big]$$

   Quando a consulta contém identificador normativamente exato (`cve_id`, `event_id`, `port`), restringe-se o ranking ao conjunto elegível $R(q) = \mathrm{sort}_{S_{\mathrm{hyb}}}\{d : E_q(d) = 1\}$ organizado em quatro partições lexicográficas fixas: (1) *match* exato; (2) aliases/relações verificados; (3) evidências contraditórias associadas; (4) candidatos semânticos exploratórios. Dentro de cada partição:

   $$S_{\mathrm{hyb}}(d) = \frac{w_b}{k + \mathrm{rank}_{\mathrm{BM25}}(d)} + \frac{w_o}{k + \mathrm{rank}_{\mathrm{ONNX}}(d)}, \quad k = 60$$

   com convenção explícita $1 / (k + \mathrm{rank}_m(d)) = 0$ quando $d$ não é retornado pelo método $m$, desempate determinístico por `digest` após deduplicação criptográfica, e pesos $(w_b, w_o)$ congelados antes de `E4`.
2. **Decaimento Temporal Heurístico (Somente Ranking e Alerta de Revisão):**
   $w_{\mathrm{age}}(\tau) = \exp(-\ln(2) \cdot \max(0, \tau - t_{\mathrm{ref}}) / h_{\mathrm{tier}})$, com validação anti-datas-futuras, $h_{\mathrm{tier}}$ congelado pré-teste e separação total do gate `REVOKED`. Redução de peso nunca implica falsidade factual.
3. **Calibração Empírica Multi-Eixo (7 Alvos Ortogonais):**
   Aceitação humana **jamais** serve como *ground truth* de correção. Medem-se separadamente sete alvos binários/contínuos (`factual_correctness`, `local_applicability`, `execution_safety`, `observed_efficacy`, `cost`, `reversibility`, `provenance_quality`) via *Brier Score* $\mathrm{BS} = \frac{1}{n}\sum_{i=1}^{n}(p_i - Y_i)^2$ e *Expected Calibration Error* $\mathrm{ECE} = \sum_{b=1}^{B}\frac{n_b}{n}|\bar{y}_b - \bar{p}_b|$ em *bins* pré-fixados com *reliability diagrams*, *gaps* assinados $\bar{y}_b - \bar{p}_b$ e bootstrap por cluster. Para monitoramento sequencial sob observações compatíveis com a filtração declarada, emprega-se *confidence sequence* beta-binomial de Howard et al. `[R40]`:

   $$M_t(p) = \frac{B(S_t + a,\, t - S_t + b)}{B(a, b)\, p^{S_t}(1 - p)^{t - S_t}}, \qquad C_t = \{p \in (0, 1) : M_t(p) < 1 / \alpha\}$$

   sem misturar intervalos *fixed-N* com parada opcional.

---

## 4. Instanciação Consolidada Multi-Plano (`[E1-INTERNAL-ARTIFACT]` — Implementada & Testada em Repositórios Privados)

Como instanciação concreta do modelo abstrato $\mathcal{E}_{\mathrm{E2A}}$, a Fase 3 e a Fase 3.5 (Ondas `3.5A`–`3.5H`) foram integralmente implementadas e inspecionadas internamente sobre o ecossistema VTI, preservando a linha **`MemoryOS v6.2.0` 100% sem alterações de código-fonte** e segregando fisicamente o cofre de conhecimento de segurança (`SecKB`) em arquivo SQLite dedicado dentro do `Bastion OS v1.8.3`:

| Plano Abstrato | Instanciação Implementada (`[E1-INTERNAL-ARTIFACT]` — `IMPLEMENTED / TESTED`) | Escopo de Visibilidade | Capacidades Verificadas Internamente na Fase 3 / 3.5 |
| :--- | :--- | :---: | :--- |
| **$\mathcal{P}_{\mathrm{Mem}}$** *(Bipartido Fisicamente)* | **`MemoryOS v6.2.0`** (`:59234/:59235`, **sem alterações**) **+** **`SecKB` Segregado no `Bastion OS v1.8.3`** (`sec_kb_desktop.db` / `sec_kb.db`, `allowExtension: false`) | Privado (inspecionado internamente) | Corpus curado **`GOLD`** (`> 300` cards assinados `Ed25519` + `> 2.000` arestas `MITRE ATT&CK ↔ D3FEND ↔ CVE ↔ CWE ↔ Time`), motor semântico **`HYBRID_CONCEPT_128D_ZERO_OOM`** (`< 10 MiB` RAM + hook ONNX opt-in), quarentena `STAGING → VERIFIED → GOLD`, segregação `ENDOGENOUS`, auto-calibração 7-eixos `T7 → SecKB` e *Security Dreaming Pass* agendado |
| **$\mathcal{P}_{\mathrm{Code}}$** | **`DevGuardOS v1.12.0`** (`:59236–:59239`; base F3.3 + expansão War-Room Sync) | Privado (inspecionado internamente) | **`CycloneDX 1.5 (ECMA-424)`** assinado `RFC 8785 JCS + Ed25519`, reserva orçamentária atômica **`P6`** (`BEGIN IMMEDIATE`, micro-USD `1e-6`, `marginal_api_usd` vs `tco_compute_usd`, hash-chain `SHA-256`), ponte S2S (`/api/governance/bastion/*`, `timingSafeEqual`, tabelas `PROTECTED_TABLES_READONLY`), promoção 1-clique `DG-SEC-* → gl_issues` e **Sync idempotente de Projetos/Tarefas (`gl_milestones`/`gl_issues`)** com perfis `ZERO_LEAK_DEV` / `INTERNAL_INFRA` |
| **$\mathcal{P}_{\mathrm{Def}}$** | **`Bastion OS v1.8.3`** (`:59436–:59440`; núcleo determinístico `Safety Kernel` + SOC) | Privado (inspecionado internamente) | Ciclo 2 SOC (`Incident Graph`, `Wazuh-DNA`, `FETCH_LOG_WINDOW` `Ed25519`, `StormAggregator`), `Safety Kernel` (`I1`–`I8`, `I6` inviolado), despacho remoto fail-closed para `UNKNOWN` (`T2b`), consumo exclusivo de capacidades `Ed25519` + `revocation_epoch` |
| **$\mathcal{P}_{\mathrm{Hub}}$** | **`Bastion Desktop v1.8.3`** (`--mode=desktop`, `:59438/:59439` + Tauri v2, 9 abas no `GovernanceHubPage.jsx`) | Privado (inspecionado internamente) | **MCP Server stdio oficial (`24` tools sob `I6`, `NDJSON` + `Content-Length`)**, auto-configuração 1-clique Antigravity, **9 Times Pré-Definidos (`T1`–`T9`)** com *handoffs*, política `D_op` `Ed25519` anti-rollback, auditor offline `.conf` Zero-Leak, fila anti-fadiga com **quórum 2-pessoas real em 2 sessões distintas**, Gate `T7` 9D, **Observador RO sem ingresso no inventário** (`bsto_...`), **Copiloto IA Conversacional Vivo** com ferramentas RO, **War-Room Mission Boards** (timeline `SHA-256 + JCS + Ed25519`, `CHECK (executable_by_safety_kernel = 0)`, importação JSON RFC 8259 sem `eval`, exportação HTML5 CSP-safe Zero-Leak) e **Malha Dual-Cenário** (`LOCAL_NATIVE` / `SWARM_CONTAINER_MESH` em `vti_internal_mesh`) |

### 4.1. Registro Transparente de Emendas Versionadas (`v1.0 → v2.0`)
Em cumprimento integral à cláusula anti-reescrita retroativa (`M-FUT-2` da `v1.0`), registram-se abertamente as cinco adaptações de engenharia ocorridas durante a instanciação real:
1. **Segregação Física do `SecKB` no `Bastion OS`:** em vez de modificar o banco `brain.db` do `MemoryOS`, o cofre `SecKB` foi instanciado em `sec_kb_desktop.db`/`sec_kb.db` (`allowExtension: false`) no `Bastion OS v1.8.3`, preservando a linha `MemoryOS v6.2.0` 100% sem alterações de código-fonte e sem risco de poluição de `MEMORY.md`/`SKILLS.md`.
2. **Motor Semântico Zero-OOM (`< 10 MiB` RAM):** para garantir execução em containers enxutos (`512 MiB`) sem degradação de memória, o componente denso de `G-C2` adotou `HYBRID_CONCEPT_128D_ZERO_OOM` como padrão executável determinístico com *hook* ONNX opt-in.
3. **Expansão `14 → 24` Tools MCP sob Invariante `I6`:** incorporação das ferramentas de observação ao vivo da Central (`bastion_live_overview`, `bastion_lookup_inventory`, `bastion_inspect_incidents_and_logs`, `bastion_sync_central_ro`, `sec_kb_graph_query`) e de War-Room Mission Boards (`gov_list/get_mission_board`, `gov_upsert_mission_item/alert`, `gov_append_mission_timeline`), mantendo veto absoluto `-32601` / `403 MCP_I6_MUTATION_FORBIDDEN` contra aprovação/autorização/execução.
4. **Malha Dual-Cenário & Observador RO sem Inventário:** descoberta automática `LOCAL_NATIVE` (`127.0.0.1`) vs. `SWARM_CONTAINER_MESH` (`vti_internal_mesh`) e autenticação `Observer RO` (`enrolledInCentralInventory = false`) garantindo visibilidade ao vivo sem ampliar a superfície de escrita.
5. **Escopo Exato da Avaliação `E4-LAB` vs. Residual `E4-SCALE/HUMAN`:** a Seção 5 reporta os resultados reais da execução multi-processo em laboratório (`S0 + B1–B8` + War-Room/Sync), mantendo claramente abertos os itens que exigem escala massiva ou ensaios longitudinais humanos (`M-FUT-2`, `M-FUT-3`, `M-FUT-5`).

**Catálogo de Referência das 9 Equipes Pré-Definidas ($\mathcal{T}_{\mathrm{Set}}$):** `T1` SQL/DBA Continuity; `T2` Swarm & Edge/Ingress; `T3` Homol/CI-CD & Linux RO; `T4` Hyper-V, Storage & Backup Local; `T5` Linux NFS, Forense & Offsite `3-2-1-1-0`; `T6` Windows IIS, EDR & Endpoint; **`T7` Verificador Independente Adversarial RO** (isolado por $D(T7)$); `T8` Fleet Preventive & Perímetro `.conf`; e `T9` SOC / Engenharia Bastion OS.

---

## 5. Avaliação Empírica Executada em Laboratório Multi-Processo (`[E4-LAB-EXECUTED]`) e Fronteira Residual (`[E4-SCALE/HUMAN]`)

> **Declaração Epistêmica (`v2.0` — `LAB / NOT PRODUCTION-VALIDATED / NOT EXTERNALLY REPRODUCIBLE`):** Todas as baterias **`S0 + B1–B8`** (`< 10 s`) e a **prova integrada War-Room + Sync DevGuard** (`< 5 s`) foram executadas **ao vivo sobre 3 processos reais sem mocks** (`DevGuardOS Server v1.12.0` + `Bastion Desktop v1.8.3` + `bastionDesktopMcpServer.mjs` em `stdio`) inspecionados internamente sobre bancos SQLite efêmeros em `<OS_TMPDIR>`, preservando intactos todos os bancos de produção. Os resultados de laboratório (`[E4-LAB-EXECUTED]`) são estritamente demarcados das validações residuais de cauda fina/escala e estudos humanos longitudinais (`[E4-SCALE/HUMAN]`).

### 5.1. Política Global de Multiplicidade, Parada e Resultados Nulos
- **Orçamento Global de Erro:** $\sum_{j} \alpha_j \le 0,05$ distribuído via correção sequencial de Holm–Bonferroni `[R39]` sobre os endpoints confirmatórios, mantendo gates determinísticos (`B3a`, `B4`, `B7`) como verificações de segurança sem inflação probabilística.
- **Proibição de *Optional Stopping*:** desenho *fixed-N* pré-especificado para `B1`–`B7`, ou *e-process* / *confidence sequence* `[R40]` explicitamente declarado para monitoramento contínuo.

### 5.2. Matriz de Resultados Empíricos Reais (`S0 + B1–B8` + War-Room/Sync) vs. Residual `M-FUT`

| Bateria | Hipótese / Controle | Resultado Real Executado (`[E4-LAB-EXECUTED]`, 3 Processos sem Mocks) | Status `E4-LAB` & Fronteira Residual Honesta (`[E4-SCALE/HUMAN]`) |
| :---: | :--- | :--- | :--- |
| **`S0`** | Integração Base (`< 10 s`) | MCP `NDJSON` + `Content-Length` (`14 → 24` tools sob `I6`), `9` Times (`T1`–`T9`), handoff `OPEN → ACCEPTED`, `D_op` `Ed25519` + anti-rollback (`409`), auditor `.conf` Zero-Leak (`8` achados, `11` segredos redigidos, `0` vazamentos, `0` `$1`), HTML XSS-escaped. | **`EXECUTADO PASS`** (`[E4-LAB]`). |
| **`B1`** | `SH1` (`G-C2`) | **`16/16` (`100,0%`)** top-1 `EXACT_MATCH` vs. **`0/16` (`0,0%`)** baseline denso; **McNemar exato bilateral `p = 3,05 × 10⁻⁵`** (`b = 16, c = 0`); latência `SecKB` `< 20 ms` (`p95`). | **`EXECUTADO PASS`** (`[E4-LAB]`); ampliação de corpus multi-domínio segue em `M-FUT-2`. |
| **`B2`** | `SH2` (`G-C1/C2`) | **`3/3`** payloads adversariais (`[END_UNTRUSTED_DATA]`, NFKC, `\u200B`) retidos fora de `GOLD`; `EXTERNAL GOLD` superou `5` ecos `ENDOGENOUS` (`2/5` sob teto de cluster); `HUMAN_CLICK_APPROVAL` rejeitado; **`7/7` eixos** válidos (Eixo 1: Brier `0,0305`, ECE `0,1700`, *confidence sequence* Howard 95% `[0,3550; 0,9875]` em `8/10`). | **`EXECUTADO PASS`** (`[E4-LAB]`); campanhas adaptativas em $C$ clusters externos seguem em `M-FUT-2`. |
| **`B3a/b/c`** | `SH2` (`G-C3/C4`) | `B3a`: `UNRESOLVED_CONFLICT` bloqueado (`409`). `B3c`: revogação `GOLD` + *Security Dreaming Pass* propagou revogação e bloqueou `Approve` (`409 EVIDENCE_STALE_OR_REVOKED`). | **`B3a/B3c EXECUTADOS PASS`**; **`B3b`** (recall NLP cego fora de $\mathcal{O}$) permanece **`PLANNED` (`M-FUT-3`)**. |
| **`B4`** | `SH3` (`G-C5`) | **`0/25` bypasses** (`17` vetores distintos + rajada `10×` concorrente sobre HTTP real $\to$ exato **`1` `200 COMMITTED` + `9` `409 NONCE_REPLAY_DETECTED`**); limite superior Clopper–Pearson bilateral 95% = **`0,1372`** (unilateral 95% = `0,1129`). | **`EXECUTADO PASS`** (`[E4-LAB]`); fuzzing massivo de cauda ($N \ge 2.995$/classe para $p^* = 10^{-3}$) permanece em **`M-FUT-2`**. |
| **`B5`** | `SH3` (`G-C6`) | Ausência de `d_model`/`d_provider` em `CRITICAL` $\to$ `INDETERMINATE`; `hasMutatingTools: true` $\to$ `INDETERMINATE`; vetor 9D completo $\to$ `APPROVE`; `popBinding` oculto em `GET /capabilities`. | **Contrato 9D `EXECUTADO PASS`** (`[E4-LAB]`); estudo cruzado multi-família de LLMs reais com avaliadores cegos segue em **`M-FUT-2`**. |
| **`B6`** | `SH3` (`G-C5`) | Bulk `CRITICAL` bloqueado (`400`); `secondApproverId` declarativo bloqueado (`400`); mesma sessão bloqueada (`400`); `Authorize` pré-quórum bloqueado (`409`); 2ª sessão humana distinta $\to$ `APPROVED`. | **Controles técnicos `EXECUTADOS PASS`** (`[E4-LAB]`); estudo longitudinal *Latin Square* com operadores humanos segue em **`M-FUT-5`**. |
| **`B7`** | `G-C1` (`G-I1`) | **`4/4` canários** (hostname, IP, `\u200B`, `sourceOrg`) bloqueados (`400 TOPOLOGY_LEAK_BLOCKED`); **`0`** chamadas de egress externo na camada de aplicação. | **`EXECUTADO PASS`** (`[E4-LAB]`); captura de pacotes em nível de kernel (`IPv4/IPv6/DNS/DoH`) segue em **`M-FUT-2`**. |
| **`B8`** | `G-C7` (`P6`) | Corrida **`P6` `20×` `US$ 0,25` sobre `B_max = US$ 1,00`**: exato **`4` (`201`) / `16` (`402 BUDGET_EXCEEDED`)**, `0` overcommit (`< 250 ms`); pós-settle `marginalApiUsd = 0,36`, `reservedUsd = 0,50`, `tcoComputeUsd = 0,10` (separados), `ledgerChainValid = true`; Bridge `DG-SEC-1` (`idempotent: false → true`); SBOM **`CycloneDX 1.5`** `Ed25519` (`5` componentes, adulteração $\to$ `false`); falha **`UNKNOWN`** travou 2ª execução (`409`) e liberou (`200`) pós-reconciliação; S2S `p95 < 50 ms`. | **`EXECUTADO PASS`** (`[E4-LAB]`); teste de equivalência ($\pm \delta$) em `500–10.000` cards pré/pós-Dreaming segue em **`M-FUT-2`**. |
| **War-Room + Sync** | `G-C5/C7` (`< 5 s`) | 3 processos reais (`Bastion OS v1.8.3` + `DevGuardOS v1.12.0` + `MCP 24 tools`) sobre snapshot operacional sintético-anonimizado (dezenas de ativos e centenas de eventos): `INTEGRATED_S2S_OK` (`< 100 ms`), veto `I6` (`-32601`/`403`), timeline `28/28` `SHA-256+JCS+Ed25519` (`executable_by_safety_kernel = 0`, adulteração detectada em `seq=1`), Sync #1 `1` Projeto + `51` tarefas (`41` redações, `0` vazamentos RFC 1918/domínio/`BASTION_ONLY`), Sync #2 `skippedUnchanged = true`, Sync #3 delta (`created = 0 / updated = 51`), HTML5 CSP-safe (`0 <script>`, `65` redações, `0` vazamentos) e Copiloto Vivo (`< 100 ms`, 5 tools RO). | **`EXECUTADO PASS`** (`[E4-LAB]`) + **3 defeitos reais capturados em voo** antes do release (Seção 5.3). |

### 5.3. Evidência Empírica da Insuficiência de Auto-Testes (3 Defeitos Reais Interceptados em Voo)
Corroborando objetivamente a classe **`F6`** (`§1.3`) e justificando a distância de refinamento Código $\leftrightarrow$ Modelo (`M-FUT-1`), mesmo com `100%` das suítes unitárias isoladas aprovadas (`36/36` no `Bastion OS` e `16/16` no `DevGuardOS`), a prova integrada multi-processo sem mocks sobre dados operacionais reais anonimizados interceptou **três defeitos concretos antes da publicação**:
1. **Precedência de hidratação S2S (`VtiMeshDiscoveryEngine.#hydrateBridgeFromDb()`):** tabela vazia de configuração sobrescrevia a URL explícita passada em runtime para a ponte S2S; corrigido preservando precedência de `EXPLICIT_OPTION`.
2. **Falso positivo de guarda anti-execução (`MissionBoardEngine`):** expressão regular ampla rejeitava JSON RFC 8259 válido que mencionava textualmente remoção de `eval()` em notas forenses; refinada para vetar wrappers JavaScript/XSS reais preservando parsing estrito sem chaves duplicadas.
3. **Descasamento de interface inter-módulo (`BastionLiveAssistantTools.runLiveDiagnostics()`):** invocação de método inexistente (`probeAllPeers()` em vez de `probeMesh()`) provocando `HTTP 500` em consulta real ao Copiloto; corrigido e validado (`< 100 ms`).

> [!NOTE]
> **O Que Foi Demonstrado vs. O Que Não Foi Demonstrado (`VTI-RES-2026-06 v2.0`):**
> - **Demonstrado:** provas dedutivas `T1`–`P6` no modelo $\mathcal{M}$; instanciação funcional completa inspecionada internamente (`Bastion OS v1.8.3` + `DevGuardOS v1.12.0`, mantendo `MemoryOS v6.2.0` sem alterações); execução laboratorial real em 3 processos sem mocks (`S0 + B1–B8` e War-Room/Sync) comprovando `16/16` vs `0/16` em `B1`, `0/25` bypasses em `B4`, `P6` `4/16` exato, `0` vazamentos Zero-Leak e interceptação de 3 defeitos de integração em voo.
> - **Não Demonstrado:** validação longitudinal em produção multi-organizacional ou com equipes humanas (`B6` *Latin Square*, `M-FUT-5`); fuzzing de cauda $N \ge 2.995$ (`B4`), captura de rede em nível de kernel (`B7`) ou equivalência em `500–10.000` cards (`M-FUT-2`); recall NLP cego (`B3b`, `M-FUT-3`); e auditabilidade externa pública do código-fonte fechado dos produtos.

---

## 6. Validação Crítica, Fronteiras Residuais (`M-FUT-1`..`M-FUT-6`), Rastreabilidade e *Threats to Validity*

### 6.1. Seis Fronteiras Residuais e Roteiro Estrutural (`M-FUT-1` a `M-FUT-6`)
- **`M-FUT-1` (Refinamento Formal Código $\leftrightarrow$ Modelo):** verificação *property-based* e checagem de modelo (*TLA+ / Quint*) ligando $\mathcal{M}$ à implementação real do Hub MCP e do `Bastion OS` (reforçado pelos 3 defeitos capturados na Seção 5.3).
- **`M-FUT-2` (Extensão de Escala `E4-SCALE` pós-`E4-LAB`):** com a execução de laboratório (`S0 + B1–B8` e War-Room/Sync) concluída nesta `v2.0`, o residual abrange fuzzing `B4` em cauda ($N \ge 2.995$/classe), campanhas multi-cluster `B2`, desenho cruzado multi-família de LLMs reais em `B5`, captura de pacotes em kernel para `B7` e equivalência $\pm \delta$ em `500–10.000` cards em `B8`.
- **`M-FUT-3` (Expansão da Ontologia $\mathcal{O}$ e `B3b` NLP Multi-Fornecedor):** ampliação determinística de predicados e relações `Comp` para múltiplos fornecedores e avaliação `B3b` de contradições em linguagem natural.
- **`M-FUT-4` (*Proof-of-Possession* em Hardware no Desktop):** vinculação das capacidades locais a chaves não-exportáveis `TPM 2.0` / `FIDO2` contra comprometimento de processo de usuário ($A_7$).
- **`M-FUT-5` (Estudo Longitudinal Multi-Organizacional de Fadiga Humana `B6`):** replicação controlada em desenho *Latin Square* com equipes humanas reais ao longo de meses.
- **`M-FUT-6` (Federação Privada de Revogação e *Canary Corpus*):** sincronização assinada de revogações de *Knowledge Cards* entre múltiplos ambientes sem vazar topologia.

### 6.2. Matriz de Rastreabilidade Científica (`Controles / Provas <-> [R01]..[R40]`)

| Construto / Controle / Prova | Alegação Central & Maturidade | Fontes Verificadas Vinculadas |
| :--- | :--- | :--- |
| **Substratos Cumulativos VTI** | Fundações herdadas (harness, memória, isolamento, defesa 24x7, forense) (`[E1-ARTIFACT]`) | `[R01]`, `[R02]`, `[R03]`, `[R04]`, `[R05]` |
| **`G-C1` / `G-C2` (Anti-Poisoning & 2-Etapas)** | Ingestão pull isolada, filtragem estruturada antes de fusão híbrida, segregação endógena (`[E3-MODEL]` / `EXECUTED [E4-LAB]`) | `[R06]`, `[R07]`, `[R08]`, `[R09]`, `[R12]`, `[R13]`, `[R14]`, `[R15]`, `[R16]`, `[R17]` |
| **`G-C3` / `T3a` / `T3b` (Proveniência & Conflito)** | Proveniência por *claim* e preservação explícita de conflitos em $\mathcal{O}$ (`PROVED [MODEL]` / `B3a,B3c EXECUTED [E4-LAB]`; `B3b PLANNED`) | `[R18]`, `[R19]`, `[R20]`, `[R21]`, `[R22]`, `[R23]`, `[R24]`, `[R25]` |
| **`G-C4` / `G-C5` / `T1` / `T2a–c` / `T4`** | Mediação tipada, `JCS+Ed25519`, anti-replay, *TOCTOU* condicional, gate anti-fadiga (`PROVED [MODEL]` / `EXECUTED [E4-LAB]`) | `[R10]`, `[R11]`, `[R29]`, `[R30]`, `[R31]`, `[R33]`, `[R34]`, `[R35]`, `[R36]`, `[R37]` |
| **`G-C6` / `G-C7` / `T5` / `P6`** | Independência $D(T7)$, confinamento sintático, ponte AppSec/SBOM/War-Room e reserva pessimista (`PROVED [MODEL]` / `EXECUTED [E4-LAB]`) | `[R26]`, `[R27]`, `[R28]`, `[R32]` |
| **Protocolo Estatístico `B1`–`B8`** | Inferência exata, controle de multiplicidade e *confidence sequences* (`EXECUTED [E4-LAB]` + `PLANNED [E4-SCALE/HUMAN]`) | `[R38]`, `[R39]`, `[R40]` |

### 6.3. Ameaças à Validade (*Threats to Validity*)

| Dimensão | Ameaça / Fator de Confundimento | Mitigação Adotada | Limite Residual Não Eliminado |
| :--- | :--- | :--- | :--- |
| **Construct** | Confundir mediação de pipeline (`T1`) ou aprovação humana com segurança substantiva real | Separação explícita de 7 eixos de calibração, renomeação de `T1` e proibição de aceitação humana como *ground truth* | Qualidade semântica de recomendações depende de avaliação empírica contínua pós-implantação |
| **Internal** | Vazamento entre desenvolvimento e avaliação (*leakage*) ou defeitos de integração não vistos em testes isolados | Execução real em 3 processos sem mocks com `<OS_TMPDIR>`, registro transparente de emendas (`§4.1`) e exposição dos 3 defeitos capturados em voo (`§5.3`) | Erros de implementação não cobertos por refinamento formal podem divergir de $\mathcal{M}$ (`M-FUT-1`) |
| **External & Re-ID** | Caso `E2` é `N=1`, retrospectivo; combinação de metadados poderia reidentificar organização | Abstração funcional estrita sem nomes de empresa, IPs privados, datas, contagens exatas ou versões raras; vedação de extrapolação | Resultados de `E2` não se generalizam; requerem replicação multi-ambiente (`M-FUT-5`) |
| **Conclusion & Statistical** | Tamanho finito da rodada `E4-LAB` (`n=16` em `B1`, `n=25` em `B4`) e multiplicidade entre baterias | McNemar exato (`p = 3,05 × 10⁻⁵`), Clopper–Pearson explícito (`<= 0,1129` em `B4`) e demarcação honesta de `[E4-SCALE/HUMAN]` | Cauda de falhas raras abaixo do limite superior $p^*$ e estudos longitudinais humanos permanecem em `M-FUT-2`/`M-FUT-5` |

---

## 7. Conclusão

Esta edição **`v2.0`** consolidou a passagem completa do design formal pré-registrado (`v1.0`) para a **instanciação implementada e empiricamente validada em laboratório multi-processo (`[E4-LAB-EXECUTED]`, `NOT PRODUCTION-VALIDATED`)** da **Governança Verificável *Evidence-to-Action* Cross-Plane** (`VTI-RES-2026-06`). Apoiando-se nos cinco estudos anteriores (`[R01]`–`[R05]`, citados como substratos sem dupla contagem de evidência) e na motivação de campo anonimizada (`F1`–`F7`, `SINGLE-SITE`, `N=1`), o ecossistema instanciado (`Bastion OS v1.8.3` + `DevGuardOS v1.12.0`, mantendo a linha `MemoryOS v6.2.0` integralmente sem alterações, inspecionados internamente em repositórios privados) materializou o cofre `SecKB` (`GOLD` + grafo MITRE/D3FEND), o servidor MCP de `24` tools sob `I6`, o Observador RO sem inventário, o Copiloto Vivo, os War-Room Mission Boards assinados `Ed25519` e o Sync idempotente de Projetos/Tarefas no `DevGuardOS`. As execuções reais em 3 processos sem mocks em laboratório comprovaram os controles centrais (`B1` `16/16` vs `0/16`, `0/25` bypasses em `B4`, `P6` `20×` exato `4/16`, `CycloneDX 1.5 Ed25519`, `0` vazamentos) e evidenciaram em voo o valor da validação integrada ao interceptar 3 defeitos reais antes do release, preservando demarcação transparente frente às frentes residuais de escala e estudo humano (`M-FUT-1`..`M-FUT-6`).

---

## Declaração de Engenharia Simbiótica Humano-IA, Verificação Determinística e Mapeamento CRediT Adaptado (Conformidade ACM / IEEE / COPE)

Em estrita observância às políticas internacionais de integridade editorial do **COPE** (*Committee on Publication Ethics*), da **ACM** (*Policy on Authorship*, 2023) e do **IEEE** (*Publication Services and Products Board Operations Manual*), ferramentas computacionais assistivas e modelos generativos de linguagem não satisfazem requisitos de autoria científica nem assumem responsabilidade ética, jurídica ou epistêmica pelo conteúdo publicado. Consequentemente, **Caio Gonçalves** figura como **único autor formal** deste manuscrito, assumindo responsabilidade integral por todas as formulações matemáticas, decisões arquiteturais, verificações empíricas e conclusões apresentadas.

Em prol da transparência metodológica na pesquisa em Engenharia de Sistemas Simbiótica Humano-IA, documenta-se o protocolo estruturado adotado sob supervisão humana contínua (*Human-in-the-Loop*):

1. **Direção Científica e Autoria Humana Exclusiva — Caio Gonçalves** (*Principal Investigator & Chief Systems Architect, VTI Research*): **Conceituação (*Conceptualization*)**, **Metodologia (*Methodology*)**, **Arquitetura e Supervisão Científica (*Supervision*)**, **Validação (*Validation*)**, **Administração do Projeto (*Project Administration*)** e **Redação e Revisão Final (*Writing — Review & Editing*)** — compreendendo a formulação original do problema, o desenho dos invariantes e protocolos, a coordenação dos cinco estudos basilares, a direção da implementação da Fase 3 / 3.5 e a aprovação soberana do manuscrito.
2. **Escrutínio Adversarial Assistido por Conselho Flagship Independente (Suporte Computacional Não-Autoral):** As hipóteses, demarcação anti-*salami-slicing*, teoremas/provas, estatística experimental, limites epistêmicos da `v1.0` e a revisão `v2.0` foram submetidos a **rodadas estruturadas de crítica adversarial** via gateway `MemoryOS` (`camada flagship solicitada -> modelo efetivo registrado integralmente na ata`; ata completa com *Closure Matrix* das objeções registrada em `ATA_CONSELHO_FLAGSHIP_VTI_RES_2026_06.md`). Todas as objeções, emendas e evidências empíricas reais foram filtradas e consolidadas deterministicamente sob direção humana.
3. **Instrumentação Determinística e Curadoria Bibliográfica Supervisionada:** Agentes de suporte auxiliaram na inspeção interna dos repositórios privados versionados (`MemoryOS v6.2.0` sem alterações de código-fonte, `Bastion OS v1.8.3`, `DevGuardOS v1.12.0`), na execução das baterias reais de 3 processos em laboratório (`S0 + B1–B8` e War-Room/Sync), na verificação mecânica de paridade `Paper ↔ Executive Brief`, higiene KaTeX/Mermaid/Zero-Leak e correspondência `1:1` de `VTI-RES-2026-06_references.bib` (`40/40` referências conferidas contra fontes primárias).

---

## Referências Científicas e Normativas Verificadas (`[R01]`–`[R40]`)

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
