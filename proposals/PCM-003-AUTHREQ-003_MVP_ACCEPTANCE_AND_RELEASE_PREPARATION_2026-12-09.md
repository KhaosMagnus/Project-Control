# PCM-003-AUTHREQ-003 — MVP acceptance and release preparation (PROPOSED)
Date 2026-12-09. NOT GRANTED. Based on independent technical PASS of exact D2 3c57bde293d4805cd296484a8854541ec49ba477, S2 4730706063f4cffbb9c155fd0cfc16c37102c992, ZIP blob d6188385ef810a823aaef5d4d6249d813eef75e2, SHA-256 906b7107d7c8827d6e400428373c896f97e1d618895c5120b408b3076fffebdb; report c54610873e3ef993b1d023149403d75c79ef727d blob aa3cd2a50856c5b9f9a77da7b623ae846b79deff. [Receipt](../operations/PCM-DEV-003-IQA-001_PASS_RECEIPT_2026-12-09.md).
## Owner decisions (separable)
A. ACCEPT D2 as usable MVP for declared scope, including exact 15 payload inputs plus manifest (16 ZIP entries), optional structural checker, documented manual migration and deferred capabilities. No adoption, integration or release implied. Preserve v1.0 and prior D REVISE.
B. Approve target version 2.0.0 (proposed, not assigned yet): versioning policy describes distinct transfer contract from frozen v1.0, requiring manual migration rather than transparent backward compatibility; major bump is conservative SemVer choice. Owner may revise number. Permit bounded release preparation, NOT integration: create release/bootstrap-v2.0.0 from exact main 6d6f3639bc0cb84bc76845ad66f859e3fa1117bb if absent, only after grant and live verification. Use exact D2 perimeter below; update README.md (base blob 56fd6d6560434e067c126c152ab86298bd57d61f), protocol version/status and package metadata, guide/versioning/changelog/migration and builder/test version references only as necessary for consistent versioned distribution. Preserve normative semantics and 15-member inventory; any material change STOP and separate decision. New version-specific ZIP and sidecar replace dev-candidate filenames on release branch only; dev D2 unchanged. Prepare source pin and deterministic distribution pin on release branch, two builds, tests and exact independent revalidation of changed files/payload; verify source-to-member equality, exclude other dev contents, no PR/merge/tag/release or main write under preparation grant. No permission changes. Coordinator may delegate within scope and record evidence using existing documentary authority. If version revised, record exact branch/name before creation.
C. Reviewer route: check Owner UI https://github.com/KhaosMagnus/Project-Control/settings/access for an eligible distinct human with write or higher; current known secondary JormungandrMagnus read, independent human identity unverified. Do not grant access or change rules without separate explicit authorization; never proxy approval via same human. R-MAIN requires valid PR review. Can prepare candidate in parallel with reviewer resolution, no merge until exact integration authorization and required approval. A future separate integration request must identify actual release candidate source/distribution, PR, target live HEAD, expected resulting tree, selected squash/rebase, approval eligibility and pre/post revalidation including resulting identity. No wholesale merge dev; no automatic cross-project adoption.
## Exact D2 reference perimeter (20 paths; no implied acceptance of remainder)
- bootstrap/dist/successor/PROJECT_CONTROL_BOOTSTRAP-dev-candidate.zip — d6188385ef810a823aaef5d4d6249d813eef75e2 (80531 B)
- bootstrap/dist/successor/PROJECT_CONTROL_BOOTSTRAP-dev-candidate.zip.sha256 — 92d379a26b564f3afa9f7cb561f95720a4a85ebd (110 B)
- bootstrap/successor/CHANGELOG.md — 3b0156eeeb43041ade4dc0d8ecabc63824f47c1a (907 B)
- bootstrap/successor/MIGRATION.md — 5e281317e31229007c5a4bd18d67ed6a19ceff7d (1217 B)
- bootstrap/successor/PACKAGE_METADATA.md — 0237dec7796807f3df4205f85a0cbdca1649e6a8 (1898 B)
- bootstrap/successor/START_HERE.md — 4e75c7ba15ef9a34416292b9d1acb19a2cab25ce (9030 B)
- bootstrap/successor/VERSIONING_POLICY.md — 225cfeb209860c37a9e03dfcf395ca0025382db1 (860 B)
- bootstrap/successor/adapters/GITHUB_DEFAULT.md — 8e479d5e619f6ff0c7cd3ef149a55f148068435a (6064 B)
- bootstrap/successor/protocol/GENERIC_PROJECT_CONTROL_PROTOCOL.md — f6e07d669e66145f50874d322931c11f0e20b735 (32471 B)
- bootstrap/successor/templates/AUTHORIZATION_REQUEST.md — 6bac68a4e7a33d48e81782f19fda9e2ce89aafb5 (1958 B)
- bootstrap/successor/templates/BOOTSTRAP_RETURN.md — 4c85e15bccec518a4f784a5fb69f143eed40a162 (2132 B)
- bootstrap/successor/templates/INSTANCE_REGISTRY.md — 8a7a5d5231d9ac53aaeb2f40993e2f0040a18027 (1317 B)
- bootstrap/successor/templates/PROJECT_STATE.md — 67c3f2c0e263bfe0f63c87901d274092e4e5ba4d (5607 B)
- bootstrap/successor/templates/REQUEST_LEDGER.md — 3114721d49647cea3406f3708455bc7e2d1ed434 (2398 B)
- bootstrap/successor/templates/ROLE_REGISTRY.md — 81002c375212530db94be5eb4faf61f2da9c793b (3045 B)
- bootstrap/successor/templates/TRANSFER_ENVELOPE.md — 91bcef2c3bc384e2d0e7ef09f0def7b32edadd75 (3547 B)
- bootstrap/successor/transfer/validate_transfer.py — 3db949e8038833ac2e686df24b477cea4b6e04c4 (3396 B)
- tests/test_build_portable.py — 4ba2474a20b04841d16870ee1ef2a8b5a5530dce (9188 B)
- tests/test_transfer_contract.py — b413620c10d6c794378a6a738d80ff29f9ef890b (9593 B)
- tools/build_portable.py — b8da3b846e11c063117c93ac500995a09b091191 (8963 B)
The final versioned preparation has these 20 functional paths (renamed ZIP pair) plus README, no planning/experimental ENF/history copies. Historical objects remain pinned and reachable on dev. If necessary dependencies outside this perimeter emerge, report and seek decision, do not silently add. The final tree/pins are not yet built or approved. Existing author/independent roles retained; no new audit of deferred features.
Requested disposition: A ACCEPT / REVISE / DEFERRED; B GRANTED / REVISE / DEFERRED (version choice); reviewer route C identify eligible person or decide separate remediation, no current access change.
