---
name: write-agent-instructions
description: "Write or edit any text an agent reads: a skill, an agent instruction file, hook output, a worker brief, a doc reached by a pointer. Triggers: write a skill, edit AGENTS.md or CLAUDE.md, the skill does not fire, tighten this prompt, brief a subagent, fix a skill description. Not for prose a person reads (plain-language-edit)."
---

# Write agent instructions

This applies to every document an agent consumes: a skill, an instruction file such as `AGENTS.md` or `CLAUDE.md`, hook output, a worker brief, a doc reached by a pointer. The packaging differs; the writing does not. The agent repeats the same process every run, so the levers below make that process predictable. When the document is a skill, also read [skill mechanics](references/mechanics.md). When one skill tree serves more than one agent harness, read [portability](references/portability.md) before you publish.

## Checklist

1. Front-load the leading word in every pointer and heading; the first words do the triggering.
2. Every step ends on a completion criterion the agent can check: "every modified model accounted for", not "understanding reached".
3. State the target behaviour. A prohibition earns its place only as a guardrail you cannot phrase positively, and then pair it with the positive.
4. Run the no-op test sentence by sentence: if the model already does it by default, delete the whole sentence.
5. The environment is the source of truth (scripts, config, directory layout, `--help`); a doc that restates it is a cache. Cache only what the agent cannot look up: the unwritten convention, the reason, the gotcha.
6. Point, do not copy: one authoritative home per meaning, reached by path, so a behaviour change is a one-place edit.
7. Content used on every invocation lives inline in the skill file; content only some branches reach goes behind a pointer in `references/`. That is the whole progressive-disclosure decision.
8. Write a dependency as `invoke the <name> skill (read ../<name>/SKILL.md)`, one skill per line. A user-invoked skill is a label for the human ("run /name or $name"), never invoked.
9. Keep a concept's definition, rules and caveats under one heading. Scattering fragments a meaning, duplication repeats it, and both cost.
10. Split by sequence only when visible later steps tempt the agent to rush the current one, and only across a real context boundary (a worker dispatch or a handoff).
11. A description is one line under 350 characters: the situation first, then 4 to 8 triggers in the user's own vocabulary, then one negative naming the nearby skill.
12. One trigger per branch; synonyms for one branch are one branch written twice.
13. Cut identity the body already carries; every word of an always-loaded pointer costs on every turn.
14. Use sentence-case headings, no em dashes, no emoji and harness-neutral verbs (see [portability](references/portability.md)).
15. Shorter is safer: a document too long to keep relevant turns into sediment.

Done when every line of the document passes all fifteen.

## Context pointers

A context pointer is a line held in context that names out-of-context material and encodes the condition for reaching it. A skill description is one; a line in `AGENTS.md` naming a doc is the same object. The wording, not the target, decides when the agent reaches the material. A must-have target behind a weakly worded pointer is a variance bug: sharpen the wording first, and inline the material only if sharpening fails.

## The two loads

Every line you add spends one of two budgets. Context load is always-loaded material (an `AGENTS.md` line, a skill description) spending tokens and attention every turn whether or not it fires. Cognitive load is what the human must remember exists. Material behind a pointer escapes context load for the price of the pointer's line; material with no pointer rides entirely on the human's memory. Spend cognitive load where human judgement matters and remove it where it does not.

## Information hierarchy

There are two content types: steps (ordered actions) and reference (rules and facts consulted on demand). There are three tiers by how soon the agent needs them: in-file step, in-file reference, and disclosed reference behind a pointer. Push too little down and the top bloats; push too much and you hide what the agent needs. When a document has steps, in-file reference that should have been disclosed buries them and makes attending to them a coin flip.

## Completion criteria

Two properties make a criterion a lever. Clarity: the agent can tell done from not done, so it does not finish early with the later steps pulling at it. Demand: how much it requires. "Every rule applied" binds flat reference the way "every step done" binds a sequence, which is how an all-reference document still carries an exhaustiveness bar. The strongest criteria are both checkable and exhaustive.

## Leading words

A leading word is a compact concept the model already holds (lesson, fog of war, tracer bullet, tight loop, red) that anchors a region of behaviour in one token. Repeat the token, never the sentence. In the body it anchors execution; in a pointer it anchors invocation; and when the same word lives in prompts, docs and code, the agent links them. Hunt for triads spelled out at three sites and sentences gesturing at one idea; each collapses into a word. A word too weak to beat the default ("be thorough") is a no-op; the fix is a stronger word ("relentless"), not another technique. Reach for a pretrained word before coining one: a coined word recruits no priors and costs definition tokens.

## Pruning

- Check relevance line by line: exposition, a branch that should be disclosed, and anything gone stale all fail.
- Delete failed sentences whole rather than trimming words from them.
- The no-op test is model-relative: settle a disagreement by running the document, not by debate.
- Before blaming a rule's wording for a failed run, check from the run's trace (the files it opened, the context it loaded) that the agent loaded that text and saw no text from another condition.

## When editing a skill

- Tell it to do the thing and skip the reason; explain only where the rule is confusing without one.
- Delegate by path; never restate another skill's content. Other skills and shared rule documents appear as `invoke the <name> skill (read ../<name>/SKILL.md)` or a relative path.
- Do not overfit one conversation. A preference stated once and contradicted another time is noise; codify only what recurs.
- Add a section only for a specific, non-default rule. "Communicate clearly" is not a section; "short paragraphs, tables when comparing options" is. Skip a section that has no rule rather than filling it for symmetry.
- Address "the user" in imperatives, never by a first name. Keep the prose operational, with no metaphors and no content restated from other skills.
- When in doubt, delete. A skill is not a manual.
- Any skill, model- or user-invoked, may invoke a model-invoked skill; only the human can reach a user-invoked one, so a router names those as labels.
- When a skill fails to fire, tune its description first (situation, triggers, negative); restructure the body only if that does not fix it.
- Every path the skill names must exist. Open each one; most skill linters do not check.
- After any edit, run your skill lint and discovery refresh, if your setup has them; both must pass before you commit.

## Testing a skill

Separate discovery from execution. If the wrong requests select a skill, try the intended request and a neighbouring request against its description. If the right skill opens but the work fails, find the step where the agent made a different decision, and write the missing input, choice or observable stopping condition at that step.

Test against a fresh agent, blind. Give it the skill, a disposable input and an ordinary task. The prompt reads like an organic user request: no eval, test, judge, rubric or benchmark words in any path or prompt the candidate sees. Keep the expected answer with the reviewer. Grade what it built from files and diffs, never from its own report, and exercise the result yourself. Freeze the skill until the candidate reports, and read the brief once for a second meaning before launch.

Done when a fresh reader, given only a standalone copy of the skill, produces the expected result and every relative link resolves from that copy.

## Try it

A skill tells the agent to check a notebook's index but gives no sign of completion. Agents stop after reading the index and report it fine, even when a link points at a heading that no longer exists.

Rewrite the last step to end on an observable state: "Open each index link and show the heading it lands on; done when every link lands on its named heading." Run the no-op test on the rest and cut "be careful with links". Hand a standalone copy, a disposable notebook with one broken link and the request "tidy up my notebook index" to a fresh agent. Open the index it leaves behind and follow every link yourself.

**Expected result.** A standalone skill whose trigger, inputs, example and final check a new reader can follow, and a test run in which the broken link is either fixed or reported with the heading it should reach. "Review the notes" can end at inspection; "open the index link and show the destination heading" makes a wrong or missing link visible in the delivered result. The reader's statement that the links work is only a lead.

**Limit.** Trigger wording still depends on how a particular host discovers skills, and one blind run shows the skill can work, not that it always will.
