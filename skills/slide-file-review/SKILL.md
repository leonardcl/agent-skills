---
name: slide-file-review
description: "Check a finished .pptx, above all a Korean, Chinese, Japanese or mixed-language deck: East Asian fonts, mid-word breaks, missing fonts, off-slide boxes, hidden text. Triggers: QA this deck, check the pptx, fonts wrong in PowerPoint, words split mid-word, before sending the deck. Not for building a deck (corporate-desk-documents)."
---

# Slide file review

The bundled checker reads the .pptx itself, which rendered thumbnails cannot show: the East Asian font PowerPoint will resolve for each run, line-break settings, font files, box geometry and covered text. It uses only the Python 3 standard library, opens the file read-only and never writes to the deck.

## Steps

1. Run the checker on the finished file: `python3 check_deck.py <deck.pptx>` from this directory (or give the script's path), adding `--margin-px <n>` when the deck has a safe margin (in 96 dpi px), and `--footer-top-px <n>` when the template reserves a footer band: the footer's top edge in px at 96 dpi, read from the template, with `--no-footer 1,14` naming slides that carry no footer (cover, closing). Set `DECK_FONT_DIRS` to the font folders of the machine that will present (see Gotchas); without it the font lookup is skipped and the report says so. Exit 0 means no errors, 1 at least one error, 2 the file could not be read. Warnings can appear with exit 0. Done when you have the finding list.
2. Find each reported slide number and shape name in the deck and open that slide in its target viewer. Tell intentional bleed (a photo running off the canvas) from clipped body text, especially where a font is substituted. Done when each finding is marked real or intended.
3. Fix every real finding at its source: the build script that makes the deck, or the template. Edit the .pptx by hand only when nothing builds it; a hand edit to a scripted deck is lost at the next build. Done when each finding has a source change or a stated reason to stay.
4. Rebuild and run the same command again until the checker reports 0 errors. Done when every remaining warning is fixed or named, with its reason, in the delivery note.
5. Do the visual check in real PowerPoint, because the checker cannot see text overflowing inside its own box, autofit shrink or an ugly line break. Export the deck to PDF from PowerPoint and look at every page. On macOS, open the deck with `open -g -a "Microsoft PowerPoint" <file>`, then export it with PowerPoint's AppleScript `save` command `as save as PDF`, addressing the open presentation by its name. Opening the file through AppleScript instead raises a sandbox "Grant File Access" dialog that blocks the app. Write the PDF to a folder that already exists in the project; creating a folder inside PowerPoint's sandbox container fails. Done when every page of the exported PDF has been looked at.

Done when the checker reports 0 errors, each warning is fixed or explained, and every page of the PowerPoint-exported PDF has been looked at.

## Findings and the fix at the source

| Code | Level | Fix |
|---|---|---|
| `ea-missing` | error | set `ea` on every run that can hold CJK text, or give the theme a major and minor `ea` font |
| `latin-break` | error when the deck has English text | set every `latinLnBrk` to 0: slides, layouts, the master's text styles and the `presentation.xml` defaults |
| `off-slide` | error when text can be cut off, otherwise warning | resize or move the box; delete boxes parked off the slide |
| `off-margin` | warning | move the text box inside the margin |
| `footer-overlap` | error | end the body block above the footer top at the source: tighten the box to its text, shorten it or split the slide, never move the footer. A build script that places blocks top-down can raise an error before a block passes the footer top, so the overlap never reaches export |
| `font-missing`, `font-variable` | warning | name a family installed as static font files on the presenting machine; a weight named as a family (`SUIT Variable ExtraBold`) becomes the base family plus the weight |
| `ea-latin-face` | warning | the run's East Asian slot names a Latin face such as Arial; name a CJK face in `ea` |
| `near-white-cover`, `covered-text`, `hidden-text` | warning | delete the stale text; crop the stale raster out of the image instead of patching over it |

## Gotchas

- Korean decks often ship with `latinLnBrk="1"`, frequently in the `presentation.xml` defaults and the master's text styles, so every slide inherits it and PowerPoint splits English words mid-word. LibreOffice hyphenates instead and hides the fault.
- Korean source decks often hide stale raster images or text under near-white (`#FEFEFE`) rectangles. A patch over a raster keeps the old text in the file, so crop the image itself.
- LibreOffice renders Korean blank or as empty boxes when the weights of a family such as SUIT or Pretendard are named as separate families. That is a LibreOffice limit, not a deck defect: the final check is real PowerPoint.
- The font check matches font file names in the folders `DECK_FONT_DIRS` lists, separated by the platform path separator (`:` on macOS and Linux, `;` on Windows). It says nothing about a machine whose folders you did not list. To check the presenting machine, copy its font folders over and point `DECK_FONT_DIRS` at the copies. Typical folders: on macOS `/Library/Fonts`, `/System/Library/Fonts`, `$HOME/Library/Fonts` and PowerPoint's bundled `/Applications/Microsoft PowerPoint.app/Contents/Resources/DFonts`; on Windows `C:\Windows\Fonts` and `%LOCALAPPDATA%\Microsoft\Windows\Fonts`; on Linux `/usr/share/fonts` and `$HOME/.local/share/fonts`.

## Try it

Inspect a presentation with a text box extending past the right edge.

**Expected result.** A slide and shape reference, the visible consequence and the result of checking the corrected export.

A photograph may bleed beyond the canvas intentionally. The same bounds on a paragraph can hide its last word. Cite the actual shape type and inspect the text in presentation mode. From this directory, `python3 check_deck.py --self-test` builds a synthetic deck with planted faults in six categories (`ea-missing`, `latin-break`, `off-slide`, `near-white-cover`, `ea-latin-face`, `footer-overlap`), asserts each is caught (one body box starts 1 px above a 680 px footer top and ends 40 px below it; another crosses it by one EMU and prints `<0.1 px`), that `--no-footer` clears the footer fault, and that a nonfinite or off-slide footer top is refused; it must still pass after any edit to the script.

**Limit.** Static XML checks cannot certify identical rendering on another device. The footer check compares boxes, not rendered text: an oversized box fails even when its text stops short, and text overflowing a box that ends in time is left to the visual check. It ignores the footer's own boxes (anything starting at or below the footer top), footer placeholders, hidden shapes and shapes without text, and a footer drawn on a layout or master as a plain shape is not detected, so the top comes from you or the template. The checker skips charts, SmartArt, layout and master decorations and table styles, treats rotated groups as unrotated, and judges a face as CJK by its name. CJK here means Hangul, kana and Han; Thai, Arabic and Indic text is not checked.
