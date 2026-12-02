# Development standards

Apply these language-agnostic conventions to how a change is branched, committed,
verified, reviewed and landed. Use `dev:review` to review a PR, commit range, or
working change once across language and package boundaries. It checks the
changed behavior and the conventions adopted by the target repository, then
returns one set of findings.

In Claude Code invoke `/dev:review` with the PR or range. In Codex select
`dev:review` from the skill picker and give it the same target.
Use `dev:write-design` to write and review a design before building a big plan whose approach no accepted design decides, and `dev:respond-comments` to answer reviewers on your own pull request.
[Install the plugin](docs/install/README.md) · [Review procedure](plugins/dev/skills/tasks/review/SKILL.md) · [Design procedure](plugins/dev/skills/tasks/write-design/SKILL.md)

## Using the conventions

Each convention lives in full in the skill that applies it and owns one
subject. A project's own instructions and explicit exceptions take precedence.

| Skill | What it covers |
| --- | --- |
| [`dev:delivery`](plugins/dev/skills/conventions/delivery/SKILL.md) | The unit of work, defect repair, plans and reporting |
| [`dev:branching`](plugins/dev/skills/conventions/branching/SKILL.md) | Existing work, branch base and name, and cleanup |
| [`dev:commits`](plugins/dev/skills/conventions/commits/SKILL.md) | Commit cadence, staging, messages and pushing |
| [`dev:pull-requests`](plugins/dev/skills/conventions/pull-requests/SKILL.md) | Opening, scoping, describing and landing a PR, when it is ready, what one PR contains, and finishing open PRs before new work |
| [`dev:review-findings`](plugins/dev/skills/conventions/review-findings/SKILL.md) | Review scope, severity and fixing findings |
| [`dev:verification`](plugins/dev/skills/conventions/verification/SKILL.md) | Local checks, CI waits, failing tests and suspected flakes |
| [`dev:testing`](plugins/dev/skills/conventions/testing/SKILL.md) | Which tests to write, their tier, what they assert and when to use a test double |
| [`dev:work-items`](plugins/dev/skills/conventions/work-items/SKILL.md) | Tracker selection, creating and resolving items |
| [`dev:design`](plugins/dev/skills/conventions/design/SKILL.md) | Which work needs an approved design before code, where it lives, what it contains, when it is agreed and what happens once it is built |
| [`dev:comments`](plugins/dev/skills/conventions/comments/SKILL.md) | When a code comment earns its place, and how a TODO is written |
| [`dev:logging`](plugins/dev/skills/conventions/logging/SKILL.md) | What is logged, and where routine detail goes instead |

GitHub conventions live in [github-standards](https://github.com/tjentic/github-standards):
the `github` plugin for `gh`, issues, reviews and comments, and the `github-actions` plugin
for workflows. Select them beside `dev`.

Enable the `dev` plugin for a project to make these conventions available to
the agent. Both clients list each convention by its description, and
`dev:review` applies the ones the project selected.

## Layout

This repository follows the
[publisher layout](https://github.com/tjentic/plugin-template#how-a-publisher-is-laid-out).
The `dev` plugin lives at `plugins/dev/`. Its rule sets are in
`skills/conventions/` and its procedures, `review`, `write-design`,
`respond-comments` and `adopting-conventions`, are in `skills/tasks/`. Both plugin manifests list both folders.
`scripts/conventions.py` finds the conventions of each plugin a project selected,
for `dev:review`.

## Contributing

Follow the [adoption instruction](plugins/dev/skills/tasks/adopting-conventions/SKILL.md)
when proposing a shared rule.
