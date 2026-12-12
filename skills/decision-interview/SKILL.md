---
name: decision-interview
description: "Question the user in rounds about a plan's open decisions, each with a recommended answer, until nothing is silently assumed; facts are looked up, not asked. Triggers: grill me, stress-test this, poke holes, am I missing something, before we build, a supplier decision. Not for questions only someone else can answer (decision-questionnaire)."
---

# Decision interview

Interview the user until you reach a shared understanding. Map the subject as a design tree: every decision branches into the decisions that hang off it.

Work the tree in rounds. The **frontier** is every decision whose prerequisites are already settled: the questions you can ask now without guessing at answers you have not heard yet. Ask the whole frontier in one round, number each question and give your recommended answer. Then wait for the user's answers before the next round.

Format a round like this:

```
**Q1** - **<question title>**: <question body, may be several paragraphs, may list choices>

Recommended: <your recommended answer>

---

**Q2** - **<question title>**: <question body>

Recommended: <your recommended answer>
```

Word each question so that "yes" accepts your recommendation.

Each round the user answers reshapes the tree: settled decisions push the frontier outward and unblock the questions that depended on them. Recompute the frontier and ask the next round. A question whose answer depends on another question still open in this round belongs to a later round, not this one.

## Steps

1. Inspect the current behavior and the material first: the code, the docs, the hardware, the existing records. List only the decisions that material cannot answer. Done when every remaining question is a choice, not a fact.
2. Ask the frontier as one numbered round, each question with a concrete example of the conflict it settles and an implementable recommended answer. Done when the round is sent and you are waiting.
3. Fold the answers into the tree, record each settled term as it lands, and ask the next frontier. Done when the frontier is empty: every branch visited, every fact looked up, nothing left silently assumed.
4. Close with the decisions. Do not build on them until the user confirms the shared understanding or settles the last round with "go with your defaults".

## Bounds

- The default is two rounds. Run a third only if the frontier is still non-empty after the second, and say so.
- Ask the whole frontier per round, never one question at a time.
- Every question carries a recommended answer. "Go with your defaults" or "just do it" settles the whole round with the recommendations.
- Finding facts is your job, never the user's. When a frontier question needs a fact from the environment (the filesystem, a tool, a datasheet, a config), look it up yourself; dispatch a worker only if the lookup is long and workers exist. Finish the lookups a round depends on before you send it: a round sent while a lookup runs can change under the user or arrive as an extra batch, and the default is two rounds.
- Never ask a fact. Before asking, classify each question. If the answer is something you can observe by running something (behavior, timing, layout, output, whether a sensor reads at all), build the smallest check with [test-a-prototype](../test-a-prototype/SKILL.md) or a script and report the observation instead. Keep the question for a product or preference call no experiment can settle.
- Cross-check claims against the code or the hardware when both exist: "The code cancels whole orders, but you just said partial cancellation is possible. Which is right?"
- The decisions are the user's. Put each one to them and wait; an unanswered question stays open.

## Outputs

Three modes. The first is the default; the other two only add to it inside a project.

1. **Decisions in chat.** Close with a numbered list of what was settled and what was assumed on your recommendation.
2. **Decision record.** Write one only when all three hold: it is hard to reverse (changing your mind later costs real effort), it would surprise a reader without context, and it came from a real trade-off with genuine alternatives. Any one missing, skip it. Format and location: [decision records and glossary](references/decision-records.md).
3. **Glossary.** When a term is settled, append it to the project's glossary file the moment it lands, creating the file lazily and never using it for anything but the glossary (no specs, no implementation notes). If the file exists, read it silently first and call out any term the user uses that conflicts with it. Be opinionated: one canonical word per concept, the others under Avoid. When a definition mentions another glossary term, bold it and let the sentence say how the two relate. Only terms specific to this project; general programming concepts do not belong. Format: [decision records and glossary](references/decision-records.md).

Outside a repository (a partner, grant, hardware or pricing decision with no project directory) the skill is stateless: mode 1 only.

## Hand-offs

- When the blocker is "only person X knows", tell the user that [decision-questionnaire](../decision-questionnaire/SKILL.md) turns the open questions into a document X can answer asynchronously. It is user-invoked, so the user starts it.
- When the subject is a loop the user wants automated ("this keeps happening every week"), use [bounded-iteration](../bounded-iteration/SKILL.md) to specify the loop.
- When the decisions are settled and the work is bigger than one session, the next step is [behavior-specification](../behavior-specification/SKILL.md), which the user starts.
- Use this round format whenever the user asks to be questioned on a plan, or a design still has open decisions.

## Try it

A reading-list app should support offline edits, but conflict handling is undecided.

**Expected result.** A decision list that separates agreed behavior, unresolved conflicts and assumptions taken on a recommendation, with each settled term recorded.

Round one asks the frontier together: **Q1** what a reader should see when two devices edit the same title offline (recommended: keep the later edit and show the earlier one in the item's history), and **Q2** whether deleting an item on one device while it is edited on another keeps or removes it (recommended: keep it and flag it). Whether the app syncs at all while offline is a fact: check the sync code instead of asking. A question about how history is displayed depends on Q1, so it waits for round two. Once an answer is recorded beside its example, a later implementation can be checked against it.

**Limit.** An unanswered question stays open when the choice belongs to the user. A recommendation the user never saw is not a decision.
