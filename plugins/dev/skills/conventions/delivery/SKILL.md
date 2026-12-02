---
name: delivery
description: Use when starting, scoping or reporting a piece of requested work, repairing a defect, or deciding whether the requested outcome is finished.
---

# Delivery

Owns the unit of work, the path from a request to its finished outcome, and defect repair.

## Agreed

- The requested outcome is the unit of work. A phase, handoff or merged PR does not narrow it: report the
  work done only when nothing requested remains, and otherwise name what remains. Why: a first PR that
  renamed a command was reported complete while its installers still called the old name. Source: TJ Agents
  engineering session policy.
- Before the first edit, read the contributor instructions and selected conventions for the paths you expect
  to change, and settle the success condition from repository evidence. Source: TJ Agents feature workflow.
- Repair a defect at its cause. Reproduce it or anchor it in direct evidence, separate the symptom from the
  first incorrect state, make the smallest repair that corrects the cause, and add a regression test at the
  tier [testing](../testing/SKILL.md) gives the code that failed, which fails before the repair and passes
  after. Run it before the repair to see it fail when its environment exists locally; when it doesn't, say in
  the PR that the failure wasn't shown. Never suppress an error, weaken an assertion, skip coverage or widen a
  timeout to get a pass. Source: TJ Agents bugfix workflow.
- One writer per checkout. A concurrent writer or build gets its own worktree. Independent read-only
  questions may run in parallel; the parent keeps the diagnosis, design decisions and final judgment, and
  checks a delegated change against Git before relying on it. Source: TJ Agents branching policy and
  review-fix workflow.
- Split work too big for one PR into phases that each leave the tree building and passing, each with its own
  verification check. A phase that ships something a later phase consumes states the exact shape it
  returns. Keep the current checkpoint, the next action and the evidence of what passed and failed in the
  tracked plan, `plans/<name>/PLAN.md`, and delete it once the work is finished; Git keeps its history. A
  decision goes to the document that owns it, such as the design or the rule it changes, never only into the
  plan. Why: a plan is a working document, and a decision kept only there is lost when the plan is deleted.
  Source: TJ Agents plan convention; Tommy, 2026-12-02.
- When a check, rule or shared tool is wrong, fix it in the repository that owns it or report it to the user;
  never weaken it locally. When a rule is ambiguous or silent, propose concrete wording and keep working
  under the existing rule. Source: TJ Agents engineering session policy.
- Report what was verified and how. Never claim a result you did not observe, and mark unavailable evidence
  as unknown. Source: TJ Agents PR procedure; TJentic migration plan.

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
