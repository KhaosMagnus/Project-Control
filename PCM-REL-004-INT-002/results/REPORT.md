# PCM-REL-004-INT-002 — Execution return: MERGED / EXACT READBACK PASS
Classification: PUBLIC_CLEARED. Source PROJECT_CONTROL_MASTER / PCM-INT-001 / INTEGRATION_EXECUTOR; target PROJECT_CONTROL_MASTER / PCM-003 / CONTROL_COORDINATOR. Correlation PCM-REL-004-INT-002-T01 → T02 durable ACK → T03 REPORT. Authority AUTHREQ-008 A and AUTHREQ-009 applied verified, control 7bd3f2d7f8d6e4ce51282f2cf55795afc90ae74f/handoff blob dd888c1cb3b33854a1b6210d71dc4ddc7a584357. Owner ACCEPT and separate QA PASS previously verified. T02 ACK @ ca2fa0668d0a7b85b309db37c531033880f9b195 blob ed4962032aa3241fc0be1c42183f4285d328baff, 2385 b23d6dc870e73b50bc3cf69b5f8a37dc5724b77e6595db9b83f1d895d64a5ce2 (bytes SHA-256), read back before merge. No second PR/QA/approval.

## Execution readback

- Preflight exact refs/pins, PR #1 OPEN/CLEAN mergeable=true, all 3 rulesets verified unchanged from effective preflight (R-MAIN active, PR required, approvals count 0, squash/rebase, no bypass); no competing PR, zero check runs/status contexts.
- One supported GitHub squash operation with expected head 7d7365d93a396aa2cd10b5941da4149d8a3f6de5. GitHub responded merged=true, SHA 29fe93a8783dbf5b0539650fc3cf4fd3765f4320, "Pull Request successfully merged". No retry.
- [PR #1](https://github.com/KhaosMagnus/Project-Control/pull/1) readback CLOSED, merged=true, merge_commit_sha 29fe93a8783dbf5b0539650fc3cf4fd3765f4320, merged_by KhaosMagnus, merged_at 2026-12-18T08:12:58Z. Account observation, not independent physical identity.
- [Live main actual result](https://github.com/KhaosMagnus/Project-Control/commit/29fe93a8783dbf5b0539650fc3cf4fd3765f4320), sole parent 6d6f3639bc0cb84bc76845ad66f859e3fa1117bb, tree 8d178111845c062db7fc80412e86c55145db7af0. Exact accepted tree same as candidate, not same commit (expected squash).
- Unchanged live release/bootstrap-v2.0.0 7d7365d93a396aa2cd10b5941da4149d8a3f6de5; dev/portable 3c57bde293d4805cd296484a8854541ec49ba477; control 7bd3f2d7f8d6e4ce51282f2cf55795afc90ae74f. Artifact head at T02 ACK after merge; this report is a subsequent authorized add-only artifact. All three rulesets byte-equivalent in returned JSON pre/post. No ruleset, permission, tag, release, pilot, adopter, other product or control writes.
- 17/17 regular blobs mode 100644 and paths exactly equal candidate tree. All 15 manifest input hashes computed directly from base64 bytes retrieved at immutable post-merge revision (not inherited QA). Protocol digest verified 57d6f4c2f3afaac4d40248bebd9218f623244a268a236f8242ee31062ce7cc65.
- State handoff to PCM-003 for independent reconciliation/closure; no inference of platform transactional concurrency guarantees, physical identity isolation, publication or actual adopter/pilot outcomes.

## Exact 17 product blobs
| Path | Mode | Git blob |
|---|---|---|
| README.md | 100644 | 0de10b7b1f79ae755ab01b64bf228bac986406f1 |
| bootstrap/successor/CHANGELOG.md | 100644 | e081338e023a9d6c4bcb235a21ef6cfad5684ddc |
| bootstrap/successor/MANIFEST.sha256 | 100644 | 364fb7d26e57052c7914fc8c28785c71b1c96926 |
| bootstrap/successor/MIGRATION.md | 100644 | 992b918dbf4dace14246cfb6ed9e924d9419b0a3 |
| bootstrap/successor/PACKAGE_METADATA.md | 100644 | b5de779ae50d3ab52d86c3e4254467a67d63ad1e |
| bootstrap/successor/START_HERE.md | 100644 | 200015eccb221d40a78a08ab4841aafcd1c6a5dc |
| bootstrap/successor/VERSIONING_POLICY.md | 100644 | 5f26dd3485a2468b6669512c68be303512a126dd |
| bootstrap/successor/adapters/GITHUB_DEFAULT.md | 100644 | 8e479d5e619f6ff0c7cd3ef149a55f148068435a |
| bootstrap/successor/protocol/GENERIC_PROJECT_CONTROL_PROTOCOL.md | 100644 | c798b860205fd777d0b875bb84527e1ac90e0ae9 |
| bootstrap/successor/templates/AUTHORIZATION_REQUEST.md | 100644 | 6bac68a4e7a33d48e81782f19fda9e2ce89aafb5 |
| bootstrap/successor/templates/BOOTSTRAP_RETURN.md | 100644 | 0255d23066cca307cedbf952689bc4d47e302bdf |
| bootstrap/successor/templates/INSTANCE_REGISTRY.md | 100644 | 8a7a5d5231d9ac53aaeb2f40993e2f0040a18027 |
| bootstrap/successor/templates/PROJECT_STATE.md | 100644 | 67c3f2c0e263bfe0f63c87901d274092e4e5ba4d |
| bootstrap/successor/templates/REQUEST_LEDGER.md | 100644 | 3114721d49647cea3406f3708455bc7e2d1ed434 |
| bootstrap/successor/templates/ROLE_REGISTRY.md | 100644 | 81002c375212530db94be5eb4faf61f2da9c793b |
| bootstrap/successor/templates/TRANSFER_ENVELOPE.md | 100644 | 91bcef2c3bc384e2d0e7ef09f0def7b32edadd75 |
| bootstrap/successor/transfer/validate_transfer.py | 100644 | 3db949e8038833ac2e686df24b477cea4b6e04c4 |

## Actual SHA-256 readback (15/15 match manifest)
| Path | Computed SHA-256 | Result |
|---|---|---|
| bootstrap/successor/CHANGELOG.md | 300921e65aaeaa22d75e3dd76d1d6d8fbff592511366134c2e7bcba1e074087e | PASS |
| bootstrap/successor/MIGRATION.md | bab196f50f69791a431d471b1110ca89ab1472d15cc1800619d4c0c411ddfe89 | PASS |
| bootstrap/successor/PACKAGE_METADATA.md | b33f7dbfadc9fb3db90e7d61e7453f7d3c815ed4bf6cc72a1f52a280a9dbd8a6 | PASS |
| bootstrap/successor/START_HERE.md | c768a8974e37f9e5ad9c9179904db2868d67e181ed6db944c7f3159c170bb3cb | PASS |
| bootstrap/successor/VERSIONING_POLICY.md | f5cae1ca2f5a3ae24c973f13bab454c8293b260667d0ee5980aded9bec93ff69 | PASS |
| bootstrap/successor/adapters/GITHUB_DEFAULT.md | d7917e05e9b703e747312db79d1eca82b9ca1249d23f81ba6959aab70751adc3 | PASS |
| bootstrap/successor/protocol/GENERIC_PROJECT_CONTROL_PROTOCOL.md | 57d6f4c2f3afaac4d40248bebd9218f623244a268a236f8242ee31062ce7cc65 | PASS |
| bootstrap/successor/templates/AUTHORIZATION_REQUEST.md | 80d4b012bf7482c1ce9baa709c4c00f7d8712bb231f463ac7945b925cade8bd0 | PASS |
| bootstrap/successor/templates/BOOTSTRAP_RETURN.md | d109f9aeb13e7328c11772bcace8a431889f591dc50477fc1fcac0e5726de308 | PASS |
| bootstrap/successor/templates/INSTANCE_REGISTRY.md | 960a4ca7d6391f28ce7f193892674ad783f09e6679836d13bafe8da61bfe33ad | PASS |
| bootstrap/successor/templates/PROJECT_STATE.md | 573d56e5e6e7c06c67ceb7e595803b8278777198dde2e5f829fe78d037c6ceb1 | PASS |
| bootstrap/successor/templates/REQUEST_LEDGER.md | 6f79dffb011e4919a9f3511ff4a297a503d47f18b4371bf7ff0981fff23f2705 | PASS |
| bootstrap/successor/templates/ROLE_REGISTRY.md | 7341af50ea619aa559c4d9d1697915800eb8e0ade3e9b077b2504eba216d01de | PASS |
| bootstrap/successor/templates/TRANSFER_ENVELOPE.md | a3b2f03c874ae82e5092a0ed6ab9e9354385d732c26126f7d16f7b7f04e86b54 | PASS |
| bootstrap/successor/transfer/validate_transfer.py | 888772ed2dd76d018e8f3aaeed07230f7371979f1c14814b6270af455d300923 | PASS |
