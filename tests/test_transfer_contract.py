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


class TransferTest(unittest.TestCase):
    def test_assignment(self):
        self.assertEqual(check(envelope()), "STRUCTURE_VALID_ONLY")

    def test_same_contract_reversed(self):
        m = envelope()
        m.update(transfer_id="T-002", kind="REPORT", reply_to="T-001", source=m["target"], target=m["source"])
        self.assertEqual(check(m), "STRUCTURE_VALID_ONLY")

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
