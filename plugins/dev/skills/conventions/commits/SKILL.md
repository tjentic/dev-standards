---
name: commits
description: Use when staging, committing or pushing, for commit cadence, what to stage, message style and when to push.
---

# Commits

Owns commit cadence, staging, messages, and when and how to push.

## Agreed

- Commit each verified chunk of authorized work without asking. Never commit on the default branch. Why:
  uncommitted work is lost to a checkout or restore, and a later `git add -A` sweeps it into an unrelated
  change. Source: TJ Agents committing contract.
- Stage by explicit pathspec, one commit per coherent change; use `git add -A` only when the whole tree is
  one change. Leave scratch logs, build output, editor or agent state and stray lockfiles untracked, and say
  what you left. Source: TJ Agents commit operation.
- Never stage a path Git ignores, including with `git add -f`. If an ignored file belongs in the commit, ask
  first. Source: TJ Agents committing contract.
- Write an imperative subject of about 72 characters in the style of the repository's `git log`, and a body
  that explains why and any consequence the diff does not show. Use real newlines, never a literal `\n`.
  Attribution trailers follow the harness and the repository. Source: TJ Agents commit operation.
- Never pass `--no-verify` or bypass signing; fix what the hook reports. Source: TJ Agents commit operation.
- Push only a stable candidate that needs CI, a handoff or a published checkpoint. Batch related fixes into
  one push and never push bookkeeping alone. Why: two record-only PRs cost a full review and CI cycle each.
  Source: TJ Agents committing contract and validation-efficiency findings.
- A push is done when the remote branch, and an open PR's head, equal the local head. When the remote has
  new commits, rebase only unpushed work and stop if the conflicts are unclear. Never `--force` or
  `--force-with-lease` unless the user asks. Report an authentication failure instead of retrying it.
  Source: TJ Agents push operation.

```sh
git check-ignore -v .claude/settings.local.json   # any output: leave the file unstaged
git add src/export.py tests/test_export.py
git commit -m "Quote CSV fields that contain commas" -m "Titles with commas split into extra columns."
git push -u origin feature/csv-export
test "$(git rev-parse origin/feature/csv-export)" = "$(git rev-parse HEAD)"
```

## Check

When a chunk of work passes its checks, commit and push it as described.
