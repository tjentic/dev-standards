---
name: verification
description: Use before pushing, while waiting on CI, or after a red run, to choose which checks run locally and which in CI and to handle failing tests and suspected flakes.
---

# Verification

Owns which checks run locally and which in CI, waiting on CI, and handling a red run.

## Agreed

- Locally, run the repository's defined checks, the smallest build covering every consumer of the change and
  focused tests for the changed behavior. Full matrices, integration, end-to-end and supported-platform runs
  belong to CI on the exact PR head. Coverage follows what consumes the change: a changed signature is
  covered by building its callers. Run a path no cheaper check executes once locally when the environment
  exists. Source: TJ Agents remote-validation policy and validation-efficiency findings.
- Verify a user-facing change through its real entry point, such as the installed command or a visible
  browser. A running server, HTTP 200 or a passing headless fixture does not prove what the user sees.
  Source: TJ Agents browser acceptance; TJentic contributor instructions.
- Wait on CI through one watcher per PR or run that notifies on completion, and read the forge once each
  time it wakes. Never poll in model turns or in a sleep loop. Source: TJ Agents remote-validation policy.
- On a red CI run, read the remote log first, reproduce only the failing scope, fix it, run its focused
  regression and push once. Source: TJ Agents remote-validation policy.
- Fix a failing test at its root cause wherever it lives. Never disable, skip, quarantine or mark a test
  flaky, or raise a timeout, to get past it; a timeout change needs a diagnosis you can state. A test that
  was never discovered, or a build that produced no result, is not a red run. Source: TJ Agents
  failing-tests workflow.
- Before fixing a suspected flake, read conclusions per job, because a skipped job leaves its workflow
  green. Find the last genuine pass in CI history, never a local log, and compare it with the failure:
  step durations against fixed budgets, build configuration, how the suite is invoked and `git log -S` on
  the failing names. Classify it before fixing, and after the fix state the margin it buys. Never relabel a
  budget race as a flake to justify raising a limit. Source: TJ Agents failure-provenance contract.

| Class | Signature | Fix target |
| --- | --- | --- |
| Regression | The same tests fail every run and bisect to a commit | That change |
| Budget race | Whatever runs last fails; a faster environment passes | The exceeded budget |
| True flake | Passes and fails on identical code in the same environment | The nondeterminism |

```sh
gh api "repos/{owner}/{repo}/actions/runs/<run-id>/jobs" --jq '[.jobs[] | .conclusion] | join(",")'
```

## Check

Before pushing, while waiting on CI or after a red run, choose which checks run where.
