# Origin

Full port of the author's working version of this skill, with private rules, names and incidents removed and their lessons kept in general words. The worked example and its acceptance check are new.

Sources:

- [Lauren Tan, pstack, ported by Michael Denyer](https://github.com/michael-denyer/pstack-claude): the autonomous-run playbook and the show-me-your-work skill, including `log.sh` and the decision log template. Updated 2026-12-13: `log.sh` is taken whole from pstack-claude at commit `d31a39e` (MIT; blob `7085b12`, with fixes by Michael Denyer and Tobias Reidarsen contributed under that licence) plus local edits: the path written to `.git/info/exclude` has `\ * ? [ ]` escaped, and a missing final newline in that file is added before the entry; the tracked check uses a literal pathspec; the raw path is split with parameter expansion and checked before any command substitution, so a log path with a line break or a trailing space is not added at all (a warning is printed and the row is still appended), and the folder prefix git resolves is read once and refused the same way when the lookup fails or it holds a line break, and the gate validity rule rewrites an idea from the figure-it-out skill at commit `3b19b39` in new words.
- [Matt Pocock, Skills](https://github.com/mattpocock/skills): the loop-me skill, the basis of the recurring loop guide.
- [Dead Internet Studios, 100x engineer skill at c14a9a6](https://github.com/DeadInternetStudios/100x-engineer-skill/tree/c14a9a6d9400f3e09e4595332f3e416475c60837): the rule for instructions found during a run rewrites an idea from its trust guide in new words, and the second read at the end of a run follows its solo review idea.

See [license terms](LICENSE).
