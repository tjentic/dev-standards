---
name: commits
description: Use when staging, committing or pushing, for commit cadence, what to stage, message style and when to push.
---

# Commits

Owns commit cadence, staging, messages, and when and how to push.

- Commit each verified chunk of authorized work without asking, on a branch other than the default.
- Stage by explicit pathspec, one commit per coherent change; use `git add -A` only when the whole tree is one change. Leave scratch logs, build output, editor or agent state and stray lockfiles untracked, and say what you left.
- Stage only paths Git tracks or does not ignore; if an ignored file belongs in the commit, ask first.
- Write an imperative subject of about 72 characters in the style of the repository's `git log`, and a body that explains why and any consequence the diff does not show. Use real newlines. Attribution trailers follow the harness and the repository.
- Fix what a hook reports; keep verification and signing on.
- Push only a stable candidate that needs CI, a handoff or a published checkpoint, batching related fixes into one push.
- A push is done when the remote branch, and an open PR's head, equal the local head. When the remote has new commits, rebase only unpushed work and stop if the conflicts are unclear. Force-push only when the user asks. Report an authentication failure instead of retrying it.

```sh
git check-ignore -v .claude/settings.local.json   # any output: leave the file unstaged
git add src/export.py tests/test_export.py
git commit -m "Quote CSV fields that contain commas" -m "Titles with commas split into extra columns."
git push -u origin feature/csv-export
test "$(git rev-parse origin/feature/csv-export)" = "$(git rev-parse HEAD)"
```

## Check

When a chunk of work passes its checks, commit and push it as described.
