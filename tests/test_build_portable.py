from pathlib import Path
import os
import runpy
import subprocess
import sys
import tempfile
import unittest
from unittest.mock import patch
from zipfile import ZipFile


REPO = Path(__file__).resolve().parents[1]
TOOL = REPO / "tools/build_portable.py"
BUILD = runpy.run_path(str(TOOL))


class BuildTest(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.sandbox = Path(temp.name).resolve()
        self.repo = self.sandbox / "source"
        self.repo.mkdir()
        self.output = self.sandbox / "output"
        self.root = self.repo / BUILD["SOURCE"]
        self.git("init", "-q")
        self.git("config", "user.name", "Synthetic Builder Fixture")
        self.git("config", "user.email", "fixture@example.invalid")
        self.git("config", "core.autocrlf", "false")
        for name in BUILD["PAYLOAD"]:
            path = self.root / name
            path.parent.mkdir(exist_ok=True, parents=True)
            path.write_bytes(f"fixture {name}\n".encode())
        self.pin = self.commit()

    def git(self, *args):
        return subprocess.check_output(["git", "-C", str(self.repo), *args]).decode().strip()

    def commit(self):
        self.git("add", "-A")
        self.git("commit", "-qm", "Synthetic fixture")
        return self.git("rev-parse", "HEAD")

    def run_build(self, *, pin=None, output=None):
        return BUILD["build"](self.repo, pin or self.pin, output or self.output)

    def assert_build_fails(self, match, *, pin=None):
        with self.assertRaisesRegex(BUILD["BuildError"], match):
            self.run_build(pin=pin)
        self.assertFalse(self.output.exists())

    def test_two_independent_outputs_and_manifest(self):
        self.assertEqual(BUILD["ARCHIVE_ROOT"], "PROJECT_CONTROL_BOOTSTRAP-v2.0.0")
        self.assertEqual(BUILD["ARCHIVE_NAME"], "PROJECT_CONTROL_BOOTSTRAP-v2.0.0.zip")
        self.assertEqual(BUILD["SIDECAR_NAME"], "PROJECT_CONTROL_BOOTSTRAP-v2.0.0.zip.sha256")
        other = self.sandbox / "second"
        digest, manifest_digest = self.run_build()
        self.assertEqual(self.run_build(output=other), (digest, manifest_digest))
        for name in (BUILD["ARCHIVE_NAME"], BUILD["SIDECAR_NAME"]):
            self.assertEqual((self.output / name).read_bytes(), (other / name).read_bytes())
        with ZipFile(self.output / BUILD["ARCHIVE_NAME"]) as archive:
            root = BUILD["ARCHIVE_ROOT"]
            expected = {name: (self.root / name).read_bytes() for name in BUILD["PAYLOAD"]}
            self.assertEqual(archive.namelist(), [f"{root}/{name}" for name in sorted([*expected, BUILD["MANIFEST"]])])
            actual_manifest = archive.read(f"{root}/{BUILD['MANIFEST']}")
            self.assertEqual(BUILD["digest"](actual_manifest), manifest_digest)
            self.assertEqual(actual_manifest.decode().splitlines(), [
                f"{BUILD['digest'](content)}  {name}" for name, content in sorted(expected.items())
            ])
            self.assertIsNone(archive.testzip())
            for name, content in expected.items():
                self.assertEqual(archive.read(f"{root}/{name}"), content)
        self.assertEqual(
            (self.output / BUILD["SIDECAR_NAME"]).read_text(),
            f"{BUILD['digest']((self.output / BUILD['ARCHIVE_NAME']).read_bytes())}  {BUILD['ARCHIVE_NAME']}\n",
        )

    def test_outside_payload_ignored(self):
        (self.repo / "tools").mkdir()
        (self.repo / "tools/untracked.txt").write_text("outside payload")
        self.run_build()

    def test_requires_immutable_commit_not_ref_or_abbreviation(self):
        for pin in ("HEAD", self.pin[:12], self.git("rev-parse", "HEAD^{tree}")):
            with self.subTest(pin=pin):
                self.assert_build_fails("full lowercase|exact commit", pin=pin)

    def test_rejects_checkout_with_committed_bytes_from_other_revision(self):
        (self.root / "CHANGELOG.md").write_text("other revision")
        self.commit()
        self.assert_build_fails("differ from pinned blob")

    def test_rejects_staged_modified_and_untracked_payload(self):
        path = self.root / "CHANGELOG.md"
        path.write_text("dirty")
        self.assert_build_fails("payload checkout")
        self.git("add", str(path))
        self.assert_build_fails("payload checkout")
        self.git("restore", "--staged", "--worktree", str(path))
        (self.root / "extra").write_text("extra")
        self.assert_build_fails("payload checkout")

    def test_rejects_ignored_file_and_empty_directory(self):
        (self.repo / ".git/info/exclude").write_text("ignored-file\n")
        ignored = self.root / "ignored-file"
        ignored.write_text("ignored")
        self.assert_build_fails("payload checkout")
        ignored.unlink()
        (self.root / "empty-dir").mkdir()
        self.assert_build_fails("unexpected payload path")

    def test_rejects_pinned_extra_missing_and_case_collision(self):
        for name in ("extra.md", "changelog.md", None):
            with self.subTest(name=name):
                path = self.root / (name or "CHANGELOG.md")
                if name and path.exists():
                    continue
                if name:
                    path.write_text("extra path")
                else:
                    path.unlink()
                pin = self.commit()
                self.assert_build_fails("unexpected payload path|missing checkout payload", pin=pin)
                self.git("reset", "--hard", self.pin)

    def test_rejects_extra_or_nonregular_entry_in_pin_with_clean_checkout(self):
        extra = self.root / "extra.md"
        extra.touch()
        extra_pin = self.commit()
        self.git("reset", "--hard", self.pin)
        self.assert_build_fails("unexpected pinned path or mode: extra.md", pin=extra_pin)

        altered = self.root / "CHANGELOG.md"
        self.git("update-index", "--chmod=+x", str(altered))
        self.git("commit", "-qm", "Different pinned file mode")
        mode_pin = self.git("rev-parse", "HEAD")
        self.git("reset", "--hard", self.pin)
        self.assert_build_fails("unexpected pinned path or mode: CHANGELOG.md", pin=mode_pin)

    def symlink(self, path, target, *, directory=False):
        try:
            path.symlink_to(target, target_is_directory=directory)
        except (OSError, NotImplementedError):
            self.skipTest("fixture cannot create symlinks")

    def test_rejects_file_and_intermediate_symlinks(self):
        source = self.root / "CHANGELOG.md"
        source.unlink()
        self.symlink(source, self.root / "MIGRATION.md")
        self.assert_build_fails("payload checkout|unexpected payload path")
        self.git("restore", str(source))

        templates = self.root / "templates"
        relocated = self.sandbox / "real-templates"
        templates.rename(relocated)
        self.symlink(templates, relocated, directory=True)
        self.assert_build_fails("payload checkout|unexpected payload path")

    def test_rejects_symlink_in_output_parent(self):
        target = self.sandbox / "real-output-parent"
        target.mkdir()
        alias = self.sandbox / "output-alias"
        self.symlink(alias, target, directory=True)
        with self.assertRaisesRegex(BUILD["BuildError"], "real directory"):
            self.run_build(output=alias / "new")
        self.assertEqual(list(target.iterdir()), [])

    def test_rejects_existing_output_and_checkout_destination(self):
        self.output.mkdir()
        marker = self.output / "sentinel.txt"
        marker.write_text("keep")
        with self.assertRaisesRegex(BUILD["BuildError"], "already exists"):
            self.run_build()
        self.assertEqual(marker.read_text(), "keep")
        with self.assertRaisesRegex(BUILD["BuildError"], "outside the source checkout"):
            self.run_build(output=self.repo / "dist")
        self.assertFalse((self.repo / "dist").exists())

    def test_rejects_traversal_in_output(self):
        with self.assertRaisesRegex(BUILD["BuildError"], "traversal"):
            self.run_build(output=self.repo / ".." / "output")

    @unittest.skipUnless(hasattr(os, "mkfifo"), "requires POSIX FIFO support")
    def test_rejects_nonregular_payload(self):
        path = self.root / "CHANGELOG.md"
        path.unlink()
        os.mkfifo(path)
        self.assert_build_fails("payload checkout|unexpected payload path")

    def test_failed_promoted_output_readback_removes_created_files(self):
        verify = BUILD["verify_output"]

        def fail_on_destination(path, members, digest):
            if path == self.output:
                raise BUILD["BuildError"]("fixture readback failure")
            verify(path, members, digest)

        with patch.dict(BUILD["build"].__globals__, {"verify_output": fail_on_destination}):
            self.assert_build_fails("fixture readback failure")
        self.assertEqual(set(self.sandbox.iterdir()), {self.repo})

    def test_cli_failure_is_nonzero_and_creates_no_output(self):
        result = subprocess.run(
            [sys.executable, str(TOOL), "--repo", str(self.repo), "--revision", "HEAD", "--output", str(self.output)],
            capture_output=True,
            text=True,
            check=False,
        )
        self.assertEqual(result.returncode, 1)
        self.assertIn("BUILD FAILED", result.stderr)
        self.assertFalse(self.output.exists())
