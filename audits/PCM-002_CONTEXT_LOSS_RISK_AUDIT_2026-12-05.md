# PCM-002 — Presaturation loss audit / source-of-truth reconstruction

**Date:** 2026-12-05, America/Mexico_City. **Owner request:** immediately correct TQA-001 contradictory intake and audit what authorizations, comments, solutions, improvements, instance references and progress might be lost on PCM-002 chat saturation. **Coordinator/auditor:** PCM-002, NOT independent audit.
**Disposition:** `MATERIAL_GAPS_IDENTIFIED / HIGH CHAT_ONLY EVIDENCE RISK / CHECKPOINT CREATED / FULL ORIGINAL CHAT NOT RECOVERED`.
**Reproduce:** read the current `meta/project-control` control HEAD, this audit, `inventory/PCM-002_CONTEXT_LOSS_GAP_MATRIX_2026-12-05.md`, and `operations/PCM-002_PRESATURATION_RECOVERY_CHECKPOINT_2026-12-05.md`. Compare immutable sources; do not trust historic "current" prose when a later effective revision exists.

## 1. GitHub inventory / independently observed at audit start

| Control surface | Observed commit SHA | File paths | Preservation semantics |
|---|---|---:|---|
| `main` | `6d6f3639bc0cb84bc76845ad66f859e3fa1117bb` | 1 | master product README, no released protocol |
| `dev/portable` | `a4db7829ad4851bf43752643ac6042f3b0fc25b3` | 35 | frozen bootstrap snapshot, designs R1..R8, ENF-001 code/tests, receipt |
| `meta/project-control` | `a42668bee4ffbeba9b973c85d3ce43443fe2af09` | 138 | historical governance originals, QA R1..R7, authorizations/transcriptions, indexes and ENF-002 |
| **TOTAL** | per-ref cut | **174 paths** | path census, **not** exhaustive semantic review or original chat backup |

All three recursive Git trees returned `truncated=false`. These paths and their Git objects should remain retrievable as long as GitHub and repository access remain; the existence of paths does **not** guarantee indices or decisions are complete or readable by another actor.

Critical existing SHA links:
- ENF-001 source `31c78939da93fc512880cf332e15ed9b0917e733`, technical receipt `a4db7829ad4851bf43752643ac6042f3b0fc25b3`; GitHub Actions run `47313745092` success; no required meta check.
- ENF-002 governance `a42668bee4ffbeba9b973c85d3ce43443fe2af09`, QA logical target `PCM-TQA-001` and incomplete old intake.
- R8 exact `dev@8c73a14dbe0802e00b87a42e3c1532502c9b279d`, SHA-256 `f3ae14dd9b43424b9c3d186a274cc677693e5d2a8e57a5f20ba8a508f3b83768`.

## 2. Critical distinctions: conversation, model context, Memory and evidence store

- **Original saved conversation** may still be visible in the user's ChatGPT history after a context-length failure. That is not proof that a future model can load or inspect every original turn.
- **Context window** is model-specific working material, not an immutable complete transcript nor a queryable authoritative event log. The coordinator has **no reliable token-capacity/remaining-message meter** in this environment. No defensible number of remaining prompts, tokens, percent filled, or day of saturation can be calculated here.
- **Memory/personal-context retrieval** can recover selected relevant facts and some reports, but is selective, may be summaries, and cannot certify verbatim completeness or exact Original Owner wording. It may also surface content outside GitHub.
- **GitHub** is durable source for published commit/blob/ref state and locally attributed governance decisions, but a secondhand decision transcription does not authenticate the original ChatGPT Owner turn.
- **Private Library sources** can retain exact original bytes across some sessions: the Library-held IQA-008 report, 34,078 bytes, SHA-256 `af31b08905261de9934084daaf5dbd77d118fb209c2ed8c2c776eaba2fc60578`, was materially unavailable in public GitHub at preflight and is now published byte-for-byte as `reviews/vnext/PCM-P1-VNEXT-DES-008_IQA-008_INDEPENDENT_REPORT.md` (blob `6061e0316e6f66845f426a7ded135c14951e5910`). Recovered bytes ≠ verified human/account identity.

OpenAI Help Center confirms one chat can reach "maximum length" even on paid plans and advises transferring key decisions to a new chat; its Memory documentation says memory does not retain every detail. This audit cannot measure the chat's remaining capacity or claim that project-only memory ensures exhaustive replay.

## 3. Loss modes by information type

| Category | What is durable now | What could vanish from an autonomously recoverable new chat | Risk before this repair |
|---|---|---|---|
| **Owner decisions / GRANTED/REVISE/DEFERRED** | Git transcriptions for many bounded authorizations | original exact Owner message, ordering, nuanced constraints, contemporaneous acceptance/pause rationale, missing historical decisions | **HIGH** for original provenance; medium for recorded disposition |
| **Coordinator identity / instance status** | PCM-002, PCM-IDQA-001, PCM-TQA-001 in canonical register | actor/real-chat identifiers, ACK semantics, unanswered conflict declarations | **HIGH** for actor evidence |
| **ENF-001 code, schema, tests and CI** | immutable Git commits, blobs and GitHub Actions run | developer reasoning, unrecorded edge-case ideas and prior negative-test proposals | **LOW** for code; medium for rationale |
| **Technical QA handoff** | original ENF-002 handoff in Git | ACK forwarded by Owner, contradiction resolution and required continuation; not in Git before this corrective checkpoint | **HIGH → mitigated by additive R2** |
| **R8 / IQA-008 return** | original R8 and earlier IQA-007 in Git; report held in Library | complete 34,078-byte independent QA report and its two LOW observations, identity/ACK assertions, separate acceptance gate | **HIGH → mitigated by exact archive**, Owner acceptance still pending |
| **R5 strategy / IMP-07** | R5/G-C design acceptance (secondary Owner transcription), R8 proposal and correction | specific Owner debates, alternative reasons and any subsequent unregistered scope decisions | MEDIUM / UNKNOWN |
| **Historical QA & calibration** | seven vNEXT IQA-001..007 in Git; older records from G2/GOV | several local Grok originals, CAL-002 test/answer-key materials and private independent session locators | HIGH for unmirrored original bytes; classification required before public archive |
| **P0 restricted custody** | hashed/mapped inventory | actual restricted ZIP bytes and access/retention proof outside public GitHub | HIGH if the external custody source disappears; **do not** publicize restricted bytes |
| **Improvement ideas / objections / rejected approaches** | some in SI proposal, local policy and root decisions | conversational reasoning, alternate designs, refuted hypotheses, Owner's precise preference and private feedback not explicitly registered | **HIGH / not enumerable completely** |
| **Next action / queue** | root state and 24-gap register | most recent status transitions, next executor and blockers if not included in same control commit | HIGH in uncontrolled workflow; mitigated by checkpoint |
| **Cross-project adoption** | explicit master/adopter separation | original adoption/approval events in other project repo/chat, if not independently registered there | UNKNOWN; **do not** invent adoption state |

## 4. Measurable result, not spurious completeness

At audit preflight: **174 Git paths** across three branches are durable but not necessarily whole discussion. **Three urgent continuity facts** were outside the effective control projection: (A) actual TQA-001 Owner-forwarded ACK, (B) contradiction and corrected intake criterion, (C) complete original IQA-008 report. The Owner's current risk/correction directive was also chat-only before this publication. These are **four identified high-value missing events/source objects**, *not* the total number of all historical unregistered events.

A further **16 entries** CT-09..CT-24 of the 2026-12-04 24-gap register remain OPEN/QUALIFIED or historical; some are valid deferred work rather than undocumented loss. Local-only source catalog contains original takeovers, builder drafts, multiple Grok QA/calibrations/annexes, as recorded by hash. This audit does not certify exact count of all historical chats or lost private statements.

**Potential worst-case if PCM-002 becomes inaccessible before this corrective commit:** every Owner comment, unpublished ACK, uncertainty qualifier and uncommitted proposal **not already in a shared durable source** could be inaccessible to a successor's normal retrieval, even while the original chat remains saved in the UI. GitHub-preserved code and reports are not physically deleted by chat saturation. This is a conditional availability risk, not evidence that ChatGPT erases saved chat history.

## 5. Priority controls to prevent recurrence

**P0 now:** exact ENF intake R2, Owner-forwarded ACK evidence, archived IQA-008 original, decision directive, synchronized current state/ledgers/index, presaturation checkpoint and standby PCM-003 handoff. Verify one guarded meta commit and separate readback receipt.

**P1:** at every materially new Owner grant, QA return, reviewer ACK, decision, change of actor, code publication or transfer, update the authoritative control projection or leave explicit `STATE_SYNC_PENDING` with accountable owner. Any return must include a copy-ready handoff where applicable; do not wait for length warnings.

**P1:** Owner-routed new-chat *read-only recovery rehearsal* must verify every active assignment, next action, grant boundaries and SHA pins; a fresh chat can expose defects in root indexes before live rollover. Do **not** claim it was performed by creating a file.

**P2:** independent QA ENF-001 and then faithful Markdown→JSON migration/adapter plus required CI/ruleset checks. The installed GitHub ruleset currently prevents deletion/non-fast-forward but does not automatically enforce registry consistency.

**P2:** classify and separately preserve local-only historical originals and limited/restricted P0 evidence, without copying secrets or private conversations to the public master repository. Owner proof and true actor identity need an appropriate authenticated provenance mechanism, not more unverified text.

**Operational trigger:** avoid guessing token capacity: checkpoint *after each material event*, and periodically run a fresh-reader recovery test even if the chat is working. Standby `PCM-003` is preallocated `RESERVED_NOT_ACTIVE`; only Owner can effect live succession.

## 6. Coverage and limitations

**Observed directly:** exact GitHub refs and nontruncated path trees, selected authoritative root/control files and ENF-002 IQA handoff, current Owner and TQA ACK forwarded text, exact Library report bytes/checksum, local available-file inventory. **Other evidence:** relevant past-chat fragments and summaries via personal-context retrieval. **Not directly enumerated:** all ChatGPT UI conversations, hidden history, their actual activity, complete text of all Owner decisions in PCM-001/002, contents of inaccessible private files, or an exact context-window budget. No exhaustive loss count claimed.

**Auditor independence:** self-audit by PCM-002. A complete recovery-quality verdict needs fresh-reader QA; this note is not that independent assessment.
