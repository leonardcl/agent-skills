# Worker briefs

Your brief is your only product. A vague brief fails quietly, because a worker cannot ask you a question. Every field you cannot fill is a unit you have not scoped yet.

## Rules

- Line one of every brief tells the worker to read the one skill it needs, by its SKILL.md path. Never this routing skill; keep worker context cheap.
- CONTEXT holds file pointers, not inlined text. Paste an upstream report in full only when the worker depends on it, because workers cannot see their siblings.
- Default N = 1. Another vendor's model as a second worker is opt-in: it sends the diff to a second vendor and is billed, so ask first. N = 3 is opt-in for a one-way door.
- No workers available: do the passes yourself, one after another, and say so in the verdict.
- You own every worker's diff. Read the diff, not the summary, and write your own report.
- Check a BLOCKED in the worker's own transcript (its token count, the hook or tool output) before you restart it, change the next brief or explain it to the user.
- Progress is side effects: commits, files written, test output. A worker past its timebox with no side effect is stuck. Stand it down and dispatch a fresh one with consolidated scope, never a chain of resumes.
- Workers write in place under the paths SCOPE allows; give two writers disjoint paths. A separate worktree is for the main agent to choose, not something a worker creates for itself.
- Steer a worker that runs inside a scripted workflow through a clearly named file in its work folder (`READ-FIRST-<topic>.md`), not a message to its id. On some hosts a message to such an agent resumes a second copy from its transcript, and both copies then edit the same files. A copy that answers "resuming" is told to stop before it edits anything.
- Size the brief to the unit. A one-command unit gets the template collapsed to a paragraph that still names the goal, the scope, the verify command and the report shape.

## Template

```
GOAL         one sentence, the outcome, executable by a stranger with no chat access
SCOPE        paths this unit may write; paths it may not
CONTEXT      pointers to files, tickets and prior reports; upstream reports pasted in full
             only when this unit depends on them
ACCEPTANCE   checkable criteria, one per line
VERIFY       exact commands, plus known gotchas
TIMEBOX      rough cap on runtime; on expiry, return partial findings and stop
FORBIDDEN    no rebase, no force-push, no git stash or checkout ., no fixes outside scope,
             no pkill -f or killall (stop only the PIDs this unit started: a name
             pattern also stops other agents' test servers), plus unit-specific bans
REPORT       PASS / ISSUES / BLOCKED, what you actually ran, evidence, deviations,
             suggested follow-ups; deliver it once (if it is sent as a message,
             the final reply is one line saying so)
```

## Report contract

- `PASS`: every acceptance line met, with the command output or artifact that shows it.
- `ISSUES`: work done but something is wrong or unmet; one line per issue with evidence.
- `BLOCKED`: could not proceed; what blocked it, the last evidence, the options.

When independently finished tickets meet, run one user path they share on the combined revision and check it against the specification before you call the work done. Each ticket still lands under the project's own branch and review rules; this check needs no extra branch or worktree of its own.

Do not paste raw worker output into your own report. Keep a compact result table, one-line evidenced issues, and explicit gaps or dropouts. If a worker drops out, proceed with N - 1 and note it.

## Example

```
Read skills/change-impact/SKILL.md.
GOAL         List every caller of parse_date and say which ones pass user input.
SCOPE        Read only. Write nothing.
CONTEXT      The parser lives in the dates module; the bug report is in issues/04-dates.md.
ACCEPTANCE   - every caller listed with file and function
             - each marked user input, internal or unknown, with the line that shows it
VERIFY       grep -rn "parse_date(" src/ and compare the count with your list
TIMEBOX      10 minutes
FORBIDDEN    no edits, no test runs that write fixtures
REPORT       PASS / ISSUES / BLOCKED with the caller table and the grep count
```
