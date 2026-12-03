---
name: review
description: Use before a pull request is called ready, marked ready, sent to a person for review or merged, to review a PR, commit range, commit, or working change, and to fix review findings and get the change reviewed again. Runs the current host's native reviewer with the target checkout's adopted conventions and returns one set of actionable findings within the requested scope.
---

# Review a change

## Running the review

Resolve the requested checkout, comparison and path limits. For a PR, use its
actual base and head and freeze their merge base and head as full commit IDs.
For an explicit two-endpoint diff, preserve both endpoints. For working changes,
record the staged, unstaged and relevant untracked files. Read the contributor
instructions governing the affected paths. Keep review read-only. A review covers one fixed candidate: the full base and
head commit IDs and the diff between them. Later commits belong to a later pass,
and a head whose tree matches an already reviewed head counts as reviewed.
Source: TJ Agents review lifecycle.

### Run the native reviewer

The calling skill dispatches one native pass. Inside an existing native review
(`codex review` or Claude's built-in `code-review`), examine the supplied
candidate directly and return findings to the caller. The caller waits for the
result and applies the supplemental conventions below. The native reviewer
receives the host's ordinary project instructions. Keep its target intact. For a committed
candidate, use a clean checkout at the frozen head. If necessary use a disposable
detached checkout and keep the user's checkout in place. Resolve project
selections in the actual target context. Surface any local selection or host
inventory that cannot be verified for that candidate.

- **Codex** — From the target worktree root, run the installed
  [Codex reviewer](scripts/codex_review.py) with Python 3.12+.
  Pass `--range <base-sha> <head-sha>`, `--commit <sha>`, `--uncommitted`
  or `--staged`. Append `-- <paths...>` for a bounded review. The helper
  verifies the committed checkout and invokes `codex review` with the native
  target selector or an exact scoped prompt. It disables its own installed
  plugin in the child process to prevent recursive dispatch.
- **Claude Code** — Invoke the built-in `code-review` through the Skill tool.
  Pass the frozen `<base-sha>..<head-sha>` and append ` -- <quoted paths>`
  for a bounded review. For one commit, identify the diff it introduced.
  Preserve a requested effort. For working changes,
  specify only the pending staged, unstaged and relevant untracked changes
  and the path limits, or just the index for a staged-only request. If the
  tool cannot call the built-in, run
  `claude -p '/code-review <same target and scope>'` from the target.
  Omit posting and fixing flags.

Check what the reviewer actually examined. If it fails, skips files, the
candidate moves, or the runner cannot honor the requested comparison, report
the specific gap. Continue the read-only assessment over the requested diff
and identify any checks the parent performed.

### Apply the target's conventions

Use Python 3.12+ to run the installed [resolver](../../../scripts/conventions.py)
with the reviewing host and a directory containing the changed paths. Repeat
for directories with different project selections.

```sh
python -I /path/to/installed/scripts/conventions.py --host codex --project .
```

For Claude Code use `--host claude`. Apply the relevant returned `body` text
to the changed behavior within its scope. If tool output is truncated, read
the applicable files at their returned paths and verify their hashes.
Supplement the native result only with the active, target-selected plugins'
convention skills: each plugin's `skills/conventions/*/SKILL.md`, without
their frontmatter. Leave ordinary project instructions,
including synchronized instructions and exceptions, in their native scope.
The parent owns this supplemental pass. Count an identical body once in each
applicable scope. Report unresolved selections, conflicting rules and resolver
errors with their affected paths. An empty selection still gets the native
review and needs no supplemental pass.

For convention findings and for verifying native findings, trace the changed
behavior through callers, including across languages. Use a focused reproduction
or an applicable project check. Combine both sources, retaining each demonstrated
in-scope defect once. Report each finding with its file and line, triggering condition, consequence,
and the convention it breaks or the failure it demonstrates. A triggering
condition names the real caller, input or upstream contract that produces it.
Drop preferences, issues CI already reports, cases nothing produces, and
pre-existing defects the change neither exposes nor worsens. Why: handling for a
case nothing produces is code no caller needs, and it stays to be maintained
until someone removes it. Source: TJ Agents review utility; Tommy, 2026-12-01.

Rate each finding `CRITICAL`, an immediately exploitable security, data-loss or
catastrophic availability defect; `HIGH`, a likely correctness, security or
boundary failure with material impact; `MEDIUM`, a concrete defect with limited
impact; or `LOW`, a concrete rule violation with small impact. Every severity is
actionable, and confidence is reported separately. Source: TJ Agents review
lifecycle.

Finish with the comparison and paths, native reviewer outcome, conventions
applied, checks actually run and any coverage gaps.

## Acting on findings

A review-only request ends at the findings. Fix them only when the user asks or
the implementing work covers it. Source: TJ Agents review-fix workflow.

- Fix each finding on the reviewed branch, one finding or tightly coupled group
  at a time, with a test that fails before the fix and passes after it where the
  defect is testable. Keep each finding's text and severity and record its
  disposition with the evidence.
- Move a finding elsewhere only when it pre-existed and the change does not
  worsen it, and record it in the project's tracker with a resolution condition.
  Source: TJ Agents review lifecycle and review-fix workflow.
- After fixing, review the whole change again at its new head, from its merge
  base, before it merges. Why: a fix reviewed alone can break what it touches,
  and only a review of the final head covers what merges. Source: Tommy,
  2026-12-02.

```text
Review 3f1c2a9..8e04d17: HIGH src/export.py:41, a title containing a comma splits the CSV row.
Fix: write rows through csv.writer; test_export_quotes_commas fails before, passes after.
Next review: 3f1c2a9..c91b5e2, the whole change at the new head.
```
