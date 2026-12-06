# Unified TRANSFER_ENVELOPE — candidate

One contract for sender and receiver, including assignments, results and improvement feedback.
The envelope is a routing record, not a grant. Save full material envelope and original artifacts in the authorized exchange/control location; send a short copy-ready exact locator if needed. The same fields apply for every kind. Fill actual values, not placeholder claims. A syntactically valid envelope is not a verified transfer.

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

Example values above are synthetic, NOT proof of a grant or actual artifact. Use REPORT and ACK with reply_to equal to the earlier transfer ID. Reverse source/target for a reply. Use EVIDENCE or IMPROVEMENT for unsolicited material, referencing an intake assignment or registered intake namespace. AUTHORIZATION points to a decision by competent authority. For cross-project IMPROVEMENT include observed protocol version, issue, evidence, suggested change and compatibility impact. Artifacts may be empty for a self-contained message; required evidence cannot be omitted. RESTRICTED locators must themselves be safe to disclose or sent privately. Include exact candidate/product revision, limits and requested decision where applicable in subject or referenced original; do not confuse receipt with acceptance.

Run the optional offline check from the package root with `python3 transfer/validate_transfer.py envelope.json`. It checks JSON structure, including correlation for ACK and REPORT. Resolve Git revision fields to full commit IDs under the chosen adapter. The check does not resolve adapter-specific identifiers.

Receiver: verify real authority and live control, exact sources/digests, identity and scope, then acknowledge or report a specific blocker. Do not treat STRUCTURE_VALID_ONLY as authorization or recovery success.
