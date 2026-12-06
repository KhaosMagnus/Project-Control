"""Offline structural validation. Not authentication, authority, or retrieval proof."""
import argparse
import json
import re
import sys

KINDS = {"ASSIGNMENT", "AUTHORIZATION", "REPORT", "EVIDENCE", "BLOCKER", "IMPROVEMENT", "ACK", "HANDOFF"}
HEX = re.compile(r"[0-9a-f]{64}")
ID = re.compile(r"[A-Za-z0-9][A-Za-z0-9._-]{0,127}")
FIELDS = {"transfer_id", "kind", "reply_to", "source", "target", "assignment_id", "authority_ref", "control_revision", "subject", "artifacts", "next_action"}


def check(message):
    if not isinstance(message, dict) or set(message) != FIELDS:
        raise ValueError("missing or unknown envelope fields")
    for key in ("transfer_id", "assignment_id"):
        if not isinstance(message[key], str) or not ID.fullmatch(message[key]):
            raise ValueError(key)
    if not isinstance(message["kind"], str) or message["kind"] not in KINDS:
        raise ValueError("kind")
    reply = message["reply_to"]
    if reply is not None and (not isinstance(reply, str) or not ID.fullmatch(reply) or reply == message["transfer_id"]):
        raise ValueError("reply_to")
    if message["kind"] in {"ACK", "REPORT"} and reply is None:
        raise ValueError("correlation required")
    for side in ("source", "target"):
        actor = message[side]
        if not isinstance(actor, dict) or set(actor) != {"project", "instance", "role"} or not all(isinstance(v, str) and ID.fullmatch(v) for v in actor.values()):
            raise ValueError(side)
    for key in ("authority_ref", "control_revision", "subject", "next_action"):
        if not isinstance(message[key], str) or not message[key].strip():
            raise ValueError(key)
    if not isinstance(message["artifacts"], list):
        raise ValueError("artifacts")
    seen = set()
    for item in message["artifacts"]:
        if not isinstance(item, dict) or set(item) != {"locator", "revision", "sha256", "bytes", "classification"}:
            raise ValueError("artifact fields")
        if not all(isinstance(item[k], str) and item[k].strip() for k in ("locator", "revision")):
            raise ValueError("artifact locator/revision")
        if not isinstance(item["sha256"], str) or not HEX.fullmatch(item["sha256"]):
            raise ValueError("artifact digest")
        if type(item["bytes"]) is not int or item["bytes"] < 0:
            raise ValueError("artifact bytes")
        if item["classification"] not in ("PUBLIC_CLEARED", "RESTRICTED"):
            raise ValueError("artifact classification")
        identity = (item["locator"], item["revision"])
        if identity in seen:
            raise ValueError("duplicate artifact")
        seen.add(identity)
    return "STRUCTURE_VALID_ONLY"


def unique_fields(pairs):
    fields = {}
    for key, value in pairs:
        if key in fields:
            raise ValueError(f"duplicate JSON field: {key}")
        fields[key] = value
    return fields


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("envelope", help="UTF-8 JSON envelope")
    args = parser.parse_args()
    try:
        with open(args.envelope, encoding="utf-8") as stream:
            print(check(json.load(stream, object_pairs_hook=unique_fields)))
    except (OSError, ValueError) as exc:
        print(f"INVALID: {exc}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
