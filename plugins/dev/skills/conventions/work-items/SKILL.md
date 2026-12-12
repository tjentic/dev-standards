---
name: work-items
description: Use when creating, linking, updating or closing an issue or work item, choosing a tracker, or noting a problem found during other work.
---

# Work items

Owns which tracker records work, creating and linking items, and problems noticed during other work.

- Record work in the tracker the project selects, under its creation policy, and report it when the tracker refuses or fails.
- Search the tracker before creating an item, and link an existing item, branch or PR that already owns the work.
- Create an item once. After a create times out, look it up before writing again, and complete a partly applied create, such as a missing parent or status.
- When you notice an unrelated problem, keep the current goal and next action, tell the user, and record it in the tracker when the project and user permit. Fix it within the current work only when that work's acceptance depends on it. Switch goals only when asked to; a question or complaint is not a request.
- Link a PR that delivers an item and move the item to In Review, continuing the PR through any tracker error.
- Resolve an item only once its resolution condition is verified, which a merged PR alone does not show, and record that evidence on it. Keep an unknown cause unknown until evidence confirms one, and keep a blocked item's reason and resume condition.
- When picking work, take the first unblocked, high-value item and say why. Rule an item out only on a fact one command settles, such as work already in flight or a decision only its owner can make.

## Check

Check that each item and noticed problem is in the project's tracker, searched for first, created once and resolved only on verified evidence.
