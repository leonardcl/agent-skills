---
name: module-boundaries
description: "Shape code before writing it and reshape it safely after: work across several files, a signature other code calls, a module boundary or data shape. Triggers: design this module, sketch the interface, rename, extract or inline code, move or dedupe logic, split a big file, styling migration. Not for a throwaway experiment (test-a-prototype)."
---

# Module boundaries

Two jobs, one vocabulary. Design shapes code that does not exist yet: sketch types, signatures and the module map with not-implemented bodies, screen the sketch, write the rationale, then fill in code against it. Reshape changes structure that already exists without changing behavior: pin the contract, move in small green steps, and keep the change only if a reader now has less to hold. Both use the [deep-module vocabulary](references/vocabulary.md) (module, interface, depth, seam, adapter, leverage, locality) and the [type rules](references/types.md).

Pick the part. New behavior or a new module goes to Part A, design. A rename, extract, inline, move, dedupe, file split or styling migration goes to Part B, reshape. A cleanup that turns out to need new behavior is split: ship the structural change first against the pin, then design the feature.

Three principles hold in both parts:

- Name the data shape and its organizing structure first: a state machine, a discriminated union, a lookup table, one module around one body of domain knowledge. Get the core types right and the code becomes obvious. If the answer to a dominant access pattern is "we will add an index or cache later", the structure is wrong.
- Validate at boundaries (command-line arguments, config, network, external APIs, database rows) and trust internal types. Business logic lives in pure functions; the shell around them stays thin. No transport, storage or framework types on the public surface.
- When a new API replaces an old one, migrate every caller and delete the old one in the same wave. No compatibility shims, no parallel old and new paths.

This skill is the how-shaped step after the behavior is stated. The smallest sketch wins: the fewest modules that pass the deletion test. When the question is still open and a cheap throwaway build would settle it, run [test-a-prototype](../test-a-prototype/SKILL.md) first.

## Part A: design

### 1. Ground

Build a real model of every system the new code touches. Read and trace it yourself: entry points, the callers you cannot break, existing types to interoperate with, invariants that cross the seam. Naming a file is not grounding. For an unfamiliar subsystem, or when the design redefines ownership or layering so the existing rationale must become a constraint rather than a guess, trace that history first with [trace-a-decision](../trace-a-decision/SKILL.md). Skip grounding only for genuinely greenfield work with nothing to integrate.

Invariants of a host system often do not show in its types. A plugin API can accept an asynchronous handler and never resume the waiting script when its promise resolves; a host can poll every registered handler on every frame whether or not anything is running. Both facts live only in the host's source. Read the source of the system you plug into before you sketch the interface, and design to what it does, not to what its types suggest.

Done when you can name the entry points, the callers you must not break, the types you interoperate with and each invariant that crosses the seam, with the file that holds it.

### 2. Sketch

Write the caller's usage first: the quickstart a consumer would read, plus two or three realistic call sites (what they import, what they call, what comes back). Derive the type sketch from it. When the two diverge, reconcile the sketch to the usage, never the reverse.

Then sketch: data structures first, then function signatures, class shapes and the module map. Bodies are `not implemented`, tricky logic is TODO pseudocode, and doc comments state intent and invariants. A reader should trace data from input to output from types and signatures alone. A small change gets one file with the new types and signatures; larger work gets a module map plus type definitions.

- Encode invariants in types first, runtime checks second, comments last ([type rules](references/types.md)).
- If two actors might both write the same state, ask what happens. Unless the answer is "nothing", give each actor its own state and merge at the read boundary.
- If tracing the flow needs more than three files, flatten.
- When the code carries rules (money, permissions, a lifecycle, a parser, a protocol), write its properties as falsifiable sentences beside the types and pick the cheapest check that can fail. The [properties reference](../engineering-invariants/references/properties.md) has the six kinds of property, the tool ladder, a runnable state-space checker and how to state a check's level.

Design it twice. Produce two structurally different sketches yourself, one after the other. They are whole-shape alternatives, not point fixes inside one shape: for example, minimize the interface to one to three entry points; make the most common caller trivial; use ports and adapters for cross-seam dependencies. Pick one and say why in the rationale.

Fan out to parallel agents only for a one-way door (a persisted or wire data shape, a public API, a schema migration) and only where your host can run sub-agents. Brief each one with the goal, the paths it may touch, pointers to the files to read, checkable acceptance lines, the command that verifies them and the report shape you want back. A second opinion from another vendor's model counts as a worker, but it sends your design and code to that vendor and may be billed, so ask first. With no sub-agents available, do the passes yourself one after another and say so in the verdict.

Done when the usage, the type sketch and the module map agree, and a second structurally different sketch exists to compare against.

### 3. Red-flag

Screen every sketch against the [design red flags](references/red-flags.md) before choosing: shallow module, information leakage, temporal decomposition, pass-through method. Compare the survivors on depth, locality (where change concentrates) and seam placement, and prefer the design that hides more behavior behind a smaller, simpler public surface. A deep module is not a deep call chain.

Run the deletion test on each module in the map: delete it in your head. If complexity vanishes, it was a pass-through. If complexity reappears across N callers, it earns its place. One adapter means a hypothetical seam, two adapters mean a real one; do not add a seam unless something varies across it. When the sketch deepens a cluster of shallow modules, classify their dependencies with the [deepening guide](references/deepening.md) to decide how the result is tested.

Done when every module in the chosen map has passed the deletion test and each red flag found is either fixed in the sketch or named as an accepted trade-off.

### 4. Rationale

Write it with the [rationale template](references/rationale-template.md), one page: problem, usage (written first), shape, synthesis decision, trade-offs accepted, alternatives considered, open questions, next step. Alternatives considered is required: at least one concrete alternative shape with one line on why it lost.

Do not pause for sign-off; state the choice and proceed. Pause only when the sketch settles something irreversible (a live schema, a wire format others already consume, a public API), and say so in the reply.

Done when the page names the chosen shape, at least one losing alternative with its reason, and the first implementation step.

### 5. Implement against the sketch

Replace `not implemented` bodies with code and pseudocode with logic. Write the tests through the interface, which is the test surface; [behavior-first-tests](../behavior-first-tests/SKILL.md) grows them one observable behavior at a time.

The sketch is the contract, and deviations are signal, not friction to absorb silently. If a function needs a parameter the sketch did not anticipate, decide whether the sketch was wrong, a requirement was missed, or the implementation is overreaching, and record the decision in the rationale's reconciliation section. Update the sketch when you accept a deviation; never edit it merely to justify what was built. Pushback on the shape is grounding evidence: re-ground and re-sketch before writing more code.

Done when every `not implemented` body is gone, the tests pass through the public interface, and every accepted deviation is recorded in the rationale.

### 6. Scrap when the architecture is wrong

If implementation keeps producing friction the sketch cannot absorb, throw the sketch out. Do not bolt fixes onto a wrong design. The signal is a pattern, not a single instance. Tells:

- The same shape of workaround appears repeatedly across unrelated code.
- Several unrelated edge cases all need special-case branches.
- Types need escape hatches to compile: `any`, casts, optional fields that are always set in practice.
- The "we need a lock" reflex appears when the sketch said the state was not shared.
- Callers have to know the abstraction's internal rules to use it.
- Two or more independent deviations of the same shape show up across the implementation.

Use judgment. A few edge cases do not condemn an architecture, and some problems are legitimately complex: complexity in the data is not complexity in the design. When you scrap, re-ground over what has been built, redesign as if the new constraints had been day-one assumptions, subtract before adding (the new sketch is smaller than the old one before it grows), then return to step 2.

## Part B: reshape

You own the contract. The structure changes; the behavior does not. If the cleanup reveals a missing feature or a real bug, split it out and ship the structural change first against the pin. A redesign is allowed, but name it and go through Part A.

1. **Scope by hot spots.** If a module or pain point was named, take it. Otherwise count which files keep changing: `git log --since=6.months --name-only --format= | sort | uniq -c | sort -rn | head -20`. The ones that keep coming up pull attention first, since a deeper module pays off where change lands. If changes are scattered with no clear hot spot, widen the window. Run the deletion test on anything that looks shallow: would deleting it concentrate complexity or just move it? Done when the candidates are listed as Strong, Worth exploring or Speculative and you have taken the top one.
2. **Pin the behavior contract.** Trace the affected subsystem, then write a characterization test, snapshot or equivalence script that captures current behavior before any structure moves. No coverage means you write the pin first. A type check and a lint run are not a pin. Done when the pin runs green on the current code.
3. **Name the structure the code is missing.** A state machine instead of scattered booleans, a typed model instead of loose parameters, a lookup table or discriminated union instead of branching spread across files, a module around one body of domain knowledge instead of load, validate, transform and save stages. Boring code stays when its shape is already clear and local. The reshape must delete branches or invalid states, not add indirection. Done when you can say in one sentence which branches or invalid states the new structure removes.
4. **Name the target shape.** The module layout, types and call graph as they would be if built today. Run the deletion test on every module in it. If the target crosses a module boundary or changes a signature other files call, sketch it with Part A first. Done when the target is written down and every module in it passes the deletion test.
5. **Subtract before adding.** Delete dead code, collapse one-caller wrappers, drop redundant validators and remove orphan references before introducing the new shape. The smallest change that reaches the target ships; a speculative cleanup that "might help" gets reverted. Done when the subtraction is its own green step.
6. **Move in small steps, each keeping the pin green.** Migrate every caller and delete the old API in the same wave; no shims, no parallel paths. Spot-check every rename against the actual files with a text search, since renames silently miss usages in strings, config, prose and back-references. Do the mechanical edits yourself, or hand a helper a specific scope (paths, names moved, behavior to hold) and review its diff yourself. Done when the pin is green after each step and a search for the old names finds nothing.
7. **Prove it on the real artifact, not with "it compiles".** For larger reshapes run an equivalence check: a script diffing old and new outputs, a recorded baseline replayed against the new code, or a smoke run on the real surface. Own the verification; a helper's "looks good" is not proof. When a property check in the repository covers the moved code, bring it back in line ([keep it true to the code](../engineering-invariants/references/properties.md#7-keep-it-true-to-the-code)) before trusting its pass. Done when the equivalence check shows no difference, with its command and output kept.
8. **Keep it only if reader load dropped.** Reader load has two independent axes: the layers a reader traces between a question and its answer, and the hidden or mutable state they must hold in their head. The test: can a new reader answer "where does X come from?" and "what can change X?" in under 30 seconds? If the diff does not lower the load somewhere, revert it. A file crossing about 1000 lines needs a reason; first ask what reframing would make the new branches disappear. Done when you can name where the load dropped, or the change is reverted.
9. **Commit in the order that proves the work.** Subtraction, then the reshape, then follow-on cleanup, each slice green before the next. Park unfinished work on a branch, not in a stash, which is easy to lose. Done when each commit passes the pin on its own.

Reply with the structure that changed, the pin it was held against, the equivalence proof, the reader-load change, and what shipped versus what was reverted. No new behavior.

### Styling migration variant

For a CSS, design-token or component-library migration, the pin is pixels and equivalence is checked by image diff, not by eye. Build the baseline screenshot harness first (a browser automation tool or a scripted browser) across every state of the current component, plus the target when you are matching two implementations. No baseline, no parity claim.

Never edit the harness, the baseline or the component's structure to make a diff pass. A baseline that looks wrong stops the migration until it is explained. Shared primitives migrate first as a blocking phase, then one component at a time. Check each by image diff on the real surface. Nonzero is a fail: investigate the difference and repeat until it is zero.

## Try it

Two report screens calculate the same total using different rounding rules, and you are asked to dedupe the calculation.

**Expected result.** A caller table naming each screen and the rounding contract it promises, a pin that records both screens' current totals (including an empty report and a half-cent tie), an interface sketch with the rounding policy as an explicit argument or a per-caller choice, and a regression case for each rounding policy that stays green after the move.

Rounding at display time and rounding each line item can produce different totals: three line items of 0.005 rounded half up give 0.01 each and a total of 0.03, while their exact sum, 0.015, rounds to 0.02. Binary floating point adds a third answer, because it rounds 0.015 to 0.01. Keep the input amounts exact (decimals or integer minor units), pin both screens on the half-cent tie before extracting the shared operation, and leave presentation and rounding policy visible at the call sites. The deletion test should show that the shared module removes the duplicated summing, not the difference between the two policies.

**Limit.** Conflicting product rules need a decision before consolidating them. If the two screens disagree because nobody decided, the reshape stops at the pin and the question goes to whoever owns the rule.
