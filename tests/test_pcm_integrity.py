"""ENF-001 offline synthetic git-fixture tests; does not modify any real repo."""
import copy
import hashlib
import json
import os
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
from pcm_integrity import IntegrityError, verify

EV_ID = "PCM-EVT-001"
EVENT_PATH = "control/events/PCM-EVT-001.json"
ASSIGNMENT = "PCM-P1-VNEXT-DES-008-IQA-008"
ARTIFACT = "handoffs/IQA-008.md"
DISPATCH = "handoffs/IQA-008-dispatch.txt"
SHA40 = "a" * 40


def run(repo, *args):
    env = os.environ.copy()
    env.update({"GIT_AUTHOR_NAME": "Synthetic Tester", "GIT_AUTHOR_EMAIL": "synthetic@example.invalid",
                "GIT_COMMITTER_NAME": "Synthetic Tester", "GIT_COMMITTER_EMAIL": "synthetic@example.invalid"})
    p = subprocess.run(["git", "-C", str(repo), *args], capture_output=True, env=env, check=False)
    if p.returncode:
        raise RuntimeError(f"git {args}: {p.stderr.decode()}")
    return p.stdout.decode().strip()


def put(root, path, content):
    dest = root / path
    dest.parent.mkdir(parents=True, exist_ok=True)
    if isinstance(content, (dict, list)):
        content = json.dumps(content, indent=2, sort_keys=True) + "\n"
    dest.write_text(content, encoding="utf-8")


class Fixture:
    def __init__(self):
        self.tmp = tempfile.TemporaryDirectory(prefix="pcm-enf001-")
        self.root = Path(self.tmp.name)
        run(self.root, "init", "-q")
        self.state = {
            "schema_version": "pcm.integrity.v1", "project_id": "PROJECT_CONTROL_MASTER", "coordinator_instance_id": "PCM-002",
            "instances": [
                {"instance_id": "PCM-001", "role_id": "CONTROL_COORDINATOR", "status": "INACTIVE_PREDECESSOR", "actor_binding": "HISTORICAL"},
                {"instance_id": "PCM-002", "role_id": "CONTROL_COORDINATOR", "status": "ACTIVE", "actor_binding": "OBSERVED"},
                {"instance_id": "PCM-IDQA-001", "role_id": "INDEPENDENT_DESIGN_QA", "status": "ASSIGNED_NOT_STARTED", "actor_binding": "UNBOUND"},
            ],
            "assignments": [{"assignment_id": ASSIGNMENT, "target_instance_id": "PCM-IDQA-001", "authority_id": "G-PUB-C+IQA-008", "status": "PREPARED"}],
            "decisions": [{"decision_id": "G-PUB-C+IQA-008", "source_grade": "SECONDARY_ATTRIBUTED", "source_ref": "decisions/G-PUB-C.md", "scope": "READ_ONLY_QA"}],
            "events": []
        }
        self.ledger = {"project_id": "PROJECT_CONTROL_MASTER", "events": []}
        self.index = {"project_id": "PROJECT_CONTROL_MASTER", "artifacts": []}
        self.routes = {"project_id": "PROJECT_CONTROL_MASTER", "entrypoint": "control/README.md", "next_owner": "OWNER"}
        self._write_registers()
        put(self.root, "decisions/G-PUB-C.md", "SECONDARY_ATTRIBUTED: scope READ_ONLY_QA\n")
        run(self.root, "add", ".")
        run(self.root, "commit", "-q", "-m", "initial synthetic control snapshot")
        self.base = run(self.root, "rev-parse", "HEAD")
        self._prepare_good()

    def _write_registers(self):
        for name, obj in (("state", self.state), ("ledger", self.ledger), ("index", self.index), ("routes", self.routes)):
            put(self.root, f"control/{name}.json", obj)

    def _prepare_good(self):
        self.state["events"].append(EV_ID)
        self.routes["current_assignment_id"] = ASSIGNMENT
        self.routes["last_event_id"] = EV_ID
        self.ledger["events"].append({"event_id": EV_ID, "status": "PREPARED", "next_owner": "OWNER"})
        self.handoff = f"SOURCE PCM-002 TARGET PCM-IDQA-001 ASSIGNMENT {ASSIGNMENT}\n"
        self.dispatch = f"READ-ONLY / PCM-002 -> PCM-IDQA-001 / {ASSIGNMENT} / BASE {self.base} / ACK requested / return Owner\n"
        self.index["artifacts"].append({"path": ARTIFACT, "event_id": EV_ID, "sha256": hashlib.sha256(self.handoff.encode()).hexdigest()})
        self.event = {
            "schema_version": "pcm.integrity.v1", "project_id": "PROJECT_CONTROL_MASTER", "event_id": EV_ID,
            "event_kind": "QA_HANDOFF_PREPARED", "source_control_revision": self.base,
            "source_instance_id": "PCM-002", "target_instance_id": "PCM-IDQA-001", "assignment_id": ASSIGNMENT,
            "authority_id": "G-PUB-C+IQA-008", "source_grade": "SECONDARY_ATTRIBUTED", "action_status": "PREPARED",
            "next_owner": "OWNER", "next_action": "Owner routes to independent reviewer", "artifact_path": ARTIFACT,
            "artifact_sha256": self.index["artifacts"][0]["sha256"], "dispatch_path": DISPATCH,
            "declared_changed_paths": sorted([*(__import__('pcm_integrity').REGISTERS), EVENT_PATH, ARTIFACT, DISPATCH]),
        }

    def commit(self, omit=()):
        for p in omit:
            if p not in {"control/state.json", "control/ledger.json", "control/index.json", "control/routes.json", EVENT_PATH, ARTIFACT, DISPATCH}:
                raise ValueError(p)
        self._write_registers()
        put(self.root, EVENT_PATH, self.event)
        put(self.root, ARTIFACT, self.handoff)
        put(self.root, DISPATCH, self.dispatch)
        for path in omit:
            run(self.root, "restore", "--", path) if path.startswith("control/") and path != EVENT_PATH else (self.root / path).unlink()
        run(self.root, "add", "-A")
        run(self.root, "commit", "-q", "-m", "synthetic transition")
        return run(self.root, "rev-parse", "HEAD")

    def check(self, omit=()):
        head = self.commit(omit)
        return verify(self.root, self.base, head, EVENT_PATH)

    def close(self):
        self.tmp.cleanup()


class TestPCMIntegrity(unittest.TestCase):
    def setUp(self):
        self.f = Fixture()

    def tearDown(self):
        self.f.close()

    def must_fail(self, needle, omit=()):
        with self.assertRaises(IntegrityError) as err:
            self.f.check(omit)
        self.assertIn(needle, str(err.exception))

    def test_SI_T01_target_id_absent(self):
        self.f.event["target_instance_id"] = None
        self.must_fail("TARGET_INSTANCE_NOT_REGISTERED")

    def test_SI_T02_closed_target(self):
        self.f.state["instances"][2]["status"] = "CLOSED"
        self.must_fail("TRANSFER_BLOCKED_TARGET_STATUS")

    def test_SI_T03_first_intake_remains_unbound(self):
        result = self.f.check()
        self.assertEqual(result["result"], "STRUCTURAL_PASS")
        self.assertIn("HUMAN_INDEPENDENCE_NOT_VERIFIED", result["limitations"])

    def test_SI_T04_mismatched_ack_identifier(self):
        self.f.event["event_kind"] = "QA_REVIEW_RECEIVED"
        self.f.event["recipient_ack_ref"] = "handoffs/ACK.txt"
        self.f.event["recipient_ack_instance_id"] = "SOME-OTHER-INSTANCE"
        self.must_fail("RECIPIENT_ACK_INSTANCE_MISMATCH")

    def test_SI_T05_missing_ledger_reconciliation(self):
        self.must_fail("STATE_SYNC_PENDING", omit=["control/ledger.json"])

    def test_SI_T06_product_published_without_receipt(self):
        self.f.event["event_kind"] = "PRODUCT_PUBLICATION"
        self.f.event["product_revision"] = SHA40
        self.f.event["action_status"] = "CLOSED"
        self.must_fail("PRODUCT_CHANGE_PENDING_CONTROL")

    def test_SI_T07_stale_base_sha(self):
        self.f.event["source_control_revision"] = SHA40
        self.must_fail("STALE_EXPECTED_HEAD")

    def test_SI_T08_successor_from_historical_instance(self):
        self.assertEqual(self.f.state["coordinator_instance_id"], "PCM-002")
        self.assertEqual(self.f.state["instances"][0]["status"], "INACTIVE_PREDECESSOR")
        self.assertEqual(self.f.check()["result"], "STRUCTURAL_PASS")

    def test_SI_T09_QA_report_without_aggregate(self):
        self.f.event["event_kind"] = "QA_REVIEW_RECEIVED"
        self.f.event["action_status"] = "QA_PASS"
        self.must_fail("UNAGGREGATED_QA_CANNOT_PASS")

    def test_SI_T10_unregistered_recipient(self):
        self.f.state["instances"].pop()
        self.must_fail("TARGET_INSTANCE_NOT_REGISTERED")

    def test_SI_T11_missing_provenance_after_access_failure(self):
        self.f.event["source_grade"] = "UNVERIFIED"
        self.f.state["decisions"][0]["source_grade"] = "UNVERIFIED"
        self.must_fail("AUTHORITY_UNVERIFIED")

    def test_SI_T12_false_primary_attribution(self):
        self.f.event["source_grade"] = "PRIMARY_OBSERVED"
        self.must_fail("UNSUPPORTED_PRIMARY_PROVENANCE")

    def test_SI_T13_no_enforced_branch_check_claim(self):
        self.assertIn("BRANCH_RULE_ENFORCEMENT_NOT_VERIFIED", self.f.check()["limitations"])

    def test_SI_T14_cross_project(self):
        self.f.routes["project_id"] = "BOT-MO-SHI"
        self.must_fail("CROSS_PROJECT_MISMATCH")

    def test_SI_T15_handoff_without_copy_ready_dispatch(self):
        self.f.event.pop("dispatch_path")
        self.must_fail("TRANSFER_PACKAGE_INCOMPLETE_DISPATCH")

    def test_manifest_changed_paths_underreported(self):
        self.f.event["declared_changed_paths"].remove("control/index.json")
        self.must_fail("CHANGED_PATH_SET_MISMATCH")

    def test_artifact_bytes_modified_without_index_update(self):
        self.f.handoff += "TAMPERED\n"
        self.must_fail("ARTIFACT_HASH_MISMATCH")

    def test_duplicate_qa_seat(self):
        self.f.state["instances"].append(copy.deepcopy(self.f.state["instances"][2]))
        self.must_fail("DUPLICATE_ID instances")

    def test_cannot_claim_qa_active_without_ack(self):
        self.f.state["instances"][2]["status"] = "ACTIVE"
        self.must_fail("TRANSFER_BLOCKED_TARGET_STATUS")

    def test_unregistered_event_in_ledger(self):
        self.f.ledger["events"] = [{"event_id": "UNRELATED", "status": "PREPARED", "next_owner": "OWNER"}]
        self.must_fail("LEDGER_EVENT_MISSING")

    def test_historical_instance_can_close_without_becoming_active(self):
        self.f.state["instances"][0]["status"] = "CLOSED"
        self.assertEqual(self.f.check()["result"], "STRUCTURAL_PASS")

    def test_immutable_v1_0_mutation_fails(self):
        self.f.event["declared_changed_paths"].append("bootstrap/PROJECT_CONTROL_BOOTSTRAP-v1.0/protocol.txt")
        put(self.f.root, "bootstrap/PROJECT_CONTROL_BOOTSTRAP-v1.0/protocol.txt", "tampered")
        self.must_fail("FROZEN_PATH_MUTATION")

    def test_no_permanent_execution_grant_from_qa(self):
        self.f.state["decisions"][0]["scope"] = "RELEASE"
        self.must_fail("QA_SCOPE_UNVERIFIED")

if __name__ == "__main__":
    unittest.main()
