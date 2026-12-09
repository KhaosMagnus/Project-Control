# Unified TRANSFER_ENVELOPE — candidate

One contract for sender and receiver, including assignments, results and improvement feedback.
The envelope is a routing record, not a grant. Preserve the full material envelope and original artifacts in the authorized exchange or control location with immutable locators, provenance, byte lengths and SHA-256 digests. Label received copies with their provenance when sender originals are unavailable. Use a copy-ready immutable locator for routing. If a report refers to a new deposit, preserve the complete envelope in a later add-only record after the deposit revision is known. The same fields apply for every kind. Fill actual values, not placeholder claims. A syntactically valid envelope is not a verified transfer.

```json
{
  "transfer_id": "T-001",
  "kind": "ASSIGNMENT",
  "reply_to": null,
  "source": {"project": "PROJECT", "instance": "PC-001", "role": "CONTROL"},
  "target": {"project": "PROJECT", "instance": "DEV-001", "role": "AUTHOR"},
  "assignment_id": "A-001",
  "authority_ref": "immutable authorized grant locator",
  "control_revision": "exact governing revision",
  "subject": "Scope, restrictions and expected output or result; reference original contract",
  "artifacts": [
    {"locator": "durable store/path", "revision": "exact immutable revision", "sha256": "aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa", "bytes": 12, "classification": "PUBLIC_CLEARED"}
  ],
  "next_action": "Accountable recipient, action and decision needed"
}
```

Example values are synthetic. Use EVIDENCE or IMPROVEMENT for unsolicited material and name the intake assignment or namespace. An AUTHORIZATION points to the competent authority's decision. An IMPROVEMENT includes the observed protocol version, issue, evidence, suggested change and compatibility impact. Artifacts may be empty when the envelope supplies all required evidence. Use a safe locator or private route for restricted material. Include the exact candidate, outcome, limits and requested decision where applicable.

| Case | Example and receiver check |
|---|---|
| Direct ACK | `T-002 ACK reply_to T-001`, `DEV-001/AUTHOR → PC-001/CONTROL`, `A-001`. Compare against the exact `T-001` and reverse its full project, instance and role endpoints. Keep the same assignment. |
| Direct REPORT | `T-003 REPORT reply_to T-001`, `DEV-001/AUTHOR → PC-001/CONTROL`, `A-001`. Apply the same correlation, endpoint and assignment checks. |
| Causal assignment | `T-004 ASSIGNMENT reply_to T-003`, `PC-001/CONTROL → QA-001/INDEPENDENT_QA`, `A-002`. Verify `T-003` as the antecedent. Verify the new dispatch, identities, assignment and authority against current governing control. |

Before a requested material effect, follow protocol §7 in order:

1. **Verify intake** by reading the exact governing revision, live refs or current state, authority, assignment, endpoints, required artifacts and prior transfer.
2. **Record the correlated ACK** in the authorized route, after verification and before the first material action.
3. **Perform the authorized material action.** Missing verification or ACK blocks the affected effect. Continue safe diagnostic reads and evidence retrieval as needed.

Run the optional offline check from the package root with `python3 transfer/validate_transfer.py envelope.json`. It checks single-envelope structure and returns `STRUCTURE_VALID_ONLY`. Verify correlation across messages, recorded ACK order, authority, immutable sources and live state against the actual records.
