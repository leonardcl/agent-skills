---
name: motion-review
description: "Review an implemented animation for timing, interruption and accessibility."
---

# Motion review

Review an implemented animation for timing, interruption and accessibility.

Use this workflow when the user selects it or specifically asks for this deliverable.

## Workflow

1. Map each entry and exit path to its state change and final focus target.
2. Review at full speed and frame-step the inconsistent exit. Repeat with reduced motion and a quick reopen.
3. Run the interrupt test on anything that can reverse (a menu, drawer, dialog, toggle or tabs), in a local or test build with demo data. Reverse it at about 30 and 70 percent of its duration and read the computed `opacity` and `transform` on the frames around the reversal: a frame-to-frame change far larger than its neighbours is a jump. Check that a second quick tap is not lost and that focus ends where it should. A menu or popover stops catching clicks as soon as it starts to close; a modal or sheet keeps the page behind it inert until the dismissal finishes and focus returns, then that page takes a fresh click, and the dismissing click never triggers what was underneath. Run it at normal speed and with reduced motion; where reduced motion makes the change instant, check the end state and focus.
4. Record a timecoded or code-located finding and verify the same dismissal paths after the fix.

## Try it

A dialog disappears instantly on Escape but fades out when dismissed with a pointer.

**Expected result.** Both dismissal routes end in the same focus state and have explainable motion behavior.

Dismiss once with Escape and once with the close button. Compare focus restoration after the transition as well as the visible exit.

**Limit.** Timing judgments depend on device and input conditions.
