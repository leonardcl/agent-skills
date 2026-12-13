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
  local line value sq="'\\''" q="'"; line=$(grep -E -- "^${1}=" "$ENV_FILE" | tail -n1) || return 1
  line=${line%$'\r'}   # a CRLF file (a Windows editor): drop the CR so the quotes still match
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
# Set by _env_guard: ENV_FILE's folder and name, where to stage its next
# version, and 1 when that is beside it in a work tree (write_env then checks
# the real staging name as well).
_ENV_DIR="" _ENV_BASE="" _ENV_STAGE="" _ENV_BESIDE=0
_env_cleanup() { [[ -n "$_ENV_TMP" ]] && rm -f "$_ENV_TMP"; _ENV_TMP=""; }
# _env_dev PATH prints the device number of PATH (GNU stat, then BSD stat).
_env_dev() { stat -c %d "$1" 2>/dev/null || stat -f %d "$1"; }
# _env_git ARGS runs git in ENV_FILE's folder.
_env_git() { git -C "$_ENV_DIR" "$@"; }
# _env_ignored NAME: 0 when git's ignore rules match NAME in ENV_FILE's folder,
# 1 when they do not, 2 when git fails. "./" keeps a leading colon literal.
_env_ignored() {
  local rc=0
  _env_git check-ignore -q --no-index -- "./$1" 2>/dev/null || rc=$?
  (( rc <= 1 )) || rc=2
  return "$rc"
}

# _env_phys VAR DIR sets VAR to DIR's physical path; the "x" keeps a trailing
# newline that command substitution would drop.
_env_phys() {
  local _wp; _wp=$(unset CDPATH; cd -P -- "$2" 2>/dev/null && pwd && echo x) || return 1
  printf -v "$1" '%s' "${_wp%$'\nx'}"
}

# _env_walk counts the .git entries (file, directory or link) in the physical
# ancestors of ENV_FILE's folder, up to /, into _ENV_GITS, and sets _ENV_ROOT
# to the nearest folder holding one. Every entry counts: a linked work tree
# inside its main work tree has its own index, and the main index can track the
# same path. Fails when a folder cannot be searched.
_ENV_GITS=0 _ENV_ROOT=""
_env_walk() {
  local p
  _ENV_GITS=0 _ENV_ROOT=""
  _env_phys p "$_ENV_DIR" || return 1
  while :; do
    [[ -x "$p" ]] || return 1
    if [[ -e "$p/.git" || -L "$p/.git" ]]; then
      _ENV_GITS=$((_ENV_GITS + 1)); _ENV_ROOT=${_ENV_ROOT:-$p}
    fi
    [[ "$p" == / ]] && return 0
    p=${p%/*}; p=${p:-/}
  done
}

# _env_tracked_here: 0 when no file git tracks in ENV_FILE's folder is the
# same file as ENV_FILE or has a byte outside printable ASCII, 1 when one is
# the same file, 3 when one has such a byte (the filesystem may fold it onto
# an ASCII name, as U+017F folds onto s), 2 when git cannot list them. The
# subshell keeps LC_ALL=C (bytes, not characters) local; the "/ok" entry,
# which no tracked name can be, says the listing finished.
_env_tracked_here() (
  LC_ALL=C; e="" ok=0 rc=0
  while IFS= read -r -d '' e; do
    if [[ "$e" == /ok ]]; then ok=1; continue; fi
    if [[ "$_ENV_DIR/$e" -ef "$ENV_FILE" ]]; then rc=1
    elif (( rc == 0 )) && [[ "$e" == *[![:print:]]* ]]; then rc=3; fi
  done < <(_env_git ls-files -z -- ':(glob)*' 2>/dev/null && printf '/ok\0')
  (( ok )) || exit 2
  exit "$rc"
)
# _env_where: 0 when ENV_FILE's folder is in exactly one git work tree, 1 when
# it is confirmed outside any repository, 3 when more than one repository
# holds it, 2 when that cannot be told.
_env_where() {
  local out="" rc=0
  _env_walk || return 2
  (( _ENV_GITS > 1 )) && return 3
  if command -v git >/dev/null 2>&1; then
    out=$(_env_git rev-parse --is-inside-work-tree 2>/dev/null) || rc=$?
    if (( rc == 0 )); then [[ "$out" == true ]] && (( _ENV_GITS == 1 )) && return 0; return 2; fi
  fi
  # No work tree found, or no git: outside only when no ancestor holds a .git.
  (( _ENV_GITS == 0 )) && return 1
  return 2
}

# _env_guard runs before ask_secret and write_env read, ask or write. It
# refuses an ENV_FILE with a line break or no file name, a file name with a
# non-ASCII or control byte, a symlink or another non-regular file, a folder
# it cannot write in, a GIT_DIR, GIT_WORK_TREE or GIT_INDEX_FILE override, a
# place inside more than one repository, a file git tracks (in any letter
# case, or under a name that resolves to the same file) or does not ignore, a
# folder where git tracks a non-ASCII name, and any place where git fails or the repository
# cannot be confirmed. On success it picks where to stage the next version:
# inside a git work tree that is the work tree's own .git folder, or a linked
# work tree's folder under .git/worktrees/, when it is on the same device (git
# never stages a path through a .git folder, so a staging file a SIGKILL
# leaves behind holds no committable secret); outside a repository, ENV_FILE's
# own folder. Any other git directory (a separate one can sit inside another
# work tree) or another device (a rename would turn into a copy): stage beside
# the file, but only if git ignores the staging name. It never falls back to
# staging beside the file after an error.
_env_guard() {
  local rc=0 out gitdir
  _ENV_STAGE="" _ENV_BESIDE=0
  case "$ENV_FILE" in *$'\n'*|*$'\r'*)
    warn "ENV_FILE holds a line break, so git cannot check it. Set ENV_FILE to a plain path and re-run."
    return 1 ;;
  esac
  # Parameter expansion, not dirname or basename: command substitution would
  # drop a trailing newline from the name.
  case "$ENV_FILE" in */*) _ENV_DIR=${ENV_FILE%/*}; _ENV_DIR=${_ENV_DIR:-/} ;; *) _ENV_DIR=. ;; esac
  [[ "$_ENV_DIR" == [/.]* ]] || _ENV_DIR=./$_ENV_DIR   # a leading - is no option
  _ENV_BASE=${ENV_FILE##*/}
  case "$_ENV_BASE" in ""|.|..)
    warn "ENV_FILE ($ENV_FILE) names no file. Set ENV_FILE to a file path and re-run."
    return 1 ;;
  esac
  # Git folds letter case for ASCII only, so a non-ASCII name could be a
  # tracked file under another case. Bytes, not characters: LC_ALL=C.
  if ( LC_ALL=C; [[ "$_ENV_BASE" == *[![:print:]]* ]] ); then
    warn "The file name of $ENV_FILE has a non-ASCII or control character, so git cannot say whether it tracks the same file under another letter case. Set ENV_FILE to a plain ASCII file name and re-run."
    return 1
  fi
  if [[ -L "$ENV_FILE" ]]; then
    warn "$ENV_FILE is a symlink, so nothing is read or written through it. Set ENV_FILE to the real file's path and re-run."
    return 1
  fi
  if [[ -e "$ENV_FILE" && ! -f "$ENV_FILE" ]]; then
    warn "$ENV_FILE exists and is not a regular file, so nothing is read or replaced. Set ENV_FILE to a file path and re-run."
    return 1
  fi
  if [[ ! -d "$_ENV_DIR" || ! -w "$_ENV_DIR" || ! -x "$_ENV_DIR" ]]; then
    warn "Cannot write in $_ENV_DIR, the folder of $ENV_FILE, so the new value could not be saved there. Fix its permissions or set ENV_FILE elsewhere, and re-run."
    return 1
  fi
  if [[ -n "${GIT_DIR+x}${GIT_WORK_TREE+x}${GIT_INDEX_FILE+x}" ]]; then
    warn "GIT_DIR, GIT_WORK_TREE or GIT_INDEX_FILE is set, so git could answer for another repository than $ENV_FILE's. Unset it and re-run."
    return 1
  fi
  _env_where || rc=$?
  if (( rc == 1 )); then _ENV_STAGE=$_ENV_DIR; return 0; fi
  if (( rc == 3 )); then
    warn "The destination ($ENV_FILE) sits inside more than one git repository; write it outside or set ENV_FILE elsewhere."
    return 1
  fi
  if (( rc )); then
    warn "Cannot confirm that git would leave $ENV_FILE alone: git failed there, a parent folder holds a .git, or a parent folder cannot be read. Run git status in that folder and fix what it reports, or set ENV_FILE outside the repository."
    return 1
  fi
  rc=0; out=$(_env_git ls-files -- ":(icase,literal)$_ENV_BASE" 2>/dev/null) || rc=$?
  if (( rc )); then
    warn "git could not say whether it tracks $ENV_FILE (status $rc). Run git status in that folder and fix what it reports."
    return 1
  fi
  if [[ -n "$out" ]]; then
    warn "git tracks $ENV_FILE (or a name that differs only in letter case), so a secret saved there would go into the next commit. Untrack it with git rm --cached and ignore it, or set ENV_FILE to an ignored path."
    return 1
  fi
  rc=0; _env_tracked_here || rc=$?
  if (( rc == 2 )); then
    warn "git could not list the files it tracks in $_ENV_DIR, so it cannot tell whether one of them is $ENV_FILE. Run git status in that folder and fix what it reports."
    return 1
  fi
  if (( rc == 1 )); then
    warn "git tracks a file in $_ENV_DIR that is the same file as $ENV_FILE under another name, so a secret saved there would go into the next commit. Set ENV_FILE to an ignored path and re-run."
    return 1
  fi
  if (( rc )); then
    warn "git tracks a file with a non-ASCII name in $_ENV_DIR, and this filesystem may treat it as the same file as $ENV_FILE. Set ENV_FILE to a folder where git tracks only ASCII names, and re-run."
    return 1
  fi
  rc=0; _env_ignored "$_ENV_BASE" || rc=$?
  if (( rc == 1 )); then
    warn "git does not ignore $ENV_FILE. Add it to .gitignore, or set ENV_FILE to an ignored path, and re-run."
    return 1
  fi
  if (( rc )); then
    warn "git could not say whether it ignores $ENV_FILE. Run git status in that folder and fix what it reports."
    return 1
  fi
  rc=0; gitdir=$(_env_git rev-parse --absolute-git-dir 2>/dev/null) || rc=$?
  if (( rc )) || [[ ! -d "$gitdir" ]]; then
    warn "git could not name the git directory for $ENV_FILE, so there is no safe place to stage it. Run git status in that folder and fix what it reports."
    return 1
  fi
  # Physically this work tree's own .git, or under .git/worktrees/: see above.
  _env_phys gitdir "$gitdir" || gitdir=""
  if [[ "$gitdir" == "$_ENV_ROOT/.git" || "$gitdir" == */.git/worktrees/* ]] &&
     [[ "$(_env_dev "$gitdir")" == "$(_env_dev "$_ENV_DIR")" ]]; then
    _ENV_STAGE=$gitdir; return 0
  fi
  rc=0; _env_ignored "$_ENV_STAGE_PATTERN" || rc=$?
  if (( rc )); then
    warn "Add .env-wizard.* to .gitignore: a staging file next to $ENV_FILE would not be ignored by git."
    return 1
  fi
  _ENV_STAGE=$_ENV_DIR _ENV_BESIDE=1
}

# write_env KEY VALUE upserts KEY='VALUE' into ENV_FILE (replaces any existing
# line) and sets $KEY. Idempotent. Atomic: the new file is staged at mode 0600
# where _env_guard says and renamed over ENV_FILE, so an interrupted save leaves
# the old file whole. Refuses what _env_guard refuses.
write_env() {
  local key="$1" value="$2" rc=0 sq="'\\''"
  _env_guard || return 1
  trap '_env_cleanup' EXIT
  trap '_env_cleanup; exit 130' INT TERM HUP
  _ENV_TMP=$(umask 077 && mktemp "$_ENV_STAGE/$_ENV_STAGE_PATTERN") || { warn "cannot stage a file in $_ENV_STAGE"; return 1; }
  # Beside ENV_FILE in a work tree: the real staging name must be ignored too,
  # checked while the file is still empty.
  if (( _ENV_BESIDE )); then
    _env_ignored "${_ENV_TMP##*/}" || rc=$?
    if (( rc )); then
      warn "git does not ignore $_ENV_TMP; add .env-wizard.* to .gitignore. Nothing was written."
      _env_cleanup; return 1
    fi
  fi
  if [[ -e "$ENV_FILE" ]]; then
    grep -vE -- "^${key}=" "$ENV_FILE" > "$_ENV_TMP" || rc=$?
    # grep exits 1 when no line is left to keep; anything above 1 is a read error.
    if (( rc > 1 )); then warn "could not read $ENV_FILE, so it was left unchanged"; _env_cleanup; return 1; fi
  fi
  printf "%s='%s'\n" "$key" "${value//\'/$sq}" >> "$_ENV_TMP"
  mv -f -- "$_ENV_TMP" "$ENV_FILE"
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
