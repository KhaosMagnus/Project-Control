# Project Control Bootstrap v2.0.0 — start here

Use this versioned candidate to prepare an authorized change to project governance. Read the [normative protocol](protocol/GENERIC_PROJECT_CONTROL_PROTOCOL.md) completely. This guide and the templates operationalize that one protocol. Read the [inventory](PACKAGE_METADATA.md), [versioning policy](VERSIONING_POLICY.md) and the route guidance below before proposing use.

## 1. Verify intake

Obtain the files at an exact pinned revision on GitHub, from its native source snapshot or from an equivalent local folder. Compare the [closed inventory and integrity evidence](PACKAGE_METADATA.md#verify-the-file-set) with the received files. Record available provenance and any trust or evidence gap. The whole tree pin includes README and the manifest. The manifest verifies its 15 inputs. Continue offline reading and draft preparation with the received files if the origin or historical links are unavailable.

Identify the receiving project, purpose, Owner or competent decision maker, available access and capabilities. Inspect applicable instructions, actual stores and current governance, authoritative state and live refs, active work and frozen records before classifying. Distinguish observed facts from unknowns. An unverified or inaccessible store does not establish that the project has no governance.

When work is assigned by transfer, **verify intake** by reading the governing revision, live refs or equivalent current state, real authority, scope and exact originals. Then **record the correlated ACK** before the first material action under that assignment. **Perform the authorized material action** only after both steps. Missing verification or ACK blocks the affected effect. Evidence retrieval and safe diagnostic reads may continue under protocol §7.

## 2. Choose the entry route

### A INITIALIZE

Use this route for a confirmed new project. Clarify its goals, requirements, constraints, proposed infrastructure, roles and accountable Owner. Prepare a governance proposal with intended stores, scope, mandatory settings and effective-revision rule. Record any unestablished product baseline truthfully. Obtain or verify the Owner's authority for the exact setup and initialize only the granted governance. Creation of a store, branch or product is a separate effect that requires scope covering it.

### B ADOPT

Use this route for an existing project without an adopted Project Control pin. Diagnose its goals, actual state, roles, requests, decisions, working methods and pain points. Inspect the product only to the extent needed to evaluate a governance dependency or material uncertainty. Assess expected value, cost, risks and fit. Recommend full adoption, limited adoption or no adoption. Describe the mapping to current records and the cutover and recovery path while preserving functioning processes.

A limited adoption states the components and effects in scope, excluded controls, compatible existing practices and the authority for them. Apply mandatory invariants to adopted operations and record limited use without claiming full conformity. If the competent authority decides against adoption, record the decision and rationale through the authorized diagnostic return route. Preserve the existing process and refs. Use the outcome and applicable fields in §7.

### C MIGRATE

Use this route for a project with a verified adopted Project Control pin. Read the [migration guide](MIGRATION.md). Establish the actual adopted revision and digest, live state, active assignments, frozen records and pending or UNKNOWN effects. Compare the old and new pins, map active work and history, and prepare compatibility, cutover and recovery checks. Preserve prior records and the original transfer bytes. Use read-only recovery or separately authorized reconciliation if the exact adopted pin already matches the proposed pin. Preserve the original adoption checkpoint and record the current observation separately. See §7. An unresolved effect stays UNKNOWN and blocks dependent effects until verified.

### When the route or a material decision is unclear

Use safe discovery and evidence retrieval. Record what is unknown or contradictory, which effects it blocks and the competent decision maker. Ask only the questions that could change the objective, architecture, scope, dependencies, use or acceptance. Proceed with the authorized portions once their conditions are verified. Keep affected writes on hold while a material dependency is unresolved.

All routes use the same protocol and [return rules](#7-completion-and-return-gate). The [publication gate](#6-publish-the-authorized-control-revision) applies when work includes an authorized control write. Verify whether an existing grant covers the actual actor, operation, scope, target and conditions. Reuse a sufficient current grant and its evidence. Seek authority or clarification only for a material gap. Prepare proposals without assuming permission to deploy governance or do product work.

## 3. Configure identity, authority and storage

For the approved scope, create or map the applicable records. Complete copies of the templates in an authorized durable control location; keep these distributed templates unchanged. Physical names are configurable. Use `adapters/GITHUB_DEFAULT.md` if Git/GitHub is selected, or record equivalent immutable revision, integrity, history, access, conditional-write and recovery semantics for another adapter.

Set project ID, Owner identity and authenticated decision reference, bootstrap permission and allowed writes, delegations and reserved rights, control coordinator/instance, control/product stores, paths and protected refs. Define who may publish control. Explicitly authorize any new control branch/store. Preserve pre-existing control history. Receiving a package is not authorization to create infrastructure or move refs.

## 4. Establish or map the control records

- `PROJECT_STATE.md`: discovered facts with inspection time and sources; adapter policy; adoption decision; product baseline as an exact revision or `NOT ESTABLISHED` / justified `N/A`; integration target or `N/A`; validated candidate or `N/A`; truthful run history, including `NONE` when applicable.
- `ROLE_REGISTRY.md`: assign all decision responsibilities, permissions and blocker routes. One human may hold multiple roles only by explicit declaration. Distinct decisions remain mandatory; role names create no self-approval authority. Record designated external authorization under protocol §4 where implementer/acceptance/integration roles overlap. Unassigned downstream roles block their dependent work; they do not imply approval.
- `INSTANCE_REGISTRY.md`: record the accountable bootstrap/control assignment, predecessor if any, exact input revisions, unfinished work and recovery path. An assignment is not a fabricated product RUN.
- `REQUEST_LEDGER.md`: record the actual bootstrap/adoption request and every acknowledged requirement, decision authority, disposition and next route. Empty product backlog is valid. Deferred requests remain unresolved with revisit conditions.

Use `AUTHORIZATION_REQUEST.md` to capture a pending decision. Record the approved scope and decision, any applicable protocol reference or adopted pin and digest, and the effective-revision rule for work that will be published. Use the distinctions in §7. Declare freeze/supersession, evidence, QA, integration, concurrency, contradiction and recovery policies in the state template by reference to the protocol and local choices. Preserve the protocol unchanged, once, at a recorded durable path.

## 5. Fill policy choices; do not guess

Configure an artifact exchange location or an approved equivalent. Record publisher, scope, classification, retention, retrieval and conditional add-only deposit with verified readback. Route material via the single `TRANSFER_ENVELOPE.md` for assignments, replies and feedback. The authority to decide remains in the control store.

Declare evidence classes, provenance, runtime/environment and capture time, location, integrity mechanism, retention horizon, expiry handling and durable archive policy/custodian where required. No universal retention duration exists. Synthetic or boundary-controlled evidence needs explicit boundaries/omissions and independent QA's sufficiency decision against frozen criteria; never label it real E2E. Environment readiness is separate from acceptance. Authoring and execution may use different substrates if exact candidate/harness/evidence custody is proved; no executor is mandatory.

Configure QA and integration authority separately. Development readiness is not QA PASS; QA PASS is not integration permission. Prefer fast-forward plus expected-head conditional updates. Alternate methods require approved equivalence, additional-delta, resulting-identity and revalidation policy before use. No implicit emergency bypass exists: a separate policy must name actor, activation, scope, risk, rollback, incident record and post-event reconciliation; absent that policy, STOP.

Material contradiction: STOP affected work, record exact conflicting sources, observed facts and unexecuted actions in the ledger, and return to control/competent authority. Use the five blocker classes in the role template and protocol §10. A blocker never automatically creates another RUN/instance, more scope or implementation authority. Transfer envelopes route intake; they never silently amend frozen contracts.

### Equivalent checks when a tool is unavailable

The [transfer template](templates/TRANSFER_ENVELOPE.md) provides the single field contract; protocol §7 supplies the authority, correlation and order checks. Use the optional checker when available, or inspect the original envelope and document equivalent structural checks:

- Compare the exact required field sets and value types in the envelope, actor objects and artifact objects. Reject missing, unknown or duplicate JSON keys. Check the allowed kinds in §7, the nonblank text fields, and the identifiers. IDs are 1–128 ASCII letters, digits, dots, underscores or hyphens and start with a letter or digit.
- Check `reply_to`: null or a valid distinct ID, and required for ACK and REPORT. Verify source and target each identify project, instance and role. Check each artifact has a nonblank locator and revision, a 64-character lowercase hexadecimal SHA-256 and a nonnegative integer byte count. The required classification value is exactly one of the case-sensitive strings `PUBLIC_CLEARED` or `RESTRICTED`. Reject values such as `restricted` and `INTERNAL`, missing values and nonstring values. Reject duplicate locator/revision pairs.
- Record a successful structural check as `STRUCTURE_VALID_ONLY`. Independently verify actual revisions, digests and originals, actor authority, the direct reply or causal link and the sequence of verified intake, ACK and requested effect. A structurally valid `RESTRICTED` entry still requires authorized private custody and a safe locator. Publish restricted material only through that private route. Verify custody and publication authority separately from the classification string.

For any unavailable tool, record the alternative check, evidence, result and limitations. If no equivalent can satisfy a mandatory check, stop the affected effect and record why. Continue safe diagnosis or recover the missing evidence.

## 6. Publish the authorized control revision

Apply this gate only to an actual authorized control write. A diagnostic return or read-only recovery can be recorded through an authorized destination under §7. Preserve the receiving project's records and refs when the outcome involves no control write.

For an actual write, verify the governing decision and scope, completeness of required settings, evidence and applicable ACK. Confirm access and the live expected control head or verified absence immediately before publication. At adoption or migration cutover preserve existing records and follow the authorized recovery route. Version only authorized records and publish conditionally against the expected state. If it moved, refetch and inspect intervening changes. Preserve compatible work and proceed only within the existing authorization. STOP on semantic conflict. Verify resulting bytes and revision, history, mapped records and protected refs after publication.

When the write actually establishes or changes adopted governance, the adoption checkpoint is the immutable revision containing that effective adoption. During preparation state this rule instead of embedding a future SHA. Resolve the checkpoint by readback. A scope-only checkpoint identifies the limited effects actually recorded. At the same adopted pin, keep the original adoption checkpoint through recovery and reconciliation. Any later publication of reconciliation or a return gets its own revision and does not replace that checkpoint. Record the observed current head separately from the publication revision and checkpoint.

## 7. Completion and return gate

Record **entry route**, **outcome**, and **authority and effects** separately. Use the [bootstrap return](templates/BOOTSTRAP_RETURN.md) and this applicability table. Pin all identities that apply. Use `N/A` with a reason when a field does not apply. Record verified absence as `NOT ESTABLISHED`, and inaccessible or unverified state as `UNKNOWN` with evidence and its impact. A missing observation does not prove absence.

| Situation | Outcome | Protocol pin and checkpoint | Control head and publication |
|---|---|---|---|
| A initialization, full B adoption, or effective C migration to a different pin | `PROJECT CONTROL BOOTSTRAP COMPLETE` | Record actual competent adoption decision, exact adopted pin and digest, and effective adoption checkpoint. Keep the predecessor pin and history for migration. | Record observed head, expected state, authorized publication and exact resulting revision. |
| B limited adoption | `LIMITED ADOPTION COMPLETE` | Record approved scope, exclusions, compatibility and mandatory invariants for used operations. Record the reference pin and digest separately. Use adopted pin and adoption checkpoint `N/A` with reason if no formal adoption exists. Identify a scope-specific checkpoint only if it exists. | Record observed head and any separately authorized scope publication. Preserve existing records. |
| B competent decision of no adoption | `NO ADOPTION` | Record decision and rationale and the reference pin if evaluated. Use adopted pin and adoption checkpoint `N/A` with reason for the project without adoption. | Record verified existing state or its observed limit. Preserve processes and refs. Use an authorized diagnostic return destination without creating a control branch or commit for this outcome. |
| C same-pin read-only recovery | `RECOVERY COMPLETE` | Retain the adopted pin, digest and original adoption checkpoint. Preserve unresolved UNKNOWN effects and their dependent blocks. | Record current observed head separately. Publication revision is `N/A` because recovery was read-only. |
| C same-pin authorized reconciliation publication | `RECONCILIATION COMPLETE` | Retain the adopted pin, digest and original adoption checkpoint. Preserve unresolved UNKNOWN effects and their dependent blocks. | Record expected state, new publication revision and observed current head separately. Apply §6 to the authorized reconciliation. |
| Decision or work still proposed | `PROPOSED` | Record the reference pin if evaluated and any verified prior adopted identities. A proposal creates no adoption or checkpoint. | Record observed state and pending decision. Record no resulting revision for unexecuted work. |
| Required authority, ACK, verification, settings or dependency missing for an affected effect | `BOOTSTRAP BLOCKED` | Preserve any verified prior adopted identities. Record blocker, owner and dependency. A missing or unresolved decision does not constitute no adoption. | Record observed state and effects blocked. For an unresolved write, retain UNKNOWN until verified. |

Before declaring any completed governance scope, verify applicable mandatory settings and evidence. For full bootstrap this includes project identity and authenticated authority, reachable durable control, exact revision and adopted identities, configured adapter and conditional writes, state/request/role/instance records, contradiction and blocker routes, evidence and retention, freeze and supersession, separate QA and integration responsibilities, actual product baseline or verified absence, protected refs, recovery and next route. A missing mandatory item for the claimed scope blocks completion. Preserve and disclose other unresolved work with its disposition.

Record the return through the existing authorized destination, including when no new governance publication applies. Use the [transfer envelope](templates/TRANSFER_ENVELOPE.md) and protocol §7. REPORT is a direct reply to the original sender in the same assignment. Use EVIDENCE for a standalone original; verify provenance, correlation and any required ACK and publication authority separately. A return records its actual outcome and scope. Product implementation, QA, integration, release or full conformity each require their own applicable decision or evidence. Mark the next route `PROPOSED` unless separately authorized.
