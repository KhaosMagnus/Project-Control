# Authorization request — adopter working template

Complete the request before routing to the competent authority. Record the actual decision at an immutable control revision and link it in the ledger and transfer. A prepared request or valid envelope grants no operational authority.

| Item | Required record |
|---|---|
| 1. Identity and authority | <request ID, gate/class, competent decision maker, delegation if applicable> |
| 2. Purpose | <effect sought, rationale and clauses requiring decision> |
| 3. Operator | <actor or prior designation rule> |
| 4. Objects and destination | <store, ref, files or resource and expected result> |
| 5. Initial state | <governing control revision, product revision and expected head or verified absence> |
| 6. Permitted operations | <closed scope, sequence, validity and retry authority> |
| 7. Exclusions | <reserved effects, paths, refs, projects and downstream decisions> |
| 8. Expected effect | <permitted change, resulting identity and partial effect criteria> |
| 9. STOP and recovery | <when to stop, unresolved-effect handling and escalation owner> |
| 10. Completion evidence | <readback and comparison, verifier and durable custody> |
| 11. Alternative if deferred | <pending state, responsible actor and condition to resume> |

For design-only or QA-only work, identify the exact input and report outcome, and explicitly give any justified N/A. For publication, state the destination, authorized bytes and classification, expected head, conditional mechanism and readback. For integration, specify the independently reviewed candidate, method, target and before-value under protocol §14.

Decision record fields include GRANTED / DEFERRED / REVISE / REJECTED or the configured equivalent, exact granted clauses, competent actor, effective revision and expiration or revocation rule. Unresolved material fields block the effect. Use the same unified envelope to route an AUTHORIZATION reference.
