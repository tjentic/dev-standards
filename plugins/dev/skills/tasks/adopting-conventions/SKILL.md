---
name: adopting-conventions
description: Use when proposing, adopting or changing a shared development convention, or when a convention leaves a choice open or meets a project's own instructions.
---

# Adopting development conventions

Propose a shared convention when a workflow problem recurs across projects, giving the problem, the realistic options, the projects it would affect and the incident, test or upstream documentation behind the recommendation. Where a convention leaves a choice open, describe the options. A project's own instructions, scope and explicit exceptions, including its branching, review and merge policy, stay in that project and take precedence over these shared defaults.

The maintainer decides on a proposal. A rule the user states in their own words as a direction for how work is done from now on, such as "it should just be documented in a separate location", is already decided; ask when a remark, question or "maybe we should" leaves that unclear. Record a stated rule in the convention skill that owns the subject and merge it once it meets the review and merge rules of [pull requests](../../conventions/pull-requests/SKILL.md), without asking for a second verdict. Name any part the user did not decide as a proposal in one line. Update superseded guidance, and keep undecided topics in the proposal.

Write each convention in full at `skills/conventions/<name>/SKILL.md`, opening with `Owns …`; the review and the clients read that folder directly.

## Check

Check that a stated rule is recorded in its owning skill, an undecided part is named as a proposal, and an open choice is described with its options.
