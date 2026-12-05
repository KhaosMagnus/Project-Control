# PCM-TQA-001 — ENF-001 IQA-001 / Corrective intake R2

**PROJECT_ID:** PROJECT_CONTROL_MASTER
**SOURCE_ROLE_ID / SOURCE_INSTANCE_ID:** CONTROL_COORDINATOR / PCM-002
**TARGET_ROLE_ID / TARGET_INSTANCE_ID:** INDEPENDENT_TECHNICAL_QA / PCM-TQA-001
**ASSIGNMENT_ID:** PCM-STATE-INTEGRITY-002-ENF-001-IQA-001
**MODE:** STRICT GITHUB READ-ONLY / SAFE ISOLATED LOCAL TESTS / REPORT ONLY
**Authority:** ENF-002 Owner GRANTED read-only technical QA, unchanged; Owner PCM-CONTINUITY-003 documentary remediation of contradictory intake.
**Initial original handoff:** `meta/project-control@a42668bee4ffbeba9b973c85d3ce43443fe2af09:handoffs/PCM-STATE-INTEGRITY-002_ENF-001_IQA-001_PCM-TQA-001_READ_ONLY_2026-12-04.md` blob `a9ad715d64dd3c6cecbe5cd9fc27d9b8df46baec`; **superseded for operative intake only**. All substantive QA requirements, candidate pins and restrictions remain unchanged.

## 1. Material contradiction and authoritative operational resolution

The original handoff accepts `ACTOR_ID=NOT_VERIFIED` as an honest ACK value and then states that any unverified actor automatically requires `TRANSFER_BLOCKED`. This makes normal first intake impossible when platform identity is not externally visible, despite permitted Owner-mediated dispatch and logical registration.

**Correct interpretation (prospective local correction, not proof of independent human identity):**
- `INSTANCE_ID` is a durable *logical assignment seat*, recorded in the **current** control store; it is **not** a person, account, current chat URL, or proof of isolation.
- `ACTOR_ID=NOT_VERIFIED` is an evidence grade. **By itself it is not a blocking conflict** where the Owner forwards the exact ACK, the exact registered logical identity/assignment and pinned candidate agree, there is no competing actor/session already bound, and the reviewer discloses previous participation, conflicts, and technical independence limits.
- The Owner's forwarding proves the Owner submitted *that text* in this coordination conversation. It does **not** independently establish which actual platform user/assistant authored it, a cryptographic signature, or account isolation. Call this `OWNER_FORWARDED_ACK / ACTOR_UNVERIFIED`.
- A logically consistent receiver can continue **read-only fact-finding and independent technical evaluation with those limitations**. The reviewer must not claim independent person/account/technical isolation if it cannot prove them; the final report may be `TECHNICAL PASS / TECHNICAL REVISE / INCONCLUSIVE` on actual tested code **with an explicit reviewer-independence grade and acceptance limitation**.
- `ACTIVE_VERIFIED_ACTOR` must not be asserted without verified actor binding; separate `ACK_REPORTED_OWNER_FORWARDED` from `REVIEW_IN_PROGRESS_REPORTED` and `QA_ACCEPTED`.
- The coordinator/Owner may give the report a qualified evidentiary status; the Owner retains any final acceptance, and the author cannot self-certify independent QA.

**STOP remains mandatory** for actual mismatches or risk: nonexistent/revoked registered logical identity; wrong assignment/R8 instead of ENF-001; expired/incompatible grant; contradictory role; known competing target binding; reviewer admits prior authorship or material conflict that breaks independent functional assessment; unsupported GitHub source identity; or attempts to write GitHub. Mere `NOT_VERIFIED` platform actor is **not** a stand-alone STOP trigger.

## 2. Owner-forwarded ACK received in PCM-002

Original field-level Owner-forwarded text:
```text
PROJECT_ID=PROJECT_CONTROL_MASTER
INSTANCE_ID=PCM-TQA-001
ROLE_ID=INDEPENDENT_TECHNICAL_QA
ASSIGNMENT_ID=PCM-STATE-INTEGRITY-002-ENF-001-IQA-001
SOURCE_INSTANCE_ID=PCM-002
SOURCE_CONTROL_REVISION=a42668bee4ffbeba9b973c85d3ce43443fe2af09
CANDIDATE_COMMIT=31c78939da93fc512880cf332e15ed9b0917e733
OWNER_GRANTED_SCOPE=READ_ONLY_TECHNICAL_QA_ONLY
REGISTERED_STATE=ASSIGNED_NOT_STARTED
ACTOR_ID=NOT_VERIFIED
GITHUB_READ_ACCESS=VERIFIED
INDEPENDENCE=HUMAN_AND_TECHNICAL_NOT_VERIFIED
RETURN_ROUTE=OWNER_TO_PCM-002
```

**Receipt grade:** `ACK_REPORTED_OWNER_FORWARDED`, `ACTOR_NOT_VERIFIED`, `INDEPENDENCE_NOT_VERIFIED`; all field values match the pinned initial registration and candidate at the checked cut. The supplied ACK **does not explicitly attest absence of prior authorship or conflicts**. That declaration must still be requested from the reviewer; don't silently invent it. A separate chat may have issued `TRANSFER_BLOCKED` when applying the old clause—this does not invalidate the factual ACK but **requires the corrected R2 instruction to be sent** before effective QA resumes.

## 3. Mandatory continuation prior to substantive report

1. Read current `meta/project-control` HEAD and registry, compare the containing hash of this corrective R2 and the registered `PCM-TQA-001` target. Confirm no changed/revoked grant or concurrent binding. If a conflict exists STOP with exact evidence.
2. Explicitly declare no prior involvement in authoring ENF-001, known pre-exposure and conflict-of-interest, or report a limiting conflict. Disclose any lack of reproducible independent execution.
3. Return a short `R2_ACK_ADMISSIBILITY` with `SOURCE_CONTROL_REVISION`, exact code SHA and actor limitation. If eligible, perform the comprehensive technical QA from the [original ENF-001 assignment](https://github.com/KhaosMagnus/Project-Control/blob/a42668bee4ffbeba9b973c85d3ce43443fe2af09/handoffs/PCM-STATE-INTEGRITY-002_ENF-001_IQA-001_PCM-TQA-001_READ_ONLY_2026-12-04.md).
4. On return, send the **complete technical report to Owner → PCM-002**. No GitHub writes by reviewer, no automatic QA acceptance, merge or required-check deployment.

**Status at publication:** `ACK_REPORTED_OWNER_FORWARDED / QA_REPORT_NOT_RECEIVED / ACTOR_UNVERIFIED / INDEPENDENCE_UNVERIFIED`; continuing actual evaluation depends on fresh receiver response under this R2, which is **not** falsely asserted by creating this file.
