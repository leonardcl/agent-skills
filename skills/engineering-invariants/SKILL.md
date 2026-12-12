---
name: engineering-invariants
description: "Pick the design or verification rule that fits the situation, with a test that shows it was applied. Triggers: designing a type, validating at a boundary, a command that may rerun, two actors writing one file, a new API with old callers, a migration, repeated failed fixes, a recurring correction. Not for a module boundary (module-boundaries)."
---

# Engineering invariants

Rules that each change a checkable behaviour, one section per situation. Find the section whose "Applies when" line matches and read only that one; most live in a reference file linked from their line. Each rule ends with the test that tells you whether you applied it. Done when the rule you used has its test answered in writing, in the change description, a commit message or the review.

## Make operations idempotent

Applies when designing a command, a lifecycle step, a deploy or setup script, or a processing loop that runs amid crashes, restarts and retries. Rules and the test: [state and sequencing](references/state-and-sequencing.md#make-operations-idempotent).

## Separate before serializing shared state

Applies when concurrent actors (workers, processes, scripts, people) might write to the same file, branch, key or state object. Rules and the test: [state and sequencing](references/state-and-sequencing.md#separate-before-serializing-shared-state).

## Model the domain

Applies when writing stateful logic, or when code branches a lot or repeats an assumption about a data shape across files. Rules and the test: [design](references/design.md#model-the-domain).

## State the rules as properties

Applies when the code carries a set of rules: money, scores, permissions, a lifecycle or state machine, a parser, a protocol. State them as properties and check them with a program. The [properties reference](references/properties.md) covers the six kinds of property, the cheapest tool that can fail, a runnable state-space checker and how to report a check's level.

## Boundary discipline

Applies when wiring validation, error handling or framework adapters, including a form a person fills in. Rules and the test: [design](references/design.md#boundary-discipline); for forms, [form validation](references/form-validation.md).

## Type-system discipline

Applies when designing a type, reviewing a function signature, or writing in any statically typed language.

The type checker is a proof assistant. Make illegal states unrepresentable (sum types, not bags of optional fields). Build types up from the values you want instead of carving them out with checks. Brand primitives that share a representation but not a meaning, such as two kinds of ID that are both strings. Parse external data at the boundary. Never lie to the compiler with casts. Make matches exhaustive, so a new variant fails compilation. Derive types from the authoritative schema instead of hand-writing a parallel type. Strengthen a type only where a runtime assertion or a "should never happen" comment marks it as too weak. When the type is part of a larger design, shape it with [the type rules in module-boundaries](../module-boundaries/references/types.md).

The test: a value the domain forbids fails to compile, or fails at the one boundary that parses it, never somewhere deep inside.

## Test behaviour, not implementation

Applies when you write, change or keep a test. Before you keep a test, name the defect it guards against, plant that defect and watch the test catch it, then remove the defect. Assert results, and things that must not happen, through the public interface, never through private calls or internal state. The full method is in [behavior-first-tests](../behavior-first-tests/SKILL.md).

The test: a refactor that keeps behaviour leaves the test green, and the planted defect turns it red.

## Encode lessons in structure

Applies when you catch yourself writing the same instruction a second time, or notice a correction that recurs from a user, a test or a reviewer. Rules and the test: [lessons and levers](references/levers.md#encode-lessons-in-structure).

## Build the lever

Applies to non-trivial work of any kind (edits, migrations, analyses, checks) when a tool would make the work checkable, not only when the work is bulky. Rules and the test: [lessons and levers](references/levers.md#build-the-lever).

## Sequence verifiable units

Applies to multi-step work: sweeps, migrations, runs of similar edits, and the order of commits. Rules and the test: [state and sequencing](references/state-and-sequencing.md#sequence-verifiable-units).

## Migrate and delete in one wave

Applies when introducing a new internal API while old callers still exist, and to planned rewrites or migrations with explicit phase boundaries. Rules and the test: [state and sequencing](references/state-and-sequencing.md#migrate-and-delete-in-one-wave).

## Minimize reader load

Applies when reviewing or shaping code that is hard to trace. Rules and the test: [design](references/design.md#minimize-reader-load).

## Attack the premise

Applies when two or more fixes that share an assumption have failed the same check. Rules and the test: [design](references/design.md#attack-the-premise).

## Least code

Applies when a task asks you to pass a new signal through types, schemas, pipelines or similar layers. Stop and look for a more direct path, and put a choice that repeats across layers behind one source of truth. Removing code before adding it is in Sequence verifiable units; small pass-through layers are in Minimize reader load.

The test: the new signal touches the fewest layers that need it, and no value is decided in two places.

## One-liners

- **Prove it works.** Red is a colour, not a measurement: quote the assertion's diff and confirm the failure is the disagreement you predicted. Trust artifacts (the diff, file contents, runtime behaviour), never a worker's self-report. Script the check and keep its output where a reviewer can rerun it. To pick which fact to check before shipping, use [change-impact](../change-impact/SKILL.md).
- **Fix root causes.** A bug that appears after a restart is stale persistent state (config, cache, lock file, serialized state) before it is code. A workaround that needs a paragraph-long comment means the code is wrong, so fix the code, not the comment. Search for the pattern and fix every instance.
- **Guard the context window.** Read selectively, skip files the task does not need, and send bulk payloads (long logs, screenshots, large documents) to a helper agent or a file, keeping only the summary in the main thread.
- **Exhaust the design space.** When a new interaction or architecture has no precedent in the codebase, build two or three structurally different candidates and compare them before committing. Use [test-a-prototype](../test-a-prototype/SKILL.md) for a throwaway build and [module-boundaries](../module-boundaries/SKILL.md) for competing sketches. A second flavour of the first shape does not count.
- **Experience first.** The user is whoever consumes the work. The next maintainer and the API caller are users too. When implementation convenience conflicts with their experience, choose the experience, and ship fewer polished features over more rough ones.

## Try it

Retrying the same local import duplicates records.

Express the rule in externally visible terms. Define what makes two records the same logical item, then find where that identity is stored and what else changes when the write succeeds. Walk through an interruption after writing the record but before acknowledging completion. Then interleave two requests that both see no existing item: a lookup before the write lets both proceed. Compare designs at the shared write boundary, for example enforcing uniqueness there and returning the existing record on a duplicate. Count both the records and any separately emitted effect, because a single stored record can still produce two notifications.

The same test catches a startup migration that adds a column without first checking that the column exists. A suite that only ever migrates a fresh database stays green while the second start of a real deployment refuses to boot. Run two starts against one database: the second changes nothing and exits cleanly.

**Expected result.** An invariant, a boundary decision and evidence that a repeated import leaves one logical record.

A second import can return success twice and still be wrong. Count logical records after both runs, and write down the identity rule that makes two submissions equivalent.

**Limit.** Use concurrency claims only when an actual interleaving or atomic guarantee supports them.
