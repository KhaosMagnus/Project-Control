# PCM-P1-VNEXT-DES-008-IQA-008 — Identity-corrected read-only handoff R1

**PROJECT_ID:** PROJECT_CONTROL_MASTER
**SOURCE_ROLE_ID / SOURCE_INSTANCE_ID:** CONTROL_COORDINATOR / PCM-002
**TARGET_ROLE_ID / TARGET_INSTANCE_ID:** INDEPENDENT_DESIGN_QA / PCM-IDQA-001
**ASSIGNMENT_ID:** PCM-P1-VNEXT-DES-008-IQA-008
**ASSIGNMENT_REVISION:** R1 corrective handoff; the original assignment remains immutable at `meta@7f34b2b235b76efffda5c94db18211cd1f5be680`, Git blob `c7057bf05fe95d1bb4526e93d9df420aa6f6c9f4`.
**RECIPIENT_REGISTRY:** `INSTANCE_REGISTRY.md` and `records/instances/PCM-CONTROL-TRUTH-001_INSTANCE_CONTINUITY_AND_IQA008_2026-12-04.md` on the same control commit as this handoff.
**RECIPIENT_INITIAL_STATUS:** ASSIGNED_NOT_STARTED (prospective logical seat; actor/chat not yet bound)
**RECIPIENT_CONVERSATION:** NOT_YET_PROVIDED. A logical instance ID does not prove a session, account, person or independent reviewer exists.
**AUTHORIZED_SCOPE:** Owner's G-PUB-C + IQA-008 — independent document-only re-QA; no GitHub writes.
**CANDIDATE:** `dev/portable@8c73a14dbe0802e00b87a42e3c1532502c9b279d` `planning/vnext/PCM-P1-VNEXT-DES-008_R8_N01_N02_FOCUSED_CORRECTIVE_SPEC_2026-12-04.md`; Git blob `0370926e36696c520238a1b73e41e122cbeada36`, SHA-256 `f3ae14dd9b43424b9c3d186a274cc677693e5d2a8e57a5f20ba8a508f3b83768`.
**CONTROL_REVISION:** read and pin the then-current `meta/project-control` HEAD; verify the recipient record and this handoff at an immutable commit before delivering.
**STATUS AT AUTHORING:** CORRECTED_PREPARED / NOT DISPATCHED / NO ACK / NO QA RESULT.

## Sender preflight before actual delivery
1. Verify `PCM-002` is the accountable sender, `PCM-IDQA-001` is unique, and `INSTANCE_REGISTRY` contains the same `PROJECT_ID`, `ASSIGNMENT_ID`, `ASSIGNED_NOT_STARTED` state and handoff route. Verify Git readback and current control revision.
2. Check that the Owner's specific IQA-008 review authority still covers the exact R8 SHA; no new product, data, Git or release powers. Check sender/recipient route and that the content being transmitted is public GitHub links only.
3. The Owner supplies the new reviewing chat's effective locator (or another verified recovery route); no assumption that publishing this handoff created a chat. A first delivery requires an identifiable logical recipient, and the recipient must self-bind at intake. If a previous ACK already bound a different actor to `PCM-IDQA-001`, STOP: no second concurrent reviewer under that ID.
4. STOP as `TRANSFER_BLOCKED` if the destination register is absent, now `SUSPENDED/CLOSED/SUPERSEDED/BLOCKED`, scope expired, or source/actor/assignment conflicts.

## Receiver's mandatory first response (ACK before material QA)
The actual reviewer must expressly identify:
- `PROJECT_ID=PROJECT_CONTROL_MASTER`
- `INSTANCE_ID=PCM-IDQA-001`
- `ASSIGNMENT_ID=PCM-P1-VNEXT-DES-008-IQA-008`
- `ROLE_ID=INDEPENDENT_DESIGN_QA`
- `SOURCE_CONTROL_REVISION=<actual verified meta commit SHA>`
- `REVIEWED_CANDIDATE_SHA256=f3ae14dd9b43424b9c3d186a274cc677693e5d2a8e57a5f20ba8a508f3b83768`
- independent review ability, direct GitHub read access, any known conflicts/prior exposure, and return route. If actor or session cannot be authenticated, say `NOT_VERIFIED`; do not fabricate a person/account ID.

Before issuing an effective QA verdict, re-evaluate the registered state and assignment, competence, conflicts and evidence. A reply in chat is a proposed/intake observation until Control records and reconciles its evidence; it is not itself a control-branch write or an Owner acceptance.

## Audit task and exact sources
Read and execute the substantive independent QA requirements of the [original pinned instruction](https://github.com/KhaosMagnus/Project-Control/blob/7f34b2b235b76efffda5c94db18211cd1f5be680/handoffs/PCM-P1-VNEXT-DES-008_IQA-008_READ_ONLY_ASSIGNMENT_2026-12-04.md), including R7→R8 delta, N01/N02 adversarial tests, F01/F02/G-E3 regressions, 18 VN-IM, 44 R5 VN and 58 inherited controls. This R1 changes **recipient identification and intake procedure only**; no new QA acceptance criteria or permission.

**RETURN:** Complete `PCM-P1-VNEXT-DES-008_IQA-008_INDEPENDENT_REPORT` to Owner for conveyance to PCM-002, no ZIP required. The report must name its logical instance and any access/independence limits.

**Important:** Do not assert `DISPATCHED`, `ACTIVE` or `DESIGN PASS` until actual delivery, actor binding, effective ACK and QA evidence are observed. No new chat exists solely because its identity has been preallocated.
