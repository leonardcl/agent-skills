# Film craft

The method for a short film built in code or cut from footage: explainers, talking-head reels, voiceover-only motion pieces, product films. The brand's values (type, colour, easing, safe areas, loudness) come from the project's design specification; this file is how to make the film. The checks on the encoded file live in [motion-edit-review](../../motion-edit-review/SKILL.md).

## 1. Collect before planning

- The script or voiceover, with each line's start time. No times given: transcribe locally with a speech-to-text tool that returns word times, and take them from it.
- The real photos, footage and documents, and the style references, each split into Keep, Change and Do not copy.
- Format and length: size, frame rate, and the length the voiceover sets exactly.
- Every frame is drawn, filmed by the user, or licensed to the user. No clips from films or other people's posts. No AI video and no stock footage unless the user asks for that shot and the brand allows it; never for real people, real guests or a product that must look real. A paid generation service is asked about before each use.

## 2. Beat table first, shown before building

One row per line of narration (or per beat, in a film with no voice):

| Time | Narration | The one hero on screen | On-screen text | Focal object and how it changes | Exit |
| --- | --- | --- | --- | --- | --- |

One recurring object, shape or line carries meaning from beat to beat; unrelated title cards lose the thread. Each beat answers: where the eye goes, why it moves, how long it needs to be read, how it leaves. Alternate action and rest, and give the strongest transformation to the central idea. Write the hook and the last line as a pair. Show the table to the user and ask only what would change the film.

Starting values for a brand with no video kit yet (mark each as proposed until a film uses it):

- Durations (film, not interface): an accent 120 to 220 ms, a main element arriving 350 to 650 ms, a shape changing meaning 600 to 1200 ms, a large reveal or camera move 900 to 1800 ms.
- Ease out on arrival, ease in on a motivated exit, constant speed only for mechanical things (clocks, scans, conveyors).
- Text holds long enough to read at playback speed; a call to action or event details hold 4 s or more.

## 3. Readability rules

1. One idea per line of narration, one hero per line; everything else steps back.
2. Say it or show it once: a spoken phrase appears on screen in one form only (on a real document or as type), never both, never repeated.
3. No filler text: body copy on a prop document is soft grey lines that read as paper, not words to read.
4. Readable on a phone in one second: hero words very large, no tiny labels, little text per frame.
5. Less is more: no tape, stamps, memos or labels that are not part of the story.
6. The picture lands on the spoken word: a circle drawn as the word is said, a stamp on the beat, a keyword changing colour as it is spoken. Take the frame from the word times, not by ear.

## 4. Pick one format

**One-world camera.** One continuous camera move over one large world that fits the story (a map, a desk, a board); nothing cuts. The camera glides, pushes in on a detail, pulls back to travel, dives in again. Real photos and documents sit on the world as physical prints and papers where the story happens. The camera never stops dead: in a hold it drifts slowly toward its next move. Every start and stop eases. Finishing touches, each only if the brand allows it: faint handheld movement, motion blur on fast moves, grain, a soft glow, a vignette.

**Talking-head reel.** The speaker is the spine. The picture changes with each beat, so something changes every few seconds, always because the words moved on, never on a timer.

- Audio: tighten pauses to about 0.22 s after a sentence and 0.14 s inside one; cut breaths, false starts and repeated takes. `ffmpeg -nostats -i voice.wav -af silencedetect=noise=-35dB:d=0.2 -f null - 2>&1 | grep silence_` lists the silences; read the kept words against the transcript. Tell the user how much went ("81.5 s to 73.4 s"). Level to the brand's loudness; for social video with no brand value, -14 LUFS integrated and a true peak of -1.5 dBTP or lower, measured after the final AAC encode.
- Story: hook (the first 2 to 6 s), setup, escalation (each turn gets its own visual idea), payoff and call to action (the last 3 to 6 s, held 4 s or more).
- A beat is one thought, 1.5 to 4 s, ending at a pause. Its one picture follows what the words are about: an opinion, feeling or question to the viewer is the speaker plus a big word; a concrete thing, place or event is an insert; something to watch while the speaker explains is a split (footage above, speaker below); a number, rule or mechanism is a simple diagram or counter; a list is counters side by side; two opposed ideas are two words or two clips facing each other. Avoid the same treatment twice in a row.
- Words on screen are quoted from the speech, never paraphrased: one big word per beat (the most loaded one) in the display face, a softer accent phrase in the secondary face, subtitles in chunks of 2 to 4 words only where the big word does not already say it.
- Inserts are short (about 0.8 to 3.5 s) and always move; a still at least pushes in. With no footage that fits, stay on the speaker with the big word rather than a generic clip.
- Framing: switch between wide and tight at cuts (it hides the jump) and on emphasis; hook and call to action tight. Text sits under the neck, never over the eyes or mouth, and inside the safe area.

**Voiceover-only motion piece.** The cleaned voice from a recording, no speaker on screen. Every sentence is explained visually: type that builds word by word on the voice, diagrams of the idea rather than decoration. The layout changes when the meaning changes, not on a timer; holds stay long enough to read.

## 5. Measuring a reference film

What gets measured goes in the Keep column; the reference's footage, music, words and logos stay in Do not copy. Cut times and contact sheets: use the commands in [shot-analysis](../../shot-analysis/SKILL.md).

- Rhythm: cut gaps that cluster on multiples of one interval mean the edit follows a beat; the tempo is 60 divided by the interval in seconds. The same test on your own render tells you whether its cuts land on the music.
- A camera move or an ease: `ffmpeg -ss START -t 1 -i ref.mp4 -vf "scale=480:-1,tile=10x3" -frames:v 1 move.png` lays out 30 frames; spacing that bunches at one end is an ease, even spacing is linear.
- Type size: cap height as a share of frame height, read from a full-size still.
- Loudness: `ffmpeg -nostats -i ref.mp4 -af ebur128=peak=true -f null - 2>&1 | grep -E '^ +(I|Peak):'` prints integrated loudness and true peak.

## 6. Revision rounds

- Keep the edit as data (the beat list and its properties in one file) so a re-render gives the same film; copy it to a numbered version before each round.
- When the user sends notes one at a time, number them, confirm briefly, and change nothing until they say go; then apply them all in one pass.
- Notes as measurable deltas work best: cuts 15% tighter, kinetic type 25% larger, the entry snapping onto the voice's stress, a shadow for readability over a busy shirt.
- A note that implies a rule ("bigger subtitles", "no empty edges") applies to the whole film, not only the frame in the screenshot. Swapping one clip moves nothing else.
- Check the changed moments as stills first, then render once. Every round is a new file; never overwrite a render the user has seen.

## 7. Check the render

- Before the final render, take a still from every beat, the middle of every transition, and a frame strip of every camera move. On each: no empty or black edges (mid-transition too); every word inside the frame and safe area, readable, and off eyes and mouth; the big word matches what is said at that moment; the speaker's framing steady and not cropped oddly in a split; every insert moving and showing its own sentence. Fix clutter, overlaps, jerks and dead stops.
- The cut rules and the checks on the encoded delivery file (frame count against the beat table, blink frames, stray jumps, black edges) are in [motion-edit-review](../../motion-edit-review/SKILL.md); run them on the share copy and the master.
- The voice in sync, checked frame by frame on one word-synced moment. Loudness and true peak measured on the delivery file, never on the preview.
- Last, a fresh look for template tells: stock transitions, fake interface overlays, captions that slam in word by word, text over the brightest spot, grey-box 3D. Replace each with something the brief asked for.
