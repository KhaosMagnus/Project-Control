## CURRENT GOVERNANCE ENTRYPOINT — 2026-12-04

**Start here:** [PCM-CONTROL_CURRENT_STATE.md](routes/PCM-CONTROL_CURRENT_STATE.md) and [CURRENT PROJECT STATE](PROJECT_STATE.md).

**Current coordinator:** PCM-002 (bounded documentary successor to PCM-001). [INSTANCE_REGISTRY](INSTANCE_REGISTRY.md) contains the persistent identity and IQA-008 target `PCM-IDQA-001` in `ASSIGNED_NOT_STARTED` state; **no reviewer chat/ACK or QA verdict has been observed**.

**Current audit:** [governance reconciliation](audits/PCM-CONTROL-TRUTH-001_GOVERNANCE_RECONCILIATION_AUDIT_2026-12-04.md), [24-gap register](inventory/PCM-CONTROL-TRUTH-001_GAP_REGISTER_2026-12-04.md). This branch governs the master project; the portable design remains on `dev/portable`; no changes to `main`, frozen v1.0 or other adopters follow from this update.

**Provenance:** these records are coordinator transcriptions of Owner instructions where original chat turns are not externally authenticated. Inspect the actual containing commit and live refs.

---

### Historical README (preserved as previously published at 2026-11-22 genesis)

# Project Control Master — Local Governance

This branch is reserved for the documentary governance of Project Control Master.

Status: PROVISIONAL — NO EXECUTABLE AUTHORITY.
No new authority, release, or adoption is activated by this genesis.
This branch holds documentary governance only; product files and tests belong on `main`.
Do not merge `meta/project-control` into `main` or vice versa.


## Control-state reliability — PCM-STATE-INTEGRITY-002

- [Owner-directed local reliability policy](policies/PCM-STATE-INTEGRITY-002_LOCAL_CONTROL_RELIABILITY_POLICY_2026-12-04.md)
- [Chat and logical-instance census](audits/PCM-STATE-INTEGRITY-002_ISOLATION_AND_CHAT_CENSUS_2026-12-04.md)
- [Effective current control-state route](routes/PCM-CONTROL_CURRENT_STATE.md)

A registered logical reviewer does not prove an active chat. Control-state sync is now a required coordinator procedure; **technical CI/ruleset enforcement remains pending**, and the portable successor change proposal is not yet accepted.


## Continuity / source-of-truth entrypoint — 2026-12-05

For current recoverable Project Control Master governance, start at [live control route](routes/PCM-CONTROL_CURRENT_STATE.md), [PCM-002 presaturation checkpoint](operations/PCM-002_PRESATURATION_RECOVERY_CHECKPOINT_2026-12-05.md), [loss-risk audit](audits/PCM-002_CONTEXT_LOSS_RISK_AUDIT_2026-12-05.md) and [24-item evidence gap matrix](inventory/PCM-002_CONTEXT_LOSS_GAP_MATRIX_2026-12-05.md).

PCM-002 is the accountable coordinator. PCM-003 is a standby **NOT ACTIVE**. PCM-TQA-001 ACK was forwarded by Owner with actor NOT_VERIFIED; corrected intake R2 permits qualified read-only QA only after source/role/conflict preflight. Original R8 IQA-008 reviewer report is now archived exactly but is **not** Owner product acceptance. Machine-enforced control integrity remains absent from the meta ruleset.

Use latest verified branch HEAD, not the historical commit pins in dated snapshots. This public index does not assert that the original PCM-002 conversation is exhaustively archived.

