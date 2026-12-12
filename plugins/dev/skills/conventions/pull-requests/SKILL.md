---
name: pull-requests
description: Use when opening, describing, scoping, readying, merging or cleaning up after a pull request, deciding whether a change belongs in one, before calling one ready or asking a person to review it, and before starting new work while you have open ones.
---

# Pull requests

Owns opening, scoping, describing, readying and landing a PR, cleanup after it merges, and finishing open PRs before new work.

- Open a PR from committed, pushed work on a non-default branch, up to date with its upstream and merging cleanly with its base.
- Title it as a plain sentence of about 70 characters. The body gives why, then what by behaviour rather than commit, then what was verified and how, plus any decision, exclusion or gap that informs the reviewer. Link an accepted design under the why, and hold code whose design isn't accepted as `design:levels` says. Show a user-interface change in a screenshot or recording.
- A PR does one whole thing, keeping together parts that only make sense together, such as a cost and the change that pays for it. Each PR builds, keeps exposed behaviour working and includes its tests. Do one goal as one PR from the default branch. Split it into several PRs only when `agent:lanes`' split test holds for its parts, stating each answer first: no file in common and every interface between them already merged or in an accepted design; a machine and usage that carry each part; time saved beyond each part's own build, review loop and relayed interface changes. The project or user may decide otherwise.
- Cleanup rides along only in files the PR already changes. Before calling it ready, split out each file in `git diff --name-only <base>...HEAD` the change doesn't need.
- Ask which branch an unrelated change belongs on, and wait for the answer, even when told to fix it urgently.
- After opening, keep working and watch CI as [verification](../verification/SKILL.md) says.
- Each head gets at most one review: the review command the agent's tooling provides where there is one, otherwise [`dev:review`](../../tasks/review/SKILL.md). Whichever runs, `dev:review`'s "Acting on findings" sets the round limit and what a later round covers. Before calling a PR ready, marking it ready, asking a person to review it or merging it, have its exact head reviewed and resolve the findings as the review says. Report a finding you may not fix, such as when asked only to merge, and ask the user how to clear it. Opening a non-draft PR marks it ready; arming auto-merge merges it.
- Merge only with authority the user or repository grants, through every ruleset and required check, by the repository's merge method, with `--match-head-commit` set to the reviewed head.
- While auto-merge is armed, fix a failed check's cause and report its job and log. Disarm it with `gh pr merge <number> --disable-auto` before pushing to the branch, or once you see someone else has. On a conflict, disarm it, merge the base, and review the new head as [`dev:review`](../../tasks/review/SKILL.md) says, and resolve its findings before pushing.
- Before new work, list your open PRs (`gh pr list --state open --author @me --limit 100`): those with your attribution footer or trailer, or on a branch you created; ask when unsure. Land each whose checks pass and that waits on nothing, or ask the user to merge it where you lack authority. For one waiting on the user's decision, ask once, plainly, at the top of your reply. A rule the user stated in their own words is decided, as [adopting conventions](../../tasks/adopting-conventions/SKILL.md) says, so no PR waits in draft on it.
- After the merge, switch the checkout to the freshly fetched default branch, delete the merged branch and remove its worktree once nothing uses it.

## Check

Check that the PR does one thing, its exact head has its one review within the round limit, it is the only PR for its goal unless the split test holds or the user decides otherwise, its merge is bound to that head, and your other open PRs are landed or asked about.
