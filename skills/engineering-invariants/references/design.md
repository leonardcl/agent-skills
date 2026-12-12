# Design, boundaries and reader load

Part of [engineering invariants](../SKILL.md). Each section ends with the test that tells you whether you applied it.

## Model the domain

Applies when writing stateful logic, or when code branches a lot or repeats an assumption about a data shape across files.

Name the data shape first. Define the core types before writing logic, trace every access pattern, and choose the structure that matches the dominant paths; the code downstream then becomes obvious. Encode the real domain in that structure instead of scattering it across conditionals. Scattered booleans, repeated shape assumptions and branching spread across files are accidental complexity. A structure that matches the domain makes invalid states unrepresentable and deletes branches. Choosing it at write time is cheap; recovering it later reads as a refactor and gets deferred.

Reach for structures like these:

- A state machine instead of scattered booleans, phases or lifecycle checks.
- A typed object or model instead of loose parameters or repeated shape assumptions.
- A map, registry, lookup table or discriminated union instead of branching spread across files.
- A reducer or a command and event model instead of ad hoc state changes.
- A module organized around one body of domain knowledge instead of a sequence such as load, validate, transform, save. Execution order is not ownership.
- A small module boundary that gathers repeated behaviour, ownership or invariants.
- A queue, cache, index, graph, tree or normalized collection where the access pattern calls for it.
- Any other structure that fits. When none fits, work out what the code must never allow and how the data gets read, then find the structure that encodes exactly that.

Do not force an abstraction. Prefer boring code when the current shape is already clear, local and unlikely to grow. Be sceptical of an abstraction that adds indirection without removing branches, duplicated rules, invalid states or lifecycle risk.

When a new requirement lands on an existing design, ask: if we wrote this from scratch with this requirement, what would we build? Think through the whole redesign, carry it through every reference (types, docs, examples), then ship it in steps.

The test: a new feature does not grow an existing if/else chain by one more branch, and does not add a second boolean that must stay in sync with the first. Modules named after phases that repeat the same domain rules across steps are the other sign you skipped this.

When the structure carries rules (money, permissions, a lifecycle, a parser), state its properties as sentences that could be false and check them at a named level: see [properties](properties.md).

## Boundary discipline

Applies when wiring validation, error handling or framework adapters.

Put validation, type narrowing and error handling at system boundaries, and trust internal code. Business logic lives in pure functions; the shell around it is thin and mechanical. Scattered validation is noisy, redundant and gives a false sense of safety, and logic inside framework wiring cannot be tested without the framework.

- At boundaries (command-line arguments, config files, external APIs, network protocols, serial and sensor input): validate, return errors, handle defensively. Parse raw data into domain types here.
- Inside the system: typed data, errors propagated, no re-validation. No redundant null checks deep in call chains once the boundary has validated.
- Across the boundary: expose domain concepts, not the boundary's private representation. Do not re-export transport, storage, framework or wire types through the public surface. Keep general-purpose mechanism inside and special-purpose policy at the edge.

A form a person fills in is a boundary too. When its errors appear, how they are announced and where the rule lives are in [form validation](form-validation.md).

The tests:

- "Is this data crossing a system boundary right now?" If not, the validation is redundant.
- "Can this be a pure function that the shell just calls?" If yes, extract it.

## Minimize reader load

Applies when reviewing or shaping code that is hard to trace.

Maintainability is the work a reader must do to understand the code. Track two axes and guard both, because they are independent: a flat file with 50 globals is as hard to read as a six-layer adapter stack.

1. Layers to trace: how many indirections sit between the question and the answer.
2. State to hold: how much hidden or mutable context the reader must keep in mind.

- Collapse layers that cost more than they save: wrappers with one caller, adapters with no second implementation, speculative indirection. Inline them.
- Keep the call hierarchy flat. If answering a question means tracing through more than three files or layers, flatten it. A rich interface that hides substantial work is not a deep call chain.
- Make each layer change the abstraction. A layer that repeats the same methods and arguments as its neighbour adds load without compression; collapse pass-through layers.
- Demand interface compression. A broad interface that hides little makes readers learn both the surface and the implementation; prefer boundaries that hide meaningful decisions.
- Shrink state scope: pure functions over mutation, locals over fields, fields over module state, module state over globals. Derive values instead of keeping copies in sync.
- Name the invariant at the boundary, not in every consumer, so the reader learns it once.
- Before adding a layer or a piece of state, ask whether it reduces reader load somewhere else by at least as much.

The test: can a new reader answer "where does X come from?" and "what can change X?" in under 30 seconds? If not, cut layers or cut state.

## Attack the premise

Applies when two or more fixes that share an assumption have failed the same check.

Write down what the failed fixes assumed. Before another fix depends on that assumption, choose an observation or experiment that can challenge it, matched to the hypothesis. Two timeout increases assume requests reach the intended destination, so check the actual destination before raising the timeout again. When the hypothesis is uneven load across workers, count the work per worker before recommending redistribution; an even count weakens that hypothesis without ruling out a shared defect. Keep the experiment rerunnable when that is cheap, and do not turn this into a mandatory survey for unrelated bugs.

This rule questions an assumption about the existing system. The redesign paragraph under Model the domain rebuilds a design around a new requirement.

The test: the next fix cites an observation that could have disproved its premise and did not.
