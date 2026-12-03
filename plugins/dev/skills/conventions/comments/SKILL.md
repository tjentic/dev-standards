---
name: comments
description: Use when writing or reviewing explanatory comments in code, deciding whether a comment earns its place, or writing a TODO.
---

# Code comments

Owns when an explanatory comment belongs in code and how a TODO is written. Documentation of exported items follows each language's own code-style convention.

- Write a comment only for a legacy trap or a non-obvious intent you can name in one specific sentence, such as a storage constraint, a concurrency guard or a serialisation quirk. Re-read every comment you added before calling a change done.
- Let names, types and the diff carry what they already say: no comment repeating a name, explaining what the code does not do, defending an unquestioned choice, describing past behaviour, restating a documented convention or explaining a redo after review.
- Put intent in a name first: a magic string becomes a named constant, a repeated check a method or property of the value, a repeated mapping one function.
- Write a TODO only when the comment implies future work. A deferred deliverable is `TODO(<work item reference>)`; a deferred decision waiting on someone else is a plain `TODO:`.
- In review, flag and cut every comment that fails these tests first.

```text
// An order holds one active reservation        above `struct ReservationAlreadyExists`: cut, the name says it.
// TODO(PAY-123): publish the refund event       a deferred deliverable.
// TODO: palette pending product sign-off        a deferred decision, no item.
```

## Check

For code you wrote or are reviewing, name the specific trap each comment records, and cut each one that fails.
