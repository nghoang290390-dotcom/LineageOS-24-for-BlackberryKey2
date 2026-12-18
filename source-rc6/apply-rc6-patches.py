#!/usr/bin/env python3
import os
import sys
import json
import hashlib
import pathlib
import subprocess as sp
import tempfile

root = pathlib.Path.cwd()
folder = pathlib.Path(__file__).resolve().parent / "patches"

items = json.loads(
    (folder / "patch-manifest.json").read_text()
)

def git(p, *args, env=None):
    return sp.check_output(
        ["git", "-C", str(p), *args],
        text=True, env=env
    ).strip()

# Validate every project before changing any worktree.
for x in items:
    p = root / x["path"]
    patch = folder / x["patch"]

    assert hashlib.sha256(
        patch.read_bytes()
    ).hexdigest() == x["sha256"]

    assert git(p, "rev-parse", "HEAD") == x["base_commit"]
    assert not git(p, "status", "--porcelain")

    with tempfile.TemporaryDirectory() as tmp:
        env = os.environ.copy()
        env["GIT_INDEX_FILE"] = str(
            pathlib.Path(tmp) / "index"
        )

        git(p, "read-tree", x["base_commit"], env=env)
        git(p, "apply", "--cached", "--binary",
            str(patch), env=env)

        assert git(
            p, "write-tree", env=env
        ) == x["tree"]

    print("PREFLIGHT_PASS", x["path"])

if "--apply" not in sys.argv:
    print("All patches validated. Use --apply to apply.")
    sys.exit(0)

for x in items:
    p = root / x["path"]

    git(p, "apply", "--index", "--binary",
        str(folder / x["patch"]))

    assert git(p, "write-tree") == x["tree"]

    print("EXACT_TREE_MATCH", x["path"])
