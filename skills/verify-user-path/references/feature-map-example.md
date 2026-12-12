# Feature map example

Two files from a generated `verify-notes` skill: the `features/README.md` index and one feature file. Copy the shape, not the app. Keep implementation details out of the map; name only user paths, stable handles, required state, commands and observable proof. In a real index, make each entry under `Features` a relative link to its file; the example names them in code so it carries no dead links.

## features/README.md

```markdown
# Notes verification map

Maintained source for verifying the user-facing behaviour of Notes. Read this index before driving the app, then use the matching feature file as the recipe.

## Baseline preconditions

- Launch Notes at `http://localhost:4173` with a disposable data directory.
- Set `NOTES_DATA_DIR=.scratch/verify/$RUN_ID/data` so concurrent runs do not share state.
- Seed notes titled `Quarterly plan` and `Grocery list`.
- Run `sh scripts/doctor.sh` and require the expected URL, data directory and build revision.
- Never drive an instance that was not started by this verification run.

## Driving conventions

- Start every recipe from the baseline state unless its preconditions say otherwise.
- Prefer ARIA roles and accessible names over CSS selectors or DOM position.
- Treat every command as literal; keep quoted names and flags unchanged.
- Browser actions go through `sh scripts/browser.sh`; terminal actions through `sh scripts/cli.sh -- <command>`.
- Restore seeded data after a mutation. Never remove proof artifacts during cleanup.

## Proof and skip reporting

- Capture the user action and the resulting state, not only the final screen.
- UI proof: an ARIA snapshot plus a screenshot with the app identity visible.
- CLI proof: the command, stdout, stderr and exit code.
- Mutation proof: a read-only second view of the stored value.
- Record the feature ID and entry point with every artifact.
- Report an unreachable path with the attempted command and the unmet precondition. Never report a skipped entry point as verified through a different path.

## Feature entry contract

Each feature file starts with an H1 and one paragraph of user-visible behaviour, then exactly four H2s in this order:

1. `Sub-features`: short IDs, one line each.
2. `How to get to it (user POV)`: every user entry point.
3. `Driving it with <harness>`: starts with `Preconditions:`, then labelled bullets pairing each user action with an exact command and an observable result.
4. `Gotchas`: traps that waste or invalidate a run.

## Features

- Create a note, `create-note.md`: browser and CLI creation, cancellation, persistence, cleanup.
- Search notes, `search.md`: toolbar, keyboard and CLI search with match, empty and clear states.
```

## features/create-note.md

```markdown
# Create a note

Create note lets a user save a titled note from the browser or CLI, cancel an unfinished draft, and confirm the saved note from a second user-facing view.

## Sub-features

- `create-open` opens a blank editor from each browser entry point.
- `create-save` persists a title and body.
- `create-cancel` discards an unfinished browser draft.
- `create-cli` creates the same note shape from the terminal.

## How to get to it (user POV)

- Choose the `New note` button in the browser toolbar.
- Press `n` in the browser while focus is outside an editable field.
- Run `notes create --title <title> --body <body>` in a terminal.

## Driving it with scripts/browser.sh

Preconditions:

- Notes is healthy at `http://localhost:4173` and `sh scripts/doctor.sh` passes.
- No note is titled `Release checklist`.

- **Open editor.** Run `sh scripts/browser.sh click --role button --name "New note"`. A form named `Note editor` appears with focus in the `Title` textbox.
- **Enter content.** Run `sh scripts/browser.sh fill --role textbox --name "Title" --value "Release checklist"` and `... fill --role textbox --name "Body" --value "Tag and publish"`. The `Save note` button becomes enabled.
- **Save note.** Run `sh scripts/browser.sh click --role button --name "Save note"`. A status named `Note saved` appears and the heading reads `Release checklist`.
- **Confirm persistence.** Run `sh scripts/browser.sh click --role link --name "All notes"` then `... click --role link --name "Release checklist"`. The editor shows both saved values.
- **Cancel draft.** Open a new note, fill the title `Discard me`, run `... click --role button --name "Cancel"`. The note list returns with no `Discard me` link.
- **CLI entry.** Run `sh scripts/cli.sh -- notes create --title "CLI note" --body "Created from terminal" --format json`. Exit code `0`; stdout contains the new note ID and title.
- **Proof.** Run `sh scripts/browser.sh snapshot --aria --path .scratch/verify/$RUN_ID/create-note/list.aria.txt` and `... screenshot --path .scratch/verify/$RUN_ID/create-note/list.png`. Both show `Release checklist` and `CLI note`.

## Gotchas

- Pressing `n` while a textbox has focus types the character instead of opening a new editor.
- Titles are trimmed on save. Assert the rendered title, not the draft input value.
- A save status alone is insufficient proof. Reopen the note from the list.
- Remove `Release checklist` and `CLI note` during fixture cleanup, but retain their proof artifacts.
```

## Hardware variant

For a device, the third H2 becomes `Driving it with scripts/relay.sh`. Each bullet pairs an MQTT, serial or HTTP command with the log line or meter reading that proves the observed state, and the preconditions include the doctor's polarity check.
