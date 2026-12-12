---
name: slice-into-tickets
description: "Split a spec, plan or settled conversation into vertical-slice tickets, each sized to one fresh context and naming its blockers; or map an effort whose route is unclear. Triggers: break this into tickets, slice this spec, make issues, plan the build order, what can run in parallel. Not for writing the spec (behavior-specification)."
disable-model-invocation: true
---

# Slice into tickets

Turn a spec, a plan or the conversation so far into tickets: vertical slices, each sized to a single fresh context window, each naming the tickets that block it. Tickets are local files any agent or person can pick up. When the destination is clear but the route is not, start a map instead (see Map mode).

## Where tickets live

- One feature per directory, `<project>/.scratch/<feature>/`, kept out of version control unless the project says otherwise. The spec, if there is one, is `spec.md` there.
- One file per ticket at `.scratch/<feature>/issues/NN-<slug>.md`, numbered from `01` in dependency order (blockers first). Never a single combined tickets file.
- `Blocked by: NN, NN` is a text line near the top; `None` means it can start now. A ticket is unblocked when every number it lists has `Status: done`.
- `Status:` is one of `ready`, `in-progress`, `done`. Notes and follow-ups append under `## Comments`; the worker's report goes under `## Report`.
- A shared tracker may mirror the files (for example `gh issue create`), only when the user asks. It is never required.

## Steps

1. Gather context. Work from what is in the conversation. Given a spec path or an issue, read its full body. Done when you can state the feature's end-to-end behavior in one sentence.
2. Read the code you will touch, if you have not already. Use the project's own vocabulary in titles and bodies and respect any recorded decisions in that area. Look for a prefactor that makes the change easy; if one exists, it is ticket 01 and everything else is blocked by it. Done when you know the seams each slice crosses.
3. Draft vertical slices. Each slice cuts a narrow but complete path through every layer it needs (schema, API, UI, tests), not one layer at a time. A finished slice is demoable or verifiable on its own. Each slice fits one fresh context window; if you doubt it fits, split it. Done when every slice ends in something a person can observe.
4. Give each ticket its blocking edges: only the tickets that genuinely gate it. Tickets with no blockers, or whose blockers are all done, are the frontier; work it in number order. Done when walking the tickets in number order never meets an unfinished blocker.
5. Present the breakdown once as a numbered list (title, blocked by, what it delivers) and proceed unless told otherwise. State any assumption about granularity in one line rather than asking.
6. Write the files from the [ticket template](references/ticket-template.md). Do not close or edit any parent spec or issue. Done when every ticket has a filled VERIFY line, and the last ticket introduces no hidden integration step.

### Wide refactors

One mechanical change (renaming a column, retyping a shared symbol) whose blast radius fans across the codebase cannot land green as a single slice. Sequence it as expand, migrate, contract instead:

- **Expand** adds the new form beside the old, so nothing breaks.
- **Migrate** moves call sites in batches sized by blast radius (per package, per directory). Each batch is its own ticket, blocked by the expand; the old form keeps CI green between batches.
- **Contract** deletes the old form, in a ticket blocked by every batch.

When batches cannot stay green alone, keep the sequence but let them share an integration branch, with every batch blocking a final integrate-and-verify ticket. Green is promised only there.

## Ticket body

The ticket is the contract a worker with no access to this chat builds from, and it may sit for weeks while the code moves under it.

- **Durable over precise.** Name types, signatures, config shapes and behavior; never file paths or line numbers.
- **Behavioral, not procedural.** Say what the system does afterwards, not which function to edit.
- **Acceptance is a predicate a stranger can check**, one per line.
- **Scope says what is out**, so the worker does not gold-plate.
- **No code snippets**, except one a prototype produced that encodes a decision more precisely than prose (a state machine, a reducer, a schema). Trim it to the decision-rich part and say where it came from.

Fields, in order: GOAL / SCOPE / CONTEXT (pointers only) / ACCEPTANCE / VERIFY / FORBIDDEN / REPORT. VERIFY is the exact command or the surface to exercise. A ticket with an empty VERIFY line is not ready, so it does not get `Status: ready`. The template, a bug example, an enhancement example and a bad ticket are in the [ticket template](references/ticket-template.md).

## Map mode

For an effort too big for one session where the destination is clear but the route is fog, do not pre-slice. Start `<project>/.scratch/<effort>/map.md` from the [map template](references/map-template.md), with Destination, Notes, Decisions so far (one line per resolved question, a gist plus a link, never the detail), Not yet specified and Out of scope. Name the destination first; it fixes the scope and shapes every ticket.

Map tickets are questions, not builds. They live in the same `issues/` directory with a `## Question` body and the same `Blocked by` and `Status` lines. Fog or ticket: can you state the question precisely now? If yes, it is a ticket, even if blocked. If not, it is a line under Not yet specified, coarser than a ticket; one patch of fog may become several tickets or none once the frontier reaches it. Work beyond the destination is not fog: it goes under Out of scope and never graduates.

To resolve a question: pick the first frontier ticket, answer it, append the answer under `## Answer`, set `Status: done`, add a gist line to Decisions so far, then add the tickets the answer made specifiable and delete the fog they replace. A question that needs a fact from outside the working directory runs inline with [trace-a-decision](../trace-a-decision/SKILL.md). No claiming, no labels, no one-ticket-per-session rule. When no fog remains and the way is clear, tell the user to run [behavior-specification](../behavior-specification/SKILL.md), then come back here and slice.

When the user wants phase tracking and formal gates, a heavier planning workflow is the alternative, and only when the user asks for it.

## Building a ticket

Read the ticket. Use [behavior-first-tests](../behavior-first-tests/SKILL.md) at the seams it names. Run the project's checks as you go: the typecheck and the touched tests often, the full suite once at the end. Review the result against the spec with [review-a-change](../review-a-change/SKILL.md) before calling it done. Fill in `## Report` with PASS, ISSUES or BLOCKED plus evidence, set `Status: done`, and commit with a Conventional Commit message.

## Try it

Add a searchable local book list with a clear action on the empty state.

**Expected result.** Three ticket files cover a first usable search, the empty state and the clear action, each with blocking edges, a VERIFY line and acceptance checks a stranger can run.

`01-search-static-list.md` (blocked by None) searches a fixed list and shows at least one result; VERIFY types a known title and sees it listed. `02-empty-state.md` (blocked by 01) shows a message when nothing matches; VERIFY types a title that is not in the list. `03-clear-from-empty-state.md` (blocked by 02) adds a clear action that restores the full list, reusing the result path that 01 already proved. Each slice touches the input, the filter and the rendered list together, so each one can be demoed on its own.

**Limit.** Creating or assigning tickets in a shared tracker requires the user's request. A ticket proves only what its VERIFY line exercises.
