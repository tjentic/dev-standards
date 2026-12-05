---
name: pull-requests
description: Use when opening, scoping, describing, readying, merging or cleaning up after a pull request, before asking a person to review one, starting new work while you have other open ones, or deciding whether a change belongs in one.
---

# Pull requests

Owns opening, scoping, describing, readying and landing a PR, cleanup after it merges, building on open PRs, and the open PRs found before new work.

- Open a PR from committed, pushed work on a non-default branch, up to date with its upstream and merging cleanly with its base.
- Title it as a plain sentence of about 70 characters. The body gives why, then what by behaviour rather than commit, then what was verified and how, plus any decision, exclusion or gap that informs the reviewer. Link an accepted design under the why, and hold code whose design isn't accepted as `design:levels` says. Show a user-interface change in a screenshot or recording.
- A PR does one whole thing, keeping together parts that only make sense together, such as a cost and the change that pays for it. Size a PR so one review covers it. Each PR builds, keeps exposed behaviour working and includes its tests, except as the cutover rule below allows. The project or user decides how many PRs an outcome takes.
- When work needs an open PR, build on that PR's branch, based as [branching](../branching/SKILL.md) says, and open against it instead of waiting for it to merge. Keep at most two unmerged layers below the one being built.
- Merge only into the default branch, the goal's integration branch or a release branch the project keeps, bottom-up, once the head contains its base's head, or where a merge queue is used, once the queue's test of the merged result passes. Never merge a PR whose base is another layer's branch.
- If a lower layer is closed unmerged, revert its changes in the layer above, rebuild what that layer needs, check its diff against the base holds only its own work, and retarget its PR to the base. To revive the closed work later, rebuild it on a fresh branch from the base, since its old commits count as merged.
- Create an integration branch only when a design's delivery calls for it, or when the user reviews unattended work as a batch. It branches from the default branch, gets the same protection, lands on the default branch in one merge and is deleted afterwards.
- A PR into a cutover's integration branch may leave broken a behaviour that a later step of the same design rebuilds. [Verification](../verification/SKILL.md) says what happens to its checks. The exposed-behaviour duty applies at the cutover, whose PR also restores every check removed or skipped this way.
- Cleanup rides along only in files the PR already changes. Before calling it ready, split out each file in `git diff --name-only <base>...HEAD` the change doesn't need.
- Ask which branch an unrelated change belongs on, and wait for the answer, even when told to fix it urgently.
- After opening, keep working and watch CI as [verification](../verification/SKILL.md) says.
- Each head gets one review: the harness's review command where there is one, otherwise [`dev:review`](../../tasks/review/SKILL.md). Before calling a PR ready, marking it ready, asking a person to review it or merging it, have its exact head reviewed and resolve the findings as the review says. Report a finding you may not fix, such as when asked only to merge, and ask the user how to clear it. Opening a non-draft PR marks it ready; arming auto-merge merges it.
- Merge only with authority the user or repository grants, through every ruleset and required check, by the repository's merge method, with `--match-head-commit` set to the reviewed head. Arm auto-merge only where the forge requires an up-to-date branch or uses a merge queue.
- While auto-merge is armed, fix a failed check's cause and report its job and log. Disarm it with `gh pr merge <number> --disable-auto` before pushing to the branch, or once you see someone else has. On a conflict, disarm it, merge the base, and review the whole change at the new head and resolve its findings before pushing.
- Open PRs that are parts of the same goal don't block new work. Before unrelated new work, list your open PRs (`gh pr list --state open --author @me --limit 100`): those with your attribution footer or trailer, or on a branch you created; ask when unsure. Land each whose checks pass and that waits on nothing, or ask the user to merge it where you lack authority. For one waiting on the user's decision, ask once, plainly, at the top of your reply. A rule the user stated in their own words is decided, as [adopting conventions](../../tasks/adopting-conventions/SKILL.md) says, so no PR waits in draft on it.
- After the merge, switch the checkout to the freshly fetched default branch, delete the local branch and remove its worktree once nothing uses them. Clear the remote branch as [branching](../branching/SKILL.md) says.

## Check

Check that the PR does one thing, its exact head has its one review, its merge is bound to that head, stacked layers merge bottom-up, and your unrelated open PRs are landed or asked about.
