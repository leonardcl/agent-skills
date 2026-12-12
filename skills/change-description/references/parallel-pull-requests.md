# Parallel and stacked pull requests

Read when more than one pull request is open on the same repository, when someone else pushes to the main branch while yours are open, or when the same code lives in two checkouts. The goal is that the user can merge every ready, green pull request in any order. Done when no ready pull request clashes with another, every draft says which pull request it waits for, and no commit is stranded on a merged base.

## Branch from a fresh main

Update main first (`git pull --ff-only` on the main branch), branch from it, and open every pull request against main. Small pull requests, one concern each, merge in any order; a large one blocks the rest.

## Do not stack

Never base a pull request on another pull request's branch. When a repository keeps merged branches, GitHub does not retarget the dependent pull request after its base merges, and its commits strand on the old base. If stacking cannot be avoided:

1. The moment the base merges, run `gh pr edit <n> --base main`.
2. After each round of merges, run `git log origin/main..origin/<old-base>`. Any commit it prints is stranded work; bring it onto main through its own pull request.

## Find the clashes

Test-merge each pair of open pull requests without touching the working tree:

```sh
git fetch origin
git merge-tree --write-tree origin/<branch-a> origin/<branch-b> > /dev/null && echo clean || echo clash
```

Exit status 0 is a clean merge; 1 means conflicts (git 2.38 or later). Of a clashing pair, the later one becomes a draft, as the skill's ground rules describe.

## When main moves

After someone pushes to main, merge main into every open pull request. That also restarts CI on the result the reviewer will actually merge. Then rerun the pair test to find the next draft.

## Two checkouts of one codebase

Sometimes the same code lives in two places: a copy inside a larger repository and the project's own repository, or a vendored copy. Move work between them commit by commit, by path, in either direction:

- For each commit, copy exactly the files it changed (`git show <sha>:<path> > <path>`) and `git rm` the files it deleted.
- Never sync the folders with a delete flag such as `rsync --delete`. Work that landed on the other side first (a collaborator's pull request, a push straight to main) would be erased.
- A file outside the mirrored folder, such as `.github/workflows/` at the repository root, exists only in the checkout that holds the root. Edit it there.

## Keep a list

With many planned pull requests, keep one living list in the repository: a row per pull request with its concern and its state. Update the row when a pull request opens or merges.
