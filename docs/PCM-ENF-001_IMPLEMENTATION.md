# ENF-001 — Control-integrity validator / implementation and deployment contract

**Project:** Project Control Master / `KhaosMagnus/Project-Control`. **Scope:** `dev/portable` development and tests only. **Owner decision:** `PCM-STATE-INTEGRITY-002 / ENF-001 — GRANTED`, bounded to validator, schema, positive/negative tests, CI preparation and feasibility assessment. **STATUS:** EXPERIMENTAL DEVELOPMENT CANDIDATE / TECHNICAL QA NOT YET INDEPENDENTLY PERFORMED / NO REQUIRED CHECK OR RULESET CHANGE. The frozen v1.0, R5 and R8 designs are unchanged.

## Contents

- `tools/pcm_integrity.py`: Python standard-library validator; uses actual `git show`, `git diff`, and Git ancestry, rather than trusting a summary of changed files.
- `contracts/pcm-integrity-v1.schema.json`: JSON Schema Draft 2020-12 definitions for the transition event and four structured current-state registers. The validator enforces the **limited JSON Schema vocabulary it uses** (`type`, `required`, `properties`, `additionalProperties`, `items`, `minItems`, `uniqueItems`, `minLength`, `enum`, `const`, `pattern`, `$ref`); unsupported schema keywords are rejected.
- `tests/test_pcm_integrity.py`: synthetic, disposable Git repositories exercising fifteen SI-T cases and additional negative cases; no live GitHub changes.
- `.github/workflows/pcm-integrity-dev.yml`: developmental push/PR test workflow on `dev/portable`, using read-only checkout permissions.
- `ci/pcm-meta-required-check-template.yml`: **noninstalled template** for a future check of `meta/project-control`; it intentionally requires an exact independently accepted validator commit pin.

## Runtime contract: structural check only

Given an authorized **before** and proposed **after** full Git commit plus `control/events/<event_id>.json`, run:

```sh
python3 tools/pcm_integrity.py \
  --repo /path/to/repository \
  --base EXACT_40_HEX_CONTROL_BEFORE_COMMIT \
  --head EXACT_40_HEX_PROPOSED_AFTER_COMMIT \
  --event control/events/EXACT_EVENT_ID.json
```

Return codes: `0` with `STRUCTURAL_PASS`, or `1` with `STRUCTURAL_FAIL` and a deterministic error class. The validator checks descendant ancestry, event's expected base revision, actual delta, frozen-path exclusions, complete change-set declaration, all four current registers changed, unique instance/assignment/decision/event identifiers, authorized QA scope as *recorded*, target status at first delivery, actor unbound, matching assignment, copy-ready dispatch file, artifact bytes against SHA-256, ledger/index and route linkage, and selected lifecycle/report/receipt constraints. It blocks `QA_PASS` without an aggregate reference and `PRODUCT_PUBLICATION` declared closed without a control receipt. It does **not** treat `ASSIGNED_NOT_STARTED` as proof of an active chat.

Required structured registers in the **proposed after-commit**:

- `control/state.json`: persistent instances, assignments, decisions and event IDs.
- `control/ledger.json`: event status and next accountable owner.
- `control/index.json`: artifact path, event reference and SHA-256 of exact bytes.
- `control/routes.json`: entrypoint, next owner and last event ID.
- `control/events/<id>.json`: source and target instance, assignment, decision, claimed provenance grade, before revision, artifact hash, changed-path manifest, next action; for QA handoff also a `dispatch_path`.

The snapshot is deliberately small and explicit. Before it can enforce real Project Control operations, a **separately authorized reconciliation** must migrate the existing Markdown current state/role/decision registries to this machine-verifiable format or supply a independently tested faithful adapter. **This repository has NOT migrated `meta/project-control` to these JSON registers.** The validator does not parse the existing Markdown as authoritative JSON.

## Development test invocation

```sh
python3 -m unittest discover -s tests -p 'test_pcm_integrity.py' -v
python3 -m py_compile tools/pcm_integrity.py
```

Tests create isolated local Git repositories in a temporary directory, construct pre/post commits, and exercise source paths and hash checking directly. The fifteen named SI-T tests include identity omission/closed target, first intake, mismatch on ACK, missing ledger, missing product receipt, stale base SHA, predecessor succession, insufficient QA aggregate, unregistered chat target, inaccessible authority classification, false original provenance, absent enforcement guarantee, cross-project isolation and missing copy-ready dispatch. Further cases cover tampering, unique IDs, false activation and frozen-path mutation. These are **simulated transition tests, not live GitHub branch-protection tests**.

## Threat boundaries and nonclaims

1. The validator proves only the structural consistency of the **supplied committed Git trees** and records. A fabricated or forged Owner decision recorded as a file cannot be cryptographically authenticated by a Python schema. `SECONDARY_ATTRIBUTED` is not `PRIMARY_OBSERVED`.
2. The code does not prove reviewer human independence or that an external chat has received the Owner's handoff. That requires observed recipient ACK/binding and independent authority verification.
3. An arbitrary event's `control_receipt_ref` or `qa_aggregate_ref` existing does not prove its semantic competence; independent review remains necessary.
4. A local CLI result does not prove that `meta/project-control` branch rules reject direct writes. Enforcement only becomes real after a protected CI workflow, a **required** status-check rule and verification of bypass restrictions.
5. `expected-head` preconditions and no-force updates are Git operation constraints, not proved by this structural validator. Git refs can move between a local check and a publication. Required-check enforcement and a final write/readback guard remain necessary.
6. Git cannot atomically commit a product ref and a control ref. Use explicit `PRODUCT_CHANGE_PENDING_CONTROL` until separate control receipt and readback.
7. The MVP supports **exactly one event per proposed control commit** and requires four structured register updates per material event. It has no legacy Markdown import, multi-event batching, credential verification or real external API retrieval.
8. Current guard permits only explicitly whitelisted JSON Schema keywords; a future richer schema requires both code and tests.

## GitHub Actions / ruleset feasibility and blocked deployment

At the read-only inspection cut 2026-12-04, public GitHub API showed active `R-META` ruleset ID `27717600`: deletion, non-fast-forward and linear-history restrictions on `refs/heads/meta/project-control`. **No required status-check rule for state coherence is present**. The connector's branch-protection GET returned 403 (`Resource not accessible by integration`), so this coordinator cannot certify ability to change the protection configuration. `main` was untouched.

`pcm-integrity-dev.yml` is prepared on `dev/portable` and may run there if GitHub Actions is enabled; this alone **does not protect `meta/project-control`**. GitHub workflows intended to validate a PR to `meta/project-control` must be installed in an authorized workflow location and the branch ruleset must actually require their exact job check. A workflow file living solely in `dev/portable` cannot be treated as an enforced meta-branch gate.

The prepared template demonstrates the eventual steps: checkout untrusted proposed control data as **data**, execute the validator from an independently accepted immutable tool commit, derive changed event from Git diff, verify actual before/head identities, and return a named status context. Before deployment it must pass independent QA, be pinned to the exact accepted validator SHA, be installed under a separate Owner grant and given an effective required-check rule that cannot be bypassed by direct pushes. The template intentionally uses `REPLACE_WITH_QA_ACCEPTED_DEV_COMMIT_SHA`: it is **not deployable unchanged**. No rule was modified under ENF-001.

## Next gate

A later authorized gate must: independently review source and test fidelity, integrate/migrate the meta control JSON state or proven adapter, check GitHub Actions availability and repository access, stage the workflow on the target control branch, configure exact required check through an Owner/admin action, and run negative integration probes proving malformed PR/direct-write paths are stopped. Only **then** may Project Control claim platform-enforced prevention. Until then: `DESIGN_AND_UNIT_TESTS_ONLY / NOT ENFORCED ON META`.
