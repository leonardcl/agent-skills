# Audit code against its specification

For "does this match the spec", design drift, or a screen that looks off-system. The output is a table of at most three findings; fix them only when the task asks for fixes.

1. Scope: the surface the user named, else the main screen. Trace its render path: the route and layout, the components it imports, their variants and the tokens they resolve to.
2. Rendered evidence, always: screenshots of the surface at 1280x720, 1440x900, 1920x1080 and 390x844, and the computed styles of every element you will cite. Hierarchy, density and clarity need a screenshot; code alone cannot prove them. When the change touches a media or container query, also capture the last width on each side of every breakpoint it touches (767 and 768 for `min-width: 768px`; a `rem` or `em` media query converts at 16 px; for a container query, the viewport widths where the container crosses its threshold), with the narrow navigation open and the longest real translated string in place.
3. Candidates: a value that differs from a token, a component that ignores its rule, a broken "don't", labels or active states that contradict a sibling screen in the same task. A search hit or a repeated literal is a candidate, never a finding.
4. Keep a candidate only with three proofs:
   - Contract: the token, component rule or "don't" that binds this property on this surface, quoted, or a direct contradiction inside the same task.
   - Runtime: the wrong value reaches the rendered element, shown by the import or class chain and the computed style.
   - Correction: one change naming the existing token, variant or component to use. Two plausible corrections, or one that needs new product intent, make it a Known Gaps question, not a finding.
   Accessibility findings stay in and need no specification clause: WCAG is their contract (contrast computed from the values, focus, keyboard).
5. Disprove: reopen each cited source and try to break the finding. Drop it when the rule does not govern that property there, when the difference is deliberate (a documented exception or a Known Gap), or when another finding has the same root.
6. Report the survivors, most leverage first:

| # | Problem | Contract | Runtime and screenshot | Correction | Confidence |
|---|---|---|---|---|---|

Name the one to fix first. With no survivors, write "No supported findings" and list the surfaces and sizes checked.

Done when every row carries all three proofs and a screenshot at its failing width, every touched breakpoint has both sides captured, and every dropped candidate has its reason.
