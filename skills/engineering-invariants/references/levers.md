# Lessons and levers

Part of [engineering invariants](../SKILL.md). Each section ends with the test that tells you whether you applied it.

## Encode lessons in structure

Applies when you catch yourself writing the same instruction a second time, or notice a correction that recurs from a user, a test or a reviewer.

Encode recurring fixes in mechanisms (tools, code, metadata, automation) instead of written instructions. Text needs the reader to notice, remember and comply; a lint rule, a metadata flag, a runtime check or a script enforces the rule without anyone's cooperation.

When you catch yourself writing the same instruction a second time:

1. Ask whether it can be a lint rule, a metadata flag, a runtime check or a script.
2. If yes, encode it and delete the instruction.
3. If no, because it needs judgement, make the instruction more prominent and add an example of the failure it prevents.

Pick the strongest mechanism the situation allows, in this order: a state that cannot compile, then a lint rule or banned API that fails CI, then a canonical helper, then a runtime check. People and agents copy whatever the surrounding code already does, so a weaker guard becomes the next template. If the fix is structural, use only the structural fix; the instruction was the symptom.

Prove each new check on the real mistake: keep a sanitized fixture from the commit, review comment or incident it came from, plus a similar case that must pass, and show the check rejecting the first for the intended reason and passing the second before you delete the prose rule. Name where it runs (a hook, a pre-commit step, continuous integration). A lint error names the file, type or function to use instead. When the pattern is already common, fail only when a change adds more. An exception sits on the offending line with its reason, an expiry date and who approved it.

Route every correction to the right layer:

- One-off: a note where the next reader looks, whichever tool or assistant they use. A project fact goes in the project's README or status file; knowledge worth keeping goes in your notes. One assistant's private memory reaches only that assistant.
- Recurring fix: an edit to the skill or instruction file that should have prevented it, or a lint rule.
- Systemic issue: a new rule in your engineering principles, written like the sections here.

Close the loop: apply the fix now, or leave a concrete to-do. The failure modes are acknowledging without recording ("I'll keep that in mind" does not persist), recording without routing (a note about a lint rule that should exist is wasted until the lint rule is written), and fixing one instance while the recurring pattern stands.

The test: the correction now lives in a file, a rule or a check that the next person or agent meets without being told.

## Build the lever

Applies to non-trivial work of any kind (edits, migrations, analyses, checks) when a tool would make the work checkable, not only when the work is bulky.

Build the tool that does the work or proves it (a codemod, a script, a generator, a rerunnable check, or a recipe file every worker follows) instead of working by hand. Two payoffs: the tool does the work the same way every time and reruns for free, and the tool is one artifact a reviewer can read and rerun. Hand-done changes can only be checked again by doing them again. A deterministic script turns "trust me" into "run this".

- Do the first unit by hand to learn the recipe, then build the tool. Prove it by rerunning it on that unit and diffing the result against your hand-done version. Make the lever safe to rerun.
- A codemod or script for edits, a generator for repetitive files, a load-into-SQLite query for analysis, a rerunnable check for verification.
- A deterministic lever beats fanning out. If the tool can process every unit in one pass, run it yourself; do not send helper agents to hand-apply what a script can do.
- When you do fan work out, write the lever as a file every worker reads: the recipe, the verification contract and the do-not-touch fences in one artifact, kept outside the workers' write scope so they cannot quietly edit the contract. With no helper agents available, run the units yourself one after another and say so in the verdict.
- Skip the lever only when the task is trivial: a couple of obvious edits you can see at a glance. The bar is triviality, not repetition. A one-off still earns a lever when the lever is what makes the work checkable.
- Build the smallest script that does or proves the job, never a framework. Commit it when the work outlives the session.

For a live application, the lever is a project-local check of the real user path: a read-only health check, the path itself, evidence that survives cleanup, and cleanup by process ID. See [verify-user-path](../../verify-user-path/SKILL.md).

The test: applying this rule produces a file. If you cited it and there is no codemod, script, generator or worker recipe in the diff, you did not apply it.
