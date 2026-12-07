# Materials and depth

Read when a design uses glass, blur, frosted or translucent surfaces, or layers surfaces for depth, on any platform. The rules restate, in our words, Apple's guidance on Liquid Glass and the standard materials; cite Apple's own pages, opened this session: [Materials](https://developer.apple.com/design/human-interface-guidelines/materials), [Color](https://developer.apple.com/design/human-interface-guidelines/color), [Layout](https://developer.apple.com/design/human-interface-guidelines/layout), [Branding](https://developer.apple.com/design/human-interface-guidelines/branding), [Buttons](https://developer.apple.com/design/human-interface-guidelines/buttons). Numbers marked "starting point" are practical defaults, not Apple's.

## Two layers

- Content layer: text, images, media, lists, app backgrounds. It may use standard materials (blur, vibrancy, frosted panels) to separate regions. It never uses Liquid Glass or an imitation of it.
- Control layer: tab bars, toolbars, navigation bars, sidebars, sheets, popovers, menus and alerts that float above the content. Liquid Glass belongs here and nowhere else.
- One exception: a control inside content that is being manipulated right now (a slider thumb, a toggle knob) may take on a glass look for the duration of the touch, to show it is live.
- Content runs full bleed under the control layer, behind sidebars, toolbars and tab bars, so the glass has something to read through.

Standard blur in the content layer is allowed. A review finding is glass (the refractive, floating-control material or its imitation) on cards, list rows or backgrounds, not blur as such.

## Restraint

- System bars, sheets and controls pick up the material on their own. On custom controls, use it only for the few that matter most; glass on many custom controls pulls attention away from the content it frames.
- Never glass on glass. Neighbouring glass shapes go in one grouping container so they merge and morph together instead of stacking.
- The direction is fewer toolbar backgrounds and fewer tinted controls, not more.

## Regular or clear

| Variant | Behaviour | When |
| --- | --- | --- |
| Regular | Softens what lies beneath and shifts its brightness toward legibility; scroll edges soften content further | The default. Any surface that carries text (sidebars, popovers, alerts) or sits over a busy or unpredictable background |
| Clear | Nearly transparent; the content beneath stays the main thing | Only controls floating over photos, video and other rich media |

- Clear glass over bright media gets a dark dimming layer underneath; Apple's figure is about 35 percent. Over dark footage, or under system media controls that already darken the picture, skip it.
- The system alters both variants when someone chooses a different glass style in Settings, or switches on Reduce Transparency or Increase Contrast. Check each of those states instead of overriding them.

## Colour on glass

- Glass has no colour of its own; it takes the colour of whatever is beneath. Labels and symbols on it are monochrome by default, dark over light content and light over dark. Small elements (toolbars, tab bars) flip between light and dark with the content; large ones (sidebars) are more opaque so their own content stays legible.
- Colour budget: tint no more than two primary actions on a screen, and never a whole row. Colour the button's fill, not its label or symbol, the way the system marks Done.
- Over colourful content keep bar labels monochrome, or use an accent clearly different from the content's colours. Do not give bar labels the same hue as the content background beneath them.
- Brand colour sits on primary actions and status (an unread badge, the selected tab) only. To show more brand, put it in the content layer, where it passes beneath the glass and tints it from below. When the content itself is mostly black, white and grey, the brand colour can serve as the accent.
- Check legibility at the resting state (the top of a scrolled list), not only mid-scroll: colourful content that scrolls under later must not make the bar unreadable.

## Standard materials

- Choose a material by its role, not by the tint it happens to show; system settings change the tint. Thicker materials give text and fine detail more contrast; thinner ones keep more of the surroundings visible.
- Text on a material uses the platform's vibrant or high-contrast label colours and a slightly heavier weight than on a solid surface. Avoid the faintest label level on the thinnest materials. Put saturated colour on a solid layer, not on the translucent foreground.
- Material weight encodes hierarchy: heavier materials separate structural regions, lighter ones draw attention to interactive elements. Bigger surfaces read thicker: more blur and a deeper shadow than small chips.
- Never stack a light translucent surface on another; legibility collapses.
- Dim to focus, separate to keep flow. A modal task dims and pushes back the background; a non-blocking panel separates by offset and material without a scrim. Stacked sheets dim each parent further.
- Scroll edge: a soft band of blur and fade where content meets a floating bar, and only where they overlap. Not a hard 1 px divider, and not a solid or half-solid fill laid behind the bar that replaces the glass.
- Materialise: a glass surface arrives by animating blur and scale together, not by an opacity fade alone.

Platform names: iOS and iPadOS offer ultra-thin, thin, regular and thick materials with vibrancy levels for labels, fills and separators; macOS offers purpose-named materials (sidebar, menu, popover, window background) with behind-window and within-window blending.

## Fallbacks, required on every platform

- Reduce Transparency: an opaque surface in the same role colour, no blur.
- Increase Contrast: a stronger fill, a defined border, higher-contrast labels.
- Reduce Motion: no morphing, refraction or materialise animation; cross-fade.
- Targets keep the platform minimum from the accessibility floor in [principles.md](principles.md); glass never shrinks a hit region.

## Off Apple platforms

Glass is Apple's look; elsewhere follow the platform.

- Web and webviews: the CSS approximation and the preference queries are in `web.md`.
- Android: Material does not use glass. Prefer opaque or tonal surfaces and a scrim under modal sheets (`android.md`).
- Windows: Mica for long-lived backgrounds, Acrylic for transient surfaces; both are system materials (`desktop.md`).
- Flutter: `BackdropFilter` with `ImageFilter.blur` inside a `ClipRRect`, a translucent `DecoratedBox` and a 1 px light border on top. Flutter exposes no reduce-transparency signal: fall back to opaque surfaces when `MediaQuery.highContrastOf` is true, or add a setting inside the app. Before hand-building a glass bar, see whether the project's Flutter release already renders Cupertino bars in the current system style.
- React Native: `BlurView` from `expo-blur` or `@react-native-community/blur` with a translucent overlay; read `AccessibilityInfo.isReduceTransparencyEnabled()` on iOS and switch to opaque bars. On Android use an opaque or lightly translucent bar instead.

Starting points for an imitation (from dickwu/apple-design-skill, not Apple): regular blur 20 to 40 px with a 60 to 80 percent white or black fill; clear blur 8 to 16 px with a 20 to 40 percent fill; saturation 1.2 to 1.5 times; a 1 px translucent highlight edge; label colour switched by the luminance beneath. Every frame that moves under a blur costs GPU time, so limit glass to a few small regions.

## Review checklist

1. Layer: glass only on floating controls. Flag glass on a background, card, row or any other content container; plain blur inside content is fine.
2. Restraint: tally the hand-made glass surfaces; flag any beyond the handful of key controls, and any glass layered on glass.
3. Variant: regular for text-heavy surfaces and busy backgrounds; clear only over media, with dimming considered when the media is bright.
4. Colour budget: two tinted primary actions on a screen at most; labels monochrome over colourful content; brand colour off every other control; legible at the resting scroll position.
5. Fallbacks: Reduce Transparency, Increase Contrast and Reduce Motion each answered.
6. Scroll edge: content fades where it meets a bar; no solid band painted under the bar.
7. Targets: no hit region below the platform minimum.
