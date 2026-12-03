---
name: pull-requests
description: Use when opening, scoping, describing, merging or cleaning up after a pull request, before starting new work while you have open pull requests, before calling it ready, marking it ready or asking a person to review it, or deciding whether a change belongs in this one.
---

# Pull requests

Owns opening and describing a PR, its scope, when it is ready, landing it, the cleanup after it merges, and finishing your open pull requests before new work.

## Agreed

- Open a PR only from committed, pushed work on a branch that is not the default, is up to date with its
  upstream and merges cleanly with its base. Source: TJ Agents PR preflight.
- The title states the change as a plain sentence of about 70 characters. The body says why the change is
  needed and what it does, grouped by behavior rather than commit by commit, then what was verified and how.
  Add decisions, exclusions or known gaps only when they inform the reviewer. Source: TJ Agents PR
  procedure.
- A pull request does one thing, and the one thing is the whole change. Parts that only make sense together, such as a cost and the change that pays for it, or the layers of one behaviour, stay in one pull request however many commits they take. Why: splitting them makes the reviewer approve half a decision, and asking a reviewer to hold a second unrelated change in their head is what gets pull requests bounced. Source: [TJ Agents `company:pr-scope`](https://github.com/tj-agents/company/blob/db2ceba8edfd88aeb3210fea50bed8a1685caa79/plugins/company/skills/pr-scope/SKILL.md).
- Every pull request builds, keeps exposed behaviour working and includes its tests. Never split a cutover into broken intermediate states. The project or the user decides how many pull requests deliver an outcome. Source: TJ Agents branching policy.
- Cleanup confined to files the pull request already changes rides along: renaming something you are reworking anyway, or deleting a comment the change made false. A change to files the whole change does not need is its own pull request. Why: cleanup in files you are already changing is the change being done properly, and spreading is a second thing. Source: [TJ Agents `company:pr-scope`](https://github.com/tj-agents/company/blob/db2ceba8edfd88aeb3210fea50bed8a1685caa79/plugins/company/skills/pr-scope/SKILL.md).
- Never commit an unrelated change to the current branch. Ask which branch it belongs on and wait for the answer, however urgent the merge. Being told to fix something is not being told where to put it. Source: [TJ Agents `company:pr-scope`](https://github.com/tj-agents/company/blob/db2ceba8edfd88aeb3210fea50bed8a1685caa79/plugins/company/skills/pr-scope/SKILL.md).
- Before calling a change ready, list the files it changes (`git diff --name-only <base>...HEAD`) and check that the whole change needs each one. Split out the rest. Source: [TJ Agents `company:pr-scope`](https://github.com/tj-agents/company/blob/db2ceba8edfd88aeb3210fea50bed8a1685caa79/plugins/company/skills/pr-scope/SKILL.md).
- A pull request that changes the user interface carries a screenshot or a screen recording in its description. Why: reviewers hold a pull request without one. Source: [TJ Agents `company:pr-scope`](https://github.com/tj-agents/company/blob/db2ceba8edfd88aeb3210fea50bed8a1685caa79/plugins/company/skills/pr-scope/SKILL.md).
- When the change follows an accepted design, link it under the why. Code for a change whose design isn't accepted yet waits, as `design:levels` describes. Source: [TJ Agents `company:open-pr`](https://github.com/tj-agents/company/blob/db2ceba8edfd88aeb3210fea50bed8a1685caa79/plugins/company/skills/open-pr/SKILL.md) rule 5.
- Opening a PR is not a stopping point. Continue the authorized work and watch CI as
  [verification](../verification/SKILL.md) describes. Source: TJ Agents PR procedure.
- Before you call a pull request ready, mark it ready, ask a person to review it or merge it, have its
  exact head covered by a [`dev:review`](../../tasks/review/SKILL.md) you ran yourself, and resolve the
  findings as [review findings](../review-findings/SKILL.md) says. After fixes, run `dev:review` again on the
  whole change at its new head. Where you may not fix a finding, such as when asked only to merge, report it and do not
  take the step. Opening a pull request that is not a draft marks it ready, and arming auto-merge merges it.
  The host's built-in code review alone, or a reviewer you brief yourself, does not count. Why: the built-in
  review skips the selected conventions and your own brief covers only what you thought of, so a pull request
  is called ready with defects still in it. Source: Tommy, 2026-12-01.
- Each head gets one review. Where the harness running the agent has a review command, that is the review: it
  runs the repository's chosen procedure, `dev:review` included, so never run the procedure again beside it. Why: on 3 December 2026 every
  round of one pull request ran both, doubling the cost of each round for nothing. Source: Tommy, 2026-12-03.
- Merge only with the authority the user or repository grants, and never bypass a ruleset or required check.
  Bind the merge to the reviewed head with `--match-head-commit`, using the repository's merge method. Why:
  CI must pass on exactly the reviewed commit, and a later push must not land unreviewed. Source: TJ Agents
  merging policy; GitHub CLI `gh pr merge`.
- After auto-merge is armed, a failed check is reported with its job and log and then fixed; never re-run
  or toggle a genuine failure to get it green. Disarm it with `gh pr merge <number> --disable-auto` before
  you push to the branch, or as soon as you see that someone else has. Why: a push by someone with write
  permission leaves it armed, so that head could merge unreviewed
  ([GitHub Docs, automatically merging a pull request](https://docs.github.com/en/pull-requests/collaborating-with-pull-requests/incorporating-changes-from-a-pull-request/automatically-merging-a-pull-request)).
  When the PR conflicts, disarm auto-merge if it is still armed, merge the base, then run `dev:review` on the
  whole change at the new head and resolve its findings before you push. Arming auto-merge again is merging, so first meet the
  `dev:review` rule above for the new head. Source: TJ Agents merging policy.
- Before starting new work, list the open pull requests you or an earlier session of yours opened in this
  repository (`gh pr list --state open --author @me --limit 100`). Under the developer's login that also
  shows pull requests the user wrote; yours are those with your attribution footer or commit trailer or
  a branch you created, and you leave the rest alone. When you cannot tell whose one is, ask the user.
  Land each whose checks pass and that waits on nothing, once its head meets the `dev:review` rule above,
  under the merge authority above and bound to that head. Run the review if the head has none and resolve
  its findings as [review findings](../review-findings/SKILL.md) says; where you may not fix them, report them and do not
  merge. Where you lack merge authority, ask the user to merge it. For one that waits on the user's
  decision, ask once, plainly, at the top of your reply, never inside a list of other items. Never leave a
  pull request in draft waiting on a decision the user has already given: a rule or choice they stated in
  their own words is decided, as [adopting conventions](../../tasks/adopting-conventions/SKILL.md) says.
  Why: two pull requests recording rules the user had already stated sat in draft while the session moved
  on, buried in a status list, and later sessions kept breaking the rules they described. Source: Tommy,
  2026-12-01: "we cant have it working on new stuff without merging the previous stuff".
- After the merge, move the checkout to the freshly fetched default branch, delete the merged branch and
  remove its worktree once nothing is using it. A merged PR is not completion while requested work remains.
  Source: TJ Agents merge workflow.

```sh
gh pr create --draft --title "Quote CSV fields that contain commas" --body-file body.md
# Run dev:review on the head. Fix, then review the whole change again, until no finding remains; then push.
gh pr ready 42
# Write out the full SHA of the head that meets the dev:review rule, not whatever HEAD is now.
gh pr merge 42 --auto --squash --match-head-commit "<reviewed-sha>"
```

## Check

When opening, scoping, describing, readying or landing a PR, check its preconditions, that it does one thing, that its head meets the `dev:review` rule, and bind the merge to that head. Before new work, land your other open pull requests or ask about them as the rule above says.
