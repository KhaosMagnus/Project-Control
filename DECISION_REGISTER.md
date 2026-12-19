# PCM-001 — Registro de decisiones y su grado de evidencia

**Estado:** índice de recepción, no reemplazo de los mensajes del Owner. **Fecha:** 2026-11-22. **Autor del índice:** PCM-001/GPT.

| Decisión / asunto | Actor decisor | Disposición y alcance | Fuente y calidad para lector externo |
|---|---|---|---|
| Arquitectura federada previa | Owner, siguiendo propuesta del anterior coordinador según aclaración reciente del Owner | Maestro separado, adoptantes autónomos; la separación no presupone bloqueo absoluto de escritura | Relato Owner observado por PCM-001 en conversación; no export estable aquí; `SECONDARY_ATTRIBUTED` fuera de esa conversación |
| PCM-GOV-PROV-R3-ACCEPTANCE-001 | Owner | `ACCEPT — LOCAL DOCUMENTARY POLICY ONLY`, SHA-256 `325bd44c8ab572cd7229219d7f08325e170c0e0797f9025c1abae4abb0a10cad` | Mensaje directo Owner observado localmente; constancia `PCM-GOV-PROV-R3-ACCEPTANCE-001_LOCAL_OWNER_DECISION_RECORD_2026-11-21.md` SHA-256 `ac4e43a0d123aaa8c32b35b38699132338e791970237c3194442b57b37b8ac81` como relato secundario portable |
| PCM-GOV-PROV-CORR-001-IQA-001 | Dos QA documentales GPT y Grok | GPT `DOCUMENTARY REVISE`; Grok `DOCUMENTARY PASS (CONDITIONAL)`; no aceptación R2 | Informes con SHA-256 en `ARTIFACT_INDEX.md`; verificar los textos originales antes de su reproducción |
| PCM-GOV-PROV-CORR-001-IQA-002 | Owner | **NO GRANT emitido** para nueva QA R3; existió únicamente propuesta redactada por PCM-001 | No confundir WritingBlock preparado por agente con mensaje Owner emitido |
| PCM-G2B-P8-UNI | Owner | Aceptación final pendiente; QA favorable de diseño no la reemplaza | Estado documental relatado en fuentes congeladas; sin decisión de aceptación observada |
| PCM-G2-B | Owner | Aceptación global no concedida; no conformidad histórica vigente | Contratos y QA históricos; no reconstruir autorizaciones exactas a partir de resúmenes |
| PCM-BOOTSTRAP-RECOVERY-001 | Owner | Orden contemporánea de continuar documentación en Project Control; alcance interpretado exclusivamente como checkpoint documental aditivo en `meta/project-control` | Mensajes originales actuales visibles localmente para PCM-001; tercero sin export: `SECONDARY_ATTRIBUTED`. No autorización para `main`, releases, cambios de reglas ni bootstrap total |

**Regla de control:** recomendación del agente, redacción, mensaje Owner, autorización operativa, ejecución y QA son actos separados. Si surge una contradicción con el contrato histórico STOP hasta disposición de la autoridad pertinente.

## Registro posterior de aclaración Owner — 2026-11-22

| PCM-VERSIONING-001 / aclaración de propósito | Owner | Considerar SemVer como **futura regla del protocolo Project Control**, sometida a evaluación de integración; NO adopción de una regla actual ni publicación de nuevas versiones | Mensaje Owner observado por PCM-001 en la conversación; externamente SECONDARY_ATTRIBUTED sin export original. Registro aditivo `decisions/PCM-VERSIONING-001_OWNER_SCOPE_CLARIFICATION_2026-11-22.md` |

La formulación MAJOR/MINOR/PATCH del borrador precedente sigue siendo propuesta técnica. La aclaración no convierte sus criterios específicos en normas aceptadas.

## PCM-BRANCH-STRATEGY-001 — Aprobación del Owner / 2026-11-22

| Estrategia local del maestro | Owner | Aprobó aplicar desarrollo mediante `dev/portable` desde `main`, ramas de función/fix temporales cuando proceda; mantener main protegida y no integrar sin QA y autorización | Mensaje Owner observado directamente en esta conversación; constancia secundaria reproducible `decisions/PCM-BRANCH-STRATEGY-001_OWNER_APPROVAL_2026-11-22.md`. No es adopción global del protocolo |


---

## Prospective reconciliation of Owner decisions — PCM-CONTROL-TRUTH-001 / 2026-12-04

**Evidence qualifier:** Direct Owner conversation turns can be observed by PCM-002 in this originating chat. A GitHub record authored by PCM-002 is **secondary transcription** for an external party without the original turn. Git commits prove publication, not message authorship. Do not invent direct durable Owner signatures or original chat URLs.

| ID / domain | Status | Source and limit |
|---|---|---|
| PCM-001→PCM-002 coordinator continuity | OWNER DIRECTED / CURRENT OWNER RECOGNIZED | 2026-11-22 takeover report local SHA-256 `c5d053f37c4ddb5f675c1686cf7a486c1a547f6c670b9fa41ffe85ed8c971ae5`; direct current Owner instruction; no general executive authority |
| PCM-P1-VNEXT-G-C / R5 | ACCEPTED DESIGN ONLY | exact SHA-256 `25e0618857fb42d71a1c74157c9b977d55954feab944c6d9bb409b667ada47ea`; secondary Git transcription and independent IQA-005 PASS |
| G-PUB-A | GRANTED/CONSUMED | 18 exact public files and verification receipt; no repeat grant |
| G-PUB-B | GRANTED/CONSUMED | external QA archive and route update, meta commit `320824f81d7ddc89ba4748d9de1b90653c390406` |
| G-PUB-C + IQA-008 | GRANTED, DOCUMENTARY WRITES CONSUMED; QA READ-ONLY ASSIGNMENT AVAILABLE, DELIVERY PENDING | R8 exact `f3ae14dd9b43424b9c3d186a274cc677693e5d2a8e57a5f20ba8a508f3b83768`, 2 commits on dev/meta; no product implementation |
| PCM-CONTROL-TRUTH-001 | OWNER DIRECTED RECONCILIATION / BOUNDED DOCUMENTARY AUTHORITY | Owner demanded complete discoverable gap audit and instance/ledger repair; see decision file; not an unbounded repository/admin grant |
| IMP-07 inclusion, R8 acceptance | **PENDING SEPARATE OWNER DECISIONS** | publication of R8 and review assignment do not accept or adopt |
| Main, v1.0, security rulesets, integration/release, other project adoptants | **NOT GRANTED BY CURRENT DIRECTIVE** | require their own competent authorization |

**New logical recipient identity:** `PCM-IDQA-001` allocated for the already-authorized `PCM-P1-VNEXT-DES-008-IQA-008` seat, initial status `ASSIGNED_NOT_STARTED`. No real chat, human identity or independent QA is certified by the allocation.


## PCM-STATE-INTEGRITY-002 — Local operating correction and portable proposal / 2026-12-04

**Authority:** Owner explicitly directed correction of the protocol and practice to stop missing handoffs and out-of-sync Project Control source truth. This is a **direct Owner instruction observed by PCM-002**; GitHub is a secondary transcription for readers without the original turn.

**Disposition:** `OWNER_DIRECTED_LOCAL_RELIABILITY_PROCEDURE` applies prospectively to the coordinator's existing authorized documentary operations: effective instance/assignment registration, synchronized ledgers, copy-ready handoffs in the same user-visible return, readback, no false closure. It does not constitute permission for other GitHub writes absent their grants.

**Portable standard:** `PCM-STATE-INTEGRITY-002` ten proposed invariants and fifteen unexecuted tests on `dev/portable`; `DESIGN PROPOSAL / QA NOT DONE / NO OWNER VERSION ACCEPTANCE / NO ADOPTION`. No supersession of frozen v1.0. `R-META` prevents deletion/non-fast-forward but lacks a required state-integrity CI check. Separate implementation/security/ruleset authorization and actual QA needed to make automated prevention claim.


---

## ENF-002 — Decisión y no-decisiones / 2026-12-04

- **Decision ID:** `PCM-STATE-INTEGRITY-002 / ENF-002`.
- **Issued by:** Owner (mensaje directo recibido en conversación del coordinador PCM-002; registro externo `SECONDARY_ATTRIBUTED`).
- **GRANTED:** publicación documental exclusivamente en `meta/project-control` del resultado exacto ENF-001, sus commits y CI; reconciliación de estado, ledgers, índice y ruta; comprobación de unicidad/alta de una instancia lógica de QA técnica, handoff autocontenido y despacho copiable en respuesta; expected-head, no-force, readback.
- **QA assignment:** `PCM-STATE-INTEGRITY-002-ENF-001-IQA-001`; receptor nuevo `PCM-TQA-001` (rol `INDEPENDENT_TECHNICAL_QA`); `ASSIGNED_NOT_STARTED` en esta revisión. **La decisión de preparar el encargo no demuestra entrega, ACK, identidad real ni verdict.**
- **NOT GRANTED:** ninguna escritura en `main` o `dev/portable`, ni cambios de código, permisos, rulesets, CI requerido, implementación, integración, release, adopciones, aceptación de ENF-001 o aceptación del diseño R8/IMP-07.
- **Current objective status:** `ENF-001 DEVELOPMENT CI PASS / READBACK VERIFIED`, pero `TECHNICAL_QA_PENDING / META_REQUIRED_CHECK_NOT_DEPLOYED`. Actos de integración/aceptación futuros separados.
- **Source/technical evidence:** `decisions/PCM-STATE-INTEGRITY-002_ENF-002_OWNER_GRANT_TRANSCRIPTION_2026-12-04.md`, `operations/PCM-STATE-INTEGRITY-002_ENF-002_ENF-001_READBACK_AND_GATES_2026-12-04.md`, run `47313745092`.


---

## PCM-CONTINUITY-003 — Corrective owner direction / 2026-12-05

**Owner direct in PCM-002 originating chat; secondary transcription in public GitHub**: the intake contradiction must be corrected under the actual protocol, and a source-of-truth loss audit / presaturation continuity checkpoint must be prepared. `GRANTED_BOUNDED_DOCUMENTARY_CORRECTION`; exact archived source is not an externally authenticated Owner turn. See `decisions/PCM-CONTINUITY-003_OWNER_CORRECTION_AND_PRESATURATION_DIRECTIVE_2026-12-05.md`.

**Interpretation:** `ACTOR_ID=NOT_VERIFIED` in the **Owner-forwarded** technical QA ACK is honest evidence grade, not standalone permanent STOP. Reviewer functional independence, past participation, conflict, scope and actual source still require verification. This is **not** a waiver of independent QA or permission for the author to review itself.

**IQA-008 report observed:** exact source report 34,078 bytes / SHA-256 `af31b08905261de9934084daaf5dbd77d118fb209c2ed8c2c776eaba2fc60578`; `DESIGN PASS_REPORTED` for R8 exact, no material open, E01/E02 editorial LOW. Owner has **not** granted R8 acceptance or IMP-07 adoption by passing this report to coordinator.

**PCM-003:** standby `RESERVED_NOT_ACTIVE`, no current new coordinator rights or automatic takeover.

**Unchanged reserved decisions:** code implementation, permissions, required-check rollout, main merge/release, frozen protocol version, cross-project adoption all require their own competent authorizations. This directive does not grant any such act.


---

## CURRENT OPERATIVE OVERRIDE — PCM-003-AUTHREQ-001 / 2026-12-05

Effective at the containing published and read-back revision; prior dated states are historical. Direct Owner granted bounded emergency succession and recovery. PCM-003 is ACTIVE_BOUNDED_RECOVERY_COORDINATOR; PCM-002 is INACTIVE_PREDECESSOR / OWNER_REPORTED_UNAVAILABLE. No predecessor ACK required. Actor/account isolation NOT_VERIFIED. Outstanding returns route Owner → PCM-003. Frozen sources and reserved product/policy/permission/acceptance/integration/release decisions remain unchanged.
[PCM-003-AUTHREQ-001](decisions/PCM-003-AUTHREQ-001_OWNER_GRANT_2026-12-05.md) GRANTED, seven points/restrictions. Direct Owner decision observed, secondary attribution externally. PCM-003 may record material events and delegate read-only work during recovery. Owner direction: challenge inherited assumptions, reduce overhead, advance usable successor through ordinary branch development. No silent revocation of policy. PCM-RECOVERY-004 assigned under point 6. No product implementation, permission changes, main writes, acceptance or release authorized.


---

## PCM-003 — return receipt / 2026-12-05

Latest delta to emergency succession; previous projections historical for affected items. PCM-003 remains active bounded coordinator. RECOVERY-004 REPORT_RECEIVED / ORIGINALS_LOCATED / REVIEW_PENDING; ENF-001 IQA-001 REPORT_RECOVERED / ORIGINAL_HASH_VERIFIED / TECHNICAL_REVISE_REPORTED / OWNER_DISPOSITION_PENDING; ENF remains NOT_ENFORCED. No acceptance, product authorization or full historical recovery implied.
Owner asked to assess deficient specialist returns. PCM-003 diagnosed asymmetric copy-ready transport requirements. [PCM-RETURN-001 R1](proposals/PCM-RETURN-001_MINIMUM_RETURN_ENVELOPE_DRAFT-R1_2026-12-05.md) is a draft, not Owner-approved normative change. [Receipt](operations/PCM-003_RECOVERY-004_AND_ENF-001_RETURN_RECEIPT_2026-12-05.md) records evidence, no acceptance or policy revocation.


---

## PCM-003-STRATEGY-002 — 2026-12-05

Owner direction: master develops the portable product; local control governs development, not substitutes for it. One bidirectional transfer protocol, not separate dispatch/return formats. Git-backed non-authoritative artifact deposits by assignment as normal path; promote relevant evidence/decisions to local control; classify public vs restricted. Extract useful adopter improvements into portable product. Ordinary authorized Git work and proportional QA; no universal physical-isolation blocker. PCM-RETURN-001 separate-envelope direction superseded, original preserved. Proposed product/staging grant PCM-003-AUTHREQ-002 pending; no new branch or product write authorized by recording this direction.
[Owner direction](decisions/PCM-003-STRATEGY-002_OWNER_PORTABLE_PRODUCT_AND_UNIFIED_TRANSFER_2026-12-05.md): one transfer protocol, portable product focus and adopter feedback loop. No automatic revocation of frozen v1.0 or adoption of R8/IMP-07. Explicit product/staging grant remains pending.


---

## PCM-003-AUTHREQ-002 — GRANTED / 2026-12-05

Owner granted combined artifact-store creation, bounded recurring public deposits, portable development and tests. Main accepts usable incremental candidates, not only an all-features final product; exact candidate acceptance and integration remain separate. [Grant](decisions/PCM-003-AUTHREQ-002_OWNER_GRANT_2026-12-05.md). Next: initialize artifact ref, prepare first product increment, register developer as needed, verify and record results. No main or cross-project changes.


---

## PCM-DEV-INCREMENT-001 / PCM-DEV-002 — 2026-12-05

AUTHREQ-002 GRANTED. Artifact store initialized and first public synthetic deposit verified at ae4a77f6a010860e865688fae044bf84316ab2f5. Dev partial product increment 0c7936bc0e4f5f7aa3fd41c7699acbec3ee1ba8e: five new files, 12/12 author-side structural tests; not complete bootstrap, no acceptance. Main unchanged. PCM-DEV-001 / PORTABLE_DEVELOPER / PCM-DEV-002 REGISTERED_AWAITING_DISPATCH, bounded development and artifact deposit under grant, no main/meta-control writes. PCM-003 remains coordinator, not independent QA of own increment. Next: Owner dispatch to developer, usable package, then independent QA and exact Owner integration disposition. No wait for all improvements. [Receipt](operations/PCM-DEV-INCREMENT-001_PUBLICATION_RECEIPT_2026-12-05.md); [assignment](handoffs/PCM-DEV-002_PCM-DEV-001_PORTABLE_MVP_2026-12-05.md).


---

## PCM-DEV-002 return / PCM-DEV-002-IQA-001 — 2026-12-05

Unified transfer PCM-DEV-002-T03 RECEIVED; evidence and ZIP intake integrity VERIFIED (8/8 evidence manifest, 15/15 ZIP payload hashes). Source S e056e2dc33435eb14981f57c0d19faeae01de85d, distribution D 43ec0c0ea6e3b39b86bbd2c2c3b8799b1d687740, artifact deposit 62924aed9283d323adf3139bbf0a4da44dd4c75c. 53/53 author tests and fixture/reproducibility reported, independent QA pending. No acceptance, integration or release. PCM-DEV-001 REPORT_RECEIVED / QA_PENDING; PCM-PQA-001 / INDEPENDENT_PORTABLE_QA / PCM-DEV-002-IQA-001 REGISTERED_AWAITING_DISPATCH, read-only product/control, local synthetic tests, bounded classified public artifact deposits only. Functional independence/conflict declaration required. PCM-003 remains coordinator. Main unchanged. Next: Owner dispatches QA; PCM-003 verifies result and presents exact usable increment for Owner decision, with release scope isolated from unrelated dev experiments. PCM-003 disposition is READY_FOR_INDEPENDENT_QA, not final acceptance. Scope deviations/deferred features explicitly reviewed; no implied acceptance of full R5/R8. [Receipt](operations/PCM-DEV-002_RETURN_RECEIPT_2026-12-05.md).


---

## PCM-DEV-002-IQA-001 / PCM-DEV-003 — 2026-12-06

Coordinator accepts independent QA disposition REVISE on D, not candidate. Focused remediation only. Historical T03 receiver capture does not retroactively change QA evidence. R-MAIN eligibility and release perimeter remain reserved for actual integration decision. [Receipt](operations/PCM-DEV-002-IQA-001_RETURN_RECEIPT_2026-12-06.md); [assignment](handoffs/PCM-DEV-003_PCM-DEV-001_FOCUSED_TRANSFER_REMEDIATION_2026-12-06.md).


---

## PCM-DEV-003 return / PCM-DEV-003-IQA-001 — 2026-12-06

D2 3c57bde293d4805cd296484a8854541ec49ba477; S2 4730706063f4cffbb9c155fd0cfc16c37102c992. REPORT_RECEIVED / INTEGRITY_PASS / READY_FOR_FOCUSED_RE_QA. Six paths within scope, 9/9 evidence hashes and ZIP digest verified, full REPORT retained. Author 19/19 targeted, 57/57 regression, two identical builds and replay reported. PQA-01/02 correction delivered; independent closure pending. Prior D REVISE preserved, D2 NOT_ACCEPTED. PCM-DEV-001 delivery received; PCM-PQA-001 reused for PCM-DEV-003-IQA-001 REGISTERED_AWAITING_DISPATCH, read-only product/control, local tests and add-only public evidence only. No new implementation order. Next: focused re-QA, then Owner exact candidate/version/integration decision. Main unchanged. [Receipt](operations/PCM-DEV-003_RETURN_RECEIPT_2026-12-06.md); [assignment](handoffs/PCM-DEV-003-IQA-001_PCM-PQA-001_FOCUSED_REQA_2026-12-06.md).


---

## PCM-DEV-003-IQA-001 PASS / PCM-003-AUTHREQ-003 — 2026-12-09

PCM-003 accepts independent technical disposition PASS, not Owner acceptance. Proposed 2.0.0 version and narrow release prep, no effective grant. Wrong-target case recorded, no automatic enforcement. R-MAIN unchanged; separate review/authorization required. [Receipt](operations/PCM-DEV-003-IQA-001_PASS_RECEIPT_2026-12-09.md); [proposal](proposals/PCM-003-AUTHREQ-003_MVP_ACCEPTANCE_AND_RELEASE_PREPARATION_2026-12-09.md).


---

## PCM-003-AUTHREQ-003 — 2026-12-09

Owner A ACCEPT exact D2 3c57bde293d4805cd296484a8854541ec49ba477; B GRANTED target v2.0.0 and bounded release preparation; C HOLD permissions/protections; integration/release NOT_AUTHORIZED. Next: verify/create release/bootstrap-v2.0.0 from exact main genesis, then register developer preparation assignment. [Grant](decisions/PCM-003-AUTHREQ-003_OWNER_GRANT_2026-12-09.md).


---

## PCM-REL-001-IQA-001 PASS / PCM-003-AUTHREQ-004 — 2026-12-09

Coordinator accepts technical disposition PASS, not Owner acceptance. Proposed exact RD acceptance and preservation of reviewed bytes; external status record accompanies distribution. Squash proposed for future integration, not authorized. R-MAIN unchanged. [Receipt](operations/PCM-REL-001-IQA-001_PASS_RECEIPT_2026-12-09.md); [proposal](proposals/PCM-003-AUTHREQ-004_VERSIONED_CANDIDATE_ACCEPTANCE_2026-12-09.md).


---

## PCM-003-BOOTSTRAP-DIRECTION-003 / AUTHREQ-005 — 2026-12-12

Owner confirms D01–D08, one modular self-contained transport-neutral product, main finished product only, useful validated operational tools allowed, development-only tests/build tools and nested ZIP excluded. Coordinator selects A INITIALIZE / B ADOPT / C MIGRATE (shared protocol), unresolved route safe diagnosis only. RD 50d388d978cdf281154afe46add597196e29a1ca historical technical PASS preserved but DESIGN_REVISE / OWNER_ACCEPTANCE_WITHHELD; AUTHREQ-004 HOLD pending corrected candidate; D2 prior acceptance preserved. AUTHREQ-005 proposed bounded correction, not granted; no product work ordered yet. Main unchanged, AUTHREQ-003 C HOLD permissions/protections and integration/release not authorized. [Direction](decisions/PCM-003-BOOTSTRAP-DIRECTION-003_OWNER_ARCHITECTURE_CLARIFICATION_2026-12-12.md); [proposal](proposals/PCM-003-AUTHREQ-005_BOOTSTRAP_PRODUCT_BOUNDARY_AND_ENTRY_ROUTES_2026-12-12.md).


---

## PCM-003-AUTHREQ-005 GRANTED / PCM-REL-002 — 2026-12-13

Owner GRANTED exact proposal @ d178b2a20ea2f5b2bd57da862164f8087dc94e2a, blob 15bd813d327e470ee81f21ed0c6a44555ff114c8. PCM-DEV-001 / PORTABLE_DEVELOPER / PCM-REL-002 REGISTERED_AWAITING_DISPATCH. Correct existing release candidate 50d388d978cdf281154afe46add597196e29a1ca to 17-file transport-neutral modular product, A INITIALIZE/B ADOPT/C MIGRATE; focused tests outside product, existing roles, no new branches. Prior RD technical PASS preserved, DESIGN_REVISE / acceptance withheld, AUTHREQ-004 HOLD; D2 prior acceptance preserved. Next: canonical dispatch and durable ACK, bounded successor, independent QA, Owner file audit. Main unchanged, AUTHREQ-003 C HOLD; PR/integration/release/permissions not authorized. [Grant](decisions/PCM-003-AUTHREQ-005_OWNER_GRANT_2026-12-13.md); [assignment](handoffs/PCM-REL-002_PCM-DEV-001_PRODUCT_BOUNDARY_ENTRY_ROUTES_2026-12-13.md).


---

## PCM-REL-002-IQA-001 REVISE / AUTHREQ-006 — 2026-12-13

Exact successor 32b3ea0d2752c34b06df84f384b7028d0294b2e6: REVISE accepted as independent disposition, F01/F02 OPEN, NOT_ACCEPTED. 12/12 QA evidence hashes verified, full REPORT 32f024f18954a1f37e8f0cfce9ff1dd08958d716, QA af7070930f232f0a455296ea065f99bf8fd1b62b; perimeter/transport/invariants/19 regressions/local Git PASS preserved. PCM-PQA-001 delivery received; no new assignment. F01 guide/return mismatch for no adoption, limited use, same-pin recovery; F02 manual classification incomplete. Coordinator AC matrix omission acknowledged, canonical mapping pinned in proposal. AUTHREQ-006 PROPOSED (not granted), three-path correction only: START_HERE, BOOTSTRAP_RETURN, MANIFEST, same tree inventory, new exact successor on existing release branch. No product writes ordered. Main/dev unchanged, AUTHREQ-003 C HOLD; Owner audit/acceptance after focused re-QA. [Receipt](operations/PCM-REL-002-IQA-001_REVISE_RECEIPT_2026-12-13.md); [proposal](proposals/PCM-003-AUTHREQ-006_FOCUSED_RETURN_AND_MANUAL_CLASSIFICATION_2026-12-13.md).


---

## PCM-003-AUTHREQ-006 GRANTED / PCM-REL-003 — 2026-12-13

Owner GRANTED exact proposal @ fb7f16179b0b47e6c959f48f3e15cfb70e5f87b2, blob cf24ffafb24c07b3174be659482bb8006969f10e. PCM-DEV-001 / PORTABLE_DEVELOPER / PCM-REL-003 REGISTERED_AWAITING_DISPATCH. F01/F02 only, exact successor from 32b3ea0d2752c34b06df84f384b7028d0294b2e6, 3 modified paths (guide/return/manifest), 14 identical, 17 final; no dev writes. Prior QA REVISE and positives retained, successor NOT_ACCEPTED. Next canonical dispatch, durable ACK, bounded correction, focused independent re-QA, Owner file audit/acceptance. AUTHREQ-003 C HOLD; main/dev unchanged; no PR/integration/release/permissions/adopter changes. [Grant](decisions/PCM-003-AUTHREQ-006_OWNER_GRANT_2026-12-13.md); [assignment](handoffs/PCM-REL-003_PCM-DEV-001_FOCUSED_F01_F02_REMEDIATION_2026-12-13.md).


---

## PCM-REL-003-IQA-001 PASS / AUTHREQ-007 — 2026-12-14 UTC

Exact successor 7d7365d93a396aa2cd10b5941da4149d8a3f6de5, tree 8d178111845c062db7fc80412e86c55145db7af0: INDEPENDENT_TECHNICAL_PASS / F01 CLOSED / F02 CLOSED / OWNER_ACCEPTANCE_PENDING. 12/12 canonical AC, 10/10 QA evidence hashes verified, full REPORT 8b342833fef265497e03edc265e8def6dade33c2; QA 9d9a1c104aa39851945d982426f44126e8d63fd2. PQA-01/02 remain closed. PCM-PQA-001 report received, no new assignment or product work. AUTHREQ-007 PROPOSED for Owner direct file audit and exact candidate acceptance only. Earlier RD proposal held; historical QA/acceptance preserved. Main/dev unchanged, AUTHREQ-003 C HOLD; integration/release/permissions/adoption not authorized, reviewer eligibility NOT_ESTABLISHED. [Receipt](operations/PCM-REL-003-IQA-001_PASS_RECEIPT_2026-12-14.md); [proposal](proposals/PCM-003-AUTHREQ-007_OWNER_AUDIT_AND_EXACT_CANDIDATE_ACCEPTANCE_2026-12-14.md).


---

## PCM-003-AUTHREQ-007 ACCEPT / AUTHREQ-008 PROPOSED — 2026-12-18 (Owner local date)

Owner reports direct Bootstrap 2.0 review, working, no discrepancies/problems; ACCEPT exact 7d7365d93a396aa2cd10b5941da4149d8a3f6de5, tree 8d178111845c062db7fc80412e86c55145db7af0, 17 paths. Independent technical PASS; F01/F02 and PQA-01/02 CLOSED. AUTHREQ-007 acceptance only; AUTHREQ-004 held historical RD superseded for acceptance consideration, older records preserved. Owner favors proceeding toward integration and simulation; exact integration route remains reserved. Live main 6d6f3639bc0cb84bc76845ad66f859e3fa1117bb, release candidate and dev 3c57bde293d4805cd296484a8854541ec49ba477 unchanged; no open PR/release and v2.0.0 tag not found. R-MAIN active, PR with >=1 approval, squash/rebase, no bypass; known secondary permission read, eligible reviewer NOT_ESTABLISHED. AUTHREQ-003 C HOLD (permission changes and integration/release not authorized under 007). AUTHREQ-008 PROPOSED: conditional PR/integration, separate tag/release and isolated local operational pilot; no product changes or new execution assignment. Next: Owner confirms bounded route and identifies eligible independent reviewer; prepare pilot cases without execution. [Acceptance](decisions/PCM-003-AUTHREQ-007_OWNER_ACCEPTANCE_2026-12-18.md); [Proposal](proposals/PCM-003-AUTHREQ-008_INTEGRATION_AND_CONTROLLED_PILOT_2026-12-18.md).


---

## PCM-003-AUTHREQ-008 A GRANTED / PCM-REL-004-INT-001 — 2026-12-18

Owner instructs immediate delegated integration into main. A GRANTED exact 7d7365d93a396aa2cd10b5941da4149d8a3f6de5, tree 8d178111845c062db7fc80412e86c55145db7af0; target main 6d6f3639bc0cb84bc76845ad66f859e3fa1117bb; one PR and conditional squash merge subject to unchanged refs and real R-MAIN approval/checks, no bypass. Owner is acceptance authority; independent technical QA already PASS, no additional human audit required (§4 logical separation). Prior overly broad reviewer wording superseded prospectively; actual GitHub approver eligibility depends on PR authorship. PCM-INT-001 / INTEGRATION_EXECUTOR / PCM-REL-004-INT-001 REGISTERED_FOR_DISPATCH, bounded; no physical identity claim. B (tag/release) and C (simulation) not granted; HOLD permissions/protections and external adoption unchanged. No PR/merge yet at intake. Next: delegate preflight, durable ACK, PR, readback, merge only if all gates satisfied, return. [Grant](decisions/PCM-003-AUTHREQ-008_A_OWNER_GRANT_AND_REVIEWER_CLARIFICATION_2026-12-18.md); [Assignment](handoffs/PCM-REL-004-INT-001_PCM-INT-001_PROTECTED_INTEGRATION_2026-12-18.md).


---

## PCM-REL-004-INT-001 return / AUTHREQ-009 PROPOSED — 2026-12-18

PCM-INT-001 report received, durable ACK 1d76d78fb0ee32c452767670f49bdddefd65e844 blob 9f82947a030598ff2da5d1f303bb338f2f1c06ef. PR #1 OPEN (actual author KhaosMagnus OWNER), base 6d6f3639bc0cb84bc76845ad66f859e3fa1117bb, head 7d7365d93a396aa2cd10b5941da4149d8a3f6de5; 17/17 exact PR path/blob readback, mergeable=true, mergeable_state=blocked, reviews=[]; main unchanged. BLOCKED_AT_PLATFORM_REVIEW_GATE, no merge attempted, no permission/protection changes, no new QA. Owner ACCEPT and QA PASS remain effective. AUTHREQ-009 PROPOSED to reconcile local single-Owner rule or eligible distinct actor, no change granted yet. AUTHREQ-008 A scoped grant retained, B/C not granted. Next Owner decision; after recorded resolution revalidate/re-delegate exact PR. [Receipt](operations/PCM-REL-004-INT-001_PR1_BLOCKED_RECEIPT_2026-12-18.md); [Proposal](proposals/PCM-003-AUTHREQ-009_SINGLE_OWNER_GITHUB_PR_POLICY_2026-12-18.md).


---

## PCM-003-AUTHREQ-009 GRANTED — 2026-12-18

Owner GRANTED Option A local single-Owner policy scope: in R-MAIN 27709862 reduce only required_approving_review_count 1→0, no other changes, permanent policy adaptation; preserve all other protections/permissions. QA and recorded Owner acceptance/integration remain separate control gates, platform no longer enforces review; no new human QA. Policy application PENDING / NOT VERIFIED, PR #1 BLOCKED at intake. AUTHREQ-008 A specific integration remains authorized only after valid policy application and preflight, B/C not granted. Next: verify observable access, apply via authorized supported interface/Owner UI, verify exact rule and protected state, then resume PCM-INT-001 exact PR integration. [Grant](decisions/PCM-003-AUTHREQ-009_OWNER_GRANT_SINGLE_OWNER_GITHUB_PR_POLICY_2026-12-18.md).


---

## PCM-003-AUTHREQ-009 APPLIED_VERIFIED / PCM-REL-004-INT-002 — 2026-12-18

R-MAIN 27709862 exact authorized required_approving_review_count 1→0, rest unchanged except timestamp; active PR, linear history, no deletion/force, squash/rebase, no bypass. Other rulesets identical. Direct collaborators UI 0 (not comprehensive installed integration audit). QA and Owner acceptance/integration remain distinct, governance-only control (not GitHub auto-enforced). PR #1 OPEN/CLEAN, exact main 6d6f3639bc0cb84bc76845ad66f859e3fa1117bb, candidate 7d7365d93a396aa2cd10b5941da4149d8a3f6de5, tree 8d178111845c062db7fc80412e86c55145db7af0; refs unchanged. AUTHREQ-008 A continues; PCM-INT-001 / PCM-REL-004-INT-002 REGISTERED_FOR_DISPATCH for exact squash and post-readback; no new PR, no tag/release/pilot/other policy or permission change. [Policy readback](operations/PCM-003-AUTHREQ-009_RMAIN_POLICY_READBACK_2026-12-18.md); [Continuation](handoffs/PCM-REL-004-INT-002_PCM-INT-001_PR1_RESUME_2026-12-18.md).


---

## PCM-REL-004-INT-002 PASS / AUTHREQ-008 A CLOSED — 2026-12-18

PR #1 CLOSED/MERGED via protected squash; live main 29fe93a8783dbf5b0539650fc3cf4fd3765f4320, sole parent 6d6f3639bc0cb84bc76845ad66f859e3fa1117bb; exact accepted tree 8d178111845c062db7fc80412e86c55145db7af0, 17/17 path/mode/blob, 15/15 actual post-merge manifest SHA-256 verified independently by integrator and PCM-003. Source release 7d7365d93a396aa2cd10b5941da4149d8a3f6de5 and dev 3c57bde293d4805cd296484a8854541ec49ba477 unchanged. AUTHREQ-009 APPLIED_VERIFIED/CLOSED, all rulesets unchanged from policy readback; no additional permission/protection change. PCM-INT-001 / PCM-REL-004-INT-002 REPORT_RECEIVED / VERIFIED_PASS / CLOSED; T03 canonical 008ccb54f59b6557cf1704aacb9c3430461ef8de, report 88873da533de9c720a989e4ddcd8f80c851e6733; previous blocked route superseded prospectively. Bootstrap 2.0.0 integrated, NOT formally tagged/released or adopted. AUTHREQ-008 B/C not granted; next Owner disposition of release and isolated operational simulation. [Receipt](operations/PCM-REL-004-INT-002_MAIN_INTEGRATION_PASS_RECEIPT_2026-12-18.md).


---

## PCM-003-AUTHREQ-008 B/C GRANTED — 2026-12-18

Owner directed advance after recommendation of B formal v2.0.0 release and C isolated operational simulation. Recorded bounded B/C grant; exact main 29fe93a8783dbf5b0539650fc3cf4fd3765f4320, tree 8d178111845c062db7fc80412e86c55145db7af0; A integrated/closed. B tag/release only on exact main, GitHub native archive, verification required; C PCM-PILOT-001 local synthetic fixtures/report, no actual adopter or new independent QA, no product edits. Both pending execution as of intake; no access/rules changes. [Grant](decisions/PCM-003-AUTHREQ-008_BC_OWNER_GRANT_RELEASE_AND_PILOT_2026-12-18.md); [Pilot plan](operations/PCM-PILOT-001_SYNTHETIC_OPERATIONAL_TEST_PLAN_2026-12-18.md).


---

## AUTHREQ-008 C CLOSED / B BLOCKED — 2026-12-18

PCM-PILOT-001 bounded synthetic rehearsal P01–P07 PASS, evidence read back 4/4 at 3e667b85115ab92131099223274b95c1bf805fd4 report blob 7cdc057b03a66aadce276439be2ca703992436dc. Not independent QA, not adopter conformity or real E2E. C execution closed for approved scope; no actual adoption. B remains GRANTED/BLOCKED (publication interface safety review rejected browser operation; no tag/release observed on readback). Do not bypass or retry blindly. main 29fe93a8783dbf5b0539650fc3cf4fd3765f4320 and tree 8d178111845c062db7fc80412e86c55145db7af0 unchanged, candidate and dev refs unchanged. No new permission, product or adopter changes. Proposed next: resolve authorized stable release publication and verify pinned tag/release; then Owner selects one bounded actual adopter pilot. See [receipt](operations/PCM-PILOT-001_RESULT_AND_RELEASE_BLOCKER_2026-12-18.md) and [report](https://github.com/KhaosMagnus/Project-Control/blob/3e667b85115ab92131099223274b95c1bf805fd4/PCM-PILOT-001/results/REPORT.md).


---

## PCM-GOV-AUTHREQ-INC-001 — OPEN / AUTHREQ-008 B/C attribution clarification — 2026-12-18

Owner challenged ambiguous browser authorization request. Existing pinned Bootstrap template has eleven required request fields and protocol requires exact authority/STOP ambiguity. Historical R2 AR-T08 anticipated the behavior (historical proposed, no implied adoption). Confirmed application nonconformity; no demonstrated product content defect. Prior B/C record preserved, its collective interpretation requires clarification. B unexecuted and blocked (authority clarification and publication capability), no tag or release observed; C completed synthetic execution preserved, historical intent pending clarification, no replay; A separate integrated closure unchanged. [Incident](operations/PCM-GOV-AUTHREQ-INC-001_OWNER_OBSERVATION_AND_RECONCILIATION_2026-12-18.md); [explicit clarification](proposals/PCM-003-AUTHREQ-008_BC_CLARIFICATION_001_2026-12-18.md). No new release or product authority and no automatic policy adoption.


---

## PCM-003-AUTHREQ-008-CLAR-001 — DECIDED — 2026-12-18

Owner explicit separate response B GRANTED / C CONFIRM PRIOR INTENT. B exact stable release/tag on pinned main, conditional on permitted publication interface, no other effects; GRANTED / NOT EXECUTED as of preflight, environment blocker remains. C historical intent confirmed, existing bounded completed simulation and original evidence preserved, no replay. A integrated and closed unchanged. Authority-attribution clarification resolved; incident application finding and proposed targeted evaluation remain recorded; no new product work authorized. [Owner decision](decisions/PCM-003-AUTHREQ-008-CLAR-001_OWNER_DECISION_2026-12-18.md).


---

## AUTHREQ-008 B VERIFIED_COMPLETE / CLOSED — 2026-12-18

Bootstrap v2.0.0 stable release published and read back at https://github.com/KhaosMagnus/Project-Control/releases/tag/v2.0.0; release ID 488818244, tag direct commit 29fe93a8783dbf5b0539650fc3cf4fd3765f4320, tree 8d178111845c062db7fc80412e86c55145db7af0, title Project Control Bootstrap v2.0.0, draft=false, prerelease=false, assets=[] (native archives), GitHub immutable=false (no enforced release immutability claim; no settings changed). All protected/product refs unchanged. A integrated and C bounded simulation closed; B publication scope consumed. No actual adopter, no further release or product changes authorized. [Publication receipt](operations/PCM-REL-004_B_RELEASE_V2_0_0_PUBLICATION_RECEIPT_2026-12-18.md). Proposed next single real adopter pilot subject to separate scoped authority; incident regression remains proposed only.
