---
name: write-design
description: Use to write a design for a big plan, get it reviewed independently against the project's selected conventions and accepted by the user, then build it in steps and document what shipped.
---

# Write and review a design

Follow this procedure for work that `dev:design` says needs a design. The convention owns what the design contains; this task owns the order of the work and who does what.

1. **Decide whether it needs a design.** Apply the rule in `dev:design`, with any work a plugin or the project names and any opt-out the user or project gives. Decide yourself and say which way in a line; never ask the user whether they want one. If the work does not need one, carry on. Source: [TJ Agents `company:design-first`](https://github.com/tj-agents/company/blob/db2ceba8edfd88aeb3210fea50bed8a1685caa79/plugins/company/skills/design-first/SKILL.md); Tommy, 2026-12-01.
2. **Read before writing.** Read the code, the contributor instructions and the existing designs for the area the change touches. The background and the risks come from what the code does today, not from memory. Source: [TJ Agents `work:design`](https://github.com/tj-agents/work/blob/4a05cc53dd081d25c48f3e787b899f2979da65c4/.agents/work/utility/design/SKILL.md) (its closing line records when the code was read).
3. **Write the design** where `dev:design` says it lives, with every part it lists. Set its status to proposed.
4. **Apply the stack checklists.** Run the `dev:review` resolver (`scripts/conventions.py --host <host> --project .`) and read each returned convention named `design-checklist`. Answer every decision it lists in the design. Source: [TJentic plan, design before code](https://github.com/tjentic/tjentic/blob/c2f9be2068cc75fd391bb37cea39e891c21beec3/plans/migration/PLAN.md#design-before-code-in-every-project).
5. **Review it independently.** Ask a reviewer that did not write the design, such as another agent session, to read it against every convention the project selected, with those conventions as the main thing to check, not a side note. The reviewer looks for options never considered, missed failure modes, and rules the design breaks, not for wording. Rate findings as `dev:review-findings` does, fix them, and review again only what changed. Why: the author cannot see what they left out. Source: [TJentic plan, design before code](https://github.com/tjentic/tjentic/blob/c2f9be2068cc75fd391bb37cea39e891c21beec3/plans/migration/PLAN.md#design-before-code-in-every-project).
6. **Hand it to the user.** Give the user the link and wait for their go. The colleague who owns the area may talk it through with the user; offer that only as an option. Never set the status to accepted yourself. Why: the user's approval is the gate, and only they can give it. Source: [TJ Agents `company:design-first`](https://github.com/tj-agents/company/blob/db2ceba8edfd88aeb3210fea50bed8a1685caa79/plugins/company/skills/design-first/SKILL.md) steps 2 to 4.
7. **Build in steps.** Split the work into steps that each leave the project building and passing, with its own acceptance cases taken from the design's tests. Each pull request links the design. Source: [TJentic plan, design before code](https://github.com/tjentic/tjentic/blob/c2f9be2068cc75fd391bb37cea39e891c21beec3/plans/migration/PLAN.md#design-before-code-in-every-project).
8. **Keep it true.** When review or the build changes the approach, update the design first, as `dev:design` describes.
9. **Document what shipped.** In the last step's pull request, write or update the project's docs from the design's plan, in the present tense, and mark the design built, as `dev:design` describes. Why: the docs, not the design, tell the next reader how the project works. Source: Tommy, 2026-12-01.

## Check

Check that the design was reviewed by someone other than its author, that the user accepted it before any non-draft pull request, and that each step names the acceptance cases it satisfies. Check that the last step documented what shipped and marked the design built.
