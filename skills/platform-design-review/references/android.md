# Android

Read when the build runs on Android (Jetpack Compose or Views) or when reviewing the Android side of a Flutter or React Native app. On Android, Familiarity means Material 3 conventions: carry Apple's principles, not Apple's widgets. Open the live page before citing a number: m3.material.io for design, developer.android.com for the platform.

## Conventions

- Top-level navigation: a navigation bar with three to five destinations at compact width, a navigation rail at medium and expanded widths, a navigation drawer when there are many destinations. Not an iOS-styled tab bar.
- Back is the system's: the back gesture and button always work, and the app supports predictive back (`BackHandler` or `OnBackPressedDispatcher`), which newer target SDKs turn on by default. The top app bar shows an Up arrow for hierarchy, never an iOS-style "Back" text label.
- The primary action of a screen may be a floating action button; other actions sit in the top app bar or an overflow menu.
- Edge-to-edge: apps targeting Android 15 (API 35) draw behind the system bars. Handle insets (`WindowInsets`, `Modifier.safeDrawingPadding()`), so content never hides under the status bar, the gesture bar or a cutout.
- Layout keys off window size classes (compact under 600 dp, medium 600 to 839 dp, expanded 840 dp and up), never the device model. Foldables and tablets get list-detail layouts.
- Sheets: modal or standard bottom sheets with a drag handle; dialogs for short decisions.
- Sentence case for every label, button and title.
- Colour comes in Material roles (`MaterialTheme.colorScheme`: primary, onPrimary, surface, surfaceContainer and so on). Dynamic colour from the wallpaper is optional; a brand scheme may replace it but keeps the roles. Elevation shows as tonal surface colour more than shadow.

## Materials

Material does not use glass. Prefer opaque or tonal surfaces and a scrim under modal sheets. Compose `Modifier.blur` blurs the composable itself, not what is behind it; a true backdrop blur exists only for windows (`Window.setBackgroundBlurRadius`, API 31+) or through a third-party library, and it costs GPU time. When a shared design calls for glass, use a tonal or lightly translucent bar on Android.

## Motion

- Compose `spring(dampingRatio, stiffness)`: `Spring.DampingRatioNoBouncy` (1.0) matches Apple's default and `Spring.DampingRatioLowBouncy` (0.75) is close to Apple's 0.8. Convert Apple's response to stiffness with stiffness = (2π / response)²: 0.3 s gives about 440 (`Spring.StiffnessMediumLow` is 400), 0.4 s about 250 (`Spring.StiffnessLow` is 200).
- Material 3's current motion scheme is spring-based (`MaterialTheme.motionScheme` in Compose Material 3); use its tokens when the app should feel like the system.
- Interruption: `Animatable.animateTo` and the `animate*AsState` functions retarget from the current value and keep velocity.
- Velocity handoff and projection: `VelocityTracker` measures release velocity; pass it as `initialVelocity`. `splineBasedDecay(density).calculateTargetValue(...)` is Android's own fling projection; snap to the anchor nearest that value (`AnchoredDraggable` does both).
- The "Remove animations" accessibility setting sets the system animator duration scale to 0. Android has no separate reduce-motion flag: read it with `ValueAnimator.areAnimatorsEnabled()` and swap movement for fades or cuts.
- Haptics: `View.performHapticFeedback` with `HapticFeedbackConstants` (`CONFIRM`, `REJECT`, `CLOCK_TICK`, `KEYBOARD_TAP`) or Compose `LocalHapticFeedback`; they respect the user's haptic settings, a raw `Vibrator` does not.

## Accessibility

- Touch targets at least 48 by 48 dp; the visible element may be smaller inside that area. Material components in Compose enforce it (`minimumInteractiveComponentSize`).
- Text sizes in sp so the font-scale setting applies; test at the largest scale (Android 14 scales non-linearly up to 200 percent).
- Contrast by the WCAG ratios in [principles.md](principles.md); Accessibility Scanner flags failures on a running build.
- TalkBack: `contentDescription` on every icon-only control; Compose `semantics { }` with `heading()`, and `mergeDescendants` so a row reads as one item.
- Android 14 added a system contrast level (`UiModeManager.getContrast()`); Material colour schemes have medium- and high-contrast variants to answer it.
- Keyboard, D-pad and stylus reach every control on tablets, ChromeOS and foldables, with a visible focus indicator.

## Pages

m3.material.io: foundations (accessibility, layout and window size classes, content design), components (navigation bar, navigation rail, top app bar, bottom sheets), styles (colour roles, typography, motion). developer.android.com: accessibility, edge-to-edge, predictive back, Compose animation.
