# Review rubric

Review through whichever lenses are relevant. Not every lens applies to every change; use judgement. The same rubric goes into the [reviewer prompt](reviewer-prompt.md) when another reviewer takes the fourth pass.

## Correctness

Does the code actually do what the intent says it should?

- Edge cases: empty inputs, null or undefined, boundary values, concurrent access.
- Error handling: are errors caught, propagated, or silently swallowed?
- Off-by-one errors, type coercion, integer overflow, string encoding.
- State management: race conditions, stale closures, dangling references.
- Does the happy path work? Does the sad path work?
- Idempotency: what happens if this operation runs twice, or if a previous run crashed halfway? If the answer is "it depends on what state was left behind", a reconciliation step is missing.
- Concurrency: if several actors can touch the same mutable state (files, branches, shared data), is access serialized structurally (locks, sequential phases, exclusive ownership), or only by conventions that will not hold?

When you find a potential bug, trace the execution path. Do not just flag "this could be null"; show the call chain that makes it null.

## Breakage outside the code path

Does the change break how people run, build or deploy the code, or open something that was gated?

- Run and build: a renamed or new environment variable or config key, a moved secret read, a remapped port or host, a new script or prerequisite a developer or deploy must now run. When the diff changes configuration, run the documented old start path against the new defaults in an isolated copy, never a live host, and name what fails.
- Gates: a feature behind a flag, a demo mode or an internal-only check that becomes reachable. Trace the disabled path as well as the enabled one: the hidden route, direct entry by URL or API, and the server's response.
- Intended breakage: when breaking it is the stated intent and the scope is contained, it is not a finding; name it in the intent paragraph as intended, apart from accidental breakage. Report it anyway when the author likely under-weights the effect.

## Root causes and symptoms

Is the code fixing the actual problem or papering over a symptom?

Answering this often means looking beyond the changed files. Read the surrounding code (callers, callees, type definitions, sibling modules) and understand the architecture the change lives in. Follow the call chain and read the types. Understand why the code exists before judging whether the change addresses the right layer.

- Guard clauses that mask a deeper broken invariant.
- Retry logic that hides a broken contract.
- Type casts that silence a modelling error.
- A workaround: ask why it is needed and what a proper fix would look like.
- A fix in module A that should really be a fix in module B's contract.
- Instructions where structure would be better: if the fix is a comment saying "do not do X" or a convention someone has to remember, ask whether it could be a type constraint, a lint rule or a runtime check that makes the wrong thing impossible.

## Structural integrity

Does the code fit the system it is part of?

- Boundary discipline: is validation at system boundaries, or scattered through business logic? Validate data once where it enters the system, then trust it inside.
- Abstraction level: does the code mix high-level orchestration with low-level detail?
- Coupling: does the change add dependencies that will make future changes harder?
- Data model fit: do the data structures match the actual access patterns? The right structure makes downstream code obvious; the wrong one fights you at every turn.
- Bolted on or integrated: was the change patched onto the existing design, or does it read as if the design always accounted for it? If the new requirement had been known from the start, would the code look like this?
- Legacy dual paths: does the change add a new API while keeping the old one alive? If there are no external consumers, migrate the callers and delete the old path in the same change. Compatibility layers left behind become permanent.

Do not penalize simple code for lacking abstraction. Premature abstraction is worse than duplication.

## Verification

Can you tell from reading it that this code works?

- Are there tests? Do they test behaviour or implementation details?
- Are there assertions or invariants that would catch a regression?
- If this is a bug fix, is there a test for the bug?
- If this touches an integration boundary, is the full path tested?
- Check the real thing, not a proxy. Code that judges liveness from a file's modification time or from cached state, instead of reading the actual value, has a verification gap.
- For delegated or asynchronous work, does the code check the actual output artifacts, or does it trust self-reports and summaries?

## Complexity budget

Is the complexity justified by what the code accomplishes?

- Code that could be simpler without losing correctness or clarity.
- Abstractions that serve one call site.
- Configuration or parameters for cases that do not exist yet.
- Dead code, unused imports, vestigial parameters.
- Over-engineering: "just in case" code paths with no current callers.
- Compatibility paths kept alive for a transition that is over. If the migration is done, delete the scaffolding.
- Does the user's experience justify the complexity? Every feature, control and option should earn its place. A half-finished feature is worse than a missing one.

Simpler is better unless simpler is wrong. Three lines of duplication beat a premature abstraction.

## Security

Flag only security issues you can trace through the code. "This could be an injection vector" without the input path is not useful.

- User input reaching a dangerous sink (SQL, a shell, `eval`, `innerHTML`) without sanitizing.
- Authentication or authorization gaps in new endpoints.
- Secrets in code, logs or error messages.
- Time-of-check to time-of-use gaps in security-critical paths.
