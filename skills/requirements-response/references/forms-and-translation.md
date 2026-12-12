# Forms, second languages and submission files

Rules for a response that must fit a fixed form, travel in two languages or arrive as files a funder's system will open. They add to the steps in [the skill](../SKILL.md). Korean specifics are in [Korean documents](korean.md).

## The form comes first

- Add the call's writing guide (colour, page, font and length rules) and its scoring sheet, each criterion with its weight, to the requirements matrix as rows.
- When the table of contents names a section the body lacks (an evaluation section, general terms), ask for it before drafting.
- Answer in the form's own order, numbering and symbols, with headings copied verbatim. Keep them as the form has them: no Markdown bullets, no renumbering.
- Keep every field, including an "if applicable" field left empty. Fill a prior-work or track-record field only with projects the owner can verify. Invented past projects are the most common thing that has to be cleaned out of a draft.
- Work in the funder's own file. A word-processor form is edited in place with its paragraph styles kept. A form in a regional native format stays in that format.
- With only a PDF on hand, deliver a paste sheet instead: page, anchor ("p5, the two blue sentences before figure 3"), current text, replacement, its colour and a one-line gloss in the owner's language. Say that the form itself is unchanged.
- Follow the form's colour code. When a draft asks for additions in blue, or mixes blue and black lines, each suggested line names the colour it takes.

## Numbers, units and dates

- Put money in the unit each field prints, even when one form mixes units (millions in one table, thousands in another). One unit per table, named in its header.
- Dates follow the form's own format; with no form, one format throughout. Cite a funder's document by its own date or version code.

## Claims

- Label a target as a target, and give a measured result its condition and date.
- Mark a value the owner's team must supply with one visible placeholder style (for example `[to confirm]`), the same everywhere, so a search finds them all before delivery.

## Second-language copies

- State on the copy's first page which language is the original and which one to submit: "English reading copy of the demand survey, revision 3; submit the original."
- Edit both languages in the same session, side by side (two tabs of one document, or two columns), so a change in one shows in the other.
- List every change beyond translation (corrections, removed notes, unit conversions) under its own heading in the project's readme.
- State the copy's limits: line breaks differ, text inside photos and figures stays in the original language, names and figures are translated, not fact-checked.
- Convert units the reader does not use (a local area unit to square metres, a large-number unit to millions or billions) and keep the original in parentheses on first use.
- Take official names of places, bodies, ministries and programmes from the announcement itself, in both languages. With no official form, romanize and list the name as open. When your own files spell a programme two ways, the announcement decides.
- Spell a person's name as their own earlier documents in that language spell it, and flag any file that disagrees.
- Repair and list any wrong English (or other second language) already inside the source.
- A deck for readers in another country uses fonts they have. In HTML or a word-processor file, name installed faces for each platform the reader may use.

## Files and archives

- An archive that holds non-ASCII file names needs the UTF-8 name flag, or Windows shows the names garbled. Some built-in archivers leave it unset; Python's `zipfile` sets it. Normalise each name to NFC first (macOS can store NFD, which shows as loose letter parts), skip `.DS_Store` and `~$` lock files, then confirm the flag on every non-ASCII entry:

```python
import pathlib, sys, unicodedata, zipfile

src, dest = pathlib.Path(sys.argv[1]), pathlib.Path(sys.argv[2])
with zipfile.ZipFile(dest, "x", zipfile.ZIP_DEFLATED) as z:
    for f in sorted(p for p in src.rglob("*") if p.is_file()):
        if f.name == ".DS_Store" or f.name.startswith("~$"):
            continue
        z.write(f, unicodedata.normalize("NFC", f.relative_to(src).as_posix()))
with zipfile.ZipFile(dest) as z:
    for info in z.infolist():
        assert info.filename.isascii() or info.flag_bits & 0x800, info.filename
        print(info.filename)
```

## Native-reader caveat

- When no native reader has checked a language, say so in the delivery note and name the lines most at risk.
- A text to be signed (MOU, contract, statement of work) goes to a professional translator before signature.
