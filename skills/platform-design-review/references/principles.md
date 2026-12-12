# Principles and rules

The rules behind a platform design review. The workflow is in [SKILL.md](../SKILL.md); platform values and code are in the other files in this folder.

## Stance

Familiar components carry navigation and controls; identity lives in colour, type, imagery, voice and a few defining moments. A restyled standard control keeps its size, place and behaviour. Familiar means the platform in front of you: Material on Android, Fluent on Windows, web conventions in a browser. Carry Apple's principles there, never Apple's widgets. A fix that leaves the design indistinguishable from a template has gone too far.

## The eight principles

Apple's current principles (Principles of Great Design, WWDC 2026). They are the first filter: a screen that breaks a principle has a bigger problem than any single rule it breaks.

| Principle | What it asks | Review question |
| --- | --- | --- |
| Purpose | Decide what not to build; every feature spends people's time, attention and trust | What is this screen for, and does every part serve it? |
| Agency | Choices, not one forced path; undo for slips; confirm only destructive, irreversible actions | Can people explore, skip and recover? |
| Responsibility | Ask for data at the moment of need and only what is needed; anticipate misuse, above all of AI output | Are permissions, data use and automated actions transparent and safe? |
| Familiarity | Known metaphors and patterns; same look, same behaviour, same place; break a pattern only after testing proves it better | Do patterns match the platform and stay consistent? |
| Flexibility | Adapt to device, input, context and ability; let people personalise when one layout cannot fit all | Does it work across sizes, inputs, text sizes and abilities? |
| Simplicity | Not minimalism: plain words, fewer steps, a hierarchy that makes the main thing obvious, the common path first | Has every element earned its place? |
| Craft | Every spacing, timing and alignment value is deliberate and defensible; iterate | Is it finished: spacing, alignment, wording, motion? |
| Delight | The result of the other seven, aimed at a named feeling; never decoration | Is there a feeling here, and is it the right one? |

## Older principles

Every edition since 1987 restates about a dozen ideas: metaphors that suggest without limiting, direct manipulation, consistency (with the platform, itself, its past versions, expectations), discoverability, user control, feedback, forgiveness, perceived stability, aesthetic integrity, modelessness, deference to content. Rules of thumb that still find problems: frequent alerts mean a design problem; dim unavailable commands, do not hide them; when in doubt, do not act for the user; design for the 80 percent; start instantly and restore state.

Read [heritage.md](heritage.md) when a screen feels wrong and no current rule names why, when two current rules conflict, or for a retro look. Cite the current rule first; label a historical one as historical.

## Fluid interaction

An interface feels alive when motion starts from the on-screen value, inherits the input's velocity, projects momentum forward, and can be grabbed and reversed at any instant.

- Response: feedback on press, not release, and continuous through the gesture. Every delay on the input path (debounce, timer, transition wait) is a regression until it earns its place.
- Direct manipulation: dragged content tracks the finger or pointer 1:1 from where it was grabbed. Anything that moves with it (a scrim's opacity, the page receding behind a sheet) is computed from the drag position, never run as its own animation, so it stays matched when the person reverses.
- Interruptible: any animation can be grabbed and reversed mid-flight, the new motion starts from the presented value, and input is never locked during a transition.
- Springs for anything a person touches, set by damping ratio and response (seconds to reach the target, not a duration). Default damping 1.0, response 0.3 to 0.4 s; bounce (about 0.8) only after a gesture that carried momentum.
- Velocity handoff and projection: at release the spring starts at the finger's velocity, and the snap target is the one nearest the projected resting point.
- Spatial consistency: exit along the path of entry; menus, popovers and sheets grow from their trigger; in-between frames point toward the outcome.
- Boundaries rubber-band with rising resistance instead of stopping dead.
- Gestures: about 10 pt of movement before committing to a direction; candidate gestures tracked in parallel and losers cancelled once intent is clear; a double-tap delay only where double-tap exists.
- Multimodal feedback: obvious cause; sound, haptic and visual on the same frame; only at moments that matter (commit, snap, success, error).
- Reduce Motion swaps movement for a cross-fade or a cut and keeps the feedback. Full-viewport moving backgrounds, slow looping drifts and abrupt brightness jumps are out everywhere.

## Materials and depth

- Two layers: content, and the controls floating over it (bars, sidebars, sheets, menus). Liquid Glass and its imitations belong only to the floating layer; standard blur may separate regions inside content. Never translucency on translucency.
- Colour budget: tint no more than two primary actions on a screen; labels on glass monochrome over colourful content; brand colour in the content layer.
- Scroll edges fade where content meets a bar, with no hard divider or opaque band. A modal task dims the background; a non-blocking panel separates without a scrim.
- Required fallbacks: Reduce Transparency gives opaque surfaces, Increase Contrast stronger fills and borders, Reduce Motion no morphing.

Variants, colour rules and the checklist: [materials.md](materials.md).

## Type and colour

- The system font for interface text unless there is a reason; brand type in display text, content and moments.
- Tracking per size: negative on large display text, near 0 on body, slightly positive on small text. Leading runs inverse to size.
- Hierarchy from size, weight and leading together; few typefaces on a clear scale; emphasis by weight.
- Text follows the person's size setting, and the layout survives the largest size (aim for 200 percent) with its hierarchy intact.
- One colour means one thing. Colours are semantic tokens that work in light, dark and increased contrast; system colour values are never hard-coded.
- Follow the system appearance by default. Native Apple apps offer no in-app appearance switch; on the web a remembered override is fine.
- Icons share one visual language, match the weight of adjacent text, and carry an accessible label.

## Accessibility floor

Failures here are Critical. Units: Apple pt, Android dp and sp, CSS px.

| | iPhone, iPad | Mac | Android | Web, Electron, Tauri |
| --- | --- | --- | --- | --- |
| Body text | 17 pt default, 11 pt min | 13 pt default, 10 pt min | 14 to 16 sp, every size in sp | 16 px, sizes in rem |
| Hit target | 44x44 pt default, 28x28 min | 28x28 pt default, 20x20 min | 48x48 dp | 24x24 px min (WCAG 2.5.8 AA), 44x44 for touch (2.5.5) |
| Text scaling | Dynamic Type | System text size | Font scale to 200% | Zoom to 200% (1.4.4), reflow at 320 px (1.4.10) |
| Screen reader | VoiceOver | VoiceOver | TalkBack | Semantic HTML, ARIA |

- Contrast, WCAG AA on every platform: text 4.5:1; large text 3:1, where large means 24 CSS px regular or 18.66 CSS px bold (18 pt, or 14 pt bold). Apple's Accessibility Inspector table passes bold text of any size at 3:1, looser than the WCAG it cites: apply WCAG. Control edges, focus rings and meaningful icons 3:1 (1.4.11). Compute every ratio from real colour values, never from a screenshot.
- Nothing by colour alone; every icon-only control has a label; a full keyboard path with visible focus on desktop and web.
- Motion never carries meaning alone, and nothing flashes more than three times a second.

## Interaction and writing

- Feedback comes as status, completion, warning or error, shown in the interface. Alerts are rare, never on launch, never for an undoable action.
- Loading: something appears at once, people keep working, progress is determinate when it can be.
- Undo beats confirmation; a destructive, irreversible action gets a warning and a Cancel.
- A modal view holds one short task and an obvious way out.
- Data entry: choices over typing, values the system already knows, validation as each field is finished, never a prefilled password.
- Wayfinding: every screen answers where am I, where can I go, what is here, how do I get out.
- Mapping: a control sits near what it affects; one that needs a label to explain its mapping is mapped badly.
- Labels say what happens ("Save changes", not "Submit"), and an action keeps its name through the flow ("Publish" yields "Published"). Navigation names its contents ("Library"), not an umbrella ("Home").
- Errors say what went wrong and how to fix it, without apology; empty states invite the next action; names come from the person's world, not the system's.
- Capitalisation is one rule per element type, applied consistently. Apple: title style on button, menu, tab and column labels, sentence style on messages. Material, Windows and most web systems: sentence case throughout. Two styles within one element type is a finding.

## Quick reference

Values the sections above do not spell out.

| Need | Value |
| --- | --- |
| Spring for stiffness APIs (mass 1) | stiffness (2π / response)², damping 4π × ratio / response |
| Flick landing point | current + (v / 1000) × d / (1 - d), d about 0.998 |
| Reverse or commit at release | the sign of the velocity, not the position |
| Display tracking | about -0.02 em; body near 0 |
