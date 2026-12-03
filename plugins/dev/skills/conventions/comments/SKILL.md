---
name: comments
description: Use when writing or reviewing explanatory comments in code, deciding whether a comment earns its place, or writing a TODO.
---

# Code comments

Owns when an explanatory comment belongs in code and how a TODO is written. Documentation of exported items follows each language's code-style convention.

- Comment only a legacy trap or non-obvious intent you can state in one specific sentence, such as a storage constraint, a concurrency guard or a serialisation quirk. Re-read every comment you added before calling a change done.
- Leave to names, types and the diff what they already say: cut a comment that repeats a name, says what the code does not do, defends an unquestioned choice, describes past behaviour, restates a documented convention or explains a redo after review.
- Put intent in a name first: a magic string becomes a named constant, a repeated check a method or property of the value, a repeated mapping one function.
- Write a TODO only when the comment implies future work: `TODO(<work item reference>)` for a deferred deliverable, a plain `TODO:` for a decision waiting on someone else.

## Check

For code you wrote or are reviewing, name the specific trap each comment records, and cut each that fails these rules.
