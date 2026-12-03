---
name: branching
description: Use before creating, reusing or updating a branch or worktree, to find existing work, choose the base and name and clean up afterwards.
---

# Branching

Owns finding existing work, the branch base and name, and checkout reuse and cleanup.

- Search open PRs and unmerged remote branches for the same area before branching. A correction to existing work goes on the branch of the PR that owns it; separately requested work gets its own branch.
- Branch from the freshly fetched `origin/<default>`, resolving the default branch from the remote. When a reused branch is behind its base and clean, merge the base into the pushed branch.
- Name a branch `<type>/<kebab-name>` in lowercase, using the repository's existing types such as `feature/`, `fix/`, `refactor/`, `docs/` and `chore/`. Keep one casing per branch name.
- Create every worktree at `<repository root>/.worktrees/<name>` and list `/.worktrees/` in the clone's `.git/info/exclude`.
- Reuse a checkout only after its work is preserved and no writer, build or session is using it; check its branch and status before switching. Each worktree keeps its own checkout of the tracked agent guidance.
- Delete only provably dead branches: a merged or closed PR's branch, or one whose commits `git cherry` marks as already upstream (`git branch --merged` misses squash merges). Use `git branch -d`, and `-D` only after the content check. Keep branches a worktree holds or the repository names as persistent. Force-push only when the user asks.

```sh
git fetch origin --prune --quiet
default=$(gh repo view --json defaultBranchRef --jq .defaultBranchRef.name)
gh pr list --state open --author @me --search export --json number,headRefName,title
git branch -r --no-merged "origin/$default" --list '*export*'
git worktree add -b feature/csv-export .worktrees/csv-export "origin/$default"   # only when neither search found the work
```

## Check

Check that the work continues an existing branch or PR where one covers it, that a new branch starts from the
freshly fetched default branch and is named `<type>/<kebab-name>` in lowercase, that its worktree is under
`.worktrees/` inside the clone, and that only provably dead branches are deleted.
