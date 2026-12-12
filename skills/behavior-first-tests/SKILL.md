---
name: behavior-first-tests
description: "Write the failing test first when the test path is cheap and clear: a pure function, parser, reducer, money or permission rule, or a bug with a reproducible input. Triggers: test first, red-green, regression test, failing test, is this test any good, mutation check. Not for finding an unknown cause (debug-feedback-loop)."
---

# Behavior first tests

Grow a change one observable behavior at a time: a failing test first, the smallest change that passes it, then green. The same gate covers features and bugs.

## The gate

Use this when the user asks for test-first work, a failing test or a regression test, or when the test path is cheap and clear: a pure function, parser, reducer, state machine, money or permission path, or a bug with a reproducible input and a test file already nearby.

Skip it, and say in one line why, when the seam is unclear or the test would need broad harness setup, brittle mocks, slow end-to-end infrastructure, production-only state, vague reproduction steps or large unrelated fixture churn, or when the behavior is hardware-only. Then leave one assert-based check (see [No cheap seam](#no-cheap-seam)) and use the closest useful verification instead. Never skip silently.

Where the gate finds a cheap seam, run the red-green loop below. Where it finds none, the one assert-based check is the whole requirement and nobody needs to be asked.

## Seams: where tests go

A seam is the public boundary you test at: the interface where you observe behavior without reaching inside. Tests live at seams, never against internals. Before writing a test, name each seam under test in one line, with what it catches and what it misses; no test is written at an unnamed seam. You cannot test everything, so naming seams puts the effort on critical paths and complex logic instead of every edge case.

Choose the closest entry point that produces the promised result. For an empty reading list, assert on the message a reader sees: a test of the helper that counts items misses a view that never displays the result. If the interface itself is in question (how deep the module is, where the seam belongs, what it should expose), see [module-boundaries](../module-boundaries/SKILL.md).

Work in vertical slices: one test, one implementation, repeat. Each test is a tracer bullet that responds to what the last cycle taught you.

Mock at system boundaries only: external APIs, time, randomness, and sometimes the database or file system. Never mock your own modules or internal collaborators. A hand-made fake of a library you do not own encodes your guess about it. Rules, the SDK-style interface pattern and that trap: [when to mock](references/mocking.md).

## The loop

1. Pick one promised result. Derive the expected value from the caller's contract, a worked example or the specification, never by recomputing it the way the code does. Done when the expected value is written down from an independent source.
2. Write the test and run it against the old behavior. It must fail on the intended assertion. If it passes, check whether the feature already exists or whether the assertion misses the symptom. A missing dependency or broken fixture is a setup failure: fix that first, then get a failure on the intended assertion. Done when the quoted failure is the mismatch you predicted.
3. Write only enough code to pass it. No speculative features, no anticipating the next test. Done when the test is green.
4. Add the next case where the contract changes, such as a populated list that should still show its first book, and repeat. Done when every case written so far passes.

Refactoring is not part of the red-green cycle. It belongs to the review after green, with every case passing.

## Anti-patterns

- **Implementation-coupled.** The test mocks internal collaborators, tests private methods, or verifies through a side channel (querying the database instead of using the interface). The tell is a test that breaks on a refactor while behavior has not changed.
- **Tautological.** The assertion recomputes the expected value the way the code does (`expect(add(a, b)).toBe(a + b)`, a snapshot derived by hand the same way, a constant asserted equal to itself), so it passes by construction. Expected values come from an independent source of truth: a known-good literal, a worked example, the specification.
- **Mock drift.** A boundary mock returns, raises or writes something the real dependency never would, so the test passes against behavior that does not exist. Take the mock's behavior from an independent source: a recorded response, the dependency's documentation or types, or the real library loaded at the seam ([when to mock](references/mocking.md)).
- **Horizontal slicing.** All tests first, then all implementation. Bulk tests verify imagined behavior, test the shape of things rather than what users see, and commit you to a test structure before you understand the implementation. Slice vertically instead.

## Before you keep a test

1. Name the defect it must catch.
2. Inject that defect once and watch the test fail. Where practical, do it for real, not in your head. When you force the red by editing code or a fixture, diff the edited copy against the original first: an edit that did not land gives a red for some other reason.
3. Assert results and required absences through the public interface. `toBeDefined` catches a missing result but accepts a wrong one; check the particular value when correctness needs it. When a denied operation must send no email, exercise the denial, assert that the outbox is empty, and confirm the test goes red if the denied path sends.
4. A check that a mock was called is not a test. Check the payload or the resulting state when that is what establishes the contract.
5. Freeze a fixed value only when it is an explicit user-facing contract (a promised default, a documented instruction), and name the defect a changed value would cause. Do not freeze incidental constants or prompt wording.
6. Judge shared setup and the test body together. Calling the subject in a `beforeEach` is fine; asserting only on untouched fixture data is not.
7. Give logic with many branches (a parser, a state machine, money, permission or scoring rules) a mutation pass on a throwaway copy of the project, never the working tree. Plant one small defect at a time: flip a comparison, drop a branch, shift a constant by one, return early. Diff each mutant against the original before running it: a mutation that did not apply is a false survivor. Run the tests after each and read every survivor: it is either a missing test or an edit no caller can observe. Report the killed and surviving counts, never a word like "strong".

Good and bad examples in TypeScript and Python: [good and bad tests](references/tests.md).

## Bug fix

1. Understand the bug: the intended behavior, the current behavior, the affected path and the smallest observable reproduction.
2. Choose the narrowest executable check. Prefer the unit, component, integration or regression test already used for that code path. If no practical path is obvious, do not build one from scratch just to satisfy the workflow; use [No cheap seam](#no-cheap-seam).
3. Write the smallest focused test that would have caught the bug. It encodes the intended behavior, not the current implementation.
4. Run it before fixing and quote the failure content, trimmed to the difference. An exception, an empty result and the predicted mismatch all print red, and only the last proves the test measures the bug. If it passes, or fails for an unrelated reason, correct the test or the reproduction before editing the implementation. Done when the quoted failure is the predicted mismatch.
5. Fix the bug with the smallest production change that gives the intended behavior and preserves nearby contracts.
6. Rerun the regression test. Done when it passes.
7. Run nearby validation: adjacent tests, type checks, lint, or a scenario check when the change carries broader risk.

Prefer no new test over a bad one. Besides the anti-patterns above, that means a test that depends on timing or unrelated global state, needs expensive infrastructure for a small fix, or would be deleted right after proving the fix.

Guardrails:

- Never change a test to match a wrong implementation. Never weaken an existing assertion unless the expected behavior has genuinely changed, and say why.
- Keep the regression test on the bug: no broad fixture churn or unrelated coverage expansion.
- For a flaky bug, make the test deterministic where possible and document the signal being locked down.
- When the bug exposes a wider class of failures, land the focused regression first, then consider sibling coverage.

## No cheap seam

For firmware, a robot node, a one-off script or anything else without a cheap seam: write one assert-based `demo()` or `__main__` self-check, or one small test file, and say why there is no fuller test. A script driven over a serial line that prints the value and asserts on it counts. Do not build mocks just to satisfy the loop.

## Evidence report

Report the evidence, not just the outcome:

- Name the failing-before test or executable check and quote the failure it produced, trimmed to the difference.
- Name the passing-after run and any nearby validation performed.
- If failing-before evidence could not be shown, say why and name the closest regression check used instead.

## Try it

An empty reading list should show a helpful message.

**Expected result.** A red-to-green record and passing empty and nonempty behavior checks.

Name the seam first: the rendered list view. The regression assertion checks the visible empty-list message; a test that the backing array is empty would pass before the missing interface exists. Run it red against the old view and quote the missing message, implement the message, run it green, then add the populated case that must still show its first book.

**Limit.** A test that already passes may describe an existing behavior or the wrong boundary.
