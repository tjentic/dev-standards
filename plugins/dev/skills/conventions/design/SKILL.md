---
name: design
description: Use when deciding whether a change needs an approved written design before code, or when checking what a design page contains, where it lives and when it counts as agreed.
---

# Design before code

Owns which work needs an approved design before any code, what a design contains, where it lives and when it is agreed. The `dev:write-design` task is the procedure for writing and reviewing one.

## Agreed

### Which work needs a design

- Write the design first for substantive work whose approach needs questioning: several viable options, real trade-offs, or failure modes that are costly or hard to undo. Never for a chore, a trivial change or one whose approach is obvious. A design page wanted for other work, such as a spike or an options page, is written without this gate: it needs no approval before code. Why: code is cheap now and a missed approach is not. Reviewing whether code looks right misses whole failure modes, such as load on a consumer, alerting, unknown subscribers and the readiness of whatever depends on it, and writing the approach in plain English forces them out. Source: [TJ Agents `company:design-first`](https://github.com/tj-agents/company/blob/db2ceba8edfd88aeb3210fea50bed8a1685caa79/plugins/company/skills/design-first/SKILL.md); [TJentic plan, design before code](https://github.com/tjentic/tjentic/blob/c2f9be2068cc75fd391bb37cea39e891c21beec3/plans/migration/PLAN.md#design-before-code-in-every-project) (Tommy, 2026-11-30).
- A change whose approach one or more accepted designs already decide needs no new design and no new go: follow them, link them from the pull request and build. Accepted designs cover a change only when together they decide its approach. Judge what accepted designs leave undecided, together with how it meets what they decide, by the rule above; a change that departs from an accepted design follows the rule for a changed approach below. Why: the approach is already agreed, so a second design repeats the work and holds code in draft for nothing. Source: Tommy, 2026-12-01; [dev-standards#13](https://github.com/tjentic/dev-standards/issues/13).

### Where it lives

- Put the design in the repository's `docs/` folder, named for the change, unless the project's `AGENTS.md` names another place. A project that documents elsewhere, such as a wiki, puts it under the feature or area it changes and follows that place's own conventions for templates and statuses. Why: the design then sits where the next contributor looks, and a project keeps the say over where. Source: [TJentic plan, design before code](https://github.com/tjentic/tjentic/blob/c2f9be2068cc75fd391bb37cea39e891c21beec3/plans/migration/PLAN.md#design-before-code-in-every-project); [TJ Agents `work:design`](https://github.com/tj-agents/work/blob/4a05cc53dd081d25c48f3e787b899f2979da65c4/.agents/work/utility/design/SKILL.md).

### What a design contains

- A design covers each of these, in plain words, with a reason beside every part, rule and decision. How the page is laid out is the project's documentation convention, not this one. Why: each part forces out one kind of gap. Source: [TJ Agents `work:design`](https://github.com/tj-agents/work/blob/4a05cc53dd081d25c48f3e787b899f2979da65c4/.agents/work/utility/design/SKILL.md); [TJentic plan](https://github.com/tjentic/tjentic/blob/c2f9be2068cc75fd391bb37cea39e891c21beec3/plans/migration/PLAN.md#design-before-code-in-every-project).
  - **The problem**: what breaks without the change, and why the obvious shortcut fails.
  - **The boundary**: what is inside the change, what is outside it, and what it talks to.
  - **The plan**: the mechanism, with each rule and why it holds.
  - **The decisions**: each marked decided or undecided, with the options considered, which was chosen, rejected or dropped and why, and what was given up.
  - **What could go wrong**: each risk and what is done about it, covering load on consumers, alerting, unknown subscribers, readiness of what depends on it, re-runs and partial failure, and writes that destroy good data.
  - **The tests**: the acceptance cases that show it works, each stated as something to observe.
  - **Running it**: prerequisites, the steps for each environment, their order and the rollback.
  - **The open questions**, each with someone who will answer it.
  - **The delivery**: the steps or pull requests and the state of each.
  - **The status and the change log**: whether it is proposed or accepted, and a dated line for every change to the approach, then a closing line saying what was not verified and when the code was read.
- Apply the design checklist of every plugin the repository selects, such as `rust:design-checklist`: each decision it lists is answered in the design, or the design says why it does not apply. Why: the stack's own standards say which decisions a design must settle, and a design that skips them is reviewed against them later at higher cost. Source: [TJentic plan, design before code](https://github.com/tjentic/tjentic/blob/c2f9be2068cc75fd391bb37cea39e891c21beec3/plans/migration/PLAN.md#design-before-code-in-every-project).

### When it is agreed

- Code for a design these rules require, new or amended, waits for the user's go. Give the user the link and wait. Why: the user's read is where gaps surface. Source: [TJ Agents `company:design-first`](https://github.com/tj-agents/company/blob/db2ceba8edfd88aeb3210fea50bed8a1685caa79/plugins/company/skills/design-first/SKILL.md).
- The colleague who owns the area the change touches may talk the design through with the user, on a call if needed. That is optional: the user decides whether it is worth it. Source: [TJ Agents `company:design-first`](https://github.com/tj-agents/company/blob/db2ceba8edfd88aeb3210fea50bed8a1685caa79/plugins/company/skills/design-first/SKILL.md) step 3.
- A required design is agreed when the user sets or confirms its status as accepted. Until then, its code goes only into draft pull requests. Once it is accepted, mark them ready as [pull requests](../pull-requests/SKILL.md) allows. Every pull request links every design the change writes or amends, whatever its status, and each other accepted design it follows. Why: a draft says the approach is still open, and the link lets a reviewer check the code against the decision. Source: [TJ Agents `company:design-first`](https://github.com/tj-agents/company/blob/db2ceba8edfd88aeb3210fea50bed8a1685caa79/plugins/company/skills/design-first/SKILL.md) step 4; Tommy, 2026-12-01; [dev-standards#13](https://github.com/tjentic/dev-standards/issues/13).
- When the approach changes, including through review, update the design and its change log before the code, return its status to proposed and its open pull requests to draft until the user accepts it again. Why: a design that disagrees with the code misleads the next reader. Source: [TJ Agents `company:design-first`](https://github.com/tj-agents/company/blob/db2ceba8edfd88aeb3210fea50bed8a1685caa79/plugins/company/skills/design-first/SKILL.md) step 5.

```text
Request: add retries to the export job. Several options (retry in place, a queue, a dead-letter table); a partial export can write twice.
Design needed: write it in docs/export-retries.md with the options and the double-write risk, status proposed. Wait for the user's go.
Request: rename a function across one module. Obvious approach, no design.
```

## Check

Check that every pull request, drafts included, links every design the change writes or amends, whatever its status, and each other accepted design it follows. For a change that needs a design, amends one, or follows or departs from an accepted design, check before any non-draft pull request that what accepted designs leave undecided, judged with how it meets what they decide, needs no design of its own or has one the user accepted, and that any departure from an accepted design has been amended into it and accepted again. Check that a design written for the change covers each part above and each selected plugin's checklist.
