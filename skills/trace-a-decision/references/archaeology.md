# Code archaeology

How to pull motivation out of git history and the repository itself.

## What this source contains

- Commit history: messages, dates, authors, diffs.
- Pull request descriptions, review comments and discussion threads (through `gh` or your host's CLI).
- Inline code comments, TODOs, FIXMEs, deprecation notes.
- Architectural decision records, if the repo keeps them.
- Tests. Names and assertions often encode the edge cases that motivated a change.
- Related files modified in the same commits (the co-change signal).
- CHANGELOG entries and release notes in the repo.
- Issue and ticket IDs mentioned in commit messages and pull request bodies.

This is the most trustworthy source, tied directly to the code, and the most complete. Everything that went through the repo should be here.

## How to search it

Expand the seed commit list:

```bash
# Full history of the file through renames
git log --follow --oneline -- <file>

# Pickaxe: commits that added or removed this exact text
git log -S '<exact_string_from_code>' -- <file>

# Or for patterns
git log -G '<regex>' -- <file>

# Who wrote each line and when
git blame -L <start>,<end> <file>

# Skip whitespace and moved-line noise in blame
git blame -w -M -C -L <start>,<end> <file>

# The full diff of a specific commit
git show <hash>

# Commits between two points affecting this file
git log <old>..<new> -p -- <file>
```

For each substantive commit, pull the pull request context:

```bash
# Find the pull request number from the merge commit or branch
git log -1 --format=%B <hash>

# Full pull request context: body, review comments, linked issues
gh pr view <number> --json title,body,author,createdAt,mergedAt,labels,closingIssuesReferences,comments,reviews,files

# The reviews and comments fields are where the real signal is
```

Look for out-of-band docs:

```bash
# Decision records often live in docs/adr/ or similar
rg -l -i 'architecture.decision' --glob '*.md'

# TODOs and FIXMEs near the target
rg -n -C2 '(TODO|FIXME|HACK|XXX|NOTE)' <target_file>

# Related tests; names often encode the why
rg -l '<symbol>' --glob '*test*'
```

## What good evidence looks like here

- A pull request description that explains the problem being solved, not just the change ("This fixes the pagination bug that caused X").
- A long review thread where alternatives were debated.
- An inline comment near the target line that explains a non-obvious constraint.
- A test named `test_handles_edge_case_when_X` that reveals an edge case motivating the code.
- A commit message that references a ticket or incident ID.
- A CHANGELOG entry that summarizes the user-visible rationale.

## Common pitfalls

- **Squash-merge flatlands.** If the repo squashes pull requests, individual commits in the branch history are lost. Fall back to the pull request body and comments.
- **Reformat commits.** A blame line that only reformatted or moved the code points at the wrong change. Rerun blame with `-w -M -C`, or blame the parent of that commit, until you reach the change that altered behaviour.
- **Misleading commit messages.** "Small refactor" sometimes hides an intentional behaviour change. Look at the diff, not the message.
- **Cargo-culted patterns.** The author may have copied a pattern without understanding why. Check whether the pattern originated earlier in the codebase and investigate that commit.
- **Bot commits and auto-merges.** Dependency bots and automated backports usually carry no motivation. Skip them when looking for intent.
- **Treating code as evidence of intent.** The code itself is not evidence for why it exists. Evidence comes from commit messages, pull requests, comments, tests and docs. Do not cite "the function is named X" as evidence of intent.

## What to return

Every commit, pull request or comment that bears on the question, with:

- the exact text, quoted;
- the hash, pull request number or `file:line`;
- author and date;
- whether it is direct (explicitly addresses the question) or circumstantial.
