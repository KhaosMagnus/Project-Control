# PCM-VNEXT — Single recovery entrypoint (staged proposal)

**Status at preparation:** LOCAL STAGING / NOT YET PUBLISHED. Not itself evidence that listed GitHub writes occurred.

**Authority boundaries:** Owner accepted `PCM-P1-VNEXT-DES-005 / R5` as a DESIGN (G-C). R6 and R7 are unaccepted candidate successors, respectively IQA-006 and IQA-007 = DESIGN REVISE. The IMP-07 dynamic-instance proposal is not adopted. Neither G-C nor the proposed archive authorizes implementation, integration, release, alteration of v1.0, or adoption in other projects.

## Retrieval procedure for any LLM (no prior conversation required)

1. Open GitHub repository `KhaosMagnus/Project-Control` and resolve **current** refs `dev/portable` and `meta/project-control` to full commit SHAs. The historical intake heads were `e022aee2dfcba6f13bba4d0f4ac57ba4a59154e6` and `c5f23b9b1533e616a1593d2b74ae35beb696f026` respectively. Those are **historic baselines, not promised live heads**.
2. On `dev/portable`, read `planning/vnext/README.md` and the exact artifacts for DES-005 R5, DES-007 R7 and IMP-07; check complete file hash and Git blob at the observed pinned revision.
3. On `meta/project-control`, read IQA-005 (DESIGN PASS of R5), IQA-006 (DESIGN REVISE of R6), IQA-007 (DESIGN REVISE of R7), and the G-C decision record. Do not treat the archive of a QA report as proof that its candidate is approved or that a specific QA gate is satisfied.
4. **Current documentary blocker:** R7 has two material findings from IQA-007: N01 (grant specific to B may be ONE_SHOT, still available), N02 (§12 candidate-gate targeting incorrectly refers to R6). Handoff the correction to an authorized author; do not auto-generate R8 or assume a further QA decision.
5. The original §12 and v1.0 bootstrap remain at historical immutable sources on `dev/portable`. Keep all other adoptants on their own pinned protocol. `main` is not the documentary work branch.
6. Distinguish *document exists*, *readback verified*, *QA verdict*, *Owner acceptance*, *implementation permission*, *release*, and *adoption*. No statement transfers between stages by default.
7. If GitHub access returns 404, state the access limitation and verify repo/permissions/locator; **do not** ask the Owner to transport a ZIP as the standard remedy. Use a trusted read-only access route or a bounded exception with original SHA attestation.

## Authority and provenance

- `OWNER ACCEPTED` message in this conversation explicitly fixes G-C for DES-005 R5 (SHA-256 `25e0618857fb42d71a1c74157c9b977d55954feab944c6d9bb409b667ada47ea`). The record in GitHub would be a *secondary transcription* of the original turn unless the original platform source is separately verifiable. It must say so.
- IQA independent reports identify their exact reviewed inputs and bounded conclusions. The reviewer and author are role-separated; no unsupported inference of independent humans.
- Proposed archival paths and this route require actual publication grant and readback; no artifact here conveys that grant.

## File map and proof

`planning/vnext/` and `planning/imp07/` are product-design staging on `dev/portable`.
`reviews/vnext/`, `decisions/` and `routes/` are local governance records on `meta/project-control`.
Exact source checksums and intended paths are in the separately prepared `PCM-CENTRALIZATION-001_SOURCE_TO_GITHUB_MANIFEST.csv`, whose entry rows are not published-source claims.

## Next decision

Authorize a *bounded, additive, public documentary ingest* with separate paths, no deletion, no overwrite, no writes on `main`, no changes to frozen bootstrap or current GitHub rulesets. The publisher must first inspect the current HEADs, verify publicability of exact bytes, then perform guarded writes and readback every resulting blob; on mismatch or `UNKNOWN`, STOP and reconcile before retry. Prepare a final publication receipt in a later authorized additive commit, with the real GitHub commit/blob IDs.
