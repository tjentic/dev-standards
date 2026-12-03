---
name: branching
description: Use before creating, reusing or updating a branch or worktree, to find existing work, choose the base and name and clean up afterwards.
---

# Branching

Owns finding existing work, the branch base and name, and checkout reuse and cleanup.

## Agreed

- Continue existing work before starting new work. Before branching, search open PRs and unmerged remote
  branches for the same area. A correction to existing work goes on the branch of the PR that owns it;
  separately requested work with its own outcome gets its own branch. Why: a fresh branch reinvents work that
  is already in review. Source: TJ Agents branching policy.
- Branch from the freshly fetched `origin/<default>`, resolving the default branch from the remote, never
  from a local `main`. When a reused branch is behind its base and clean, merge the base; do not rebase
  history that has been pushed. Why: a stale local base builds green against an old tree. Source: TJ Agents
  branching policy and checkout sync.
- Name a branch `<type>/<kebab-name>` in lowercase, using the repository's existing types such as
  `feature/`, `fix/`, `refactor/`, `docs/` and `chore/`. Never create a second casing of an existing
  branch. Why: on a case-insensitive filesystem a remote holding `feature/x` and `Feature/x` breaks fetch
  with `cannot lock ref`. Source: TJ Agents branching policy.
- Create every worktree at `<repository root>/.worktrees/<name>`, inside the clone, and list `/.worktrees/`
  in the clone's `.git/info/exclude`. Never place one beside the clone (`<repo>.worktrees/`) or where a tool
  defaults, such as `.claude/worktrees/`. Why: each repository's worktrees stay with it, in one place a person
  or tool can list and clean, instead of filling the projects folder. Source: TJ Agents open-worktree
  operation; Tommy, 2026-11-29.
- Reuse a checkout only after its work is preserved and no writer, build or session is using it; check its
  branch and status before switching. Never copy or link untracked agent guidance into a worktree. Why:
  stale copies shadow plugin skills, and a deletion through a link reaches the main checkout. Source: TJ
  Agents worktree operation.
- Delete only provably dead branches: a merged or closed PR's branch, or one whose commits `git cherry`
  marks as already upstream. `git branch --merged` misses squash-merged branches. Use `git branch -d`, and
  `-D` only after the content check. Never delete a branch a worktree holds or the repository names as
  persistent, and never force-push to tidy history. Source: TJ Agents branch inventory and checkout sync.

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
