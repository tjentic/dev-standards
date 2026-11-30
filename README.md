# Development standards

Apply these language-agnostic conventions to how a change is branched, committed,
verified, reviewed and landed. Use `dev:review` to review a PR, commit range, or
working change once across language and package boundaries. It checks the
changed behavior and the conventions adopted by the target repository, then
returns one set of findings.

In Claude Code invoke `/dev:review` with the PR or range. In Codex select
`dev:review` from the skill picker and give it the same target.
[Install the plugin](docs/install/README.md) · [Review procedure](plugins/dev/skills/tasks/review/SKILL.md)

## Using the conventions

Each convention lives in full in the skill that applies it and owns one
subject. A project's own instructions and explicit exceptions take precedence.

| Skill | What it covers |
| --- | --- |
| [`dev:delivery`](plugins/dev/skills/conventions/delivery/SKILL.md) | The unit of work, defect repair, plans and reporting |
| [`dev:branching`](plugins/dev/skills/conventions/branching/SKILL.md) | Existing work, branch base and name, PR boundaries and cleanup |
| [`dev:commits`](plugins/dev/skills/conventions/commits/SKILL.md) | Commit cadence, staging, messages and pushing |
| [`dev:pull-requests`](plugins/dev/skills/conventions/pull-requests/SKILL.md) | Opening, describing and landing a PR |
| [`dev:review-findings`](plugins/dev/skills/conventions/review-findings/SKILL.md) | Review scope, severity and fixing findings |
| [`dev:verification`](plugins/dev/skills/conventions/verification/SKILL.md) | Local checks, CI waits, failing tests and suspected flakes |
| [`dev:github`](plugins/dev/skills/conventions/github/SKILL.md) | Authority, targets and safe writes on GitHub |
| [`dev:work-items`](plugins/dev/skills/conventions/work-items/SKILL.md) | Tracker selection, creating and resolving items |
| [`dev:github-actions`](plugins/dev/skills/conventions/github-actions/SKILL.md) | Workflow security, pinning, required checks and publishing |

Enable the `dev` plugin for a project to make these conventions available to
the agent. Both clients list each convention by its description, and
`dev:review` applies the ones the project selected.

## Layout

This repository follows the
[publisher layout](https://github.com/tjentic/plugin-template#how-a-publisher-is-laid-out).
The `dev` plugin lives at `plugins/dev/`. Its rule sets are in
`skills/conventions/` and its procedures, `review` and `adopting-conventions`,
are in `skills/tasks/`. Both plugin manifests list both folders.
`scripts/conventions.py` finds the conventions of each plugin a project selected,
for `dev:review`.

## Contributing

Follow the [adoption instruction](plugins/dev/skills/tasks/adopting-conventions/SKILL.md)
when proposing a shared rule.
