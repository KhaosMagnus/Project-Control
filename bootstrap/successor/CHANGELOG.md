# Bootstrap v2.0.0 — candidate changes

The target version identifies the candidate prepared from the accepted D2 MVP under PCM-003-AUTHREQ-003. The unified transfer contract differs from the frozen v1.0 contract. The [migration guide](MIGRATION.md) describes manual coexistence and cutover.

- Retains the v1.0 governance model and adds the unified transfer contract with an optional structural checker.
- Configures classified artifact exchange, add-only deposits and immutable readback. Adds adopter improvement intake to the request ledger.
- Adds initial governance templates, separate authorization and bootstrap return templates, and a fresh bootstrap walkthrough guide.
- Implements the [R5 packaging mechanics](https://github.com/KhaosMagnus/Project-Control/blob/0c7936bc0e4f5f7aa3fd41c7699acbec3ee1ba8e/planning/vnext/PCM-P1-VNEXT-DES-005_R5_FOCUSED_CLOSURE_CORRECTIVE_SPEC_DRAFT_2026-12-02.md) for the candidate inventory. The 14 R5 §9 document paths are joined by the bundled structural transfer checker at `transfer/validate_transfer.py`.
- Leaves the full R5 IMP-01–05 event/state machinery, migration validation, permission-verified transfers and QA reconciliation for later increments. R8 N01/N02, full IMP-07 instance lifecycle automation and ENF runtime enforcement are outside this package. Their original sources retain their existing status.
