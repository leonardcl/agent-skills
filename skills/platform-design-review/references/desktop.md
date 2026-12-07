# Desktop: Windows, Electron, Tauri, and pointer-first web apps

Read for a desktop app, or a web app used mostly with a pointer and keyboard. Native Mac conventions are in `apple-native.md`; this file covers what every desktop shares, Windows, and web technology in a desktop window. Items marked judgment are ours.

## Every desktop

- Every command is reachable from a menu (the menu bar on macOS, the app's menu or command bar on Windows), and frequent ones have shortcuts. Standard shortcuts keep their meaning: copy, paste, undo, redo, find, settings, close window, quit.
- Objects have right-click context menus; every interactive element has a hover state.
- A keyboard-only path runs end to end with a visible focus ring and a logical tab order; Escape closes transient UI; Return triggers the default button.
- Windows resize fluidly and reopen at their last size and position; multiple windows where the work calls for them; drag and drop in and out of the app.
- Undo and redo cover every edit.
- Window controls sit where the OS puts them: top left on macOS (close, minimise, zoom), top right on Windows (minimise, maximise, close). A cross-platform shell switches by OS; Mac traffic lights on Windows are a finding.
- Density: a pointer allows denser layouts than touch, but web-technology UIs still meet WCAG 2.5.8 (24 by 24 CSS px); Mac controls are 28 by 28 pt by default, 20 by 20 pt at least.

## Windows

- Fluent materials map onto Apple's two layers: Mica for long-lived surfaces (the window background, the title bar), Acrylic for transient, light-dismiss surfaces (flyouts, context menus).
- Keep the system caption buttons when content extends into the title bar.
- Access keys (Alt) and keyboard accelerators; a contrast theme must keep every control visible (`forced-colors` in a webview).
- Settings usually live on a page reached from the bottom of the navigation pane.
- Sentence case for labels, per the Microsoft Writing Style Guide.

## Electron and Tauri

- Native menus (Electron `Menu.setApplicationMenu`, Tauri's menu API), not an HTML menu bar on macOS. On macOS the app menu holds Settings (Command-comma) and Quit.
- Real window materials over CSS imitation: Electron's `vibrancy` on macOS and `backgroundMaterial` (`mica`, `acrylic`, `tabbed`) on Windows 11; Tauri's `window-vibrancy` crate (NSVisualEffectView on macOS, Mica or Acrylic on Windows). Native materials follow Reduce Transparency on their own; CSS glass inside the webview does not.
- The webview engine decides which CSS preference queries work. Electron, and Tauri on Windows (WebView2), are Chromium: `prefers-reduced-transparency` works. Tauri on macOS (WKWebView) and Linux (WebKitGTK) lack it: read the OS setting natively (on macOS, `NSWorkspace.shared.accessibilityDisplayShouldReduceTransparency`) and pass it to the page.
- Custom title bars: Electron `titleBarStyle: 'hiddenInset'` with `trafficLightPosition` on macOS, `titleBarOverlay` on Windows; keep a draggable region (`-webkit-app-region: drag`).
- Web tells that make a desktop app feel like a page (judgment): `cursor: pointer` on buttons (native buttons show the arrow; the hand is for links), selectable text in toolbars and labels (`user-select: none` on chrome, not on content), page-style scrollbars, navigation that reloads the whole view, a spinner on launch where a window with content would do.

## Pages

Microsoft: learn.microsoft.com/windows/apps/design (Fluent materials, title bar, keyboard accessibility, contrast themes). Electron: the BrowserWindow options. Tauri: the window customisation guide.
