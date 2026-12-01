---
name: write-design
description: Use to write a design for substantive work whose approach no accepted design decides, get it reviewed independently against the project's selected conventions and accepted by the user, then build it in steps.
---

# Write and review a design

Follow this procedure for work that `dev:design` says needs a design; step 1 sends work that follows accepted designs, departs from none and needs no design for the rest straight to the build. The convention owns what the design contains; this task owns the order of the work and who does what.

1. **Decide whether it needs a design.** First look for accepted designs that decide any part of the change's approach, and link each one. If the change departs from none of them, and what they leave undecided, judged with how it meets what they decide, needs no design, say so in a line and continue at step 7. Otherwise apply the rule in `dev:design`; if the work does not need a design, say so in a line and carry on. Source: [TJ Agents `company:design-first`](https://github.com/tj-agents/company/blob/db2ceba8edfd88aeb3210fea50bed8a1685caa79/plugins/company/skills/design-first/SKILL.md); Tommy, 2026-12-01; [dev-standards#13](https://github.com/tjentic/dev-standards/issues/13).
2. **Read before writing.** Read the code, the contributor instructions and the existing designs for the area the change touches. The background and the risks come from what the code does today, not from memory. Source: [TJ Agents `work:design`](https://github.com/tj-agents/work/blob/4a05cc53dd081d25c48f3e787b899f2979da65c4/.agents/work/utility/design/SKILL.md) (its closing line records when the code was read).
3. **Write the design** where `dev:design` says it lives, with every part it lists. Set its status to proposed.
4. **Apply the stack checklists.** Run the `dev:review` resolver (`scripts/conventions.py --host <host> --project .`) and read each returned convention named `design-checklist`. Answer every decision it lists in the design. Source: [TJentic plan, design before code](https://github.com/tjentic/tjentic/blob/c2f9be2068cc75fd391bb37cea39e891c21beec3/plans/migration/PLAN.md#design-before-code-in-every-project).
5. **Review it independently.** Ask a reviewer that did not write the design, such as another agent session, to read it against every convention the project selected, with those conventions as the main thing to check, not a side note. The reviewer looks for options never considered, missed failure modes, and rules the design breaks, not for wording. Rate findings as `dev:review-findings` does, fix them, and review again only what changed. Why: the author cannot see what they left out. Source: [TJentic plan, design before code](https://github.com/tjentic/tjentic/blob/c2f9be2068cc75fd391bb37cea39e891c21beec3/plans/migration/PLAN.md#design-before-code-in-every-project).
6. **Hand it to the user.** Give the user the link and wait for their go. The colleague who owns the area may talk it through with the user; offer that only as an option. Never set the status to accepted yourself. Why: the user's approval is the gate, and only they can give it. Source: [TJ Agents `company:design-first`](https://github.com/tj-agents/company/blob/db2ceba8edfd88aeb3210fea50bed8a1685caa79/plugins/company/skills/design-first/SKILL.md) steps 2 to 4.
7. **Build in steps.** Split the work into steps that each leave the project building and passing, with its own acceptance cases taken from the design's tests, or stated in the pull request where the designs it follows have none that fit. Each pull request links each design the change follows or departs from. Source: [TJentic plan, design before code](https://github.com/tjentic/tjentic/blob/c2f9be2068cc75fd391bb37cea39e891c21beec3/plans/migration/PLAN.md#design-before-code-in-every-project).
8. **Keep it true.** When review or the build changes the approach, update the design first, as `dev:design` describes.

## Check

For a design written through this task, check that it was reviewed by someone other than its author and that the user accepted it before any non-draft pull request. Check that each step names the acceptance cases it satisfies.
