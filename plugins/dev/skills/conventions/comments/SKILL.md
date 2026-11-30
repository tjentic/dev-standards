---
name: comments
description: Use when writing or reviewing explanatory comments in code, deciding whether a comment earns its place, or writing a TODO.
---

# Code comments

Owns when an explanatory comment belongs in code and how a TODO is written. Documentation of exported items follows each language's own code-style convention.

## Agreed

- Default to zero comments. Write one only for a legacy trap or a non-obvious intent you can name in one specific sentence, such as a storage constraint, a concurrency guard or a serialisation quirk. If you cannot name the trap, there is no comment. Re-read every comment you added before calling a change done. Why: comment noise is the most common review finding, and whole pull requests have been spent cleaning it up. Source: [TJ Agents `company:comments`](https://github.com/tj-agents/company/blob/db2ceba8edfd88aeb3210fea50bed8a1685caa79/plugins/company/skills/comments/SKILL.md).
- Don't restate what the code, a name or a type already says. The usual miss is a comment above a type, field or method that repeats its name. Why: the name is the documentation. Source: [TJ Agents `company:comments`](https://github.com/tj-agents/company/blob/db2ceba8edfd88aeb3210fea50bed8a1685caa79/plugins/company/skills/comments/SKILL.md).
- Don't explain what the code does not do, defend a choice nobody questioned, or describe how the code used to behave. Don't restate a convention the team already documents. When you change code in response to review, leave no comment explaining the redo. Why: that is review talk, and the diff and the pull request description carry it. Source: [TJ Agents `company:comments`](https://github.com/tj-agents/company/blob/db2ceba8edfd88aeb3210fea50bed8a1685caa79/plugins/company/skills/comments/SKILL.md).
- Put intent in a name before a comment: a magic string becomes a named constant, a repeated check becomes a method or property of the value, and a repeated mapping becomes one function. Why: a name is checked by the compiler and a comment is not. Source: [TJ Agents `company:comments`](https://github.com/tj-agents/company/blob/db2ceba8edfd88aeb3210fea50bed8a1685caa79/plugins/company/skills/comments/SKILL.md).
- Write a TODO only when the comment literally implies future work. A deferred deliverable is `TODO(<work item reference>)`. A deferred decision that waits on someone else is a plain `TODO:`, because a decision is not a work item. Why: a TODO that names its item can be found and closed. Source: [TJ Agents `company:comments`](https://github.com/tj-agents/company/blob/db2ceba8edfd88aeb3210fea50bed8a1685caa79/plugins/company/skills/comments/SKILL.md).
- In review, flag and cut every comment that fails these tests before anything else. Source: [TJ Agents `company:comments`](https://github.com/tj-agents/company/blob/db2ceba8edfd88aeb3210fea50bed8a1685caa79/plugins/company/skills/comments/SKILL.md).

```text
// An order holds one active reservation        above `struct ReservationAlreadyExists`: cut, the name says it.
// TODO(PAY-123): publish the refund event       a deferred deliverable.
// TODO: palette pending product sign-off        a deferred decision, no item.
```

## Check

For code you wrote or are reviewing, name the specific trap each comment records, and cut each one that fails.
