# PCM-STATE-INTEGRITY-002 — Publication/readback checkpoint

**Project:** PROJECT_CONTROL_MASTER. **Date:** 2026-12-04. **Operator/coordinator:** PCM-002. **Source:** direct Owner instruction in originating conversation, SECONDARY_ATTRIBUTED in GitHub. **Status:** DOCUMENTARY_PUBLICATION_VERIFIED / MACHINE_ENFORCEMENT_NOT_INSTALLED.

## Git operations
1. **Portable change proposal (not protocol adoption):** `dev/portable` advanced from `8c73a14dbe0802e00b87a42e3c1532502c9b279d` to `91f6171d7c9d9c0eb9d9ab9e45c695c5eead7968` via one additive commit, `force=false` and `expected_sha` guard. Added one file: `planning/reliability/PCM-STATE-INTEGRITY-002_PORTABLE_SUCCESSOR_CHANGE_PROPOSAL_2026-12-04.md` Git blob `8a287d6610b5bb4c97dab06d15fa6a489a572f3e`. Preserved original frozen v1.0, R5 and R8 candidate bytes.
2. **Local master control procedure:** `meta/project-control` advanced from `914ccab362088f561d662196c71dea5217bbf824` to `e26795d079435103603286ec54139f6eab490857`, conditional `expected_sha`, `force=false`. Delta: two new documents and six pre-existing mutable index/route updates, zero deletions. New policy `policies/PCM-STATE-INTEGRITY-002_LOCAL_CONTROL_RELIABILITY_POLICY_2026-12-04.md` blob `e0605816cb9363700dc49adedc5fc62bbbf2c8b4`; chat census `audits/PCM-STATE-INTEGRITY-002_ISOLATION_AND_CHAT_CENSUS_2026-12-04.md` blob `e9ce6d3df027f0ea681aa2f026aeb8b29e5fd730`.

## Readback and non-effects
- Latest ref observations after both publications: `main@6d6f3639bc0cb84bc76845ad66f859e3fa1117bb` (unchanged), `dev/portable@91f6171d7c9d9c0eb9d9ab9e45c695c5eead7968`, `meta/project-control@e26795d079435103603286ec54139f6eab490857`.
- **9/9 exact target Git blob SHAs PASS**: portable proposal, control policy, census and six mutable register/index/route files. Both Git comparisons: `ahead_by=1`, `behind_by=0`, expected only-file delta; no unauthorized path changes detected.
- No GitHub permissions, security rulesets, implementation/code, QA verdict, release, adoption or external project was changed. No reviewer chat created or dispatched, no `PCM-IDQA-001` ACK yet.
- Active `R-META` ruleset presently prevents deletion/non-fast-forward and requires linear history, but has **no required status check for control-state coherence**. This procedure is **not** a technically enforced guarantee of no drift.

## Residual next action
1. Owner may use copy-ready IQA-008 transfer already provided, after recipient-state preflight; receipt/ACK must be reconciled prospectively. No false `QA_PASS` claim.
2. Prepare a bounded engineering implementation grant for a machine-checkable registry/event schema, integrity validator, negative tests and a required GitHub status check on the control branch; verify effectiveness independently. Keep substantive implementation and changes of branch rulesets subject to their distinct authorization.
3. Portable SI-01..SI-10 and SI-T01..SI-T15 are **proposal and unexecuted scenarios**, not adopted normative standard.

**Technical scope and provenance:** This document is the operator's reported readback on prior commits. Its own Git publication can only be proven by readback at the containing later commit, never by a self-referential hash in its content.
