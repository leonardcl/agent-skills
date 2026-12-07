# Headless browser gaps

A headless browser does not render everything a person sees. Before reporting a frozen animation or a missing element as a defect, rule out these two gaps.

- **Chrome under virtual time.** With `--virtual-time-budget`, Chrome runs no `requestAnimationFrame` or `IntersectionObserver` callbacks, so frame-driven animation and scroll-triggered reveals stay in their first state. For a quick look, inject `requestAnimationFrame = f => setTimeout(() => f(performance.now()), 16)` before the page's own scripts run. For evidence, drive Chrome over its remote debugging port on a real clock.
- **Headless WebKit and 3D transforms.** Playwright's headless WebKit does not paint children rotated inside a `transform-style: preserve-3d` parent. Check in a desktop Safari window against the page served from a local HTTP server.

Name the gap in the report and confirm in a real browser before filing a bug. A check that passes only because the page never animated is not evidence either.
