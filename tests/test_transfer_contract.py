import copy
import json
import pathlib
import re
import runpy
import subprocess
import sys
import tempfile
import unittest

PATH = pathlib.Path(__file__).resolve().parents[1] / "bootstrap/successor/transfer/validate_transfer.py"
VALIDATOR = runpy.run_path(str(PATH))
check = VALIDATOR["check"]


def envelope():
    return {"transfer_id": "T-001", "kind": "ASSIGNMENT", "reply_to": None,
            "source": {"project": "P", "instance": "PC-001", "role": "CONTROL"},
            "target": {"project": "P", "instance": "DEV-001", "role": "AUTHOR"},
            "assignment_id": "A-001", "authority_ref": "control grant G-001",
            "control_revision": "exact-control-revision", "subject": "Prepare candidate",
            "artifacts": [{"locator": "store/path", "revision": "exact-revision", "sha256": "a" * 64,
                           "bytes": 12, "classification": "PUBLIC_CLEARED"}],
            "next_action": "Verify authority and input"}


# Receiver checks used only by the semantic fixtures. Production validation checks one envelope.
def require_direct_reply(prior, response):
    check(prior)
    check(response)
    if response["kind"] not in {"ACK", "REPORT"} or response["reply_to"] != prior["transfer_id"]:
        raise ValueError("direct correlation")
    if response["assignment_id"] != prior["assignment_id"]:
        raise ValueError("direct assignment")
    if response["source"] != prior["target"] or response["target"] != prior["source"]:
        raise ValueError("direct endpoints")


def require_causal_assignment(prior, assignment, dispatch):
    check(prior)
    check(assignment)
    if assignment["kind"] != "ASSIGNMENT" or assignment["reply_to"] != prior["transfer_id"]:
        raise ValueError("causal correlation")
    for field in ("source", "target", "assignment_id"):
        if assignment[field] != dispatch[field]:
            raise ValueError(f"dispatch {field}")


def material_action_allowed(prior, intake_events):
    # Explicitly ordered fixture observations, with no runtime enforcement.
    verified = False
    acknowledged = False
    for kind, record in intake_events:
        if kind == "VERIFY" and record == prior["transfer_id"]:
            verified = True
        if kind == "ACK":
            require_direct_reply(prior, record)
            acknowledged = verified
    return verified and acknowledged


class TransferTest(unittest.TestCase):
    def test_assignment(self):
        self.assertEqual(check(envelope()), "STRUCTURE_VALID_ONLY")

    def direct_reply(self, original, kind="ACK"):
        return dict(original, transfer_id="T-002", kind=kind, reply_to=original["transfer_id"],
                    source=original["target"], target=original["source"])

    def test_direct_ack_and_report_keep_assignment_and_reverse_full_actors(self):
        prior = envelope()
        for kind in ("ACK", "REPORT"):
            with self.subTest(kind=kind):
                require_direct_reply(prior, self.direct_reply(prior, kind))

    def test_structural_pass_can_fail_direct_reply_semantics(self):
        prior = envelope()
        wrong_role = dict(prior["source"], role="OTHER_ROLE")
        for field, value in (("assignment_id", "A-009"), ("target", wrong_role), ("reply_to", "T-999")):
            with self.subTest(field=field):
                response = self.direct_reply(prior, "REPORT")
                response[field] = value
                self.assertEqual(check(response), "STRUCTURE_VALID_ONLY")
                with self.assertRaisesRegex(ValueError, "direct"):
                    require_direct_reply(prior, response)

    def test_successor_assignment_can_target_third_role(self):
        prior = self.direct_reply(envelope(), "REPORT")
        dispatch = {
            "source": {"project": "P", "instance": "PC-001", "role": "CONTROL"},
            "target": {"project": "P", "instance": "QA-001", "role": "INDEPENDENT_QA"},
            "assignment_id": "A-002",
        }
        assignment = dict(envelope(), **dispatch, transfer_id="T-003", reply_to=prior["transfer_id"])
        require_causal_assignment(prior, assignment, dispatch)
        self.assertNotEqual(assignment["target"], prior["source"])

        inverted = dict(assignment, target=prior["source"])
        self.assertEqual(check(inverted), "STRUCTURE_VALID_ONLY")
        with self.assertRaisesRegex(ValueError, "dispatch target"):
            require_causal_assignment(prior, inverted, dispatch)

    def test_material_action_requires_verified_intake_then_recorded_ack(self):
        prior = envelope()
        read = ("SAFE_READ", None)
        verify = ("VERIFY", prior["transfer_id"])
        ack = ("ACK", self.direct_reply(prior))
        for events in ([read], [read, verify], [ack], [ack, verify]):
            with self.subTest(events=events):
                self.assertFalse(material_action_allowed(prior, events))
        self.assertTrue(material_action_allowed(prior, [read, verify, ack]))

    def test_documented_ack_order_matches_in_protocol_template_and_guide(self):
        root = PATH.parents[1]
        protocol = (root / "protocol/GENERIC_PROJECT_CONTROL_PROTOCOL.md").read_text(encoding="utf-8")
        documents = [
            protocol.split("## 7. Unified transfer", 1)[1].split("## 8.", 1)[0],
            (root / "templates/TRANSFER_ENVELOPE.md").read_text(encoding="utf-8"),
            (root / "START_HERE.md").read_text(encoding="utf-8"),
        ]
        for document in documents:
            text = document.lower()
            with self.subTest(heading=text.splitlines()[0]):
                step_positions = [text.index(step) for step in (
                    "verify intake", "record the correlated ack", "perform the authorized material action",
                )]
                self.assertEqual(step_positions, sorted(step_positions))
                self.assertIn("missing verification or ack blocks the affected effect", text)
                self.assertIn("safe diagnostic reads", text)
                self.assertIn("evidence retrieval", text)

    def test_all_kinds(self):
        for kind in VALIDATOR["KINDS"]:
            with self.subTest(kind=kind):
                m = envelope()
                m.update(kind=kind, reply_to="T-000")
                self.assertEqual(check(m), "STRUCTURE_VALID_ONLY")

    def test_missing_field(self):
        m = envelope()
        del m["authority_ref"]
        with self.assertRaises(ValueError): check(m)

    def test_unknown_kind(self):
        m = envelope(); m["kind"] = "AUTO_GRANT"
        with self.assertRaises(ValueError): check(m)

    def test_report_requires_correlation(self):
        m = envelope(); m["kind"] = "REPORT"
        with self.assertRaises(ValueError): check(m)

    def test_self_reply_rejected(self):
        m = envelope(); m["reply_to"] = m["transfer_id"]
        with self.assertRaises(ValueError): check(m)

    def test_bad_digest(self):
        m = envelope(); m["artifacts"][0]["sha256"] = "bad"
        with self.assertRaises(ValueError): check(m)

    def test_unknown_classification(self):
        m = envelope(); m["artifacts"][0]["classification"] = "UNKNOWN"
        with self.assertRaises(ValueError): check(m)

    def test_negative_or_boolean_size(self):
        for size in (-1, True):
            m = envelope(); m["artifacts"][0]["bytes"] = size
            with self.assertRaises(ValueError): check(m)

    def test_duplicate_artifact(self):
        m = envelope(); m["artifacts"].append(copy.deepcopy(m["artifacts"][0]))
        with self.assertRaises(ValueError): check(m)

    def test_restricted_pointer_is_structural_only(self):
        m = envelope(); m["artifacts"][0]["classification"] = "RESTRICTED"
        self.assertEqual(check(m), "STRUCTURE_VALID_ONLY")


    def test_malformed_kind_and_classification_fail_as_invalid(self):
        message = envelope()
        message["kind"] = []
        with self.assertRaisesRegex(ValueError, "kind"):
            check(message)

        message = envelope()
        message["artifacts"][0]["classification"] = {}
        with self.assertRaisesRegex(ValueError, "artifact classification"):
            check(message)

    def test_packaged_template_example_matches_checker(self):
        root = PATH.parents[1]
        template = (root / "templates/TRANSFER_ENVELOPE.md").read_text(encoding="utf-8")
        sample = re.search(r"```json\n(.*?)\n```", template, re.DOTALL).group(1)
        self.assertEqual(check(json.loads(sample)), "STRUCTURE_VALID_ONLY")
        self.assertIn("python3 transfer/validate_transfer.py envelope.json", template)
        self.assertTrue((root / "transfer/validate_transfer.py").is_file())

    def test_cli_rejects_duplicate_fields_at_both_levels(self):
        cases = [
            json.dumps(envelope()).replace('"kind":', '"kind":"REPORT","kind":'),
            json.dumps(envelope()).replace('"classification":', '"classification":"RESTRICTED","classification":'),
        ]
        with tempfile.TemporaryDirectory() as temp:
            payload = pathlib.Path(temp) / "envelope.json"
            for case in cases:
                with self.subTest(case=case):
                    payload.write_text(case, encoding="utf-8")
                    result = subprocess.run(
                        [sys.executable, str(PATH), str(payload)],
                        capture_output=True,
                        text=True,
                        check=False,
                    )
                    self.assertEqual(result.returncode, 1)
                    self.assertIn("duplicate JSON field", result.stderr)
