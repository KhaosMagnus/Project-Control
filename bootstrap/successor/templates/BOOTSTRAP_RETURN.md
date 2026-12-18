# Project Control bootstrap return

Use the [outcome and applicability table in START_HERE §7](../START_HERE.md#7-completion-and-return-gate). Record a reason for each `N/A`. Use `NOT ESTABLISHED` for verified absence and `UNKNOWN` for inaccessible or unverified state, with its source and impact. Preserve all previously verified identities and distinguish observations from actual effects.

| Field | Record |
|---|---|
| Project and entry route | Project identity and A INITIALIZE, B ADOPT or C MIGRATE, or discovery pending classification |
| Outcome | Exact label from the [applicability table](../START_HERE.md#7-completion-and-return-gate) |
| Decision, authority and effect | Competent actor, authenticated decision and scope, rationale, verified intake and correlated ACK where applicable, and actions applied, read-only or held |
| Scope and conformity | Approved and actual scope, exclusions, preserved processes, compatibility and applicable mandatory invariants |
| Protocol reference | Exact evaluated or used reference pin and digest, when applicable |
| Formally adopted protocol | Actual adopted version, immutable pin and digest; include verified predecessor in migration |
| Adoption checkpoint | Exact effective adoption record; retain the original in same-pin recovery or reconciliation |
| Scope-specific checkpoint | Exact revision recording actual limited-scope governance effects when present, with what it records |
| Governance adapter and control store | Actual adapter and authoritative location or verified state of absence/access |
| Input control revision and expected state | Pinned input and expected revision or verified absence for an actual authorized write |
| Observed control head | Current immutable revision, locator, observation time and evidence, independently of the checkpoint |
| Publication revision and readback | Actual authorized write, resulting immutable revision, readback and protected refs, or write disposition |
| Product state | Actual store, baseline, validated candidate and integration target as applicable |
| Roles and custody | Owner, delegations, coordinator/instance, artifact exchange or authorized equivalent and retrieval path |
| Governance records | Created, mapped and retained paths, exact revisions and preserved history |
| Gaps and deviations | Pending or UNKNOWN effects, blockers, dependencies, decision authority, exceptions and next action |
| Verification | Required scope checks, evidence and limitations, observed unchanged processes and refs where applicable |
| Return and next route | Authorized destination, original transfer ID and REPORT correlation where applicable; next action marked PROPOSED or separately AUTHORIZED |

Use actual revisions resolved after publication. A later publication of this record has its own identity and preserves earlier adoption or scope checkpoints. Use the authorized diagnostic or recovery destination for a no-write outcome. Record only the governance scope actually verified. Product work, validation, acceptance, integration and release retain their separate gates.
