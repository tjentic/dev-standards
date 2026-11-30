---
name: pull-requests
description: Use when opening, describing, merging or cleaning up after a pull request.
---

# Pull requests

Owns opening and describing a PR, landing it, and the cleanup after it merges.

## Agreed

- Open a PR only from committed, pushed work on a branch that is not the default, is up to date with its
  upstream and merges cleanly with its base. Source: TJ Agents PR preflight.
- The title states the change as a plain sentence of about 70 characters. The body says why the change is
  needed and what it does, grouped by behavior rather than commit by commit, then what was verified and how.
  Add decisions, exclusions or known gaps only when they inform the reviewer. Source: TJ Agents PR
  procedure.
- Opening a PR is not a stopping point. Continue the authorized work and watch CI as
  [verification](../verification/SKILL.md) describes. Source: TJ Agents PR procedure.
- Merge only with the authority the user or repository grants, and never bypass a ruleset or required check.
  Bind the merge to the reviewed head with `--match-head-commit`, using the repository's merge method. Why:
  CI must pass on exactly the reviewed commit, and a later push must not land unreviewed. Source: TJ Agents
  merging policy; GitHub CLI `gh pr merge`.
- After auto-merge is armed, a failed check is reported with its job and log and then fixed; never re-run
  or toggle a genuine failure to get it green. GitHub disables auto-merge on a conflicted PR: merge the
  base, review the delta and arm it again. Source: TJ Agents merging policy.
- After the merge, move the checkout to the freshly fetched default branch, delete the merged branch and
  remove its worktree once nothing is using it. A merged PR is not completion while requested work remains.
  Source: TJ Agents merge workflow.

```sh
gh pr create --title "Quote CSV fields that contain commas" --body-file body.md
gh pr merge 42 --auto --squash --match-head-commit "$(git rev-parse HEAD)"
```

## Check

When opening, describing or landing a PR, check its preconditions and bind the merge to the reviewed head.
