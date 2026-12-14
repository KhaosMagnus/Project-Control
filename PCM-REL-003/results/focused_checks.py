"""Author-side checks for the exact PCM-REL-003 candidate.

Run with Python 3.10+ and Git against a clean checkout containing the pinned
baseline and historic RD. Git writes happen only in a temporary fixture.
"""
import argparse
import hashlib
import json
import os
from pathlib import Path
import re
import subprocess
import sys
import tempfile
from urllib.parse import unquote

BASE = "32b3ea0d2752c34b06df84f384b7028d0294b2e6"
CANDIDATE = "7d7365d93a396aa2cd10b5941da4149d8a3f6de5"
TREE = "8d178111845c062db7fc80412e86c55145db7af0"
RD = "50d388d978cdf281154afe46add597196e29a1ca"
LEGACY_TEST = "b413620c10d6c794378a6a738d80ff29f9ef890b"
PREFIX = "bootstrap/successor/"
CHANGED = {PREFIX + path for path in ("START_HERE.md", "templates/BOOTSTRAP_RETURN.md", "MANIFEST.sha256")}
N_A = "N/A"
ZERO = "0" * 40
FIXED_TIME = "2000-01-01T00:00:00+00:00"


def git(path, *args, fail=False, text=True):
    env = dict(os.environ, GIT_AUTHOR_NAME="Synthetic Test", GIT_AUTHOR_EMAIL="fixture@example.invalid",
               GIT_COMMITTER_NAME="Synthetic Test", GIT_COMMITTER_EMAIL="fixture@example.invalid",
               GIT_AUTHOR_DATE=FIXED_TIME, GIT_COMMITTER_DATE=FIXED_TIME)
    result = subprocess.run(["git", "-C", str(path), *args], capture_output=True, env=env)
    if fail:
        assert result.returncode and b"reference already exists" in result.stderr, result.stderr
    else:
        assert result.returncode == 0, result.stderr
    return result.stdout.decode().strip() if text else result.stdout


def sha(data):
    return hashlib.sha256(data).hexdigest()


def inventory(repo, out):
    def tree(commit):
        result = {}
        for record in git(repo, "ls-tree", "-r", commit).splitlines():
            left, path = record.split("\t")
            mode, kind, blob = left.split()
            assert (mode, kind) == ("100644", "blob")
            result[path] = blob
        return result

    assert git(repo, "rev-parse", "HEAD") == CANDIDATE
    assert git(repo, "rev-list", "--parents", "-n", "1", CANDIDATE) == f"{CANDIDATE} {BASE}"
    assert git(repo, "rev-parse", f"{CANDIDATE}^{{tree}}") == TREE
    assert not git(repo, "status", "--porcelain")
    old, new = tree(BASE), tree(CANDIDATE)
    assert len(new) == 17 and old.keys() == new.keys()
    assert {path for path in new if new[path] != old[path]} == CHANGED
    data = {path: (repo / path).read_bytes() for path in new}
    assert all(content == git(repo, "cat-file", "blob", new[path], text=False) for path, content in data.items())
    names = sorted(path for path in data if path.startswith(PREFIX) and path != PREFIX + "MANIFEST.sha256")
    assert len(names) == 15
    expected = "".join(f"{sha(data[path])}  {path.removeprefix(PREFIX)}\n" for path in names)
    assert data[PREFIX + "MANIFEST.sha256"] == expected.encode("ascii")
    lines = ["path\tmode\tprior_blob\tblob\tbytes\tsha256"]
    lines.extend(f"{p}\t100644\t{old[p]}\t{new[p]}\t{len(data[p])}\t{sha(data[p])}" for p in new)
    (out / "INVENTORY.tsv").write_text("\n".join(lines) + "\n")
    print("PASS exact parent and tree, 17/17 regular paths, 14 identical blobs, 3 changes, 15/15 manifest")
    print("Manifest SHA-256", sha(expected.encode("ascii")))
    return data


def documents(repo, data):
    guide = data[PREFIX + "START_HERE.md"].decode()
    template = data[PREFIX + "templates/BOOTSTRAP_RETURN.md"].decode()
    protocol = data[PREFIX + "protocol/GENERIC_PROJECT_CONTROL_PROTOCOL.md"].decode()
    assert "Use the [outcome and applicability table in START_HERE §7]" in template
    for field in ("Project and entry route", "Outcome", "Decision, authority and effect", "Protocol reference",
                  "Formally adopted protocol", "Adoption checkpoint", "Scope-specific checkpoint",
                  "Observed control head", "Publication revision and readback", "Return and next route"):
        assert f"| {field} |" in template, field
    rows = {}
    for line in guide.splitlines():
        if line.startswith("| ") and len(line.split("|")) == 6:
            case, outcome, pin, pub = [part.strip() for part in line.split("|")[1:-1]]
            if outcome.startswith("`"):
                rows[outcome.strip("`")] = (case, pin, pub)
    oracle = {
        "PROJECT CONTROL BOOTSTRAP COMPLETE": ("effective C migration", "effective adoption checkpoint", "expected state"),
        "LIMITED ADOPTION COMPLETE": ("B limited", "reference pin and digest separately", "scope publication"),
        "NO ADOPTION": ("competent decision", "adoption checkpoint `N/A`", "without creating a control branch or commit"),
        "RECOVERY COMPLETE": ("read-only", "original adoption checkpoint", "Publication revision is `N/A`"),
        "RECONCILIATION COMPLETE": ("authorized reconciliation", "original adoption checkpoint", "expected state, new publication revision"),
        "PROPOSED": ("proposed", "no adoption or checkpoint", "no resulting revision"),
        "BOOTSTRAP BLOCKED": ("authority, ACK", "does not constitute no adoption", "retain UNKNOWN"),
    }
    assert rows.keys() == oracle.keys()
    for label, clauses in oracle.items():
        assert all(clause in part for clause, part in zip(clauses, rows[label])), (label, rows[label])
    assert "Apply this gate only to an actual authorized control write" in guide
    assert "STOP on semantic conflict" in guide and "Missing verification or ACK blocks" in guide
    assert "REPORT is a direct reply" in guide and "reject non-fast-forward destructive updates" in protocol
    assert "A local exception that weakens an invariant" in protocol

    links = 0
    for path, content in data.items():
        if not path.endswith(".md"):
            continue
        for link in re.findall(r"\]\(([^\s)]+)\)", content.decode()):
            if link.startswith("https://"):
                continue
            relative, _, fragment = link.partition("#")
            target = (repo / path).parent / unquote(relative) if relative else repo / path
            target = target.resolve().relative_to(repo).as_posix()
            assert target in data, (path, link)
            if fragment:
                headings = re.findall(r"^#{1,6}\s+(.+)$", data[target].decode(), re.M)
                slugs = {"".join(c for c in word.lower() if c.isalnum() or c in " _-").replace(" ", "-")
                         for word in headings}
                assert unquote(fragment) in slugs, (path, link)
            links += 1
    print(f"PASS documentary seven outcomes, return fields and {links} relative links/anchors")
    return guide, rows


def migrations_and_returns(root, out, outcomes):
    repo = root / "local-git"
    repo.mkdir()
    git(repo, "init", "-q")
    ref = "refs/heads/fixture-control"

    def revision(message, files, parent=None):
        if parent:
            git(repo, "read-tree", "--reset", "-u", parent)
        else:
            git(repo, "read-tree", "--empty")
        for name, data in files.items():
            (repo / name).write_text(data + "\n")
            git(repo, "add", "--", name)
        return git(repo, "commit-tree", git(repo, "write-tree"), "-m", message, *(("-p", parent) if parent else ()))

    def head():
        return git(repo, "for-each-ref", "--format=%(objectname)", ref) or "NOT ESTABLISHED (verified absence)"

    def place(new, expected, *, authority=True, ack=True, verified=True, dependent_unknown=False, fail=False):
        # This decision gate models the documented preconditions for the fixture.
        if not (authority and ack and verified) or dependent_unknown:
            return False
        git(repo, "update-ref", ref, new, expected, fail=fail)
        return not fail

    rows = []
    def record(case, outcome, reference, adopted, checkpoint, observed, published, scope, rationale):
        assert outcome in outcomes
        rows.append((case, outcome, reference, adopted, checkpoint, observed, published, scope, rationale))

    absent = head()
    assert absent.startswith("NOT ESTABLISHED")
    initialize = revision("A setup", {"PROCESS":"keep", "PROTOCOL":"old-pin"})
    assert not place(initialize, ZERO, authority=False) and head() == absent
    record("A missing grant", "BOOTSTRAP BLOCKED", "candidate", N_A, N_A, absent, N_A, N_A, "Missing authority. No ref created.")
    assert not place(initialize, ZERO, ack=False) and head() == absent
    record("A missing ACK", "BOOTSTRAP BLOCKED", "candidate", N_A, N_A, absent, N_A, N_A, "Grant present. Missing ACK. No ref created.")
    assert head() == absent
    assert place(initialize, ZERO)
    record("A initial adoption", "PROJECT CONTROL BOOTSTRAP COMPLETE", "old-pin", "old-pin", initialize, head(), initialize, N_A, "Actual authorized adoption checkpoint.")
    stale = revision("stale competing candidate", {"PROTOCOL":"competing"}, initialize)
    place(stale, ZERO, fail=True)
    assert head() == initialize
    record("A stale expectation", "BOOTSTRAP BLOCKED", "competing", "old-pin", initialize, head(), N_A, N_A, "Git rejected distinct candidate with stale expected absence.")
    # An existing-project process without a formal protocol pin.
    ref = "refs/heads/fixture-existing"
    existing = revision("B fixture", {"PROCESS":"existing approvals process"})
    assert place(existing, ZERO)
    assert not git(repo, "ls-tree", existing, "--", "PROTOCOL")
    target = root / "authorized-diagnostic-return.json"
    target.write_text(json.dumps({"decision":"Owner declines adoption", "reason":"existing process is sufficient",
                                  "observed_head":existing, "adopted_pin":None, "checkpoint":None}) + "\n")
    assert head() == existing and git(repo, "show", f"{head()}:PROCESS") == "existing approvals process"
    record("B competent no adoption", "NO ADOPTION", "evaluated candidate", N_A, N_A, head(), N_A, N_A, "Existing process and ref retained. Diagnostic record outside control.")
    record("B undecided", "PROPOSED", "candidate", N_A, N_A, head(), N_A, N_A, "No competent final disposition. No adoption claimed.")
    limited = revision("B limited", {"SCOPE":"use ledger only; separate mandate retains audit invariant"}, existing)
    place(limited, existing)
    assert git(repo, "show", f"{limited}:PROCESS") == "existing approvals process"
    assert not git(repo, "ls-tree", limited, "--", "PROTOCOL")
    record("B limited", "LIMITED ADOPTION COMPLETE", "reference-pin", N_A, N_A, head(), limited, limited, "No formal pin. Scoped record, exclusions and invariants preserved.")
    complete = revision("B full", {"PROTOCOL":"adopted-v1-pin","FROZEN":"old approved decision","EFFECT":"UNKNOWN"}, limited)
    place(complete, limited)
    record("B full", "PROJECT CONTROL BOOTSTRAP COMPLETE", "adopted-v1-pin", "adopted-v1-pin", complete, head(), complete, N_A, "Formal decision creates actual adoption checkpoint.")
    current = revision("Routine control record", {"ACTIVE":"assignment in progress"}, complete)
    place(current, complete)
    assert head() != complete and git(repo, "show", f"{head()}:EFFECT") == "UNKNOWN"
    record("C same pin recovery", "RECOVERY COMPLETE", "adopted-v1-pin", "adopted-v1-pin", complete, head(), N_A, N_A, "Read-only. Distinct current head. UNKNOWN stays open.")
    dependent = revision("Proposed dependent effect", {"EFFECT":"would reapply"}, current)
    assert not place(dependent, current, dependent_unknown=True) and head() == current
    record("C dependent effect", "BOOTSTRAP BLOCKED", "adopted-v1-pin", "adopted-v1-pin", complete, head(), N_A, N_A, "UNKNOWN blocks dependent effect. No ref movement.")
    reconcile = revision("C same pin authorized reconciliation", {"RECONCILIATION":"continue to block dependent effect"}, current)
    place(reconcile, current)
    assert git(repo, "show", f"{head()}:EFFECT") == "UNKNOWN"
    record("C same pin reconciliation", "RECONCILIATION COMPLETE", "adopted-v1-pin", "adopted-v1-pin", complete, head(), reconcile, N_A, "Authorized publication remains separate from original checkpoint.")
    migrated = revision("C effective changed pin", {"PROTOCOL":"adopted-v2-pin","MAPPING":"old checkpoint and pending effect retained"}, reconcile)
    place(migrated, reconcile)
    for path in ("FROZEN", "EFFECT", "ACTIVE"):
        assert git(repo, "rev-parse", f"{current}:{path}") == git(repo, "rev-parse", f"{head()}:{path}")
    git(repo, "merge-base", "--is-ancestor", complete, migrated)
    record("C changed pin migration", "PROJECT CONTROL BOOTSTRAP COMPLETE", "adopted-v2-pin", "adopted-v2-pin", migrated, head(), migrated, N_A, "New actual adoption checkpoint. Predecessor, active assignment and UNKNOWN intact.")
    columns = "case\toutcome\treference_pin\tformal_pin\tadoption_checkpoint\tobserved_head\tpublication_revision\tscope_checkpoint\tapplicability_rationale"
    (out/"RETURN_FIELD_MATRIX.tsv").write_text(columns + "\n" + "".join("\t".join(row) + "\n" for row in rows))
    print(f"PASS {len(rows)}/{len(rows)} synthetic outcome/field vectors with local Git observations")


def classification(guide, regression):
    allowed = re.findall(r"`([A-Z_]+)`", re.search("case-sensitive strings ([^.]+)", guide)[1])
    assert allowed == ["PUBLIC_CLEARED", "RESTRICTED"]
    missing = object()
    for kind, expected in [("PUBLIC_CLEARED", True), ("RESTRICTED", True), ("restricted", False),
                           ("INTERNAL", False), (missing, False), (9, False), (None, False)]:
        manual = isinstance(kind, str) and kind in allowed
        assert manual == expected
        message = regression["envelope"]()
        if kind is missing:
            message["artifacts"][0].pop("classification")
        else:
            message["artifacts"][0]["classification"] = kind
        try:
            structural = regression["check"](message) == "STRUCTURE_VALID_ONLY"
        except ValueError:
            structural = False
        assert structural == manual
    assert "authorized private custody and a safe locator" in guide
    assert "If no equivalent can satisfy a mandatory check, stop the affected effect" in guide
    def effect(value, destination, equivalent):
        if not equivalent:
            return "VERIFY_HOLD"
        if value == "RESTRICTED" and destination != "authorized private":
            return "CUSTODY_HOLD"
        return "ELIGIBLE_FOR_SEPARATE_AUTHORITY_CHECK"
    assert effect("RESTRICTED", "public", True) == "CUSTODY_HOLD"
    assert effect("RESTRICTED", "authorized private", True) == "ELIGIBLE_FOR_SEPARATE_AUTHORITY_CHECK"
    assert effect("PUBLIC_CLEARED", "authorized public", False) == "VERIFY_HOLD"
    assert effect("PUBLIC_CLEARED", "authorized public", True) == "ELIGIBLE_FOR_SEPARATE_AUTHORITY_CHECK"
    print("PASS 7/7 structural parity cases and 4/4 custody/tool vectors")


def main():
    import runpy

    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("repo", type=Path)
    parser.add_argument("out", type=Path)
    args = parser.parse_args()
    repo, out = args.repo.resolve(), args.out.resolve()
    assert repo not in (out, *out.parents)
    out.mkdir(parents=True, exist_ok=True)
    data = inventory(repo, out)
    guide, outcomes = documents(repo, data)
    with tempfile.TemporaryDirectory() as directory:
        root = Path(directory)
        migrations_and_returns(root, out, outcomes)
        tests = root / "tests"
        tests.mkdir()
        path = tests / "test_transfer_contract.py"
        assert git(repo, "rev-parse", f"{RD}:tests/test_transfer_contract.py") == LEGACY_TEST
        path.write_bytes(git(repo, "cat-file", "blob", LEGACY_TEST, text=False))
        (root / "bootstrap").symlink_to(repo / "bootstrap", target_is_directory=True)
        classification(guide, runpy.run_path(str(path)))
        with (out / "TRANSFER_REGRESSION.txt").open("w") as result:
            tested = subprocess.run([sys.executable, "-B", "-m", "unittest", "discover", "-s", str(tests), "-v"],
                                    stdout=result, stderr=subprocess.STDOUT)
        assert tested.returncode == 0 and "Ran 19 tests" in (out / "TRANSFER_REGRESSION.txt").read_text()
        print("PASS 19/19 historical transfer regressions using the candidate checker")
    assert not git(repo, "status", "--porcelain")


if __name__ == "__main__":
    main()
