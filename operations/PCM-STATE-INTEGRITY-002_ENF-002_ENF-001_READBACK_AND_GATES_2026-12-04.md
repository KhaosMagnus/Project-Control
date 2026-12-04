# ENF-002 — ENF-001 source verification and unresolved deployment gates

**Coordinator:** PCM-002. **Date:** 2026-12-04. **Audit class:** coordinator source readback, NOT independent technical QA.
**Repository:** `KhaosMagnus/Project-Control`.

## Directly verified GitHub evidence
- Implementation: **`dev/portable@31c78939da93fc512880cf332e15ed9b0917e733`**, tree `f6d33acdaf0735d9a4443128964b2e9fbbb4bdd3`, direct parent `91f6171d7c9d9c0eb9d9ab9e45c695c5eead7968`.
- Exact candidate code `tools/pcm_integrity.py` blob **`fb7a3a5000bca2dde10aee798cbef4c6b0b0d52f`**; schema `contracts/pcm-integrity-v1.schema.json` blob **`313882def196b6b51cab71e57b59591b3c8e0b16`**; tests `tests/test_pcm_integrity.py` blob **`3320a58422a0cc8b30ed933f1264d264be35e46a`**.
- Workflow `.github/workflows/pcm-integrity-dev.yml` blob **`4271284e2dfcf5fe0d5bf292cfa2f1c8aaabca05`**; prepared and **not installed on control** template `ci/pcm-meta-required-check-template.yml` blob **`d5cdaf3a85a3b24690e8b04da05645a9ac98d609`**.
- Original off-line test return blob `7341e079560f0fc3180d43c14b19923387e50b6d`; implementation documentation blob `27d8fb2011be443c13de54c66e24277cd4cf85de`.
- Subsequent evidence commit **`dev/portable@a4db7829ad4851bf43752643ac6042f3b0fc25b3`**, direct parent ENF-001 code commit, receipt `evidence/PCM-ENF-001_GITHUB_CI_AND_PUBLICATION_RECEIPT_2026-12-04.md` blob **`3e911b60a9d9e83b904a427cb4561acf46190661`**. The receipt itself says **23/23 local PASS**, but the source code/CI provenance is separately checked.
- **GitHub Actions run `47313745092`** directly fetched: `completed/success`, `push`, exact head `31c78939da93fc512880cf332e15ed9b0917e733`, workflow ID `440743506`; job ID `144975380621` `structural-unit-tests`: `completed/success`, its test and py_compile steps each `success`. The original receipt states `Ran 23 tests in 1.064s — OK`; the fresh API job readback verified step conclusions but did not independently re-open raw log bytes in this ENF-002 turn.
- Branches at ENF-002 preflight: `main@6d6f3639bc0cb84bc76845ad66f859e3fa1117bb`, `dev/portable@a4db7829ad4851bf43752643ac6042f3b0fc25b3`, `meta/project-control@8b792b0d6dde593306a8c7e7f7747941a5433382`.

## Scope and limitations
The tested validator consumes proposed **structured JSON** `control/state.json`, `control/ledger.json`, `control/index.json`, `control/routes.json` and a per-commit event. The current master control state is **Markdown**, not the expected JSON dataset. It cannot validate live `meta/project-control` as currently structured without an authorized migration or a tested faithful adapter.

The `R-META` ruleset ID `27717600` currently has **deletion / non_fast_forward / required_linear_history**, but no required integrity status-check rule. GitHub `branch_protection` admin capability was previously reported 403. ENF-002 does not alter or test bypass enforcement.

**Verdict:** `ENF-001 DEV_CI_PASS / READBACK_VERIFIED / INDEPENDENT_TECHNICAL_QA_NOT_EXECUTED / META_REQUIRED_CHECK_NOT_DEPLOYED / NOT_ENFORCED`.

## Required next work, not granted by this documentary publication
1. Owner sends exactly the corrected technical QA assignment to an actual independent reviewer; reader ACKs `PCM-TQA-001`, verifies exact ENF-001 bytes and reports without GitHub writes.
2. PCM-002 reconciles the original incoming QA, exact candidate and independence limits before a later acceptance decision.
3. Prepare an authorized Markdown-to-JSON migration or compatibility adapter, and actual required-check gate; test bypass/direct-push behavior only under separate security authorization. No current assertions of enforced protection.

**END: documentary evidence reconciled; there is no QA PASS on ENF-001 nor required status check yet.**
