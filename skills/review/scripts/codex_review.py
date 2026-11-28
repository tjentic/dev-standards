"""Run one native Codex review from the target checkout."""

import argparse
import json
import os
import re
import subprocess
import sys
from pathlib import Path


def git(*args: str) -> str:
    result = subprocess.run(
        ["git", "--no-optional-locks", *args],
        capture_output=True,
        check=True,
        timeout=30,
    )
    return result.stdout.decode("utf-8").rstrip("\n")


def verify_checkout(head: str) -> None:
    if git("rev-parse", "HEAD") != head or git("status", "--porcelain", "-uall"):
        raise ValueError(f"committed review needs a clean checkout at {head}")


def native_target(
    commits: list[str], paths: list[str], *, staged: bool = False
) -> list[str]:
    if any(not re.fullmatch(r"(?:[0-9a-f]{40}|[0-9a-f]{64})", sha) for sha in commits):
        raise ValueError("resolve the comparison to full commit IDs first")
    if commits:
        verify_checkout(commits[-1])
    if len(commits) == 2:
        base, head = commits
        if not paths:
            ancestor = subprocess.run(
                ["git", "merge-base", "--is-ancestor", base, head],
                check=False,
                timeout=30,
            )
            if ancestor.returncode == 0:
                return ["--base", base]
            if ancestor.returncode != 1:
                ancestor.check_returncode()
        target = f"the exact two-endpoint diff from {base} to {head}"
    elif commits:
        if not paths:
            return ["--commit", commits[0]]
        target = f"the changes introduced by commit {commits[0]}"
    elif staged:
        target = "only the staged diff (git diff --cached)"
    else:
        if not paths:
            return ["--uncommitted"]
        target = "the staged, unstaged and untracked working changes"
    prompt = f"Review {target}."
    if paths:
        prompt += (
            f" Review only these literal worktree-relative paths: {json.dumps(paths)}."
        )
    return [prompt]


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    group = parser.add_mutually_exclusive_group(required=True)
    group.add_argument("--range", nargs=2, metavar=("BASE", "HEAD"))
    group.add_argument("--commit")
    group.add_argument("--uncommitted", action="store_true")
    group.add_argument("--staged", action="store_true")
    parser.add_argument("paths", nargs="*")
    args = parser.parse_args()
    commits = args.range or ([args.commit] if args.commit else [])
    try:
        if git("rev-parse", "--show-prefix"):
            raise ValueError("run from the target worktree root")
        target = native_target(commits, args.paths, staged=args.staged)
        command = ["codex", "-s", "read-only"]
        package = Path(__file__).resolve().parents[3]
        home = Path(os.environ.get("CODEX_HOME") or Path.home() / ".codex")
        if package.parent.parent.parent == (home / "plugins/cache").resolve():
            identity = f"{package.parent.name}@{package.parents[1].name}"
            # Codex treats quotes in a dotted CLI override as literal key characters.
            command.extend(["-c", f"plugins.{identity}.enabled=false"])
        command.extend(["review", *target])
        print(f"Running {json.dumps(command)}", file=sys.stderr, flush=True)
        result = subprocess.run(command, check=False)
        if commits and result.returncode == 0:
            verify_checkout(commits[-1])
    except (ValueError, OSError, subprocess.SubprocessError) as error:
        print(f"Native Codex review incomplete: {error}", file=sys.stderr)
        return 1
    return result.returncode


if __name__ == "__main__":
    raise SystemExit(main())
