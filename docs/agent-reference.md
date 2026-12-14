# Agent reference: read the section for the task

Moved out of `CLAUDE.md` on 2026-10-01 so that file loads only what every
session needs. `CLAUDE.md` says when to read each section below. The text
is moved, not rewritten.

## Site content

- Site content: `site/landing.md` is the landing copy, `site/courses.md`
  holds the course index data in front matter, `site/site.css` is the shared
  chrome.
- One converted file on its own, no site chrome, is the lab's HTML
  download, `build/quarto-site/labs/<id>/<id>.html` (D-0054). Phase 4
  deleted `tools/render.py`'s file mode with the old build (D-0061, call 2).
- Themes: `themes/faithful.css` (original page settings) and
  `themes/modern.css` (evidence review plus WCAG 1.4.8).

## Course pages

Moved from `CLAUDE.md` on 2026-10-08, verbatim.

- Course pages (D-0069, D-0070): `tools/quarto_build.py` writes the chooser
  at `/courses/` and one page per course in `site/courses.md` at
  `/courses/<code lowercased, no spaces>/`, with body class `courses` and
  `html-table-processing: none` (otherwise Quarto parses a raw HTML table
  into its own and adds Bootstrap's `table` classes). The course tabs reach
  `tools/template-site.html` as a Pandoc variable (`-V`), which is inserted
  as written; metadata (`-M`) would be escaped.
- Course download (D-0067, D-0071): beside the h1 of each course page with
  two downloadable files or more, every format of a converted handout a
  file (`render.downloadable_files`; so every course with a converted lab),
  a quiet button (hidden until the script shows it) opens a dialog whose
  opt-in checkboxes list the published files, written by
  `render.download_all()`; `site/download-all.js` fetches the ticked ones
  and writes `<code>.zip` in the page (stored, CRC-32, no library). No zip is
  built or published. Its node test, `site/download-all.test.mjs`, runs
  from `tests/test_download_all.py`, which also reads a zip the script's own
  code writes with Python's `zipfile` and tests the markup on two made-up
  labs as well as PH 211's built page. The fetches need the served site.
  The heading row is a fenced div (Quarto writes a `<section>`); a raw
  `<div>` before the "#" heading makes Quarto lift the h1 into its title
  block.

## Quarto details

- Which Pandoc, CI side: CI's step "Use the Pandoc bundled with Quarto"
  finds the binary next to the resolved `quarto` executable and exports it
  as `PANDOC`; it fails unless exactly one `pandoc` is under that folder's
  `tools`, which held on the Linux runner at the first run of PR #15
  (reported 3.10). `tests/test_one_pandoc.py` fails when `PANDOC` is not
  Quarto's, comparing `--version` against `quarto pandoc --version`, never
  a literal. Phase 4 deleted the standalone Pandoc 3.11 install,
  `PANDOC_OLD_BUILD` and the tree test with the old build (D-0061), and
  `test_ci_uses_quartos_pandoc` fails if any step names a standalone Pandoc.
- Chrome (D-0036), in full: the driver checks the Quarto version, then
  dresses every page with the chrome rendered by Pandoc from
  `tools/template.html` and `tools/template-site.html`, the templates the
  old build used and phase 4 kept (`tools/quarto_chrome.py`, D-0061). Three
  body settings in `_quarto.yml` (`section-divs: false`,
  `anchor-sections: false`, `wrap: auto`) make Quarto's `<main>` content
  byte-identical to the old build's (the fixture `test_bodies_unchanged`
  reads), and the driver swaps Quarto's `<main class="content" ...>` for
  the bare `<main>` the templates write. D-0038's pieces are pinned by
  their words, read from `render.py` and the templates
  (`tests/test_quarto_chrome.py::ChromePieces`). `tests/test_site_chrome.py`
  reads `build/quarto-site/` and runs in "Tests" (D-0042);
  `test_footer_as_ruled` ignores script blocks because Quarto's inline link
  handler contains a `mailto:` regex that no setting removes (D-0041).
- No navbar and no search (D-0037); math is MathML (D-0040:
  `html-math-method: mathml`, pinned by `tests/test_quarto_config.py`;
  Quarto's default loads MathJax from a CDN, which fails `NoThirdParty`).
  `website.search` defaults on even with no navbar, and `search: false`
  does not remove the markup or `search.json` in 1.10.18, so
  `strip_search()` in `tools/quarto_build.py` does (D-0043). Quarto copies
  the sim's raw source page into the output before `post()` overwrites it,
  so `strip_search` skips pages without Quarto's generator meta tag.
- After a squash merge `git branch -d` refuses; the PR's commits stay at
  `refs/pull/<n>/head`, so `-D` is safe. `gh pr merge --squash
  --delete-branch` removes the local branch too, so `-D` then reports it
  not found.

## Checking a built page

- Check built pages over a local HTTP server, not `file://`. The desktop
  app's preview pane renders a local file as a processed snapshot, which
  drops injected markup: a sim's injected bar reads as missing when it is in fact
  in the file. `python -m http.server 8733 --directory build/quarto-site`
  and load `http://127.0.0.1:8733/`.
- Start that server from the repo root with `--directory`, never by changing
  into `build/quarto-site`. A process whose working directory is inside it
  makes the next build fail on Windows when it clears the directory.
- Measure layout with a script in the page rather than by eye: the pane
  scales a wide emulated viewport down, so a correct layout can look wrong in
  a screenshot.
- The pane caches a page per origin, and a reload can still serve the old
  copy after a rebuild. Serve each round on a new port, and confirm the CSS
  you just wrote is in the page (look for a declaration only the new version
  has) before trusting a measurement. One round of this session's centering
  work was measured against a stale page.
- Give `--directory` an absolute path. A background shell does not always
  start in the repo root, and a relative path there silently serves the
  wrong folder.
- A server started in the background with `&` outlives the shell. Stop it
  by its command line (`Get-CimInstance Win32_Process`, match `http.server
  <port>`) and confirm the port no longer answers. To run
  `tools/measure_chrome.js` without pasting it, copy it to `build/` (ignored),
  fetch it in the page, strip its leading `await` and `eval` the rest; delete
  the copy after.
- A viewport size set on one tab does not apply to a tab opened after it;
  set the size on the tab you are about to measure.
- To see what Word draws (the question and checkpoint boxes), print a
  scratchpad copy to PDF through Word's automation in PowerShell 5.1
  (`Documents.Open` with `[ref]` arguments, `ExportAsFixedFormat(path, 17)`,
  `Close`/`Quit`, then stop only the WINWORD process ids that appeared after
  `New-Object`) and render pages with poppler's `pdftoppm` beside
  `PDFTOTEXT`; `-gray` gives a PGM whose rows measure box edges in pixels.
  Word drops its COM connection on `Close` after an export
  (`RPC_E_DISCONNECTED`, 2026-10-08): start one Word per file and wrap
  `Close` and `Quit` in `try`; the PDF is already written.
- A fixture page (Pandoc `-s --embed-resources --css themes/modern.css`)
  can be checked in the pane by copying it into the ignored `build/` and
  serving that folder; the pane will not act on a `file://` tab. Delete the
  copy after.
- Comparing downloads with production: Pages answers `<file>.html` with a
  308 to the extensionless path, so fetch with `curl -L`; a local Windows
  build writes CRLF where CI writes LF, so strip `\r` before `cmp`. Compare
  the Word file's `word/document.xml` and `styles.xml`, not the zip, and the
  PDF by `pdftotext` output.

## Measuring and keeping the measured match

- Measuring: `tools/measure_chrome.js` loads every page in same-origin
  iframes and returns 375 px scroll widths (with each page's client
  width), contrast ratios, the sim bar fit, and under
  `courses` the course index and course pages at 375, 1440 and 1920 px:
  the boxes of main, the h1, the intro, tiles, tabs, the lab table and its
  columns, the collapse, Download all and the footnote, and the lines the
  descriptions set with the collapse open (D-0069, D-0070). Its old-build
  comparison was removed with the old build's last reference, 2026-10-06.
  CI does not run it. Serve the `build/` folder from the repo root with an
  absolute path on a port not used before in the session
  (`python -m http.server <port> --directory <absolute path to build>`;
  the sandbox's `.claude/launch.json` holds one configuration per port for
  `preview_start`), open `http://127.0.0.1:<port>/quarto-site/` in the
  browser pane, run the file's text in the pane's JavaScript tool, and
  stop the server after. A page taller than its frame gives 15 px to the
  scrollbar, so record the client width beside a box. Those configurations
  serve the main checkout's `build/`; a worktree's build needs its own, on
  ports not used before.
- Keeping the measured match: the quarto-only block is mostly `revert`
  rules at Bootstrap's own specificity (Bootstrap's reboot, undone). Its
  load-order dependency (Bootstrap, then `site.css`, then `themes/*.css`)
  is written in the block's own comment and guarded by
  `tests/test_quarto_chrome.py::PageShell`, which also guards the single
  `#quarto-content` opener. The reverts cover only the element types
  measured against the old build, so when a page brings a new one (nested
  lists, sub and sup, code, blockquote, hr, caption, table borders), measure
  it first with `tools/measure_chrome.js` plus an injected element and add a
  revert. That measurement compared against the old build, which phase 4
  deleted (D-0061). Since pass 2b the reference is the lab's HTML download,
  which renders the same Markdown with the same theme and no Bootstrap
  (four-items call 4.3): load the modern page and the download in two
  same-origin iframes at 375 and 1440 px and compare computed styles and
  boxes element by element. Measured 2026-10-08 on a made-up lab (a cropped
  picture, a drawn figure, inline and display equations) built in a
  worktree and removed after: `img`, the crop span, `svg.drawn-figure` and
  `math` match with no new revert, since Bootstrap's `vertical-align` on
  img and svg was already reverted and no `<figure>` is made
  (`tests/test_quarto_build.py::LabPages` fails if one appears).
  Measured 2026-10-01: `strong` (on all six pages) and an injected
  `b`, in a paragraph and in an h2, already match; `dd` did not (Bootstrap's
  `margin-left: 0` and `margin-bottom: .5rem`) and now has a revert, pinned
  by `QuartoOnlyCss::test_dd_margins_reverted`. Quarto's hover-preview
  script queries `main.content`, which is null on the bare `<main>`
  (null-guarded, silent). Quarto adds table classes inside `<main>` on
  how-this-was-made: the styles match, the markup is not byte-identical,
  and `test_bodies_unchanged` covers lab pages only.
  Measured 2026-10-08 (pass 3) on converted labs' builds: `h4` (D-0120);
  `table`, `th`, `td` (D-0130: Quarto adds Bootstrap's `table` class to a
  Pandoc table and `html-table-processing: none` does not stop it, so the
  quarto-only block points Bootstrap's margin, padding and rule width at
  the theme's `--table-gap` and `--cell-pad`); `blockquote` (Bootstrap's
  and Quarto's rule, padding, grey and size reverted); a table's
  `table-scroll` box (media.lua, HTML only). Each equal to the download at
  375 and 1440 px, except the table's width (100% on the page, Pandoc's 99%
  in the download). `test_main_is_the_line_then_the_modern_pages` sets
  aside the markup Quarto rewrites (table and row attributes, the
  blockquote class, HTML5 void elements, entities).

## Converting a handout (pass 3's recipe)

Used for PH 211 Labs 2 to 7 by one Sonnet subagent per lab in its own
worktree (D-0119); the main session kept the shared files and the review.

- Copy the original from D-0084's in-scope list to the scratchpad, re-hash
  it against the survey (D-0085), strip it into `originals/<COURSE>/` with
  `tools/strip_identity.py`, and record both hashes in the PR's entry
  (D-0086).
- Draft with `$PANDOC -f docx -t markdown-smart --wrap=none` (`-s` once for
  the Title). Read the structure from the Word XML: each body paragraph's
  style, list (numId, level, format, glyph and font), anchored or inline
  drawings with docPr ids, tables with their alt text. The script that
  printed this lived in the scratchpad; rewrite it (about 150 lines of
  standard-library Python) rather than trust Pandoc's lists.
- Markup: the spec's rules, its "Pass 3 additions" (headings, box alt text,
  math-font text, second lists, Symbol-font text, dead links,
  indentation), round-bullet lists by meaning (`::: action` only for
  steps, `::: equipment` under an Equipment heading, else plain: D-0211,
  D-0212), arrows as `::: hint` by glyph, question styles' bold written as `**...**` until the word check
  agrees, pictures only from `tools/media.py extract`.
- Iterate `tools/check_unchanged.py` and `tools/check_numbers.py` to `ok`;
  fix the Markdown, never the checks. A check or test a lab cannot pass
  lands as its own PR first, with made-up fixtures (D-0119, call 4).
- Shared files after rebasing on main: the lab's ids in
  `tests/question-ids.json` and its cap in `HTML_CAPS`, each inserted in
  sorted order (parallel PRs then touch different lines), the `document`
  key on its course row; build, measure the HTML download, and set the cap
  at 1.10 times, rounded up to 10,000.
- Review (D-0090): screenshot the PR preview's page at 375 px (scroll width
  equals client width, labels, pictures loaded) and look at the PDF pages
  with tables, figures and boxes.

Pass 4's additions to the recipe (PH 212 Labs 1, 2, 4, 5, 6; D-0132 to D-0142):

- **An original holding a secret** (an activation code, a personal link
  target): the main session alone opens it, writes the passages to a list
  in the scratchpad, and runs `strip_identity.py ORIGINAL STRIPPED
  --redact LIST`; subagents get only the redacted copy and its hash, and
  copy it byte for byte (no strip step). Rescan the result for each
  passage before anything is committed. Word's labels for a redacted
  `document.xml` need their own record in `docs/word-labels.json`
  (`redacted_from`; a link-list-only redaction needs none).
- **A declared omission that ends a sentence:** the word check joins the
  sentence's period to the marker, so the declared passage carries the
  period (D-0136).
- **Run the whole PR set through CI before merging any.** Three of five
  labs failed in CI for reasons outside the conversion (a print test, an
  empty-alt download, a column width, a landscape page), each fixed by its
  own tool PR first. After a tool PR merges, rebase every open lab; the
  shared files (`tests/question-ids.json`, `HTML_CAPS`, `site/courses.md`)
  then conflict, and the cheap resolution is to take main's version and
  re-insert the lab's entries by script, in sorted order.
- **Table widths and landscape sections** are in the spec's "Pass 4
  additions": the word check reads both. A pipe table's separator sets
  its shares only when some line, the dashes included, passes 72
  characters; Pandoc rewrites a pipe table's dashes to fit the text
  unless the ratio is drawn by hand.
- **Print tests read the printed pages.** To see why one fails, print the
  page as `PrintKeeps.printed` does and read each page's last lines; the
  failures were a contents item ending a page, a label paragraph with a
  heading's words, and a question taller than a page.
- **Word's own rendering:** `Documents.Open` on a downloaded file can hang
  behind a hidden dialog; stop only your own WINWORD id. The owner's
  Word may be open on a copy of the same lab.
- **Before committing the ledger or STATE, run `pwd` and `git branch
  --show-current`:** a shell left in a worktree put a ledger commit on a
  lab's branch (caught before the push, 2026-10-09).
- **Merging in sequence:** `gh pr checks N --watch`, then merge, then
  `gh run watch` on main's newest run before the next merge. A subagent
  that restates its report on every stop can be stopped with TaskStop once
  its commit is read.

## Drawn figures (S13)

- `tools/figures.py`'s layout rules come from Word's own PDFs of the
  originals: print a scratchpad copy through Word (above), turn the page
  into vectors with poppler's `pdftocairo -svg`, and read glyph origins
  (`<use x y>`) and outline paths from it. That gave each rule in the
  module (baselines, insets from the outline's inner edge, line height from
  the larger of the Windows and hhea metrics, Cambria Math by its hhea,
  arrowheads three times at least 2 pt, a word too wide for its box at the
  left inset) and the measured fit: within 0.11 pt of Word on every label
  of PH 213 Labs 2 and 4 (`docs/superpowers/plans/2026-10-08-pass-2b-figures.md`).
- A new drawn figure that stops the converter names what it lacks; measure
  that against Word's PDF the same way before adding it.
- `tools/font-metrics.json` is made once by `tools/make_font_metrics.py`
  from Liberation Serif 2.1.5 and Carlito (OFL; the release and repository
  are in its docstring) and Windows' Cambria Math and Script MT Bold
  (numbers only). Fetch the free fonts into the scratchpad; never commit a
  font file.

## Widths

Two, on purpose (ledger 56 to 58, D-0070). `--chrome-measure` is 68
characters, the evidence review's reading measure, and governs anything read
as prose. `--chrome-shell` is the page frame: 72rem on document pages (the
`:root` value) and 96rem on site pages (set on `body.site-page`), where the
course tiles and the lab table use all of it. On the course index and course
pages (body class `courses`) the prose track sits at the shell's left edge;
elsewhere it is centered (D-0029). Document reading columns stay at the
measure and grow their type above 1440 px instead. Do not widen a reading
column to fill a screen; that number is an owner decision, not a styling
one. A table's description column is not a reading column: the owner chose
it wider than the measure (D-0070).

## Deploy

- Production is Cloudflare Pages, Direct Upload project `osu-physics-labs`
  in the owner's own account: `https://osu-physics-labs.pages.dev/`,
  unlisted (ledger 37, 48; D-0047 to D-0050). Cut over 2026-10-01.
- `.github/workflows/verify.yml`, job `deploy` (needs `verify`): downloads
  the folder `verify` tested (artifact `quarto-site`, `_quarto.yml`'s
  `output-dir`), runs the pinned `npx --yes wrangler@<version> pages deploy`
  (the pin lives in `tests/test_create_project_workflow.py`), then
  `tools/check_deployed.py` against the deployment URL once and, on a push
  to `main`, against the `pages.dev` alias with `--wait 120` (D-0060: the
  alias can serve the previous deployment for seconds after "Deployment
  complete", so that step reruns the whole check every 5 s until one
  complete run passes; its last line gives the attempts and seconds, the
  measured lag). A push to `main` is production; a
  pull request from this repository is a preview (its own URL, `noindex`
  by default, public); a fork's pull request deploys nothing.
- Settings, never in the repo: secrets `CLOUDFLARE_API_TOKEN` (Account,
  Cloudflare Pages, Edit) and `CLOUDFLARE_ACCOUNT_ID`, which Claude never
  reads or handles; repository variable `CLOUDFLARE_PAGES_PROJECT`. Only
  `verify.yml` and `create-pages-project.yml` may name a secret (tested).
- To stand the site up in another account: set the two secrets and the
  variable, run "create Pages project" once from the Actions tab (it sets
  the production branch to `main`; the dashboard cannot create an empty
  Direct Upload project), then push to `main`.
- `check_deployed.py` sends its own user agent: Cloudflare refuses Python's
  default one with a 403 (error 1010). To check a deployment by hand,
  compare against that run's artifact (`gh run download <run> -n
  quarto-site`), never a local build: the Linux and Windows builds name the
  Bootstrap stylesheet with different hashes.
- Never run wrangler from this machine inside a Claude Code session:
  wrangler 4.146.0 detects an agent from environment variables and may
  turn a Pages deploy or create into a Workers one.
- Retired: Vercel project `osu-physics-lab-library`
  (`https://osu-physics-lab-library.vercel.app`). One project routing rule
  ("Moved to Cloudflare Pages", regex `^/(.*)$`, 308 to the same path on
  `pages.dev`) redirects every path, set in the project's settings
  2026-10-01; no file in the repo. Its build settings still run
  `tools/render.py --site`; phase 4 deleted that mode (D-0061), so the
  command now writes nothing, and `build/site/` is never made. What Vercel
  reports for such a build was not checked; a red Vercel status on `main`
  blocks nothing. Turning the builds off or deleting the project is
  the owner's (spec call 1). Every Vercel change needs the owner's word.

## Sims

- A sim is one self-contained HTML page in `sims/<id>/index.html` that must
  keep working opened from disk, offline: inline CSS and JS, no network, and
  a `default-src 'none'` Content Security Policy. Ledger 38 is why there is
  no framework here.
- The build injects a bar (the logo and a way back; no draft banner since
  D-0156) into the published copy only; the source file is never edited for the site. The injected bar is
  34 px tall at 1280x720 (measured 2026-09-21); the sim fits in 720 px with
  it. The sim's own file carries Open Sans Regular and Bold as data: URIs
  (D-0026); this is a change to the sim's own source, not injected chrome,
  so "the source file is never edited for the site" still holds.
- A sim ships its own no-dependency node test script beside it, and CI runs
  every one. A check whose file is not in this checkout is reported as
  skipped, never as a pass.
