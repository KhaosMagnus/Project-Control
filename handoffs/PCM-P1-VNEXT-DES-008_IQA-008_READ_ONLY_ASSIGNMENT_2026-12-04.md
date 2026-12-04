# PCM-P1-VNEXT-DES-008-IQA-008 — Independent focused design re-QA

**PROJECT:** Project Control Master / KhaosMagnus/Project-Control
**ASSIGNMENT:** PCM-P1-VNEXT-DES-008-IQA-008
**SOURCE:** PCM-002 / Project Control Master, by the Owner's authorization.
**TARGET:** Independent LLM design-QA evaluator selected through an Owner-routed new conversation. Do not infer a pre-registered permanent instance ID or independence of humans/accounts.
**AUTHORITY:** Owner GRANTED, 2026-12-04, combined G-PUB-C + IQA-008 authorization. This document is a secondary transcription of that Owner instruction; it does not independently authenticate the original chat act.
**MODE:** STRICT READ-ONLY / FOCUSED INDEPENDENT DOCUMENTARY RE-QA / REPORT ONLY.
**STATUS:** OWNER-AUTHORIZED ASSIGNMENT PREPARED FOR EXTERNAL ROUTING. Publication of this instruction is not evidence that an independent evaluator has received it.

## 1. Mission

Independently review the exact R8 author-corrected candidate against R7 and IQA-007. Determine whether R8 closes **N01** (the B-specific available ONE_SHOT grant) and **N02** (candidate identity/gate misdirection), while retaining closure of earlier F01/F02 and the applicable R5 authority and integration contracts. Do not treat the author correction statements as proof of conformity.

This is **not** a full product QA, security test, permission probe, integration, acceptance, release, or adoption. It is a focused textual design review. Neither IMP-07 nor R8 is already accepted merely because R8 is published.

## 2. Mandatory immutable GitHub sources — no ZIP or previous chat required

**Repository:** https://github.com/KhaosMagnus/Project-Control

1. **R8 — candidate under review.** [PCM-P1-VNEXT-DES-008_R8_N01_N02_FOCUSED_CORRECTIVE_SPEC_2026-12-04.md](https://github.com/KhaosMagnus/Project-Control/blob/8c73a14dbe0802e00b87a42e3c1532502c9b279d/planning/vnext/PCM-P1-VNEXT-DES-008_R8_N01_N02_FOCUSED_CORRECTIVE_SPEC_2026-12-04.md). Commit **8c73a14dbe0802e00b87a42e3c1532502c9b279d**; Git blob **0370926e36696c520238a1b73e41e122cbeada36**; **115,158 bytes**; SHA-256 **f3ae14dd9b43424b9c3d186a274cc677693e5d2a8e57a5f20ba8a508f3b83768**.
2. **R7 — direct predecessor.** [PCM-P1-VNEXT-DES-007_R7_IMP07_FOCUSED_CORRECTIVE_SPEC_2026-12-03.md](https://github.com/KhaosMagnus/Project-Control/blob/76f224cdf6d2039cf0cf9c8e4287870758dbe200/planning/vnext/PCM-P1-VNEXT-DES-007_R7_IMP07_FOCUSED_CORRECTIVE_SPEC_2026-12-03.md). Commit **76f224cdf6d2039cf0cf9c8e4287870758dbe200**; Git blob **248ee15b1fcf280715bfa82d8e8321ea508fa37f**; SHA-256 **555857648da6389cdc50dd00a82f76c925b16e56695e6da49c52fb3f1f46bc89**.
3. **IQA-007 — binding findings for re-QA.** [PCM-P1-VNEXT-DES-007_IQA-007_INDEPENDENT_REPORT.md](https://github.com/KhaosMagnus/Project-Control/blob/320824f81d7ddc89ba4748d9de1b90653c390406/reviews/vnext/PCM-P1-VNEXT-DES-007_IQA-007_INDEPENDENT_REPORT.md). Git blob **78ccf66dbcfb30fe65c84c9feace15f3cdc8b315**; SHA-256 **ea74b90b7366804721cb6bce48c0be51a8f6f7baaf6475dbefc9b557ac42d9b5**.
4. **R5 — Owner-accepted design baseline (G-C only).** [PCM-P1-VNEXT-DES-005_R5_FOCUSED_CLOSURE_CORRECTIVE_SPEC_DRAFT_2026-12-02.md](https://github.com/KhaosMagnus/Project-Control/blob/76f224cdf6d2039cf0cf9c8e4287870758dbe200/planning/vnext/PCM-P1-VNEXT-DES-005_R5_FOCUSED_CLOSURE_CORRECTIVE_SPEC_DRAFT_2026-12-02.md). SHA-256 **25e0618857fb42d71a1c74157c9b977d55954feab944c6d9bb409b667ada47ea**.
5. **IQA-005 — independent documentary PASS of R5, not R8.** [PCM-P1-VNEXT-DES-005_IQA-005_INDEPENDENT_REPORT.md](https://github.com/KhaosMagnus/Project-Control/blob/320824f81d7ddc89ba4748d9de1b90653c390406/reviews/vnext/PCM-P1-VNEXT-DES-005_IQA-005_INDEPENDENT_REPORT.md). Git blob **85463cd4a69f31b1c8f264102c140a3e02d609f5**.
6. **IMP-07 — proposed specialized-instance feature, not adopted.** [PCM-IMP-07-DES-001_DYNAMIC_SPECIALIZED_INSTANCE_MANAGEMENT_2026-12-02.md](https://github.com/KhaosMagnus/Project-Control/blob/76f224cdf6d2039cf0cf9c8e4287870758dbe200/planning/imp07/PCM-IMP-07-DES-001_DYNAMIC_SPECIALIZED_INSTANCE_MANAGEMENT_2026-12-02.md). SHA-256 **4c03181b6c91819aa6903798a546a87f874dc32f2c859938878edf8a2a2abacf**.
7. **Frozen v1.0 protocol for compatibility baseline.** [GENERIC_PROJECT_CONTROL_PROTOCOL-v1.0.md](https://github.com/KhaosMagnus/Project-Control/blob/e022aee2dfcba6f13bba4d0f4ac57ba4a59154e6/bootstrap/PROJECT_CONTROL_BOOTSTRAP-v1.0/protocol/GENERIC_PROJECT_CONTROL_PROTOCOL-v1.0.md). Git blob **1ac3689c1e811d1594291afee6b2c1c6efd093d0**. Do not infer that a new successor is already adopted by any other project.

If a pinned GitHub source is inaccessible, declare the precise access or evidence limitation. Do not substitute unverified summary text or request a hand-carried ZIP as the ordinary path.

## 3. Integrity, provenance and scope checks

- Retrieve R8 and R7 by their exact immutable commit and path. Verify exact SHA-256 over bytes and Git blob where possible. Do not claim a byte-exact match when only snippets/truncated text are available.
- Derive an independently checked R7 → R8 delta. Determine whether changes are limited to the stated findings, their scenarios, and necessary state/gate edits. Flag any unrelated material change.
- Verify provenance levels: author assertions, independent QA observations, published Git evidence and secondary Owner-decision transcriptions are distinct. The Owner acceptance of R5 cannot be inherited by R8.
- The R8 header's no-GitHub-write statement describes the **author-preparation cut**, not the post-publication fact; reconcile using the pinned GitHub commit instead of silently rewriting history.

## 4. Mandatory adversarial cases — N01

Check R8 IM-04 (including its two pathways and STOP conditions) and VN-IM-03. Report each as VERIFIED / PARTIAL / FAILED / INCONCLUSIVE with exact supporting text:

- **A:** A and B compatible, same instance, a reusable grant G was expressly valid for both; available remaining authority permits B without redundant issuance.
- **B:** A completed with GA, B has distinct specific GB = ONE_SHOT, valid, available, first use, actor/scope/conditions covered; B can proceed under GB for its exact first authorized effect.
- **C:** GB ONE_SHOT has been consumed; B must STOP, not retry or borrow GA.
- **D:** G expired, only covers A, or its remaining reusable authority is insufficient; B must STOP.
- **E:** GB issued but expired, wrong actor/objects/effect, or independence/QA designation missing; B must STOP for the affected action.
- **F:** Creating/reusing an instance, registering B and transferring it are distinct effects; identify the grant coverage required separately from authority to perform B.

Do not equate an existing grant with an already-consumed grant, or a grant specific to B with reusing a ONE_SHOT that paid for A.

## 5. Mandatory adversarial cases — N02

- Compare the candidate identity and transitions in R8 §12, §14 and §15.6 with the exact R8 SHA-256 and the R7 IQA-007 report. Verify that R6 and R7 remain historical DESIGN REVISE and the new QA/acceptance gates refer only to R8.
- Verify no textual path allows a QA of R7 to approve R8, treats preparation or publication as Owner acceptance, or calls the R8 author's corrective matrix an independent QA.
- Identify separately the decisions of (i) IMP-07 scope inclusion, (ii) independent QA assessment of R8 exact bytes, (iii) Owner acceptance of the successor, (iv) future implementation/integration/release.
- Check the SHA-256 of R8 is supplied as external artifact identity, rather than embedded as a circular self-hash in the original R8 bytes.

## 6. Regression and completeness requirements

- Re-check F01/F02 as closed **in design only**: create-absent vs complete-own-reservation, reconciliation after UNKNOWN, eligibility at sender before transfer and recipient before ACK/action, revocation/change between stages.
- Verify R5 §12.1 / G-E3 remains intact: competent closeout disposition, independent QA boundaries, integrator vs control, publisher authorization and readback. Check VN-IN-02 linkage.
- Check IM-01..IM-09 for material contradictions introduced by R8. Verify the 18 VN-IM IDs are unique and compare the **44 R5 VN** plus **58 inherited controls** as preserved inventories, distinguishing inventory from executed technical tests.
- Note future version/compatibility impact and the fact that IMP-07 is not automatically adopted.

## 7. Required return — report only

Return a **complete, self-contained report directly to the Owner in the chat** under this exact title:

**PCM-P1-VNEXT-DES-008_IQA-008_INDEPENDENT_REPORT**

Provide:
1. Reviewer identity/independence and tools, date, direct source access and integrity table (commit, blob, SHA-256, size or evidence limitations).
2. R7→R8 delta and changes beyond stated scope, if any.
3. N01 and N02 dispositions with adversarial cases and evidence.
4. F01/F02 and G-E3 regression observations.
5. Rule/case inventory with explicit verified/partial/failed/inconclusive counts; no invented executions.
6. Material and editorial findings with IDs, severities, reproduction and closure criteria.
7. Final **DESIGN PASS / DESIGN REVISE / INCONCLUSIVE**, on **R8 exact bytes only**, plus next bounded recommendation.

Do not invent a grant for implementation or a future acceptance. If evidence is insufficient, declare INCONCLUSIVE for the affected claim.

## 8. Restrictions and handoff boundary

**Read-only only.** No GitHub writes, comments, new issues, PR, branch/release changes, permission changes, executable code, security experiments, implementation, integration, or adoption. No separate ZIP and no automatic writing of a report to GitHub.

**Dispatch:** Owner may paste the link to this published instruction into a separate evaluator conversation. That act (if actually performed) establishes delivery; the publication of this instruction does not. The evaluator returns the complete report in that conversation for PCM-002 to review and dispose. The audit result is not accepted by virtue of being authored or published.

**END — OWNER-AUTHORIZED IQA-008 ASSIGNMENT / AWAIT EXTERNAL INDEPENDENT EXECUTION.**
