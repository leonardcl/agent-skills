---
name: merge-by-intent
description: "Resolve an in-progress git merge or rebase by tracing each side's intent to its commits and keeping both. Triggers: merge conflict, rebase stopped, conflict markers, both modified, lockfile conflict, finish this merge. Not for judging whether the merged change is safe to ship (change-impact)."
---

# Merge by intent

Resolve overlapping edits while preserving the behavior of both branches. Work hunk by hunk on a branch and follow your project's git rules; do not reach for commands that discard work in bulk (`git stash`, `git checkout .`, `git reset --hard`) in the middle of a resolution.

Tools, not shortcuts: `git rerere` replays a resolution you already made once. `git checkout --ours <path>` or `--theirs <path>` is for a whole file that only one side should own, and it is never a way to skip reading the hunk.

## Steps

1. **See the current state.** Run `git diff --name-only --diff-filter=U` for the conflicting files, `git status` for whether this is a merge or a rebase and which commit it stopped on, and `git log --oneline --graph` for what is being merged into what. Search the tree for conflict markers so nothing is missed. Done when you have the full list of conflicting files and know which operation is in progress.
2. **Find the primary sources for each conflict.** Read the base and both tips, then work out why each change was made: read the commit messages and diffs on both sides (`git log -p <base>..<side> -- <file>`), the pull requests and the original issues or tickets. Explain each side through the entry point or test that motivated it. Done when you can state each side's intent in one sentence.
3. **Resolve each hunk against the resulting contract.** Preserve both intents where possible. Where they are incompatible, pick the one that matches the merge's stated goal and note the trade-off; a genuinely conflicting product decision goes to the user before you choose a winner. Do not invent new behavior, do not refactor while resolving, and keep each edit minimal and readable. Always resolve; never `--abort` to escape a conflict. Done when no hunk is left unresolved.
4. **Chase renamed and removed names.** When one side renamed or removed something, search the merged tree for every old name: code, tests, serialized fixtures and configuration. Keep both branches' meaningful assertions. A write to an old key can compile, typecheck and still drop the value, for example when it sits inside an object spread passed to an update call. Done when the search for every removed name comes back empty or each hit is intended.
5. **Regenerate lockfiles.** Never hand-merge `package-lock.json`, `pnpm-lock.yaml`, `yarn.lock`, `uv.lock`, `poetry.lock`, `Cargo.lock` or similar. Take either side's version, then regenerate it from the merged manifest without running install scripts: `npm install --package-lock-only --ignore-scripts`, `pnpm install --lockfile-only --ignore-scripts`, `uv lock`, `poetry lock`. `npm ci` and `uv sync --frozen` only install from the lockfile as it stands; they never reconcile it. Done when the lockfile is regenerated from the merged manifest.
6. **Run the project's automated checks**, typically typecheck, then tests, then format. After a rename, run the full suite for the affected service, not only the typecheck. Fix anything the merge broke. Confirm that no conflict markers remain (`git grep -n '^<<<<<<<\|^>>>>>>>'`). Done when the checks pass and the marker search is empty.
7. **Stage and finish.** Stage the resolved files by path and read the staged diff for edits lost by accident. Then run `git merge --continue` or `git rebase --continue`; when rebasing, repeat from step 1 until every commit is replayed. Do not push, tag or open a pull request mid-resolution; once the merge or rebase has ended, do those only if the task asked for them. Done when git reports the merge or rebase complete.

## Hand back

- The files resolved.
- Notable resolution choices, each naming the intent it kept and any trade-off.
- The build, typecheck and test outcome.

## Try it

One branch renames a field and another adds validation to its former name.

**Expected result.** The new field name works and invalid values still fail through the normal API.

Keep the renamed field and apply the validation to its new name. Search for the former name in tests and serialized fixtures as well as code, and run the API tests, not only the typecheck.

**Limit.** Confirm genuinely conflicting product decisions before choosing a winner.
