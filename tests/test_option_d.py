"""Option D (D-0216), its build calls (D-0223) and the legend's deletion
(D-0218).

The filter on made-up Markdown first (D-0119 call 4), then the built site:
every handout and the Lab Handbook loaded by headless Chrome in 1440 x 800
frames, in the light and the dark scheme, measured by a script in the page.
Run `python tools/quarto_build.py` first.
"""

import html
import json
import re
import subprocess
import sys
import tempfile
import unittest
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
QSITE = ROOT / "build" / "quarto-site"
FILTERS = ROOT / "tools" / "filters"
sys.path.insert(0, str(ROOT / "tools"))
import downloads       # noqa: E402
import quarto_build    # noqa: E402
import render          # noqa: E402
from test_list_markers import divs  # noqa: E402

ARROW = "➢"
SOURCES = {p.stem: p for p in (ROOT / "curriculum").rglob("*.md")}
# D-0210: the pages with the contents column, every handout and the handbook.
PAGES = sorted(d for d in SOURCES if quarto_build.carries_contents(d))


def run(markdown):
    out = subprocess.run(
        [render.PANDOC, "-f", render.FROM, "-t", "html5", "--lua-filter", str(FILTERS / "questions.lua"),
         "--lua-filter", str(FILTERS / "labels.lua")] + downloads.box_colours(),
        input=markdown, capture_output=True, encoding="utf-8", check=True)
    return out.stdout


def parse(path):
    out = subprocess.run([render.PANDOC, "-f", render.FROM, "-t", "json", str(path)],
                         check=True, capture_output=True, encoding="utf-8")
    return json.loads(out.stdout)["blocks"]


SAMPLE = """## Part 1

### A step

::: question
Stem.

::: hint
- Inside a question.
:::
:::

::: action
- A step.
:::

:::: box
### A box

::: hint
- Inside a box.
:::
::::
"""


class Filter(unittest.TestCase):
    """tools/filters/labels.lua on made-up Markdown (D-0223 (1))."""

    def test_every_tip_and_step_list_opens_with_its_word(self):
        out = run(SAMPLE)
        self.assertEqual(re.findall(r'<div class="(hint|action)">\n<div class="block-label">\n([^<]*)\n</div>', out),
                         [("hint", "Tip"), ("action", "Things to do"), ("hint", "Tip")])

    def test_word_carries_the_words_as_body_paragraphs(self):
        with tempfile.TemporaryDirectory() as tmp:
            dest = Path(tmp) / "m.docx"
            subprocess.run([render.PANDOC, "-f", render.FROM, "-o", str(dest),
                            "--lua-filter", str(FILTERS / "questions.lua"),
                            "--lua-filter", str(FILTERS / "labels.lua")] + downloads.box_colours(),
                           input=SAMPLE, encoding="utf-8", check=True)
            xml = zipfile.ZipFile(dest).read("word/document.xml").decode("utf-8")
        self.assertEqual(paragraphs(xml).count("Tip"), 2)
        self.assertEqual(paragraphs(xml).count("Things to do"), 1)


def paragraphs(xml):
    """Each Word paragraph's text, its runs joined."""
    return ["".join(re.findall(r"<w:t(?: [^>]*)?>([^<]*)</w:t>", p))
            for p in re.findall(r"<w:p[ >].*?</w:p>", xml, re.S)]


# The measuring page: each lab page in a 1440 x 800 frame, so its media
# queries and 100vh see that window. The script waits for every frame's
# fonts, then writes its findings where --dump-dom prints them.
WRAPPER = """<!doctype html><html><head><meta charset="utf-8"></head><body>
{frames}
<script>
const MEASURE = {measure};
window.addEventListener("load", async () => {{
  const out = {{}};
  for (const f of document.querySelectorAll("iframe")) {{
    await f.contentDocument.fonts.ready;
    out[f.dataset.id] = MEASURE(f.contentDocument, f.contentWindow);
  }}
  document.body.setAttribute("data-out", JSON.stringify(out));
}});
</script></body></html>"""

MEASURE = r"""(doc, win) => {
  const cs = (el, pseudo) => win.getComputedStyle(el, pseudo);
  const CARD = ".question, .checkpoint, .box";
  const BAND = ".question-label, .checkpoint-label";
  const out = {cards: [], edges: [], lists: [], gaps: []};
  for (const card of doc.querySelectorAll(CARD)) {
    const kind = card.classList.contains("question") ? "question"
      : card.classList.contains("checkpoint") ? "checkpoint" : "box";
    const nested = !!card.parentElement.closest(CARD);
    const first = card.firstElementChild;
    const band = first && (first.matches(BAND) || /^H[2-6]$/.test(first.tagName)) ? first : null;
    const s = cs(card);
    out.cards.push({kind, nested, body: s.backgroundColor, top: s.borderTopWidth,
      topColor: s.borderTopColor, left: s.borderLeftWidth, leftColor: s.borderLeftColor,
      band: band ? [cs(band).backgroundColor, cs(band).color] : null});
    // The space above the content (below the band, or below the border)
    // and below it, from element boxes: margins that escape show as space.
    const r = card.getBoundingClientRect();
    // A box inside a card has no band: its title is its first content.
    const lead = nested ? null : band;
    const start = lead ? lead.getBoundingClientRect().bottom : r.top + parseFloat(s.borderTopWidth);
    const end = r.bottom - parseFloat(s.borderBottomWidth);
    let lo = Infinity, hi = -Infinity;
    for (const el of card.querySelectorAll("*")) {
      if (lead && (el === lead || lead.contains(el))) continue;
      const b = el.getBoundingClientRect();
      if (b.height === 0 && b.width === 0) continue;
      lo = Math.min(lo, b.top); hi = Math.max(hi, b.bottom);
    }
    out.gaps.push({nested, text: (lead || card).textContent.trim().slice(0, 40),
      above: lo - start, below: end - hi});
    for (const list of card.querySelectorAll(":scope > ul, :scope > ol")) {
      out.lists.push(cs(list).paddingLeft);
    }
  }
  for (const el of doc.querySelectorAll(".hint, .action")) {
    const tab = el.firstElementChild;
    out.edges.push({kind: el.classList.contains("hint") ? "hint" : "action",
      edge: cs(el).borderLeftWidth + " " + cs(el).borderLeftColor,
      word: tab && tab.classList.contains("block-label") ? tab.textContent.trim() : null,
      tab: tab ? [cs(tab).backgroundColor, cs(tab).color] : null});
  }
  // The contents column with each top-level section open in turn, and in
  // it each visible link in turn marked current (bold, so it may wrap):
  // the tallest the list gets, and the shortest link row.
  const nav = doc.querySelector(".page-contents");
  const tops = [...nav.querySelectorAll("details > ol > li")];
  const links = [...nav.querySelectorAll("a")];
  out.overflowY = cs(nav).overflowY;
  out.tallest = 0;
  out.over = 0;
  let row = Infinity;
  for (const li of tops) {
    tops.forEach(t => t.classList.toggle("open", t === li));
    for (const a of links) {
      if (a.getBoundingClientRect().height === 0) continue;
      links.forEach(l => l.removeAttribute("aria-current"));
      a.setAttribute("aria-current", "location");
      out.tallest = Math.max(out.tallest, nav.scrollHeight);
      out.over = Math.max(out.over, nav.scrollHeight - nav.clientHeight);
      for (const b of links) {
        const h = b.getBoundingClientRect().height;
        if (h > 0) row = Math.min(row, h);
      }
    }
  }
  out.row = row;
  return out;
}"""


def measure(dark, height=800, script=MEASURE, files=None):
    """`script`'s findings for each of `files` (id to path; the lab pages)."""
    files = files or {d: QSITE / "labs" / d / "modern" / "index.html" for d in PAGES}
    frames = "\n".join(
        '<iframe data-id="{}" src="{}" style="width:1440px;height:{}px;border:0"></iframe>'.format(
            d, path.as_uri(), height) for d, path in files.items())
    with tempfile.TemporaryDirectory() as tmp:
        page = Path(tmp) / "measure.html"
        page.write_text(WRAPPER.format(frames=frames, measure=script), encoding="utf-8")
        flags = ["--force-dark-mode"] if dark else []
        dom = subprocess.run([downloads.CHROME, "--headless", "--disable-gpu",
                              "--allow-file-access-from-files", "--virtual-time-budget=30000"]
                             + flags + ["--dump-dom", page.as_uri()],
                             check=True, capture_output=True, encoding="utf-8").stdout
    found = re.search(r'data-out="([^"]*)"', dom)
    if not found:
        raise AssertionError("the measuring script wrote nothing; is the site built?")
    return json.loads(html.unescape(found.group(1)))


WHITE, BLACK, CLEAR = "rgb(255, 255, 255)", "rgb(0, 0, 0)", "rgba(0, 0, 0, 0)"
ORANGE, LUMINANCE, STAR = "rgb(215, 63, 9)", "rgb(255, 181, 0)", "rgb(0, 59, 92)"
STRATOSPHERE, PINE, SEAFOAM = "rgb(0, 106, 142)", "rgb(74, 119, 60)", "rgb(184, 221, 225)"
DARK_PAGE = "rgb(20, 24, 27)"
# What each card wears, light and dark (D-0216 (2)): its body, its border
# and its band's fill and words. A box's edge turns Seafoam in the dark.
CARDS = {
    False: {"question": (WHITE, ORANGE, [ORANGE, WHITE]),
            "checkpoint": (WHITE, LUMINANCE, [LUMINANCE, BLACK]),
            "box": (WHITE, STAR, [STAR, WHITE])},
    True: {"question": (DARK_PAGE, ORANGE, [ORANGE, WHITE]),
           "checkpoint": (DARK_PAGE, LUMINANCE, [LUMINANCE, BLACK]),
           "box": (DARK_PAGE, SEAFOAM, [STAR, WHITE])},
}
# A tip's edge is High Tide in the dark, where Stratosphere is 2.93:1 (D-0226).
EDGES = {dark: {"hint": ("4px " + edge, [STRATOSPHERE, WHITE], "Tip"),
                "action": ("4px " + PINE, [PINE, WHITE], "Things to do")}
         for dark, edge in ((False, STRATOSPHERE), (True, "rgb(0, 133, 155)"))}


class Built(unittest.TestCase):
    """The built pages, as Chrome lays them out at 1440 x 800."""

    @classmethod
    def setUpClass(cls):
        cls.light, cls.dark = measure(False), measure(True)
        cls.short = measure(False, height=510)

    def each(self, dark=False):
        for doc_id, found in (self.dark if dark else self.light).items():
            yield doc_id, found

    def test_every_page_was_measured(self):
        self.assertEqual(sorted(self.light), PAGES)
        self.assertEqual(sorted(self.dark), PAGES)

    def test_cards_wear_their_colours(self):
        untitled = 0
        for dark in (False, True):
            for doc_id, found in self.each(dark):
                for card in found["cards"]:
                    if card["nested"]:
                        continue
                    body, border, band = CARDS[dark][card["kind"]]
                    with self.subTest(doc=doc_id, dark=dark, card=card["kind"]):
                        self.assertEqual((card["body"], card["top"], card["topColor"]), (body, "2px", border))
                        if card["band"] is None and card["kind"] == "box":
                            untitled += 1
                        else:
                            self.assertEqual(card["band"], band)
        # Four boxes open with a paragraph, not a title, so carry no band: six
        # once, less the PH 211 Lab 1 legend (D-0218) and PH 212 Lab 5's
        # uncertainty box, which has a title now (D-0231); light and dark.
        self.assertEqual(untitled, 8)

    def test_a_box_inside_a_card_takes_the_light_form(self):
        seen = 0
        for dark in (False, True):
            for doc_id, found in self.each(dark):
                for card in found["cards"]:
                    if not card["nested"]:
                        continue
                    seen += 1
                    with self.subTest(doc=doc_id, dark=dark):
                        self.assertEqual((card["body"], card["top"], card["left"], card["leftColor"]),
                                         (CLEAR, "0px", "4px", SEAFOAM if dark else STAR))
                        self.assertEqual(card["band"][0], CLEAR)
        self.assertEqual(seen, 6)  # three boxes inside questions, light and dark

    def test_tips_and_step_lists_are_an_edge_and_a_labelled_tab(self):
        counts = {"hint": 0, "action": 0}
        for dark in (False, True):
            for doc_id, found in self.each(dark):
                for el in found["edges"]:
                    counts[el["kind"]] += 1
                    with self.subTest(doc=doc_id, dark=dark, kind=el["kind"]):
                        self.assertEqual((el["edge"], el["tab"], el["word"]), EDGES[dark][el["kind"]])
        # On these 20 pages: every tip and step list in the sources (D-0218
        # took three of each with the legends), light and dark.
        hints = sum(divs(parse(SOURCES[d]), "hint") for d in PAGES)
        actions = sum(divs(parse(SOURCES[d]), "action") for d in PAGES)
        self.assertEqual(counts, {"hint": 2 * hints, "action": 2 * actions})

    def test_space_above_a_cards_content_equals_the_space_below(self):
        # D-0216 (3); within half a CSS pixel, the layout's sub-pixel
        # rounding. The space is the padding: .9rem in a card, .1rem in a
        # box inside one (16px rem), so a padding lost on both sides fails.
        for doc_id, found in self.each():
            for gap in found["gaps"]:
                with self.subTest(doc=doc_id, card=gap["text"]):
                    padding = 1.6 if gap["nested"] else 14.4
                    self.assertAlmostEqual(gap["above"], padding, delta=0.5)
                    self.assertAlmostEqual(gap["below"], padding, delta=0.5)

    def test_a_list_directly_in_a_card_is_indented_2_6rem(self):
        for doc_id, found in self.each():
            for padding in found["lists"]:
                with self.subTest(doc=doc_id):
                    self.assertEqual(padding, "41.6px")   # 2.6rem of 16px

    def test_contents_column_fits_with_any_section_open(self):
        # D-0223 (3): no list scrolls at 1440 x 800, nor at 510 px tall
        # (the ruling's "about 510"), whichever section is open and
        # whichever link is current; every link row is at least 24 px;
        # scrolling stays the fallback for shorter windows.
        for height, pages in ((800, self.light), (510, self.short)):
            for doc_id, found in pages.items():
                with self.subTest(doc=doc_id, height=height):
                    self.assertEqual(found["overflowY"], "auto")
                    self.assertEqual(found["over"], 0, "tallest list {} px".format(found["tallest"]))
                    self.assertGreaterEqual(found["row"], 24)


def built_text_files():
    for path in QSITE.rglob("*"):
        if path.suffix in (".html", ".css", ".js"):
            yield path, path.read_text(encoding="utf-8", errors="replace")


class Files(unittest.TestCase):
    """The built files and downloads."""

    def test_no_arrow_anywhere_in_the_build(self):
        # D-0216 (1), D-0223 (1): not the character, not its CSS escape.
        for path, text in built_text_files():
            with self.subTest(file=path.relative_to(QSITE).as_posix()):
                self.assertNotIn(ARROW, text)
                self.assertNotIn("\\27A2", text.upper())
        for docx in QSITE.rglob("*.docx"):
            with self.subTest(file=docx.name):
                self.assertNotIn(ARROW, zipfile.ZipFile(docx).read("word/document.xml").decode("utf-8"))

    def test_downloads_carry_the_words(self):
        for doc_id in PAGES:
            blocks = parse(SOURCES[doc_id])
            want = {"Tip": divs(blocks, "hint"), "Things to do": divs(blocks, "action")}
            lab = QSITE / "labs" / doc_id
            page = (lab / (doc_id + ".html")).read_text(encoding="utf-8")
            word = paragraphs(zipfile.ZipFile(lab / (doc_id + ".docx")).read("word/document.xml").decode("utf-8"))
            for words, n in want.items():
                with self.subTest(doc=doc_id, words=words):
                    self.assertEqual(page.count('<div class="block-label">\n' + words + "\n</div>"), n)
                    # A lab report pads its tabs with no-break spaces (D-0225).
                    self.assertEqual([p.strip("\u00a0") for p in word].count(words), n)

    def test_word_box_colours_unchanged(self):
        # D-0223 (2): the question box keeps its rule and fill in Word, and
        # the checkpoint its own, the values before Option D; that the boxes
        # wear them is test_downloads.py's (test_word_box_is_the_modern_block).
        self.assertEqual(downloads.box_colours(),
                         ["-M", "box-rule=D73F09", "-M", "box-fill=F4F7F9",
                          "-M", "checkpoint-rule=FFB500", "-M", "checkpoint-fill=FDD26E"])


class Legend(unittest.TestCase):
    """D-0218: the "As you work through the lab" legend is gone."""

    def test_no_handout_holds_the_legend(self):
        for doc_id, path in SOURCES.items():
            with self.subTest(doc=doc_id):
                text = path.read_text(encoding="utf-8")
                self.assertEqual(divs(parse(path), "legend-question"), 0)
                self.assertNotIn("As you work through the lab", text)


if __name__ == "__main__":
    unittest.main()
