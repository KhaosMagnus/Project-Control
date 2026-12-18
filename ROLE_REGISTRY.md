# PCM-001 — Roles y límites (provisional)

**Owner:** autoridad de decisiones reservadas de políticas, adopción, permisos, alcance, integración, releases y excepciones. Las instrucciones Owner son vinculantes dentro de su alcance; una recomendación previa del agente no es norma por sí misma.

**PROJECT_CONTROL_MASTER / PCM-001 (provisional):** coordinador documental actual. Puede preparar, indexar y recuperar información; esta operación recibe autorización acotada para inicialización aditiva de registros en `meta/project-control`. No posee activación ejecutiva general ni autorización permanente para publicar contratos congelados o modificar `main`.

**Revisores documentales externos:** instancias ChatGPT QA y Grok QA asignadas por encargos concretos. Sus dictámenes pertenecen a sus respectivos candidatos y no son decisiones finales del Owner. No presumir independencia de dos personas por usar dos modelos o dos cuentas.

**Operador GitHub:** identidad conectada `KhaosMagnus` para las operaciones estrictamente autorizadas. Disponibilidad de permisos del conector no implica derecho para cualquier modificación. La conexión GitHub puede ser compartida con otras conversaciones; la separación de proyectos de ChatGPT no limita privilegios GitHub.

**Integrador / release:** no asignado para operaciones nuevas en `main`. **Bloqueo:** requiere decisión Owner y controles técnicos apropiados.

**Retorno y bloqueo:** hallazgos y propuestas → PCM-001 → Owner; QA → Owner → PCM-001; cuestiones fuera de alcance → STOP y solicitud de decisión. La intermediación manual del Owner en QA externa debe indicarse explícitamente y no convierte el transporte en emisión del informe.


---

## CURRENT ROLE BINDINGS — PCM-CONTROL-TRUTH-001 / 2026-12-04

| Role ID | Current responsible logical instance | Authority boundary | Verification |
|---|---|---|---|
| OWNER / RESERVED_DECISIONS | Owner (not represented as an LLM instance) | scope, identity/authority exceptions, adoption, infrastructure, integration, release | Direct Owner request in chat; external transcript secondary |
| CONTROL_COORDINATOR | `PCM-002` | bounded documentary coordination and specific authorized writes; **not** blanket publish/merge rights | `INSTANCE_REGISTRY.md` and decision register |
| INDEPENDENT_DESIGN_QA | `PCM-IDQA-001` prospective seat | only authorized `PCM-P1-VNEXT-DES-008-IQA-008` read-only review after actor/recipient eligibility and intake verification; cannot self-accept product | `ASSIGNED_NOT_STARTED`; no reviewer/ACK evidence yet |
| IMPLEMENTER / INTEGRATOR / RELEASE_PUBLISHER | NOT_ASSIGNABLE_FROM_THIS_REPAIR | no appointment or authorization created | separate grant required |

**Note:** PCM-001's previous active label below/above refers to its **historical cut**, not current coordinator status. Separate `role_id`, `instance_id`, `assignment_id`, conversation and actor. A QA report cannot be treated as independent merely because role/model IDs differ.


---

## ENF-002 — Rol acotado de QA técnica / 2026-12-04

**Role ID:** `INDEPENDENT_TECHNICAL_QA`. Instancia lógica registrada `PCM-TQA-001`; único encargo actual `PCM-STATE-INTEGRITY-002-ENF-001-IQA-001` sobre commit de código `31c78939da93fc512880cf332e15ed9b0917e733`. Solo lectura de GitHub, pruebas locales descartables, análisis técnico y reporte al Owner → PCM-002. No modificaciones GitHub, diseño/aceptación por el Owner, cambios de permisos, integración, releases, adopciones, QA de R8 ni autorización de futuros encargos. La separación de rol no certifica independencia humana. `ASSIGNED_NOT_STARTED` hasta ACK verificable; ver `INSTANCE_REGISTRY.md` y la instrucción completa enlazada en el índice.


---

## PCM-CONTINUITY-003 — Effective roles and retention / 2026-12-05

**CONTROL_COORDINATOR:** `PCM-002` remains the current accountable instance for bounded documentary governance; `PCM-003` is a `RESERVED_NOT_ACTIVE` successor seat only. No simultaneous second coordinator and no inherited GitHub permissions.

**INDEPENDENT_TECHNICAL_QA:** `PCM-TQA-001`, assigned ENF-001 read-only review, Owner-forwarded ACK recorded. Platform actor/human independence not verified; report not received. Operative intake R2 resolves a contradictory trigger while preserving conflict-based STOP.

**INDEPENDENT_DESIGN_QA:** `PCM-IDQA-001`, Owner-delivered IQA-008 return reports R8 exact `DESIGN PASS`, original now archived. Reviewer identity limits and separate Owner product acceptance apply.

**Owner-reserved rights unchanged:** policy-version adoption, actual implementation/integration/release, permissions, scope, and other projects' own control.


---

## CURRENT OPERATIVE OVERRIDE — PCM-003-AUTHREQ-001 / 2026-12-05

Effective at the containing published and read-back revision; prior dated states are historical. Direct Owner granted bounded emergency succession and recovery. PCM-003 is ACTIVE_BOUNDED_RECOVERY_COORDINATOR; PCM-002 is INACTIVE_PREDECESSOR / OWNER_REPORTED_UNAVAILABLE. No predecessor ACK required. Actor/account isolation NOT_VERIFIED. Outstanding returns route Owner → PCM-003. Frozen sources and reserved product/policy/permission/acceptance/integration/release decisions remain unchanged.
CONTROL_COORDINATOR=PCM-003: ordinary bounded documentary recording and read-only delegation during recovery. DOCUMENTARY_RECOVERY_ANALYST=PCM-REC-001: PCM-RECOVERY-004 read-only recovery/report. Owner reserved rights unchanged. Existing QA scopes unchanged. [Grant](decisions/PCM-003-AUTHREQ-001_OWNER_GRANT_2026-12-05.md).


---

## PCM-DEV-INCREMENT-001 / PCM-DEV-002 — 2026-12-05

AUTHREQ-002 GRANTED. Artifact store initialized and first public synthetic deposit verified at ae4a77f6a010860e865688fae044bf84316ab2f5. Dev partial product increment 0c7936bc0e4f5f7aa3fd41c7699acbec3ee1ba8e: five new files, 12/12 author-side structural tests; not complete bootstrap, no acceptance. Main unchanged. PCM-DEV-001 / PORTABLE_DEVELOPER / PCM-DEV-002 REGISTERED_AWAITING_DISPATCH, bounded development and artifact deposit under grant, no main/meta-control writes. PCM-003 remains coordinator, not independent QA of own increment. Next: Owner dispatch to developer, usable package, then independent QA and exact Owner integration disposition. No wait for all improvements. [Receipt](operations/PCM-DEV-INCREMENT-001_PUBLICATION_RECEIPT_2026-12-05.md); [assignment](handoffs/PCM-DEV-002_PCM-DEV-001_PORTABLE_MVP_2026-12-05.md).


---

## PCM-DEV-002 return / PCM-DEV-002-IQA-001 — 2026-12-05

Unified transfer PCM-DEV-002-T03 RECEIVED; evidence and ZIP intake integrity VERIFIED (8/8 evidence manifest, 15/15 ZIP payload hashes). Source S e056e2dc33435eb14981f57c0d19faeae01de85d, distribution D 43ec0c0ea6e3b39b86bbd2c2c3b8799b1d687740, artifact deposit 62924aed9283d323adf3139bbf0a4da44dd4c75c. 53/53 author tests and fixture/reproducibility reported, independent QA pending. No acceptance, integration or release. PCM-DEV-001 REPORT_RECEIVED / QA_PENDING; PCM-PQA-001 / INDEPENDENT_PORTABLE_QA / PCM-DEV-002-IQA-001 REGISTERED_AWAITING_DISPATCH, read-only product/control, local synthetic tests, bounded classified public artifact deposits only. Functional independence/conflict declaration required. PCM-003 remains coordinator. Main unchanged. Next: Owner dispatches QA; PCM-003 verifies result and presents exact usable increment for Owner decision, with release scope isolated from unrelated dev experiments. INDEPENDENT_PORTABLE_QA: independent technical/functional judgement on D, not implementation/acceptance by Owner/integration. Artifact deposit limited to PCM-DEV-002-IQA-001/** under AUTHREQ-002. [Assignment](handoffs/PCM-DEV-002-IQA-001_PCM-PQA-001_BOOTSTRAP_MVP_2026-12-05.md).


---

## PCM-DEV-002-IQA-001 / PCM-DEV-003 — 2026-12-06

Existing PORTABLE_DEVELOPER PCM-DEV-001 assigned focused PCM-DEV-003 under AUTHREQ-002. PCM-PQA-001 remains independent reviewer; future re-QA requires precise candidate assignment. Owner rights unchanged. [Receipt](operations/PCM-DEV-002-IQA-001_RETURN_RECEIPT_2026-12-06.md); [assignment](handoffs/PCM-DEV-003_PCM-DEV-001_FOCUSED_TRANSFER_REMEDIATION_2026-12-06.md).


---

## PCM-DEV-003 return / PCM-DEV-003-IQA-001 — 2026-12-06

D2 3c57bde293d4805cd296484a8854541ec49ba477; S2 4730706063f4cffbb9c155fd0cfc16c37102c992. REPORT_RECEIVED / INTEGRITY_PASS / READY_FOR_FOCUSED_RE_QA. Six paths within scope, 9/9 evidence hashes and ZIP digest verified, full REPORT retained. Author 19/19 targeted, 57/57 regression, two identical builds and replay reported. PQA-01/02 correction delivered; independent closure pending. Prior D REVISE preserved, D2 NOT_ACCEPTED. PCM-DEV-001 delivery received; PCM-PQA-001 reused for PCM-DEV-003-IQA-001 REGISTERED_AWAITING_DISPATCH, read-only product/control, local tests and add-only public evidence only. No new implementation order. Next: focused re-QA, then Owner exact candidate/version/integration decision. Main unchanged. [Receipt](operations/PCM-DEV-003_RETURN_RECEIPT_2026-12-06.md); [assignment](handoffs/PCM-DEV-003-IQA-001_PCM-PQA-001_FOCUSED_REQA_2026-12-06.md).


---

## PCM-DEV-003-IQA-001 PASS / PCM-003-AUTHREQ-003 — 2026-12-09

Existing roles preserved. Independent product QA PASS is distinct from eligible human PR approval; JormungandrMagnus read observed, eligible reviewer not established. Owner acceptance/integration rights unchanged. [Receipt](operations/PCM-DEV-003-IQA-001_PASS_RECEIPT_2026-12-09.md); [proposal](proposals/PCM-003-AUTHREQ-003_MVP_ACCEPTANCE_AND_RELEASE_PREPARATION_2026-12-09.md).


---

## PCM-REL-001 — 2026-12-09

release/bootstrap-v2.0.0 created from exact main 6d6f3639bc0cb84bc76845ad66f859e3fa1117bb, readback verified, no product content yet. PCM-DEV-001 / PORTABLE_DEVELOPER / PCM-REL-001 REGISTERED_AWAITING_DISPATCH under AUTHREQ-003; version preparation only. D2 Owner accepted; RS/RD and independent QA pending. Main unchanged, integration/release NOT_AUTHORIZED. [Genesis receipt](operations/PCM-REL-001_BRANCH_GENESIS_RECEIPT_2026-12-09.md); [assignment](handoffs/PCM-REL-001_PCM-DEV-001_BOOTSTRAP_V2_PREPARATION_2026-12-09.md).


---

## PCM-REL-001 return / PCM-REL-001-IQA-001 — 2026-12-09

Versioned RD 50d388d978cdf281154afe46add597196e29a1ca, RS ff32d1bde7627885759cf907ede753dbbafcf00b; REPORT_RECEIVED / INTEGRITY_PASS / READY_FOR_INDEPENDENT_QA, 21/21 paths and 11/11 evidence hashes verified; ZIP digest checked. Author 34/34 RS and RD and two builds reported. D2 remains Owner ACCEPTED; RD NOT_ACCEPTED. PCM-DEV-001 delivery received, PCM-PQA-001 / PCM-REL-001-IQA-001 REGISTERED_AWAITING_DISPATCH, focused independent QA/local tests/public evidence only. Main unchanged; permissions/protections unchanged, reviewer unresolved, integration/release NOT_AUTHORIZED. Next: dispatch QA then Owner disposition of exact RD and integration route. [Receipt](operations/PCM-REL-001_RETURN_RECEIPT_2026-12-09.md); [assignment](handoffs/PCM-REL-001-IQA-001_PCM-PQA-001_VERSIONED_CANDIDATE_QA_2026-12-09.md).


---

## PCM-REL-001-IQA-001 PASS / PCM-003-AUTHREQ-004 — 2026-12-09

Existing developer and independent QA roles complete assigned work. Owner exact RD acceptance and integration/release reserved. Independent GitHub human reviewer not established; secondary read. [Receipt](operations/PCM-REL-001-IQA-001_PASS_RECEIPT_2026-12-09.md); [proposal](proposals/PCM-003-AUTHREQ-004_VERSIONED_CANDIDATE_ACCEPTANCE_2026-12-09.md).


---

## PCM-003-AUTHREQ-005 GRANTED / PCM-REL-002 — 2026-12-13

Owner GRANTED exact proposal @ d178b2a20ea2f5b2bd57da862164f8087dc94e2a, blob 15bd813d327e470ee81f21ed0c6a44555ff114c8. PCM-DEV-001 / PORTABLE_DEVELOPER / PCM-REL-002 REGISTERED_AWAITING_DISPATCH. Correct existing release candidate 50d388d978cdf281154afe46add597196e29a1ca to 17-file transport-neutral modular product, A INITIALIZE/B ADOPT/C MIGRATE; focused tests outside product, existing roles, no new branches. Prior RD technical PASS preserved, DESIGN_REVISE / acceptance withheld, AUTHREQ-004 HOLD; D2 prior acceptance preserved. Next: canonical dispatch and durable ACK, bounded successor, independent QA, Owner file audit. Main unchanged, AUTHREQ-003 C HOLD; PR/integration/release/permissions not authorized. [Grant](decisions/PCM-003-AUTHREQ-005_OWNER_GRANT_2026-12-13.md); [assignment](handoffs/PCM-REL-002_PCM-DEV-001_PRODUCT_BOUNDARY_ENTRY_ROUTES_2026-12-13.md).


---

## PCM-REL-002 return / PCM-REL-002-IQA-001 — 2026-12-13

Successor 32b3ea0d2752c34b06df84f384b7028d0294b2e6, tree 71e68141eee1077514a43fd9ab9ee231dce59cb3: REPORT_RECEIVED / INTEGRITY_PASS / READY_FOR_INDEPENDENT_QA. 17/17 paths, 15/15 product hashes, 10/10 evidence hashes, 9 unchanged blobs; author 19/19 transfer, 19/19 synthetic scenarios, 3/3 local Git checks and three delivery forms reported. No optional dev commit. PCM-DEV-001 delivery received; PCM-PQA-001 / PCM-REL-002-IQA-001 REGISTERED_AWAITING_DISPATCH, focused QA, read-only product/control, local tests and add-only public evidence. Successor NOT_ACCEPTED; prior RD historical PASS/DESIGN_REVISE, D2 historical acceptance preserved. Owner file audit after QA. Main unchanged; AUTHREQ-003 C HOLD; no PR/integration/release/permission changes. [Receipt](operations/PCM-REL-002_RETURN_RECEIPT_2026-12-13.md); [assignment](handoffs/PCM-REL-002-IQA-001_PCM-PQA-001_PRODUCT_BOUNDARY_ENTRY_ROUTES_QA_2026-12-13.md).


---

## PCM-REL-002-IQA-001 REVISE / AUTHREQ-006 — 2026-12-13

Exact successor 32b3ea0d2752c34b06df84f384b7028d0294b2e6: REVISE accepted as independent disposition, F01/F02 OPEN, NOT_ACCEPTED. 12/12 QA evidence hashes verified, full REPORT 32f024f18954a1f37e8f0cfce9ff1dd08958d716, QA af7070930f232f0a455296ea065f99bf8fd1b62b; perimeter/transport/invariants/19 regressions/local Git PASS preserved. PCM-PQA-001 delivery received; no new assignment. F01 guide/return mismatch for no adoption, limited use, same-pin recovery; F02 manual classification incomplete. Coordinator AC matrix omission acknowledged, canonical mapping pinned in proposal. AUTHREQ-006 PROPOSED (not granted), three-path correction only: START_HERE, BOOTSTRAP_RETURN, MANIFEST, same tree inventory, new exact successor on existing release branch. No product writes ordered. Main/dev unchanged, AUTHREQ-003 C HOLD; Owner audit/acceptance after focused re-QA. [Receipt](operations/PCM-REL-002-IQA-001_REVISE_RECEIPT_2026-12-13.md); [proposal](proposals/PCM-003-AUTHREQ-006_FOCUSED_RETURN_AND_MANUAL_CLASSIFICATION_2026-12-13.md).


---

## PCM-003-AUTHREQ-006 GRANTED / PCM-REL-003 — 2026-12-13

Owner GRANTED exact proposal @ fb7f16179b0b47e6c959f48f3e15cfb70e5f87b2, blob cf24ffafb24c07b3174be659482bb8006969f10e. PCM-DEV-001 / PORTABLE_DEVELOPER / PCM-REL-003 REGISTERED_AWAITING_DISPATCH. F01/F02 only, exact successor from 32b3ea0d2752c34b06df84f384b7028d0294b2e6, 3 modified paths (guide/return/manifest), 14 identical, 17 final; no dev writes. Prior QA REVISE and positives retained, successor NOT_ACCEPTED. Next canonical dispatch, durable ACK, bounded correction, focused independent re-QA, Owner file audit/acceptance. AUTHREQ-003 C HOLD; main/dev unchanged; no PR/integration/release/permissions/adopter changes. [Grant](decisions/PCM-003-AUTHREQ-006_OWNER_GRANT_2026-12-13.md); [assignment](handoffs/PCM-REL-003_PCM-DEV-001_FOCUSED_F01_F02_REMEDIATION_2026-12-13.md).


---

## PCM-REL-003 return / PCM-REL-003-IQA-001 — 2026-12-14 UTC

Successor 7d7365d93a396aa2cd10b5941da4149d8a3f6de5, tree 8d178111845c062db7fc80412e86c55145db7af0, parent 32b3ea0d2752c34b06df84f384b7028d0294b2e6: REPORT_RECEIVED / INTEGRITY_PASS / READY_FOR_FOCUSED_RE_QA. 17/17 paths, 3 permitted modifications, 14 unchanged, 15/15 product hashes, 9/9 results and 3/3 intake hashes; author 12/12 outcomes, 7/7 classifications, 4/4 custody/tool and 19/19 transfer regressions reported. F01/F02 pending independent closure. PCM-DEV-001 delivery received; PCM-PQA-001 / PCM-REL-003-IQA-001 REGISTERED_AWAITING_DISPATCH; read-only product/control, local tests, add-only public evidence. Prior PASS preserved, successor NOT_ACCEPTED; Owner audit/acceptance after re-QA. Main/dev unchanged, AUTHREQ-003 C HOLD; no PR/integration/release/permission changes. [Receipt](operations/PCM-REL-003_RETURN_RECEIPT_2026-12-14.md); [assignment](handoffs/PCM-REL-003-IQA-001_PCM-PQA-001_FOCUSED_F01_F02_REQA_2026-12-14.md).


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
