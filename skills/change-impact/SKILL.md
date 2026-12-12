---
name: change-impact
description: "Before shipping a change or calling it safe: find what it breaks beyond the diff and prove, by running real code, the one fact it is safe because of. Triggers: what could this break, is this safe, impact of this change, touching wiring or deploy scripts, a brief claiming how existing code works. Not for reviewing against a spec (review-a-change)."
---

# Change impact

Find what a change breaks somewhere else, before it ships. Use it for "what could this break" or for a small diff you do not trust yet. Run it before design too, not only before shipping, when a brief asserts something about existing code ("make endpoint X public", "X already handles Y"): the assertion is a hypothesis, and the census of its consumers decides the design.

Listing the callers is not the job; a search does that in a second. The job is the breakage a search will not show you.

## The evidence ladder

A writeup that sounds right reads the same whether or not it is true, so the deliverable is proof of the one or two facts the change depends on, not the writeup. Take each fact the change's safety depends on as far up this ladder as is cheap, and say which rung it stopped at.

1. You said so. Worthless on its own.
2. You pointed at the line: a real `file:line`, or the library's own source.
3. You showed the bad case cannot happen: you walked the failure step by step and it does not get through.
4. You ran it: a script or test that calls the real code and fails loudly if you are wrong.
5. You reproduced it in the running application, on the real host or the real board.

Say so for any safety fact you cannot get to rung 4, and do not write it up as settled. Rung 4 is usually one small script that imports the same library the application ships and calls the exact function you are worried about. Keep that script next to the work so a reviewer reruns it instead of trusting your word.

## Steps

1. **Read the change.** Read the diff, the symbols it adds, changes and deletes, and what it now does differently, including what the diff does not spell out. Read every removed line (`git diff <base> -- <paths> | grep '^-'`) and account for each: a scripted multi-line edit can drop a guard without anyone noticing. Read `git log -p` for the touched paths, and diff against the base the change will actually land on. Done when every removed line has a stated reason.
2. **Trace readers, writers and migration paths.** Include stored values created before the current version. Build a matrix of new, existing and unknown values across each entry point. Done when every cell of the matrix has an expected outcome.
3. **Find the one fact it is safe because of.** Most changes that look risky are safe because of a single fact, such as "this call only drops cache entries that are already dead and does nothing else". Find that fact; if it holds, most risky cases clear at once. Spend your time here, not on a long list of maybes. Done when the fact is written as one sentence.
4. **Look where a search stops.** Read the source of the library you call, and check its pinned version and any local patch. Work out when things run: microtasks, unmount and teardown, start-up order. Follow what a symbol search misses: the JSON an API returns, a database column, a wire format, another language reading the same bytes, a feature flag, code three hops downstream, another process reading the same serial bytes, a robot message topic or type, GPIO polarity, a web server or proxy configuration block, an environment file on a remote machine, a bundle referenced by its content hash, the source file a generator builds from.
5. **Be honest about each risk.** Give it a real chance of happening and a real cost if it does. Keep the risks you confirmed, and list the ones you checked and cleared separately. Cite a real `file:line`. A search that finds nothing is still an answer. Never invent a caller or an API.
6. **Prove the one fact.** Write a script or test that runs the real code, run it, and paste what happened. Exercise the widest affected path in a disposable profile or copy, and record how to restore the previous state. If you cannot prove the fact cheaply, mark it unproven; do not overstate. Done when the proof output is pasted or the fact is marked unproven.
7. **Second pass for a big or wide change.** Do a second pass yourself with a different framing (start from the callers instead of the diff) and keep only what both passes confirm. A review by a model from another vendor sends the diff outside and may be billed: offer it in one line and run it only on a yes.

## Before you say done

- Check the real thing, not a proxy: process liveness directly, not derived state; the actual value, not a file modification time, a cache or a stale page.
- Name the record each fact came from and confirm it is the one the project's rules point at, not a paste or a memory of it.
- Red is a colour, not a measurement. A failing check proves the instrument only when the failure content is the disagreement you predicted. An exception, an empty result and a real mismatch all print red, so quote the failure content (`Extra items in the right set`), never the assertion line (`assert {...} == {...}`).
- When verifying delegated work, inspect the diff and the artifact (file contents, runtime behavior), never the delegate's summary.
- The artifact you ran must be the artifact you built. A synced or mirrored folder can silently serve a stale binary: build outside it, stamp a build ID at build time (a timestamp or nonce, not a runtime version-control lookup) and read it back from the running thing.
- Anything that switches mains power, drives a motor or changes a fail-safe reaches rung 5 only on the bench with the physical guard in place. Until then the fact is unproven, whatever the code says.
- A claim over a range ("every input", "any order", "all roles") states its check level, and a check built to catch a planted flaw runs beside a clean control. See [check levels and clean controls](references/check-levels.md).
- Pixel or layout parity, headless browser results and deploys each have traps of their own. See [surface checks](references/surface-checks.md).
- When verification fails, suspect the observation method before the system.
- End with one verdict: VERIFIED, NOT VERIFIED or INCONCLUSIVE. Inconclusive is not a pass. Do not hide a negative.

## What to hand back

- **What it does.** What changed, including the part that is not obvious.
- **The one fact it is safe because of.** State it, say which rung it reached, and show the proof. If you could not prove it, write unproven.
- **Risks.** Only the real ones. Each names how it breaks, the `file:line`, how likely and how bad it is, and how to check. Paste the proof for the ones that matter.
- **Cleared.** What you checked and why it is fine.
- **Before you merge.** The cheapest test or reproduction that catches the real bug, including the script you wrote.
- **Verdict.** VERIFIED, NOT VERIFIED or INCONCLUSIVE.

When the writeup leaves the terminal, edit it with [plain-language-edit](../plain-language-edit/SKILL.md). Cite real code, and strip anything private before it goes anywhere public.

## Try it

Change a saved sort preference from a label to an identifier.

**Expected result.** The matrix shows how an old label loads, how a new ID saves and what happens to an unknown value.

A preference named by a translated label may decode differently after a locale change. Keep one fixture from the older format and another containing an unrecognized value. The one fact the change is safe because of: every stored value maps to a defined load path. Prove it at rung 4 by loading each fixture through the real decoder.

**Limit.** Unreachable clients stay explicitly unverified.

## Preference migration example

| Stored value | First load | Next save |
| --- | --- | --- |
| No entry | Documented default | Current identifier |
| Recognized legacy label | Corresponding sort | Current identifier |
| Unknown value | Defined fallback | Follow the product's explicit preservation rule |

Set the fallback and preservation rule from the application contract before changing storage.
