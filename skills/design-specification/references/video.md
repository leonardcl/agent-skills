# Video slots: what the Video section pins down

A project that makes films, short vertical videos, animated posts, logo animations or explainers gets a `## Video` section in its specification. It is the brand's motion-graphics language: every slot below holds one value or one rule. The values go in the section's fenced `video:` yaml block, the reasons in prose above it.

Where values come from, in order:

1. The project's video kit: its theme or constants file (in Remotion or whatever renders the films), its README, and films already rendered.
2. The specification's own tokens: Colors, Typography, Shapes and the Motion section. Video reuses them by name and changes only what the frame needs (sizes at 1080 wide, easing in frames).
3. For a project with no kit: decide with the owner and mark each decided value `# proposed, not in a kit yet`.

This file says only what a brand must decide. Planning and making a film (script, beat table, readability, formats, measuring a reference) follows the [film method](../../plan-a-video/references/film-craft.md); checking the cuts and the encoded file (flashes, black edges, loudness) is [motion-edit-review](../../motion-edit-review/SKILL.md).

## Slots

| Slot | What to pin down | Value form |
|---|---|---|
| `formats` | Each delivery shape: size, fps, target length | `1080x1920 @30fps, 20-35s` per format; 24 fps only for a film look, 60 fps only for screen capture |
| `masters` | Master resolution and encode, share-copy encode | codec, CRF or bitrate, pixel format, audio codec |
| `safe-area` | Where words, QR codes and handles may sit, per format and platform | px bands (x and y) on the master size |
| `grid` | Margins, columns and the baseline type sits on | px at 1080 wide |
| `type` | Faces and weights (from Typography), sizes at 1080 wide by role: hook, caption, label, end card | role, then family, weight, px, line-height, tracking |
| `type-motion` | The one way type enters and leaves, its timing and stagger | for example, rise from a mask, N frames, stagger N frames per word |
| `reading-hold` | How long text stays: the rule, and the floor for calls to action and details | seconds; calls to action and details 4 s or more |
| `color` | Background, text and accent tokens on screen; gradients, glows and grade rules | token names; the grade or LUT file for footage |
| `easing` | Film curves and the duration scale in frames | cubic-bezier or spring config; frame counts at the fps |
| `graphics` | Lines, shapes, icons, illustration style, stroke width at 1080, corner radius, texture or grain | px, token names, style words |
| `camera` | Allowed virtual moves, their range, and how many at once | for example, push 1.03 to 1.10, one move at a time |
| `transitions` | The allowed cuts and how a cut is carried; the banned list | named list |
| `logo` | The animation file (artwork, never retyped), minimum size, clear space, where and when it appears | file path, px, seconds |
| `lower-thirds` | Name and title bars: layout, animation in and out, hold | px, frames, seconds |
| `numbers` | Counters and charts: tabular figures, count duration, rounding, the honesty rule | frames; no graphic pretends to be data |
| `captions` | Subtitle style, position, maximum lines and characters per line, burned in or a file, languages | px, counts, language list |
| `structure` | Hook time, beat map, scene length range, ending and call to action | seconds; the hook and the last line written as a pair |
| `audio` | Music style, sound-effect palette, sync rule, loudness and true peak, works muted | LUFS, dBTP, named cues |
| `people` | Consent, who may appear, what may never be generated | rules pointing at Do's and Don'ts |
| `production` | Kit path, component names, file naming, where finished files go, the review steps | paths and a short list |

## Starting points for a brand with no kit

Mark each as proposed until a film uses it.

- `structure`: the beat table in the [film method](../../plan-a-video/references/film-craft.md), one row per line of narration.
- `easing`, starting durations for film (longer than interface motion): an accent 120-220 ms, a main element arriving 350-650 ms, a shape changing meaning 600-1200 ms, a large reveal or camera move 900-1800 ms. Ease out on arrival, ease in on a motivated exit, constant speed only for mechanical things (clocks, scans, conveyors).
- `audio`: the loudness defaults in the [film method](../../plan-a-video/references/film-craft.md), measured on the encoded file with [motion-edit-review](../../motion-edit-review/SKILL.md).
- Every beat answers four questions: the focal point, why it moves, how long it needs to be read, and how it leaves. Alternate action and rest; the strongest transformation goes to the central idea.

Leave a slot out only when the brand never makes that kind of piece (no lower thirds in a brand without interviews); say so in one prose line. A slot the brand needs but has not decided goes in Known Gaps.
