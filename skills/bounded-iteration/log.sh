#!/usr/bin/env bash
# Append a well-formed row to a show-me-your-work decision log (TSV).
# Usage: log.sh <logfile> <phase> <decision> <why> <evidence> <result>
set -euo pipefail

if [ "$#" -ne 6 ]; then
	printf 'usage: log.sh <logfile> <phase> <decision> <why> <evidence> <result>\n' >&2
	exit 1
fi

logfile="$1"
shift

# Local edit: split the raw path with parameter expansion, never dirname or
# basename, whose command substitution strips a trailing newline. A path with
# CR or LF, or ending in a space, cannot be one exclude line: test the raw
# argument and $PWD here, before any substitution, then append the row without
# touching git.
case "$logfile" in
	*/*) logdir="${logfile%/*}" logname="${logfile##*/}"; [ -n "$logdir" ] || logdir=/ ;;
	*) logdir=. logname="$logfile" ;;
esac
exclude_ok=1
case "$logfile" in *$'\r'*|*$'\n'*|*' ') exclude_ok=0 ;; esac
case "$PWD" in *$'\r'*|*$'\n'*) exclude_ok=0 ;; esac

[ -d "$logdir" ] || mkdir -p -- "$logdir"

# Use `>>` here, never `>`. A network mount can fail this test for a log
# that exists. Then the cost is one stray header line, not the rows.
if [ ! -s "$logfile" ]; then
	printf 'ts\tphase\tdecision\twhy\tevidence\tresult\n' >> "$logfile"
fi

# Keep a log inside a git worktree out of `git status` without editing the
# repository's .gitignore. A log that is already tracked or ignored is left alone.
# A failure only warns: a read-only .git or an older git must not cost the row.
# Local edit: the tracked test reads the name as a literal path (:(literal)), so
# a log named *.md or a[b].tsv is not matched as a pattern; the exclude entry has
# \ * ? [ ] escaped, and a missing final newline in the exclude file is added first.
if [ "$exclude_ok" = 0 ]; then
	printf 'log.sh: %s has a CR, LF or trailing space, so it is not added to info/exclude and git status may list it\n' "$logfile" >&2
elif command -v git >/dev/null 2>&1 &&
	[ "$(git -C "$logdir" rev-parse --is-inside-work-tree 2>/dev/null)" = true ]; then
	# Local edit: git resolves a linked folder to its real name, which the raw
	# checks above never saw. Read that prefix once; when the lookup fails or the
	# name holds CR or LF (a nonempty prefix ends in /), append only the row.
	prefix_ok=1
	prefix="$(git -C "$logdir" rev-parse --show-prefix 2>/dev/null)" || prefix_ok=0
	case "$prefix" in *$'\r'*|*$'\n'*) prefix_ok=0 ;; ''|*/) ;; *) prefix_ok=0 ;; esac
	if [ "$prefix_ok" = 0 ]; then
		printf 'log.sh: git resolves the folder of %s to a name with a CR or LF, or could not resolve it, so it is not added to info/exclude and git status may list it\n' "$logfile" >&2
	elif ! git -C "$logdir" ls-files --error-unmatch -- ":(literal)$logname" >/dev/null 2>&1 &&
		! git -C "$logdir" check-ignore -q -- "./$logname"; then
		{
			exclude="$(git -C "$logdir" rev-parse --path-format=absolute --git-path info/exclude)" &&
				mkdir -p "$(dirname "$exclude")" &&
				entry="$(printf '/%s%s' "$prefix" "$logname" | sed 's/[][\\*?]/\\&/g')" &&
				{ [ ! -s "$exclude" ] || [ -z "$(tail -c 1 "$exclude")" ] || printf '\n' >> "$exclude"; } &&
				printf '%s\n' "$entry" >> "$exclude"
		} 2>/dev/null ||
			printf 'log.sh: could not add %s to info/exclude, so git status lists it\n' "$logfile" >&2
	fi
fi

ts="$(date -u +%Y-%m-%dT%H:%M:%SZ)"
# Strip tabs/newlines/CR so cells stay on one line, and prefix any cell
# whose first char a spreadsheet would parse as a formula (=, +, -, @)
# or a TSV reader as an opening field quote (") with a single quote.
# The skill expects this log to be read in
# spreadsheets, so attacker-controlled evidence (PR titles, filenames,
# generated text) must not become formula execution when a reviewer
# opens the file.
clean() {
	local v
	v=$(printf '%s' "$1" | tr '\t\n\r' '   ')
	case "$v" in
		=*|+*|-*|@*|\"*) printf "'%s" "$v" ;;
		*) printf '%s' "$v" ;;
	esac
}
# A shell printf goes through stdio, which hands a row longer than its buffer
# to the kernel in pieces that parallel writers interleave.
# binmode drops the :utf8 layer PERL_UNICODE adds. syswrite refuses it on
# STDOUT, and on STDIN it decodes the row, which corrupts non-ASCII bytes.
# A short write sets no $!, so it reports its byte counts instead.
printf -v row '%s\t%s\t%s\t%s\t%s\t%s\n' \
	"$ts" "$(clean "$1")" "$(clean "$2")" "$(clean "$3")" "$(clean "$4")" "$(clean "$5")"
# perl runs once before it gets the row. A perl that is missing, a shim that
# fails, or one PERL5OPT breaks would otherwise take the row with it.
if [ "$(perl -e 'print "ok"' 2>/dev/null </dev/null)" = ok ]; then
	printf '%s' "$row" |
		perl -e 'binmode STDIN; binmode STDOUT; local $/; $_ = <STDIN>;
			my $n = syswrite(STDOUT, $_) // die "log.sh: $!\n";
			$n == length or die "log.sh: short write, appended $n of ", length, " bytes of the row\n"' \
			>> "$logfile"
else
	printf '%s' "$row" >> "$logfile"
fi
