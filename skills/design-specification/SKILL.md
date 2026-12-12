---
name: design-specification
description: "Make, update, lint or audit a project's DESIGN.md, the design specification agents read for its look: colors, type, spacing, components, motion, video. Triggers: make a DESIGN.md, new project look, design tokens, tokens changed, does the code match the spec, before showing a prototype. Not for polishing one screen (interface-review-scope)."
---

# Design specification

A design specification is the visual system of one project, written for agents: machine-readable tokens on top, rules in prose below. This skill uses Google's DESIGN.md format (`@google/design.md` 0.4.0: YAML token groups in the frontmatter, eight prose sections under them); the method carries to any token format. The file lives at the project root unless the project's agent instruction file names another place. A `docs/DESIGN.md` or similar that describes architecture is a build spec, not a look: leave it, and name the clash in the new file's intro line.

## Design a new look

For a project with no look yet. Brand artwork that already exists (a logo, a brand book) is the starting point.

1. Set the direction with [visual-direction](../visual-direction/SKILL.md).
2. Split each reference the user brings (screenshots, sites, films) into a table in the Overview: Keep (density, composition, material, type rhythm, color temperature, motion attitude), Change (subject, copy, marks, exact layout), Do not copy (screenshots, logos, claims, prices, proprietary UI). Values measured from a reference inform Keep; they never become a token.
3. Prototype with [test-a-prototype](../test-a-prototype/SKILL.md), held to the bar in "Before showing a screen". With a reference from the user, build one strong direction from it; without one, build two or three structurally different directions behind one switcher, the same sample screen in each. The owner picks: a brand look is their call.
4. Build the color ramps and measure contrast with [color-system](../color-system/SKILL.md); set the type scale with [interface-typography](../interface-typography/SKILL.md).
5. Write the file as in "Make one". The picked prototype is the source for each value, and Known Gaps says the look is not in code yet.

Done when the owner has picked a direction and its file passes the checks.

## Make one

1. Read the format: `npx -y @google/design.md@0.4.0 spec`. Copy the [skeleton](references/template.md).
2. Collect the sources before writing: token files, CSS variables, Tailwind or theme config, brand documents, the real pages or screens. In a git repository, fetch and compare with the remote first: a value read from a stale clone has no source. Inspect a wide and a narrow view and record measured type, spacing, surface and focus values with where each came from. With only a live site, measure the rendered page as the [checks](references/checks.md) describe. Where two sources disagree, the code wins for what exists; record the disagreement in Known Gaps.
3. Write every value from a source. A value with no source goes in Known Gaps, never into a token. Compute each WCAG contrast ratio you state (a few lines of code); never estimate one.
4. Put only the spec groups in the frontmatter: `colors`, `typography`, `rounded`, `spacing`, `components`. Motion and video values go in their body sections as a fenced yaml block. The linter warns `token-like-ignored` on such a block (the warning stays; note it in Known Gaps) and fails any `{motion.x}` reference.
5. Describe each state or responsive transition by the event that triggers it, where focus goes and how the user reverses it. A sidebar that collapses names its transition width, the new focus target and the control that reopens it.
6. Motion: extract durations, easings, springs, staggers and the reduced-motion behavior from the code. A project with no motion system gets values from [interaction-motion](../interaction-motion/SKILL.md), each marked `# proposed, not in code yet`.
7. Video, for a project that makes films, short vertical videos, animated posts, logo animations or explainers: fill every slot in the [video slots](references/video.md). Making the film itself follows the [film method](../plan-a-video/references/film-craft.md) in plan-a-video; checking the cuts and the encoded file is [motion-edit-review](../motion-edit-review/SKILL.md). A print piece (banner, poster, brochure, card, certificate) follows the [print method](references/print.md).
8. Build one sample state from the draft rules alone and compare it with the source. Mark any value that still differs, or that no source confirms, as proposed.
9. Treat public example files from other companies as a guide to structure and depth only. Copy no value from them and name no other brand in the file.
10. Read the project's deploy or build script and confirm the root DESIGN.md is not shipped to the live host.

Done when every token traces to a source or sits in Known Gaps, and the checks pass.

## Check

Run the [checks](references/checks.md) before handing the file over and after every change: lint at 0 errors, type tokens as named scales, radius and spacing keys named as the source names them, and every filled token group present in the export for the project's stack.

Done when lint reports 0 errors and every filled group appears in the export.

## Update one

When a color, font, radius, spacing, motion or video value changes in code, change the specification in the same commit. Copy the old file first. After editing, run `npx -y @google/design.md@0.4.0 diff old.md DESIGN.md` and restore any accepted decision that dropped out (a token, a Do or Don't, a Known Gap the owner answered) unless the owner or the code replaced it. Then run the checks.

Done when the diff shows only intended changes and the checks pass.

## Use one

Before interface, slide or video work in a project, read its specification. Build from the tokens by name and follow the Do's and Don'ts. When the work needs a value the file lacks, add it to the file with its source instead of inventing it inline.

## Before showing a screen

Hold a prototype or screen the owner will judge by its look to a finished-product bar. Flat, generic card layouts get rejected however sound their structure.

1. Before the first pixel, load a design-quality review such as [design-quality-review](../design-quality-review/SKILL.md), so its list of generic, template-looking tells is in mind while you build.
2. Build with real data and real assets. Split any reference as in "Design a new look"; clone no specific game or product.
3. Screenshot at 1280x720, 1440x900, 1920x1080 and 390x844. Critique each as the owner would, and fix what you find.

Done when all four screenshots taken after the last change have been looked at.

## Audit code against one

For "does the code still match the spec", design drift, or a screen that looks off-system, follow the [audit](references/audit.md): at most three findings, each with its contract, runtime evidence and one correction.

## Try it

Document a reading interface whose sidebar collapses on small screens.

**Expected result.** A short design spec containing token values, sidebar behavior and an example of visible keyboard focus.

With focus on a sidebar link, shrink the viewport through the actual transition width. Record the disappearing element, the new focus target and the control that restores the menu. Sample a second occurrence before naming a reusable token. If two identical-looking gaps come from different layout rules, document the local exception. Lint the file and read the export: the spacing token you named must appear in it.

**Limit.** A single screenshot cannot establish interaction or dark-theme behavior.
