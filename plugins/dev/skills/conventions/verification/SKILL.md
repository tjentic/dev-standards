---
name: verification
description: Use before pushing, while waiting on CI, or after a red run, to choose which checks run locally and which in CI and to handle failing tests and suspected flakes.
---

# Verification

Owns which checks run locally and which in CI, waiting on CI, and handling a red run.

- Before pushing, run locally what covers the change: the fast checks, such as format, lint and type checks, the build and focused tests for the changed behaviour, each on the smallest target covering the changed files and their consumers, a changed signature's callers included. Leave the full suite, matrices, integration, end-to-end and supported-platform runs to CI where it runs them on the exact PR head, and run locally each relevant check it won't. Run once locally a path no cheaper check executes, where its environment exists.
- Verify a user-facing change through its real entry point, such as the installed command or a visible browser.
- Wait on CI with one watcher per PR or run that notifies on completion, reading the forge once each time it wakes. Give the watcher a duration budget that wakes you when it expires. When a check runs well past its usual time, such as twice it, treat it as a hang instead of waiting on, unless it is only queued or waiting for approval: read its log, or where the forge serves none for a running job, inspect its step status and cancel the run to get one only where you have authority to, then rerun it, since cancelling stops every job in the run. `github-actions:reliability` owns a workflow's own timeouts.
- On a red run, read the remote log first, reproduce only the failing scope, fix it, run its focused regression and push once.
- Fix a failing test at its root cause wherever it lives, and change a timeout only with a diagnosis you can state. A test never discovered, or a build with no result, is not a red run.
- For a suspected flake, read each job's conclusion, since a skipped job leaves its workflow green. Compare the failure with the last genuine pass in CI history: step durations against fixed budgets, build configuration, how the suite is invoked and `git log -S` on the failing names. Classify it, fix its target and state the margin the fix buys.

| Class | Signature | Fix target |
| --- | --- | --- |
| Regression | The same tests fail every run and bisect to a commit | That change |
| Budget race | Whatever runs last fails; a faster environment passes | The exceeded budget |
| True flake | Passes and fails on identical code in the same environment | The nondeterminism |

```sh
gh api "repos/{owner}/{repo}/actions/runs/<run-id>/jobs" --jq '[.jobs[] | .conclusion] | join(",")'
```

## Check

Check that local checks cover the change's consumers, CI runs the rest on the exact head, and each red run is fixed at its classified cause.
