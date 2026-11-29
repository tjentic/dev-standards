---
name: adopting-conventions
description: Use when proposing, adopting or changing a shared development convention, or when a convention leaves a choice open or meets a project's own instructions.
---

# Adopting development conventions

Propose a shared convention when a workflow problem recurs across projects.
Describe the problem, the realistic options and the projects the rule would
affect. Cite the incident, test or upstream documentation behind the
recommendation. Keep a project's own branching, review and merge policy in that
project's instructions.

The maintainer decides whether to adopt the proposal. Record an accepted rule
with its rationale and source in the convention skill that owns the subject, and
update superseded guidance. Keep undecided topics in the proposal until a rule
has been agreed.

Each convention skill loads at session start. Keep every `SessionStart` group in
`hooks/hooks.json` under the 10,000-character hook output limit and regenerate
the bundle as the README describes.

## Check

A project's own instructions, scope and explicit exceptions take precedence over these shared defaults. When a convention leaves a choice open, describe the options.
