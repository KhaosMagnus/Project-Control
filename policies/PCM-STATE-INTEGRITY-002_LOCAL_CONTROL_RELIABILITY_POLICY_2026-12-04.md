# PCM-STATE-INTEGRITY-002 — Local control-state integrity and dispatch reliability

**Project:** PROJECT_CONTROL_MASTER. **Status:** OWNER-DIRECTED LOCAL OPERATING POLICY / DOCUMENTARY ENFORCEMENT BY PCM-002 / AUTOMATED GATE NOT YET IMPLEMENTED. **Date:** 2026-12-04.
**Scope:** only `KhaosMagnus/Project-Control`, `meta/project-control` governance and its authorized coordinator activities. This is **not** a newly published/adopted portable protocol or unbounded GitHub grant. Original Owner statement is in the originating chat and is only SECONDARY_ATTRIBUTED to readers of this document.

**Precedence:** frozen v1.0 blob `1ac3689c1e811d1594291afee6b2c1c6efd093d0` remains intact; R5 Owner-accepted design and R8 candidate under IQA-008 are unchanged. New portable change proposal pinned at `dev/portable@91f6171d7c9d9c0eb9d9ab9e45c695c5eead7968:planning/reliability/PCM-STATE-INTEGRITY-002_PORTABLE_SUCCESSOR_CHANGE_PROPOSAL_2026-12-04.md`, Git blob `8a287d6610b5bb4c97dab06d15fa6a489a572f3e`. That proposal is **not** adopted by any other project.

## Rule PCM-LC-01: project-local single governance truth

For this master project the live governed control store is `refs/heads/meta/project-control`, at its *observed exact HEAD*, with event evidence and a current projection. `main` and `dev/portable` identify product standard and development artifacts; they are not substitutes for the control register. Every adopting project has its **own** locally designated control store and pinned protocol version. The master cannot silently control another repo/adopter.

Authority remains segmented: Owner grants; coordinator maintains and routes; author prepares; QA independently judges; integrator carries out separately authorized integration. All **authorized** participants should be able to retrieve the same control-state snapshot; access to permissible knowledge is not the same as permission to mutate it.

## Rule PCM-LC-02: instance before operational handoff

A material Project Control task requires `project_id + instance_id`, `assignment_id`, designated role, current lifecycle, authority refs and return route before operational dispatch. Reuse the instance for compatible continuity; do not manufacture IDs for historic unknown conversations. A different chat/model/account does not automatically establish an independent instance. Assigning a new logical seat does not create an actual chat, token, independent human or active actor.

For pending IQA-008: `SOURCE_INSTANCE=PCM-002`, `TARGET_INSTANCE=PCM-IDQA-001`, `ASSIGNMENT=PCM-P1-VNEXT-DES-008-IQA-008`; recipient remains `ASSIGNED_NOT_STARTED` until eligible actual intake and ACK are demonstrated. Live registry must be reverified before sending.

## Rule PCM-LC-03: closeout must reconcile the state

For every material Owner act, QA result, instance change, report or authorized publication, a control operation includes **both** evidence (or an immutable exact link) **and** the relevant updates to `PROJECT_STATE`, `INSTANCE_REGISTRY`, `ROLE_REGISTRY`, `REQUEST_LEDGER`, `DECISION_REGISTER`, `ARTIFACT_INDEX`, recovery route and accountable pending work, *as applicable*. Use one conditionally published control-tree commit when possible. Do not mutate frozen report bytes. Verify actual parent, tree, protected refs, expected HEAD and readback. A source commit without necessary projections is `STATE_SYNC_PENDING`, **not** `CLOSED`.

Changes involving product and control branches are **not atomic across Git refs**. Require source pin/readback and a separate control receipt; until both are reconciled, report `PRODUCT_CHANGE_PENDING_CONTROL` and keep the governance closeout open.

## Rule PCM-LC-04: ready-to-copy Owner dispatch is a required deliverable

For each permitted external handoff, the coordinator returns **in the same user-visible response** a copy-ready message (not just a GitHub URL or a report of publication), containing: source/target instance, assignment, control revision, immutable GitHub instruction link, scope, reviewer ACK/independence requirements, exact return route and prohibitions. This is the missing human-interface part observed at IQA-008. If not yet deliverable, the response explicitly says `TRANSFER_PACKAGE_INCOMPLETE` and gives the next action; do not call it a complete handoff.

For the current IQA-008 use the existing corrected handoff `handoffs/PCM-P1-VNEXT-DES-008_IQA-008_IDENTITY_CORRECTED_R1_2026-12-04.md` at `meta@914ccab362088f561d662196c71dea5217bbf824`; the recipient first returns/records identity and checks. This local procedure does not grant the reviewer write access.

## Rule PCM-LC-05: no silent stop and no false closure

On completing a bounded authorized operation, the coordinator must identify the **next authorized preparatory action**, execute it within scope, and isolate any remaining reserved action as a concrete Owner decision or external dependency. Closed publication is not project completion; a pending external QA cannot be called completed merely by publishing instructions. Never promise background work without an actual scheduled automation.

## Rule PCM-LC-06: transparency and drift checks

At the start of a new substantial coordinator task and at every dispatch/closeout, read actual GitHub HEAD, reconcile current registry status and source evidence, and record any mismatch. Return `STATE_SYNC_PENDING` with owner and evidence if persistence is outside available authority.

Distinguish **known current logical instance**, **preallocated not-started seat**, **historical predecessor**, **historical QA reports/assignments** and **verified current physical chat**. Do not supply a number of active external chats unless a real account/session inventory establishes it. The registry counts do not imply actual platform sessions.

## Enforcement truth — NO AUTOMATED GUARANTEE YET

Observed active ruleset `R-META` has deletion, non-fast-forward and linear-history rules. It does **not** currently require a control-integrity CI status check. No executable validator or required check was established by this documentary change.

**Therefore this policy is immediately binding for PCM-002's stated documentary procedure, but prevention is only procedure-enforced, not platform-enforced.** Technical guarantee requires: owner-approved code/test implementation in `dev/portable`, machine-readable event schema, tests for instance/handoff/ledger deltas, an installed CI check, branch ruleset required-check configuration with effective privileges, negative tests proving direct bypass is rejected and independent QA. Do not claim it exists before that evidence.

**Next accountable action:** prepare a bounded engineering authorization for the integrity validator and required-check integration. Keep IQA-008 review separate and in read-only mode. Product implementation/release remains Owner-controlled.


---

## ENF-001 TQA first-intake interpretation correction / 2026-12-05

**Additive prospective clarification:** the logical instance identifier `PCM-TQA-001` belongs to the registered **assignment seat**, not to a verifiable human/platform actor. Receipt `ACK_REPORTED_OWNER_FORWARDED` and actor evidentiary grade `NOT_VERIFIED` may coexist; the latter does **not** automatically prevent a qualified **read-only functional evaluation** if role, assignment, owner-routed handoff, source SHA and no concurrent binding match, and if the reviewer discloses known participation/conflicts and uncertainty. Do not assert `ACTIVE_VERIFIED_ACTOR` or `INDEPENDENCE_PROVEN` in that case. Any actual mismatch, known authorship conflict, revoked authority or unsafe request still requires STOP.

**Authoritative operative R2:** `handoffs/PCM-STATE-INTEGRITY-002_ENF-001_IQA-001_PCM-TQA-001_INTAKE_CORRECTION_R2_2026-12-05.md`. The original contradictory handoff remains unchanged and historically pinned; R2 only corrects the intake condition, not the technical QA scope/grants.

**Continuity operationalization:** after each Owner grant, independent QA return, ACK, product/control publication or high-impact decision, reconcile event evidence, actor/instance/assignment distinctions, state, decision/ledger/index, pending next owner and recoverable route before asserting closed. For chat limits, record a checkpoint **without relying on unavailable remaining-token estimates**. A standby instance may be preallocated `RESERVED_NOT_ACTIVE`, but cannot self-activate or inherit permissions merely because the previous conversation is saturated. A ready-to-copy Owner message must be delivered whenever an actual transfer is requested.

**Enforcement grade:** policy-only as of this cut. No automated required meta status check, actor authentication or cross-chat event ingestion has been proven.
