# Option D build: spec and plan (D-0216, D-0218, D-0223)

2026-12-14. One library PR from `origin/main` (be85f64, then faafd44 with
D-0223 ruled). Rulings win over this file; the mockups on the never-merged
`showcase/2026-11-30-style-guide` (`options.css`, `lab3-option-d.html`,
`lab2-option-d.html`) are the drawing, never the source of truth.

## What the rulings ask

- **D-0216 (1)** A hint loses the arrow U+27A2 and carries the word "Tip".
- **D-0216 (2)** Questions, checkpoints and boxes are banded cards: white
  body, 2px border in the type's colour, a band of that colour holding the
  label (question Beaver Orange #d73f09, white text; checkpoint Luminance
  #ffb500, black text; box Star Canvas #003b5c, white text). A tip and a
  step list (`::: action`) are a 4px left edge and a small label tab (tip
  Stratosphere #006a8e "Tip"; steps Pine Stand #4a773c "Things to do"). A
  block inside another block takes the light form; a box inside a card keeps
  its edge and title, no band. Dark: card bodies take the page, bands keep
  their colours, a box's border turns Seafoam #b8dde1.
- **D-0216 (3)** A box's padding is equal top and bottom; its first and last
  child lose their outer margins.
- **D-0216 (4)** A list directly inside a question, checkpoint or box is
  indented 2.6rem; lists in the page body keep 1.4rem.
- **D-0218** The "As you work through the lab" box is deleted, box and all,
  in PH 211 Lab 1, PH 212 Lab 1 and PH 213 Lab 1, each a declared ruled
  passage (D-0168, D-0195): `status: ruled-change`, a REBASELINED pin, and
  an instructor ledger entry recording who drafted and approved it.
- **D-0223 (1)** "Tip" and "Things to do" are written by a filter as real
  text: page, screen reader, copy, Word and HTML downloads. No Markdown
  changes.
- **D-0223 (2)** `--tint` leaves the web page; `--rule` only for neutral
  hairlines. Word's question box keeps its rule and fill.
- **D-0223 (3)** Contents column from 64rem: smaller text, tighter rows, no
  trailing padding; no list scrolls in a window at least about 510 px tall;
  every link row at least 24 px; `overflow-y: auto` kept.

Counted on main with Pandoc's parse (this session, `survey.py` in the
scratchpad): 201 questions and 2 checkpoints, all top level; 35 boxes (33
top level, 2 inside questions; 29 open with a heading, 6 with a paragraph);
96 hints and 36 actions (the survey's walk skipped list items and found 95
hints: 67 top level, 15 in boxes, 13 in questions; one sits in a list
item); 2 `legend-question`. The legends hold 3 actions, 3 hints
and 3 boxes, so after D-0218: 33 actions, 93 hints, 32 boxes (5 opening
with a paragraph).

## Build calls (Claude's; each open to the owner's veto)

1. **One new filter, `tools/filters/labels.lua`.** It puts
   `<div class="block-label">Tip</div>` (a Pandoc Div holding Plain text)
   first in every `hint` and "Things to do" first in every `action`, in
   every format. Wired after `questions.lua` in `tools/quarto_build.py` and
   `tools/downloads.py`. Why apart from `questions.lua`: that filter numbers
   and boxes questions; this one only names two block types. Cost of the
   alternative (fold it in): no new wiring, a filter doing two jobs.
2. **Word: a plain paragraph.** In the Word download the label is a body
   paragraph holding the word (Pandoc gives it Body Text, First Paragraph
   or Compact, as it would any paragraph there), no new style, so `tools/reference.docx` and
   `tools/make_reference_docx.py` do not change. Alternative: a "Block
   Label" style (a reference rebuild, and a style the owner has not seen).
   The owner's one Word check covers how it reads.
3. **Equal space in every card.** The band's gap below it equals the card's
   bottom padding (.9rem), and a box without a title takes .9rem above too
   (the mockup's `padding: 0 ... .9rem` would put a title-less box's first
   line on its border; 5 such boxes remain). The mockup's .75rem gap under a
   band is not kept: D-0216 (3) asks for equal space.
4. **Print stays in black.** The PDF is Chrome's print of the page, and
   today's print rules already drop the fills and draw the question edge in
   black. In print the bands lose their fill and their label turns black,
   card borders and edges turn black. Alternative: keep colour with
   `print-color-adjust: exact` (colour PDFs, grey bands on a mono printer).
5. **`--tint` and `--checkpoint-fill` stay in the light `:root` only as
   Word's fills** (`downloads.box_colours()` reads them there); no web rule
   uses either, and their dark-mode values go.
6. **The legend's CSS goes with it.** `.legend-question` rules are deleted;
   no block of that class remains.
7. **Contents column**, from 64rem: every link .875rem, `min-height: 24px`;
   the list's bottom padding 0. The ruling's measured values (line height
   1.25, padding .2rem) left two pages scrolling at 510 px once the current
   link's bold wraps it (the critique's finding): PH 211 Lab 2 500 px and
   PH 212 Sharing and Comparing 519 px, against 478. Built: line height
   1.15, padding .15rem .5rem, the summary .25rem .5rem .35rem; tallest 476
   px. Widening the column was D-0223's declined alternative.

## Tests (each measured on built pages unless it says otherwise)

New `tests/test_option_d.py`:
- Filter, made-up Markdown: a hint's and an action's first child is the
  label; nested ones too; Word holds the words; a question's first
  paragraph check is untouched.
- Built pages, headless Chrome at 1440 x 800, every handout and the
  handbook in file iframes, light and `--force-dark-mode`:
  computed colours of each block type (border, band, label, body) light and
  dark; the light form of a box inside a question (no band, 4px edge,
  transparent body); every hint's first child reads "Tip", every action's
  "Things to do"; every box's and card's space above its content equals the
  space below, within half a CSS pixel (sub-pixel rounding); every list
  directly in a question, checkpoint or box has `padding-left` 2.6rem; the
  contents column, at 800 and at 510 px tall, with each top-level section
  open and each link current in turn, never scrolls, and every link row is
  at least 24 px.
- Built files: no U+27A2 (nor `\27A2`) in any built page, HTML download,
  Word `document.xml` or stylesheet; the HTML and Word downloads carry
  "Tip" and "Things to do" as often as the source has hints and actions.
- No handout holds a `legend-question` block or the heading "As you work
  through the lab" (D-0218).
- Word: the question and checkpoint box fills and rules are the values on
  main (F4F7F9, D73F09, FDD26E, FFB500).

Edited: `tests/test_list_markers.py` (totals 36 to 33 actions by D-0218; the
hint marker is none), `tests/test_check_unchanged.py` (REBASELINED gains
PH 211 Lab 1 and PH 213 Lab 1, "D-0218"), any pinned body
(`tests/fixtures/main-bodies.json`) regenerated by its own tool and the
diff read.

## Plan

1. Legend deletion in the three handouts; statuses; REBASELINED.
2. `labels.lua`, wiring, filter tests.
3. `themes/modern.css`: cards, bands, light form, edges and tabs, spacing,
   indent, dark, print; `--tint` off the page; legend rules out.
4. `site/site.css`: the contents column.
5. Build; the built-page tests; fix until green; measure what the PR body
   reports (gaps, tallest list, contrast of what changed).
6. Full verify (`check_unchanged`, `check_numbers` on converted files,
   em-dash, build, unittest in the background).
7. Simplify to a fixed point (fresh context, at most three passes), verify,
   fresh-context review at the final head, draft PR, preview to the owner,
   instructor ledger 61.

## Declined

- Folding the label into each handout's Markdown (D-0223 (1) forbids it).
- A Word style for the label (call 2).
- Colour in print (call 4).
