---
name: guided-setup
description: "Write a bash wizard that walks a person through setup steps only they can do: dashboard clicks, DNS records, API keys, .env values, device or server setup. Triggers: walk me through the manual steps, set up the credentials, only you can click this, one-off cutover, setup script for a human. Not for an automated feature check (verify-user-path)."
---

# Guided setup

A wizard is a bash script that walks a person, stage by stage, through a manual procedure that is tedious to do by hand and tedious to re-explain to an agent every time. It opens each URL, says exactly what to click and copy, captures the values, writes them where they belong, asks before anything irreversible and shows how many stages are left. Typical targets: a hosting panel's FTP or DNS page, a VPN admin console, a device's web admin page, a dataset access request, a .env file on a remote server.

The UX is already solved by [template.sh](template.sh): stage-by-stage progress, confirmation gates, URL opening on macOS, Linux and WSL, hidden secret entry, idempotent .env upserts that quote each value and replace the file atomically with one readable by its owner only (a symlinked .env is refused, not read or written through), a refusal before the first secret prompt when the .env path holds a line break, names no file, has a non-ASCII or control character in its file name or is not a regular file, when its folder is not writable, when it sits inside more than one git repository, in a folder where git tracks a non-ASCII name or the same file under another name, or in a git work tree that tracks it (in any letter case) or does not ignore it, and whenever git fails or the repository around it cannot be confirmed, and a closing summary. The library never sends a value anywhere. It writes only to the local `ENV_FILE` and opens URLs in the person's own browser. Your job is to scope the procedure and author its stages. Never hand-edit the library above the `STAGES` marker. It is identical in every wizard, and that consistency is the point.

Save the wizard as `<project>/tools/setup-<slug>.sh`. When the project has no `tools/` folder, save it in a gitignored scratch folder and delete it when the job is done. Commit it only when the user wants a repeatable setup path in the repository.

## 1. Scope the procedure

Read the repository before asking anything:

- Setup: `.env.example`, the variable names (never the values) of any populated .env (`grep -o '^[A-Z_]*=' .env`; never read a populated .env into context), the README, `docker-compose*` files, framework config, deploy scripts and CI workflow files. Every CI secret or variable reference (for example `secrets.*` or `vars.*` in GitHub Actions) is a value the person must set by hand. The wizard names it under "still to do by hand"; it never sets it.
- Migration or cutover: the current state, the target state and the irreversible actions between them.
- Remote server or device: the notes and docs that name the host, the login path and the file that holds the values.

Then show the user the ordered list of stages and the values each one produces. State that this is the plan and proceed. They can add, drop or reorder stages.

Done when every stage is named in order and, for each captured value, you know (a) where the person gets it, (b) where it is written (a local .env, a .env on a remote machine, or nowhere for a stage that is only an action) and (c) whether it is secret (hidden entry) or public.

## 2. Map each stage's path

For each stage, write the exact path a person follows: which URL to open, what to do there, where the value is shown and which variable it fills. Example: "Hosting panel > Websites > Manage > Files > FTP accounts > copy the hostname and the username." Where you do not know the current UI or the exact command, say so, and check the provider's docs or ask the user. Never invent UI steps that may not exist. An honest "find the API keys page and copy the key" costs the person less than a wrong click path.

Separate what the script can observe (a file exists, a command succeeds, a folder is writable) from what only the person can do or decide. Give each stage the observable result that proves it happened, and check it in the script where you can.

Done when every stage traces to concrete instructions a stranger could follow, each with its observable result.

## 3. Author the wizard

Copy `template.sh` to the target path. Replace the example stage inside `run_wizard` with one `stage` call per step, in dependency order, and set `TOTAL_STAGES` to match. Keep the last line, `run_wizard "$@"; exit`: bash then reads the whole file before the first prompt, so an edit made while the wizard runs cannot break it. Use only the library helpers:

| Helper | What it does |
|---|---|
| `banner "Title"` | Opening frame: title, stage count, how to stop and resume. |
| `stage "Name"` | Separates from the previous stage and shows `Stage n/N`. |
| `say`, `step`, `note`, `warn` | An instruction line, an action in the browser, a quiet aside, a warning. |
| `open_url URL` | Opens the URL in the person's browser, or prints it when no browser is reachable. |
| `ask KEY "Prompt"` | Visible input into `$KEY`. On a re-run it offers the saved value; Enter keeps it. |
| `ask_secret KEY "Prompt"` | The same with hidden input. |
| `write_env KEY "$KEY"` | Upserts `KEY=value` into `ENV_FILE`; replaces an existing line. |
| `pause "Message"` | Waits until the person has done the manual part. |
| `confirm "Question"` | A y/N gate; succeeds only on yes. |
| `SKIPPED+=("...")` | Adds a line to "still to do by hand" in the closing summary. |
| `finish` | Closing summary: values written and work left by hand. |

Hold the bar:

- Open the URL before asking for its value.
- `ask_secret` for anything secret, `ask` for everything else.
- `write_env` every value that must persist. Set `ENV_FILE` when the target is not `./.env`. Inside a git work tree it must be a path git ignores and does not track, or the wizard stops before it asks for a secret, so add it to .gitignore first. It also stops when the file name has a non-ASCII or control character, when the folder is not writable, when the path sits inside more than one repository (a nested repository, a submodule, or a linked work tree inside its main work tree), when git tracks a file in that folder that is the same file under another name or has a non-ASCII name, when git reports an error there, when a `.git` sits in a parent folder git did not find, or when `GIT_DIR`, `GIT_WORK_TREE` or `GIT_INDEX_FILE` is set. When the git directory is not the work tree's own `.git` (a `--separate-git-dir`), the save stages beside the file, so `.env-wizard.*` must be ignored too. `python3 tools/verify.py --examples` runs these refusals.
- A value that must reach CI or a hosted service is a human step. Say where to paste it and add it to `SKIPPED` so the closing summary lists it under "still to do by hand". The wizard never pushes a secret anywhere.
- `confirm` before any irreversible action: a DNS change, a deploy, a data deletion, anything that switches on mains power or moves a motor.
- One focused task per stage. Stages print a separator by default so earlier output stays in the scrollback. The person passes `--clear` (or sets `WIZARD_CLEAR=1`) to wipe the terminal at each stage instead.
- For a .env on a remote machine, the person runs the wizard there over ssh with `ENV_FILE=<path>`. `open_url` falls back to printing the URL when no browser is reachable.
- Keep `ENV_FILE` out of folders a cloud drive syncs. A secret written there is uploaded by the operating system.
- Resuming is built in: the person can stop with Ctrl-C and re-run, and each `ask` offers the value already saved. A stage whose result the script can check (a file, a folder, a command) checks it again on the re-run instead of trusting the saved value.

Done when every stage from step 1 has a `stage` block and `TOTAL_STAGES` equals the number of `stage` calls.

## 4. Verify and hand off

- Run `bash -n <script>` always. Run `shellcheck` only if `command -v shellcheck` finds it; do not install it for this.
- Run `chmod +x <script>`.
- Never run the wizard end to end yourself: it opens browsers and blocks on human input. Trace it statically instead. Every value from step 1 is captured and lands where step 1 said, every CI secret reference is listed under "still to do by hand", and `TOTAL_STAGES` equals the number of `stage` calls.
- Give the user the one-line command to run it. If it is a repeatable setup path, commit it and link it from the README, so the next person runs the script instead of asking an agent.

Done when `bash -n` passes, the static trace finds no missing value and the user has the command.

## Worked example

Guide someone through choosing a notes folder and proving the wizard can write to it.

```bash
TOTAL_STAGES=2
banner "Notes folder"

stage "Choose the notes folder"
say "Pick the folder where new notes should go. Nothing leaves this machine."
ask NOTES_DIR "Full path to the notes folder:"
write_env NOTES_DIR "$NOTES_DIR"

stage "Check write access"
if [[ -d "$NOTES_DIR" ]] && probe=$(mktemp "$NOTES_DIR/.write-check.XXXXXX" 2>/dev/null); then
  rm -f "$probe"
  say "The folder exists and accepts new files."
else
  warn "Cannot write to $NOTES_DIR. Fix the path or its permissions, then run this wizard again."
  SKIPPED+=("create $NOTES_DIR or make it writable, then re-run")
fi
finish
```

A saved folder choice records intent, not a working setup. The second stage checks again on every run that the folder exists and creates and removes a uniquely named scratch file there, so unrelated files stay untouched. If the check fails after a restart, the person re-runs, presses Enter to keep the saved path or types a new one, and the check runs again.

**Expected result.** A wizard that passes `bash -n`, writes `NOTES_DIR` to `.env`, offers the saved path on a re-run, and names the exact failing path under "still to do by hand" when the folder is missing or read-only.

**Limit.** The wizard cannot see the browser. A stage that only says "copy the key" is complete when the person pastes a value, not when they read the instructions, and nothing proves the value is right until the service accepts it.
