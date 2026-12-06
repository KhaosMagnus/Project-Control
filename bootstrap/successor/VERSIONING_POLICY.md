# Versioning policy

The candidate identity is the immutable Project Control source commit, with the protocol file digest and outer ZIP SHA-256. The ZIP filename uses a development marker. A later Owner decision must assign a release version and fix the associated source, distribution and evidence identities.

Preserve the frozen v1.0 package and earlier designs. Issue a new version or an explicitly superseding candidate when the protocol or payload changes. Record the predecessor, normative changes, compatibility, required migration review and effective date. An adopter records its own approval, pin and effective control revision.

Treat this candidate's unified transfer JSON as a distinct contract from historic v1.0 envelope materials. Preserve prior inputs and decisions at their original pins. See `MIGRATION.md` for a manual compatibility path.
