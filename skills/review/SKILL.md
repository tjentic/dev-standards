---
name: review
description: Review a pull request, commit range, or working change against the target repository's adopted conventions. Trace behavior across languages and return one set of actionable findings.
---

# Review a change

Identify the target and base. For a PR, inspect the actual base and head and
review their merge-base diff in a checkout of the candidate. For an uncommitted
change, include the staged and working changes and relevant new files. Read
the root and nearest applicable contributor instructions for each changed
path. Honor the user's requested scope.

## Find the applicable conventions

Use Python 3.12 or newer to run the installed skill's
[standards resolver](scripts/review_rules.py) in the checkout under review.
Pass the current host and the directory containing the change. Repeat for
subtrees with different project settings. Inspect the returned convention
files relevant to the behavior and any domain-specific tool or review guide
they reference.

```sh
python /path/to/installed/skills/review/scripts/review_rules.py --host codex --project .
```

For Claude Code pass `--host claude`. The resolver matches project plugin
settings to the host's enabled inventory. Report any unresolved selections
with the affected paths. Read independently adopted rules in project
instructions, including explicit exceptions. If the project selects files
through `.tjentic/standards.toml`, apply only the entries covering the changed
path, using the listed files at the declared Git commits. For local Git
sources, read a pinned file with `git show <commit>:<path>`; for an HTTPS
source, fetch the exact commit into a temporary Git checkout and read its blob.
If a pin or a convention is unavailable, state the gap and continue. Deduplicate
the same rule delivered through multiple sources. A project with no additional
standards still gets a behavior review.

## Review the behavior

Trace changed values, failures and interfaces through callers and consumers,
including across languages, configuration, tests and documentation. For
example, if a Rust command changes its exit status, inspect how its Python
caller interprets that status. Reproduce plausible failures using the project's
checks or a focused example. Run a selected domain checker when relevant and
available. Keep the assessment read-only unless the user also requests fixes.

Report each distinct defect once, most consequential first. Give the changed
file and line, the triggering input or condition, its user-visible consequence,
and the relevant convention where one applies. Finish with the scope reviewed,
checks actually run, and any coverage gaps. Report a clean result when the
evidence supports it.
