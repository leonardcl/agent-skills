# UI prototype

Several radically different UI variations on a single route, switchable from a floating bottom bar. Flip between them in the browser, pick one (or take parts from each), then throw the rest away. If the question is about logic or state rather than what something looks like, use the [logic prototype](logic.md) instead.

## Where the variants live

- **On an existing page (default).** Variants render on the same route, gated by a `?variant=` URL search parameter. Existing data fetching, parameters and authentication stay; only the rendered subtree swaps. Something that has no page yet but would naturally live inside one (a new dashboard section, a new settings card, a new step in a flow) is still this case: mount the variants inside the host page.
- **A new throwaway page (last resort).** Only when there is genuinely no existing page to embed in. Follow the project's routing convention, put `prototype` in the path or file name, and use the same `?variant=` pattern. An empty route hides design problems that a populated one exposes, so check twice before choosing this.

## Rules

1. **State the question and pick N.** Default 3 variants, cap 5; more stops being different and starts being noise. Put one line at the top of the file, such as: "Three variants of the settings page, switchable via `?variant=`, on the existing `/settings` route."
2. **Variants disagree about structure.** Different layout, different information hierarchy, different primary affordance. Three slightly tweaked card grids are wallpaper, not a prototype. If two drafts come out alike, redo one under an explicit constraint such as "no card grid". Each variant keeps the page's purpose and data, uses the project's styling system and has a clear name (`VariantA`, `VariantB`, `VariantC`).
3. **Share little between variants.** A shared header is fine; a shared layout defeats the point. Each variant is free to throw the layout out.
4. **One switcher on the route.** Read `variant` from the URL (default `A`), render the matching variant with the page's existing data, then the switcher. Change the variant through the router so the page does not reload; never set `window.location`. With React Router, for example, `const [params, setParams] = useSearchParams()` supplies the variant and `setParams({ variant }, { replace: true })` changes it. Other frameworks have an equivalent router call.
5. **The floating bar.** Fixed at bottom center: a left arrow, a label in the form `B (Sidebar layout)`, a right arrow, both wrapping around. The left and right arrow keys also cycle, but not while an `<input>`, `<textarea>` or `[contenteditable]` element has focus. Make it a high-contrast pill with a shadow so it is obviously not part of the design under review. Hide it in production builds (`import.meta.env.DEV` with Vite, `process.env.NODE_ENV !== 'production'` elsewhere) so a stray merge cannot ship it. Write it once as a shared component, placed where the project keeps shared UI.
6. **Read-only.** A variant that needs to change data points at a stub. The question is what it should look like, not whether the backend works.
7. **Hand over the URL and the variant keys.** The most useful feedback is usually "the header from B with the sidebar from C", which is the real design.
8. **When a variant wins,** record which one and why, fold it into the page (or promote it to a real route), and drop the losing variants and the switcher. Rewrite the winner properly, because it was written under prototype constraints. Variants left in the main branch rot fast and confuse the next reader.

Done when every variant opens from the switcher on the real route with real data, the switcher is absent from a production build, and the reply names the winning variant and its reason.
