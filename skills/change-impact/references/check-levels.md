# Check levels and clean controls

Use before reporting that a change is safe across a range, such as every stored value, any order of calls or all roles.

## State the level

Every claim over a range states how much of the range its check covered.

- **Exhaustive:** every case of the model or input space ran. Name the bounds, for example "all four stored formats and both locales".
- **Bounded:** the check stopped at a limit, such as a depth, a count or a time budget. Nothing failed in what ran.
- **Sampled:** chosen or random cases ran. A pass says nothing about the rest.

Write "verified" only for an exhaustive check. Report a bounded or sampled pass with its level and what it left out. In the preference matrix, a run over the three fixtures is exhaustive for those rows only; a value from an unreachable client stays unverified.

## Pair each planted flaw with a clean control

A check built to catch a planted flaw must fire on the flaw and stay silent on clean input. Run both. A check that never fires, or fires on clean input too, measures nothing. For the sort preference, remove the fallback for an unknown value in a scratch copy and the check must fail. Run the same check on the unchanged code and it must pass.
