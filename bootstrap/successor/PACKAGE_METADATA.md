# Package metadata

Package **Project Control Bootstrap v2.0.0**. Status **versioned candidate for independent QA and a subsequent Owner integration decision**.

The single normative protocol candidate is `protocol/GENERIC_PROJECT_CONTROL_PROTOCOL.md`. The sole unified transfer template is `templates/TRANSFER_ENVELOPE.md`. The closed payload comprises `START_HERE.md`, this file, `CHANGELOG.md`, `MIGRATION.md`, `VERSIONING_POLICY.md`, the protocol, the GitHub adapter, the seven governance templates, and the structural checker. The builder's `PAYLOAD` lists the exact 15 paths. The ZIP has one additional member, `MANIFEST.sha256`.

All members are rooted at `PROJECT_CONTROL_BOOTSTRAP-v2.0.0/`, ordered by relative POSIX name and stored uncompressed. Entries use Unix regular-file mode 0644 and the fixed ZIP timestamp 1980-01-01 00:00:00. There are no directory entries, comments or extra fields. The internal manifest lists the SHA-256 of each payload member. The outer sidecar gives the digest of the completed ZIP. Verify publisher provenance separately. Source commit, protocol, manifest and ZIP digests are fixed in external build evidence.

To rebuild offline, use a Git checkout with the exact source revision and byte-identical, clean payload. Run `python3 tools/build_portable.py --repo . --revision FULL_SOURCE_COMMIT --output /path/to/new-directory` from the source checkout. Provide an existing real parent outside that checkout and a fresh output name. Use Python 3.10+ and Git with `GIT_NO_LAZY_FETCH` support. A destination left by an interrupted process should be inspected as incomplete and a fresh destination chosen for a new build. Inspect the archive and verify both digests before use.

The [versioning policy](VERSIONING_POLICY.md) records the immutable references for the frozen v1.0 predecessor and design basis. The assigned version identifies the candidate under review. Using the candidate on a project requires that project's explicit decision, authority and recorded exact pin.
