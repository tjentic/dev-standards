---
name: work-items
description: Use when choosing a tracker, creating, linking or resolving a work item, or recording a problem noticed during other work.
---

# Work items

Owns which tracker records work, creating and linking items, and problems noticed during other work.

## Agreed

- Use the tracker the project selects, under its creation policy. Never switch tracker or create a
  substitute record when it refuses or fails; a local Markdown note is not a record. Source: TJ Agents work
  item profiles and problem-record contract.
- Search the tracker before creating an item. When an existing item, branch or PR already owns the work,
  link it instead of starting a second one. Source: TJ Agents work item and problem-record workflows.
- Create an item once. A create that timed out may have written: look it up before writing again, and
  complete a partly applied create, such as a missing parent or status, instead of recreating it. Source:
  TJ Agents GitHub and Azure Boards adapters; TJentic migration plan.
- When you notice an unrelated problem during other work, keep the current goal and next action, tell the
  user, and record it through the tracker when the project and user permit. Fix it within the current work
  only when that work's own acceptance depends on it. A question or complaint alone does not switch goals.
  Source: TJ Agents problem-record contract.
- When a PR delivers an item, link the PR and move the item to In Review. A tracker error never blocks the
  PR. Source: TJ Agents PR procedure.
- Resolve an item only after its resolution condition is verified, and record that evidence on it. A
  merged PR alone does not resolve it. Keep an unknown cause unknown until evidence confirms one, and keep a
  blocked item's reason and resume condition. Source: TJ Agents bug, debt and mistake workflows.
- When picking work, take the first unblocked, high-value item and say why. Rule an item out only for a
  fact one command settles, such as work already in flight or a decision only its owner can make. Source:
  TJ Agents debt workflow.

```text
Working on CSV export, you notice the terminal crashes on close.
Tell the user, record a bug through the project's tracker, and continue the export.
If the export's own test fails because of a shared CSV helper, fix that helper within the export work.
```

## Check

For tracker items and problems noticed during other work, use the project's tracker.
