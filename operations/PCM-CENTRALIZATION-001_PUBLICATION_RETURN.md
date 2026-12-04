# PCM-CENTRALIZATION-001 — Publication return and exact-byte inventory

**Event:** G-PUB-A / bounded documentary publication authorized by the Owner in the originating chat on 2026-12-04.
**Author of this receipt:** PCM-002. **Provenance:** primary for GitHub readback and this report text; secondary transcription for the Owner turn whose direct platform locator is not available to external readers.
**Repository:** `KhaosMagnus/Project-Control` (public).
**Scope:** 18 exact UTF-8 files added on two pre-existing refs via two additive, separately conditionally published commits. This receipt is a separately permitted governance-only additive publication.
**Source manifest (local staging):** `PCM-CENTRALIZATION-001_SOURCE_TO_GITHUB_MANIFEST.csv`, SHA-256 `e4f8ef6b9de36259f164533650a7bce85fc67f5e92630597e51638977c4a6e4a`. This SHA identifies the *local* original manifest; it is not claimed to be a separately published file.
**Execution runbook (local staging):** SHA-256 `bfc324ef15a96be67be9c626e9df751313818ab19965aa9f94c45fcce977fd92`.

## Git ref evidence

| Branch | Before (expected head) | After content publication | New tree | Added | Existing modified/deleted |
|---|---|---|---|---:|---:|
| `dev/portable` | `e022aee2dfcba6f13bba4d0f4ac57ba4a59154e6` | `76f224cdf6d2039cf0cf9c8e4287870758dbe200` | `da0636e478946081e756bec3e16a56c42a578110` | 9 | 0 |
| `meta/project-control` | `c5f23b9b1533e616a1593d2b74ae35beb696f026` | `a50be35551e5aa87510a141ce8cdc4720e13f6c6` | `b90f892d8f870ea85cebba9dc362155c30343009` | 9 | 0 |

`main` remained at `6d6f3639bc0cb84bc76845ad66f859e3fa1117bb` during publication and follow-up reading. Both content commits preserve their exact previous commit as parent. All 18 file paths were absent in the prior trees, were published with `update_ref(expected_sha=<verified old HEAD>,force=false)` and were then independently fetched by immutable commit. All fetched Git blob SHA-1 values matched their locally calculated identities. The frozen historical v1.0 blobs and other pre-existing files were unchanged in the new trees.

## Exact inventory

| Branch | Path | Bytes | SHA-256 of staged bytes | Git blob SHA-1 published/read back |
|---|---|---:|---|---|
| `dev/portable` | `planning/vnext/PCM-P1-VNEXT-DES-001_CONSOLIDATED_SPEC_DRAFT_2026-11-30.md` | 31095 | `0a51733beb9d949a893f96266314be9687efd5eb14c220e9d467785e89a6b1fd` | `f45b000983d3a380a9eb5e864871b5d21f5f6d79` |
| `dev/portable` | `planning/vnext/PCM-P1-VNEXT-DES-002_R2_CORRECTIVE_CONSOLIDATED_SPEC_DRAFT_2026-11-30.md` | 53023 | `b5127353d42d66d983a9e5e3543e26fdedfc31e1484655d0b6cf70c73630db06` | `2f9f75bf542e8393c67f4f679fd585209c74590a` |
| `dev/portable` | `planning/vnext/PCM-P1-VNEXT-DES-003_R3_CORRECTIVE_CONSOLIDATED_SPEC_DRAFT_2026-12-02.md` | 68833 | `db3aeff89a3ceb6ba1c3f62e0c31f403207754532219ae51c94b452977ee4df7` | `cb43e5c2c4b050873722c1af57b22f904ff51a36` |
| `dev/portable` | `planning/vnext/PCM-P1-VNEXT-DES-004_R4_FOCUSED_CORRECTIVE_SPEC_DRAFT_2026-12-02.md` | 76954 | `9afa9f9f07706b5efaf47020e20d9af5039aef759c3a46cd66265dd28b606eaa` | `da44fe60f29a03cf53151f47ba1fa162427abacc` |
| `dev/portable` | `planning/vnext/PCM-P1-VNEXT-DES-005_R5_FOCUSED_CLOSURE_CORRECTIVE_SPEC_DRAFT_2026-12-02.md` | 80424 | `25e0618857fb42d71a1c74157c9b977d55954feab944c6d9bb409b667ada47ea` | `34b52c0ce02850c6de7ee16a0fee38cb80020304` |
| `dev/portable` | `planning/vnext/PCM-P1-VNEXT-DES-006_R6_PROPOSED_IMP07_INTEGRATED_SPEC_2026-12-03.md` | 102450 | `83279aeaf2240863758d65bc6e88bd3010e416cb2199074427942ec4a6983506` | `be5d6d651abbfa9cd172deb211a0ba5253bbafaa` |
| `dev/portable` | `planning/vnext/PCM-P1-VNEXT-DES-007_R7_IMP07_FOCUSED_CORRECTIVE_SPEC_2026-12-03.md` | 112496 | `555857648da6389cdc50dd00a82f76c925b16e56695e6da49c52fb3f1f46bc89` | `248ee15b1fcf280715bfa82d8e8321ea508fa37f` |
| `dev/portable` | `planning/imp07/PCM-IMP-07-DES-001_DYNAMIC_SPECIALIZED_INSTANCE_MANAGEMENT_2026-12-02.md` | 31038 | `4c03181b6c91819aa6903798a546a87f874dc32f2c859938878edf8a2a2abacf` | `2f7fba3c937530f167d6b1aee0d17d5ff8b60e67` |
| `dev/portable` | `planning/vnext/README.md` | 3330 | `86e42740e3c8d1d398135225ad214d38bba06852b0a97ecd0f1d13d00767418c` | `a467449abe8866c342625c9fb78f48ef17cb39dc` |
| `meta/project-control` | `reviews/vnext/PCM-P1-VNEXT-DES-001_IQA-001_INDEPENDENT_REPORT.md` | 53514 | `6f321baf08bcaa06be9f09447d819337784cb16ceb058955e347e3b371358353` | `141b21378e3851936b9799d27410caaa34452057` |
| `meta/project-control` | `reviews/vnext/PCM-P1-VNEXT-DES-002_IQA-002_INDEPENDENT_REPORT.md` | 55413 | `3eb82c4d056129a5e7edb8a9ad42de7a6f9137f2c2d86eb03fbfa05777be5b2b` | `14181d2f80a937fdfc0e6c074511daf429a74bd3` |
| `meta/project-control` | `reviews/vnext/PCM-P1-VNEXT-DES-003_IQA-003_INDEPENDENT_REPORT.md` | 45172 | `6bd2742355bc77801e3319aa81a7b1bf015f49512e0e3f244fb6288dd845d3be` | `96acf2e562c5aee311eb2dac81170a0f6e3fdceb` |
| `meta/project-control` | `reviews/vnext/PCM-P1-VNEXT-DES-004_IQA-004_INDEPENDENT_REPORT.md` | 26429 | `bd54589ef4f4a07e8b3a5a16214e3be92738d701b3eb7f29f80505fc4359fdff` | `f95e378ca04652c7daf59f3ca917ba7c9a65ccd3` |
| `meta/project-control` | `reviews/vnext/PCM-P1-VNEXT-DES-005_IQA-005_INDEPENDENT_REPORT.md` | 17917 | `e8fd0ab052165caa165831f7712b79f76109b6dce43bcbd70a089a665a157544` | `85463cd4a69f31b1c8f264102c140a3e02d609f5` |
| `meta/project-control` | `reviews/vnext/PCM-P1-VNEXT-DES-006_IQA-006_INDEPENDENT_REPORT.md` | 34838 | `7cbcf730c0a90c11764e99aa92867c124a0b04317f2135ea4063ee3714a4cb31` | `032d3eda07d3e9dbbb8c9d95065f52a9bca728e2` |
| `meta/project-control` | `reviews/vnext/PCM-P1-VNEXT-DES-007_IQA-007_INDEPENDENT_REPORT.md` | 33856 | `ea74b90b7366804721cb6bce48c0be51a8f6f7baaf6475dbefc9b557ac42d9b5` | `78ccf66dbcfb30fe65c84c9feace15f3cdc8b315` |
| `meta/project-control` | `routes/PCM-VNEXT_RECOVERY_ENTRYPOINT.md` | 3962 | `bd1b1660c007189571cc7bb039282ff6d3999313b20d3df56e53ce5580f6131c` | `79e3378cbabc734e9a159948e038c3aa9dd1c617` |
| `meta/project-control` | `decisions/PCM-P1-VNEXT-G-C_OWNER_DESIGN_ACCEPTANCE_TRANSCRIPTION.md` | 1576 | `8716f6066afb7de4484dff0e0f852e79079a206a4ca0fcbb9c0b014567941618` | `d19fde6805753bea9eac43cf26bbee1361e3f595` |

## Classification, state and boundaries

- `DES-005 / R5`: **Owner accepted for design only** (`G-C`), exact SHA-256 `25e0618857fb42d71a1c74157c9b977d55954feab944c6d9bb409b667ada47ea`. Its `IQA-005` returned DESIGN PASS.
- `DES-006 / R6`: IQA-006 = DESIGN REVISE; it was not accepted as a successor.
- `DES-007 / R7`: IQA-007 = DESIGN REVISE with material findings `N01` (B-specific ONE_SHOT grant) and `N02` (candidate gate refers incorrectly to R6). It was not accepted as a successor.
- `IMP-07`: specialized-instance management **proposal**, not an adopted standard or granted implementation.
- The uploaded QA files are historical reports on their stated exact candidates, not permissions to implement, integrate, release or adopt.
- The G-C decision file in this commit is expressly a *transcription* of the Owner's earlier decision, not a new owner grant.
- No changes to `main`, old v1.0, security rulesets, third-party projects, code, tests, release or adoption are authorized or represented here.

## Readback, remaining test and recovery

**Two-branch documentary ingest:** `PASS` — 18/18 required new blobs read by commit and matched; both parents and both tree deltas checked, no preexisting path modified/deleted; `main` unchanged.

**GitHub-only same-instance recovery check:** evidence can be retrieved from:
1. `meta/project-control:routes/PCM-VNEXT_RECOVERY_ENTRYPOINT.md`
2. `dev/portable:planning/vnext/README.md`
3. R5 and R7 on `dev/portable`, IQA-005/IQA-007 and G-C record on `meta/project-control`.

**Independent second-agent recovery check:** `PENDING` unless separately observed. Do not claim independent-account access from this receipt. If a different agent/account cannot read a repo or branch, resolve authorization and access without substituting an unverified ZIP. This pending test is distinct from the completed GitHub ingest.

**Publication status:** `CONTENT_PUBLISHED_AND_READBACK_VERIFIED / GOVERNANCE_RECEIPT_ADDITIVE / EXTERNAL_INDEPENDENT_RECOVERY_PENDING`. The receipt itself must be checked at its actual containing commit after publication; its own future commit SHA is intentionally absent from these bytes.
