#!/usr/bin/env python3
"""Fingerprint working files and the Git index for development verification."""

from __future__ import annotations

import argparse
import hashlib
import json
import os
from pathlib import Path
import stat
import subprocess
import sys


SCHEMA = "aiws-dev-state/v1"


def git(repo: Path, *args: str) -> bytes:
    command = ["git", "--no-optional-locks", "--literal-pathspecs", "-C", str(repo), *args]
    result = subprocess.run(command, capture_output=True, check=False)
    if result.returncode:
        message = result.stderr.decode("utf-8", errors="replace").strip()
        raise ValueError(message or f"git {args[0]} returned {result.returncode}")
    return result.stdout


def commit(repo: Path, revision: str) -> str:
    return git(repo, "rev-parse", "--verify", "--end-of-options", f"{revision}^{{commit}}").strip().decode("ascii")


def scope_paths(paths: list[str]) -> list[str]:
    scope = set()
    for name in paths:
        path = Path(name)
        if path.anchor or ".." in path.parts:
            raise ValueError(f"Expected a path relative to the repository root: {name}")
        scope.add(path.as_posix())
    return sorted(scope or {"."})


def worktree_entry(root: Path, name: bytes, gitlinks: set[bytes]) -> bytes:
    if name in gitlinks:
        return b"gitlink"
    path = root / os.fsdecode(name)
    if not path.parent.resolve().is_relative_to(root):
        raise ValueError(f"File resolves outside the repository through a parent directory: {path}")
    try:
        original = path.lstat()
    except FileNotFoundError:
        return b"missing"
    if path.is_symlink():
        return b"link:" + os.fsencode(os.readlink(path))
    if stat.S_ISDIR(original.st_mode):
        return b"directory"
    if not stat.S_ISREG(original.st_mode):
        raise ValueError(f"Cannot fingerprint a special file: {path}")
    with path.open("rb") as file:
        digest = hashlib.sha256()
        for chunk in iter(lambda: file.read(1024 * 1024), b""):
            digest.update(chunk)
        end = os.fstat(file.fileno())
    observed = (original.st_dev, original.st_ino, original.st_size, original.st_mtime_ns, original.st_mode)
    completed = (end.st_dev, end.st_ino, end.st_size, end.st_mtime_ns, end.st_mode)
    if observed != completed:
        raise ValueError(f"File changed during capture: {path}")
    mode = b"exec:" if original.st_mode & stat.S_IXUSR else b"file:"
    return mode + digest.digest()


def capture(repo: Path, paths: list[str], base: str | None) -> dict:
    root = Path(os.fsdecode(git(repo, "rev-parse", "--show-toplevel").rstrip(b"\r\n"))).resolve()
    scope = scope_paths(paths)
    head = commit(root, "HEAD")
    baseline = commit(root, base) if base is not None else head
    branch = git(root, "rev-parse", "--abbrev-ref", "HEAD").rstrip(b"\r\n").decode("utf-8", errors="replace")
    index_args = ("ls-files", "--stage", "-z", "--", *scope)
    untracked_args = ("ls-files", "--others", "--exclude-standard", "-z", "--", *scope)
    index = git(root, *index_args)
    untracked = git(root, *untracked_args)
    tracked_names, gitlinks = set(), set()
    for entry in index.split(b"\0"):
        if entry:
            metadata, name = entry.split(b"\t", 1)
            tracked_names.add(name)
            if metadata.startswith(b"160000 "):
                gitlinks.add(name)
    other_names = set(untracked.split(b"\0")) - {b""}
    working_names = tracked_names | other_names
    for selected in scope:
        path = os.fsencode(selected)
        if selected == "." or path in working_names or any(
            name.startswith(path + b"/") for name in working_names
        ):
            continue
        if not git(root, "ls-tree", "--name-only", "-z", baseline, "--", selected):
            raise ValueError(f"Path matches no captured files or baseline entry: {selected}")
    worktree = hashlib.sha256()
    for name in sorted(working_names):
        entry = worktree_entry(root, name, gitlinks)
        for value in (name, entry):
            worktree.update(len(value).to_bytes(8, "big"))
            worktree.update(value)
    if (index, untracked, head) != (git(root, *index_args), git(root, *untracked_args), commit(root, "HEAD")):
        raise ValueError("Repository changed during capture. Run the capture again.")
    state = {
        "schema": SCHEMA,
        "repo": str(root),
        "branch": branch,
        "head": head,
        "base": baseline,
        "paths": scope,
        "tracked_files": len(tracked_names),
        "untracked_files": len(other_names),
        "submodules": len(gitlinks),
        "index_sha256": hashlib.sha256(index).hexdigest(),
        "worktree_sha256": worktree.hexdigest(),
    }
    fingerprint = json.dumps(state, ensure_ascii=True, sort_keys=True).encode("ascii")
    return {**state, "fingerprint": hashlib.sha256(fingerprint).hexdigest()}


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--repo", type=Path, default=Path.cwd(), help="checkout to examine")
    parser.add_argument("--base", help="review baseline commit or ref")
    parser.add_argument("--path", action="append", default=[], help="literal path relative to Git root (repeatable)")
    parser.add_argument("--compare", type=Path, help="saved JSON snapshot to compare with the current state")
    args = parser.parse_args()
    try:
        current = capture(args.repo, args.path, args.base)
        if args.compare is not None:
            saved = json.loads(args.compare.read_bytes())
            if not isinstance(saved, dict) or saved.get("schema") != SCHEMA or not saved.get("fingerprint"):
                raise ValueError(f"Invalid {SCHEMA} snapshot: {args.compare}")
            current["matches"] = current["fingerprint"] == saved["fingerprint"]
        print(json.dumps(current, indent=2))
        return 1 if current.get("matches") is False else 0
    except (OSError, ValueError) as error:
        print(f"capture_dev_state: {error}", file=sys.stderr)
        return 2


if __name__ == "__main__":
    raise SystemExit(main())
