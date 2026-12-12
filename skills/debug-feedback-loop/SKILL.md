---
name: debug-feedback-loop
description: "Diagnose anything broken, failing, flaky, hanging, leaking or slow, in software or on hardware, by building a loop that goes red on the bug before any theory. Triggers: debug this, still broken, cannot reproduce, sometimes fails, why is it slow, profile it, tune this metric. Not for adding a feature test-first (behavior-first-tests)."
---

# Debug feedback loop

A discipline for hard bugs: first a pass/fail loop that goes red on this bug, then hypotheses, then the fix. Skip a phase only when you can say why. Diagnose on the machine that shows the bug; another copy of the code, configuration or firmware may differ. On a remote or live machine stay read-only (logs, probes, captures) unless the fix on that machine is the task.

## Redact

You will show commands, outputs and captured artifacts. Redact every secret first: write `<REDACTED>` in its place. Build loops against environment variables so the credential stays in the environment, not in what you show. Captured artifacts carry auth headers; quote only the lines that carry the signal. If the redacted output is not enough to diagnose, say so.

## Rules of evidence

- Every shipped line traces to runtime evidence. A belt-and-braces change that "might help" is a hypothesis, not a fix; it does not ship.
- When evidence refutes a hypothesis, revert what it motivated. Ship the smallest change the evidence justifies, nothing more.
- Unit tests show branch behavior, not bug absence. The proof is the phase 1 loop rerun on the original scenario.
- "Inconclusive", or a run on the wrong surface, is not a pass; flag it. A green result from a substitute environment is inconclusive.

## Phase 1: build a feedback loop

This is the skill; everything else is mechanical. A tight pass/fail signal that goes red on this bug lets bisection, hypothesis testing and instrumentation consume it. Without one, no amount of reading code helps. Spend disproportionate effort here, be creative and refuse to give up.

Reproduce it yourself on the real surface, starting at the entry point where the failure was reported. Hand the reproduction to the user only when the surface is out of reach (a physical device you cannot drive), and say so; drive it as far as it goes first. If it will not reproduce directly, force it: synthesize the trigger, tighten the conditions, instrument until it fires.

### Ways to build one, roughly in this order

1. A failing test at whatever seam reaches the bug: unit, integration or end to end.
2. A curl or HTTP script against a running development server.
3. A command-line run with a fixture input, diffing stdout against a known-good snapshot.
4. A headless browser script (Playwright, Puppeteer) that drives the interface and asserts on the DOM, the console or the network.
5. Replay of a captured trace. Save a real request, payload or event log to disk and replay it through the code path in isolation.
6. Replay of a device log or a recorded robot message bag: capture it once, then replay it through the parser or node offline.
7. A scripted power cycle or GPIO toggle with a readiness probe, so a boot bug is driven by a script and read by a multimeter, a logic analyzer or the serial line. Never script a channel that switches mains power or drives a motor: a relay can fail closed, so those toggles wait for a person every time.
8. A throwaway harness: a minimal subset of the system (one service, mocked dependencies) that exercises the bug path with one function call.
9. A property or fuzz loop. If the bug is "sometimes wrong output", run 1000 random inputs and look for the failure mode.
10. A bisection harness. If the bug appeared between two known states (commit, dataset, version), automate "build at state X, check, repeat" so `git bisect run` can drive it.
11. A differential loop: run the same input through the old and new version, or through two configurations, and diff the outputs.
12. A human-in-the-loop script, as a last resort. If a person must click, drive them with [the prompt script](scripts/hitl-loop.template.sh) so the loop stays structured and their answers come back as `KEY=VALUE` lines you can parse.

### Tighten the loop

Treat the loop as a product. Make it faster (cache setup, skip unrelated start-up, narrow the scope), sharper (assert on the specific symptom, not "did not crash"; choose an assertion that turns red even when the program exits successfully) and more deterministic (pin the clock, seed random numbers, isolate the file system, freeze the network). A 30-second flaky loop is barely better than none; a 2-second deterministic one is a superpower.

### Bugs that come and go

The goal is a higher reproduction rate, not a clean reproduction. Loop the trigger 100 times, run copies in parallel, add stress, narrow timing windows, inject sleeps. Record the result of every attempt with the same input and conditions. Save the event order or the seed from a failing run and replay it. A 50 percent failure rate is debuggable; 1 percent is not. Keep raising the rate until it is.

### When you cannot build a loop

Stop and say so. List what you tried. Name what would unblock you: access to the environment that reproduces it, a redacted captured artifact (a HAR file, a log dump, a core dump, a screen recording with timestamps) or temporary production instrumentation. If only another environment fails, name the smallest observation needed there. Do not move on to hypotheses without a loop.

### Completion criterion: a loop that goes red

Phase 1 is done when you can name one command (a script path, a test invocation, a curl line) that you have already run at least once, with its invocation and redacted output shown, and that is:

- [ ] Red-capable: it drives the real bug path and asserts the user's exact symptom, so it goes red on this bug and green once fixed. "Runs without erroring" does not count.
- [ ] Deterministic: the same verdict every run, or for a flaky bug a pinned, high reproduction rate.
- [ ] Fast: seconds, not minutes.
- [ ] Agent-runnable: it runs unattended, or involves a person only through the prompt script.

If you catch yourself reading code to build a theory before this command exists, stop. Jumping to a hypothesis is the exact failure this skill prevents. No red-capable command, no phase 2.

## Phase 2: reproduce and minimize

Run the loop and watch it go red. Confirm that it produces the failure the user described, not a nearby one (wrong bug, wrong fix), that it reproduces across runs or at a high enough rate, and that you captured the exact symptom (error text, wrong output, timing) for later phases to check against. Keep a similar passing case as a control.

Shrink the reproduction to the smallest scenario that still goes red. Cut inputs, callers, configuration, data and steps one at a time, rerunning after each cut. Done when every remaining element is load-bearing: removing any one turns the loop green. A minimal reproduction shrinks the hypothesis space and becomes the regression test.

## Phase 3: hypothesize

Write 3 to 5 ranked hypotheses before testing any; a single hypothesis anchors on the first plausible idea. Each must be falsifiable: "If X is the cause, changing Y makes the bug disappear and changing Z makes it worse." No prediction, no hypothesis; sharpen it or discard it. Done when the ranked list is written down and you start on the top one.

Trace where the observed value first goes wrong, and test that boundary before touching anything downstream. If every record reaches a later stage intact, the stages before it are not the cause.

Attack the premise. When two fixes that share an assumption fail the same check, the assumption is the bug: write it down and run the observation that would falsify it before a third fix depends on it.

A bug that appears on restart is stale state before it is code: configuration files, caches, lock files, serialized state. If clearing a state file restores behavior, the fix is to validate that state. A workaround that needs a paragraph-long comment means the code is wrong; fix the code, not the comment. Look for the pattern, not only the instance: search for the same shape elsewhere.

## Phase 4: instrument

Each probe maps to one prediction from phase 3. Change one variable per run. Prefer a debugger or REPL (one breakpoint beats ten log lines), then targeted logs at the boundaries that tell the hypotheses apart. Never log everything and search afterwards. Tag every temporary log with a unique prefix such as `[DEBUG-a4f2]` so cleanup is one search. For slowness, logs are usually the wrong tool; see [Slow is a bug](#slow-is-a-bug).

## Phase 5: fix and regression test

Write the regression test before the fix, but only at a correct seam: one where the test exercises the real bug pattern as it occurs at the call site. A seam that is too shallow (a single-caller test when the bug needs several callers, a unit test that cannot replicate the triggering chain) gives false confidence. If no correct seam exists, that is itself a finding: note it, because the architecture is preventing the bug from being locked down.

With a seam: turn the minimized reproduction into a failing test there, watch it fail, apply the fix, watch it pass, then rerun the phase 1 loop on the original, unminimized scenario and on the control. For the failing-test-first cadence follow [behavior-first-tests](../behavior-first-tests/SKILL.md). If the fix touches a signature other files call, run [change-impact](../change-impact/SKILL.md) before editing. When a test exists, commit the failing reproduction before the fix so history shows it red. Done when the test is red before the fix and green after, and the original loop is green.

## Phase 6: clean up

- [ ] The original reproduction no longer reproduces (rerun the phase 1 loop).
- [ ] The regression test passes, or the absence of a seam is documented.
- [ ] All `[DEBUG-...]` instrumentation is removed (search for the prefix).
- [ ] Throwaway harnesses are deleted or moved to a clearly marked debug location.
- [ ] The winning hypothesis is named in the commit message, so the next person to debug this learns from it.

Reply with what was broken, the root cause (the first bad transition), the fix and how you verified it. Quote the decisive failing and passing output, trimmed to the assertion and the counts, and name any case you could not reproduce.

## Slow is a bug

Own the measurement: never read source instead of measuring, and never claim a ceiling without running it. For slowness, a metric to tune against a target, or a performance regression, follow [the performance guide](references/performance.md): the baseline trace by platform, eight strategy families, the one-change-per-measurement loop, and the checks a number passes before you report it or pick an option from it.

## Diagnosis only

When the deliverable is a cited diagnosis rather than a fix (a profile, heap snapshot, hang report or trace to explain), follow [diagnosis from a capture](references/diagnosis-only.md), then return to the phases above for the fix.

## Try it

A list loses its last item after sorting three records with equal labels.

**Expected result.** Three distinct IDs survive the sort. A non-tied control preserves its previous order.

Build the loop first: a script that sorts three records with distinct IDs and equal labels and asserts that all three IDs come out. A set of labels cannot show that the sorting path dropped a record. Compare the IDs after reading, after sorting and after emitting. If all three reach the emitter, changing the comparator cannot recover the missing record; if one disappears earlier, test that boundary before touching the emitter. Remove the probes, keep the three-record case as the regression test and rerun the original command and the control.

**Limit.** Intermittent failures need a recorded frequency or trace before a fix can be credited.
