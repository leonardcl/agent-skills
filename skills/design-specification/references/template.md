# DESIGN.md skeleton

Copy the block below (without its outer fence) into the project root as `DESIGN.md` and replace each `<...>`. Delete an optional section the project does not need; keep the order. The eight spec sections come first in spec order, then the additions this skill uses (Motion, Video, Surfaces, Iteration Guide, Known Gaps). Every hex, size and duration comes from a source file, as the skill's "Make one" steps require.

````markdown
---
version: alpha
name: <Project name>
description: <Two or three sentences: the feel, the audience, the one thing that makes this look recognisable.>
colors:
  primary: "<#hex>"
  on-primary: "<#hex>"
  surface: "<#hex>"
  on-surface: "<#hex>"
  muted: "<#hex>"
  hairline: "<#hex>"
  error: "<#hex>"
typography:
  headline-lg:
    fontFamily: <Family>
    fontSize: <px>
    fontWeight: <number>
    lineHeight: <unitless>
    letterSpacing: <em or px>
  body-md:
    fontFamily: <Family>
    fontSize: 16px
    fontWeight: 400
    lineHeight: 1.5
  label-md:
    fontFamily: <Family>
    fontSize: <px>
    fontWeight: <number>
    lineHeight: <unitless>
rounded:
  sm: <px>
  md: <px>
  full: 9999px
spacing:
  xs: <px>
  sm: <px>
  md: <px>
  lg: <px>
  section: <px>
components:
  button-primary:
    backgroundColor: "{colors.primary}"
    textColor: "{colors.on-primary}"
    typography: "{typography.label-md}"
    rounded: "{rounded.md}"
    padding: <px px>
    height: <px>
---

# <Project name> design system

Visual system for agents, <YYYY-MM-DD>. Source of truth if they differ: `<path to tokens file or CSS>`. <If a build spec is also named DESIGN.md: "`<path>` is a build spec, not this.">

## Overview
<Personality, audience, density, the emotional target, the surfaces this covers. For each reference: a Keep, Change and Do not copy table.>

## Colors
<Each color: name, hex, role, where it may and may not appear, measured contrast on its real background.>

## Typography
<Families and why, the scale by role, weights allowed, line-height and tracking rules, language notes.>

## Layout
<Grid or margins, max width, spacing scale and how groups are separated.>

## Elevation & Depth
<Shadows with exact values, or the flat method used instead.>

## Shapes
<Radius scale and which element gets which.>

## Components
<Buttons, inputs, cards, navigation and the project's own components, with states: hover, focus, pressed, disabled, loading, error.>

## Do's and Don'ts
<Guardrails, including the brand and legal rules agents must not break.>

## Responsive Behavior
<Breakpoints taken from the code, what collapses and at which width, where focus goes, touch target sizes.>

## Motion
<When things move and why; what never animates.>

```yaml
motion:
  duration-press: <ms>      # button press, toggle
  duration-small: <ms>      # tooltip, popover
  duration-panel: <ms>      # menu, dropdown
  duration-large: <ms>      # dialog, drawer, toast
  ease-out: <cubic-bezier>  # entrances and UI response
  ease-in-out: <cubic-bezier>  # on-screen movement
  stagger: <ms>
  reduced-motion: <what replaces movement, such as an opacity crossfade, no parallax, no autoplay>
```

## Video
<Only for projects that make films, short vertical videos, animated posts, logo animations or explainers. One value or rule per slot; the slot meanings are in the video slots reference of the design-specification skill.>

```yaml
video:
  formats: [<1080x1920 @30fps, 20-35s>, <1920x1080 @30fps>]
  masters: <codec, CRF, pixel format; share-copy encode>
  safe-area: <px bands per format>
  grid: <margins and columns at 1080 wide>
  type: <role, then family, weight, px at 1080, line-height, tracking>
  type-motion: <the one entrance and exit, frames, stagger>
  reading-hold: <rule; CTA and details 4s or more>
  color: <tokens on screen; glow and grade rules>
  easing: <film curves; duration scale in frames>
  graphics: <lines, shapes, icons, stroke at 1080, radius, grain>
  camera: <allowed moves and range; one at a time>
  transitions: <allowed and banned>
  logo: <artwork file, min size, clear space, when>
  lower-thirds: <layout, in and out frames, hold>
  numbers: <counter frames, tabular figures, honesty rule>
  captions: <style, position, max lines and characters, languages>
  structure: <hook by Ns, beat map, scene lengths, ending>
  audio: <music, effects, LUFS, true peak, works muted>
  people: <consent and generation rules>
  production: <kit path, naming, output folder, review steps>
```

## Surfaces
<For projects with several apps or pages: each surface, its path, and where it departs from the tokens above.>

## Iteration Guide
<Five or six steps an agent follows when building a new screen with this file.>

## Known Gaps
<Values with no source yet, source conflicts, contrast warnings left on purpose, linter warnings that stay, anything proposed but not in code.>
````

Two traps in the skeleton. A body yaml value that holds an unquoted `: ` breaks the whole file's export (quote it), and the `type` line above uses commas, not a colon, after the role for that reason. Components may point only at the frontmatter groups (`{colors.x}`, `{typography.x}`, `{rounded.x}`, `{spacing.x}`), never at `{motion.x}`.
