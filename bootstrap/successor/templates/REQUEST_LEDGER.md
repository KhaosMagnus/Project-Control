# Request and disposition ledger — adopter working template

PROJECT ID: <ID>
LEDGER AUTHORITY: <control coordinator/delegation>
ALLOWED STATES: PROPOSED, ACKNOWLEDGED, IN_SCOPE, IMPLEMENTING, IMPLEMENTED, VALIDATED, INTEGRATED, DEFERRED, REJECTED, SUPERSEDED, BLOCKED (declare any equivalents).

Create one record for each actual acknowledged request, including bootstrap/adoption. No fabricated product requests or run history. Use a record per request rather than dropping details from a wide table:

- REQUEST ID / RECEIVED AT: <unique ID; time>
- SOURCE / AUTHORITY: <request location; authenticated actor/decision reference>
- SCOPE / REQUIREMENTS: <bounded request; frozen contract and revision if present>
- DISPOSITION / DECIDED BY / RECORD: <state; competent authority; immutable decision>
- CONTROL REVISION / PRODUCT REVISION: <separate exact inputs; NOT ESTABLISHED / N/A as justified>
- EVIDENCE / CONFIDENCE / LIMITATIONS: <observed facts vs inference; locations and integrity>
- DEPENDENCIES / NEXT RECIPIENT / ACTION: <explicit owner and route>
- DEFERMENT / REVISIT: <reason, deciding authority, reopening condition, carrying artifact; or N/A>
- BLOCKER: <primary class, exact conflicting sources if any, unexecuted actions, recovery condition; or NONE>
- PREDECESSOR / SUCCESSOR / HISTORY: <exact linked decisions; preserve frozen predecessors>

Transitions require the correct recorded gate (§5/§14). Bootstrap completion does not place a product request in VALIDATED or INTEGRATED. Development readiness, independent QA and integration approval are separate records. Mutable index entries may point to new dispositions; old frozen decisions/reports remain intact.

## Improvement feedback

Record each material IMPROVEMENT routed through the unified transfer as a request. Capture the transfer ID, originating project and exact protocol identity/digest, observed problem and impact, expected behavior, evidence with immutable revision/digest/access classification, proposed portable change and compatibility or migration impact. Link duplicates and related requests.

The receiving coordinator verifies and acknowledges the evidence, then records the disposition, deciding authority and next owner in the same ledger. A master improvement and an adopter's decision to adopt it are separate events. Keep a deferred or blocked improvement visible with its revisit condition.
