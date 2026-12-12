---
name: plan-a-video
description: "When you make, plan or review a short film built in code or cut from footage: pin the look, show a beat table before building, judge rendered frames. Triggers: make a video, short vertical video, explainer, motion graphics, animated post, logo animation, voiceover video, product film. Not for motion inside an interface (interaction-motion)."
---

# Plan a video

The front door for a short film made in code (a frame-driven video framework, an animation script) or cut from supplied footage. Plan it, brief it, build it, and judge it on rendered frames, never on the plan. An event film adds its own rules in [event-film](../event-film/SKILL.md); the checks on the encoded file live in [motion-edit-review](../motion-edit-review/SKILL.md).

A brand or client film: the brand's look leads and these steps set the order. An open brief with no brand (a one-line prompt, a showreel, "make something"): you decide the look in step 1 and mark every value proposed.

## Steps

1. Look. Read the project's design specification, its video section: formats, master and share encodes, safe area, type and how it moves, reading hold, colour and grade, easing, camera, transitions, logo, captions, audio, people rules. With no video section, add one first with [design-specification](../design-specification/SKILL.md), every value marked proposed, so all films of that brand share one look. Done when every value the film needs has a name there.
2. Method. Read [film craft](references/film-craft.md), pick one of its formats, collect the material it lists, and show the user the beat table before any code. Done when the user has seen the beat table and answered what would change the film.
3. Build. Search the project for an existing video kit first (a framework config file, a root list of compositions) and reuse it. A new film gets its own entry file and composition, never edits to another film's. Take every colour, face, size, easing and safe area from the look by name, and keep the edit as data (film craft, revision rounds). Build and render on a local disk, outside any cloud-synced folder. Done when a draft renders end to end.
4. Review. Stills of every beat, then the render checks in [film craft](references/film-craft.md), then the cut and encoded-file checks in [motion-edit-review](../motion-edit-review/SKILL.md). A film cut to music: also check that the cuts land on the beat (film craft, measuring). Done when every check has a frame or a measured value as its evidence.
5. Deliver. A master and a share copy as the look specifies, loudness and true peak measured after the final encode, and a captions file in each language, all in the project's deliverables folder. Posting and sending wait for the user. Done when each delivered file has its measured loudness and frame count written beside it.

## Rules

- Paid steps ask first, every time, with the cost: an AI voiceover, an AI-generated shot, a cloud render. Rendering on the user's own machine is the default.
- AI-generated shots only when the user asks for one: [AI shots](references/ai-shots.md).
- Real people appear only from real footage, with their consent. No children in a public film. No clips from films or other people's posts. Music, sound and fonts are licensed for the use.
- Every fact, number, date and name on screen comes from a source file read in this session.
- Measure the file you hand over, never the render you meant to make. A one-pass loudness normalization can fall back from its linear mode and let a click reach 0 dBTP; only a true-peak reading on the delivery file catches it, so end the delivery encode with a limiter.
- The film must work with the sound off: most first views are muted.

## Try it

Show how to fold a paper bookmark in a silent twenty-second clip.

**Expected result.** A shot list, timing map and notes tied to actual frames where a fold or caption is unclear.

Start with a beat table: one row per fold, each with the one thing on screen, its caption and how the shot leaves. A folding shot earns its duration when the viewer can see where the edge meets the crease. Check the final pre-cut frame and the first frame of the next shot for that detail, and hold the last caption long enough to read at playback speed.

**Limit.** A storyboard cannot verify timing or legibility of an unrendered export.
