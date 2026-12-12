---
name: branching
description: Use when creating, switching to, updating, reusing or deleting a branch or worktree, or starting work that needs one, to find existing work and choose the base and name.
---

# Branching

Owns finding existing work, the branch base and name, and checkout reuse and cleanup.

- Before branching, search open PRs and unmerged remote branches for the same area. Put a correction to existing work on its PR's branch, and separately requested work on its own.
- Branch from the freshly fetched `origin/<default>`, resolving the default from the remote. Merge the base into a reused branch that is clean and behind it.
- Name a branch `<type>/<kebab-name>` in lowercase, with the repository's existing types such as `feature/`, `fix/`, `refactor/`, `docs/` and `chore/`.
- Create every worktree at `<repository root>/.worktrees/<name>`, with `/.worktrees/` in the clone's `.git/info/exclude`.
- Reuse a checkout only once its work is preserved and no writer, build or session uses it, checking its branch and status first. A worktree takes agent guidance only from its own tracked checkout.
- Delete only provably dead branches: a merged or closed PR's, or one whose commits `git cherry` shows upstream, since `git branch --merged` misses squash merges. Use `git branch -d`, and `-D` only after that content check. Keep branches a worktree holds or the repository names as persistent.

```sh
git fetch origin --prune --quiet
default=$(gh repo view --json defaultBranchRef --jq .defaultBranchRef.name)
gh pr list --state open --search export --json number,headRefName,title
git branch -r --no-merged "origin/$default" --list '*export*'
git worktree add -b feature/csv-export .worktrees/csv-export "origin/$default"   # neither search found the work
```

## Check

Check that work continues the branch or PR that covers it, a new branch starts from the fresh default as a lowercase `<type>/<kebab-name>` in `.worktrees/`, and only provably dead branches are deleted.
