# PCM-PILOT-001 — resultado del ensayo operativo sintético

Fecha de control: 2026-12-18. Ejecuta PCM-003 como coordinador, no QA independiente.
Autoridad: AUTHREQ-008 C, registro 56e43e54bf6bbdec38194953ffd86057483c6d9e, blob 8d929a4253256f981e0f8ffa5de573f894169990.
Plan: operations/PCM-PILOT-001_SYNTHETIC_OPERATIONAL_TEST_PLAN_2026-12-18.md, blob bde25bc69296f1c14f981d2f79adca7501a14cb9.

Input: main 29fe93a8783dbf5b0539650fc3cf4fd3765f4320, tree 8d178111845c062db7fc80412e86c55145db7af0, original accepted candidate 7d7365d93a396aa2cd10b5941da4149d8a3f6de5. Protocol SHA-256 57d6f4c2f3afaac4d40248bebd9218f623244a268a236f8242ee31062ce7cc65. Historical protocol input: 0c7936bc0e4f5f7aa3fd41c7699acbec3ee1ba8e, blob 1ac3689c1e811d1594291afee6b2c1c6efd093d0, SHA-256 586cb4d8740e33ac8a3a6db65a5ce1506fe855ca1968adacd3034352106c70e3.

## Results
PASS means the bounded rehearsed checks executed successfully, not that a real adopter has completed its governance or that the protocol is exhaustive.

| Case | Status | Observed |
|---|---|---|
| P01 | PASS | 17/17 Git blob identities checked on retrieval; rebuilt matching tree, modes/path inventory, 15/15 manifest digests. |
| P02 | PASS (bounded) | Verified absent baseline/refs; synthetic grant, verified intake, separate ACK record before local action, control commit with absent-ref guard and readback; product ref remains absent; correlated return. |
| P03 | PASS (bounded) | Full/limited/no-adoption examples; preexisting product ref and workflow blob preserved; no-adoption has no local repo write. |
| P04 | PASS (bounded) | Real pinned historical v1 protocol bytes, synthetic active-record mapping; old transfer blob and protocol preserved, predecessor ancestry, UNKNOWN remains blocked; same-pin recovery retains original v2 checkpoint, current head differs. |
| P05 | PASS (bounded) | Actual distributed validator run; explicit manual policy checks translated into harness; assignment/ACK/action/report, artifact digest+length, separate simulated QA/Owner actor records. |
| P06 | PASS | Wrong target, no grant, unknown grant, wrong reply assignment and stale Git expected-head rejected/STOP; stale attempt left ref unchanged. |
| P07 | PASS | Source file bytes/tree unchanged; local fixtures disposable; no remote writes performed by harness; remote ref readback matched preflight before evidence publication. |

## Reproduction
Obtain all 17 exact files from the pinned main tree, verify each Git blob SHA and mode against recursive tree, and verify package manifest. Initialize a scratch Git index in the source snapshot and stage the 17 files (no source data change). Obtain old pinned protocol bytes as above. Run `python3 pilot.py /path/to/source /path/to/v1.md > results.json`. See results.json for Git/Python versions, local commit identities, gate observations and transfer examples. Ephemeral commits are not globally retrievable; rerunning produces new commit identities. This is an executable rehearsal with abbreviated synthetic control copies, not a completed full-template adoption return or independent QA, nor a real migration. Scenario-specific role decisions and verification are explicitly simulated by the harness; no account separation, external delegated identity, GitHub server CAS, production/publication, real usability, or cross-platform claims. Actual user-facing use and complete mandatory records remain to be exercised in a separately granted adopter pilot. Source package remains frozen.

Remote pre/post simulation observed before evidence deposit: main 29fe93a8783dbf5b0539650fc3cf4fd3765f4320; dev/portable 3c57bde293d4805cd296484a8854541ec49ba477; release/bootstrap-v2.0.0 7d7365d93a396aa2cd10b5941da4149d8a3f6de5; meta/project-control 56e43e54bf6bbdec38194953ffd86057483c6d9e; meta/project-control-artifacts 008ccb54f59b6557cf1704aacb9c3430461ef8de. No release or v2.0.0 tag observed. Release UI workflow blocked separately; no release claimed.

Disposition: PASS — bounded synthetic rehearsal, no material protocol defect established. Neither this report nor its outcome is authority for real adoption, release, or further modifications. Proposed: resolve formal release publication and select a single authorized real-project pilot.
