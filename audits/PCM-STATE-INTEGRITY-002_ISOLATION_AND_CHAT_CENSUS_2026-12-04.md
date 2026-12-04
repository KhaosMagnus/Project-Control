# PCM-STATE-INTEGRITY-002 — Isolation failure mode and chat identity census

**Cut:** 2026-12-04. **Audit author:** PCM-002, coordinator/self-audit, NOT independent QA. **Primary observed Git sources:** `INSTANCE_REGISTRY.md` at `meta@914ccab362088f561d662196c71dea5217bbf824`, `inventory/PCM-CONTROL-TRUTH-001_GAP_REGISTER_2026-12-04.md`, `reviews/vnext` IQA-001..007 and `reviews/centralization` two external review reports, `ROLE_REGISTRY` and local protocol v1.0.

## Distinguish units from chats

| Class | Verified quantity / meaning |
|---|---|
| Current accountable control instance | **1 logical:** `PCM-002`, `ACTIVE_BOUNDED_DOCUMENTARY`; underlying ChatGPT session exists in originating conversation but no independently portable session locator is recorded |
| Historical predecessor | **1 logical:** `PCM-001`, inactive predecessor (historical context; no current live-chat claim) |
| Registered future reviewer seat | **1 logical:** `PCM-IDQA-001`, `ASSIGNED_NOT_STARTED`, no bound chat/actor or ACK |
| vNEXT independent review artifacts | **7 reports:** IQA-001..007, with candidate and SHA identities; **not** proof of seven distinct active chats or seven permanent instance IDs |
| External recovery reports | **2 original reports:** ChatGPT and Grok, not proof of currently active chat sessions |
| Other historical master reviews and specialist sessions | Multiple artifacts under `records/g2a`, `records/g2b`, `records/provenance`, `handoffs/`; individual complete chat count and live status **UNKNOWN** |
| Total currently active physical Project Control chats | **NOT AUDITABLE from GitHub alone.** No claim of zero or of a specific complete number |

**Why the apparent isolation failed:** source-control write rules protected Git refs but did not enforce instance lifecycle or synchronized control projections. Separate chats without shared registered state made context recovery manual. The failure is not proof that separation of QA/Owner/integrator authority or protected execution permissions should be abolished. Correct separation is least-privilege write authority plus common authorized read access to the one project control state.

## Access limitations

GitHub cannot enumerate all ChatGPT/Grok sessions or their current activity. The `INSTANCE_REGISTRY` was historically incomplete; seven QA reports cannot authenticate unique chat identities. Reconcile historic candidate/review/source bytes where retrievable, but do not invent persons, conversations or grants retrospectively. Do not export private chats or regulated evidence into the public repo without classification and Owner authority.

## Prospective discovery procedure

1. For each future Project Control chat entering a work assignment, require `project_id`, registered `instance_id` (or intake request to create it), `assignment_id`, role, authority and last control SHA before material action.
2. If a historic chat returns, match by original task, report SHA, predecessor and actor evidence; mark `HISTORICAL_UNBOUND` until identity can be proven. Do not backdate a new instance as if registered since its first message.
3. Use `source_kind=ORIGINAL / DIRECT_GIT / SUMMARY_ONLY / INACCESSIBLE` per evidence; no unsupported count.
4. On a valid intake, update current registry with effective actor binding/ACK under appropriate control-write grant; a mere status field on a sent prompt does not prove the chat exists.
5. Return a scoped gap per missing assignment rather than creating a giant ZIP or blanket permission.

**Governance action:** cross-project standard proposal `PCM-STATE-INTEGRITY-002` resides on `dev/portable`; local operating policy on `meta/project-control`. No live session discovery, permissions change or executable CI validation has been carried out by these documents.
