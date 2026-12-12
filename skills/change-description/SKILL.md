---
name: change-description
description: "Open or shepherd a pull request: tidy the commits, write a body with the smallest visual, the evidence and the merge danger, then keep CI green without skipping hooks or tuning assertions. Triggers: open a PR, PR body, make this reviewable, CI is red, address review comments, check on a PR. Not for judging the code itself (review-a-change)."
---

# Change description

Three jobs, in order: tidy the commits, write the body, keep the pull request green. Do only the jobs the request needs. The commands use GitHub's `gh`; other forges have equivalents. Run `gh pr view <n>` before you state any pull request's status.

## Ground rules

- Open pull requests ready for review. One exception: when two open pull requests change the same lines, the later one is a draft (`gh pr ready <n> --undo`) whose body starts "Draft until #X merges", so every ready, green pull request can merge in any order. When #X lands, merge the main branch into the draft, run the checks, `gh pr ready <n>` and drop the note. Stacked work, clash tests and two checkouts of one codebase: [parallel pull requests](references/parallel-pull-requests.md).
- One concern per pull request. A pull request too large to explain in its body gets split, not polished.
- Merge only when the user asked you to merge, land or ship, and then with `gh pr merge <n> --match-head-commit $(git rev-parse HEAD)`, so a later push cannot land unverified.
- A project without a remote has no pull request: its change lands by commit. Say so instead of adding a remote.

## 1. Tidy the commits

- Titles are Conventional Commits: `type(scope): subject`, imperative, no trailing period, naming a real symbol when one carries the change. Example: `fix(relay): debounce state before publish`.
- In a shared repository or monorepo, tidy only your project's commits on its own branch. Never rewrite history the change does not own.
- Rewrite history only on a branch nobody else has pulled. Capture the tree first, then group the commits in dependency order: schema or storage, core logic, wiring, interface, tests. Amend when the fix belongs in the commit just made; make a new commit when it can stand apart.

```sh
ORIGINAL_TREE=$(git rev-parse 'HEAD^{tree}')
# rebase, squash, reorder ...
[ "$(git rev-parse 'HEAD^{tree}')" = "$ORIGINAL_TREE" ] || echo "TREE CHANGED: stop, do not push"
```

- Stop any agent or process that still holds the checkout before you commit, then read `git status`.
- Before each commit, scan the staged diff for secrets, adding the key prefixes your own providers use: `git diff --cached | grep -nE 'PRIVATE KEY|sk-[A-Za-z0-9_-]{16,}|AKIA[0-9A-Z]{16}'`.

Done when the tree check prints nothing, every title reads as `type(scope): subject`, and the secret scan prints nothing.

## 2. Write the body

The body is a briefing, not a lab notebook. A reviewer who has the diff learns why the change exists and how you proved it. Fill the template, drop any section with nothing to say, then edit the result for plain language with [plain-language-edit](../plain-language-edit/SKILL.md). No `## Test plan` boilerplate, no bullet list that restates the diff, no commit hashes, no file-by-file essay. `## Summary` holds the intent and one visual, not paragraphs.

```markdown
## Summary

<one or two sentences: why the change exists and the approach>

<the smallest visual that makes the point: pseudocode, call tree, file tree or diff>

## Evidence

- **Before:** <failing test, output or screenshot>
- **After:** <passing test, output or screenshot>
- **Run:** `<the exact command>`

## Merge danger

**Door:** one-way | two-way. <why, in one sentence>
**Blast radius:** <one phrase> <optional: who or what else it touches>
```

**Pick the smallest visual.** One is usual, two at most.

A call tree for runtime control flow:

```text
handleUpload
  validateFile
  storeBlob
    computeChecksum
  recordUpload
```

A shallow file tree for who owns what, or for a broad refactor:

```text
billing/
  invoices/   # builds and numbers invoices
  payments/   # talks to the payment provider
  reports/    # monthly totals, read only
```

A diff when the shape already exists and the point is what changes:

```diff
 on retry(job)
-  run the job again
+  if the job already finished
+    return its stored result
+  run the job again
```

**Evidence.** A screenshot when the change is visual; otherwise the same test or command, failing before and passing after. For a folder of captures a reviewer can check without rerunning anything, see [evidence-pack](../evidence-pack/SKILL.md).

**Merge danger.** A two-way door reverts cheaply. Migrations, deletions, published packages and live deploys are one-way. Find the blast radius with [change-impact](../change-impact/SKILL.md) and paste its one-line verdict.

Done when every kept section has content, the Run line is a command a reviewer can paste, and the Door line says one-way or two-way with a reason.

## 3. Keep it green

Order: merge conflicts first, then review comments, then CI, batched into one push so the checks restart once. The full procedure for conflicts, review comments, CI failures, safe force pushes and waiting is in [shepherding](references/shepherding.md).

Hard rules, no exceptions:

- Never skip hooks (`--no-verify`).
- Never rewrite history on a branch others may have pulled.
- Never tweak a test's expected values to get a pass. Change an assertion only when the behaviour genuinely changed and the assertion was pinned to the old behaviour.
- Never bypass a failing check by marking it not required. Mark the pull request ready only when every check is green and no review comment is unresolved.
- An empty `gh pr checks <n>` is not green. Confirm the expected jobs ran. GitHub runs workflows only from `.github/workflows/` at the repository root, so a workflow file inside a subfolder never runs and every pull request shows no failing check.
- Stop after three rounds of fix, push and recheck that are still not green, or when the next fix needs a design choice. Summarise what is still broken and hand back.

Done when `gh pr checks <n>` lists every expected job as passing and every review thread is fixed, dismissed with a reason, or waiting on the human.

## Report

The pull request URL, the fixes applied (one commit per fix), the comments fixed and those dismissed with reasons, the current check state, and what needs the human.

## Try it

A patch changes date sorting and adds a test for equal dates. The body might read:

~~~markdown
## Summary

Entries with the same date came back in an unstable order; the sort now breaks ties by insertion order.

```diff
 sort entries by date
+  then by insertion order when dates are equal
```

## Evidence

- **Before:** `test_equal_dates_keep_order` fails: B, A came back as A, B.
- **After:** the same test passes.
- **Run:** `pytest tests/test_sort.py -k equal_dates`

## Merge danger

**Door:** two-way. Sorting only changes what is rendered; reverting restores the old view.
**Blast radius:** every list sorted by date.
~~~

**Expected result.** A review description covers the tie case, the passing command and the remaining integration risk.

For equal-date entries arriving as B, A, the body shows whether they stay B, A and which check exercised that case. It separates a code-only rollback from persisted changes. If a migration had rewritten stored order, the door would be one-way, and the body would say what evidence or backup recovers it.

**Limit.** Draft text alone does not establish that CI ran or that a change was merged. Read `gh pr checks <n>` and `gh pr view <n>` before saying either.
