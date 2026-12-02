---
name: review-findings
description: Use when scoping a review, rating or reporting findings, or fixing findings and getting the change reviewed again.
---

# Review findings

Owns the scope of a review, finding severity, and how findings are fixed and reviewed again. The `dev:review`
skill runs the review itself.

## Agreed

- A review covers one fixed candidate: the full base and head commit IDs and the diff between them. Later
  commits belong to a later pass. A head whose tree matches an already reviewed head counts as reviewed.
  Source: TJ Agents review lifecycle.
- Severity: `CRITICAL` is an immediately exploitable security, data-loss or catastrophic availability defect;
  `HIGH` a likely correctness, security or boundary failure with material impact; `MEDIUM` a concrete defect
  with limited impact; `LOW` a concrete rule violation with small impact. Every severity is actionable, and
  confidence is reported separately. Source: TJ Agents review lifecycle.
- Report a finding with its file and line, triggering condition, consequence, and the convention it breaks
  or the failure it demonstrates. Drop preferences, issues CI already reports, and pre-existing defects the
  change neither exposes nor worsens. Source: TJ Agents review utility.
- A triggering condition names the real caller, input or upstream contract that produces it. Drop a finding
  about a case nothing produces, and add no code to handle it. Why: handling for a case nothing produces is
  code no caller needs, and it stays to be maintained until someone removes it. Source: Tommy, 2026-12-01.
- A review-only request ends at the findings. Fix them only when the user asks or the implementing work
  covers it. Source: TJ Agents review-fix workflow.
- Fix each finding on the reviewed branch, one finding or tightly coupled group at a time, with a test that
  fails before the fix and passes after it where the defect is testable. Keep each finding's text and
  severity and record its disposition with the evidence. Move a finding elsewhere only when it pre-existed
  and the change does not worsen it, and record it in the project's tracker with a resolution condition.
  Source: TJ Agents review lifecycle and review-fix workflow.
- Review again only the delta the fixes added. After a rebase, compare the patch series with
  `git range-diff` and review only the changed patches. If the earlier range cannot be recovered, say so
  and review the whole change; never guess a baseline. Source: TJ Agents incremental review.

```text
Review 3f1c2a9..8e04d17: HIGH src/export.py:41, a title containing a comma splits the CSV row.
Fix: write rows through csv.writer; test_export_quotes_commas fails before, passes after.
Next review: 8e04d17..c91b5e2 only.
```

## Check

For review findings, use the shared severity and fix them on the reviewed branch. Run the review itself with `dev:review`.
