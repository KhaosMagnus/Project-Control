"""Build an offline, byte-reproducible Project Control development candidate."""

import argparse
import hashlib
import os
from pathlib import Path, PurePosixPath
import re
import shutil
import stat
import subprocess
import sys
import tempfile
from zipfile import BadZipFile, ZIP_STORED, ZipFile, ZipInfo


SOURCE = PurePosixPath("bootstrap/successor")
ARCHIVE_ROOT = "PROJECT_CONTROL_BOOTSTRAP-dev-candidate"
ARCHIVE_NAME = f"{ARCHIVE_ROOT}.zip"
SIDECAR_NAME = f"{ARCHIVE_NAME}.sha256"
MANIFEST = "MANIFEST.sha256"
PAYLOAD = (
    "CHANGELOG.md",
    "MIGRATION.md",
    "PACKAGE_METADATA.md",
    "START_HERE.md",
    "VERSIONING_POLICY.md",
    "adapters/GITHUB_DEFAULT.md",
    "protocol/GENERIC_PROJECT_CONTROL_PROTOCOL.md",
    "templates/AUTHORIZATION_REQUEST.md",
    "templates/BOOTSTRAP_RETURN.md",
    "templates/INSTANCE_REGISTRY.md",
    "templates/PROJECT_STATE.md",
    "templates/REQUEST_LEDGER.md",
    "templates/ROLE_REGISTRY.md",
    "templates/TRANSFER_ENVELOPE.md",
    "transfer/validate_transfer.py",
)
DIRECTORIES = {
    parent.as_posix()
    for name in PAYLOAD
    for parent in PurePosixPath(name).parents
    if parent != PurePosixPath(".")
}
OID = re.compile(r"(?:[0-9a-f]{40}|[0-9a-f]{64})")
ZIP_TIME = (1980, 1, 1, 0, 0, 0)
ZIP_MODE = (stat.S_IFREG | 0o644) << 16


class BuildError(Exception):
    """Input or output does not satisfy the candidate build contract."""


def digest(content):
    return hashlib.sha256(content).hexdigest()


def git(repo, *args):
    result = subprocess.run(
        ["git", "--no-replace-objects", "-c", "core.fsmonitor=false", "-C", str(repo), *args],
        env={**os.environ, "GIT_NO_LAZY_FETCH": "1", "GIT_OPTIONAL_LOCKS": "0"},
        capture_output=True,
        check=False,
    )
    if result.returncode:
        detail = result.stderr.decode("utf-8", errors="replace").strip()
        raise BuildError(f"git {args[0]} failed: {detail}")
    return result.stdout


def explicit_path(path):
    path = Path(path)
    if ".." in path.parts:
        raise BuildError(f"traversal in path: {path}")
    return path.absolute()


def require_directory(path):
    for component in (*reversed(path.parents), path):
        if not stat.S_ISDIR(component.lstat().st_mode):
            raise BuildError(f"expected a real directory: {component}")


def verify_checkout(repo, revision):
    root = repo / SOURCE
    require_directory(root)
    status = git(
        repo, "status", "--porcelain=v1", "-z", "--no-renames",
        "--untracked-files=all", "--ignored=matching", "--", SOURCE.as_posix(),
    )
    if status:
        raise BuildError("payload checkout contains staged, modified, untracked or ignored paths")

    found = set()
    pending = [root]
    while pending:
        directory = pending.pop()
        for path in directory.iterdir():
            relative = path.relative_to(root).as_posix()
            mode = path.lstat().st_mode
            if relative in DIRECTORIES and stat.S_ISDIR(mode):
                pending.append(path)
            elif relative in PAYLOAD and stat.S_ISREG(mode):
                found.add(relative)
            else:
                raise BuildError(f"unexpected payload path or file type: {relative}")
    if found != set(PAYLOAD):
        raise BuildError(f"missing checkout payload: {sorted(set(PAYLOAD) - found)}")

    objects = git(repo, "ls-tree", "-r", "-t", "-z", f"{revision}:{SOURCE}")
    entries = {}
    expected = {name.encode("ascii"): (b"100644", b"blob") for name in PAYLOAD}
    expected.update((name.encode("ascii"), (b"040000", b"tree")) for name in DIRECTORIES)
    for record in objects.split(b"\0")[:-1]:
        metadata, path = record.split(b"\t", 1)
        mode, kind, oid = metadata.split(b" ")
        if path in entries or expected.get(path) != (mode, kind):
            raise BuildError(f"unexpected pinned path or mode: {os.fsdecode(path)}")
        entries[path] = oid
    if entries.keys() != expected.keys():
        raise BuildError("pinned tree does not contain the exact payload inventory")

    payload = {}
    for name in PAYLOAD:
        oid = entries[name.encode("ascii")].decode("ascii")
        pinned = git(repo, "cat-file", "blob", oid)
        if (root / name).read_bytes() != pinned:
            raise BuildError(f"checkout bytes differ from pinned blob: {name}")
        payload[name] = pinned
    return payload


def write_zip(path, members):
    with ZipFile(path, "x", compression=ZIP_STORED, allowZip64=False) as archive:
        for name, content in sorted(members.items()):
            info = ZipInfo(f"{ARCHIVE_ROOT}/{name}", ZIP_TIME)
            info.create_system = 3
            info.external_attr = ZIP_MODE
            archive.writestr(info, content)


def verify_output(output, members, archive_digest):
    path = output / ARCHIVE_NAME
    if digest(path.read_bytes()) != archive_digest:
        raise BuildError("ZIP digest changed on readback")
    expected_sidecar = f"{archive_digest}  {ARCHIVE_NAME}\n".encode("ascii")
    if (output / SIDECAR_NAME).read_bytes() != expected_sidecar:
        raise BuildError("invalid ZIP sidecar")
    expected_names = [f"{ARCHIVE_ROOT}/{name}" for name in sorted(members)]
    with ZipFile(path) as archive:
        if archive.comment or archive.namelist() != expected_names or archive.testzip() is not None:
            raise BuildError("invalid ZIP inventory, archive comment or CRC")
        for info in archive.infolist():
            if (
                info.date_time != ZIP_TIME
                or info.compress_type != ZIP_STORED
                or info.create_system != 3
                or info.external_attr != ZIP_MODE
                or info.comment
                or info.extra
                or info.flag_bits
            ):
                raise BuildError(f"invalid ZIP entry metadata: {info.filename}")
            relative = info.filename.removeprefix(f"{ARCHIVE_ROOT}/")
            if archive.read(info) != members[relative]:
                raise BuildError(f"ZIP entry differs on readback: {relative}")


def build(repo, revision, output):
    repo = explicit_path(repo)
    output = explicit_path(output)
    require_directory(repo)
    require_directory(output.parent)
    if any(parent.samefile(repo) for parent in (output.parent, *output.parents[1:])):
        raise BuildError("output must be outside the source checkout")
    if os.path.lexists(output):
        raise BuildError(f"output directory already exists: {output}")
    if not OID.fullmatch(revision):
        raise BuildError("revision must be a full lowercase Git commit ID")
    top = Path(os.fsdecode(git(repo, "rev-parse", "--show-toplevel").rstrip(b"\n")))
    if not top.samefile(repo) or git(repo, "cat-file", "-t", revision) != b"commit\n":
        raise BuildError("expected a checkout root and an exact commit object")

    payload = verify_checkout(repo, revision)
    manifest = "".join(f"{digest(payload[name])}  {name}\n" for name in sorted(payload)).encode("utf-8")
    members = {**payload, MANIFEST: manifest}
    with tempfile.TemporaryDirectory(prefix=".pcm-build-", dir=output.parent) as temporary:
        stage = Path(temporary)
        write_zip(stage / ARCHIVE_NAME, members)
        archive_digest = digest((stage / ARCHIVE_NAME).read_bytes())
        (stage / SIDECAR_NAME).write_bytes(f"{archive_digest}  {ARCHIVE_NAME}\n".encode("ascii"))
        verify_output(stage, members, archive_digest)

        output.mkdir()
        created_files = []
        try:
            for name in (ARCHIVE_NAME, SIDECAR_NAME):
                with (stage / name).open("rb") as source, (output / name).open("xb") as target:
                    created_files.append(output / name)
                    shutil.copyfileobj(source, target)
            verify_output(output, members, archive_digest)
        except (OSError, BuildError, BadZipFile):
            # Remove only the files that were successfully created by this invocation.
            for path in created_files:
                path.unlink()
            output.rmdir()
            raise
    return archive_digest, digest(manifest)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--repo", type=Path, default=Path.cwd(), help="checkout root (default: cwd)")
    parser.add_argument("--revision", required=True, help="complete immutable Git commit ID")
    parser.add_argument("--output", required=True, type=Path, help="new directory outside the checkout")
    args = parser.parse_args()
    try:
        zip_digest, manifest_digest = build(args.repo, args.revision, args.output)
    except (BuildError, OSError, BadZipFile) as exc:
        print(f"BUILD FAILED: {exc}", file=sys.stderr)
        return 1
    print(f"source {args.revision}")
    print(f"payload files {len(PAYLOAD)}")
    print(f"manifest sha256 {manifest_digest}")
    print(f"zip sha256 {zip_digest}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
