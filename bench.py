#!/usr/bin/env python3
"""bench.py prepare TASK DIR | grade TASK DIR

prepare: puts the repo as it was before the task in DIR, without its history or its remote.
grade:   puts the hidden tests, from the repo's own fix, into a copy of DIR's last commit and runs the task's checks.
         Exit 0 when all pass.
"""

import json
import re
import subprocess
import sys
import tempfile
from pathlib import Path

TASKS = Path(__file__).resolve().parent / "tasks"
RUST_TESTS = re.compile(r"^#\[cfg\(test\)\]\s*\n\s*(?:pub(?:\([a-z]+\))?\s+)?mod tests", re.M)
STEP_TIMEOUT_S = 3600


def run(*cmd, cwd):
    subprocess.run(cmd, cwd=cwd, check=True)


def snapshot(url, commit, dest):
    """The files of one commit, without a link to the commits after it."""
    dest.mkdir(parents=True)
    run("git", "init", "-q", "-b", "main", cwd=dest)
    run("git", "fetch", "-q", "--depth=1", url, commit, cwd=dest)
    run("git", "checkout", "-q", "FETCH_HEAD", "--", ".", cwd=dest)
    (dest / ".git/FETCH_HEAD").unlink()


def siblings(task, dest):
    """Repos the build reads as ../NAME."""
    for url in task.get("siblings", []):
        side = dest.parent / url.rsplit("/", 1)[1]
        if not side.exists():
            run("git", "clone", "-q", "--depth=1", url, str(side), cwd=dest)


def prepare(task, dest):
    carved = task.get("carve")
    snapshot(task["repo"], task["fix"] if carved else task["parent"], dest)
    for path in [*carved, *task["hidden"]] if carved else []:
        (dest / path).unlink(missing_ok=True)
    run("git", "add", "-A", cwd=dest)
    run("git", "commit", "-q", "-m", task.get("carve_message", "Start"), cwd=dest)
    siblings(task, dest)
    print((TASKS / task["id"] / "brief.md").read_text())


def splice(path, fixed):
    """Rust unit tests live in the file they test, so only the test module is replaced."""
    wanted = RUST_TESTS.search(fixed)
    if wanted is None:
        raise SystemExit(f"The fixed version of {path} has no test module")
    text = path.read_text() if path.exists() else ""
    own = RUST_TESTS.search(text)
    path.write_text((text[: own.start()] if own else text.rstrip() + "\n\n") + fixed[wanted.start() :])


def grade(task, work):
    with tempfile.TemporaryDirectory() as tmp:
        copy, fixed = Path(tmp) / "work", Path(tmp) / "fixed"
        snapshot(task["repo"], task["fix"], fixed)
        run("git", "clone", "-q", str(work), str(copy), cwd=tmp)
        siblings(task, copy)
        for path in task["hidden"]:
            (copy / path).parent.mkdir(parents=True, exist_ok=True)
            (copy / path).write_bytes((fixed / path).read_bytes())
        for path in task.get("splice", []):
            splice(copy / path, (fixed / path).read_text())
        for command in task.get("setup", []):
            run("bash", "-c", command, cwd=copy)
        failed = []
        for step in [*task["gate"], task["grade"]]:
            code = subprocess.run(["bash", "-c", step["cmd"]], cwd=copy, timeout=step.get("timeout", STEP_TIMEOUT_S)).returncode
            print(f"{step['name']}: {'passed' if code == 0 else f'failed ({code})'}", flush=True)
            if code:
                failed.append(step["name"])
    return 1 if failed else 0


def main():
    if len(sys.argv) != 4 or sys.argv[1] not in ("prepare", "grade"):
        raise SystemExit(__doc__)
    command, name, folder = sys.argv[1:]
    task = json.loads((TASKS / name / "task.json").read_text())
    return {"prepare": prepare, "grade": grade}[command](task, Path(folder).resolve())


if __name__ == "__main__":
    sys.exit(main())
