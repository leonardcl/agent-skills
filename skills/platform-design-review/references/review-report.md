# Review report

Read when writing a design review (review mode in [SKILL.md](../SKILL.md)), running one of the specialised reviews below, or auditing code. The report shape, severity rules and specialised modes are adapted from Peilin Wu's apple-design-skill (dickwu/apple-design-skill, `f3379ac`, MIT).

## Template

```text
## Design review: <name>

### Summary
Two or three sentences. Rating: Excellent / Good / Needs work / Critical issues.
The screen's one job, and the one thing the design will be remembered by, or that it lacks one.
What the artifact could not show (no colour values, no running build, a wireframe).

### Critical
Must fix: accessibility failures, convention breaks that confuse people.
- **What**: the problem, with numbers when you have them
- **Why**: the citation (Apple page › heading with its link, WCAG SC number, Material page), or "judgment"
- **Fix**: the concrete change, in the user's framework

### Improvements
Should fix. Same format, each finding tagged [High], [Medium] or [Low].

### Craft notes
Point of view, typography, signature element, restraint. Same format with tags, or a short paragraph when the design is strong.

### What works
Patterns to keep, named specifically so they survive the next iteration.

### Platform notes
Anything specific to one platform, the framework, or a shared codebase's per-platform choices.
```

Include only sections with content; Summary always appears. A design with no Critical or High findings gets a short review: Summary, What works, and a few Improvements at most.

## Severity

- Critical: an accessibility failure; unusable on some devices, sizes or inputs; a convention broken in a way that confuses; a release blocker (Apple Pay artwork).
- High: real friction; poor contrast or readability above the floor; looks foreign on its platform; templated with no point of view.
- Medium: a weaker pattern, a missed system component, a small inconsistency.
- Low: polish and edge cases.

Rating follows the tags: Critical issues when any Critical finding exists; Needs work when several High findings exist; Good when nothing is Critical and at most a couple of High findings remain; Excellent when nothing is above Medium and the craft lens found a point of view.

## Citations

- Open the page this session before citing it; quote at most one short sentence.
- Apple: page and heading with the link, for example `Tab bars › Best practices` (https://developer.apple.com/design/human-interface-guidelines/tab-bars).
- Web: the WCAG 2.2 success criterion number and name. Android: the Material or Android page.
- Historical rules: `heritage.md › <Heading>`, after the current citation.
- No source: write "judgment". Never invent a guideline.

## Craft lens

- Point of view: name the one thing the design would be remembered by. A deliberately quiet utility can be the right answer; say so when it is.
- Template check: would this palette, type pairing or layout fit a different product's brief equally well? A choice with no reason rooted in the product is a default. So is structure that says nothing true about the content: numbered markers on content that is not a sequence, eyebrows and dividers that only decorate.
- Typography: system type carries navigation and controls; brand type lives in display text, content and moments.
- Boldness spent in one place: one signature element, everything around it quiet; brand colour on primary actions and status, logos not repeated.
- Remove one accessory, or say the design is already lean.

## Specialised reviews

- Accessibility audit: every line of the floor in [principles.md](principles.md), then screen-reader order and labels, keyboard-only paths, switch control, captions, and a visual or haptic double for every sound cue.
- Appearance: semantic colours, softened whites in dark, both appearances checked with images and icons, increased contrast; the switch rule per platform ([principles.md](principles.md), Type and colour).
- Materials, glass, blur, frosted bars: the checklist in `materials.md`.
- Navigation structure: map the hierarchy, count tabs and levels, confirm every section is reachable and the current location is always visible, and check that compact, regular and desktop widths convert sensibly.
- Onboarding and permissions: launch straight into content, teach through use, delay sign-in, ask for each permission in context with an honest reason, no advertising on launch.
- Forms: the right keyboard or input type, hints in fields, inline validation, sensible tab order, choices over typing, nothing prefilled into a password.
- Generative AI features: disclose that output is generated, set expectations, let people refine and revert, plan for wrong answers, ask before any irreversible action, and degrade gracefully when the feature is off.
- App icon: one clear centred subject with clean edges, no text unless essential, no screenshot of the UI; on Apple, dark and tinted variants built from the light icon.
- Widgets and Live Activities: glanceable content that is more than a launcher, every rendering mode and appearance, every size (`apple-native.md` for the pages).
- Apple Pay or any payment mark: `apple-native.md`, section Apple Pay.
- Retro or heritage look: `heritage.md`, section Retro and heritage-inspired designs.
- One component: open its platform page and review against its best practices.

## Code audits

1. Find every surface people will see, including web pages the app opens (checkout, sign-in or account pages in an in-app browser or webview), even when they live in another repository; ask for it if missing.
2. Search, then read: a pattern match is a lead, not a finding. Open the file and confirm what it renders.
3. Report in the template above with `path:line` beside each citation, and mark anything inferred without running the app as unverified.
4. Platform patterns to search for: `apple-native.md` (glass misuse, Apple Pay, size-class breakers), `web.md` (preference queries, delays on the input path), `android.md` (insets, targets, sp).
