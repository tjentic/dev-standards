---
name: delivery
description: Use when starting, scoping or reporting a piece of requested work, repairing a defect, or deciding whether the requested outcome is finished.
---

# Delivery

Owns the unit of work, the path from a request to its finished outcome, and defect repair.

- The requested outcome is the unit of work. Report it done only when nothing requested remains; otherwise name what remains.
- Before the first edit, read the contributor instructions and selected conventions for the paths you expect to change, and settle the success condition from repository evidence.
- Repair a defect at its cause: reproduce it or anchor it in direct evidence, separate the symptom from the first incorrect state, make the smallest repair that corrects the cause, and add a regression test at the tier [testing](../testing/SKILL.md) gives the code that failed. Run the test before the repair to see it fail when its environment exists locally; otherwise say in the PR that the failure wasn't shown. Fix the error rather than suppressing it, weakening an assertion, skipping coverage or widening a timeout.
- One writer per checkout; a concurrent writer or build gets its own worktree. Independent read-only questions may run in parallel; the parent keeps the diagnosis, design decisions and final judgment, and checks a delegated change against Git before relying on it.
- Split work too big for one PR into phases that each leave the tree building and passing, each with its own verification check. A phase that ships something a later phase consumes states the exact shape it returns. Keep the current checkpoint, the next action and the evidence of what passed and failed in the tracked plan, `plans/<name>/PLAN.md`, and delete it once the work is finished. Record each decision in the document that owns it, such as the design or the rule it changes.
- When a check, rule or shared tool is wrong, fix it in the repository that owns it or report it to the user. When a rule is ambiguous or silent, propose concrete wording and keep working under the existing rule.
- Report what was verified and how; mark unavailable evidence as unknown.

```text
Request: rename old-launch to launch across the CLI and its installers.
PR 1 merges the CLI rename; the installers still call old-launch.
Report: not complete. The installers remain; continue with them.
```

## Check

Before starting or resuming work, check for existing work and choose the branch base, name and checkout as [branching](../branching/SKILL.md) describes. Before starting new work, finish your open pull requests as [pull requests](../pull-requests/SKILL.md) describes.

```text
Task: fix the CSV export bug and open a PR.
Delivery: reproduce, repair the cause, add a failing-then-passing test.
Branching: search for an existing PR, then branch fix/csv-quoting from origin/main.
Commits and pull requests: commit the fix and test, push once, open the PR with why, what and verification.
```
