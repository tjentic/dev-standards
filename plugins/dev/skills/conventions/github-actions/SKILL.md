---
name: github-actions
description: Use when writing or reviewing a GitHub Actions workflow or action under .github/, for permissions, pinning, required checks, job reliability and publishing.
---

# GitHub Actions

Owns workflow security, action pinning, required checks, job reliability and publishing.

## Agreed

- Set top-level `permissions: contents: read`. A job needing more restates its full list, because a job's
  block replaces the top-level one; an aggregate job sets `permissions: {}`. Enforced by zizmor
  `excessive-permissions`. Source: GitHub Actions secure-use reference.
- Pin every remote action and reusable workflow to a full commit SHA with a trailing `# vX.Y.Z` comment,
  never a branch or tag. Local `./` actions are exempt. Let Dependabot or Renovate move the pins. Why: a
  moved tag ran attacker code in the tj-actions/changed-files compromise. Enforced by zizmor
  `unpinned-uses`. Source: GitHub changelog, 2025-08-15 (SHA-pinning policy).
- Set `persist-credentials: false` on `actions/checkout`. Why: a stored token is readable by every later
  step. Enforced by zizmor `artipacked`.
- Pass untrusted values (`github.event.*` text, `github.head_ref`, `inputs.*`) through `env:`, never as
  `${{ }}` inside `run:` or `script:`. Never use `pull_request_target` to check out PR code. Enforced by
  zizmor `template-injection` and `dangerous-triggers`. Source: GitHub Actions secure-use reference.
- Put a secret in the `env:` of the step that uses it, never workflow-level `env:`. Identifiers that are not
  credentials are `vars`. Sign in to a cloud with OIDC federation, granting `id-token: write` only to the job
  that signs in. Source: GitHub Actions secure-use and OIDC references.
- Validate workflows in CI with actionlint and zizmor. Source: TJ Agents GitHub Actions testing contract.
- Require one aggregate job (`if: always()`, `needs:` every gate, failing unless each result is `success`)
  as the only required check. Every required check runs on every PR without path filters; otherwise that PR
  can never merge. Why: jobs can be added without editing the ruleset, and a skipped job is not a pass.
  Source: TJ Agents GitHub Actions testing contract and merge policy.
- Every workflow sets `concurrency:`. Verification cancels superseded runs; deploys, applies and teardowns
  use a fixed group per environment and never cancel in progress. Every executing job sets
  `timeout-minutes`. Source: TJ Agents GitHub Actions error contract.
- Take toolchain versions from repository files, not numbers repeated in YAML, and use the setup actions'
  built-in caching. Start a multi-line bash `run:` with `set -euo pipefail`. Prefer first-party and vendor
  actions; a short script beats a single-purpose marketplace action. Source: TJ Agents GitHub Actions
  build, style and library contracts.
- Publish or deploy an immutable artifact that CI built and verified, such as an image digest or a versioned
  package. Release from a version tag whose commit passed CI on the default branch, and give each deploy
  target its own protected environment. A job that pushes to a protected default branch takes its
  credential from an environment limited to that branch. Source: TJ Agents GitHub Actions pipeline contract
  and merge policy.

```yaml
permissions:
  contents: read
jobs:
  check:
    runs-on: ubuntu-latest
    timeout-minutes: 15
    steps:
      - uses: actions/checkout@3d3c42e5aac5ba805825da76410c181273ba90b1 # v7.0.1
        with:
          persist-credentials: false
      - env:
          HEAD_REF: ${{ github.head_ref }}
        run: ./check "$HEAD_REF"
```

## Check

For a workflow under `.github/`, check permissions, pins, required checks and publishing.
