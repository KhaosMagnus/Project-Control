# Project Control — vNEXT design history (staging entrypoint)

**Scope:** Development candidate documents only. This index is a staged proposal; it does not claim published commits or constitute a release. `main` remains untouched.

**Current product-state summary at preparation:** R5 was accepted by the Owner at G-C **for design only**. R6 and R7 extend R5 with IMP-07 and received DESIGN REVISE. R7 is the latest documented candidate, not approved for implementation, release or adoption. The latest independent report is IQA-007. IMP-07 remains a scope-change proposal; its inclusion in a candidate is not adoption.

**Git branch:** `dev/portable` — historical v1.0 bootstrap must remain frozen. New candidate files live under `planning/vnext/` and `planning/imp07/`.

**Control branch:** `meta/project-control` — report originals under `reviews/vnext/`; route and decisions under `routes/` and `decisions/`. Do not merge this branch into the product branch.

**Locate context:** read the project route `routes/PCM-VNEXT_RECOVERY_ENTRYPOINT.md` on `meta/project-control`, check both current branch HEADs, retrieve R5, R7, IQA-005, IQA-007 and IMP-07 by exact commit/blob, then consult older revisions only when needed. Do not infer publication or acceptance from this index itself.

## Candidate identity inventory (SHA-256 over exact UTF-8 bytes)
- **DES-001** `planning/vnext/PCM-P1-VNEXT-DES-001_CONSOLIDATED_SPEC_DRAFT_2026-11-30.md` — 31095 bytes — SHA-256 `0a51733beb9d949a893f96266314be9687efd5eb14c220e9d467785e89a6b1fd` — `CANDIDATE_DESIGN_REVISE`.
- **DES-002** `planning/vnext/PCM-P1-VNEXT-DES-002_R2_CORRECTIVE_CONSOLIDATED_SPEC_DRAFT_2026-11-30.md` — 53023 bytes — SHA-256 `b5127353d42d66d983a9e5e3543e26fdedfc31e1484655d0b6cf70c73630db06` — `CANDIDATE_DESIGN_REVISE`.
- **DES-003** `planning/vnext/PCM-P1-VNEXT-DES-003_R3_CORRECTIVE_CONSOLIDATED_SPEC_DRAFT_2026-12-02.md` — 68833 bytes — SHA-256 `db3aeff89a3ceb6ba1c3f62e0c31f403207754532219ae51c94b452977ee4df7` — `CANDIDATE_DESIGN_REVISE`.
- **DES-004** `planning/vnext/PCM-P1-VNEXT-DES-004_R4_FOCUSED_CORRECTIVE_SPEC_DRAFT_2026-12-02.md` — 76954 bytes — SHA-256 `9afa9f9f07706b5efaf47020e20d9af5039aef759c3a46cd66265dd28b606eaa` — `CANDIDATE_DESIGN_REVISE`.
- **DES-005** `planning/vnext/PCM-P1-VNEXT-DES-005_R5_FOCUSED_CLOSURE_CORRECTIVE_SPEC_DRAFT_2026-12-02.md` — 80424 bytes — SHA-256 `25e0618857fb42d71a1c74157c9b977d55954feab944c6d9bb409b667ada47ea` — `OWNER_ACCEPTED_DESIGN_ONLY`.
- **DES-006** `planning/vnext/PCM-P1-VNEXT-DES-006_R6_PROPOSED_IMP07_INTEGRATED_SPEC_2026-12-03.md` — 102450 bytes — SHA-256 `83279aeaf2240863758d65bc6e88bd3010e416cb2199074427942ec4a6983506` — `CANDIDATE_DESIGN_REVISE`.
- **DES-007** `planning/vnext/PCM-P1-VNEXT-DES-007_R7_IMP07_FOCUSED_CORRECTIVE_SPEC_2026-12-03.md` — 112496 bytes — SHA-256 `555857648da6389cdc50dd00a82f76c925b16e56695e6da49c52fb3f1f46bc89` — `CANDIDATE_DESIGN_REVISE`.
- **IMP-07** `planning/imp07/PCM-IMP-07-DES-001_DYNAMIC_SPECIALIZED_INSTANCE_MANAGEMENT_2026-12-02.md` — 31038 bytes — SHA-256 `4c03181b6c91819aa6903798a546a87f874dc32f2c859938878edf8a2a2abacf` — `SCOPE_CHANGE_PROPOSAL`.

These entries become valid GitHub retrieval paths only after an authorized write and readback. Later commits must be checked for the live immutable pin.
