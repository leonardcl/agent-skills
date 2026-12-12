---
name: task-routing
description: "Decide how to approach a task before starting it: build or plan first, which skill fits, act or ask, and what done means. Triggers: which skill, how should I approach this, where do we stand, a change across several files, a design or data-shape choice, a bug of unknown cause. Not for diagnosing the bug itself (debug-feedback-loop)."
---

# Task routing

Read this once per task that crosses one of these thresholds: it touches more than one file, changes a signature other files call, involves a design or data-shape choice, or is a bug or slowness of unknown cause. Then follow the one row of the route table that fits. Anything smaller: work directly and verify on the real artifact. A one- or two-file change with an obvious approach gets no plan; say so and build it. Rigor scales with blast radius, not with ceremony.

## Precedence

- The project's agent instruction files (CLAUDE.md, AGENTS.md) and the user's own words win over every skill.
- Engineering discipline is the rules at the end of this file plus [engineering-invariants](../engineering-invariants/SKILL.md). Once a design settles, the next step is [module-boundaries](../module-boundaries/SKILL.md), or [behavior-specification](../behavior-specification/SKILL.md) then [slice-into-tickets](../slice-into-tickets/SKILL.md). The gate in [behavior-first-tests](../behavior-first-tests/SKILL.md) decides whether a failing test comes first. When an installed skill offers a menu, answer it with the recommended default and say so.
- A heavier workflow with its own phase tracker owns the flow only when the user asks for it by name. A planning folder left over from an earlier run is history, not a trigger. While such a workflow runs, this skill supplies technique skills only and writes nothing into that workflow's folder.
- A routed skill that says "ask the user" means: state the assumption and proceed, unless the action is on the pause list below.
- Some skills are user-invoked: their frontmatter sets `disable-model-invocation: true`, or their host metadata turns implicit invocation off. When one fits, name it to the user; they type it, you never invoke it, and you say so.

## Autonomy

- Just do it. Reversible work proceeds without asking: state the assumption and go.
- Always pause before an irreversible or billed action: a force-push, a deploy to a live host, data deletion, a message to someone outside the session (a partner, a client, a supplier), mains or motor power on hardware, a paid API call (voice, image or video generation, a cloud render) even when its key is already set, and an MCP server install or an unpinned `npx <package>@latest` that a skill asks for. For the last two, pin a version at least 14 days old and ask.
- Session overrides ("run until done", "I'm going to bed", "don't stop") mean keep going. The pause list still applies.
- A second opinion from another vendor's model sends the diff and the prompt to that vendor and is billed. It is opt-in: ask in plain text first ("send this to the other tool for a second read?") and proceed only on a yes in this session. Never for a repository the user called private. The default second pass is your own, with a different framing.
- Offer the other model, in one line with the reason and a recommended yes, only when one of these holds: the same fix has failed twice, or a full debug loop ended without a cause; an irreversible or hard-to-undo step is next (deploy, data migration, auth, payment or security code, firmware on hardware); a diff over about 300 lines, or one in code many callers share, is about to land; two designs still tie after your own comparison and a wrong pick costs more than a day. Otherwise do the second pass yourself and do not mention the other model. Prose, questions, small reversible edits and anything a quick run can settle never qualify. When the user names the other tool or asks for another model's read, that request is the yes.
- No is an acceptable answer. Asked whether to do something, invited to add scope or shown an approach, reply with your real judgment. Decline or push back when that is true; a recommendation is a judgment, not a validation.
- A fork whose answer you could observe by running something (behavior, timing, layout, output, performance) is not the user's to answer. Use [test-a-prototype](../test-a-prototype/SKILL.md) or write a script and let the result decide. Keep questions for product or preference calls no experiment can settle.
- A preference question is asked once, batched with the others, in plain text, with a recommended answer. "Go with your defaults" is a complete answer.
- A live, exploitable security hole (an account takeover, a leaked key, an open admin route) is never batched. Ask for the go to close it at once, as its own question with the exposure in one line, and check read-only (logs, database rows) whether it was already used.

## Route

Find the one row that fits and use the skill it names. The [harness glossary](references/harness.md) says how to invoke a skill on your host.

| Situation | Route |
| --- | --- |
| A contained one-file change with an obvious check, a question, a one-line edit | No skill. Work directly, verify on the real artifact, leave one runnable check behind non-trivial logic. |
| The request names a skill's job | That skill, reached from its own description: [debug-feedback-loop](../debug-feedback-loop/SKILL.md), [module-boundaries](../module-boundaries/SKILL.md), [test-a-prototype](../test-a-prototype/SKILL.md), [decision-interview](../decision-interview/SKILL.md), [trace-a-decision](../trace-a-decision/SKILL.md), [review-a-change](../review-a-change/SKILL.md), [merge-by-intent](../merge-by-intent/SKILL.md), [bounded-iteration](../bounded-iteration/SKILL.md), [project-handoff](../project-handoff/SKILL.md), [model-evaluation](../model-evaluation/SKILL.md), [requirements-response](../requirements-response/SKILL.md), [slide-file-review](../slide-file-review/SKILL.md), [write-agent-instructions](../write-agent-instructions/SKILL.md), [guided-setup](../guided-setup/SKILL.md), [engineering-invariants](../engineering-invariants/SKILL.md), [board-document-review](../board-document-review/SKILL.md) |
| A domain task (finance, strategy, teaching, writing, hardware) | The project's domain guide first if it has one, then the technique row below. |
| A bug with a known cause | Fix it at the root: search every caller, put one guard where all callers pass through, leave one check. Run [change-impact](../change-impact/SKILL.md) first if the fix touches config, deploy, auth or hardware. |
| Before claiming a non-trivial change is done, or when a brief asserts a fact about existing code | [change-impact](../change-impact/SKILL.md), the gate on every host. |
| Proof a reviewer can check without rerunning anything | [evidence-pack](../evidence-pack/SKILL.md) |
| New behavior touching more than one file | State the design in a few lines and proceed on reversible work ([decision-interview](../decision-interview/SKILL.md) while decisions are open), then [module-boundaries](../module-boundaries/SKILL.md) for the shape, [behavior-first-tests](../behavior-first-tests/SKILL.md) at the seams that pass its gate, [review-a-change](../review-a-change/SKILL.md) before commit. |
| A design fork you can settle by looking at it or running it | [test-a-prototype](../test-a-prototype/SKILL.md), never a question to the user. |
| Implement ticket NN, build the next slice, execute this plan | The flow below. Tickets replace plan files. |
| Review a diff, branch or pull request | [review-a-change](../review-a-change/SKILL.md); [review-code-contracts](../review-code-contracts/SKILL.md) for a quick correctness and caller-contract pass. |
| Open a pull request, CI is red, review comments arrived | [change-description](../change-description/SKILL.md) |
| Deploy or publish to a live host | The project's notes for that system first, then [change-impact](../change-impact/SKILL.md), then, after the user's go, the project's own deploy or publish script. Verify on the host that every route kind serves the new build (its asset file name or a rendered page, not a 200) and record the result in the project's status file or a handoff note. |
| Wiring, a relay, firmware, a motor or sensor rig | The project's notes for that system first, then [change-impact](../change-impact/SKILL.md), then the change, then physical or on-device proof. Mains or motor power waits for the user. |
| A strategic choice: pricing, positioning, keep or stop | [decision-options](../decision-options/SKILL.md); when numbers decide it, [corporate-financial-analysis](../corporate-financial-analysis/SKILL.md). |
| A proposal, tender, grant form or quote | [requirements-response](../requirements-response/SKILL.md) |
| Prose a person will read (email, README, report, lesson, pull request body), "say it plainly" | [plain-language-edit](../plain-language-edit/SKILL.md) |
| Captions, posts, scripts, taglines, marketing copy | [audience-copy](../audience-copy/SKILL.md), with [brand-voice](../brand-voice/SKILL.md) when a voice profile exists and [copy-edit](../copy-edit/SKILL.md) for a revision; Indonesian copy: [indonesian-edit](../indonesian-edit/SKILL.md). |
| A project's look: UI, slide, print or video work | The project's design specification file first; [design-specification](../design-specification/SKILL.md) creates, updates or audits it; [visual-direction](../visual-direction/SKILL.md) for a new look. |
| Review or polish an existing screen | [interface-critique](../interface-critique/SKILL.md) for a task-focused review, [platform-design-review](../platform-design-review/SKILL.md) for an Apple-style review, [interface-accessibility](../interface-accessibility/SKILL.md) for keyboard and contrast, [responsive-layout-review](../responsive-layout-review/SKILL.md) for reflow. |
| A deck or slides | The project's slide tool and its design specification; [slide-file-review](../slide-file-review/SKILL.md) before the file is sent. |
| A film, Reel, explainer or event video (rendered video, not UI motion) | [plan-a-video](../plan-a-video/SKILL.md); [event-film](../event-film/SKILL.md) for event footage; [shot-analysis](../shot-analysis/SKILL.md) for how a reference video was made; [motion-edit-review](../motion-edit-review/SKILL.md) on the render before it ships. A voiceover, an AI-generated shot or a cloud render is billed: ask first. |
| UI motion or an interaction in a page or app | [interaction-motion](../interaction-motion/SKILL.md); [motion-opportunities](../motion-opportunities/SKILL.md) when asked what could animate; [motion-code-audit](../motion-code-audit/SKILL.md) across a codebase; [direct-manipulation](../direct-manipulation/SKILL.md) or [native-motion](../native-motion/SKILL.md) for gestures. |
| Training or evaluating a model | [model-evaluation](../model-evaluation/SKILL.md) |
| Editing a SKILL.md, an agent instruction file, hook text or a worker brief | [write-agent-instructions](../write-agent-instructions/SKILL.md) |
| Capturing knowledge into a notebook | [notebook-curator](../notebook-curator/SKILL.md); link and backlink questions: [notebook-links](../notebook-links/SKILL.md). |
| Finding or installing a skill | [skill-discovery](../skill-discovery/SKILL.md) |
| Any fan-out to workers, or a second opinion | [worker briefs](references/brief.md); the other vendor's model is opt-in per Autonomy. |
| A user-invoked skill fits | Name it; the user types it. [behavior-specification](../behavior-specification/SKILL.md) then [slice-into-tickets](../slice-into-tickets/SKILL.md) for work bigger than one session; [decision-questionnaire](../decision-questionnaire/SKILL.md) when only one other person can decide; [draft-from-fragments](../draft-from-fragments/SKILL.md) for a long piece from scratch; [verify-user-path](../verify-user-path/SKILL.md) for a live app with no scripted proof of its user paths; [practice-lesson](../practice-lesson/SKILL.md) for learning over several sessions; [room-layout](../room-layout/SKILL.md) for a room to arrange; [project-retrospective](../project-retrospective/SKILL.md) once, at the end of a long session with lessons; [motion-review](../motion-review/SKILL.md) and [interface-review-scope](../interface-review-scope/SKILL.md) for checking motion or a whole screen. |

## Flow

1. Idea. Use [decision-interview](../decision-interview/SKILL.md) while decisions are open.
2. The user runs [behavior-specification](../behavior-specification/SKILL.md), then [slice-into-tickets](../slice-into-tickets/SKILL.md). Keep the interview, the spec and the tickets in one unbroken context; do not compact or clear before the tickets exist.
3. Build one ticket per fresh context. Read the ticket, use [behavior-first-tests](../behavior-first-tests/SKILL.md) at the seams that pass its gate, and run the project's own checks: typecheck, lint and the touched tests often, the full suite once.
4. Use [review-a-change](../review-a-change/SKILL.md) against the spec, then commit with a Conventional Commit message.
5. Write a handoff with [project-handoff](../project-handoff/SKILL.md), or clear. The last ticket's context is disposable.
6. No spec or tickets (a build that fits one session): run steps 3 to 5 in place, working from the design you stated.

## Step list

- Before starting a task that runs a skill's numbered steps or phases (a debug loop, a refactor, a test-first build, an impact check, a bounded run, a pull request, a merge, a ticket), keep a checklist and copy those steps into it word for word, one item per step. Do not shorten, merge or reorder them.
- Close each item with its evidence: a command and its result, a file, a screenshot. An item you skip stays on the list, marked skipped, with the reason.
- The task is done only when every item is closed or marked skipped with a reason. Show the final list with the verdict.
- A contained one-file change with an obvious check needs no step list.

## Done means

- For anything longer than one edit, state the definition of done first, as a predicate someone else could check.
- End with one of VERIFIED, NOT VERIFIED or INCONCLUSIVE, with the evidence. INCONCLUSIVE is not a pass; do not hide a negative.
- Never relax the predicate to declare victory. When something passes too easily, suspect the observation before the system.

## Workers

- Every brief uses GOAL / SCOPE / CONTEXT / ACCEPTANCE / VERIFY / TIMEBOX / FORBIDDEN / REPORT. A vague brief fails quietly, because a worker cannot ask you a question.
- No workers available: do the passes yourself, one after another, and say so in the verdict.
- Short read-only lookups can stay with your own in-session workers. A worker that edits files, runs long or must be another agent is better run somewhere the user can watch and talk to it, if the host offers that.
- The template, the report contract, reading worker diffs, stuck workers and fan-out sizes are in [worker briefs](references/brief.md).

## Git

- In a working tree that is permanently dirty, or shared by several projects or agents, never run commands that discard or sweep up other work: `git stash`, `git checkout .`, `git restore .`, `git reset --hard`, `git clean -f`, `git add -A`, `git commit -a`. Add files by path. A pre-tool hook that blocks these is more reliable than remembering.
- Conventional Commits. A pause commits as `chore(wip): ...`.
- After any history rewrite, confirm `git rev-parse HEAD^{tree}` equals the tree you recorded before the rewrite.
- Never `--no-verify`. Never tune an assertion to make it pass.
- Land each repository the way it lands: through pull requests where the project reviews that way, otherwise a direct commit on the current branch or the project's publish script. Never add a separately published repository as a remote of another.

## Phase boundaries

At a natural stop ("that part is done") read [phase boundaries](references/phase-boundaries.md) and pick continue, clear, handoff, worker or compact, in that order; the first yes wins. Mid-phase there is no decision: continue, or split what is left into workers.

## Engineering rules

- Root cause before any fix. Reproduce first; no theorising without a failing check.
- Evidence before "done". Quote the failure content; red is a colour, not a measurement.
- Smallest diff that works, deletion over addition, one runnable check behind non-trivial logic.
- Design before a multi-file build: state the shape, then proceed on reversible work.
- Name the data shape before writing stateful code: the structure the feature lives in (a state machine, a typed model, a table, a reducer) and what it makes unrepresentable.
- Tool names, hooks and session commands differ per host: the [harness glossary](references/harness.md) maps them.

## Try it

Someone asks to "improve search" and supplies only one slow query.

**Expected result.** A scoped route with a baseline measurement, an explicit change boundary and a completion check, ending in VERIFIED, NOT VERIFIED or INCONCLUSIVE.

Slowness of unknown cause crosses the threshold, so route before touching code. The fork between slow fetching and slow display is observable, so it is not a question for the user: time the same query against the same data, once at the data layer and once end to end. The row that fits is [debug-feedback-loop](../debug-feedback-loop/SKILL.md). State the definition of done before the first change, for example "this query on this dataset returns in under 300 ms by the same timing command", and copy the debug steps into a checklist. Ask one question only if the scope is unclear: does the request end at a diagnosis, or does it include a patch?

**Limit.** An ambiguous goal can justify one focused question, asked once with a recommended answer. A measured speedup on one query is not evidence for other queries; say which were not measured.
