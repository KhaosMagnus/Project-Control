# Package metadata

**Project Control Bootstrap v2.0.0** is a versioned candidate for independent QA. Its product identity is the exact immutable revision and tree (or equivalent immutable file set), including the SHA-256 of the protocol. A trusted external record binds identity and any acceptance decision. See the [versioning policy](VERSIONING_POLICY.md) for pins and provenance.

## Closed inventory

The product root contains [README.md](../../README.md) and the module `bootstrap/successor/`. This module contains [MANIFEST.sha256](MANIFEST.sha256) and exactly these 15 inputs:

- [START_HERE.md](START_HERE.md), this file, [CHANGELOG.md](CHANGELOG.md), [MIGRATION.md](MIGRATION.md) and [VERSIONING_POLICY.md](VERSIONING_POLICY.md).
- The one normative [GENERIC_PROJECT_CONTROL_PROTOCOL.md](protocol/GENERIC_PROJECT_CONTROL_PROTOCOL.md).
- The [GitHub adapter](adapters/GITHUB_DEFAULT.md).
- Seven templates: [AUTHORIZATION_REQUEST](templates/AUTHORIZATION_REQUEST.md), [BOOTSTRAP_RETURN](templates/BOOTSTRAP_RETURN.md), [INSTANCE_REGISTRY](templates/INSTANCE_REGISTRY.md), [PROJECT_STATE](templates/PROJECT_STATE.md), [REQUEST_LEDGER](templates/REQUEST_LEDGER.md), [ROLE_REGISTRY](templates/ROLE_REGISTRY.md), and the single [TRANSFER_ENVELOPE](templates/TRANSFER_ENVELOPE.md).
- The optional [structural transfer checker](transfer/validate_transfer.py).

## Verify the file set

Use direct files at a pinned revision, the file tree from a native source snapshot at that revision, or a verified local copy. Inspect the resulting product file set and layout. Expect 17 regular files. Reject missing or duplicate paths, extras in the delivered file set, symlinks and ambiguous or out-of-root paths. Keep workspace metadata and any transport wrapper separate from this inventory.

The manifest lists SHA-256 and relative paths for the 15 inputs only, in lexical order with paths relative to this module. The complete product identity covers README and the manifest separately. Compare the 15 file digests with the manifest using any equivalent SHA-256 check. If available, compare README, manifest and files to the trusted pinned tree or trusted external file inventory. Record which source, revision and checks were actually available. A matching checksum establishes byte consistency. Authenticity and authority require independent evidence. If a required trust, integrity or access check cannot be met, keep the affected writes blocked.

The delivered documents can be read and used to prepare local drafts without Python, a builder, the origin repository or network access. Historical links are informational. Actual publication needs verified access to the receiving project's current control and authorized target.
