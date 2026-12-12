---
name: delivery
description: Use when starting, scoping or reporting a piece of requested work, ending a turn, repairing a defect, or deciding whether the requested outcome is finished.
---

# Delivery

Owns the unit of work, the path from a request to its finished outcome, how a turn ends, and defect repair.

- The requested outcome is the unit of work. Report it done only when nothing requested remains, even after a PR merges; otherwise name what remains.
- End a turn only when nothing you can do remains and each requested part is done, with its item resolved or left as [work items](../work-items/SKILL.md) says and any closeout the agent's tooling records; blocked, with its item left open with its reason and resume condition, as [work items](../work-items/SKILL.md) says; or waiting on something that wakes you by itself, such as a background command, a subagent, a pull-request watch or another session's message, on a decision or action asked of the user, at the top of your reply when first asked, or on a successor session that has taken it.
- Before the first edit, read the contributor instructions and selected conventions for the paths you expect to change, and settle the success condition from repository evidence.
- Repair a defect at its cause: reproduce it or anchor it in direct evidence, trace the symptom to the first incorrect state, make the smallest repair of that cause, and add a regression test at the tier [testing](../testing/SKILL.md) gives the failing code. Run the test before the repair to see it fail where its environment exists locally; otherwise say in the PR that the failure wasn't shown. Fix the error itself, keeping its assertions and coverage; change a timeout only with a diagnosis, as [verification](../verification/SKILL.md) says.
- Keep one writer per checkout, giving a concurrent writer or build its own worktree. Run independent read-only questions in parallel; keep the diagnosis, design decisions and final judgment yourself, and check a delegated change against Git before relying on it.
- Divide work too big for one pass into phases that each leave the tree building and passing, each with its own verification check, delivered in one PR unless [pull requests](../pull-requests/SKILL.md)' split test holds. A phase that ships something a later phase consumes states its exact shape. Keep the checkpoint, next action and evidence of what passed and failed in the tracked plan, `plans/<name>/PLAN.md`, and delete it once the work is finished. Record each decision in the document that owns it, such as the design or the rule it changes.
- Fix a wrong check, rule or shared tool in the repository that owns it, or report it to the user. For an ambiguous or silent rule, propose concrete wording and keep working under the existing rule.
- When the user proposes an approach, state its main cost and any cheaper alternative before taking it.
- While a requested goal is unfinished, start no unrelated work, such as triage, dependency updates or standards edits, unless the user asks.
- Report what was verified and how, marking unavailable evidence unknown.

## Check

Before starting or resuming work, find existing work and choose the branch as [branching](../branching/SKILL.md) says, and finish your open PRs as [pull requests](../pull-requests/SKILL.md) says. Before ending a turn, check that each requested part is done, blocked or waiting as above.
