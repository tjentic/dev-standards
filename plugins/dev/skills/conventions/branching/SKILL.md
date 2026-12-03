---
name: branching
description: Use before creating, reusing or updating a branch or worktree, to find existing work, choose the base and name and clean up afterwards.
---

# Branching

Owns finding existing work, the branch base and name, and checkout reuse and cleanup.

- Search open PRs and unmerged remote branches for the same area before branching. A correction to existing work goes on the branch of the PR that owns it; separately requested work gets its own branch.
- Branch from the freshly fetched `origin/<default>`, resolving the default branch from the remote. When a reused branch is behind its base and clean, merge the base; never rebase pushed history.
- Name a branch `<type>/<kebab-name>` in lowercase, using the repository's existing types such as `feature/`, `fix/`, `refactor/`, `docs/` and `chore/`. Keep one casing per branch name.
- Create every worktree at `<repository root>/.worktrees/<name>` and list `/.worktrees/` in the clone's `.git/info/exclude`.
- Reuse a checkout only after its work is preserved and no writer, build or session is using it; check its branch and status before switching. Untracked agent guidance is never copied or linked into a worktree.
- Delete only provably dead branches: a merged or closed PR's branch, or one whose commits `git cherry` marks as already upstream (`git branch --merged` misses squash merges). Use `git branch -d`, and `-D` only after the content check. Keep branches a worktree holds or the repository names as persistent, and never force-push to tidy history.

```sh
git fetch origin --prune --quiet
default=$(gh repo view --json defaultBranchRef --jq .defaultBranchRef.name)
gh pr list --state open --author @me --search export --json number,headRefName,title
git branch -r --no-merged "origin/$default" --list '*export*'
git worktree add -b feature/csv-export .worktrees/csv-export "origin/$default"   # only when neither search found the work
```
