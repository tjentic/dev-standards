---
name: conventions
description: Use the project's selected development workflow conventions when branching, committing, opening or landing a PR, fixing review findings, verifying a change, working with GitHub or a tracker, or editing GitHub Actions workflows.
---

# Apply the development workflow conventions

Read the applicable conventions under `standards/convention/` in this package.
Respect the project's own instructions, scope and explicit exceptions; they
take precedence over these shared defaults.

- Before starting or resuming work, check for existing work and choose the branch base, name and checkout. [Delivery](../../standards/convention/delivery.md) · [Branching](../../standards/convention/branching.md)
- When a chunk of work passes its checks, commit and push it as described. [Commits](../../standards/convention/commits.md)
- When opening, describing or landing a PR, check its preconditions and bind the merge to the reviewed head. [Pull requests](../../standards/convention/pull-requests.md)
- For review findings, use the shared severity and fix them on the reviewed branch. Run the review itself with `dev:review`. [Review findings](../../standards/convention/review-findings.md)
- Before pushing, while waiting on CI or after a red run, choose which checks run where. [Verification](../../standards/convention/verification.md)
- For comments, reviews and replies on GitHub, confirm the authority and exact target. [GitHub](../../standards/convention/github.md)
- For tracker items and problems noticed during other work, use the project's tracker. [Work items](../../standards/convention/work-items.md)
- For a workflow under `.github/`, check permissions, pins, required checks and publishing. [GitHub Actions](../../standards/convention/github-actions.md)

```text
Task: fix the CSV export bug and open a PR.
Delivery: reproduce, repair the cause, add a failing-then-passing test.
Branching: search for an existing PR, then branch fix/csv-quoting from origin/main.
Commits and pull requests: commit the fix and test, push once, open the PR with why, what and verification.
```

When the conventions leave a choice open, describe the options. Shared proposals follow the [adoption instruction](../../standards/instruction/adopting-conventions.md).
