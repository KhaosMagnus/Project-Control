# PCM-RETURN-001 — minimum return envelope / R1 draft
Date: 2026-12-05. DRAFT / LOCAL PILOT PROPOSAL / NOT PORTABLE NORM / NO NEW TECHNICAL ENFORCEMENT. Source: Owner concern about return quality and PCM-003 analysis of RECOVERY-004 at e3c2b7dd26c1ce4959952a52770b6432c9513a84. [Receipt and diagnosis](../operations/PCM-003_RECOVERY-004_AND_ENF-001_RETURN_RECEIPT_2026-12-05.md).

Goal: one copy-ready block transported by Owner, sufficient for receiver to identify assignment, retrieve exact originals and decide next action. Do not require full report pasted into coordinator context; do not require reviewer GitHub writes. Keep material content outside chat in original durable artifacts. Scope/authority, conclusions and missing evidence remain explicit. An incomplete envelope is a transport issue, not automatic invalidation of substantive work.

## Minimal envelope (plain text, one copyable block)
PROJECT_ID=
FROM_INSTANCE / ROLE=
TO_INSTANCE=
ASSIGNMENT_ID=
AUTHORITY_REF=
CONTROL_REVISION= (observed / pinned)
CANDIDATE_REF= (if applicable; otherwise N/A)
RESULT= (work-specific verdict, not acceptance)
ARTIFACTS= (each exact filename + retrieval link or durable locator + bytes + SHA-256; Git artifacts exact commit/path/blob; restricted sources use permitted private route)
KEY_FINDINGS= (up to 3–5 material points with impact; reference full report)
LIMITATIONS / NOT_DONE=
WRITES= (none or exact authorized affected refs/commits)
NEXT_ACTION / RESPONSIBLE=
OWNER_DECISION_REQUIRED= (specific decision or NONE)
RETURN_TO= Owner → designated coordinator

No fabricated values: mark UNKNOWN/N/A with reason. Owner should only copy the block; file links and identifiers must be text, not exclusively interface buttons or attachments. If private link is not portable, include name/digest and safe retrieval strategy. Receiver verifies actual live head, assignment and accessible originals, distinguishes transport receipt, integrity verification and substantive disposition, then updates relevant current records. If something is missing, retrieve directly or request just missing item; never rerun completed work solely for formatting.

## Validation proposal
Use next real delegated task as pilot; verify copy/paste preserves fields and locators, new reader finds exact artifacts without asking Owner to restate, next action and authority unambiguous, and no private material is leaked. Compare user interactions and coordinator context overhead against current return. No new standalone auditor or technical enforcement before practical benefit demonstrated. Formal adoption/version changes remain Owner-reserved.
