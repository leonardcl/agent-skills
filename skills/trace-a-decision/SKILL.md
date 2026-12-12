---
name: trace-a-decision
description: "Answer a question about code, its history or an outside fact without changing anything, every claim sourced and tiered by confidence. Triggers: how does X work, why was it built this way, what changed and when, where should this live, what does the spec or datasheet say, explain this to me. Not for a failure to diagnose (debug-feedback-loop)."
---

# Trace a decision

Answer a question about code, history or an external fact without changing anything. Every claim carries a source and a confidence tier from [epistemics](references/epistemics.md). "I could not determine how X connects to Y" beats inventing it.

## Boundary

Read-only: no code change, no commit, no pull request. If the answer shows the premise is wrong (the bug is elsewhere, the "why" is an accident, the doc contradicts the plan), say so first. If the question is a precursor to a change, finish the answer, then route the change with [task-routing](../task-routing/SKILL.md).

## Pick the mode from the phrasing

| Phrasing | Mode |
|---|---|
| how does X work, walk me through, where should this live, which layer owns this | How |
| why is it like this, why did we pick Y, what changed and when, who added this, what was the reason | Why |
| what does the datasheet, API, spec or official doc say, is this supported, what is the limit | Research |
| explain, teach me, help me understand (any mode) | add the rules in Explaining to a person |

A vague target ("why do we do it this way?"): pick the most likely referent from open files and recent edits, state the interpretation in one line, proceed.

## How

Find the code before describing it; never guess from names.

1. **Entry point.** What triggers this: a user action, an API call, a timer, a message, an interrupt? Done when you can cite the file and line where it starts.
2. **Trace the flow.** Follow the call chain from the entry point, read each function, note what data flows and how it transforms. Read the caller as well as the function: a parser may keep a blank line that the renderer later drops. Done when every step from trigger to observed output names a function.
3. **Key abstractions.** The central types, services, classes, nodes or topics. Read their definitions. Done when each one has a one-line purpose.
4. **Boundaries.** Where this subsystem meets others: what goes in, what comes out. Done when every input and output has a named source or consumer.
5. **The non-obvious.** Anything surprising, historical, or easy for a newcomer to get wrong. Done when each item has a citation or sits under Gotchas as an open question.

For a large subsystem (many files or services, a cross-cutting feature), and only if your agent can dispatch workers, send 2 to 4 read-only workers on distinct slices with the [explorer prompt](references/explorer-prompt.md). Give each the question, its angle and the files to start from. Wait for all of them, reconcile contradictions by reading the code yourself, then write one explanation. Without workers, do the passes yourself, one after another, and say so in the answer.

Output, dropping sections that do not apply:

- **Overview:** one or two paragraphs. What it is, what it does, why it exists.
- **Key concepts:** the few types or abstractions needed to follow the rest.
- **How it works:** the longest section. Trigger, steps, data path, decision points. Name files and functions ("`UserService` calls `AuthClient.refresh()`", not "the service delegates to the client"). Add a Mermaid or ASCII diagram only when components talk to each other or data transforms through stages.
- **Where things live:** the file and directory map someone needs to start working here.
- **Gotchas:** surprising behaviour, pitfalls, open questions you could not trace.

Placement questions ("where should this live"): answer with the existing owner of the nearest sibling behaviour, cite its file, and name the boundary the new code must not cross.

## Why

Code shows what it does, not why it exists. Motivation lives in commits, pull requests, notes and docs, all incomplete. Treat a hypothesis embedded in the question ("I assume it is for performance?") as one candidate among others.

1. **Anchor the code.** File paths, line ranges, key symbols. Then `git blame -L <start>,<end> <file>`, `git log --follow --oneline -- <file>`, `git log -S '<exact string>' -- <file>` or `git log -G '<regex>'`, `git show <hash>`, and `gh pr view <number> --json title,body,comments,reviews` when a remote exists. The playbook and its pitfalls (squash merges, cargo-culted patterns, bot commits, a blame line that only reformatted the code) are in [code archaeology](references/archaeology.md). Trace back past the latest commit; the current shape is an accretion. Done when you hold the commit that introduced the behaviour, its parent and the test added with it.
2. **Sweep the project's own record,** in this order, stopping when the question is answered: the project's status, continue-here or handoff files; its `docs/` and decision records (`docs/adr/` or similar); saved session handoffs; any memory or notes your agent loaded at session start; the user's notebook, if one is attached; product, business or partner documents for an outside forcing function. If a ticket tracker, docs service or error tracker is connected, query it too and cite it like any other source. Done when each source is either cited or listed as searched with nothing found.
3. **Tier every claim** (Direct, Supported, Inferred, Speculative, Unknown) and phrase it to match: "because" needs an adjacent citation; inferences say "appears to", "likely", "is consistent with". Never cite the code as evidence of its own intent. When two sources disagree, show both; do not pick the tidier story. Done when every claim sits in exactly one tier.

Prefer the record the system itself keeps over a neighbour's account of it. When a machine keeps raising an alarm and the host software's logs cannot say why, the controller's own log is the Direct source: if it shows no stop command from any client and the alarm raised by the controller itself, the suspect moves from the host software to the hardware path (the button, its cable, the IO board). A conclusion drawn from a neighbouring system's log is at best Inferred.

Output:

- **Found:** `[Direct]` and `[Supported]` claims, each with hash, pull request number, `file:line` or note path, and a short quote.
- **Inferred:** hedged claims with the inference chain visible ("given A and B, C is likely because D").
- **Hypotheses:** competing stories, each with evidence for and evidence against or missing. Skip when one answer is clear.
- **Don't know:** the specific questions left open, what was searched and with which terms, sources that were unreachable, who would know.
- **Sources:** one line per source consulted, including the ones that returned nothing.
- **Confidence:** one or two sentences on overall confidence.

If the question precedes a change, close with a Preserve / Change / Avoid / Risk list for that change.

## Research

External facts come from primary sources only: official docs, the library's own source, the spec, the datasheet, first-party APIs, never a secondary write-up of them. Follow every claim back to the source that owns it and cite it (URL plus section, or file plus line for vendored source). Quote the exact figure, register or limit rather than paraphrasing it. Mark anything the source does not state as Unknown; do not fill it from memory.

When the answer is reusable and the user asked for a report, file it in their notes with the citations (the [notebook curator](../notebook-curator/SKILL.md) covers where); that note is the one write this read-only skill makes. A long external report may use a deep-research tool if your agent has one, again only when the user asked for a report; otherwise research inline.

## Explaining to a person

When the ask is "explain", "teach me" or "help me understand", write for the person, not for a report:

1. Lead with a plain definition, the way a senior engineer says it out loud, with the common name, then tie it to this case ("in this repo, this is what turns an incoming webhook into a queued job").
2. Build the flow as diagrams (Mermaid or ASCII) that each add one part: first A to B, then redraw with C, then the return edge. One all-at-once diagram is a reference, not teaching. A single simple point needs no figure.
3. No pacing theatre: no "pause here", no "this is the tricky part", no "key insight", no quizzes, no asking them to say it back.
4. Smallest complete answer first, a sentence or two, then stop. Add layers when asked.
5. Keep the Why-mode confidence language intact; hedges are findings, not style.

For a lesson, an explanation for someone outside the team, or anything leaving the terminal, run it through [plain-language-edit](../plain-language-edit/SKILL.md) before sending.

## Before replying

- Every Found or Research claim has a citation, or it moves to Inferred.
- The Don't know section is present and specific. An empty one is suspicious.
- The user's embedded hypothesis was tested, not rubber-stamped.
- Nothing was written, committed or opened as a pull request (the one allowed note under Research aside).

## Try it

Why does a reader retain blank lines between paragraphs?

Anchor the parser line that keeps the blank line, then run `git log -S` on it to find the commit that introduced it. Read that commit's parent, the test added with it and any linked issue or review. A blame line that only reformatted the code leads to the wrong change; skip past it with `git log --follow`.

**Expected result.** A source-backed answer with How and Why kept apart: present behaviour cited to `file:line`, the introducing commit and its test cited by hash, the stated reason quoted from an issue or review as `[Direct]`, or the reason listed under Don't know with the searches that came back empty.

A test can prove that blank lines survive parsing. Only a dated decision, issue or review can support the further claim that editors asked for it.

**Limit.** Implementation alone rarely establishes an author's motivation; history can date a change without explaining it, and then the reason stays open.
