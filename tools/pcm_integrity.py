#!/usr/bin/env python3
"""PCM-STATE-INTEGRITY-002 / ENF-001: structural control-state transition guard.

No third-party dependencies. Validates a proposed Git tree relative to an exact base
commit. It does not authenticate Owner signatures, human independence, GitHub rule
settings, private conversations, or cross-branch atomicity.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import re
import subprocess
import sys
from pathlib import Path

HEX40 = re.compile(r"^[0-9a-f]{40}$")
HEX64 = re.compile(r"^[0-9a-f]{64}$")
ID = re.compile(r"^[A-Za-z0-9][A-Za-z0-9._-]{2,127}$")
STATES = {"ACTIVE", "ASSIGNED_NOT_STARTED", "RESERVED", "BLOCKED", "SUSPENDED", "CLOSED", "SUPERSEDED", "INACTIVE_PREDECESSOR"}
GRADES = {"PRIMARY_OBSERVED", "SECONDARY_ATTRIBUTED", "UNVERIFIED"}
KINDS = {"QA_HANDOFF_PREPARED", "QA_REVIEW_RECEIVED", "PRODUCT_PUBLICATION", "INSTANCE_TRANSITION", "DECISION_RECORDED", "REPORT_PUBLICATION"}
REGISTERS = ("control/state.json", "control/ledger.json", "control/index.json", "control/routes.json")
REQUIRED_EVENT = {"schema_version", "project_id", "event_id", "event_kind", "source_control_revision", "source_instance_id", "target_instance_id", "assignment_id", "authority_id", "source_grade", "action_status", "next_owner", "next_action", "artifact_path", "artifact_sha256", "declared_changed_paths"}
REQUIRED_STATE = {"schema_version", "project_id", "coordinator_instance_id", "instances", "assignments", "decisions", "events"}

class IntegrityError(Exception):
    pass


def unique_pairs(pairs):
    d = {}
    for k, v in pairs:
        if k in d:
            raise IntegrityError(f"DUPLICATE_JSON_KEY: {k}")
        d[k] = v
    return d


def parse_json(raw, label):
    try:
        return json.loads(raw.decode("utf-8"), object_pairs_hook=unique_pairs)
    except (UnicodeError, ValueError) as exc:
        raise IntegrityError(f"INVALID_JSON {label}: {exc}") from exc


def git(repo, *args, allowed_nonzero=False):
    p = subprocess.run(["git", "-C", str(repo), *args], stdout=subprocess.PIPE,
                       stderr=subprocess.PIPE, check=False)
    if p.returncode and not allowed_nonzero:
        raise IntegrityError(f"GIT_FAILED {args}: {p.stderr.decode('utf-8', 'replace').strip()}")
    return p


def git_file(repo, rev, path):
    if not isinstance(path, str) or not path or path.startswith("/") or ".." in Path(path).parts or "\\" in path:
        raise IntegrityError(f"UNSAFE_PATH: {path}")
    p = git(repo, "show", f"{rev}:{path}", allowed_nonzero=True)
    return p.stdout if p.returncode == 0 else None


def fetch(repo, rev, path, required=True):
    raw = git_file(repo, rev, path)
    if raw is None and required:
        raise IntegrityError(f"MISSING_FILE: {path}@{rev}")
    return raw


def fail_if(condition, message):
    if condition:
        raise IntegrityError(message)


def required_fields(obj, fields, label):
    fail_if(not isinstance(obj, dict), f"NOT_OBJECT: {label}")
    missing = fields - obj.keys()
    fail_if(bool(missing), f"MISSING_FIELDS {label}: {','.join(sorted(missing))}")


def nonempty(value):
    return isinstance(value, str) and bool(value.strip())


def ids_unique(records, field, label):
    fail_if(not isinstance(records, list), f"NOT_ARRAY {label}")
    values = []
    for r in records:
        fail_if(not isinstance(r, dict) or not nonempty(r.get(field)), f"BAD_ID {label}")
        values.append(r[field])
    fail_if(len(values) != len(set(values)), f"DUPLICATE_ID {label}")
    return {r[field]: r for r in records}


def ensure_safe_exact_path(path, label):
    fail_if(not isinstance(path, str) or not path or path.startswith("/") or "\\" in path or ".." in Path(path).parts or path.endswith("/"), f"UNSAFE_PATH {label}")


def enforce_schema(value, spec, root, locator="root"):
    """Evaluate the restricted JSON Schema keywords used in the checked-in v1 contract.

    This is not a general-purpose JSON Schema interpreter: reject unknown schema
    keywords instead of silently skipping constraints.
    """
    allowed = {"type", "required", "properties", "additionalProperties", "items",
               "minItems", "uniqueItems", "minLength", "enum", "const", "pattern", "$ref"}
    unknown = set(spec) - allowed
    fail_if(bool(unknown), f"SCHEMA_UNSUPPORTED_KEYWORD {locator}: {sorted(unknown)}")
    if "$ref" in spec:
        name = spec["$ref"]
        fail_if(not name.startswith("#/$defs/"), "SCHEMA_UNSUPPORTED_REF")
        return enforce_schema(value, root["$defs"][name[len("#/$defs/"):]], root, locator)
    expected = spec.get("type")
    allowed_types = expected if isinstance(expected, list) else ([expected] if expected else [])
    def typeok(t):
        return (t == "object" and isinstance(value, dict) or
                t == "array" and isinstance(value, list) or
                t == "string" and isinstance(value, str) or
                t == "null" and value is None or
                t == "integer" and type(value) is int or
                t == "boolean" and type(value) is bool)
    fail_if(bool(allowed_types) and not any(typeok(t) for t in allowed_types), f"SCHEMA_TYPE {locator}")
    if "enum" in spec:
        fail_if(value not in spec["enum"], f"SCHEMA_ENUM {locator}")
    if "const" in spec:
        fail_if(value != spec["const"], f"SCHEMA_CONST {locator}")
    if isinstance(value, str):
        fail_if(len(value) < spec.get("minLength", 0), f"SCHEMA_MIN_LENGTH {locator}")
        if "pattern" in spec:
            fail_if(re.search(spec["pattern"], value) is None, f"SCHEMA_PATTERN {locator}")
    if isinstance(value, list):
        fail_if(len(value) < spec.get("minItems", 0), f"SCHEMA_MIN_ITEMS {locator}")
        if spec.get("uniqueItems", False):
            fail_if(len(set(json.dumps(i, sort_keys=True) for i in value)) != len(value), f"SCHEMA_UNIQUE_ITEMS {locator}")
        if "items" in spec:
            for i, item in enumerate(value):
                enforce_schema(item, spec["items"], root, f"{locator}[{i}]")
    if isinstance(value, dict):
        for name in spec.get("required", []):
            fail_if(name not in value, f"SCHEMA_REQUIRED {locator}.{name}")
        props = spec.get("properties", {})
        if spec.get("additionalProperties") is False:
            fail_if(bool(set(value) - set(props)), f"SCHEMA_ADDITIONAL_PROPERTIES {locator}")
        for key, child in props.items():
            if key in value:
                enforce_schema(value[key], child, root, f"{locator}.{key}")


def checked_contract():
    path = Path(__file__).resolve().parent.parent / "contracts/pcm-integrity-v1.schema.json"
    contract = parse_json(path.read_bytes(), str(path))
    fail_if(contract.get("$schema") != "https://json-schema.org/draft/2020-12/schema", "UNKNOWN_CONTRACT_FORMAT")
    return contract


def verify(repo: Path, base: str, head: str, event_path: str):
    fail_if(not HEX40.fullmatch(base) or not HEX40.fullmatch(head), "INVALID_COMMIT_ID")
    fail_if(base == head, "NO_CHANGE")
    fail_if(git(repo, "merge-base", "--is-ancestor", base, head, allowed_nonzero=True).returncode != 0, "NOT_DESCENDANT")
    ensure_safe_exact_path(event_path, "event")
    fail_if(not event_path.startswith("control/events/") or not event_path.endswith(".json"), "BAD_EVENT_PATH")
    diff = git(repo, "diff", "--name-only", "--no-renames", base, head, "--").stdout.decode("utf-8").splitlines()
    fail_if(len(diff) != len(set(diff)), "DUPLICATE_DIFF")
    fail_if(event_path not in diff, "EVENT_NOT_NEW_OR_CHANGED")
    event = parse_json(fetch(repo, head, event_path), event_path)
    contract = checked_contract()
    enforce_schema(event, contract["$defs"]["event"], contract, "event")
    required_fields(event, REQUIRED_EVENT, "event")
    fail_if(event["schema_version"] != "pcm.integrity.v1", "SCHEMA_VERSION")
    fail_if(event["event_kind"] not in KINDS, "UNKNOWN_EVENT_KIND")
    for key in ("project_id", "event_id", "source_instance_id", "authority_id", "next_owner", "next_action"):
        fail_if(not nonempty(event[key]), f"EMPTY_EVENT_FIELD {key}")
    fail_if(not ID.fullmatch(event["event_id"]), "INVALID_EVENT_ID")
    fail_if(event["source_control_revision"] != base, "STALE_EXPECTED_HEAD")
    fail_if(event["source_grade"] not in GRADES, "INVALID_SOURCE_GRADE")
    for path in REGISTERS:
        fail_if(path not in diff, f"STATE_SYNC_PENDING: {path} not updated")
    paths = event["declared_changed_paths"]
    fail_if(not isinstance(paths, list) or any(not isinstance(x, str) for x in paths), "CHANGED_PATHS_INVALID_TYPE")
    fail_if(len(paths) != len(set(paths)) or set(paths) != set(diff), "CHANGED_PATH_SET_MISMATCH")
    fail_if(not isinstance(event["artifact_sha256"], str) or not HEX64.fullmatch(event["artifact_sha256"]), "INVALID_ARTIFACT_SHA")
    for path in diff:
        ensure_safe_exact_path(path, "diff")
        if path.startswith("bootstrap/PROJECT_CONTROL_BOOTSTRAP-v1.0/") or path.startswith("records/frozen/"):
            raise IntegrityError("FROZEN_PATH_MUTATION")
    fail_if(not event_path.endswith(event["event_id"] + ".json"), "EVENT_PATH_ID_MISMATCH")
    after = {p: parse_json(fetch(repo, head, p), p) for p in REGISTERS}
    before_raw = fetch(repo, base, "control/state.json", required=False)
    previous = parse_json(before_raw, "previous state") if before_raw else None
    state, ledger, index, routes = [after[p] for p in REGISTERS]
    for label, value in (("state", state), ("ledger", ledger), ("index", index), ("routes", routes)):
        enforce_schema(value, contract["$defs"][label], contract, label)
    required_fields(state, REQUIRED_STATE, "state")
    for key, obj in (("state", state), ("ledger", ledger), ("index", index), ("routes", routes)):
        fail_if(obj.get("project_id") != event["project_id"], f"CROSS_PROJECT_MISMATCH {key}")
    fail_if(state["schema_version"] != "pcm.integrity.v1", "STATE_SCHEMA_VERSION")
    inst = ids_unique(state["instances"], "instance_id", "instances")
    assignments = ids_unique(state["assignments"], "assignment_id", "assignments")
    decisions = ids_unique(state["decisions"], "decision_id", "decisions")
    fail_if(state["coordinator_instance_id"] not in inst, "UNREGISTERED_COORDINATOR")
    fail_if(inst[state["coordinator_instance_id"]].get("role_id") != "CONTROL_COORDINATOR", "BAD_COORDINATOR_ROLE")
    for key, record in inst.items():
        fail_if(record.get("status") not in STATES, f"BAD_INSTANCE_STATUS {key}")
        fail_if(not nonempty(record.get("role_id")), f"BAD_ROLE {key}")
    fail_if(event["source_instance_id"] not in inst, "UNREGISTERED_SENDER")
    decision = decisions.get(event["authority_id"])
    fail_if(decision is None, "AUTHORITY_ID_NOT_REGISTERED")
    fail_if(event["source_grade"] == "PRIMARY_OBSERVED" and decision.get("source_grade") != "PRIMARY_OBSERVED", "UNSUPPORTED_PRIMARY_PROVENANCE")
    fail_if(decision.get("source_grade") not in GRADES or not nonempty(decision.get("source_ref")), "AUTHORITY_PROVENANCE_MISSING")
    source_ref = decision["source_ref"]
    ensure_safe_exact_path(source_ref, "authority reference")
    fail_if(fetch(repo, head, source_ref, required=False) is None, "AUTHORITY_SOURCE_NOT_RETRIEVABLE")
    if event["event_kind"] == "QA_HANDOFF_PREPARED":
        fail_if(event["source_grade"] == "UNVERIFIED" or decision["source_grade"] == "UNVERIFIED", "AUTHORITY_UNVERIFIED")
    if event["event_kind"] == "QA_HANDOFF_PREPARED":
        target = event["target_instance_id"]
        assignment = event["assignment_id"]
        fail_if(not nonempty(target) or target not in inst, "TARGET_INSTANCE_NOT_REGISTERED")
        fail_if(inst[target]["status"] != "ASSIGNED_NOT_STARTED", "TRANSFER_BLOCKED_TARGET_STATUS")
        fail_if(inst[target].get("actor_binding") != "UNBOUND", "FALSE_ACTIVE_REVIEWER_CLAIM")
        fail_if(assignment not in assignments, "ASSIGNMENT_NOT_REGISTERED")
        assign = assignments[assignment]
        fail_if(assign.get("target_instance_id") != target or assign.get("authority_id") != event["authority_id"], "ASSIGNMENT_BINDING_MISMATCH")
        fail_if(assign.get("status") != "PREPARED", "ASSIGNMENT_UNEXPECTED_STATUS")
        fail_if(decision.get("scope") != "READ_ONLY_QA", "QA_SCOPE_UNVERIFIED")
        fail_if(event["action_status"] != "PREPARED", "HANDOFF_NOT_PROOF_OF_DELIVERY")
        dispatch = event.get("dispatch_path")
        fail_if(not nonempty(dispatch), "TRANSFER_PACKAGE_INCOMPLETE_DISPATCH")
        ensure_safe_exact_path(dispatch, "dispatch")
        fail_if(dispatch not in diff, "DISPATCH_FILE_NOT_NEW")
        body = fetch(repo, head, dispatch).decode("utf-8")
        for text in (event["source_instance_id"], target, assignment, base, "ACK", "READ-ONLY"):
            fail_if(text not in body, f"TRANSFER_PACKAGE_INCOMPLETE: {text}")
        handoff_raw = fetch(repo, head, event["artifact_path"])
        handoff = handoff_raw.decode("utf-8")
        for text in (event["source_instance_id"], target, assignment):
            fail_if(text not in handoff, f"HANDOFF_ID_MISSING: {text}")
    if event["event_kind"] == "QA_REVIEW_RECEIVED":
        fail_if(event.get("action_status") == "QA_PASS" and not nonempty(event.get("qa_aggregate_ref")), "UNAGGREGATED_QA_CANNOT_PASS")
        fail_if(not nonempty(event.get("recipient_ack_ref")), "MISSING_QA_INTAKE_ACK")
        fail_if(event.get("recipient_ack_instance_id") != event.get("target_instance_id"), "RECIPIENT_ACK_INSTANCE_MISMATCH")
        fail_if(fetch(repo, head, event["recipient_ack_ref"], required=False) is None, "ACK_EVIDENCE_NOT_PRESENT")
    if event["event_kind"] == "PRODUCT_PUBLICATION":
        fail_if(not nonempty(event.get("product_revision")) or not HEX40.fullmatch(event["product_revision"]), "MISSING_PRODUCT_REVISION")
        fail_if(not nonempty(event.get("control_receipt_ref")) and event["action_status"] != "STATE_SYNC_PENDING", "PRODUCT_CHANGE_PENDING_CONTROL")
        if nonempty(event.get("control_receipt_ref")):
            fail_if(fetch(repo, head, event["control_receipt_ref"], required=False) is None, "CONTROL_RECEIPT_MISSING")
    if previous is not None:
        fail_if(previous.get("project_id") != event["project_id"], "PREVIOUS_PROJECT_MISMATCH")
        old = ids_unique(previous.get("instances", []), "instance_id", "previous instances")
        for iid, old_record in old.items():
            fail_if(iid not in inst, f"INSTANCE_REMOVED {iid}")
            fail_if(old_record.get("status") in ("CLOSED", "SUPERSEDED") and inst[iid]["status"] == "ACTIVE", "ILLEGAL_INSTANCE_REACTIVATION")
        old_events = previous.get("events", [])
        fail_if(not isinstance(old_events, list) or not set(old_events).issubset(set(state["events"])), "EVENT_HISTORY_REMOVED")
    fail_if(not isinstance(state["events"], list) or len(state["events"]) != len(set(state["events"])) or event["event_id"] not in state["events"], "STATE_EVENT_MISSING")
    rows = ids_unique(ledger.get("events", []), "event_id", "ledger events")
    fail_if(event["event_id"] not in rows, "LEDGER_EVENT_MISSING")
    fail_if(rows[event["event_id"]].get("status") != event["action_status"] or rows[event["event_id"]].get("next_owner") != event["next_owner"], "LEDGER_STATE_MISMATCH")
    artifacts = ids_unique(index.get("artifacts", []), "path", "indexed artifacts")
    path = event["artifact_path"]
    ensure_safe_exact_path(path, "artifact")
    fail_if(path not in diff, "ARTIFACT_NOT_IN_CHANGE")
    raw = fetch(repo, head, path)
    fail_if(hashlib.sha256(raw).hexdigest() != event["artifact_sha256"], "ARTIFACT_HASH_MISMATCH")
    fail_if(path not in artifacts or artifacts[path].get("event_id") != event["event_id"] or artifacts[path].get("sha256") != event["artifact_sha256"], "ARTIFACT_NOT_INDEXED")
    fail_if(not nonempty(routes.get("entrypoint")) or not nonempty(routes.get("next_owner")) or routes.get("last_event_id") != event["event_id"], "ROUTE_INCOMPLETE")
    fail_if(event["action_status"] in {"CLOSED", "QA_PASS", "DISPATCHED", "ACTIVE", "OWNER_ACCEPTED"} and not nonempty(event.get("external_effect_proof_ref")), "UNPROVEN_CLOSEOUT")
    return {"result": "STRUCTURAL_PASS", "event_id": event["event_id"], "head": head,
            "changed_paths": len(diff), "limitations": ["OWNER_AUTHORITY_NOT_AUTHENTICATED", "HUMAN_INDEPENDENCE_NOT_VERIFIED", "BRANCH_RULE_ENFORCEMENT_NOT_VERIFIED", "NO_CROSS_BRANCH_ATOMICITY"]}


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--repo", default=".")
    ap.add_argument("--base", required=True)
    ap.add_argument("--head", required=True)
    ap.add_argument("--event", required=True, help="control/events/<event_id>.json")
    args = ap.parse_args(argv)
    try:
        result = verify(Path(args.repo), args.base, args.head, args.event)
    except IntegrityError as exc:
        print(json.dumps({"result": "STRUCTURAL_FAIL", "error": str(exc)}, sort_keys=True))
        return 1
    print(json.dumps(result, sort_keys=True))
    return 0

if __name__ == "__main__":
    sys.exit(main())
