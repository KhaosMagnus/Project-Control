# PCM-STATE-INTEGRITY-002 / ENF-001 — GitHub publication, CI and readback receipt

**Date:** 2026-12-04. **Prepared by:** PCM-002. **Owner grant:** ENF-001 — dev/portable implementation, schema, tests, CI preparation, readback and blocker report only. This record is a technical observation and an externally secondary transcription of Owner authority, **not independent product QA or Owner acceptance**.

## Verified development publication

- **Repository:** `KhaosMagnus/Project-Control`.
- **Target:** `refs/heads/dev/portable`.
- **Expected parent / HEAD before:** `91f6171d7c9d9c0eb9d9ab9e45c695c5eead7968`.
- **Published commit:** `31c78939da93fc512880cf332e15ed9b0917e733`.
- **Git tree:** `f6d33acdaf0735d9a4443128964b2e9fbbb4bdd3`.
- **Update:** expected-before conditional ref move, `force=false`, success confirmed; subsequent GET observed target HEAD.
- **Diff:** 7 new files, 0 modified, 0 deleted. Historical v1.0, R5, R8 remain byte-preserved. `main` stayed `6d6f3639bc0cb84bc76845ad66f859e3fa1117bb`; `meta/project-control` stayed `8b792b0d6dde593306a8c7e7f7747941a5433382`.
- **Independent remote path readback:** exact 7/7 Git blob SHAs verified at the published commit against the tested local file bytes; commit comparison exactly one ahead, no behind.

## Test evidence: local and GitHub Actions

**Local:** Python 3.13.5 / Git 2.47.3; `python3 -m unittest discover -s tests -p test_pcm_integrity.py -v` → **23/23 PASS**, process exit 0 (see [offline test return](PCM-ENF-001_OFFLINE_TEST_RETURN_2026-12-04.md)); py_compile PASS; draft-2020-12 schema validity PASS using a local jsonschema checker; YAML syntax parsed.

**GitHub Actions observed:**
- [Workflow run 47313745092](https://github.com/KhaosMagnus/Project-Control/actions/runs/47313745092), workflow `PCM ENF-001 development validation` (workflow ID `440743506`), event `push`, HEAD `31c78939da93fc512880cf332e15ed9b0917e733`, `completed / success`.
- Job `structural-unit-tests`, job ID `144975380621`, `completed / success`.
- Remote job log independently inspected: `Ran 23 tests in 1.064s`, `OK`; compile step `python3 -m py_compile tools/pcm_integrity.py` reported success. All relevant GitHub Actions steps completed successfully.
- **Nonblocking runner warning:** pinned `actions/checkout@11bd71901bbe5b1630ceea73d27597364c9af683` declares Node.js 20, which was forced to Node.js 24 by the runner. Check compatibility and update under separately reviewed maintenance; this warning is not a current test failure.

## Critical separation of achieved functionality from absent guarantees

**Achieved:** independently observable GitHub repository code commit, machine-readable schema, 23 reproducible synthetic Git transition tests, workflow execution success, test and publication evidence. The validator can reject malformed *proposed structured transitions* when invoked against a Git commit pair.

**NOT achieved:** current governance `meta/project-control` uses Markdown root registers and has **not** migrated to `control/{state,ledger,index,routes}.json`. The GitHub Actions workflow is on `dev/portable`, not installed/required for meta. No required status check or bypass prevention was configured. This code does not authenticate Owner chat signatures, reviewer human independence or external sessions, and does not make product/control refs atomic.

**Outstanding:** `STATE_SYNC_PENDING` for ENF-001 in meta master control index until a separately authorized control publication records this exact dev SHA, CI report and engineering QA/rollout gate. Do not overwrite root governance under this dev-only grant.

## Next bounded gates

1. Independent technical QA of **this exact committed code/schema/tests** and validity/negative-case adequacy; separate reviewer identity and handoff required.
2. Decide documented migration or faithful adapter for Markdown master ledgers to the canonical structured JSON model, with reversible cutover and consistency readback.
3. Grant separately scoped integration of an accepted validator workflow into the target control branch, set actual required status-check rule, verify no bypass of malformed direct writes, and record real positive/negative GitHub results.
4. Only after these: claim `ENFORCED_CONTROL_INTEGRITY`. Until then report `DEV_CI_PASS / META_ENFORCEMENT_PENDING`.

**Record integrity:** this document does not contain its own future commit SHA to avoid self-reference. Its Git identity is established by the subsequent add-only containing commit and readback.
