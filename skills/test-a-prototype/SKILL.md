---
name: test-a-prototype
description: "Settle a design or behavior question by observing, not asking: structurally different interface variants on the real page behind one switcher, a state model as a double-click HTML file, or a hardware or algorithm spike. Triggers: prototype, mock it up, sketch it, try a redesign, which approach. Not for the real build (module-boundaries)."
---

# Test a prototype

Throwaway code that turns a question into an observation. You own the design decision, not the code. Here speed beats polish: no planning documents, no tests, no abstractions, no persistence. The rigor goes into picking the right design cheaply. Propose variations nobody asked for, and throw an approach away to try another.

## Steps

1. **Name the decision.** Which layout, interaction or density; or, for an empirical fork, which behavior, timing or approach. Write it as one sentence at the top of the artifact. No decision means no prototype: build it for real with [module-boundaries](../module-boundaries/SKILL.md). Done when the question sits at the top of the file and names what each possible answer would change.
2. **Gather references only when the design space is open.** Prior art, a short list of candidate layouts or approaches. Skip this when the direction is already set. Done when you have the candidates, or a one-line note that the direction was given.
3. **Build in an isolated scratch folder, never in production source.** Use `<project>/.scratch/proto-<slug>/` with the folder ignored by version control, or a session scratch folder. Use the lightest stack that renders the idea: plain HTML, CSS and JavaScript with dependencies inlined or copied into the scratch folder (no CDN script tags, so the file runs offline and fetches nothing), or the smallest script that exercises the question. The UI shape is the exception: its variants sit on the real route, named so a reader sees they are a prototype, and leave after the decision. Done when the prototype runs with one double-click or one command.
4. **Build alternatives behind one switcher.** When comparing, put every variant behind one control (buttons, a keypress or a flag), each labelled. Real alternatives disagree about structure or approach; a second flavor of the first shape does not count. Default to 3, cap at 5. Done when every variant is reachable from the switcher and no two share a layout.
5. **Observe instead of asking.** Screenshot each variant, log the timing, print the values, watch the render. The observation is the test; there is no assertion. Done when each variant has a captured observation: a screenshot, a log line or a printed value.
6. **Recommend, then hand off.** Present the trade-offs and a recommendation, not a menu, plus the scratch path or URL. Say plainly that the prototype is throwaway, and build the winner for real with [module-boundaries](../module-boundaries/SKILL.md). Done when the reply names the winner, the reason, the observation behind it and where the prototype lives.

Rules for every shape:

- Render the full relevant state after each action or variant switch.
- State lives in memory. Use a scratch database or file labelled "PROTOTYPE, wipe me" only when persistence is the question.
- Trivial to run: one double-click or one command.
- No error handling beyond what makes it run.
- Read-only against real systems; stub any mutation.

## Pick the shape

Pick from the question and the surrounding code. A backend module or state model means logic; a page or component means UI; hardware, timing or an algorithm means a spike. When it is ambiguous, pick the shape that matches the surrounding code and state the assumption at the top of the artifact.

**Logic** ([details](references/logic.md)). One self-contained HTML file that opens by double-click, so a designer, partner or domain expert can drive the model without code. The logic lives in one pure `<script>` module (a reducer, a state machine or pure functions) that never touches the page, so the validated part lifts straight into the real codebase. Around it: the question as a visible intro, a labelled current-state panel re-rendered after every click, free-play buttons (one per action, always available), and scenario tabs that reset to a known state and walk through the happy path, an awkward edge case and an illegal move as ordered real buttons. Every label is in domain language.

**UI** ([details](references/ui.md)). Three variants, at most five, that disagree about layout, hierarchy or primary affordance, not color or copy. Mount them on an existing route gated by a `?variant=` URL parameter, keeping the real data fetching, header and density, because an empty route hides the design problems a populated one exposes. A new throwaway route is the last resort. Add one floating switcher pill (arrows, a label, left and right keys, the choice kept in the URL) that is hidden in production builds. Fold the winner into the page, and drop the rest and the switcher.

**Spike.** A serial-port script, a notebook, one robot node or a replay of a recorded sensor log that answers one hardware or algorithm question: does the bearing settle, which filter constant holds, what does this sensor really return at this rate. Same throwaway rules: the smallest script, hard-coded ports and paths, print the values or timings, keep the raw log. The result pasted into the reply is the artifact. Never power mains equipment or move a motor for a spike without the person responsible present.

## Variants or one direction

Variants answer an open question. When the user hands over a reference and will judge by look, three arrangements of one shape are not three answers: rearranged cards in the same visual language read as one weak idea, three times. In that case build one strong direction from the reference instead. Read the project's design specification first (see [design-specification](../design-specification/SKILL.md)) and critique your own screenshots before you show anything.

## When done

Fold the validated decision into real code; the prototype never ships. Leave the scratch folder ignored by version control, or delete it. Keep a `prototype/<name>` branch only when a ticket or decision record will cite the answer. If your project runs a planning workflow with its own sketch and spike commands, use those so the answer lands in its records.

## Try it

Can readers find the next chapter without opening the index?

**Expected result.** Three variants of the real chapter page behind one `?variant=` switcher (for example, a footer link, a persistent side rail and an end-of-chapter card with a preview), a task script, the first action each reader took per variant, and a recommendation tied to that observed behavior.

Mount the variants on the existing chapter route with real chapter text, so length and scroll depth match what readers will see. Give the same neutral task in every variant without naming the control: "Carry on reading where the story continues." Record the first action before giving any hint, then separate success before prompting from success after it. If two variants produce the same first action, check whether they really differ in structure before calling it a tie.

**Limit.** A prototype demonstrates a path. Performance and demand need separate evidence.
