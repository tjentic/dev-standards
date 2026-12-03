---
name: testing
description: Use when deciding which tests to write, what a test asserts or whether it uses a mock, fake or stub, and when reviewing tests for ones that should be cut.
---

# Testing

Owns which tests to write and what they exercise: the behaviour a test covers, its tier, what it asserts and when it uses a test double. Each language's testing convention, such as `python:testing` or `rust:testing`, owns layout, the name format, fixtures and the mechanics of doubles. [Verification](../verification/SKILL.md) owns which checks run where and failing tests, and [delivery](../delivery/SKILL.md) owns the regression test for a defect.

- Test behaviour through the interface its callers use: one test per behaviour, not per function or method, reaching a private helper through the public code that calls it. Name the test after the behaviour it shows.
- Choose the tier by what the code does. Logic with many cases of its own, such as a calculation, a validator, a decision table or a state transition, gets a unit test, which runs in memory with no database, network, host or container. Code whose job is to connect things, such as a handler, a service, a repository, an adapter or the wiring, gets an integration test through its real entry point against real infrastructure reset between tests. When in doubt, write the integration test. CI runs the integration tier on the PR head; locally you run the focused tests for the change.
- A regression test follows the same tiering, applied to the code that failed: a unit test through the public code that reaches failing logic, or an integration test for failing connecting code. Show it failing before the repair as [delivery](../delivery/SKILL.md) says.
- A test fails when the behaviour it covers breaks. Assert on the result or the state a caller can observe. Rewrite or delete a test that still passes with the code under test stubbed out, or whose main assertion is that a mock was called. Assert on a call only when the call is the behaviour: the number or order of calls matters, or no real implementation or fake can show the effect.
- Use the real implementation of a collaborator. Use a double only for a boundary the test can't own, such as the network, the clock, randomness, another service or a paid API, and there prefer a fake to a stub or mock; a fake of a port the project defines for such a boundary is fine. A test that needs several mocked collaborators belongs at the nearest real boundary. `python:testing` and `rust:domain-design` apply this rule with their own tools.
- Write the fewest tests that cover each behaviour and the failures a caller can observe. Cover several inputs to one behaviour with one table-driven test. A test added only for a guard clause, a delegation, an accessor or a coverage number is excess; a regression test for a defect is not, even when the defect was a missing guard. Delete a test you write or change that only repeats another or pins an implementation detail. Keep every regression test delivery requires and every behaviour a design's acceptance case covers; you may fold cases into a table-driven test or reword one to assert observable state, keeping each case's input and expected result.

```text
Change: placing an order checks stock, saves the order and emails a receipt.
Cut:  "place calls repository.save" mocks the repository and asserts the call; it passes with place stubbed out.
Cut:  "check_quantity rejects zero" tests a private helper that placing an order already covers.
Keep: "placing an order above stock is rejected" runs against the real database, reset between tests, and asserts the error and that no order is stored.
Keep: "placing an order stores it and sends a receipt" uses a fake mail server and asserts the stored order and the one message it received.
```

## Check

For each test you wrote or are reviewing, name the behaviour it shows and picture the code under test replaced by a stub. Rewrite or cut each test that would still pass, repeats another, reaches past the public interface, or mocks a boundary the test could own or a collaborator where the real implementation or a fake would do.
