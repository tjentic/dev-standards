---
name: pull-requests
description: Use when opening, scoping, describing, merging or cleaning up after a pull request, or deciding whether a change belongs in this one.
---

# Pull requests

Owns opening and describing a PR, its scope, landing it, and the cleanup after it merges.

## Agreed

- Open a PR only from committed, pushed work on a branch that is not the default, is up to date with its
  upstream and merges cleanly with its base. Source: TJ Agents PR preflight.
- The title states the change as a plain sentence of about 70 characters. The body says why the change is
  needed and what it does, grouped by behavior rather than commit by commit, then what was verified and how.
  Add decisions, exclusions or known gaps only when they inform the reviewer. Source: TJ Agents PR
  procedure.
- A pull request does one thing, and the one thing is the whole change. Parts that only make sense together, such as a cost and the change that pays for it, or the layers of one behaviour, stay in one pull request however many commits they take. Why: splitting them makes the reviewer approve half a decision, and asking a reviewer to hold a second unrelated change in their head is what gets pull requests bounced. Source: [TJ Agents `company:pr-scope`](https://github.com/tj-agents/company/blob/db2ceba8edfd88aeb3210fea50bed8a1685caa79/plugins/company/skills/pr-scope/SKILL.md).
- Cleanup confined to files the pull request already changes rides along: renaming something you are reworking anyway, or deleting a comment the change made false. A change that touches files outside the pull request's footprint is its own pull request, unless the whole change needs that file. Why: cleanup inside the footprint is the change being done properly, and spreading is a second thing. Source: [TJ Agents `company:pr-scope`](https://github.com/tj-agents/company/blob/db2ceba8edfd88aeb3210fea50bed8a1685caa79/plugins/company/skills/pr-scope/SKILL.md).
- Never commit an unrelated change to the current branch. Ask which branch it belongs on and wait for the answer, however urgent the merge. Being told to fix something is not being told where to put it. Source: [TJ Agents `company:pr-scope`](https://github.com/tj-agents/company/blob/db2ceba8edfd88aeb3210fea50bed8a1685caa79/plugins/company/skills/pr-scope/SKILL.md).
- Before calling a change ready, compare its file list with the footprint of the work (`git diff --name-only <base>...HEAD`) and split out anything outside it. Source: [TJ Agents `company:pr-scope`](https://github.com/tj-agents/company/blob/db2ceba8edfd88aeb3210fea50bed8a1685caa79/plugins/company/skills/pr-scope/SKILL.md).
- A pull request that changes the user interface carries a screenshot or a screen recording in its description. Why: reviewers hold a pull request without one. Source: [TJ Agents `company:pr-scope`](https://github.com/tj-agents/company/blob/db2ceba8edfd88aeb3210fea50bed8a1685caa79/plugins/company/skills/pr-scope/SKILL.md).
- When the pull request delivers a work item, link the item exactly once, on the first line of the body above the why, in the form its tracker reads. Mention other items or dependencies without link syntax. Why: a malformed or doubled link can silently drop the pull request from the item. Source: [TJ Agents `company:open-pr`](https://github.com/tj-agents/company/blob/db2ceba8edfd88aeb3210fea50bed8a1685caa79/plugins/company/skills/open-pr/SKILL.md) rule 3 and its body validation step.
- When the change has an approved design, link it under the why. Open the pull request as a draft until the design is accepted, as [design](../design/SKILL.md) describes. Source: [TJ Agents `company:open-pr`](https://github.com/tj-agents/company/blob/db2ceba8edfd88aeb3210fea50bed8a1685caa79/plugins/company/skills/open-pr/SKILL.md) rule 5.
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

When opening, scoping, describing or landing a PR, check its preconditions, that it does one thing, and bind the merge to the reviewed head.
