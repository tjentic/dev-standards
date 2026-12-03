---
name: adopting-conventions
description: Use when proposing, adopting or changing a shared development convention, or when a convention leaves a choice open or meets a project's own instructions.
---

# Adopting development conventions

Propose a shared convention when a workflow problem recurs across projects. Describe the problem, the realistic options and the projects the rule would affect, citing the incident, test or upstream documentation behind the recommendation. A project's own branching, review and merge policy stays in that project's instructions.

The maintainer decides whether to adopt a proposal. A rule the user states in their own words is already decided, not a proposal: an explicit direction for how work is done from now on, such as "it should just be documented in a separate location". A passing remark, a question or "maybe we should" is not one, so ask if unsure. Record a stated rule in the convention skill that owns the subject and merge it once its checks pass and it meets the review and merge rules of [pull requests](../../conventions/pull-requests/SKILL.md), without asking for a second verdict. Only a part the user did not decide stays a proposal, and you name it in one line. Update superseded guidance, and keep undecided topics in the proposal until a rule has been agreed.

Write each convention in full in its own skill at `skills/conventions/<name>/SKILL.md`, opening with `Owns …`. The review and the clients read that folder, so no other list needs updating.

## Check

A project's own instructions, scope and explicit exceptions take precedence over these shared defaults. When a convention leaves a choice open, describe the options.
