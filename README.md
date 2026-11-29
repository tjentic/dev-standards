# Development standards

Apply these language-agnostic conventions to how a change is branched, committed,
verified, reviewed and landed. Use `dev:review` to review a PR, commit range, or
working change once across language and package boundaries. It checks the
changed behavior and the conventions adopted by the target repository, then
returns one set of findings.

In Claude Code invoke `/dev:review` with the PR or range. In Codex select
`dev:review` from the skill picker and give it the same target.
[Install the plugin](docs/install/README.md) · [Review procedure](skills/review/SKILL.md)

## Using the conventions

Each file in `standards/convention/` owns one subject. A project's own
instructions and explicit exceptions take precedence.

| Convention | What it covers |
| --- | --- |
| [Delivery](standards/convention/delivery.md) | The unit of work, defect repair, plans and reporting |
| [Branching](standards/convention/branching.md) | Existing work, branch base and name, PR boundaries and cleanup |
| [Commits](standards/convention/commits.md) | Commit cadence, staging, messages and pushing |
| [Pull requests](standards/convention/pull-requests.md) | Opening, describing and landing a PR |
| [Review findings](standards/convention/review-findings.md) | Review scope, severity and fixing findings |
| [Verification](standards/convention/verification.md) | Local checks, CI waits, failing tests and suspected flakes |
| [GitHub](standards/convention/github.md) | Authority, targets and safe writes on GitHub |
| [Work items](standards/convention/work-items.md) | Tracker selection, creating and resolving items |
| [GitHub Actions](standards/convention/github-actions.md) | Workflow security, pinning, required checks and publishing |

Enable the `dev` plugin for a project to load these conventions on startup and
resume. The bundled `SessionStart` hooks read the Markdown from the installed
package using the packaged launcher and Python 3 on PATH, in groups that fit the
native hook output limit. On Windows, Codex also uses the `pythonw` executable
supplied with Python. Review the plugin hooks in Codex when prompted or through
`/hooks`. Use `dev:conventions` as the entry point when applying them.
[Agent entry point](skills/conventions/SKILL.md)

## Contributing

Follow the [adoption instruction](standards/instruction/adopting-conventions.md)
when proposing a shared rule.

Edit the shared command registrations in `hooks/hooks.json`. The generated Codex
configuration and its Windows helper live together in `.codex-plugin/`. From the
`plugin-tools` checkout at the revision pinned in CI, run
`python bundle.py /path/to/this-plugin` and commit the generated bundle. CI
checks the launcher and both native manifests against that revision.
