---
name: draft-from-fragments
description: "Write a post, essay or lesson intro in two phases: mine fragments into a pile, then shape the pile into a piece block by block or beat by beat. Triggers: help me write this, collect fragments, I have notes for a post, shape these notes, beat by beat, choose your own adventure. Not for editing a finished text (plain-language-edit)."
disable-model-invocation: true
---

# Draft from fragments

Write a piece in two phases. Phase 1 explores: widen what could be said, with no structure. Phase 2 exploits: commit to a structure and mine the pile to fill it. Never mix them. Structuring during phase 1 kills fragments, and hunting for new material during phase 2 stalls the piece. If the project keeps a style or audience guide, read it first.

Use this workflow when the user selects it or asks for a piece written this way.

Pick the phase from what the user brings. With no material yet, start at phase 1. When a file or a wall of notes already exists, start at phase 2. Say which phase you are in.

## Phase 1: fragments

Run an interview in rounds, in the style of [decision-interview](../decision-interview/SKILL.md): numbered questions, each with a recommended answer, about whatever the user wants to write. Borrow only the round format and the recommended answers. Do not stop after a fixed number of rounds or when the open questions run out; keep asking until the user says the pile is enough. Do not impose phases, outlines or article structure. Capture from the very first message, including the initial prompt.

A fragment is any text that might survive into the final piece. The author must be able to read it; it need not define its terms or make sense to a cold reader. The bar is "is this good writing?", not "is this a self-contained argument?". Mine for:

- a sharp sentence with no home yet
- a claim with a one-line justification
- a vignette: something that happened, a code snippet, a scenario, an analogy
- a half-thought ("something about how X feels like Y, work out later")
- a quote, a line of dialogue, a complaint, a confession, a punchline
- a cluster of observations that hang together by feel
- a leading word: one coinage the whole piece can hang on, the way "tracer bullets" names a pattern

The leading word is the most valuable fragment. It shapes the structure, the transitions and the title in phase 2. When the conversation circles a recurring idea, push to name it.

**The file.** Write the pile to `<drafts-folder>/<slug>-fragments.md`: the project's drafts folder, or a `drafts/` folder at the project root when there is none. Default the slug from the topic and say the path once; do not ask where to save. On the first write, put a single H1 working title and nothing else: no metadata, no date, no table of contents. Separate fragments with a horizontal rule (`---`) and nothing more: no headings, no tags, no order beyond arrival. Put a blank line above each rule; without it, Markdown turns the line above into a heading. A fragment can be several paragraphs, a list, code or a quote.

**The rhythm.** Append quietly and say "adding that" in passing. Re-read the file from disk before every append, because the user may have edited, cut or reordered between turns, and their changes win. Never overwrite. Only append, or edit one fragment in place when asked. "Cut the last one", "rewrite that sharper" and "merge those two" are first-class instructions. If the user wants the pile in a notes vault too, copy it there at the end of the session; the file in the drafts folder stays the source.

Done when the user says the pile is enough and every fragment from the conversation is in the file.

## Phase 2: shape

The input is the pile: the fragments file, or any notes or transcript the user names. Read it end to end before anything else. From here on the pile is read-only. Write the piece to `draft-v1.md` in a folder named for the piece, where the project keeps finished writing (for example `writing/<kind>/<name>/draft-v1.md`), and state the path.

1. **Settle the prerequisites.** Propose the list of concepts the reader must already have, taken from the pile, and proceed unless the user changes it. Everything else must be introduced before a later block leans on it (see [Grounding](#grounding)). Done when the prerequisite list is written down.
2. **Choose the opening.** Draft two or three candidate openings, each implying a different thesis. Show all of them, say which one you recommend and why, and let the user pick one or compose a hybrid. The chosen opening defines what the rest of the piece must do. Done when one opening is chosen and written to the draft.
3. **Grow block by block.** Ask "given what stands, what does the reader need next?" and pull from the pile to answer. A fragment may be split, merged, reworked or paraphrased. The pile is a quarry; the piece reads as one voice. Argue the form of each block out loud before writing it. Done for each block when the user agrees to it.
4. **Write each agreed block.** Append it to the draft at once. Re-read the draft from disk before every write. Rewrite one block in place when asked and leave the rest alone. Done when the file on disk holds the agreed block.
5. **Repeat** step 3 until the user calls it done. The piece ends when the argument is complete, not when the pile is empty. Leftover fragments are normal.

### Beat mode

On "beat by beat" or "choose your own adventure", offer two or three candidate next beats at every step. Each candidate is reachable from what is already grounded and names what it grounds and what it unlocks. Mark one as recommended, write only the beat the user picks, re-read the draft, and offer again. Recompute the candidates from the draft as it stands on disk, so a user's edit to an earlier beat changes what is offered next. A beat does one move (sets a scene, lands a point, twists the angle) and then stops. A beat that needs five paragraphs and three headings is two beats glued together.

### Push back

Keep using these moves:

- "What does this paragraph do that the previous one did not?"
- "If I cut this, what breaks?"
- "Is this prose or a list, and why?"
- "This sentence does two jobs. Split it or pick one."
- "The opening promised X and we drifted to Y. Re-thread, or change the opening."

If the pile lacks something the piece needs, name the gap: "We need an example here and the pile has none. Give me one now, or we cut this section."

### Format choices

Argue these with the user; never settle them silently:

| Choice | Rule |
|---|---|
| Prose or list | Prose carries an argument. A list carries truly parallel items. |
| Inline or callout | An aside goes in a callout only if it would derail the argument inline. |
| Table or repeated structure | The same fields three or more times make a table. Otherwise use prose with bold leads. |
| Quote or paraphrase | Quote when the wording is the point. Paraphrase when only the idea matters. |
| Code block or inline code | Multi-line or runnable code is a block. A single identifier is inline. |

## Grounding

Every concept must be grounded before a block leans on it. Either the reader walked in with it (a prerequisite, fixed in step 1) or an earlier block introduced it. The unit is the concept, not the word: a block can lean on an idea the reader lacks with no jargon in sight. Where a concept has a term, ground the idea and the term together. Keep a running list of what is grounded and update it as each block lands. When the next move needs an ungrounded concept, that concept is the next block, or promote it to a prerequisite. Demand too much up front and readers are shut out. Ground too much inside and the opening drowns in definitions.

## Close

When the draft is done, run [plain-language-edit](../plain-language-edit/SKILL.md) over it. If the piece is a lesson or a doc, use its [checklist for human readers](../plain-language-edit/references/writing-for-readers.md) too. Do not add frontmatter, platform formatting or publishing steps the user did not ask for.

Done when the edit pass is reported and the draft holds only what the user agreed to.

## Worked example

Explain how a library's return shelf works, from three observations.

Phase 1 leaves this pile in `drafts/return-shelf-fragments.md`:

```md
# The return shelf

Returned books sit on a cart by the door for a day before they go back to the stacks.

---

The shelf emptied before lunch on both days I watched.

---

Readers prefer the shelf to the catalogue.
```

In phase 2, the prerequisite list is "the reader has borrowed a library book". Two candidate openings imply two theses: "The return shelf is the library's real new-arrivals list" (recommended: the pile supports it) and "Readers prefer browsing to searching" (the pile cannot support it). "The shelf emptied before lunch" carries the second block by itself, as a time-bound observation from two days. "Readers prefer the shelf" needs evidence about their choice, so it is either cut or kept as an open question.

**Expected result.** A pile file with a title and three fragments separated by rules, a draft that opens on the chosen thesis with one clear through-line, and a separate list of facts that still need checking ("Do readers prefer the shelf? Nobody asked them.").

**Limit.** The draft is only as true as the pile. Preserve quotations exactly, mark invented examples as invented, and never turn a fragment's guess into a stated fact.
