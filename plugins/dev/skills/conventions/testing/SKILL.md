---
name: testing
description: Use when deciding which tests to write, what a test asserts or whether it uses a mock, fake or stub, and when reviewing tests for ones that should be cut.
---

# Testing

Owns which tests to write: the behaviour each covers, its tier, what it asserts and when it uses a double. Each language's testing convention, such as `python:testing`, owns layout, names, fixtures and how doubles are built; [verification](../verification/SKILL.md) owns where checks run and failing tests; [delivery](../delivery/SKILL.md) owns a defect's regression test.

- Test each behaviour once, through the interface its callers use, reaching a private helper through its public callers. Name the test after the behaviour.
- Unit-test logic with many cases of its own, such as a calculation, validator, decision table or state transition, in memory with no database, network, host or container. Integration-test code that connects things, such as a handler, service, repository, adapter or wiring, through its real entry point against real infrastructure reset between tests. When unsure, write the integration test. Run the focused tests locally; CI runs the integration tier on the PR head.
- Tier a regression test by the code that failed, and show it failing before the repair as delivery says.
- Assert on the result or state a caller can observe, so the test fails when the behaviour breaks; rewrite or delete one that passes with the code under test stubbed out. Assert on a call only when the call is the behaviour: its count or order matters, or no real implementation or fake can show the effect.
- Use a collaborator's real implementation. Double only a boundary the test can't own, such as the network, clock, randomness, another service or a paid API, and prefer a fake there, including a fake of a port the project defines for it. Move a test that needs several mocked collaborators to the nearest real boundary.
- Write the fewest tests that cover each behaviour and each failure a caller can observe, using one table-driven test for several inputs to one behaviour. Cut a test that exists only for a guard clause, delegation, accessor or coverage number, repeats another or pins an implementation detail. Keep every regression test, even one for a missing guard, and every behaviour a design's acceptance case covers, though you may fold them into a table or reword them to assert observable state, keeping each input and expected result.

## Check

For each test, name its behaviour and picture the code under test stubbed out; rewrite or cut each that would still pass, repeats another, reaches past the public interface, or mocks what it could own or fake.
