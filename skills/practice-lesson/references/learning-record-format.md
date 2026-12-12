# Learning record format

Learning records live in `learning-records/` inside the topic's learning folder, numbered `0001-slug.md`, `0002-slug.md` and so on. Create the folder when the first record is written. To number a new record, find the highest number in the folder and add one.

They are the teaching equivalent of architecture decision records: non-obvious lessons, key insights and stated prior knowledge that steer future sessions. The zone of proximal development is computed from them.

## Template

```md
# {Short title of what was learned or established}

{1 to 3 sentences: what was learned (or what prior knowledge was established), and why it matters for future sessions.}
```

That is the whole format. A single paragraph is enough. The value is recording that this is now known, and why it changes what to teach next.

## Optional sections

Add these only when they add value; most records need none.

- `Status` frontmatter (`active` or `superseded by LR-NNNN`): when an earlier understanding turned out wrong and is replaced.
- Evidence: how the learner showed the understanding (a question answered, an exercise completed, prior experience cited), and whether they did it unaided or with prompting. Worth adding when the claim might be revisited.
- Implications: what this unlocks or rules out for future sessions, when that is not obvious.

## When to write one

1. The learner showed genuine understanding of something non-trivial: not exposure, but evidence they can use the concept correctly. This sets a new floor for what to teach next.
2. The learner disclosed prior knowledge ("I already know X"). Record it, and the depth claimed, so it is not taught again.
3. A misconception was corrected. This has high value: it predicts future stumbling blocks on related topics.
4. The mission shifted in response to learning. Link to `MISSION.md` and update it.

## What does not qualify

- Material merely covered. Coverage is not learning; wait for evidence.
- Anything already captured tersely as a term in `GLOSSARY.md`.
- Session activity logs. Records are decision-grade insights, not a journal.

## Supersession

When a later record contradicts an earlier one, mark the old one `Status: superseded by LR-NNNN` rather than deleting it. How understanding evolved is itself a useful signal.
