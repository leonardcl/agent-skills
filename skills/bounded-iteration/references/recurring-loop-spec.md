# Spec a recurring loop

Use when the user describes a chore that repeats: every morning, every new issue, every week. The goal is a written specification an implementer could build without asking a single question, then the loop wired up with the user's confirmation.

## Interview

Run the interview in rounds, one question at a time with a recommended answer, as in [decision-interview](../../decision-interview/SKILL.md). Aim it at four words. When the user's world is unknown, ask about their tools, channels and terms first, and propose loops they have not named: a working life is loops inside loops, and the predictable ones are the ones worth delegating.

- **Trigger.** What fires each run: an event (a new email, a new issue, a branch advancing) or a schedule. An event beats a schedule when one exists.
- **Checkpoint.** The point where a person verifies or decides. Some loops have none and run alone; some use no AI at all.
- **Push the checkpoint right.** Do as much of the work as possible before involving the person, so they are asked once, late, with everything prepared.
- **Brief.** What a checkpoint presents: a decision-ready summary (what was produced, why, and a link to the asset), never the raw output.

Mandate nothing structural. A loop needs a checkpoint, a schedule or an AI only when the interview shows it does. Done when an implementer could build the loop without asking a question; keep interviewing until then.

## Write the specification

Write it to a committed workflows folder in the project, for example `workflows/<slug>.md`, creating the folder on first use. Use these sections:

1. Trigger
2. Steps
3. Checkpoint and brief
4. Definition of done
5. Out of scope

Done when every section is filled and the definition of done is checkable.

## Wire it

A scheduled or background run is an unattended session that outlives this conversation and may be billed. Show the exact loop, schedule or cron line and get a plain-text yes before creating it. Then hand the specification to whichever mechanism the host offers: an in-session recurring prompt for an interval, a scheduled cloud task for a calendar time, or a cron line that starts the agent. Say which one you used. Done when the user has confirmed and the mechanism is created, or when they have declined and the specification stands alone.
