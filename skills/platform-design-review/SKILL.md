---
name: platform-design-review
description: "Review or improve an interface with Apple's design principles, carried to the platform it runs on."
---

# Platform design review

Review or improve an interface with Apple's design principles, carried to the platform it runs on: web, Apple, Android, desktop, cross-platform apps, and as labeled judgment slides and print. Carry the principles, never Apple's widgets: Material on Android, Fluent on Windows and web conventions in a browser stay familiar.

## Workflow

1. Write the context: platform and framework, audience, the artifact, and the screen's one job in a sentence. Say what the artifact cannot show; contrast needs color values and motion needs a running build. A limit is not a finding.
2. Read [principles.md](references/principles.md) and the platform file: [web](references/web.md), [Apple native](references/apple-native.md), [Android](references/android.md), [desktop](references/desktop.md), [cross-platform](references/cross-platform.md), [glass and depth](references/materials.md), [slides and print](references/slides-and-print.md). [Heritage](references/heritage.md) explains why a rule exists or settles two rules in conflict.
3. Walk five lenses in order: accessibility (Critical), platform conventions (usually High), visual design and craft (High or Medium), interaction (Medium), writing (Medium). Give numbers, not adjectives: "12 px #AAAAAA on white, 2.3:1, below 4.5:1".
4. Cite each finding from a page opened in this session (a guideline page and heading, a WCAG criterion) or label it as judgment. Write the report in the shape of [review-report.md](references/review-report.md). A strong design gets a short review that says what makes it strong.
5. To improve rather than review: plan tokens before layout (four to six named colors with light and dark values and a contrast figure each, a type scale, a wireframe at compact and regular widths, one signature element, one motion moment or none). If the plan would fit another product's brief, it is a default: revise it and say what changed. Propose exact values in the user's framework, ordered accessibility, conventions, craft, polish, then remove one thing or say nothing can go. Tag each value with its source and the date you checked it: Apple (page and heading), computed (from which values), a suggestion (Apple gives no number), or unverified (the number appears only in a picture, or on a page you did not open; check Apple's design resources before shipping).

## Try it

Review a bottom sheet in a mobile web app that "feels off".

**Expected result.** A short report with severity tags in which every finding has a number or citation, or the judgment label, and a fix in the app's framework.

"The sheet feels right" cannot fail. Flick it halfway down at speed and confirm it dismisses, because the release velocity projects past the threshold. Grab it while it closes and confirm it follows the finger from where it is. Turn on reduced motion and confirm it cross-fades with its feedback intact.

**Limit.** Screenshots cannot show motion, gesture handling or screen-reader order; those findings need the running build.
