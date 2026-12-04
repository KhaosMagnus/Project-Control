# PCM-CONTROL-TRUTH-001 — Governance truth / missing-state audit

**Author:** PCM-002 (coordinator, not independent QA). **Date:** 2026-12-04. **Mode:** read-only inventory and documentary reconciliation, followed by Owner-directed bounded control-branch state repair. **Verdict:** `HISTORICAL_ROOT_REGISTERS_STALE / RECONCILIATION_IN_PROGRESS / NOT_GLOBAL_COMPLETENESS_CERTIFIED`.

## Evidence and coverage

- GitHub exact ref preflight: `main@6d6f3639bc0cb84bc76845ad66f859e3fa1117bb` (1 file), `dev/portable@8c73a14dbe0802e00b87a42e3c1532502c9b279d` (26 files), `meta/project-control@7f34b2b235b76efffda5c94db18211cd1f5be680` (124 files). **151 Git file paths inventoried** at this preflight cut; trees were nontruncated. This is **path-level census**, not a claim that every historical file has received independent semantic/byte QA.
- GitHub API listed **3 branches, 0 issues and 0 PR** at the cut. The absence of issues does not by itself prove absence of work; older work was tracked in Markdown.
- Directly read current master roots: `INSTANCE_REGISTRY`, `ROLE_REGISTRY`, `PROJECT_STATE`, `REQUEST_LEDGER`, `DECISION_REGISTER`, `ARTIFACT_INDEX`; R8, R7, IQA-007, G-C transcription, G-PUB-A receipt, QA-008 original handoff, v1.0 protocol §12 and instance/transfer design. Also crosschecked historic inventory, P0 custody, release and branch policy.
- A historic local PCM-002 takeover audit (11,119 bytes, SHA-256 `c5d053f37c4ddb5f675c1686cf7a486c1a547f6c670b9fa41ffe85ed8c971ae5`) and local `PCM-IMPROVEMENT-AUDIT-001` (16,067 bytes, SHA-256 `8203b83354dbf7ab7b0f1f0de64e09a575879ef82d1a56bb55f52e329310fa7b`) were accessible for contrast but are **not claimed published** in GitHub.
- The Owner's current instruction directly establishes a demand for register/assignment repair. Earlier Owner turns lacking portable original proof are `SECONDARY_ATTRIBUTED`, never fabricated as externally signed decisions.

## Root-cause diagnosis

**Systemic defect GOV-01 (HIGH):** Publication of decisions, QA reports and candidates was treated as complete when exact files were readable, without a mandatory same-transaction reconciliation of effective `PROJECT_STATE`, `INSTANCE_REGISTRY`, `REQUEST_LEDGER`, `DECISION_REGISTER`, `ARTIFACT_INDEX`, current route and incoming assignments. The resulting central index was stuck at the 2026-11-22 checkpoint while commits continued through 2026-12-04.

**GOV-02 (HIGH):** PCM-001→PCM-002 continuity never reached the official instance register. The first `IQA-008` handoff named only a reviewer role and assignment, not a durable receiver instance. ID assignment and receiving-chat actor binding are separate operations; no silent retrofit of historical reviewer identities.

**GOV-03 (HIGH):** `meta/project-control` contains true evidence while its root indexes convey misleading old operational state. A reader may follow an old NEXT decision or assume PCM-001 is still in charge. Historical frozen descriptions must remain accessible, but current projection must explicitly supersede them.

**GOV-04 (MEDIUM):** Original Owner chat acts, old reviewer chat identities, and private historical evidence cannot be fully authenticated/recovered from public GitHub alone. Neither a path census nor a transcription proves exhaustive conversational reconstruction. Provenance grades and unresolved evidence requests are mandatory.

## Current accurate disposition
- `R5`: IQA-005 `DESIGN PASS`; Owner G-C accepted **design only**, secondary transcription in GitHub; no implementation grant.
- `R6/R7`: independent `DESIGN REVISE`. R7 N01/N02 led to author-corrected R8.
- `R8`: SHA-256 `f3ae14dd9b43424b9c3d186a274cc677693e5d2a8e57a5f20ba8a508f3b83768`, published `dev/portable@8c73a14dbe0802e00b87a42e3c1532502c9b279d`. **AUTHOR CORRECTIVE / IQA-008 NO VERDICT / NO OWNER ACCEPTANCE**.
- `IQA-008`: Owner granted read-only evaluation, original handoff published in `meta@7f34b2b235b76efffda5c94db18211cd1f5be680`, but `DISPATCH HOLD` on missing registered target. Corrected successor transfer and instance seat in this governance repair; do not report delivery/ACK until observed.
- `IMP-07`: proposal, not adopted; its scope inclusion still an Owner decision. `main` is still README-only, no portable release.
- `G-PUB-A`: 18 exact documents plus receipt verified. `G-PUB-B`: two external QA reports and R2 recovery route `meta@320824f81d7ddc89ba4748d9de1b90653c390406`. `G-PUB-C`: R8 published on `dev`, IQA-008 handoff published on `meta`; all were bounded documentary actions, not normative adoption.
- `PCM-GOV-AUTHREQ-DES-002`: two original focused reviews previously reported `DESIGN PASS (CONDITIONAL)`, but root ledgers were not reconciled; its normative effect remains separate and unadopted until demonstrated.
- `PCM-GOV-PROV-R3`: Owner-accepted **local, prospective documentary policy**, not portable standard; correction candidate `PCM-GOV-PROV-CORR-001/R3` has its own independent gate/history and must not be conflated.
- `G2-B/P8`: historical `INCONCLUSIVE/NOT ACCEPTED`; unipersonal amendment not accepted. `G3/G4/G5`: historical deferred. `PCM-VERSIONING-001`: proposed policy not adopted. Restricted P0 evidence still has custody dependencies; do not disclose bytes without review.

## Publication/continuity contract for PCM-002 operations (operational procedure; NOT portable-v1.0 amendment)

For each future **authorized** material event, use one atomic, conditionally published control tree that includes: (1) original evidence/report or stable remote link with exact identity; (2) decision/grant/assignment/instance update if applicable; (3) current state and pending next owner; (4) request/decision ledger linkage; (5) artifact index; (6) recovery route or pointer if navigation changes; (7) post-write readback proving all members and no unauthorized deltas. If grant scope does not cover a required state write, mark `STATE_SYNC_PENDING` in the permitted evidence return and request one bounded update, **not** a false "fully closed" status. A document added in GitHub is not automatically an active decision, adoption, grant, receipt or a new chat.

**Boundary:** This is coordinator self-audit, not independent QA certification. A separate reviewer may challenge gap coverage; missing inaccessible private chats/files are explicit scope limits, not presumed absent.
