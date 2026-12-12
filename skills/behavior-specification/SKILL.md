---
name: behavior-specification
description: "Turn a settled design conversation into one standalone spec: problem, solution, user stories, data shape, implementation and testing choices, a checkable definition of done. Triggers: write the spec, turn this into a spec, spec this feature, before slicing tickets, hand this design over. Not for settling open decisions (decision-interview)."
disable-model-invocation: true
---

# Behavior specification

Synthesise what the conversation and the codebase have already settled into one spec file. Do not interview the user; the interview already happened. The spec is the handoff between a design session and a build session, possibly in another tool or by another person, so it must stand alone.

## Steps

1. Read the repository if you have not already. Use the project's own vocabulary (its glossary file when one exists) and respect any decision records in the area you touch. Done when every term the spec uses either comes from the project or is defined in the spec.
2. Trace one user journey from its entry state through the action to the observable result. Define every ambiguous term with contrasting examples: a "saved paragraph" might mean the last one opened or the last one completed, and those differ when a reader leaves halfway through. Done when each ambiguous term has an example that tells its meanings apart.
3. Mark every claim about existing code that the spec leans on ("the API already handles Y", "X is only called from Z") as a hypothesis. Check each one with [change-impact](../change-impact/SKILL.md) before designing against it, and record the rung of evidence reached: 1 someone said so, 2 a file and line you read, 3 you walked the failure path by reading, 4 you ran it, 5 you reproduced it in the app. Anything below rung 4 stays labelled unproven in the spec. Done when every hypothesis has a rung.
4. Pick the seams the feature will be tested at. Prefer existing seams, at the highest point possible; the ideal number is one. State the choice; do not ask. Done when each seam has the command or surface that exercises it.
5. Give each agreed rule an acceptance example and the boundary at which to check it. Keep every unresolved product choice visible under Open questions, so an implementer can tell which cases are ready; never settle one silently. Done when every rule has an example and every open choice is listed.
6. Write `<project>/.scratch/<feature>/spec.md` from the template below, creating the directory and keeping `.scratch/` out of version control. Write to the project's docs instead only when the user says so. Done when the file exists.
7. Reply with the path, the definition of done verbatim, any hypothesis still unproven and any open question.

## Template

```markdown
# <feature>

## Problem
The problem, from the user's perspective.

## Solution
The solution, from the user's perspective.

## User stories
Numbered. As many as the feature has, no padding.
1. As an <actor>, I want <feature>, so that <benefit>.

## Data shape
The first implementation decision: the organizing structure the feature lives in
(a state machine, a typed model, a table, a discriminated union, a registry, a reducer),
chosen before any module. Say what it makes unrepresentable. Boring code is fine when the
shape is already clear, local and unlikely to grow.

## Implementation decisions
Modules built or changed, their interfaces, schema changes, API contracts, specific
interactions, architectural choices. No file paths and no code snippets; they go stale.
One exception: a prototype snippet that encodes a decision more precisely than prose
(a state machine, a reducer, a schema, a type shape), trimmed to the decision-rich part
and marked as coming from a prototype. If a module-boundary sketch exists, summarise it here.

## Hypotheses about existing code
One line each: the claim, the evidence rung reached, proven or unproven.

## Acceptance examples
One per agreed rule: the starting state, the action, the observable result, and the
boundary (unit, API, UI) where it is checked.

## Testing decisions
The fewest, highest seams, stated. Test external behavior, not implementation.
Name prior art in the codebase. For each decision, the verification surface: the
real artifact and the exact command that proves it.

## Definition of done
A checkable predicate, not a feeling: named tests green, a named script prints X,
a measured number under Y. Later reviews and automated runs measure against this line.

## Open questions
Product choices not yet settled, each with the cases it blocks.

## Out of scope
What this spec deliberately does not cover.
```

The usual next step is [slice-into-tickets](../slice-into-tickets/SKILL.md), which the user starts. For the shape of the modules, see [module-boundaries](../module-boundaries/SKILL.md).

## Try it

A bookmark should reopen the last paragraph a reader completed.

**Expected result.** A spec with normal, first-use and missing-paragraph examples, a hypothesis about paragraph IDs with its evidence rung, a definition of done and the remaining open questions.

"Completed" needs a contrasting example: a reader who opens paragraph 12 and leaves halfway should reopen at 11, not 12. Whether saved paragraph IDs survive edits to the text is a hypothesis about existing code; it stays unproven until someone runs an edit and reloads the bookmark (rung 4). A bookmark that points to a deleted paragraph needs an explicit fallback. If nobody has chosen it, it goes under Open questions with the case it blocks, beside the first-use and ordinary-reopen examples, so an implementer can tell which cases are ready.

**Limit.** Do not silently settle open product choices. A spec records decisions; it does not make them.
