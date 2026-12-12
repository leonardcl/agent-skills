# Logic prototype

A single, self-contained HTML file, a shareable demo, that lets anyone drive a state model by clicking buttons. Use it when the question is about business logic, state transitions or data shape: the kind of thing that looks reasonable on paper but only feels wrong once you push it through real cases.

Because it is one file with nothing to install, you can hand it to a non-developer (a designer, a product manager, a domain expert) and let them feel the model for themselves. So it speaks their language, not the code's.

## When this is the right shape

- "I'm not sure this state machine handles the case where X happens and then Y."
- "Does this data model actually let me represent the case where..."
- "I want to feel out what the API should look like before writing it."
- Anything where someone wants to press buttons and watch state change.

If the question is "what should this look like", this is the wrong branch; use the [UI prototype](ui.md).

## Process

### 1. State the question

Before writing code, write down which state model and which question you are prototyping. One paragraph, at the top of the demo, in a visible intro and not just a comment. A logic prototype that answers the wrong question is pure waste, so make the question explicit enough to check later, whether the user is watching now or comes back to it on their own.

Done when the question is visible on the page before any button.

### 2. Isolate the logic in a portable module

Put the logic that answers the question in a single `<script>` block written as a small, pure module that could be lifted out and dropped into the real codebase later. The page around it is throwaway; this module is not.

The right shape depends on the question:

- **A pure reducer**, `(state, action) => state`. Good when actions are discrete events and state is a single value.
- **A state machine** with explicit states and transitions. Good when "which actions are even legal right now" is part of the question.
- **A small set of pure functions** over a plain data type. Good when there is no implicit current state, only transformations.
- **A class or module with a clear method surface**, when the logic genuinely owns ongoing internal state.

Pick whichever shape best fits the question, not whichever is easiest to wire to a page. Keep it pure: no DOM access, no `document`, no button handlers reaching inside it. The page calls into the module; nothing flows the other way. That is what makes the prototype useful past its own lifetime: once the question is answered, the validated reducer, machine or function set lifts into the real module on its own.

Done when the module can be copied into another file and run without the page.

### 3. Build the shareable HTML file

One file of plain HTML, CSS and JavaScript: no framework, no bundler, no server, everything inline, so it opens by double-click and survives being emailed around. Anyone should be able to run it by opening it.

Write it for a non-developer. Every label is in domain language, not code: buttons and state read like the business, not the reducer. Explain in plain words what is happening.

Lay it out with a clean hierarchy, top to bottom:

1. **Title and one-line explanation** of what the demo lets you explore (the question from step 1).
2. **Current state**: the full relevant state as a readable panel (labelled fields, not a raw JSON dump), re-rendered after every click so the change is visible. Where it helps a non-developer follow along, call out what just changed.
3. **Free-play buttons**: one button per action, always available, so anyone can poke at the model in any order. Each click dispatches its action and re-renders the state.
4. **Guided walkthroughs**: a set of scenarios, one per tab. Each tab holds a short plain-language description of the scenario (the situation it sets up and what to watch for) and, under it, the ordered buttons to press. Each step is a real button: clicking it performs that action and moves to the next step. Starting a walkthrough resets to a known initial state, so the scenario runs the same way every time.

Choose scenarios that show the awkward cases, the ones that are hard to reason about on paper: the happy path, a tricky edge case, and an attempt at something that should be illegal.

Keep it clean but restrained: clear typography, generous spacing, one accent color. No animations and no gimmicks, nothing that competes with the state and the buttons.

Done when the file opens offline by double-click and each scenario tab replays the same way twice in a row.

### 4. Hand it over

Give the user the path, or open it locally for them; they send it on if someone else should see it. They will click through the walkthroughs and free play when they get to it. The interesting moments are when they say "wait, that shouldn't be possible" or "huh, I assumed X would be different": those are the bugs in the idea, which is the whole point. If they want new actions or a new scenario, add them. Prototypes evolve.

### 5. Capture the answer

Once the prototype has answered its question, write the verdict and the question it settled into the reply, and into the ticket or decision record when one exists. The validated reducer, machine or function set lifts into the real module. The HTML shell stays in the scratch folder, where being one self-contained file keeps it trivially re-runnable. Keep a `prototype/<name>` branch only when a ticket will cite the answer.

Done when the verdict is written next to the question it answers.

## Anti-patterns

- **Adding tests.** A prototype that needs tests is no longer a prototype.
- **Wiring it to the real database.** Use in-memory state unless the question is specifically about persistence.
- **Generalizing.** No "what if we wanted to support X later". The prototype answers one question.
- **Blurring the logic and the page together.** If the pure module references the DOM, `document` or button handlers, it is no longer liftable. Keep the page a thin shell over a pure module.
- **Reaching for a framework, bundler or server.** It must be one file the recipient double-clicks; an app that needs a dev server defeats "shareable".
- **Shipping the HTML shell into production.** The page is optimized for being clicked through by hand. The logic module behind it is the part worth keeping.
