# Origin

A full port of the author's working version of this skill, with private project names, paths and machine-specific defaults removed. The general method is kept whole: the five steps, the finding codes with their fixes at the source, the East Asian font and line-break gotchas, the PowerPoint export check and the checker's limits. The font lookup no longer assumes one operating system: it reads only the folders named in `DECK_FONT_DIRS`.

Sources:

- `check_deck.py` and the instructions are original to this collection and use only the Python standard library.
- [Open Design at 87a4f91](https://github.com/nexu-io/open-design/tree/87a4f91) (Apache-2.0): the idea of auditing each run's font slots and each box's geometry in the slide XML, from its pptx-html-fidelity-audit skill, rewritten in new words and new code. No text or code is copied. Since 2026-12-13 the `footer-overlap` check takes the reserved-footer idea from the same skill at [`5898d2fe6`](https://github.com/nexu-io/open-design/tree/5898d2fe6), again in new code.

See [license terms](LICENSE).
