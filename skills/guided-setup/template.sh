#!/usr/bin/env bash
#
# A wizard walks a human through a manual procedure, step by step.
# Generated from the guided-setup skill's template.sh.
#
# Everything above the "STAGES" marker is the wizard library: do not hand-edit
# it. Author the per-step stages below the marker.
#
# The library writes only to the local ENV_FILE and opens URLs in the human's
# own browser. It never sends a value to any service or CI; if a value must
# reach one, the human does that step by hand and the wizard says so.

set -euo pipefail

# ──────────────────────────────────────────────────────────────────────────
# Wizard library: the same UX in every wizard.
# ──────────────────────────────────────────────────────────────────────────

if [[ -t 1 ]] && command -v tput >/dev/null 2>&1 && [[ "$(tput colors 2>/dev/null || echo 0)" -ge 8 ]]; then
  BOLD=$(tput bold || true); DIM=$(tput dim || printf '\033[2m'); RESET=$(tput sgr0 || true)
  BLUE=$(tput setaf 4 || true); GREEN=$(tput setaf 2 || true); YELLOW=$(tput setaf 3 || true)
else
  BOLD=""; DIM=""; RESET=""; BLUE=""; GREEN=""; YELLOW=""
fi

# Author sets this at the top of the stages section.
TOTAL_STAGES=0

# Stages print a separator by default so earlier steps stay in the scrollback.
# Pass --clear (or set WIZARD_CLEAR=1) to wipe the terminal at each stage so
# only the current step is on screen.
WIZARD_CLEAR="${WIZARD_CLEAR:-0}"
for _arg in "$@"; do [[ "$_arg" == "--clear" ]] && WIZARD_CLEAR=1; done

_STAGE_INDEX=0
ENV_FILE="${ENV_FILE:-.env}"
WRITTEN_ENV=()    # KEYs written to ENV_FILE this run
SKIPPED=()        # things the human still has to do by hand

# _clear separates stages. Default: print a rule. With --clear and a terminal:
# wipe the screen so only the current step is visible. Piped logs never clear.
_clear() {
  if [[ "$WIZARD_CLEAR" != 1 || ! -t 1 ]]; then
    printf '\n%s%s%s\n' "$DIM" "──────────────────────────────────────────────────────────────────────" "$RESET"
    return 0
  fi
  if command -v tput >/dev/null 2>&1 && tput clear 2>/dev/null; then return 0; fi
  printf '\033[2J\033[3J\033[H'
}

# banner "Title" shows the opening frame: what this wizard does.
banner() {
  _clear
  printf '\n%s%s  %s%s\n' "$BOLD" "$BLUE" "$1" "$RESET"
  printf '%s  %s stages%s\n\n' "$DIM" "$TOTAL_STAGES" "$RESET"
  printf '%s  You drive the browser; this wizard tells you exactly what to do and\n' "$DIM"
  printf '  captures the values you copy back. Stop any time with Ctrl-C and re-run\n'
  printf '  later, since it remembers values already saved.%s\n' "$RESET"
  pause "Ready to start?"
}

# stage "Name" separates from the previous stage (rule, or clear with --clear),
# then announces the stage and shows progress.
stage() {
  _clear
  _STAGE_INDEX=$((_STAGE_INDEX + 1))
  printf '\n%s%s▸ Stage %s/%s · %s%s\n' \
    "$BOLD" "$BLUE" "$_STAGE_INDEX" "$TOTAL_STAGES" "$1" "$RESET"
}

# say "..." prints a plain instruction line.
say()  { printf '  %s\n' "$1"; }
# step "..." is a numbered-feeling action the human takes in the browser.
step() { printf '  %s•%s %s\n' "$BLUE" "$RESET" "$1"; }
note() { printf '  %s%s%s\n' "$DIM" "$1" "$RESET"; }
warn() { printf '  %s! %s%s\n' "$YELLOW" "$1" "$RESET"; }

# open_url URL opens it in the human's browser, cross-platform incl. WSL.
open_url() {
  local url="$1"
  printf '  %s↗ opening%s %s\n' "$GREEN" "$RESET" "$url"
  { if   command -v wslview     >/dev/null 2>&1; then wslview "$url"
    elif command -v explorer.exe >/dev/null 2>&1; then explorer.exe "$url"
    elif command -v xdg-open    >/dev/null 2>&1; then xdg-open "$url"
    elif command -v open        >/dev/null 2>&1; then open "$url"
    else false; fi
  } >/dev/null 2>&1 || warn "couldn't open a browser, so visit it manually: $url"
}

# pause "msg" waits for the human to confirm they've done the manual part.
pause() {
  printf '  %s%s%s ' "$DIM" "${1:-Press Enter to continue}" "$RESET"
  read -r _ || true
}

# confirm "question" is a y/N gate; returns success on yes.
confirm() {
  local reply=""
  printf '  %s? %s [y/N] ' "$YELLOW" "$1"
  read -r reply || true
  [[ "$reply" =~ ^[Yy] ]]
}

# _existing KEY: current value of KEY in ENV_FILE, if any, with write_env's single
# quotes or a plain dotenv double-quoted value undone. Never reads through a symlink.
_existing() {
  [[ -f "$ENV_FILE" && ! -L "$ENV_FILE" ]] || return 1
  local line value sq="'\\''" q="'"; line=$(grep -E "^${1}=" "$ENV_FILE" | tail -n1) || return 1
  value="${line#*=}"
  if [[ "$value" == \'*\' ]]; then value="${value:1:${#value}-2}"; value="${value//"$sq"/$q}"
  elif [[ "$value" == \"*\" ]]; then
    value="${value:1:${#value}-2}"
    [[ "$value" == *[\\\$\"]* ]] && return 1   # escapes, $ or ": can't decode safely; ask again
  fi
  printf '%s' "$value"
}

# ask KEY "Prompt" reads a value into $KEY. Offers the existing .env value as
# a default on re-runs (Enter keeps it). Visible input (non-secret), edited
# with Readline. Fails at EOF with no input.
ask() {
  local key="$1" prompt="$2" current input s=$'\001' e=$'\002' p rc=0
  current=$(_existing "$key" || true)
  # Readline needs the colour codes wrapped in \001..\002 to place the cursor.
  p="  $s$BOLD$e$prompt$s$RESET$e "
  [[ -n "$current" ]] && p+="$s$DIM$e[Enter keeps current]$s$RESET$e "
  read -e -r -p "$p" input || rc=1
  if (( rc )) && [[ -z "$input" ]]; then return 1; fi
  [[ -z "$input" && -n "$current" ]] && input="$current"
  printf -v "$key" '%s' "$input"
}

# ask_secret KEY "Prompt" is like ask, but input is hidden. Refuses (see
# _env_guard) before it asks when ENV_FILE is no place for a secret.
ask_secret() {
  local key="$1" prompt="$2" current input rc=0
  _env_guard || return 1
  current=$(_existing "$key" || true)
  if [[ -n "$current" ]]; then
    printf '  %s%s%s %s[Enter keeps current]%s ' "$BOLD" "$prompt" "$RESET" "$DIM" "$RESET"
  else
    printf '  %s%s%s ' "$BOLD" "$prompt" "$RESET"
  fi
  read -rs input || rc=1
  printf '\n'
  if (( rc )) && [[ -z "$input" ]]; then return 1; fi
  [[ -z "$input" && -n "$current" ]] && input="$current"
  printf -v "$key" '%s' "$input"
}

# _env_cleanup removes a half-written staging file after an interrupt or failure.
_ENV_TMP=""
_ENV_STAGE_PATTERN=".env-wizard.XXXXXX"   # mktemp pattern; the probe checks this same name
_env_cleanup() { [[ -n "$_ENV_TMP" ]] && rm -f "$_ENV_TMP"; _ENV_TMP=""; }
# _env_dev PATH prints the device number of PATH (GNU stat, then BSD stat).
_env_dev() { stat -c %d "$1" 2>/dev/null || stat -f %d "$1"; }
# _env_git ARGS runs git in ENV_FILE's directory.
_env_git() { git -C "$(dirname "$ENV_FILE")" "$@"; }
_env_in_worktree() {
  command -v git >/dev/null 2>&1 && [[ "$(_env_git rev-parse --is-inside-work-tree 2>/dev/null)" == true ]]
}
# _env_ignored NAME: git's ignore rules match NAME in ENV_FILE's directory.
_env_ignored() { _env_git check-ignore -q --no-index -- "$1" 2>/dev/null; }

# _env_stage_dir prints where to stage ENV_FILE's next version. Inside a git
# work tree that is the repository's git directory when it is on the same device
# (git never lists or stages it, so a staging file a SIGKILL leaves behind holds
# no committable secret); outside a repository, ENV_FILE's own directory. When
# the git directory is on another device a rename would turn into a copy, so
# stage beside the file, but only if git ignores the staging name.
_env_stage_dir() {
  local dir gitdir
  dir=$(dirname "$ENV_FILE")
  _env_in_worktree && gitdir=$(_env_git rev-parse --absolute-git-dir 2>/dev/null) || { printf '%s' "$dir"; return 0; }
  if [[ "$(_env_dev "$gitdir")" == "$(_env_dev "$dir")" ]]; then printf '%s' "$gitdir"; return 0; fi
  if _env_ignored "$_ENV_STAGE_PATTERN"; then printf '%s' "$dir"; return 0; fi
  warn "Add .env-wizard.* to .gitignore: a staging file next to $ENV_FILE would not be ignored by git." >&2
  return 1
}

# _env_guard refuses an ENV_FILE that is a symlink, or that sits in a git work
# tree where git tracks it or does not ignore it (or its staging file).
# ask_secret and write_env call it before they read, ask or write.
_env_guard() {
  local base; base=$(basename "$ENV_FILE")
  if [[ -L "$ENV_FILE" ]]; then
    warn "$ENV_FILE is a symlink, so nothing is read or written through it. Set ENV_FILE to the real file's path and re-run."
    return 1
  fi
  _env_in_worktree || return 0
  if _env_git ls-files --error-unmatch -- ":(literal)$base" >/dev/null 2>&1; then
    warn "git tracks $ENV_FILE, so a secret saved there would go into the next commit. Untrack it with git rm --cached and ignore it, or set ENV_FILE to an ignored path."
    return 1
  fi
  if ! _env_ignored "$base"; then
    warn "git does not ignore $ENV_FILE. Add it to .gitignore, or set ENV_FILE to an ignored path, and re-run."
    return 1
  fi
  _env_stage_dir >/dev/null
}

# write_env KEY VALUE upserts KEY='VALUE' into ENV_FILE (replaces any existing
# line) and sets $KEY. Idempotent. Atomic: the new file is staged at mode 0600 in
# the git directory (or ENV_FILE's own directory outside a repository, see
# _env_stage_dir) and renamed over it, so an interrupted save leaves the old file
# whole. Refuses what _env_guard refuses.
write_env() {
  local key="$1" value="$2" stage rc=0 sq="'\\''"
  _env_guard || return 1
  stage=$(_env_stage_dir) || return 1
  trap '_env_cleanup' EXIT
  trap '_env_cleanup; exit 130' INT TERM HUP
  _ENV_TMP=$(umask 077 && mktemp "$stage/$_ENV_STAGE_PATTERN") || { warn "cannot stage a file in $stage"; return 1; }
  # Beside ENV_FILE in a work tree: the real staging name must be ignored too,
  # checked while the file is still empty.
  if [[ "$stage" == "$(dirname "$ENV_FILE")" ]] && _env_in_worktree && ! _env_ignored "$(basename "$_ENV_TMP")"; then
    warn "git does not ignore $_ENV_TMP; add .env-wizard.* to .gitignore. Nothing was written."
    _env_cleanup; return 1
  fi
  if [[ -e "$ENV_FILE" ]]; then
    grep -vE "^${key}=" "$ENV_FILE" > "$_ENV_TMP" || rc=$?
    # grep exits 1 when no line is left to keep; anything above 1 is a read error.
    if (( rc > 1 )); then warn "could not read $ENV_FILE, so it was left unchanged"; _env_cleanup; return 1; fi
  fi
  printf "%s='%s'\n" "$key" "${value//\'/$sq}" >> "$_ENV_TMP"
  mv -f "$_ENV_TMP" "$ENV_FILE"
  _ENV_TMP=""
  trap - EXIT INT TERM HUP
  printf -v "$key" '%s' "$value"
  WRITTEN_ENV+=("$key")
  printf '  %s✓ wrote%s %s → %s\n' "$GREEN" "$RESET" "$key" "$ENV_FILE"
}

# finish separates, then shows a closing summary of everything configured.
finish() {
  _clear
  printf '\n%s%s  ✓ Setup complete%s\n' "$BOLD" "$GREEN" "$RESET"
  (( ${#WRITTEN_ENV[@]} ))    && note "wrote ${#WRITTEN_ENV[@]} value(s) to $ENV_FILE: ${WRITTEN_ENV[*]}"
  if (( ${#SKIPPED[@]} )); then
    printf '\n'; warn "still to do by hand:"
    for s in "${SKIPPED[@]}"; do note "  - $s"; done
  fi
  printf '\n'
}

# ──────────────────────────────────────────────────────────────────────────
# STAGES: author this section. One stage() per step the human takes.
# Replace the example below. Set TOTAL_STAGES to match the stages you write.
# Keep every stage inside run_wizard and the last line as is: bash then parses
# the whole file before the first prompt, so an edit mid-run can't break it.
# ──────────────────────────────────────────────────────────────────────────

run_wizard() {

TOTAL_STAGES=1

banner "Local settings"

# ── Example stage: replace with your real steps ───────────────────────────
stage "Settings page: one value into .env"
say "We'll copy one value from the service's settings page into $ENV_FILE. The wizard sends it nowhere; keep that file out of git and out of synced folders."
open_url "https://example.com/settings"
step "On the settings page, find the value this project needs and copy it."
ask_secret EXAMPLE_VALUE "Paste the value:"
write_env EXAMPLE_VALUE "$EXAMPLE_VALUE"
# ──────────────────────────────────────────────────────────────────────────

finish
}

run_wizard "$@"; exit
