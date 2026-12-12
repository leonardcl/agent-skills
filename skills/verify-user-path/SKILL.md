---
name: verify-user-path
description: "Write or maintain a project-local verify skill that launches an app, runs a read-only doctor, drives real user paths and keeps evidence after cleanup. Triggers: build a verify skill, scripted proof for this app, repeatable feature check, drive the app like a user, refresh the feature map. Not for a one-off proof of one change (evidence-pack)."
disable-model-invocation: true
---

# Verify user path

Every live app needs a scripted way to prove behaviour: launch it, exercise a feature the way a user would, capture evidence. This skill writes that proof as a project-local skill, `verify-<project>`, or maintains one that exists. Run it when the user asks for it by name. The generated skill is read cold, mid-task, by an agent that has never seen the app: no placeholders, no "see the README".

Put the generated skill where your agents discover project skills. Some hosts discover only the skill directory at the repository root, never a nested one, so check where each of yours looks; if one tree serves two agents, link or copy it so both find it. The name carries the project because some agents ship their own `verify` command and a bare name can collide.

Mode: if no `verify-<project>` exists for the app in question, generate it (sections 1 to 4). If one exists, maintain it (section 5). If several candidates exist, pick the one whose project matches the current directory and say so.

## 1. Interview the repo, not the user

Answer these from the checkout; ask only what you cannot observe, with a recommended default:

- **Surface:** what does a user touch? Web UI, CLI or TUI, desktop, API, mobile, firmware over a port. Pick the primary one and note the rest.
- **Run:** the repo's own dev command (package scripts, Makefile, README quickstart). Ports, env vars, seed data, auth. If your agent already has a way to launch this project, reuse what it finds; otherwise the launch is a shell command you write down.
- **Drive:** existing harnesses first (Playwright or Cypress specs, expect scripts, PTY helpers, curl-able endpoints, a debug port), then a generic recipe: a browser or the Chrome DevTools Protocol for web and Electron, tmux or a PTY for CLI and TUI, plain HTTP for services.
- **Observe:** screenshots, terminal transcripts, response bodies, logs, exit codes, database rows, device state.
- **Isolate:** can two instances run side by side (ports, data directories, profiles)? If not, the generated skill says so and refuses to double-drive a shared instance. When the app touches a live host, a shared database or hardware, map what a drive could break with [change-impact](../change-impact/SKILL.md) before writing a single drive.

Done when every bullet has an answer cited to a file in the checkout or a named open question.

If the checkout does not build or start as it is, fix that first or report it precisely; a skill written against a broken base teaches wrong steps. When an irrelevant missing asset blocks startup (a static directory the API never serves, a sample config), the generated skill may create it, marked as verification scaffolding, and remove it in cleanup.

## 2. Generate the skill

Write `verify-<project>/SKILL.md` with frontmatter `name: verify-<project>` and a description naming the app, the surface and when to reach for it, plus whatever metadata your hosts read (Claude Code needs only the frontmatter; Codex also reads `agents/openai.yaml` with `display_name` and `short_description`). Six sections, each grounded in what the interview found:

- **Launch:** the exact start command, how to tell it is ready (a log line, a port answering, a prompt), and teardown. Record the process ID of everything the launch starts, or trap exit so the run stops its own children. For a short-lived CLI or TUI there is no server: launch means build once, then start each drive in its own isolated PTY or tmux session.
- **Doctor:** one read-only check answering "is this instance worth driving?": process up, right build, port owned by this run, auth valid. It runs first whenever anything looks off. It never mutates state.
- **Drive:** the harness recipe with real selectors and commands from this repo. Prefer stable handles (ARIA roles and names, data attributes, prompt strings, route paths) over coordinates and tab order. A headless browser can show a correct page as broken; before calling an animation frozen or a 3D element missing, read [headless browser gaps](references/headless-browsers.md).
- **Evidence:** what to capture and where, by default `<project>/.scratch/verify/<run-id>/`. The proof standards are below.
- **Cleanup:** tear down what the run created. Stop the process IDs the run started, never a process matched by name. Cleanup removes instances and scratch state, never the evidence.
- **Helpers:** every shipped script is executable and its invocation appears in the skill body. A helper the reader must reverse-engineer is not a helper.

Done when all six sections exist and none holds a placeholder.

### Proof standards

- Exercise the real user path, not internal setters or test-only endpoints.
- Capture the action and the resulting state, not only the final screen.
- Verify side effects (files written, rows inserted, messages sent) alongside what is visible.
- Use mocks only where a production boundary already isolates the external system.
- Choose an input that makes a false pass visible: a distinctive value the default would never produce. Pair it with a control: a fresh instance should show the documented default. If both show the saved value, find out which data directory the app actually opened.
- Never treat a process that was already running as proof that the build under test started.
- Drive a local or isolated instance. On a live or shared one, never drive a path with an outbound side effect (a message, an email, an alert, a payment) without the user's yes in this task.
- When the safe path is a dry run or test mode, observe what it actually skips (files, network, git refs) rather than trusting its name; some dry runs still reach the network or open a browser.

### Parallel agents and shared machines

Agents in parallel worktrees often each start their own copy of the same server on different ports. One `pkill -f "mock-api --port"` meant to restart one copy stops every other agent's copy mid-run, and their failures then read as app bugs. `pkill -f` and `killall` match by name; the generated Launch records PIDs and Cleanup stops exactly those. Before trusting a port, confirm the listener is this run's PID (`lsof -nP -iTCP:<port> -sTCP:LISTEN`, or `ss -ltnp` on Linux).

### Hardware

For a device (a home controller, a robot, a bench board), the Drive step is a serial, MQTT or HTTP script that asserts the state it observes, and the evidence is the captured log or a meter reading, never a claim that a relay switched or a motor moved. When an actuator has a dangerous default (a relay board that energises its channels on power loss, or reads its control line inverted), the doctor checks that polarity before any channel command. Energising mains power or moving a motor is irreversible: ask the user first, every time.

## 3. Seed the feature map

Create `features/README.md` plus one file per user-facing feature, the top 3 to 5 taken from routes, commands, menus or docs. The shape is in the [feature map example](references/feature-map-example.md). Each file answers, from the user's point of view: what the feature is, how to reach it, how to drive it, and what observable end state proves it. Use exactly four H2s in this order: `Sub-features`, `How to get to it (user POV)`, `Driving it with <harness>`, `Gotchas`. A proof that drives one convenient entry point is incomplete when the map lists others.

Done when the index links every feature file and each file has the four H2s.

## 4. Prove it end to end once before handing over

Run the generated instructions: launch, doctor, drive one mapped feature (one is enough; the map exists so later runs cover the rest), capture evidence, clean up. After cleanup confirm the evidence still exists at the named location; a cleanup that eats the proof fails this step. Fix what fails, and run the generated cleanup after every failed iteration so broken attempts do not strand processes and ports. A generated skill that was never executed is a draft, not a deliverable. Finish with whatever skill lint or discovery refresh your setup has.

Done when the evidence from one full run is readable after cleanup and a fresh agent session lists `verify-<project>`.

## 5. Maintain an existing verify-<project>

A feature map rots the moment the app changes. The unit of rigour is the feature: cover every feature file from source and drive every feature live, without re-proving every bullet.

Pick one outcome and say which:

- **clean:** every feature got source and live coverage; nothing to change.
- **changed:** proven doc, harness or map corrections written into `verify-<project>/`, listed in the report.
- **blocked:** coverage could not finish or a fix could not be proven. Say exactly what blocked it.

Edit scope: only `verify-<project>/` (SKILL.md, `features/`, its own scripts). Never touch product code during a run. A behaviour the map describes that the app no longer does is either doc drift (fix the map) or a product regression (report it; a broken app is a report, not a doc patch).

1. **Index hygiene.** Read `features/README.md`, list its siblings, and fix missing, extra, duplicate or dead entries. Done when the index and the directory list match.
2. **Source pass.** For each feature file, one at a time, read the source behind it, note likely drift with file citations, and write one live recipe. Do it yourself, in sequence; the pass is short. Done when every feature file has a recipe.
3. **Reconcile.** Merge overlapping recipes into as few app states as practical. Spot-check cited drift; do not re-prove clean claims. Sweep recent churn for user-facing surfaces missing from the map, and require a concrete source path before calling one missing.
4. **Live pass,** required even when the source looks clean. You own all driving; the skill's Launch section decides between one long-lived instance driven serially and a fresh session per drive. Hold three invariants whatever fails:
   1. Doctor runs before the first drive, on each fresh session, and again after any failed drive. Where the doctor cannot see the failure (a wedged UI on a healthy process), reset or relaunch rather than hope.
   2. Evidence captured so far survives every cleanup, checked at its named location.
   3. Nothing a drive started outlives that drive. Failed-iteration residue is cleaned whether the session is stuck, exited or shared; for a shared instance, clean the residue, not the instance.

   A doctor failure caused by skill drift is drift: fix it within edit scope and retry once. A feature you cannot reach is `verified-unreachable` only with the concrete prerequisite (auth, entitlement, OS, external state) and the route attempted; a map that omits that prerequisite has drift. Re-drive any harness fix live before calling it changed. Tear down after the last drive; the evidence stays.
5. **Triage each finding.** Wrong or missing user-view text is doc drift: fix it. Working behaviour the harness cannot drive is a harness gap: fix it under the helpers rule. App behaviour that is actually broken is a product gap: record it for the user and keep it out of the harness edits.
6. **Report.** Outcome, features covered, unreachable prerequisites, confirmed drift, product gaps. Run notes stay in `.scratch/`, uncommitted. No branch and no pull request for a maintenance run.

## Try it

A command-line bookmark tool should save and reopen a reading position.

Generate `verify-bookmarks`: Launch builds the tool once and points `BOOKMARKS_DIR` at `.scratch/verify/$RUN_ID/data`; Doctor prints the build revision and the data directory without writing. Drive saves position `p. 217` (a value the default never shows), exits, starts a new process against the same directory and reads the position back. The control opens a fresh directory and expects the documented default. Cleanup deletes the data directory and keeps the transcripts.

**Expected result.** A runnable check with its input, expected exit status, evidence location and a teardown that leaves the evidence readable: the transcript shows `p. 217` read back by a second process, and the control shows the default.

A "position saved" message proves little if the next launch forgets it; only the second process reading the value back does.

**Limit.** An unavailable platform or external service is a named coverage gap, recorded as `verified-unreachable` with its prerequisite, never a pass.
