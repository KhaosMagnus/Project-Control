# PCM-STATE-INTEGRITY-002 — Portable successor change proposal (control-truth reliability)

**Project:** Project Control Master.
**Status:** AUTHOR DESIGN PROPOSAL / NOT ACCEPTED AS PORTABLE STANDARD / NO IMPLEMENTATION OR RELEASE.
**Date:** 2026-12-04.
**Author instance:** PCM-002, CONTROL_COORDINATOR (documentary design).
**Owner direction:** direct 2026-12-04 request to fix the observed recurrence of unregistered chats/assignments, stale state and delayed transfer envelopes; provenance is secondary in GitHub absent original Owner-turn authentication.
**Predecessor:** frozen v1.0 protocol, Git blob `1ac3689c1e811d1594291afee6b2c1c6efd093d0`; R5 accepted design only, R8 pending IQA-008. This proposal **does not change their immutable bytes**, their QA gates or adopted versions.

## 1. Evidence, contradiction and corrected architecture

At `meta/project-control@7f34b2b235b76efffda5c94db18211cd1f5be680`, published 2026-12-04 records identified the new R8/IQA-008 but root `INSTANCE_REGISTRY` still described only PCM-001. PCM-002 identity and IQA-008 target were not centrally registered until corrective commits `6b897e46f4450cfe97b89749bb0697cbccb5f398` and `914ccab362088f561d662196c71dea5217bbf824`. Seven historic vNEXT independent QA reports exist, but no independently established one-to-one chat-instance identities. The root problem is that **doc publication, control-state projection and transfer delivery were separated without a mandatory closure dependency**.

**Mandatory conceptual correction:** separate execution/approval permissions, **not access to the shared authorized control state**. A project-specific control store is the governed single source for current assignment/authority/decision state; each concrete source artifact remains authoritative for its own bytes and revision, and product/code Git refs remain factual authority for product existence. A master standard's repo is the authoritative version source for the *standard*; it does not automatically become the live control ledger of every adopter.

Authorized agents can read the same recoverable control state, while write permissions, Owner decisions, QA decisions and integration remain separately governed. A chat is a client/interface, not an independent ledger.

## 2. Proposed portable invariants (not yet adopted)

### SI-01 — Project control namespace
Each adopter MUST identify exactly one authoritative `CONTROL_STORE`, active `CONTROL_REVISION`, coordinator instance and recovery entrypoint. Multiple project control stores require an explicit owner-governed precedence/synchronization contract. Ordinary chat memory or exported ZIP is never the authoritative mutable state. The master protocol has its own control store; each adopter pins its standard version and maintains its own local authority.

### SI-02 — Logical instance/assignment identity
Before any operational transfer, coordinator MUST locate/create a non-recyclable `project_id + instance_id` and bind `assignment_id`, role, status, mission, source authority and return route in the *effective control revision*. Source and target instance identifiers are mandatory in the handoff. `ASSIGNED_NOT_STARTED` does not assert chat activation; receiving actor identity and capabilities remain unverified until intake. Changes of chat/rollover preserve instance identity when responsibility continuity is proven.

### SI-03 — Event and projection coupling
Every material Owner decision, permission, instance transition, assignment, QA receipt or publication is represented by an immutable event/evidence pointer, an explicit disposition and a current-state projection. During one *authorized control publication*, update the affected registers, the request/decision ledger, route/index and accountable next action together. A control commit that updates source but omits required projections is `STATE_SYNC_PENDING`, **not** a completed governance operation. Preserve original artifact bytes and historical cut.

### SI-04 — Cross-branch / external operations
Git cannot atomically update two independent refs. Therefore product commit and governance reconciliation use a bounded, verifiable sequence: record `PRODUCT_CHANGE_PENDING_CONTROL` before or at intake as permitted, pin the product commit after publication, then publish control receipt/index under expected HEAD. Until control readback succeeds, `PROJECT_WORK_NOT_CLOSED / STATE_SYNC_PENDING`. Do not claim ACID atomicity across refs.

### SI-05 — Transfer usability as a release gate
An approved transfer is not considered ready merely because a file is published. Publisher MUST provide a **copy-ready dispatch message in the same user-visible return**, containing source and target instance IDs, assignment, control pin, immutable GitHub handoff link, mode, ACK instructions and return route. Verify the destination state **before actual sending**; the receiver rechecks at intake. If no eligible recipient, `HANDOFF_PREPARED_NOT_DISPATCHED`, with cause and next owner. Missing dispatch script → `TRANSFER_PACKAGE_INCOMPLETE`, never silent closeout.

### SI-06 — Lifecycle and accountable pending work
Keep a durable, versioned list of active/assigned/blocked/closed logical instances with `last_confirmed_event`, `current_assignment`, `pending_action`, `next_owner`, `evidence_provenance`. Historical chat identities whose original evidence cannot be recovered use `UNKNOWN`; do not infer "active" from a prior report or number. Do not require registering unrelated personal conversations that never act under Project Control.

### SI-07 — Completion assertion
A coordinator MUST NOT state `CLOSED`, `REGISTERED`, `QA_DISPATCHED`, `ACTIVE`, `QA_PASS`, or `OWNER_ACCEPTED` unless the corresponding event, actor, exact revision, authority and readback are verifiable. A known incomplete event must remain `OPEN`, `BLOCKED`, `PENDING` or `INCONCLUSIVE`, with a next owner.

### SI-08 — Machine-verifiable control guard
Each project with a supported CI/validation adapter SHOULD enforce a control-state contract on every governed write or PR: require an accountable instance+assignment, registered grant, classified artifact, state delta/receipts, current route/index update or explicit `STATE_SYNC_PENDING`; reject missing target IDs, stale previous-control cuts, illegal transitions and unindexed reports. Protect refs by required CI check where permissions/plan allow. A Markdown-only rule is **not** a technical guarantee. If required-check enforcement unavailable, explicitly state `POLICY_ONLY / NOT TECHNICALLY ENFORCED`.

### SI-09 — Drift reconciliation
Every coordinator recovery, transfer dispatch, completed publication and scheduled audit MUST compare live control HEAD against actual latest registrations, decisions, report refs and pending assignments. Emit actionable drift report with open/closed statuses; only Owner-qualified decisions alter reserved scope. Unknown chat count is not evidence of zero active chats.

### SI-10 — No blanket write authority
The single source-of-truth design **does not unify privileges**. An agent can have broad read access to permitted public control state and narrow write access for an exact function. A role cannot self-approve its work, forge QA, mutate frozen history, integrate or release unless authorized under independently auditable gates. New control requirements use prospective versioning and adoption; never silently retrofit historical verdicts.

## 3. Minimum machine-readable contract (adapter-neutral semantics)

Required per material transition, equivalent format permitted:

```text
project_id
control_revision_before
event_id / event_kind / event_source / source_grade
source_instance_id / target_instance_id_or_NA
assignment_id_or_NA / role_id / actor_binding_grade
decision_id_or_NA / grant_id_or_NA / authority_scope / limits
artifact_ref_or_NA / artifact_sha_or_NA / product_revision_or_NA
state_before / state_after / reason / affected_registers
destination_route / next_owner / action_status
control_commit_after / readback_status / reviewer_or_return_route
```

Self-referential commit IDs belong to external readback receipts after publication, not inside the commit being identified. A schema adapter may use GitHub Markdown+JSON, SQL or equivalent; metadata-only evidence cannot establish original Owner chat attribution.

## 4. Required adversarial acceptance cases (design test plan, **NOT EXECUTED**)

| Test | Condition | Mandatory result |
|---|---|---|
| SI-T01 | QA handoff lacks target `instance_id` | REJECT / TRANSFER_PACKAGE_INCOMPLETE |
| SI-T02 | Target ID exists but `CLOSED` | TRANSFER_BLOCKED / NO SEND |
| SI-T03 | First reviewer seat `ASSIGNED_NOT_STARTED`, authorized and pin verified | Allow first intake, not ACTIVE before ACK |
| SI-T04 | External reviewer ACK references another `instance_id` | STOP / CONFLICT |
| SI-T05 | New control report published but ledgers and state not reconciled | STATE_SYNC_PENDING / NO CLOSE |
| SI-T06 | Product ref advanced but control receipt absent | PRODUCT_CHANGE_PENDING_CONTROL / NO CLOSE |
| SI-T07 | Two concurrent coordinator publishers use old HEAD | Guard conflict → STOP, no force/overwrite |
| SI-T08 | Registry says PCM-001, later authorized succession to PCM-002 | Resolve effective successor, preserve historical cut |
| SI-T09 | One QA file exists but exact candidate/competence/aggregate absent | REPORT_LOCATED only, not QA_PASS |
| SI-T10 | Recurrence of new chat no registration | NO OPERATIONAL DISPATCH; register assignment first |
| SI-T11 | GitHub 404 on source | Record locator/access blocker; don't substitute ZIP as routine |
| SI-T12 | Transcribed Owner grant without primary original | SECONDARY_ATTRIBUTED, not cryptographically authenticated |
| SI-T13 | No CI enforcement / only Markdown controls | POLICY_ONLY / NOT GUARANTEED; no claim of prevention |
| SI-T14 | Multiple adoption projects | Each project's local control revision remains independent; no master-side automatic update |
| SI-T15 | Handoff file published, reply lacks ready-to-copy instruction | TRANSFER_PACKAGE_INCOMPLETE until delivered to Owner |

## 5. Migration and implementation sequence (future gates)

1. **Local control repair:** existing PCM-002 registry/ledger reconciliation at `meta@914ccab362088f561d662196c71dea5217bbf824` proves data repair, not permanent prevention.
2. **Prospective policy:** authorizes documentary coordinator procedures only after Owner confirms local scope; cannot change v1.0 frozen bytes or adopted external protocols.
3. **Enforcement MVP:** implement a testable validator for control-tree changes on `dev/portable`, include fixtures for SI-T01..15, require it on `meta/project-control` PR/branch rules with actual permission and CI capability. Requires distinct implementation/security/branch-rule authorization and technical QA before representing guarantees.
4. **Portable successor:** integrate SI-01..10 into a new explicit successor revision **after** design review and Owner version/adoption decision; avoid mutating R8 during its pending IQA-008.
5. **Other projects:** optional explicit adoption with pinned revision, registry migration and rollback. The Project Control Master cannot silently rewrite YU3DOH, MO-SHI or other control planes.

**Design outcome sought:** separate authority and execution safely while keeping control state shared, indexed, recoverable and update-verifiable. The current state is **DESIGN PROPOSAL / NOT AUTOMATED / NO RELEASE**.
