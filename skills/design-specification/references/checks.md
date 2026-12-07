# Checks for a design specification

Run these before handing a specification over and after every change to it. The commands use Google's DESIGN.md format (`@google/design.md`, YAML tokens over prose rules) as the example; the checks carry to any token format.

## Sources

- In a git repository, fetch and compare with the remote before reading values. A value read from a stale clone has no source.
- With only a live site, measure the rendered page: computed colors and fonts, the logo from the SVG wordmark before the touch icon, favicon or share image. A measured value becomes a token only when it matches a declaration in a loaded stylesheet or recurs for the same role on two page templates. Otherwise describe the role without a value.
- A value with no source goes in a known-gaps list, never into a token. Compute every contrast ratio you state from the color values.

## Shape

- Each typography token is a named scale entry holding family, size, weight, line height or letter spacing, never a bare value. `sans: Inter` is not a type token.
- Radius and spacing keys use the names the source uses. A lone `--radius` becomes `base`; do not invent steps from utility classes or copy a CSS variable name as a key.
- Motion and video values that the format has no group for live in the prose as a fenced block, and the gap is noted.

## Lint and export

1. Lint: `npx -y @google/design.md@0.4.0 lint DESIGN.md`. Zero errors is the bar; a contrast warning on a brand color is listed as a known gap, not silently changed.
2. Export to the stack's format: `npx -y @google/design.md@0.4.0 export --format <target> DESIGN.md`. The command exits 0 even when a group comes out empty, so read the output: every filled token group must appear in it.
3. Every group empty plus a "Nested mappings are not allowed" warning means a value in the file holds an unquoted `: `, which drops every token. Quote that value and export again.

## Update

When a value changes in code, change the specification in the same commit. Copy the old file first, edit, then `npx -y @google/design.md@0.4.0 diff old.md DESIGN.md`. Restore any accepted decision that dropped out (a token, a rule, an answered gap) unless the code or the owner replaced it.
