---
name: evidence-pack
description: "Prove a fix or change works before saying done or opening a PR: the failure captured before the fix, the success after, every check marked passed, failed or untested, in one folder. Triggers: how do I prove it works, show proof, before and after, record the test, PR screenshots, did you really test it. Not for a repeatable test (verify-user-path)."
---

# Evidence pack

A claim that a change works ships with a folder another person can check without rerunning anything.

## Steps

1. **Before.** Write down the revision under test (`git rev-parse --short HEAD` and the branch, or the deployed URL). Capture the broken behaviour before touching the code: the failing output, a screenshot, a measured number. A new feature records its starting state instead. Done when the before file exists.
2. **Pick the evidence by the kind of change.**

   | Change | Evidence |
   |---|---|
   | UI flow | numbered screenshots, or a screen recording of you driving the flow live |
   | CLI or API | the command and its output, before and after |
   | Speed or size | the same measurement before and after, with the command that took it |
   | Rendering, canvas, 3D | rendered frames you looked at, plus a pixel diff where a value matters |
   | Agent behaviour | the transcript lines with the tool call and its result |
   | Docs only | the changed instructions read through, every command and link in them run |

3. **Prove it is your build.** Before trusting a page or a port, confirm the process answering it is the one this task started: `lsof -nP -iTCP:<port> -sTCP:LISTEN` (on Linux `ss -ltnp`), then compare the PID. Other agents on the same machine run servers too, and worktrees do not separate ports or databases. Done when the PID matches.
4. **Log every check** in `assertions.md`, one line each: `NN | what should happen | passed, failed or untested | file`. Name captures in the same order: `01-before-save-fails.png`, `02-after-save-works.png`. Look at the capture before writing passed. A check you could not run is `untested` with the reason, never left out. For a video, pull a frame at each check's time (`ffmpeg -ss <t> -i run.mp4 -frames:v 1 NN.png`) and look at it.
5. **Hand over.** Put `report.md` on top: revision, environment, one line per check with its result, and the caveats (what was not covered). Done when every line in `assertions.md` has a result and a file that exists.

## Rules

- The folder stays out of git: `.artifacts/<task>/` with `.artifacts/` gitignored, outside the repo, or wherever the task says deliverables go. Never upload it to a public file host; attach it only where the task says.
- Nothing private on screen or in output: passwords, tokens, customer or guest data, payment details. A check that needs them is `untested`, with the reason.
- Evidence sits beside the project's tests and build, never instead of them.
- A failed check stops the hand-over: fix it, capture again, and keep the old failure next to the new success.
- Recording tools: whatever browser or computer-use tool you have; on a Mac without one, `screencapture -v <file>.mov` (needs Screen Recording permission); headless, Playwright's `recordVideo` context option.

## Worked example

A fix changes a CSV export's dates from `03/04/2025` to `2025-03-04`. Before the fix, export three test rows (an ordinary date, a leap day and a blank date) and keep the raw file as `01-before-export.csv`. After the fix, export the same rows as `02-after-export.csv`. `assertions.md` then reads `01 | dates use YYYY-MM-DD | failed | 01-before-export.csv` and `02 | dates use YYYY-MM-DD, blank stays blank | passed | 02-after-export.csv`.

**Expected result.** Every line in `assertions.md` has a result and points to a file in the folder, and `report.md` names the revision each export came from.

**Limit.** The pack proves only the cases it shows. Cases not tried, such as dates near a time-zone change, are listed under the report's caveats.
