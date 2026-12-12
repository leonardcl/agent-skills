# Print pieces made in code

The method for any print piece built in code: roll-up and X-banners, posters, signs, trifold brochures, booklets, passes, staff cards, lanyards, keychain tags, certificates, guest books and order forms. The brand's values (colors, type, logo sizes, metallic accents) come from the project's specification and brand guide; this file is how to make the file and check it. Copy follows the project's editorial rules ([editorial-constraints](../../editorial-constraints/SKILL.md)).

## 1. Collect before building

- Finished size in mm, sides, folds, and which edge a two-sided piece flips on.
- Who prints it. A print shop or merchandise supplier: get its spec sheet or template first. Its bleed, safe area and printable canvas override this file, and the artwork goes into its template rather than onto a page you invented. An office printer: a trim-size PDF (it leaves a white edge).
- Material and finish (art paper and its weight in gsm, PVC, fabric strap, banner vinyl), quantity and deadline.
- Languages, and the reading distance: in the hand, at arm's length on a table, or from about 2 m on a stand.
- Every fact, term, date, handle and URL from its source file, read in this session. Offer terms the owner has not confirmed (thresholds, voucher values, validity dates) stay marked draft. Keep them as constants at the top of the build so every piece of a set prints one value.
- Images: real people only with consent on record, following the project's rules on minors; a product the piece must show as real is never AI-generated. A downloaded model or design under a personal-use licence does not cover printed giveaways.

Done when each item above has an answer or a named owner.

## 2. File setup

- Build to PDF from code: HTML or SVG in headless Chromium (Playwright, or Chrome `--headless`), reportlab or cairosvg; a form people write on can be a DOCX. Work in mm (`MM = 72 / 25.4` points). If the project lives in a cloud-synced folder, build outside it and copy the finished files in.
- Bleed: 3 mm a side for A-sizes, brochures and booklets; 2 mm where the supplier says so (PVC card, lanyard width); 10 mm on an X-banner. Backgrounds and full-bleed photos run into it.
- Set TrimBox and BleedBox (pypdf can). Chromium rounds the page up by a fraction of a mm: cut the MediaBox to the exact size.
- Two PDFs per piece: trim size for an office printer, `-bleed` for the shop. Crop marks only where the shop wants them, and outside the bleed.
- Safe margin, with no word inside it: 5 mm on cards, posters and signs up to A4; 4 mm from the trim and from every fold on a brochure, with no text across a fold; 3 mm on a CR80 card; 40 mm on an X-banner (the eyelets); the first 40 mm at each end of a lanyard strap is reserved for the clip and stitching.
- Roll fold on 297 mm: panels 97, 100 and 100 mm, the narrow flap folding in. No face or key detail on a fold. A saddle-stitched booklet has a page count divisible by 4.
- Text, logo, QR codes and rules stay vector. Photos and renders at about 300 dpi at printed size; a 1200 dpi export adds no detail to a 250 dpi photo. For a banner the vector PDF is the high-resolution file (a 1200 dpi raster at 60 x 160 cm exceeds the JPEG size limit); a 300 dpi JPG of the trim is the backup for a shop that asks.
- Color is sRGB; no CMYK or spot match is certified. Give the shop the hex values (and any CMYK the brand guide lists), have it pick the nearest Pantone on a physical swatch, and ask for a printed proof: dark navy and slate print darker on paper. Gold is printed color, not foil, unless foil is ordered.
- Fonts embedded, never Type 3. Chromium writes variable fonts as Type 3 glyphs: use static instances (the fontTools instancer) or static subsets. In reportlab set `initialFontName` and the default font to the brand font so no page references an unembedded Helvetica. Merchandise suppliers get text as outlines. DOCX to PDF: LibreOffice with a fontconfig that lists only the brand fonts folder.
- No CSS box-shadow, blur filter or soft mask: Chromium writes them as soft masks that macOS Preview draws as grey rectangles while poppler draws them correctly. Bake a shadow into a PNG with alpha.
- Hairlines 0.25 mm or more, with a note asking the supplier not to thicken them; woven lanyard detail 3 mm or more.

Done when the PDF boxes, fonts and margins pass the checks in section 6.

## 3. Hierarchy and type

- A stranger reads it where they stand: one headline, the facts or steps, one call to action. Cut what a passer-by cannot use.
- Floors from pieces that were printed and judged:

| Read | Smallest text | QR code |
|---|---|---|
| In the hand (pass, brochure, card) | 7.5 pt; brochure body 8.5-9.5 pt; 6 pt only for fine print on a small card | 16 mm on a badge, 25 mm on a keyring |
| Arm's length, on a table (A4 sign) | 9 pt notes, 18 pt instruction | 54 mm |
| About 2 m, on a stand (X-banner) | 18 mm type; 11-15 mm was too small | 230 mm |

- Numbers in lining figures: old-style figures make a zero look like a lowercase o.
- The logo is the brand's artwork at the guide's print sizes (or its card and strap exceptions), with its clear space; never typed in the display face.

## 4. Two languages

- Display pieces (banner, poster, brochure): one language per file, both from one strings file in the same layout, with the language code in the file name. Each language is its own natural copy, not a word-for-word translation; check the layout in both, since one language usually runs longer.
- One sheet for both (table sign, guest book, form): the main audience's language first, the second under it, smaller and muted. Paired forms keep the same fields in the same order.
- A guest book carries the consent and data-retention line from the project's privacy policy; writing rows about 9 mm tall.

## 5. QR codes and links

- Point it at a stable page the owner controls (a links page), not a deep link that will move; paths can be case-sensitive.
- Print the URL beside or under it. Plain white or paper behind it with a 4-module quiet zone; error correction level H when a symbol sits in the middle.
- A light-on-dark code needs a camera that tries the inverted image: test an iPhone and an Android phone, or put a dark-on-light code on a pale tile.
- A public print never carries a QR code to one person's results or a shared gallery: anyone in the room could open it.
- The build decodes every QR code on every page from a 300 dpi render (OpenCV or zxing); a person scans the cut-size proof with a phone.

## 6. Check before handing over

- `pdfinfo -box file.pdf`: the MediaBox is the trim plus twice the bleed, and the TrimBox sits at the bleed offset. `pdffonts file.pdf`: every font `emb yes`, none Type 3.
- Every word inside the safe margin: `pdftotext -bbox` against the trim, or in an HTML build a script over every text node (it also checks the size floor, nothing across a fold, and text boxes at least 1.5 mm apart). The bleed corners are painted, not paper white.
- Render with Apple's renderer as well as poppler or Chrome. On macOS: `qlmanage -t -s 1600 -o <dir> file.pdf`, or `sips -s format png file.pdf --out page1.png` (page 1 only; open the rest in Preview). Look at every page for grey boxes, clipped text and missing glyphs.
- Search the rendered text for the project's forbidden words (for example prices on display pieces, a retired product name). Compute contrast on the real pair; small metallic-colored text only on dark. Check every name, handle and tier name letter by letter against its source.
- The build exits non-zero on a failed check. A check shows only what it measures: look at the proofs again after any copy change.

Done when every check passes and every page has been looked at in two renderers.

## 7. Delivery

- A dated delivery folder in the project. Never overwrite a set the owner has seen or sent; earlier editions stay so their links keep working.
- Names carry brand, piece, size, language and purpose: `brand-xbanner-60x160-EN-print-bleed10mm.pdf`, `-300dpi.jpg`, `-preview.png`. Guides and mock-ups carry a do-not-print marker in the file name, never inside the print file.
- A README beside the files: finished size, size with bleed, safe area, sheet layout, print at 100% with fit-to-page off, duplex and which edge, material and weight, quantity, color note, where each QR code goes, which files are previews only.
- Hand over single pieces with bleed and let the shop impose them. When the owner asks for print sheets: each copy keeps its own bleed, crop marks sit outside it, dashed fold marks go in the margin, a slug line names the file, and the back is placed so each inside lands behind its outside on the flip.
- Ask for one printed, cut proof before the batch: color, front and back alignment, folds (dark full-bleed panels on 150-170 gsm need creasing), QR scans.
- Draft the order email to the shop with placeholders. Sending, ordering and printing wait for the owner.

## 8. Project rules that bite in print

- List the project's bans before building (prices on display pieces, a retired or internal product name, another company's product name, a partner's logo or handle without that partner's sign-off) and add them to the forbidden-word search in section 6. A priced piece, such as a sales booklet, is its own file and goes only where the owner decides; ask when a piece's audience is unclear.
- Tier and product names exactly as the source spells them.
- The logo is artwork, never retyped. Real people only with consent on record.
