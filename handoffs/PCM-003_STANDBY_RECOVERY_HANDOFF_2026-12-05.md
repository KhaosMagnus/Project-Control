# PCM-003 — Standby recovery handoff (Owner-routed, NOT YET ACTIVATED)

**PROJECT_ID=PROJECT_CONTROL_MASTER**
**SOURCE_INSTANCE_ID=PCM-002**
**PROPOSED_TARGET_INSTANCE_ID=PCM-003**
**TARGET_ROLE_ID=CONTROL_COORDINATOR**
**TARGET_STATUS=RESERVED_NOT_ACTIVE**
**MODE=RECOVERY_PREFLIGHT_READ_ONLY / OWNER_DECISION_GATE**
**NEXT_RETURN=Owner / project control chat**

## Trigger and authority
Use only if the Owner explicitly opens a new conversation, designates it PCM-003, and requests continuity from PCM-002. **No automatic authority:** a stand-by label does not authorize GitHub writes, releases, QA acceptance, cross-project adoption or modifications to frozen protocol; those require observed competent Owner decisions.

## Mandatory source recovery
1. Directly resolve GitHub HEADs of `KhaosMagnus/Project-Control`: `meta/project-control`, `dev/portable`, `main`. Never assume a stored SHA is live.
2. Read **latest** `meta/project-control:routes/PCM-CONTROL_CURRENT_STATE.md`, `INSTANCE_REGISTRY.md`, `PROJECT_STATE.md`, `REQUEST_LEDGER.md`, `DECISION_REGISTER.md`, `ARTIFACT_INDEX.md` and `ROLE_REGISTRY.md`.
3. Read `operations/PCM-002_PRESATURATION_RECOVERY_CHECKPOINT_2026-12-05.md`, `audits/PCM-002_CONTEXT_LOSS_RISK_AUDIT_2026-12-05.md`, `inventory/PCM-002_CONTEXT_LOSS_GAP_MATRIX_2026-12-05.md`, then the original pinned ENF-001 commits and R8 design/reports referenced there.
4. Verify SHA/blobs and Owner authority source grades. Do not assert that all PCM-002 private chat turns are in GitHub; treat unlocated originals `EVIDENCE_LIMITED` and preserve a list.
5. Assess unfinished tasks, including ENF-001 independent technical QA (PCM-TQA-001), R8 independent DESIGN PASS received but awaiting Owner disposition, remaining CT-09..CT-24 evidence gaps, JSON adapter/migration and required status check. Distinguish technical design from actual deployment.

## Return before any material operation
Provide an identity ACK, source readback table, explicit `STATE_RECOVERED / PARTIAL / INCONCLUSIVE`, conflicts, active vs reserved instances and a prioritized next-work queue. Ask Owner for any *reserved authorization* not contained in the actual control record; no assumption of hidden chat memory.

**User-visible rule:** whenever an operational transfer to another assistant is needed, the coordinator must present a ready-to-copy message with this immutable handoff GitHub URL, not merely publish a file.

**Historical continuity:** PCM-002 retains its role until an actual Owner-directed handover, not merely because of this document; avoid simultaneous implicit activation.
