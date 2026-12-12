# Form validation: when a field says it is wrong

Part of [engineering invariants](../SKILL.md), under Boundary discipline. For any form a person fills in: booking, sign-up, check-in, an application. How the field looks belongs to the project's design specification ([design-specification](../../design-specification/SKILL.md)); labels, `aria-describedby` and focus rings are in [accessible-controls](../../accessible-controls/SKILL.md). This file is timing, wiring and where the rule lives.

## The field's states

Drive error display from the field's state, never from raw `:invalid` or a focus flag.

| State | Means | Shows |
| --- | --- | --- |
| pristine | not touched | nothing |
| dirty | typing, still focused | nothing yet |
| touched | left the field after editing | run the field's rule |
| invalid after touch | the rule failed on leaving | the error, linked by `aria-describedby` |
| invalid after submit | submit tried, still wrong | the error, and focus moves (see Timing) |
| recovering | editing a field already in error | re-check on every input |
| submitting | request in flight | submit disabled, status in a polite live region |
| server error | the server rejected the field | the server's own message, treated as invalid after submit |

The rule that settles timing: an error appears on entering an invalid state, clears on leaving it, and never appears from pristine or plain dirty. Style errors with `:user-invalid`, not `:invalid`; it matches only after the user left the field or submitted.

## Timing

1. Check a field first when the user leaves it after an edit, never on focus or the first keystroke.
2. Once a field is in error, re-check on every input, so the error clears the moment the value is right.
3. On submit, validate everything. On a long form, render an error summary at the top (a heading, a list of links to the fields, `tabindex="-1"`, no `role="alert"`) and move focus to it. On a short form, focus the first invalid field.
4. Background checks (is this name taken, an address lookup) wait 250 to 500 ms after typing stops, report in a polite live region and never block typing.

## The platform floor

- Declare native constraints on every field that has one: `required`, `type`, `pattern`, `min` and `max`, `minlength` and `maxlength`, `step`. They survive a script failure and work with autofill.
- Cross-field and dynamic rules use `setCustomValidity()` on both `input` and `change`; an empty string clears the error.
- Submit with `form.requestSubmit()`, which runs validation; `form.submit()` skips it.
- `inputmode` only picks the keyboard; it validates nothing. For codes and postal numbers use `type="text" inputmode="numeric"` plus a `pattern`.

## Messages

- Name the rule that failed ("Phone number is too short"), not a catch-all ("Enter a valid phone number"). Give the fix when it is knowable ("Use DD/MM/YYYY. Did you mean 05/03/2026?").
- Keep what the user typed when another field fails. Never wipe a form when an error reloads it.
- `role="alert"` belongs to an inline error that appears without focus moving. A focused summary must not also be an alert, or a screen reader reads it twice.

## Where the rule lives

One schema, run on the server and in the browser. The server is the truth; the browser check only saves a round trip. Return field errors from the server as data the form can show, rather than throwing.

The test: tab through an empty form without typing and no error appears; submit it and focus lands on the summary or the first invalid field; fix one field and its error clears on the next keystroke.
