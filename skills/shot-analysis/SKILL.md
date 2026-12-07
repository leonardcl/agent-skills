---
name: shot-analysis
description: "Analyze a supplied video shot by shot using visible and audible evidence."
---

# Shot analysis

Analyze a supplied video shot by shot using visible and audible evidence.

## Workflow

1. Mark cut times and label each base shot from what is visible. Separate camera movement, subject motion and graphics. `ffmpeg -i ref.mp4 -vf "select='gt(scene,0.3)',showinfo" -f null - 2>&1 | grep -o 'pts_time:[0-9.]*'` lists candidate cuts (lower 0.3 toward 0.2 for soft cuts); `ffmpeg -i ref.mp4 -vf "fps=1,scale=240:-1,tile=6x5" sheet-%03d.png` writes one contact sheet per 30 seconds (use `fps=2` under 15 seconds).
2. Record caption entry and exit, audio cues and uncertain production methods. Use frame samples around disputed cuts.
3. For each shot list the source asset, camera or edit operation needed for a comparable original sequence.

## Try it

Explain the cuts, camera motion and captions in a short craft demonstration.

**Expected result.** A timecoded shot table with evidence, uncertainty and a production plan for new footage.

A centered subject growing on screen supports a push-in or a crop. Describe both possibilities until parallax or source footage distinguishes them.

**Limit.** A rendered clip rarely establishes the exact software, model or source library.

## Shot log

| In / out | Visible or audible evidence | Likely method | Unresolved |
| --- | --- | --- | --- |
| 00:00–00:02 | Paper stays centered as the frame tightens | Push-in or digital crop | Source footage needed to distinguish them |
| 00:02–00:04 | Hand position changes at a hard cut | Cut between demonstrations | Original number of takes unknown |

These are fictional examples. Use the actual timebase and cite frames from the supplied clip.
