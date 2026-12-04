# PROJECT CONTROL MASTER — INDEPENDENT TECHNICAL QA / ENF-001

**ASSIGNMENT:** `PCM-STATE-INTEGRITY-002-ENF-001-IQA-001`
**PROJECT_ID:** `PROJECT_CONTROL_MASTER`
**SOURCE INSTANCE / ROLE:** `PCM-002 / CONTROL_COORDINATOR`
**TARGET INSTANCE / ROLE:** `PCM-TQA-001 / INDEPENDENT_TECHNICAL_QA`
**OWNER AUTHORITY:** `PCM-STATE-INTEGRITY-002 / ENF-002 — OWNER GRANTED`, a bounded documentary QA assignment; transcribed in `decisions/PCM-STATE-INTEGRITY-002_ENF-002_OWNER_GRANT_TRANSCRIPTION_2026-12-04.md`. External reader sees SECONDARY_ATTRIBUTED decision text, not original cryptographic signature.
**MODE:** STRICT READ-ONLY / INDEPENDENT TECHNICAL QA / REPORT ONLY
**INITIAL STATUS:** REGISTERED `ASSIGNED_NOT_STARTED` / NOT DISPATCHED BY PUBLICATION / NO ACK
**REVIEW TARGET:** the exact ENF-001 implementation commit **`31c78939da93fc512880cf332e15ed9b0917e733`**, not the later receipt-only commit.

## 1. Mandatory first intake before material review

Resolve live `refs/heads/meta/project-control` from GitHub; read `routes/PCM-CONTROL_CURRENT_STATE.md`, `INSTANCE_REGISTRY.md`, `ROLE_REGISTRY.md`, the instance record `records/instances/PCM-STATE-INTEGRITY-002_ENF-002_PCM-TQA-001_FIRST_ASSIGNMENT_2026-12-04.md`, this pinned handoff at its containing commit and the ENF-002 Owner-decision transcription.

Return a separate initial acknowledgement:
```text
PROJECT_ID=PROJECT_CONTROL_MASTER
INSTANCE_ID=PCM-TQA-001
ROLE_ID=INDEPENDENT_TECHNICAL_QA
ASSIGNMENT_ID=PCM-STATE-INTEGRITY-002-ENF-001-IQA-001
SOURCE_INSTANCE_ID=PCM-002
SOURCE_CONTROL_REVISION=<actual verified full meta HEAD SHA>
REVIEWED_IMPLEMENTATION_COMMIT=31c78939da93fc512880cf332e15ed9b0917e733
OWNER_GRANTED_SCOPE=READ_ONLY_TECHNICAL_QA_ONLY
ACTOR_ID=<verified identity or NOT_VERIFIED>
INDEPENDENCE=<what can and cannot be demonstrated>
RETURN_ROUTE=OWNER_TO_PCM-002
```
An unverified actor, conflicting role, reused/concurrently bound target, expired grant, or incompatible register revision requires `TRANSFER_BLOCKED / NO QA EFFECT`; do not invent a session or treat a name as human independence. Re-read current status before effective report; chat acceptance and independent owner disposition are different events. Record any limits.

## 2. Immutable source contract: retrieve directly from GitHub

**Repository:** https://github.com/KhaosMagnus/Project-Control

**A. Exact reviewed technical candidate** `dev/portable@31c78939da93fc512880cf332e15ed9b0917e733`:
- [Validator source](https://github.com/KhaosMagnus/Project-Control/blob/31c78939da93fc512880cf332e15ed9b0917e733/tools/pcm_integrity.py), blob `fb7a3a5000bca2dde10aee798cbef4c6b0b0d52f`.
- [Machine-readable schema](https://github.com/KhaosMagnus/Project-Control/blob/31c78939da93fc512880cf332e15ed9b0917e733/contracts/pcm-integrity-v1.schema.json), blob `313882def196b6b51cab71e57b59591b3c8e0b16`.
- [Synthetic Git test suite](https://github.com/KhaosMagnus/Project-Control/blob/31c78939da93fc512880cf332e15ed9b0917e733/tests/test_pcm_integrity.py), blob `3320a58422a0cc8b30ed933f1264d264be35e46a`.
- [Development GitHub Actions workflow](https://github.com/KhaosMagnus/Project-Control/blob/31c78939da93fc512880cf332e15ed9b0917e733/.github/workflows/pcm-integrity-dev.yml), blob `4271284e2dfcf5fe0d5bf292cfa2f1c8aaabca05`.
- [Non-deployed target-branch CI template](https://github.com/KhaosMagnus/Project-Control/blob/31c78939da93fc512880cf332e15ed9b0917e733/ci/pcm-meta-required-check-template.yml), blob `d5cdaf3a85a3b24690e8b04da05645a9ac98d609`.
- [Implementation contract and known limits](https://github.com/KhaosMagnus/Project-Control/blob/31c78939da93fc512880cf332e15ed9b0917e733/docs/PCM-ENF-001_IMPLEMENTATION.md), blob `27d8fb2011be443c13de54c66e24277cd4cf85de`.
- [Original offline unit-test return](https://github.com/KhaosMagnus/Project-Control/blob/31c78939da93fc512880cf332e15ed9b0917e733/evidence/PCM-ENF-001_OFFLINE_TEST_RETURN_2026-12-04.md), blob `7341e079560f0fc3180d43c14b19923387e50b6d`.

**B. Subsequent technical receipt / runtime:** `dev/portable@a4db7829ad4851bf43752643ac6042f3b0fc25b3`, [receipt original](https://github.com/KhaosMagnus/Project-Control/blob/a4db7829ad4851bf43752643ac6042f3b0fc25b3/evidence/PCM-ENF-001_GITHUB_CI_AND_PUBLICATION_RECEIPT_2026-12-04.md), Git blob `3e911b60a9d9e83b904a427cb4561acf46190661`. [GitHub Actions run `47313745092`](https://github.com/KhaosMagnus/Project-Control/actions/runs/47313745092), run `completed/success`, job `structural-unit-tests` `success`, head `31c78939da93fc512880cf332e15ed9b0917e733`.

**C. Frozen design basis:** [PCM-STATE-INTEGRITY-002 portable proposal](https://github.com/KhaosMagnus/Project-Control/blob/91f6171d7c9d9c0eb9d9ab9e45c695c5eead7968/planning/reliability/PCM-STATE-INTEGRITY-002_PORTABLE_SUCCESSOR_CHANGE_PROPOSAL_2026-12-04.md), blob `8a287d6610b5bb4c97dab06d15fa6a489a572f3e`; [local policy](https://github.com/KhaosMagnus/Project-Control/blob/8b792b0d6dde593306a8c7e7f7747941a5433382/policies/PCM-STATE-INTEGRITY-002_LOCAL_CONTROL_RELIABILITY_POLICY_2026-12-04.md), blob `e0605816cb9363700dc49adedc5fc62bbbf2c8b4`. Design proposal is not accepted or adopted, but provides stated SI-01..SI-10 and SI-T01..15 tests.

**D. Governance/source state:** [Current root at ENF-002 preflight](https://github.com/KhaosMagnus/Project-Control/blob/8b792b0d6dde593306a8c7e7f7747941a5433382/routes/PCM-CONTROL_CURRENT_STATE.md), blob `bc48647355de4981e0a9de961bb8d2f57850415b`; final containing commit of this handoff supersedes that historical preflight; resolve it.

If a source is inaccessible, declare what was and was not directly retrieved. Do not substitute unverified summaries or expect a ZIP.

## 3. Required independent technical assessment

1. **Integrity and provenance:** retrieve and independently compare Git blob SHA/byte hashes of all candidate files; verify correct parent/tree, exact analyzed commit, receipt after the candidate (no code mutation between them), and the CI run's actual head, job steps and status. Re-run tests locally in isolated disposable Git repos **if available**. Never count author self-test text as independent QA.
2. **Review implementation semantics:** inspect actual `tools/pcm_integrity.py` and JSON schema. Check whether code enforces every condition it claims: real Git before/after revisions, ancestry, full changed-path manifest, frozen exclusions, unique instance IDs, assignment/role/authority linkage, registration eligibility, correct `ASSIGNED_NOT_STARTED` semantics, actor binding, readback/checkpoint, missing ledger/index/route, stale control base, report/receipt false PASS and forbidden transitions.
3. **Attack the invariants:** independently reproduce or reason with safe local fixtures across SI-T01..SI-T15; add adversarial edge cases such as duplicate JSON keys, branch/path manipulation, traversal, symlink handling, binary/non-UTF8, changed author/status, replays, cross-project identity, unauthorized role/grant claims, and conflicting concurrent control updates. Distinguish discovered real vulnerabilities from hypothetical risks.
4. **Test/scheme adequacy:** detect gaps where positive/negative fixtures can pass despite missing controls, where schema and Python enforcement disagree, the one-event-per-commit limitation, and whether four JSON registers are sufficient to represent actual Markdown governance without state loss.
5. **CI threat model:** workflow event sources, checkout/ref pinning, action pinning, safe handling of untrusted PR data, direct pushes, bypass paths, fork read access and GitHub Actions job result. Assess **prepared template** separately: its placeholder and absent branch ruleset mean no installed protection. A synthetic suite PASS is not a live protection PASS.
6. **Feasibility/gates:** determine whether `meta/project-control` must be migrated to JSON or may use a faithful, explicitly tested adapter; lay out the minimum prerequisites for deploying a **required** status check without breaking legitimate writes. Assess GitHub Free/ruleset/connector capability based on directly observed evidence, not assumptions.
7. **Authority and limits:** the validator does not authenticate Owner signatures, real external actor identities or human independence, and cannot atomically commit across Git refs. Do not convert its structural PASS to an Owner grant, QA acceptance, integration, release or adoption.
8. **Explicitly flag any material defect in code, contract, tests or workflow that would allow a malformed protected operation to pass (false negative), or valid intended operations to be rejected (false positive).** Differentiate code defects from deployment/migration prerequisites.

## 4. Verdict and return (strictly report only)

Return one complete autonomous Markdown report titled:

`PCM-STATE-INTEGRITY-002_ENF-001_IQA-001_INDEPENDENT_TECHNICAL_REPORT`

Provide source/identity ACK; tools and independence limitations; exact SHA/commit/candidate table; independent testing details (cases actually executed vs proposed), SI-T01..15 coverage with evidence; prioritized findings IDs+severity+reproduction or source line+closure criterion; technical fidelity vs design contract; CI/security and deployment feasibility; technical acceptance sufficiency `TECHNICAL PASS / TECHNICAL REVISE / INCONCLUSIVE` **for the exact ENF-001 implementation commit only**, and action recommended.

The Owner receives the report and returns it to PCM-002. A report verdict is not itself Owner acceptance or required-check deployment.

## 5. Hard restrictions

- Read-only GitHub access. Safe offline/disposable local tests permitted; never probe production, alter repository refs, call GitHub write endpoints, submit PR/issues/comments, change permissions, rulesets or workflow settings, run security experiments on live systems, implement fixes, integrate, release or adopt.
- Do not claim `PCM-TQA-001 ACTIVE` before actual verified ACK and register reconciliation. Do not produce the report as PCM-002.
- Avoid copying private data, owner chat originals or secrets into public artifacts; exact public GitHub source links suffice.

**END — ENF-001 TECHNICAL QA ASSIGNMENT READY / OWNER ROUTING REQUIRED / NO REVIEWER ACK OR VERDICT YET.**
