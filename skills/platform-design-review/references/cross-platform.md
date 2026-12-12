# Cross-platform vocabulary

Read when the app is not built with SwiftUI, UIKit or AppKit, or when one codebase ships to more than one platform. Speak the user's framework: `BottomNavigationBar` when they write Flutter, not `UITabBarController`. Adapted and extended from `references/cross-platform.md` in Peilin Wu's apple-design-skill (dickwu/apple-design-skill, `f3379ac`, MIT); the Cupertino and React Native colour names from its "Tokens per framework" section at `244c446`, rewritten.

## Vocabulary

| Apple says | Android (Material, Compose) | Web | Flutter / React Native | Electron, Tauri, Windows | Design meaning |
| --- | --- | --- | --- | --- | --- |
| iOS, iPadOS | Phone, tablet | Mobile web | Mobile, tablet | | Touch first, compact width, one-handed reach |
| macOS | ChromeOS, desktop mode | Desktop web | | Desktop | Pointer and keyboard, many windows, menus |
| System and semantic colours | Colour roles (`MaterialTheme.colorScheme`) | CSS custom properties, `light-dark()` | `ThemeData`, design tokens; Cupertino has the iOS roles (`CupertinoColors.label`, `CupertinoColors.systemGroupedBackground`); React Native's `PlatformColor('label')` resolves on iOS only, so Android gets its own palette. Check each name against the framework version in use | Theme resources, CSS variables | Colours named by role that adapt to light, dark and contrast |
| SF Pro, New York | Roboto or the device font | `system-ui` stack | Platform font or a custom face | Segoe UI Variable on Windows | A legible system face with optical sizes |
| Dynamic Type | Font scale, sizes in sp | Browser text size and zoom, sizes in rem | `textScaler`, `allowFontScaling` | OS text size, zoom | Text follows the person's setting |
| SF Symbols | Material Symbols | Inline SVG icon set | Material Icons, Lucide, a custom set | Fluent System Icons | One weight-matched icon system |
| Tab bar | Navigation bar | Bottom or top navigation | `NavigationBar`, `BottomNavigationBar`, tab navigator | Navigation pane | Top-level sections, always visible |
| Sidebar, split view | Navigation rail or drawer, list-detail | Sidebar plus main pane | `NavigationRail` plus detail | Sidebar plus content pane | Two- or three-column hierarchy |
| Toolbar, navigation bar | Top app bar | Header, toolbar | `AppBar`, header | Command bar, toolbar | Actions on the current view |
| Sheet, popover | Bottom sheet, dialog | `<dialog>`, the `popover` attribute | `showModalBottomSheet`, `Modal` | Dialog, flyout | A temporary, focused task |
| Liquid Glass, materials | Tonal surfaces (no glass) | `backdrop-filter` | `BackdropFilter`, `BlurView` | Vibrancy, Mica, Acrylic | The floating control layer over content |
| VoiceOver | TalkBack | Screen readers through semantic HTML and ARIA | `Semantics`, `accessibilityLabel` | Narrator, VoiceOver | Screen-reader support |
| Safe area | Window insets, edge-to-edge | `env(safe-area-inset-*)` | `SafeArea`, `useSafeAreaInsets` | Title bar and window chrome | Content never hides under system UI |
| Size classes | Window size classes | Media and container queries | `LayoutBuilder`, `MediaQuery.sizeOf`, `useWindowDimensions` | Window size | Layout keyed to the space available, not the device |
| Menu bar, Dock menu | Overflow menu, app shortcuts | | | Native app menu, tray menu, jump list | Every command reachable from a menu |
| Haptics | `performHapticFeedback` | Vibration API (Android only) | `HapticFeedback`, `expo-haptics` | | Tactile confirmation of a moment |
| Reduce Motion | Remove animations (animator scale 0) | `prefers-reduced-motion` | `MediaQuery.disableAnimationsOf`, `AccessibilityInfo.isReduceMotionEnabled()` | The OS setting, through the webview's query | Gentler motion, feedback kept |
| Widget, Live Activity | App widget (Glance) | | A native extension the app feeds data to | | A glanceable surface outside the app |

## Conventions to check

Mobile (Flutter, React Native):

- Bottom navigation, platform-sized targets (44 pt on iOS, 48 dp on Android), layouts keyed to window size, safe areas and insets, system text scaling, keyboard avoidance, and the back gesture each platform expects.
- One codebase on iOS and Android: decide per component whether it follows each platform or one shared design, and write the decision down. Tab bars, sheets, back navigation, switches and date pickers are where people notice; Flutter's `.adaptive` constructors (`Switch.adaptive`) follow each platform for free.
- Glass and blur: `materials.md`, section Off Apple platforms.

Desktop (Electron, Tauri): `desktop.md`.
