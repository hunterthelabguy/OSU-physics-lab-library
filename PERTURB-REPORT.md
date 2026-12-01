# /perturb report: a modern handout style guide, 2026-11-30

Branch `showcase/2026-11-30-style-guide`, cut from `origin/main` at
`f5971ad`. Pushed, never merged; mine it in a fresh session.

## 1. Goal

A modern, clean, readable Lab Handout Style Guide in the OSU theme, with a
clickable contents list in a left sidebar, reviewed as `.docx` before it goes
anywhere near the site; plus the same sidebar on one lab page as a
prototype.

## 2. Tour, in reading order

1. `docs/design/2026-11-30-handout-style-guide/handout-style-guide.docx`:
   the review copy. Open it in Word, say yes to updating fields, and turn on
   View, Navigation Pane for the left sidebar. Built with the handouts' own
   `tools/reference.docx` and question boxes, so it looks like a handout
   download.
2. `docs/design/2026-11-30-handout-style-guide/handout-style-guide.html`:
   the same guide as one self-contained page: OSU header, the handout
   theme, and the sticky contents column. Open it on the phone too.
3. `docs/design/2026-11-30-handout-style-guide/handout-style-guide.md`: the
   source. It is written in the handouts' own markup, so each block it
   describes is shown by a real block of that kind (a question, a
   checkpoint, an action list, a hint, a box). Rules with no mark name the
   decision or file they come from; rules marked **Proposed** are new
   (nine of them).
4. `tools/filters/contents.lua` + `site/contents.js` + the "Page contents"
   block in `site/site.css`: the sidebar, reusable anywhere. The list is
   built at render time from the page's `##` and `###` headings, as plain
   links, so it works with no script; the script marks the section in view
   (`aria-current="location"`, a Beaver Orange rule, never orange text),
   shows only that section's subsections on a wide screen, folds the list
   into an "On this page" panel above the page on a phone, and folds it
   again after a jump. From 64rem it is a 14rem column that stays in view
   and scrolls on its own; the reading column keeps its 68ch. Print hides
   it.
5. `tools/quarto_build.py` (`CONTENTS_PROTOTYPE`) and `_quarto.yml`: the
   prototype on PH 211 Lab 3's page only
   (`labs/ph211-uncertainty-handout/modern/`). The handout's Markdown is not
   touched; no download changes.
6. `tests/test_page_contents.py`: the filter on made-up Markdown (title and
   course line stay first and unlisted, nesting, escaping, one wrapper, no
   list without headings, Word untouched), then the built site (only the
   prototype carries it, the script is published, the HTML download carries
   no list).
7. `docs/design/2026-11-30-handout-style-guide/README.md` and `build.py`:
   how to rebuild and view the two review copies.

Checked in the browser pane at desktop width (light and dark) and at the
mobile preset, for both the guide preview and the prototype lab page:
screenshots showed the sticky column marking "Box" and "Part 1" in view,
the folded list on a wide screen, and the folded panel with its chevron on
a phone. Not checked: keyboard and screen-reader use of the column (clicks
and key presses are refused under `/perturb`); Word's and Google Docs'
rendering of the `.docx` (only its XML was read).

## 3. Verify at the head

Run 2026-11-30 in the worktree, Quarto 1.10.18 with its bundled Pandoc,
after `python tools/quarto_build.py` (exit 0, no warning):

```
$ python tools/check_em_dash.py              -> exit 0
$ python tools/check_unchanged.py curriculum/ph211/ph211-uncertainty-handout.md
skip curriculum/ph211/ph211-uncertainty-handout.md (ruled-change: its own Markdown is the baseline, D-0195)
$ python tools/check_numbers.py curriculum/ph211/ph211-uncertainty-handout.md
skip curriculum/ph211/ph211-uncertainty-handout.md (ruled-change: its own Markdown is the baseline, D-0195)
$ python -m unittest discover -s tests
Ran 387 tests in 971.398s
OK
```

No converted file changed, so the word and number checks have nothing of
this branch's to read; the prototype lab is a ruled-change file and skips
both by design. The first full run (379 tests) failed three, all from the
prototype: the resources pin and two exact `<main>` comparisons; section 4
records the fix. The HTML download caps held with `site/site.css` larger.

## 4. Rulings (Claude)

- Ruling (Claude): the review copies live in `docs/design/2026-11-30-handout-style-guide/`, built by a `build.py` there and committed; why: the repo's design boards live under `docs/design/` with a README, nothing there is published, and the owner reviews from his phone and home machine; cost if wrong: one folder move.
- Ruling (Claude): the guide is written in the handouts' own markup and built through `questions.lua` and `reference.docx`; why: its examples are then the real thing in every format, and the guide is itself a handout; cost if wrong: a rewrite of the examples as plain text.
- Ruling (Claude): unmarked rules cite their decision or file; new ones carry a Proposed label; why: the owner rules on new rules, and a reviewer can trace every other claim; cost if wrong: none to the site.
- Ruling (Claude): examples quote PH 211 Lab 3, the library's own converted text; the checkpoint example is made up and says so; why: nothing invented, and the owner ruled the 2024 guide out as a source; cost if wrong: swap the examples.
- Ruling (Claude): the contents list is built at render time from headings, and the script only enhances it; why: it works without script, in a reader mode, and for a screen reader as a named landmark; cost if wrong: none.
- Ruling (Claude): levels 2 and 3 only; the title and the line under it stay above the layout, full width, and out of the list; why: Quarto 1.10.18 moves a `#` heading that is not the first block into its title block, which broke the dress step, and a full-width page head reads better; cost if wrong: a filter change.
- Ruling (Claude): the filter wraps the body in one div instead of making `main` a grid; why: grid items do not collapse margins, which would change every spacing on the page (the repo's own warning, D-0029); cost if wrong: none.
- Ruling (Claude): the breakpoint is 64rem; why: the 2026-10-05 left-contents boards measured the left track usable from 1024 px; cost if wrong: one number.
- Ruling (Claude): on a wide screen with the script, only the current section's subsections show; why: the guide's full list was about 30 entries and scrolled; cost if wrong: one CSS rule.
- Ruling (Claude): the CSS sits in `site/site.css` outside the quarto-only block; why: the preview and the Quarto page both load it; in the HTML download it styles nothing; cost if wrong: the download grows by the block's bytes (see the caps in section 3).
- Ruling (Claude): the prototype is PH 211 Lab 3, gated by a set in `tools/quarto_build.py`; why: it is the lab the guide quotes, it has nine sections, and a gate keeps the other 18 pages byte-for-byte; cost if wrong: one id.
- Ruling (Claude): the header nav and every other page are untouched; why: the owner said not on the site yet; cost if wrong: none.
- Ruling (Claude): the preview's header links point at the production library (`render.LIBRARY_URL`); why: a standalone file has no site beside it; cost if wrong: dead links in a preview.
- Ruling (Claude): in Word, the front matter's title is the Title paragraph and document title, the `#` heading is left out, the line under it is a Subtitle, and the contents field lists headings 2 and 3 after it; why: Pandoc drew the title twice and put its contents list above the title; cost if wrong: guide.lua only.
- Ruling (Claude): two existing tests that compare the lab page's `<main>` with a plain render (`test_words_match_a_plain_pandoc_render`, `test_main_is_the_line_then_the_modern_pages`) now take the contents list and its two wrapper divs out first, through one strict helper (`tests/test_page_contents.without_contents`) that fails on any other shape; and `site/contents.js` joins the resources pin; why: the list is chrome that repeats headings, and the comparisons stay exact for every word of the handout; cost if wrong: a check would pass a page whose list hid a content change, which the helper's shape test is there to stop.
- Ruling (Claude): served on port 8791, not 8765, which another session's server already holds; why: never touch another session's process (stop-servers-by-task); cost if wrong: none.

## 5. Mineable pieces

| Piece | Payoff | Cost | Complexity | Time | Risk |
|---|---|---|---|---|---|
| The contents column on every lab page (drop the gate) | D-0141 item 3, most of it | small | low: the filter and script exist | an hour plus measuring all 19 pages at 375 and 1440 px | low; needs a ruling, since every student sees it; the HTML caps may need raising |
| The guide's in-place sections as the repo's author reference | one page that says what the conversion spec and the ledger mean for a writer | small | low | an hour of review | low; internal |
| The guide's nine Proposed rules | a house style for ruled changes and new labs | review time | none to build | one ruling session | each one is a ruling; some touch what students read |
| The guide as a site page | discoverable by TAs | small | low: a `quarto_build.py` entry and a nav link | an hour | medium: chrome tests pin the nav words |
| Fix `dress_pages` truncating a page when the dress fails | a failed build no longer leaves a 0-byte page behind | tiny | tiny: compute, then open for writing | minutes | none |

Findings met along the way, not acted on:

- `tools/quarto_build.py` `dress_pages` opens a page for writing before it
  dresses it, so a failed dress leaves that page empty (seen here with the
  first filter draft). The build still exits non-zero, so nothing ships
  empty.
- `themes/modern.css` sets `--rule: #d6dbe0` and `--tint: #f4f7f9`, values
  outside the OSU palette, whose usage rules allow no tints or shades.
  `tests/test_brand.py` checks only `site/site.css` for palette values. If
  a ruling exempts the theme, I did not find it; worth a look before a
  public launch.
- A box's heading takes its own top margin inside the box's padding, so a
  titled box opens with a loose gap (visible in the guide and on Lab 3).

## 6. Conjugate bets

1. **Invert an assumption** (generator). The assumption: a style guide is a
   document people read. Inverted: the guide is a check that runs. A
   `tools/check_style.py` asserts every unmarked rule against every handout
   source (no skipped heading level, every question has an id, a hint is
   never inside an action list, every picture has alt text), and the
   guide's sentences become its error messages. Order of magnitude: a day,
   CI only, no student-visible change. The invariant: every rule in the
   guide is either tested or marked Proposed.
2. **Change frame** (generator), sitting where the student sits. The
   assumption: the writer is the guide's reader. Students never read it;
   what they read is each handout's legend ("Bold, numbered items reference
   ..."), written lab by lab. The bet: one generated "How to read this
   handout" key, drawn from the same block definitions and shown above
   every lab, replacing the per-lab legends. It changes student-facing
   words, so it is a ruled change under D-0168, and the largest payoff of
   the three.

## 7. Count

Rulings asked of the owner: 4; made by Claude: 16
