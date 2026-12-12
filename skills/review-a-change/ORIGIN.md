# Origin

A full port of the author's working review skill, with private rules, project names and incident stories removed or restated in general words. Sources:

- [Lauren Tan, pstack, ported by Michael Denyer](https://github.com/michael-denyer/pstack-claude): the interrogate skill and its rubric, reviewer prompt and lead judgment references; the comment-review and bot-comment triage notes. Updated 2026-12-13: the rule that an Act on finding needs evidence follows `plugins/pstack/skills/interrogate/SKILL.md` at pstack-claude commit `3b19b39` (MIT, Michael Denyer). Upstream asks for a proving run; also accepting a full traced call chain is this collection's relaxation.
- [Matt Pocock, Skills](https://github.com/mattpocock/skills): the code-review skill, including the smell baseline.
- [Cursor, team kit](https://github.com/cursor/plugins): the deslop and code-quality review lenses behind the cleanup pass. Updated 2026-12-13 with ideas from Cursor's thermo-nuclear-review in its thermos plugin (MIT, through pstack-claude at commit `3b19b39`), rewritten in new words: the "Breakage outside the code path" lens in `references/rubric.md` and reading bot reviews only after your own pass.
- [Dead Internet Studios, 100x engineer skill at c14a9a6](https://github.com/DeadInternetStudios/100x-engineer-skill/tree/c14a9a6d9400f3e09e4595332f3e416475c60837): the self-review reference and the rule that every dismissal names its evidence rewrite ideas from its solo review and judge material in new words.

The worked example is newly written for this collection.

See [license terms](LICENSE).
