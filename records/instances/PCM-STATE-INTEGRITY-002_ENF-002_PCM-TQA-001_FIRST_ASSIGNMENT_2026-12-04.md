# PCM-STATE-INTEGRITY-002 / ENF-002 — Independent technical QA logical instance

**Cut:** 2026-12-04. **Namespace:** `project_id=PROJECT_CONTROL_MASTER`.
**Identity:** `instance_id=PCM-TQA-001`, `role_id=INDEPENDENT_TECHNICAL_QA`.
**Authority:** Owner ENF-002 bounded registration + ENF-001 technical QA assignment preparation; exact source transcribed in `decisions/PCM-STATE-INTEGRITY-002_ENF-002_OWNER_GRANT_TRANSCRIPTION_2026-12-04.md`.
**Initial lifecycle state:** `ASSIGNED_NOT_STARTED`, actor unbound; not ACTIVE or DISPATCHED.

## Uniqueness / registration method
- At preflight `meta/project-control@8b792b0d6dde593306a8c7e7f7747941a5433382`, exact `INSTANCE_REGISTRY.md` blob `7422ffad91810ece6e70e1b1cf9ae65a4fbbac30` did **not** contain `PCM-TQA-001`.
- A repository GitHub code search for this literal returned zero results on 2026-12-04. Search index absence alone is insufficient; the direct canonical registry absence is decisive for this cut. Revalidate actual registered key `PROJECT_CONTROL_MASTER + PCM-TQA-001` immediately before handoff.
- No historical reviewer is retroactively labeled PCM-TQA-001.

## Identity/assignment contract
```text
PROJECT_ID=PROJECT_CONTROL_MASTER
INSTANCE_ID=PCM-TQA-001
ROLE_ID=INDEPENDENT_TECHNICAL_QA
ASSIGNMENT_ID=PCM-STATE-INTEGRITY-002-ENF-001-IQA-001
SOURCE_INSTANCE_ID=PCM-002
TARGET_STATUS=ASSIGNED_NOT_STARTED
ACTOR_BINDING=NOT_VERIFIED
CONVERSATION_LOCATOR=NOT_YET_PROVIDED
INDEPENDENCE_HUMAN_OR_TECHNICAL=NOT_VERIFIED
CAPABILITIES=GITHUB_READ_AND_LOCAL_SAFE_TESTS_TO_BE_VERIFIED_AT_INTAKE
AUTHORIZED_MODE=STRICT_READ_ONLY / INDEPENDENT_TECHNICAL_QA / REPORT_ONLY
CANDIDATE_COMMIT=31c78939da93fc512880cf332e15ed9b0917e733
RECEIPT_COMMIT=a4db7829ad4851bf43752643ac6042f3b0fc25b3
CI_RUN_ID=47313745092
NEXT_OWNER=OWNER_TO_DISPATCH_THEN_PCM-002_TO_RECONCILE_RETURN
```

**Mission:** independent technical review of ENF-001 code/schema/tests/CI-template, negative-case adequacy, threat and failure-mode analysis; no product/control writes or credentials. Its result is a QA report, not Owner acceptance, integration authorization or compliance guarantee.

**First-intake/ACK boundary:** Owner conveys the pinned handoff to **one** actual evaluator conversation; recipient independently reads current registration, returns identity/assignment/control pin, verified candidate/authority, actor-binding capability and conflicts. If the recipient cannot reasonably bind to this logical identity or the current register is incompatible, STOP / TRANSFER_BLOCKED. No ACK or activity is assumed from publication. Do not reuse this logical key for an independent concurrent session.

**Handoff:** `handoffs/PCM-STATE-INTEGRITY-002_ENF-001_IQA-001_PCM-TQA-001_READ_ONLY_2026-12-04.md`; its containing commit fixes the authoritative control revision. Resume/succession must preserve evidence and follow a separate competent transition.
