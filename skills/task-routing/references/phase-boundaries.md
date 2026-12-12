# Phase boundaries

A **phase** is a chunk of work inside a session: the interview, the implementation, the QA. The definition is fuzzy on purpose: a phase ends when you think "ok, we're done with that".

The **phase boundary** is the gap between two phases, and it is the only place this decision belongs. Mid-phase there is no decision to make: continue, or split the work that is left into workers. Compacting mid-phase makes the agent lose the thread.

## The five options

| Option | What it does |
| --- | --- |
| **Continue** | Stay in the session. No context switch at all. |
| **Clear** | Empty the context window and start from nothing (`/clear` in Claude Code, `/new` in Codex). |
| **Handoff** | Write a portable Markdown file with [project-handoff](../../project-handoff/SKILL.md) and seed a session anywhere with it. |
| **Worker** | Send the task to its own context window and get a report back. |
| **Compact** | Compress this context and seed a fresh session with the summary (`/compact` on both). |

## The tree

Work top to bottom at the boundary. The first **yes** wins.

**1. Can you continue in this session?** Two things make the answer yes: the next phase needs this phase as a **primary source**, or you have enough sharp context left (roughly 150k tokens) for the next phase to fit. Interview to implementation is the standard yes: the implementation wants the reasoning verbatim, not a summary of it. Continue costs nothing and loses nothing, so rule it out before anything else.

**2. Is the context irrelevant to what comes next?** Is everything in this session (the exploration, the decisions, the dead ends) disposable? If so, **clear**. It is the cheapest move on the board: it takes no time and hands back the whole window. Clearing is not terminal either; the old session stays resumable.

The cost of getting this wrong is one-way. Clear a relevant context and you lose the **why** behind what you built, and no amount of reading the diff back returns it.

**3. Do you need to hand off?** A handoff is narrow. You need it only when you are:

- swapping to a **different tool** (Claude Code to Codex, or back),
- moving to a **new directory** or repository,
- sending the work to a **colleague**,
- or forking a side task you found **mid-phase** without derailing what you are doing.

That list is the whole clause. What a handoff buys is **portability**: a file that travels. If nothing is travelling, you do not need it.

**4. Can the task be done away from the keyboard?** Is it scoped tightly enough to run with nobody steering? Then send it to a **worker** and leave this session untouched. Automated review is the standard case: the worker reads the diff and reports, and you are not needed while it does.

**5. Otherwise, compact.** Relevant context, same tool, same directory, and you need to stay in the loop: this is where the tree lands, and it lands here often. Pass an instruction with it (`/compact we're going to QA this area`) so the summary keeps what the next phase needs.

Compact is the **default, not the first reach**. It sits at the bottom because the four questions above it are all cheaper or more precise. The failure when people start here is a fresh session that is confidently wrong about a decision the summary flattened.

## Primary and secondary sources

Every move except **Continue** turns a **primary source** into a **secondary source**: the session as it happened, replaced by a summary of it. The trade always has the same shape:

| Source | Information | Noise | Room to move |
| --- | --- | --- | --- |
| Primary (continue) | Full | Lots | Little |
| Secondary (compact, handoff) | Lossy | Less | Lots |

This is why question 1 comes first. You only pay the lossiness when staying costs more than it saves.

## These are judgement calls

The questions are not objective: each has taste in it, and the same boundary can go two ways on two days. The value is in asking them **in order**, at the boundary rather than in the middle of the work.

## Host differences

- Clear is `/clear` in Claude Code and `/new` in Codex. Compact is `/compact` on both.
- Handoff is the same skill on both.
- The worker option exists only where workers exist (multi-agent enabled). Otherwise do the task inline after the boundary decision.
