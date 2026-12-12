# Harness glossary

Skills written for more than one host use neutral verbs. This file maps them to what Claude Code and Codex actually have. Trust the tool list in front of you over any row here; hosts change between versions.

| Neutral verb | Claude Code | Codex |
| --- | --- | --- |
| Read, search, run, edit | The native file, search and shell tools | The same jobs through `shell` and `apply_patch` |
| Invoke a skill | The Skill tool, or the user types `/name` | Read the skill's SKILL.md, or the user types `$name` |
| Dispatch a worker | The Agent tool (a background subagent) | `spawn_agent` when multi-agent is enabled. The follow-up and close tools differ between versions: use the ones in your tool list. Start it from a clean brief, not a fork of your turns. |
| Wait for the worker | The background result arrives on your next turn | `wait_agent` in bounded stretches of 5 to 10 minutes, never short polls |
| Keep a checklist | The task or todo tool when present, else `todo.md` in the work directory | `update_plan` |
| Ask the user | Plain text with a recommended default | Plain text with a recommended default |
| New session, compact | `/clear`, `/compact` | `/new`, `/compact` |
| Second opinion from the other tool (opt-in, billed, sends the diff to the other vendor; ask first) | `codex exec "<prompt>"` | `claude -p "<prompt>"` |
| Instruction file | `CLAUDE.md` | `AGENTS.md` |
| Recurring mechanism | `/loop`, `/schedule` | In-session iteration, or cron |
| Hooks | `.claude/settings.json` (project) and `~/.claude/settings.json` (user) | `~/.codex/hooks.json`, trusted through `/hooks`. The trust covers the exact entry, so an edited entry must be trusted again; a tool update that rewrites the file needs the same re-check. |
| Model names | Never a model slug in a skill | Never copy a model name from a skill into a spawn; check the current allowlist |
| Transcripts (a last resort for finding what happened, never proof of work) | `~/.claude/projects/<working directory with / as ->/*.jsonl` (or under `$CLAUDE_CONFIG_DIR`) | `~/.codex/sessions/YYYY/MM/DD/*.jsonl` |

## Notes

- No workers on the host: do the passes yourself, one after another, and say so in the verdict.
- Neither tool reachable for a second opinion: write "diversity reduced" in the verdict and run the pass yourself with a different framing.
- Claude Code runs hook commands with the working directory set to the project root. Codex runs them with the working directory of the session, so a global Codex hook must check `$PWD` (for example, that a file only your project has exists) before it prints anything.
- Another host that reads the same skill tree maps each row to its own tool list the same way.
