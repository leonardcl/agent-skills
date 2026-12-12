# Web: values and code

Read when the work runs in a browser or a webview: a site, a web app, a PWA, or the content of an Electron or Tauri window. The rules are in [principles.md](principles.md); this file maps them to CSS, Pointer Events and spring libraries. Phone-browser quirks (viewport height, input zoom, tap highlight, safe areas): [mobile interactions](../../mobile-interactions/SKILL.md). One transition end to end: [interaction motion](../../interaction-motion/SKILL.md).

Most of this file comes from Emil Kowalski's apple-design skill, which translated Apple's WWDC talks (chiefly Designing Fluid Interfaces, 2018) to the web; the two drag-follower rules under Direct manipulation are rewritten from his gestures skill (emilkowalski/skill at commit `8191efe`, MIT).

## Response

Feedback lives on the press, and it is instant:

```css
.button:active {
  transform: scale(0.97);
  transition: transform 100ms ease-out;
}
```

- Show the pressed state on `pointerdown` or `:active`, never only on `click`.
- The old 300 ms tap delay is gone in current mobile browsers when the page has `<meta name="viewport" content="width=device-width, initial-scale=1">`. A page without that tag still waits for a possible double-tap zoom; `touch-action: manipulation` on a control also removes the wait there.
- The delays left are your own: debounces, artificial timers, waits for a transition to end before input is accepted. Each one on the input path needs a reason.
- During a drag, slider or drawer, update the UI on every `pointermove`, not only when the gesture ends.

## Direct manipulation

```js
el.addEventListener('pointerdown', (e) => {
  el.setPointerCapture(e.pointerId);                           // keep tracking outside the element
  const grabOffset = e.clientY - el.getBoundingClientRect().top; // respect where they grabbed
  // record { y, t } on each pointermove for the last ~100 ms: release velocity comes from it
});
```

- Set `touch-action: none` on the dragged element (or `pan-y` when the drag is horizontal), or the browser scrolls instead of sending pointer moves.
- Track a short history of positions and timestamps; the current point alone gives no velocity.
- Followers read the drag value: in Motion, `useTransform(y, [0, sheetHeight], [1, 0])` drives the scrim's opacity from the sheet's offset; by hand, write both in the same `pointermove` handler.
- While the pointer is down, the dragged element has no CSS `transition`; with one, each move eases toward the pointer and the element lags behind it. Mark the element on `pointerdown` and clear the mark on `pointerup`, `pointercancel` and `lostpointercapture`, so transitions return after an interrupted drag (a class, or the attribute your drawer library sets during a drag), and turn the transition off on that mark. The release animation takes over when the pointer lifts.

## Springs

Apple describes a spring with two parameters: damping ratio (1.0 settles with no overshoot, lower values bounce) and response (seconds to reach the target; not a duration, since a spring has none).

Values from Designing Fluid Interfaces:

| Interaction | Damping | Response |
| --- | --- | --- |
| Move or reposition (picture-in-picture) | 1.0 | 0.4 |
| Rotation | 0.8 | 0.4 |
| Drawer or sheet | 0.8 | 0.3 |

Motion (motion.dev, formerly Framer Motion) takes `bounce` and `duration`, which map closely to damping and response:

```js
import { animate } from 'motion';

// Default: critically damped, no overshoot
animate(el, { y: 0 }, { type: 'spring', bounce: 0, duration: 0.4 });

// After a flick only: a little bounce, carrying the release velocity (px/s)
animate(el, { y: target }, { type: 'spring', bounce: 0.2, duration: 0.4, velocity: releaseVelocity });
```

Libraries that take physical parameters (react-spring, Motion's `stiffness` and `damping`, mass 1): stiffness = (2π / response)², damping = 4π × ratio / response. Response 0.4 s at ratio 1.0 gives stiffness about 247 and damping about 31.

## Interruption

- Start every new animation from the presented value: read the element's live transform, not its logical target.
- Use a library that retargets from the current value and keeps velocity (Motion, react-spring). CSS transitions and `@keyframes` drop velocity when interrupted, so keep them off anything a gesture drives.
- When a gesture reverses, blend velocity instead of replacing one animation with another; a hard swap is a visible velocity wall.
- Animate X and Y as two independent springs; one spring on the 2D distance desyncs when the axes move at different speeds.
- Never disable pointer events during a transition.

## Velocity handoff and projection

At release, start the spring at the finger's velocity. APIs that want relative velocity take it normalised by the remaining distance:

```
relativeVelocity = gestureVelocity / (targetValue - currentValue)
```

Element at y=50, target y=150, finger at 50 px/s: initial velocity 0.5. Motion takes absolute px/s directly.

Pick the target from where the gesture is going, the way scroll deceleration does (Apple's sample code for Designing Fluid Interfaces):

```js
// decelerationRate ≈ 0.998 for normal scroll feel, 0.99 for snappier
function project(initialVelocity /* px/s */, decelerationRate = 0.998) {
  return (initialVelocity / 1000) * decelerationRate / (1 - decelerationRate);
}

const projectedEndpoint = currentPosition + project(releaseVelocity);
const target = nearestSnapPoint(projectedEndpoint);
animateSpringTo(target, { velocity: releaseVelocity });
```

The textbook `v² / (2 · decel)` is not what Apple ships; use the exponential form above. Decide reverse versus commit from the sign of the velocity, not the position. Vaul (sheets) and Embla (carousels) behave this way out of the box.

## Rubber-banding

```js
// The further past the bound, the less the element follows
function rubberband(overshoot, dimension, constant = 0.55) {
  return (overshoot * dimension * constant) / (dimension + constant * Math.abs(overshoot));
}
```

## Gestures

- Tap: highlight on `pointerdown`, commit on `pointerup`; about 10 px of slop around the target; dragging away cancels, dragging back re-arms.
- Drag or swipe: about 10 px of movement before committing to a direction, then track 1:1.
- Track every plausible gesture from the first move and cancel the losers once intent is clear. Avoid libraries that report only a final `swipeleft`-style event; they throw away the continuous tracking feedback needs.
- Double-tap detection delays every single tap; pay it only where double-tap exists.

## Frames

- `requestAnimationFrame` is the display clock. Animate `transform` and `opacity`; set `will-change` only when motion is imminent and remove it after.
- Keep the per-frame jump small enough to avoid strobing; for very fast motion a slight stretch or blur reads better than a sharp streak.
- Origin: `transform-origin` on menus and popovers points at the trigger. Mirror the easing on reversible transitions so the return path matches the outbound one.

## Materials

```css
.toolbar {
  background: rgb(255 255 255 / 0.72);
  -webkit-backdrop-filter: blur(20px) saturate(180%); /* older Safari needs the prefix */
  backdrop-filter: blur(20px) saturate(180%);
  border-top: 1px solid rgb(255 255 255 / 0.4);      /* light catching the edge */
}
@supports not ((backdrop-filter: blur(1px)) or (-webkit-backdrop-filter: blur(1px))) {
  .toolbar { background: rgb(255 255 255 / 0.96); }
}
```

- Content scrolls under the bar; fade the scroll edge with a gradient `mask-image` band where content meets it, not a 1 px border.
- `backdrop-filter` over moving content costs GPU time on every frame: few and small regions.
- Rules and the checklist: `materials.md`.

## User preferences

| Query | Answer it with | Support |
| --- | --- | --- |
| `prefers-reduced-motion: reduce` | Cross-fades or cuts instead of slides, springs and parallax; no overshoot; keep opacity and colour feedback | Every current engine |
| `prefers-contrast: more` | Near-solid fills, defined borders, stronger text | Every current engine |
| `prefers-reduced-transparency: reduce` | Opaque surfaces, no blur | Chromium only (Chrome and Edge 118+, Electron, WebView2); Firefox kept it behind a flag and Safari and WKWebView had not shipped it as of 2025. Check caniuse or MDN before relying on it |
| `prefers-color-scheme` | Both appearances | Every engine |
| `forced-colors: active` | System colours, borders kept, no meaning carried by background images | Chromium and Firefox (Windows contrast themes) |

Because `prefers-reduced-transparency` is missing in Safari, the default glass must already be legible without it. In Tauri on macOS read the system setting natively and pass it to the page (`desktop.md`).

```css
@media (prefers-reduced-motion: reduce) {
  .sheet { transition: opacity 200ms ease; transform: none !important; }
}
@media (prefers-reduced-transparency: reduce) {
  .toolbar { background: Canvas; backdrop-filter: none; -webkit-backdrop-filter: none; }
}
```

Appearance: follow `prefers-color-scheme` by default and set `color-scheme: light dark` so form controls and scrollbars match. A site-level light/dark override is fine on the web (Apple's no-switch rule is for native Apple apps): remember the choice and apply it before first paint so the page does not flash. Ease theme changes instead of jumping brightness.

## Haptics and sound

- The Vibration API works in Chrome and Firefox on Android; Safari on iOS has none. Treat web haptics as Android-only garnish and never carry meaning by vibration alone.
- Fire sound, haptic and visual from the same event handler, on the same frame; never wait for `transitionend` to play the sound.

## Type

```css
:root { font: 100%/1.5 system-ui, sans-serif; }   /* body: system font, comfortable leading */

.display {
  font-size: clamp(2rem, 5vw, 4rem);
  line-height: 1.05;          /* tight leading for large text */
  letter-spacing: -0.02em;    /* negative tracking as it grows */
  font-optical-sizing: auto;
}
```

- Sizes and spacing in `rem` and `em`, so the browser's text-size setting scales the layout with the text; never a pixel root font size.
- Tracking per size step, never one `letter-spacing` for all sizes.

## WCAG criteria to cite

1.4.3 contrast 4.5:1 (3:1 at 24 px, or 18.66 px bold); 1.4.11 non-text contrast 3:1; 1.4.4 resize text to 200 percent; 1.4.10 reflow at 320 CSS px; 1.4.12 text spacing; 2.4.7 focus visible; 2.4.11 focus not obscured; 2.5.8 target size 24 by 24 CSS px (AA); 2.5.5 target size 44 by 44 CSS px (AAA); 2.3.1 three flashes; 2.2.2 pause, stop, hide for motion that starts on its own.
