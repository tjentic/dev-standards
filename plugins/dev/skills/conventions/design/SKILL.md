---
name: design
description: Use when deciding whether a change needs an approved written design before code, or when checking what a design contains, where it lives, when it counts as agreed and what happens to it once built.
---

# Design before code

Owns which work needs an approved design before any code, what a design contains, where it lives, when it is agreed and what happens to it once built. The `dev:write-design` task is the procedure for writing and reviewing one.

## Agreed

### Which work needs a design

- Write the design first for a big plan with many things to consider, such as a new product or feature, a large refactor, or a change with several viable options, real trade-offs, or failure modes that are costly or hard to undo. A regular story whose implementation is clear needs no design, and neither does a chore, a trivial change or one whose approach is obvious. Judge it yourself and say which way you went in one line; never ask the user whether they want one. A design page wanted for other work, such as a spike or an options page, is written without this gate: it needs no approval before code. Why: code is cheap now and a missed approach is not. Reviewing whether code looks right misses whole failure modes, such as load on a consumer, alerting, unknown subscribers and the readiness of whatever depends on it, and writing the approach in plain English forces them out. A design for routine work only slows it down, and asking every time is noise. Source: [TJ Agents `company:design-first`](https://github.com/tj-agents/company/blob/db2ceba8edfd88aeb3210fea50bed8a1685caa79/plugins/company/skills/design-first/SKILL.md); [TJentic plan, design before code](https://github.com/tjentic/tjentic/blob/c2f9be2068cc75fd391bb37cea39e891c21beec3/plans/migration/PLAN.md#design-before-code-in-every-project) (Tommy, 2026-11-30); Tommy, 2026-12-01.
- A selected plugin or the project's `AGENTS.md` may name work that always needs a design, such as a database migration at an employer, or turn designs off for the project. The user may skip the design for one change by saying so. The user's word wins over the project's instructions, and the project's over a plugin. Why: how much can go wrong differs. At an employer even a migration can break other teams' data, while a personal project can rebuild its database, and the person doing the work keeps the last say. Source: Tommy, 2026-12-01.
- Follow and link every accepted design that decides part of a change's approach. A change that departs from one follows the rule for a changed approach below. Judge what they leave undecided, with how it meets what they decide, by the rules above. A change that follows them, departs from none and needs no design for the rest needs no new design and no new go: build it. Why: the approach is already agreed, so a second design repeats the work and holds code in draft for nothing. Source: Tommy, 2026-12-01; [dev-standards#13](https://github.com/tjentic/dev-standards/issues/13).

### Where it lives

- Put the design in the repository's `designs/` folder as `designs/<change>.md`, unless the project's `AGENTS.md` names another place, and never under `docs/`. A project that keeps designs elsewhere, such as a wiki, puts each under the feature or area it changes and follows that place's own conventions for templates and statuses. Why: `docs/` tells a reader how the project works now, and a proposal there reads as fact. A project keeps the say over where its designs live. Source: [TJentic plan, design before code](https://github.com/tjentic/tjentic/blob/c2f9be2068cc75fd391bb37cea39e891c21beec3/plans/migration/PLAN.md#design-before-code-in-every-project); [TJ Agents `work:design`](https://github.com/tj-agents/work/blob/4a05cc53dd081d25c48f3e787b899f2979da65c4/.agents/work/utility/design/SKILL.md); Tommy, 2026-12-01.

### What a design contains

- A design covers each of these, in plain words, with a reason beside every part, rule and decision. How the page is laid out is the project's documentation convention, not this one. Why: each part forces out one kind of gap. Source: [TJ Agents `work:design`](https://github.com/tj-agents/work/blob/4a05cc53dd081d25c48f3e787b899f2979da65c4/.agents/work/utility/design/SKILL.md); [TJentic plan](https://github.com/tjentic/tjentic/blob/c2f9be2068cc75fd391bb37cea39e891c21beec3/plans/migration/PLAN.md#design-before-code-in-every-project).
  - **The problem**: what breaks without the change, and why the obvious shortcut fails.
  - **The boundary**: what is inside the change, what is outside it, and what it talks to.
  - **The plan**: the mechanism, with each rule and why it holds, in the present tense, as the system works once built. Why: it then becomes the reader's page without a rewrite. Source: Tommy, 2026-12-01.
  - **The decisions**: each marked decided or undecided, with the options considered, which was chosen, rejected or dropped and why, and what was given up.
  - **What could go wrong**: each risk and what is done about it, covering load on consumers, alerting, unknown subscribers, readiness of what depends on it, re-runs and partial failure, and writes that destroy good data.
  - **The tests**: the acceptance cases that show it works, each stated as something to observe.
  - **Running it**: prerequisites, the steps for each environment, their order and the rollback.
  - **The open questions**, each with someone who will answer it.
  - **The delivery**: the steps or pull requests and the state of each. The last step documents what shipped.
  - **The status and the change log**: whether it is proposed, accepted, built or superseded, and a dated line for every change to the approach, then a closing line saying what was not verified and when the code was read.
- Apply the design checklist of every plugin the repository selects, such as `rust:design-checklist`: each decision it lists is answered in the design, or the design says why it does not apply. Why: the stack's own standards say which decisions a design must settle, and a design that skips them is reviewed against them later at higher cost. Source: [TJentic plan, design before code](https://github.com/tjentic/tjentic/blob/c2f9be2068cc75fd391bb37cea39e891c21beec3/plans/migration/PLAN.md#design-before-code-in-every-project).

### When it is agreed

- Code waits for the user's go. Give the user the link and wait. Why: the user's read is where gaps surface. Source: [TJ Agents `company:design-first`](https://github.com/tj-agents/company/blob/db2ceba8edfd88aeb3210fea50bed8a1685caa79/plugins/company/skills/design-first/SKILL.md).
- The colleague who owns the area the change touches may talk the design through with the user, on a call if needed. That is optional: the user decides whether it is worth it. Source: [TJ Agents `company:design-first`](https://github.com/tj-agents/company/blob/db2ceba8edfd88aeb3210fea50bed8a1685caa79/plugins/company/skills/design-first/SKILL.md) step 3.
- The design is agreed when the user sets or confirms its status as accepted. Until then, code goes only into draft pull requests. Once it is accepted, mark them ready as [pull requests](../pull-requests/SKILL.md) allows. Every pull request links the design. Why: a draft says the approach is still open, and the link lets a reviewer check the code against the decision. Source: [TJ Agents `company:design-first`](https://github.com/tj-agents/company/blob/db2ceba8edfd88aeb3210fea50bed8a1685caa79/plugins/company/skills/design-first/SKILL.md) step 4.
- Until it is built, when the approach changes, including through review, update the design and its change log before the code, return its status to proposed and its open pull requests to draft until the user accepts it again. Why: a design that disagrees with the code misleads the next reader. Source: [TJ Agents `company:design-first`](https://github.com/tj-agents/company/blob/db2ceba8edfd88aeb3210fea50bed8a1685caa79/plugins/company/skills/design-first/SKILL.md) step 5.

### Once it is built

- The last step's pull request describes what shipped in the project's docs, in the present tense, starting from the design's plan, and sets the design's status to built with a link to that page. Why: a reader learns how the project works from its docs, not from a proposal. Source: Tommy, 2026-12-01; [PEP 1](https://peps.python.org/pep-0001/) ("Formal documentation of the expected behavior should be maintained elsewhere").
- A built design is frozen: fix a broken link or a typo, nothing else. A later change to the approach gets a new design that names the one it supersedes, and the old one is marked superseded. Why: the frozen design keeps the reasons and the options given up as they stood when decided, and the docs carry what is true now. Source: [PEP 1](https://peps.python.org/pep-0001/) ("a historical document rather than a living specification"); [Nygard, Documenting Architecture Decisions](https://www.cognitect.com/blog/2011/11/15/documenting-architecture-decisions) ("keep the old one around, but mark it as superseded").

```text
Request: add retries to the export job. Several options (retry in place, a queue, a dead-letter table); a partial export can write twice.
Design needed: write it in designs/export-retries.md with the options and the double-write risk, status proposed. Wait for the user's go.
Built: the last pull request writes docs/export/README.md from the design's plan and marks designs/export-retries.md built.
Request: add the column a story asks for to the CSV export. Clear implementation: "No design: a small story with an obvious approach."
```

## Check

For a change that needs a design or follows an accepted one, check before any non-draft pull request that what accepted designs leave undecided, judged with how it meets what they decide, needs no design or has one the user accepted, and that every pull request links each design the change follows or departs from. For any change that departs from an accepted design, check that the design was updated and accepted again before any non-draft pull request, and that every pull request links it. Check that a design written for the change lives outside `docs/` and covers each part above and each selected plugin's checklist. Once it is built, check that the project's docs describe what shipped and that the design is marked built.
