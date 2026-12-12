# Checks for a design specification

Run these before handing a specification over and after every change to it. The commands use Google's DESIGN.md format (`@google/design.md` 0.4.0, YAML tokens over prose rules) as the example; the checks carry to any token format. If the project lives in a cloud-synced folder and `npx` misbehaves there, run from a local folder and pass the absolute path of the file.

## Sources

- In a git repository, fetch and compare with the remote before reading values. A value read from a stale clone has no source.
- With only a live site, measure the rendered page in a browser: computed colors and fonts, and the logo from the SVG wordmark first, then the touch icon, favicon or share image. Cite each value's selector. A measured value becomes a token only when it matches a declaration in a loaded stylesheet or recurs for the same role on two page templates. Otherwise describe the role without a value.
- Sample a second occurrence before naming a reusable token. When two identical-looking values come from different layout rules, document the local exception instead of merging them.
- Where two sources disagree, the code wins for what exists; the disagreement goes in Known Gaps.
- A value with no source goes in Known Gaps, never into a token. Compute every contrast ratio you state from the color values.

## Shape

- Each typography token is a named scale entry (`headline-lg`, `body-md`) holding `fontFamily`, `fontSize`, `fontWeight`, `lineHeight` or `letterSpacing`, never a bare value. `sans: Inter` lints with only a warning ("'0' is not a recognized typography property"), so a clean lint does not prove the shape: read the group.
- Radius and spacing keys use the names the source uses. A lone `--radius` becomes `base`. Do not invent steps from utility classes, and do not copy a CSS variable name (`radius-sm`) as a key.
- The frontmatter holds only the spec groups: `colors`, `typography`, `rounded`, `spacing`, `components`. Motion and video values that the format has no group for live in the prose as a fenced yaml block. The linter warns `token-like-ignored` on that block; the warning stays and the gap is noted in Known Gaps. A `{motion.x}` reference fails lint, so components never point at motion values.

## Lint and export

1. Lint: `npx -y @google/design.md@0.4.0 lint DESIGN.md`. Zero errors is the bar. A contrast warning on a brand color is listed as a known gap and the color stays unless the owner asks for a change.
2. Export to the stack's format with `npx -y @google/design.md@0.4.0 export --format <target> DESIGN.md`, picking the target from the table below. Never gate on `css-vars`: it drops typography.

| Stack | Target | A good export contains |
|---|---|---|
| Tailwind v4 | `css-tailwind` | `--color-`, `--font-` or `--text-`, `--radius-` and `--spacing-` lines for each filled group |
| Tailwind v3 | `json-tailwind` | a non-empty `fontFamily` |
| Anything else | `dtcg` | a non-empty `$value` for every typography entry |

3. Read the output. The command exits 0 even when a group comes out empty, so the exit code proves nothing: every filled token group must appear.
4. Every group empty plus a "Nested mappings are not allowed" warning means a value in the file (often in a body yaml block) holds an unquoted `: `, which drops every token in the file. Quote that value and export again.

Done when lint reports 0 errors and every filled group appears in the export.

## Update

When a value changes in code, change the specification in the same commit. Copy the old file first, edit, then `npx -y @google/design.md@0.4.0 diff old.md DESIGN.md`. Restore any accepted decision that dropped out (a token, a rule, an answered gap) unless the code or the owner replaced it. Run lint and export again.
