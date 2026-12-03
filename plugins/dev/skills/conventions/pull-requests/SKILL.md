---
name: pull-requests
description: Use when opening, scoping, describing, merging or cleaning up after a pull request, before starting new work while you have open pull requests, before calling it ready, marking it ready or asking a person to review it, or deciding whether a change belongs in this one.
---

# Pull requests

Owns opening and describing a PR, its scope, when it is ready, landing it, the cleanup after it merges, and finishing your open pull requests before new work.

- Open a PR only from committed, pushed work on a branch that is not the default, is up to date with its upstream and merges cleanly with its base.
- The title states the change as a plain sentence of about 70 characters. The body says why the change is needed and what it does, grouped by behavior rather than commit by commit, then what was verified and how. Add decisions, exclusions or known gaps only when they inform the reviewer.
- A pull request does one thing, and the one thing is the whole change. Parts that only make sense together, such as a cost and the change that pays for it, or the layers of one behaviour, stay in one pull request however many commits they take.
- Every pull request builds, keeps exposed behaviour working and includes its tests, so a cutover is never split into broken intermediate states. The project or the user decides how many pull requests deliver an outcome.
- Cleanup confined to files the pull request already changes rides along, such as renaming something you are reworking anyway or deleting a comment the change made false. A change to files the whole change does not need is its own pull request.
- Ask which branch an unrelated change belongs on and wait for the answer, however urgent the merge; being told to fix something is not being told where to put it.
- Before calling a change ready, list its files (`git diff --name-only <base>...HEAD`), check that the whole change needs each one, and split out the rest.
- A pull request that changes the user interface carries a screenshot or a screen recording in its description.
- When the change follows an accepted design, link it under the why. Code for a change whose design isn't accepted yet waits, as `design:levels` describes.
- After opening a PR, continue the authorized work and watch CI as [verification](../verification/SKILL.md) describes.
- Before you call a pull request ready, mark it ready, ask a person to review it or merge it, have its exact head covered by a [`dev:review`](../../tasks/review/SKILL.md) you ran yourself, and resolve the findings as it says, which includes reviewing the whole change again after fixes. Where you may not fix a finding, such as when asked only to merge, report it and take no step. Opening a non-draft pull request marks it ready, and arming auto-merge merges it. The host's built-in code review, or a reviewer you brief yourself, does not count.
- Each head gets one review. Where the harness has a review command, that is the review: it runs the repository's chosen procedure, `dev:review` included, so don't run the procedure again beside it.
- Merge only with the authority the user or repository grants, without bypassing a ruleset or required check. Bind the merge to the reviewed head with `--match-head-commit`, using the repository's merge method.
- After auto-merge is armed, report a failed check with its job and log and fix it; a genuine failure is never re-run or toggled to green. Disarm auto-merge with `gh pr merge <number> --disable-auto` before you push to the branch, or as soon as you see that someone else has, because a push by someone with write permission leaves it armed. When the PR conflicts, disarm it if still armed, merge the base, run `dev:review` on the whole change at the new head, and resolve its findings before you push. Arming again is merging, so first meet the `dev:review` rule for the new head.
- Before starting new work, list the open pull requests you or an earlier session of yours opened in this repository (`gh pr list --state open --author @me --limit 100`). Yours are those with your attribution footer or commit trailer or a branch you created; leave the rest alone, and ask the user when you cannot tell. Land each whose checks pass and that waits on nothing, once its head meets the `dev:review` rule, under the merge authority above and bound to that head. Run the review if the head has none and resolve its findings; where you may not fix them, report them and do not merge. Where you lack merge authority, ask the user to merge it. For one that waits on the user's decision, ask once, plainly, at the top of your reply. A rule or choice the user stated in their own words is decided, as [adopting conventions](../../tasks/adopting-conventions/SKILL.md) says, so no pull request waits in draft on it.
- After the merge, move the checkout to the freshly fetched default branch, delete the merged branch and remove its worktree once nothing is using it. A merged PR is not completion while requested work remains.

```sh
gh pr create --draft --title "Quote CSV fields that contain commas" --body-file body.md
# Run dev:review on the head. Fix, then review the whole change again, until no finding remains; then push.
gh pr ready 42
# Write out the full SHA of the head that meets the dev:review rule, not whatever HEAD is now.
gh pr merge 42 --auto --squash --match-head-commit "<reviewed-sha>"
```

## Check

When opening, scoping, describing, readying or landing a PR, check its preconditions, that it does one thing, that its head meets the `dev:review` rule, and bind the merge to that head. Before new work, land your other open pull requests or ask about them as the rule above says.
