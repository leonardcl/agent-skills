# Ticket template

One file per ticket at `.scratch/<feature>/issues/NN-<slug>.md`. The header lines are read by eye and by grep; keep their spelling.

```markdown
# NN: <Ticket title>

Blocked by: <NN, NN or None>
Status: ready

GOAL
One sentence, the end-to-end behavior this ticket makes work, from the user's side. Executable by a stranger with no chat access.

SCOPE
What this ticket may change, named by module, type or surface, never by path. What is out of scope, so adjacent work is not pulled in.

CONTEXT
Pointers only: the spec section, a prior ticket's report, a decision record, a datasheet. Paste an upstream report in full only when this ticket depends on it and the worker could not find it.

ACCEPTANCE
- [ ] A checkable predicate a stranger can confirm
- [ ] One per line; each independently verifiable

VERIFY
The exact command, or the surface to exercise by hand and what to observe. Empty means the ticket is not ready.

FORBIDDEN
No fixes outside SCOPE. No force-push. Plus anything specific to this ticket.

REPORT
PASS, ISSUES or BLOCKED, with evidence: what was run, its output, deviations, suggested follow-ups. Filled in by the worker under `## Report`.
```

Rules the template enforces:

- **Durability over precision.** Files get renamed; interfaces and behavior survive. Name types, signatures and config shapes, never paths or line numbers.
- **Behavioral, not procedural.** Good: "`SkillConfig` accepts an optional `schedule` field of type `CronExpression`". Bad: "open the types file and add a field on line 42".
- **Acceptance that can be checked.** Good: "`gh issue list --label needs-triage` returns only issues that went through classification". Bad: "triage works correctly".
- **Scope says what is out.** Otherwise the worker gold-plates.

## Example: bug

```markdown
# 02: Truncate skill descriptions at a word boundary

Blocked by: None
Status: ready

GOAL
A skill description longer than 1024 characters is cut at the last word boundary before the limit and ends with "...", so no description ends mid-word.

SCOPE
The validation that populates the `description` field of `SkillMetadata`, and whatever reads SKILL.md frontmatter to extract it. Out of scope: changing the 1024 limit; multi-line descriptions.

CONTEXT
Bug report in spec.md, section "Truncation". Current behavior cuts at exactly 1024 regardless of words ("Use when the user wants to confi").

ACCEPTANCE
- [ ] Descriptions under 1024 characters are unchanged
- [ ] Descriptions over 1024 are cut at the last word boundary before 1024
- [ ] Cut descriptions end with "..."
- [ ] Total length including "..." never exceeds 1024

VERIFY
`npm test -- skill-metadata` green, including new cases at 1023, 1024 and 1025 characters.

FORBIDDEN
No change to the frontmatter parser's public signature.

REPORT
PASS / ISSUES / BLOCKED with the test output pasted.
```

## Example: enhancement

```markdown
# 03: Record rejected feature requests in .out-of-scope/

Blocked by: 01
Status: ready

GOAL
Closing a feature request as won't-fix leaves a durable record of the decision, and triage of new requests surfaces matching prior rejections.

SCOPE
The close-as-wontfix flow and the early part of the triage flow. Out of scope: automated matching (a human confirms the match); reopening rejected features; bug reports.

CONTEXT
spec.md, section "Out of scope directory". Ticket 01 defined the file format: a `# Concept` heading, a `Decision:` line, a `Reason:` line, a `Prior requests:` list of issue links.

ACCEPTANCE
- [ ] Closing a feature as won't-fix creates or updates `.out-of-scope/<concept>.md`
- [ ] The file holds the decision, the reason and a link to the closed issue
- [ ] A matching existing file gets the new issue appended to Prior requests, with no duplicate file
- [ ] During triage, matching `.out-of-scope/` files are shown before any label is applied

VERIFY
`npm test -- out-of-scope` green; then close a throwaway issue through the won't-fix path on a sandbox repository and confirm the file appears.

FORBIDDEN
No edits to the label vocabulary.

REPORT
PASS / ISSUES / BLOCKED with the test output and the created file's contents.
```

## What a bad ticket looks like

"Fix the triage bug. The thing is broken; look at the main file around line 150." No goal a stranger can act on, a path and a line number that go stale, no acceptance, no scope, no VERIFY. It is not ready.
