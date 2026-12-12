# State, retries and the order of work

Part of [engineering invariants](../SKILL.md). Each section ends with the test that tells you whether you applied it.

## Make operations idempotent

Applies when designing a command, a lifecycle step, a deploy or setup script, or a processing loop that runs amid crashes, restarts and retries.

Design the operation so it converges to the correct state however many times it runs and wherever it starts from. Every operation that changes state must answer two questions: what happens if this runs twice, and what happens if the previous run crashed halfway?

The pattern:

- Convergent startup: scan for existing state, clean stale artifacts, adopt live sessions.
- Content-based cleanup: compare by content, not by creation order.
- Self-healing locks: detect a stale lock by checking whether the process ID it names is still alive.
- Idempotent scheduling: failed work respawns cleanly, and fresh input is regenerated after each cycle.
- Guarded migrations: a schema change checks whether it already happened (the column exists, the index exists) before it runs, so a second start is a no-op.

The test:

1. What happens if this runs twice in a row?
2. What happens if the previous run crashed at every possible point?
3. Does running it again converge to the same end state?

If any answer is "it depends on what state was left behind", the operation needs a reconciliation step. A cheap check: run it twice against the same state, and the second run changes nothing and exits cleanly.

## Separate before serializing shared state

Applies when concurrent actors (workers, processes, scripts, people) might write to the same file, branch, key or state object.

First ask whether they need the same mutable object at all. If not, remove the sharing. When the sharing is real, enforce serialization structurally: lock files, sequential phases, exclusive ownership. Instructions and conventions are not concurrency control.

1. Identify shared mutable state: files that several actors both read and write, branches they all push to, APIs one defines while another consumes.
2. Default: remove the shared write target. Ask whether the actors need one canonical object, or are publishing independent facts. Give each actor its own file, key, branch or state directory, and merge only where the data is read or reported. Two workers writing their own `lastRun` field into one `state.json` is still shared mutation; `indexer-state.json` plus `metrics-state.json` is not.
3. Only when one shared write target is a real invariant, serialize access structurally: a lock file, sequential phases, a single writer, or an atomic compare-and-swap. Treat "we need a lock" as a design smell to check, not as the default answer.

The test: name, for each shared object, the one actor that owns its writes or the mechanism that serializes them. "Everyone knows not to" is not an answer.

## Sequence verifiable units

Applies to multi-step work: sweeps, migrations, runs of similar edits, and the order of commits.

Order the work as small units, each ending in a state you can check, and do not advance until the current one is green. A break caught at the unit that caused it is cheap to locate; a break caught after a batch is buried under work built on a broken base.

- Scaffold first. If something helps every later phase (CI, lint, test setup, shared types), do it first; ask "does every later phase benefit from this existing?" Subtraction comes before scaffolding: remove dead code, then lay foundations, then add features.
- Pick the smallest unit that ends in a check: an edit plus its test, or a commit that stands alone.
- Each unit is a before-and-after bracket: a known-good state, one change, run the check, then proceed. Red to green per unit, never deferred to a final batch. When a script does the edits, the per-unit check is nearly free; run it anyway.
- Commit in the order that proves the work: the failing test, then the fix; the subtraction, then the reshape; the baseline measurement, then the treatment; the scaffold, then the feature. Each commit stands on its own, and the sequence reads as an argument.

The test: check out any commit in the series and its checks pass, and each commit's message names the check that proves it.

## Migrate and delete in one wave

Applies when introducing a new internal API while old callers still exist, and to planned rewrites or migrations with explicit phase boundaries.

When the new API is the right design, migrate the callers and remove the old API in the same wave instead of keeping a compatibility layer. Keeping both creates two code paths, slows cleanup and makes the codebase feel append-only.

- Do not keep a legacy path only because internal callers still exist. List the callers, migrate them, delete the old API at once.
- Treat a temporary adapter as an exception with an end date, not as default architecture.
- Update tests to assert the new contract. Delete tests that only protect implementation details from before the refactor.
- This applies when no external users depend on backward compatibility and the project can absorb a coordinated breaking change. A published API with outside consumers needs a deprecation period instead.

Planned rewrites: aim for the intended, verifiable end state rather than smooth intermediate states. Keeping every intermediate step fully stable creates throwaway compatibility code that turns into long-lived debt. Intermediate breakage is acceptable when it is planned, scoped and reversible. Declare where it is allowed, keep fast, high-signal checks on the areas being touched, and run the full static and runtime checks before declaring the plan complete.

The test: after the wave, a search for the old API's name finds no callers and no definition.
