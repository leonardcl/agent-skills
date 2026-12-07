---
name: motion-edit-review
description: "Review a rendered sequence for caption readability, motivated motion and continuity."
---

# Motion edit review

Review a rendered sequence for caption readability, motivated motion and continuity.

## Workflow

1. Read the cut list and note the first and last frames of the caption. Watch once at normal speed.
2. Check the caption against the brightest underlying frames and the actual action. Describe the concrete timing or contrast failure.
3. Move the cut or caption boundary, render the affected passage again, and compare the same frames.
4. Check every cut: it changes scale or angle, because two shots of the same scale and move in a row read as a jump. A move keeps its speed through a cut; easing to a stop just before one reads as a stutter.
5. Check the encoded delivery file, never the preview: `python3 film_check.py FILM --frames N --cuts 1.5,3.07` reports the frame count against the plan, blink frames (one to three frames that jump in brightness and back, such as a half-drawn frame at a cut), frame-difference jumps away from the planned cuts, and black edges. Look at every flagged frame; only a planned flash may stay. Measure loudness and true peak on the same file: `ffmpeg -nostats -i FILM -af ebur128=peak=true -f null -`.

## Try it

A two-line caption appears just before a cut in a silent how-to video.

**Expected result.** A timecoded finding and a revised sequence where the whole sentence can be read over the intended shot.

Compare the time needed to read the whole sentence at normal speed with its uninterrupted visible interval. Ending on a cut can work if the sentence is already readable. When a word first becomes legible on the last frame, start the caption earlier, shorten the wording or move the cut. Check the resulting interval against the brightest frame it now crosses.

**Limit.** Frame inspection alone cannot confirm how an audio cue feels at playback speed.
