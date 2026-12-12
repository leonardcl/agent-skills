---
name: project-handoff
description: "Carry working context across a session, tool or machine boundary, or rebuild it later. Triggers: handoff, pause here, switching between Claude Code and Codex, context nearly full, pick up where we left off, catch me up on X, where did I leave Y, what did I get done this week. Not for lessons from a finished session (project-retrospective)."
---

# Project handoff

One Markdown file at a fixed path in the repository carries working context between sessions, between tools (Claude Code and Codex) and between machines or people. Three modes: write, resume, catch me up. Pick by the trigger. When the user says "keep going" or "don't stop", do not write a handoff; keep working.

Location: `.handoffs/<yyyy-mm-dd>-<slug>.md` at the repository root, plus `.handoffs/latest.md`, which every write overwrites. Create the directory on first write and keep it out of version control unless the project says otherwise. Never use the OS temp directory, which does not survive a reboot. When the project runs a planning tool with its own pause and resume commands, those own the pause; a planning folder left from an earlier run is a record to read, not a workflow to follow.

## Write mode

Triggers: handoff, pause, switching tools, context nearly full. Also when the user names what the next session is for; tailor the note to that.

1. Stop at a safe boundary. Finish the current atomic step or back it out; never stop mid-edit in a known-broken state. Start nothing new, and stop any workers you dispatched. Done when no edit is half applied and no worker is running.
2. Take no irreversible action to pause: no push, no pull request, no deploy, unless one was already out. Done when the pause itself changed nothing outside the working tree.
3. If the tree holds verified work, make one `chore(wip): <what>` commit. Add the touched files by path; in a shared or permanently dirty tree never run `git add -A`, `git stash` or a bulk checkout. If the build is broken, say so in one line of the commit body. Done when `git log -1` shows the commit, or the note says why there is none.
4. Check what a checkout at that revision actually contains. A locally passing command that depends on an uncommitted edit, an untracked fixture or a file outside the repository needs a way to recover that exact input: name a patch or artifact and its base revision, or mark the step blocked until the author supplies it. A path that exists only on the first machine does not transfer the work. Done when every input the next steps need is either in the revision or named with its recovery route.
5. Write the note, about 20 lines, in this shape:

   ```md
   # Handoff: <slug>
   Date: <yyyy-mm-dd>  Tool: <Claude Code | Codex | other>  Branch: <branch>  Revision: <short sha>  Project: <top-level dir>

   ## Intent
   <what the user wants and why, one or two lines>
   ## Progress
   <done / in flight, one line each>
   ## Verified state
   <claim>: proved by `<command>` in `<working dir>` (<result>). Unverified claims are labelled unverified.
   ## Next steps
   <numbered; the first concrete enough to run cold>
   ## Key files
   <path: why it matters>
   ## Gotchas
   <what bit you, what not to touch>
   ## Suggested skills
   <bare names, for example debug-feedback-loop, behavior-first-tests>
   ## References
   <spec, ticket, decision record, commit sha, by path or URL>
   ```

   For the verified state, give the last observed command, its working directory, its prerequisites and its result. For the first next step, name the one unresolved question, the command or input that tells its outcomes apart, and what each outcome means. A command you propose but did not run is marked unrun. Reference specs, tickets, plans and commits by path or URL; never paste their content. Redact API keys, passwords, host credentials and personal data. Artifacts the user asked to keep for after the resume (a question list, an acceptance checklist, a procedure) live beside the note and are linked from it, wording and order intact. Done when every section is filled or explicitly empty.
6. Copy the note to `latest.md`, then read `latest.md` back as a reader with no chat history. Done when the next steps and every linked artifact are reachable from that file alone.
7. If the user wants the work continued now, offer to start a new session seeded with the note. A new session is billed; start it only on a yes. Give the new session a short prompt that names the file to read, for example "Read .handoffs/latest.md and continue from it", never the note's contents as a command-line argument: the note holds backticks and `$` a shell may run or expand, process listings show arguments to other users, and a long note can exceed the argument limit. Otherwise report the path; the next session reads the file or uses this skill in resume mode.

Reply: where you stopped, what is on disk versus still only in your head (paths, no diffs), the commit you made and whether the tree is clean, and the first action on resume. This is a pause, not a final report.

## Resume mode

Triggers: pick up where we left off, resume, continue. Also always before telling the user that something was never recorded.

1. Read `.handoffs/latest.md` first. Then the project's own status, continue-here or handoff files when they exist, then the planning tool's state file if one is present, then `git status` and `git log --oneline -20` on the branch the note names.
2. Rebuild the operational state from those: branch, what landed, what is uncommitted, open decisions. Read every artifact the note links. Do not redo completed investigations.
3. A prior self-report is not proof. Re-run the command the note cites under "Verified state" before building on the claim. A claim about a human ruling ("the user approved X") is an agent's summary, not the ruling; quote the original if it matters and label the rest as interpretation. A go recorded in a note (to deploy, push, merge or send) is history, not consent: ask again in this session before acting on it.
4. Compare the note's revision and required files with the checkout in front of you. If they disagree (a file changed since the note, a commit missing, a fixture absent), report the difference before carrying any test result forward; do not silently treat the note as current.
5. No note and no status file: use `git log` and `git diff` against the base branch. Transcripts are a last resort for finding what happened: only this project's, never another project's, and never proof of work. Their locations are in the [harness glossary](../task-routing/references/harness.md).
6. Name the resume point, then route the remaining work: use [task-routing](../task-routing/SKILL.md) when the next step needs a playbook, otherwise continue directly.

Reply: where the prior session stopped, what you inherited versus redid (ideally nothing redone), the resume point, and the first action you are taking.

## Catch me up mode

Triggers: catch me up on X, where did I leave Y, what have I been working on, what did I get done this week.

Lock the scope first and state it back: the window ("recent" means the last 7 days unless the user says otherwise; never quietly turn "all" into "recent"), the topic if one is named, and this workspace only. If the user already gave a full state capsule (paths, branch, the change), use it and skip the sweep. A request about the current chat also skips the seven-day sweep: report from this session's messages and results, and list each decision still waiting on the user, even one raised before their last message, once with its recommendation instead of asking it again.

Sweep before you conclude. In order: `.handoffs/`, the agent's memory files when the host exposes them, the project's status, continue-here and handoff files and its docs, the planning tool's folder if present, the user's notes or notebook if they keep one, then `git log --since=<window> --author=<git user email>`. A search that skipped one of these is not exhausted, so do not say "never recorded" until it is. Verify every branch, pull request and commit the sweep surfaces with `git` (and the forge's CLI when a remote exists) before you cite it.

Output, in this order; deeper detail goes below or gets cut:

- **Capsule.** At most 5 bullets: what this work is and where it stands overall.
- **Threads.** One line each, prefixed with exactly one status tag: `[merged #N]`, `[open PR #N]`, `[in flight <branch>]`, `[verified, uncommitted]`, `[reverted #N]` or `[planned, not started]`. A thread with no tag is not done yet, so tag it.
- **Problems.** At most 5, the recurring ones: symptoms that keep coming back and any fix that shipped and was reverted, so the next attempt starts where the last one failed.
- **Next move.** The single most useful next action, concrete.

An adjacent feature stays out unless it blocks this one. When the capsule and threads outgrow a screen, cut detail before you cut threads. Cite each finding by its source: path, commit sha, pull request number, note file name.

No topic given ("what did I get done this week"): resolve the window to real dates, read the commits authored by the current git user in that range, exclude merge commits and uncommitted changes, group by top-level project directory, describe each change by what it does and never infer intent, omit cosmetic-only commits, and print the date range used. One short paragraph plus 2 to 5 bullets for major changes only.

## Try it

A parser fix passes locally but the empty-input case is still untested, and the session must pause.

**Expected result.** A new reader can locate the change and run the empty-input check without reading the chat.

A passing parser test and an untried empty string are different evidence. Under "Verified state", the note records the parser test command, its working directory and its result. The first next step gives the exact empty input, the command that feeds it to the parser, the expected exit status, and what a crash versus an empty result would each mean. If the fix lives only in an uncommitted edit, the note names the `chore(wip)` commit that holds it.

**Limit.** Do not include credentials or private transcripts in a shared handoff. A handoff records what was observed; it cannot vouch for anything it did not run.
