# Surface checks

Use before claiming a visual, browser or deploy change is safe. Each section names a trap that makes a check look green when it proves nothing.

## Pixel and layout parity

A pixel or layout claim needs a baseline screenshot harness first, captured from the state before the change. No baseline means no parity claim.

- Verify by image diff, not by eye. A nonzero diff is a fail.
- Never restructure the component, modify the harness or tamper with the baseline to make a diff pass.
- If the baseline itself looks wrong, stop and say so.

## Headless browsers

Headless browsers do not render everything, so a frozen animation or a missing 3D face in one is not yet a bug.

- Chrome run with `--virtual-time-budget` fires no `requestAnimationFrame` or `IntersectionObserver` callbacks. For a quick check, inject `requestAnimationFrame = f => setTimeout(() => f(performance.now()), 16)` before the page's scripts. For proof, drive Chrome over its remote debugging port on a real clock.
- Playwright's headless WebKit does not paint children rotated inside a `preserve-3d` parent. Check real Safari instead, against a page served from localhost: a `file://` page may load without its CSS and scripts.

## Deploys

The one fact a deploy is safe because of is that public DNS for every name reaches the machine you deployed to. A 200 from `curl --resolve` pointed at the server itself skips DNS, any CDN in front, and the certificate the public sees. A name whose DNS still points at an old host can serve a 404 under an expired certificate while the new server answers perfectly.

- Prove it per name with `dig <name>` and compare the answer with the server you deployed to.
- Then fetch an asset whose file name is new in this deploy (a hashed bundle name, for example) over public DNS. Seeing the new name proves the request reached the new build.
