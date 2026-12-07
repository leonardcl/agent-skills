# Design heritage

Adapted from `references/heritage.md` in Peilin Wu's apple-design-skill (github.com/dickwu/apple-design-skill, commit `f3379ac`, MIT), which summarises Apple's archived Human Interface Guidelines, 1980 to 2014 (the Lisa standards through the iOS 7 and OS X Yosemite editions), in its own words. Our changes: citations point at Apple's live pages instead of a local copy, and the principles are read as cross-platform.

Read it to explain why a current rule exists, to settle a conflict between two current rules, or for a retro or heritage-inspired design. Current guidance always wins: Apple's live Human Interface Guidelines on Apple platforms, the platform's own guidance elsewhere.

Apple's principles have been rewritten many times, but the same dozen ideas run through every edition. When a design feels wrong and no current rule names the problem, the cause is usually one of these. They hold on any platform; only the superseded-advice table is Apple-specific.

## How to cite it

- Cite the current page first (Apple pages live at `https://developer.apple.com/design/human-interface-guidelines/<page>`). Use this file for the reasoning behind it, cited as `heritage.md › <Heading>`, and name the edition, for example "a rule since the 1992 Macintosh HIG".
- Never present a historical rule as current guidance. If it contradicts a current page, the page wins; see Superseded advice.
- Nothing here is quoted at length. For Apple's exact wording, the archived editions are collected in the community archive `apple-human-interface-guidelines` on GitHub (PDF and EPUB); the edition names below match its file names.

## The editions

| Era | Edition | What it added to the canon |
| --- | --- | --- |
| 1980 to 1986 | Lisa UI Standards and Guidelines; Apple II and IIe guidelines; HIG drafts | Menus, windows and dialogs as a shared vocabulary across applications |
| 1987 | Apple Human Interface Guidelines: The Apple Desktop Interface | The first published philosophy: metaphors from the real world, consistency, WYSIWYG, forgiveness, simplicity, clarity, modelessness |
| 1992, 1995 | Macintosh Human Interface Guidelines | The canonical eleven principles (below), plus knowledge of your audience and accessibility |
| 1993 | NeXTSTEP User Interface Guidelines, Release 3 | Four principles: consistency, user control of the workspace, naturalness, mouse-first input; when an app may act for the user |
| 1996 | Newton 2.0 User Interface Guidelines | The first handheld edition: keep applications simple, use the built-in apps' patterns, enter data once |
| 1996, 1997 | Mac OS 8 Human Interface Guidelines | The Platinum appearance and the Appearance Manager |
| 2000 to 2002 | Adopting the Aqua Interface; Aqua Human Interface Guidelines | The eleven principles carried into Mac OS X; Aqua controls, sheets, the Dock |
| 2004 to 2009 | Apple Human Interface Guidelines | Characteristics of great software (performance, ease of use, appearance, reliability, adaptability, interoperability, mobility); mental models; explicit and implied actions; the 80 percent solution |
| 2008 to 2011 | iPhone, iPad and iOS Human Interface Guidelines; iPhone guidelines for web applications | The first touch rules: focus on the primary task, start instantly, always be prepared to stop, minimise input |
| 2012 to 2014 | OS X Human Interface Guidelines; iOS Human Interface Guidelines (iOS 7) | Deference, clarity and depth; the principles restated for touch and for Yosemite |

## The classic principles

Each entry lists the editions that stated it, what it asks of a design, the current principle it lives on in (Apple's Design principles page, plus the topic page), and the question to ask in a review.

### Metaphors and mental models

Since 1987; mental models from 2004. Borrow what people already know about the world or other software so the interface explains itself. A metaphor suggests a use without limiting it: a folder on screen holds more than a paper one, and the Trash is not as small as a wastebasket. The 2009 and 2014 editions add the mental model: learn how people already think about the task, build on it and extend it, without treating it as a blueprint.

- Lives on in: Familiarity.
- Ask: what does a person expect this object to do from what it looks like or is called, and does it do that? Does the metaphor impose a real-world limit the software does not need?

### Direct manipulation

Since 1992. The object stays visible while people act on it, and the result shows on it at once. On touch (2014 iOS) this becomes gestures on the content itself rather than separate controls beside it.

- Lives on in: Agency; the Gestures and Drag and drop pages.
- Ask: can people act on the thing itself, or only through a form about the thing? Does the result appear on the object immediately?

### See-and-point; explicit and implied actions

1992 to 2002 as see-and-point; 2004 to 2014 as explicit and implied actions. People choose from what they can see instead of recalling commands. Two paradigms: select an object and pick an action from a visible list (explicit), or drag an object onto something that implies the action (implied). Implied actions work only when people recognise both objects and can predict the result before letting go.

- Lives on in: Familiarity; the Menus, Context menus and The menu bar pages.
- Ask: does every gesture or drag have an explicit, visible equivalent? Is the outcome of an implied action previewed before it is committed?

### Consistency

In every edition. Consistency lets people carry skills from one app, or one screen, to the next. The 1992 and 2014 editions ask the same four questions, still the best consistency checklist:

1. Is it consistent with the platform's standards?
2. Is it consistent within itself: terms, icons, placement, behaviour?
3. Is it consistent with its own earlier versions?
4. Is it consistent with people's expectations, the hardest of the four?

The 2014 OS X edition adds the counterweight: consistency does not mean copying other apps, only not forcing people to relearn something for no reason except being different.

- Lives on in: Familiarity; the Branding page.
- Ask: all four questions. A failure on question 2 is usually a finding; on question 4 it is usually the biggest one.

### WYSIWYG and discoverability

1987 to 2009 as WYSIWYG; 2009 and 2014 as discoverability. Do not hide features behind abstract commands. People should find every feature; when something must be hidden at first, leave a visible cue to where it is (progressive disclosure, a "stepped" interface in 1992). What is on screen should match what people get, printed, exported or shared. Anything clickable has to look clickable.

- Lives on in: Simplicity (hierarchy) and Familiarity (clear feedback).
- Ask: is any feature reachable only through a gesture, a long press or a hover that nothing on screen hints at? Does the preview match the output?

### User control

In every edition. People, not the software, start and steer actions. The software may suggest and warn but should not take the decision away. NeXTSTEP (1993) adds the rule for acting on someone's behalf: only to save them a step, only with the result they would have produced, and when in doubt, do not. The 2014 editions add that people expect to cancel before an operation starts, confirm a destructive one, and stop one that is running.

- Lives on in: Agency; Responsibility.
- Ask: does anything happen that the person did not start: autoplay, auto-advance, automatic posting, an AI action? Can every long operation be stopped?

### Feedback and dialog

In every edition; "feedback and communication" from 2004. Acknowledge every action at once, say how long waits will take, say why something cannot be done and what to do instead, and write messages people understand. The 1992 edition's example of a useless error, a crash ID with no cause, remains the best test for error copy. The 2014 OS X edition frames feedback as a continuous conversation and uses animation to show where things go (a window minimising into the Dock).

- Lives on in: Familiarity; the Feedback, Loading and Writing pages.
- Ask: after each tap or click, what changes within a tenth of a second? Does every error name the cause and the fix?

### Forgiveness

In every edition. Most actions can be undone, so people explore without fear; warn before the few that cannot be. The 1992 edition adds a diagnostic that still holds: frequent alerts are a sign the design is wrong, because clear options and timely feedback make errors rare. The 2014 OS X edition adds deferring the commit: let people edit freely and write the change only when they choose.

- Lives on in: Agency; the Undo and redo and Alerts pages.
- Ask: count the confirmation dialogs. Each one guarding an undoable action is a finding; undo is the better answer.

### Perceived stability

1992 to 2009. People need fixed reference points: a finite set of objects and actions, and elements that stay where they were put. Unavailable commands are dimmed, not removed, so the layout does not shift and people learn what exists. Arrangements people make persist until they change them.

- Lives on in: Flexibility (preserve a person's context); the Menus and Layout pages.
- Ask: do menus, toolbars or tabs change shape depending on state? Does the app remember window positions, scroll positions and sort orders?

### Aesthetic integrity

Since 1992. The 1992 edition meant well-organised, uncluttered graphics, no arbitrary symbols, and standard elements that keep their meaning (a checkbox is never a radio button). The 2014 editions redefine it: not beauty or a particular style, but whether appearance and behaviour send one coherent message about the app's purpose. A serious tool stays quiet; a game may be spectacular.

- Lives on in: Craft; Delight (delight is not decoration).
- Ask: does the visual tone match the job? Is any standard control restyled until its meaning changes?

### Modelessness

1987 to 2009. Avoid modes that lock people into one operation. The 1992 edition lists the acceptable ones, still a good test:

- Long-term modes, such as an app being in editing versus viewing.
- Spring-loaded modes that last only while a key or button is held.
- Alerts that must be resolved, kept to a minimum.
- Modes that mirror a real-world modal situation, such as picking a drawing tool.
- Modes that change attributes, not behaviour, such as bold while typing.

Any mode needs a clear indicator near the affected object and an easy way out. NeXTSTEP (1993) puts it as: freely chosen, easy to leave, visually apparent, user in control.

- Lives on in: Agency; the Modality page.
- Ask: which states change what the same tap or key does? Is each visibly marked, and is the exit one step away?

### Knowledge of your audience, accessibility and reliability

Since 1992; reliability from 2004. Design for observed people, not imagined ones: write scenarios, watch real work, test with people who match the audience. Plan for people who differ from the "average" user in age, ability, language and culture from the start, not at the end. Earn trust by protecting data: predictable behaviour, no silent data loss on import or export, graceful handling of failures such as a dropped network.

- Lives on in: Purpose, Flexibility, Responsibility and Craft.
- Ask: who was this tested with? What happens to unsaved work when the network drops or the app is killed?

### Deference, clarity and depth

2013 and 2014 (iOS 7). The interface helps people understand and use the content but never competes with it; text is legible at every size and ornament is subtle; layers and realistic motion explain the hierarchy. The redesign method that came with it is still useful: strip the interface to its core function, then restore details and embellishments with care, never gratuitously.

- Lives on in: Simplicity and Craft; the Materials page (the same idea rebuilt as a glass control layer over content, see `materials.md`).
- Ask: remove every embellishment in your head. Which ones earn their way back?

## Rules of thumb the editions repeat

Each appears in more than one edition, and each still produces real findings:

- Frequent alerts mean a design problem (1992, 1995). Fix the flow, not the copy.
- Dim, do not hide, unavailable commands (1992 to 2009). Hidden commands make people doubt the feature exists.
- If in doubt, do not act for the user (1993). Automation must match what the person would have done.
- Design for the 80 percent (2009 Mac, 2011 iOS). Ship the defaults most people want; leave out features only a handful need, or most need only once; avoid the feature cascade.
- Start instantly and restore state (2008 to 2014 iOS). No splash, no About screen, no setup questions the system can answer, and the last place people were when they come back.
- Always be prepared to stop (2008 to 2014 iOS). Save early and often; never quit the app programmatically, which looks like a crash.
- Balance input against payoff (2011 iOS). Every field people fill in should visibly buy them something; prefer choosing to typing, and reading from the system to asking.
- Give people a logical path (2011 iOS). Show where they are and how to get back.
- A metaphor suggests, it does not limit (1992 to 2014). Keep the familiarity, drop the physical constraint.
- Keyboard alternatives are optional, visible controls are not (1993). Every shortcut needs an on-screen equivalent; the reverse does not hold.

## Superseded advice

Apple-specific. Do not cite these as current; each was replaced for a reason. A design that follows one may look dated, and the current page explains what replaced it.

| Then | Now | Current page |
| --- | --- | --- |
| Realistic textures, bevels and gradients to make controls look physical (Aqua 2001 to iOS 6) | Content first; controls recede, depth comes from layers and motion | Materials |
| Put the most important information and controls at the top (2011 iOS) | Important controls mid-screen or lower for reach; bars may move with the device | Layout; Designing for iPhone Duo |
| The mouse is the primary input; the keyboard is for text (1993) | Every input counts: touch, pointer, keyboard, voice, Pencil | Design principles (Flexibility); Keyboards |
| An alert box is the standard warning (1992) | Feedback lives in the interface; alerts are rare and undo replaces most confirmations | Alerts; Feedback |
| Hide the file system on iOS (2011 iOS) | A Files app and document browsers exist; follow file management guidance | File management |
| A launch image that mimics the first screen, fixed screen sizes, fixed orientations | Launch screens, size classes and layouts keyed to available space | Launching; Layout |
| One look per era (Platinum, Aqua, brushed metal, iOS 7 flat) | Light and dark appearances, increased contrast, system materials | Dark Mode; Color |

## Retro and heritage-inspired designs

When someone asks for a retro Mac or classic iOS look, treat the era as the brand layer and keep the current platform underneath it.

1. Name the era and its defining traits: the 1-bit black-and-white desktop of the 1980s (1987 edition); Mac OS 8's grayscale Platinum appearance (1997); NeXTSTEP's gray bevelled panels (1993); Aqua's glossy controls (2000 to 2002); the brushed-metal windows the 2004 to 2009 Mac editions reserved for certain apps; the textured realism of early iOS (2008 to 2012).
2. Borrow identity, not behaviour. Era colours, type, iconography and one signature element carry the look (Apple's Branding page). Navigation, controls and gestures stay current, with familiar sizing, placement and behaviour.
3. Keep the modern floor: text scaling, 4.5:1 contrast, platform touch targets, both appearances, reduced motion and screen-reader labels (the accessibility floor in [principles.md](principles.md)). A 1-bit palette passes contrast; tiny bitmap type at a fixed size fails text scaling.
4. Check the edition you imitate. The archived edition for that era shows what its own designers considered correct: a faithful retro design follows that edition's rules for spacing and hierarchy, not a caricature of its surface.
