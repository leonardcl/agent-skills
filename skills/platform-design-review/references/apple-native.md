# Apple platforms: iOS, iPadOS, macOS

Read when the build is native Apple (SwiftUI, UIKit, AppKit) or a review judges a screen against Apple's conventions. Apple revises its pages several times a year: open the page before citing it, and cite page and heading. Pages live at `https://developer.apple.com/design/human-interface-guidelines/<page>`; the slugs are in the last section.

The conventions below are our summary, adapted from lens 2 of Peilin Wu's apple-design-skill (dickwu/apple-design-skill, `f3379ac`, MIT).

## iPhone and iPad

- Top-level sections live in a tab bar; on iPad it may turn into a sidebar. Tabs move between sections and never run an action. Keep them few, always visible and enabled, with short labels and filled symbols; avoid a More tab. (`tab-bars`)
- Actions on the current view sit in the toolbar or navigation bar. The key action (Done, Send) gets the prominent style; overflow goes in a More menu; bars stay monochrome over colourful content. (`toolbars`)
- Search that matters gets a primary place: its own tab, or a field at the bottom when there is room. (`search-fields`)
- Sheets: one at a time, a grabber when resizable, swipe down to dismiss, a way out besides Done, and a medium detent considered for progressive disclosure. (`sheets`)
- Content respects safe areas and one-handed reach: important controls mid-screen or lower. Edge swipe back always works; list rows offer swipe actions. (`layout`, `gestures`)
- Layout follows size class, never the device model or idiom. iPhone Duo (two displays and a fold) adapts standard components and bars on its own; fixed widths, screen-size constants, custom bars drawn by Flutter or a webview, and content under the fold or camera do not. (`designing-for-iphone-duo`)
- Text uses Dynamic Type styles (`.body`, `.headline`), never fixed sizes, and the layout survives the largest accessibility sizes with little truncation.

## Mac

- Every command is reachable from the menu bar, toolbar items included. Standard shortcuts are kept; custom ones are few. (`the-menu-bar`, `keyboards`)
- Windows resize fluidly, use the system window controls at top left, and keep no critical information only in a bottom bar. (`windows`)
- Sidebars show at most two levels, can be hidden, and hold no critical action at the bottom. (`sidebars`)
- Settings open from the app menu (Command-comma) in a settings window with a fixed toolbar, for general, rarely changed options. (`settings`)
- Every interactive element has a hover state, pointer feedback and a comfortable hit region; objects have context menus; keyboard-only use works. (`pointing-devices`, `focus-and-selection`)

## Appearance and colour

- Light and dark come from the system setting. Apple's Dark Mode page asks native apps not to offer their own appearance switch.
- Use semantic system colours (`label`, `secondaryLabel`, `systemBackground` and their AppKit equivalents) and never hard-code their values. Custom colours need dark and high-contrast variants in the asset catalog.

## Liquid Glass in code

Rules: `materials.md`. System-provided bars, sheets, popovers and controls get the material automatically; reach for these APIs only on controls you draw yourself.

| Framework | Glass on a view | Grouping nearby shapes | Buttons |
| --- | --- | --- | --- |
| SwiftUI | `glassEffect(_:in:)`, variant `.regular` or `.clear`; `.tint(_:)` marks the primary action, `.interactive()` reacts to touch | `GlassEffectContainer` | `.buttonStyle(.glass)`, `.buttonStyle(.glassProminent)` |
| UIKit | `UIVisualEffectView` holding a `UIGlassEffect` | `UIGlassContainerEffect` | `UIButton.Configuration.glass()`, `.prominentGlass()` |
| AppKit | `NSGlassEffectView` | `NSGlassEffectContainerView` | |

The `Info.plist` key `UIDesignRequiresCompatibility` keeps the pre-glass look. Apple calls it a stopgap that stops working once the app builds against the version-27 SDKs; flag it High in a project that does.

Search code for: glass on list rows, cells, cards or backgrounds; nested glass with no container; `.clear` over text or plain backgrounds; tinted or prominent glass on more than two actions in a view; an opaque `toolbarBackground` or `UIBarAppearance` background under a bar; a hand-built bottom `HStack` where `TabView` or `.toolbar` would do; custom glass with no branch on Reduce Transparency.

## Motion, gestures and haptics

- SwiftUI `.spring(response:dampingFraction:)` takes Apple's two parameters directly; `.spring(duration:bounce:)`, `.smooth`, `.snappy` and `.bouncy` are presets. UIKit: `UIView.animate(springDuration:bounce:initialSpringVelocity:)`, or `UISpringTimingParameters(dampingRatio:initialVelocity:)` with `UIViewPropertyAnimator` for transitions that can be scrubbed, paused and reversed.
- Gesture velocity: `DragGesture.Value.velocity` and `predictedEndTranslation` (Apple's own projection) in SwiftUI; `UIPanGestureRecognizer.velocity(in:)` in UIKit.
- Haptics: `.sensoryFeedback(_:trigger:)` in SwiftUI; `UIImpactFeedbackGenerator`, `UISelectionFeedbackGenerator`, `UINotificationFeedbackGenerator` in UIKit, prepared just before the moment so they land on the same frame; Core Haptics for custom patterns. (`playing-haptics`)

## Accessibility settings to read

SwiftUI environment: `accessibilityReduceMotion`, `accessibilityReduceTransparency`, `colorSchemeContrast == .increased`, `accessibilityDifferentiateWithoutColor`, `dynamicTypeSize`. UIKit: `UIAccessibility.isReduceMotionEnabled`, `isReduceTransparencyEnabled`, `isDarkerSystemColorsEnabled`. Every custom glass, blur or motion effect branches on the matching one.

## Apple Pay

Treat as Critical: App Store Review Guideline 4.9 requires Apple's own buttons and marks, so a redraw blocks release. Findings: a hand-built button labelled "Apple Pay" or "Pay" with the Apple glyph (U+F8FF) or an icon-font Apple Pay glyph; an altered, recoloured or cropped mark; a translated or re-spaced name; a text-only Apple Pay option beside logos; a button hidden or greyed until options are chosen. Replace with `PayWithApplePayButton` (SwiftUI), `PKPaymentButton` (UIKit, AppKit), `<apple-pay-button>` or `-webkit-appearance: -apple-pay-button` (web), `ApplePayButton` from Flutter's `pay` package, or the payment SDK's native button in React Native. Web checkouts the app opens count. (`apple-pay`)

## Apple pages

Base `https://developer.apple.com/design/human-interface-guidelines/` plus: `design-principles`, `accessibility`, `typography`, `color`, `dark-mode`, `materials`, `layout`, `branding`, `writing`, `motion`, `icons`, `sf-symbols`, `app-icons`, `buttons`, `tab-bars`, `toolbars`, `sidebars`, `sheets`, `alerts`, `modality`, `menus`, `search-fields`, `gestures`, `feedback`, `loading`, `undo-and-redo`, `entering-data`, `onboarding`, `launching`, `privacy`, `generative-ai`, `playing-haptics`, `designing-for-ios`, `designing-for-ipados`, `designing-for-macos`, `designing-for-iphone-duo`, `windows`, `the-menu-bar`, `keyboards`, `settings`, `pointing-devices`, `focus-and-selection`, `widgets`, `live-activities`, `apple-pay`.

WWDC talks behind the motion and type rules: Designing Fluid Interfaces (2018), Designing Audio-Haptic Experiences (2017), The Details of UI Typography (2020), Principles of Great Design (2026).
