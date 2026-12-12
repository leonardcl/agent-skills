# Properties

Use when the code carries rules: money, scores, permissions, a lifecycle or state machine, a parser, a protocol. A whole program cannot be proven, but the well-defined part inside it can be stated as properties and checked by a program. Layout, copy and glue code have nothing to state; say so in one line and skip this file.

Done when every property is a sentence that could be false, each has a check that went red on a planted defect and green on the clean code, and the report states each check's level and what the model leaves out.

## 1. Pull out the part that has rules

Find the functions of state: inputs to outputs, steps that move an object between states, limits and permissions. When the rules sit inside UI or handler code, extract them into pure functions first. That refactor is often most of the value.

## 2. Write six kinds of property

One plain sentence each, in the code's own names. "Payments are handled correctly" is not a property; "refunded never exceeds paid, and paid never exceeds the total" is.

| Kind | Question | Write |
| --- | --- | --- |
| State | What can exist? | The shape and allowed values of each field. |
| Transitions | How can it change? | Each step, with values to try: zero, a negative, a fraction, one past each limit and the valid ones. |
| Preconditions | When may a step run? | The condition, and how a refusal looks: an error, or the state returned unchanged. |
| Postconditions | What is true after a step? | Every field the step changes, and that it leaves the rest alone. |
| Invariants | What holds in every reachable state? | Facts no sequence of steps may break. |
| Liveness | What must eventually happen? | "From any state where A holds, B is reached", and the fairness it assumes. |

Defects hide in what the model never says. A value nobody listed is never tried. A postcondition that names only some fields lets a step change another one unseen. A model that does not say how a refusal looks lets a silent no-op pass as a refusal. Keep a few ordinary tests that compare a whole result with a literal, to catch a field nobody modelled.

## 3. Pick the cheapest tool that can fail

Stop at the first rung that fits.

1. **Explicit-state check.** A small script runs the project's own pure functions as steps, visits every reachable state of a small model and checks preconditions, postconditions and invariants on each. A pass is exhaustive for that model and those bounds. See [property_check.py](../property_check.py).
2. **Property-based tests** (Hypothesis, fast-check or the project's equivalent) for rules over input ranges too large to enumerate. Level: sampled.
3. **A model checker** (TLA+ with TLC, Alloy) when several actors interleave. Name the function each model step stands for.
4. **A prover** (Dafny, Lean, Kani) only when the property must hold at every size and the project's developers can run it.

Adding a tool is a dependency decision; state it. With no rung available, run real inputs through the code and label the result sampled.

## 4. Tie the model to the code

The steps call the real functions; preconditions and postconditions come from the specification. The guard check fails when the code accepts what the specification forbids or refuses what it allows, which keeps the model from describing code that does not exist.

Each model step is one indivisible step in the code: cite the function, and split the step wherever another actor can run (an await, a callback, I/O) unless a real lock or transaction spans the gap. In each gap, try cancel, retry and restart. A model that passes never stands in for proof on the device or hardware the code drives.

[property_check.py](../property_check.py) uses Python's standard library only. Its stand-in `pay` and `cancel` functions model an invoice with a total of 3. Replace them with imports of the project's functions and write each step's values, precondition and postcondition from the specification.

```sh
python3 property_check.py
# exhaustive: 8 states, every step and value tried
```

On the stand-ins it stays green on the clean functions and turns red on each of four planted defects: a loosened limit, a zero amount let through, an extra field written and a cancel that does nothing. A postcondition that named only `paid` and `status` would let the extra field through; comparing the whole result closes that gap. Liveness needs a graph pass over the visited states and is decided only on an exhaustive run.

## 5. Make it fail, then read the result

- Plant one defect at a time in a scratch copy and watch the check go red. A check that stays green checks nothing. Run the clean code too; it must stay green. Behavior first tests describes the same mutation pass for ordinary tests.
- A failure on the current code is a finding. Give the shortest sequence of steps in the code's own words and the harm in one sentence. Never weaken a property, the model or a bound to get green; the fix is a separate change.

## 6. State the level

- **Exhaustive:** every reachable state of the model was visited. The pass holds for this model, these values and this size.
- **Bounded:** the search stopped at a limit. No violation in what was visited; liveness is not decided.
- **Sampled:** chosen or random cases. A pass says nothing about the rest.

Write "verified" only for an exhaustive check, and name its bounds. With two or more components, check the seams (one component's guarantee meets the next one's precondition) and give the combined model its own check. Say what every model leaves out: concurrency, the clock, the network and values not tried.

## 7. Keep it true to the code

For a check kept in the repository, record beside it the functions it covers, other code that writes the state it guards, its bounds, and the commit at which you last confirmed the model describes that code (the sync commit). A model that still passes after the covered code changed is the dangerous case: it proves something about code that no longer exists.

When covered code changes:

1. Run the old check first and record the result.
2. Read every commit to the covered code since the sync commit, including renamed, split or moved functions and new code that writes the guarded state.
3. Update the model from the code, never from what makes it pass. Change a property only for a promise the change made on purpose, and cite the evidence (a doc comment, a test, the commit message).
4. Rerun. A pass must still go red on a planted break of the new code. On a failure, replay the counterexample against the real code one step at a time: a step that cannot happen means the model is wrong; if every step happens, it is a bug, named with the commit that introduced it.
5. Move the sync commit only after the recheck; a blocked check keeps its old one.

Report each check as in sync, model drift fixed, promise changed on purpose (with the evidence), bug, or blocked (with the reason). Done when every covered check has one of those outcomes and its recorded sync commit matches.
