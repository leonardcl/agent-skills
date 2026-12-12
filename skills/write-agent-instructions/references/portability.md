# Portability: one skill for several agent harnesses

A skill read by more than one harness (Claude Code and Codex, for example) is written for neither. Keep one glossary file that maps the neutral wording below to each harness's real tools; it is the only file allowed to name them.

## Wording

- Use neutral verbs only: read, search, run, edit, dispatch a worker, wait for the worker, keep a checklist, ask in plain text with a recommended default.
- Never name a harness tool, a task or todo primitive, a subagent parameter or a model slug. Say "a worker" and "the strongest available model".
- Write dependencies as `invoke the <name> skill (read ../<name>/SKILL.md)`. User-invoked skills are labels for the human: "run /name or $name".
- End every fan-out step with an inline degrade line: "No workers available: do the passes yourself, one after another, and say so in the verdict." Some harnesses or configurations have no subagents.
- A second opinion from the other harness is opt-in: it sends the diff to another vendor and is billed, so ask first. From Claude Code, call the Codex CLI non-interactively (`codex exec`); from Codex, call `claude -p "<prompt>"`. Without it, do the second pass yourself with a different framing.
- Decide once when a skill asks the user. A good default: "state the assumption and proceed", except before an irreversible or billed action (a force-push, a deploy to a live host, data deletion, a message to someone outside the session, energising mains power or moving a motor, a paid API call).
- No em dashes, no emoji, sentence-case headings.

## Paths and I/O

- No home-directory paths; use only paths relative to the repository or to the skill (`references/<file>`, `.scratch/<feature>/`).
- Transcripts and session logs are never proof of work: grade from files and diffs. Their one use is as a last resort for finding out what happened in a lost session.
- Output goes to repository-relative paths the user can open; scratch goes under a gitignored folder such as `.scratch/`.
- Keep hook output to plain text on stdout, the form every harness that injects hook output as context can read.

## Scripts

- POSIX sh, bash 3.2 (the macOS default) or Python 3 standard library. No bun, node, jq or shellcheck dependency.
- Set the executable bit, and invoke by relative path from the repository root.

## Before committing

Keep the forbidden-token list (harness tool names, model slugs, home-directory paths, em dashes) in one lint script, and run it plus your symlink refresh before every commit that touches the skill tree. Write commit messages in one convention, such as Conventional Commits.
