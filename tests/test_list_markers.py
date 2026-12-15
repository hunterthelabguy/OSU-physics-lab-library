"""Lists by meaning (D-0211, D-0212, D-0215): a plain list's en dash, the
steps' disc, and the equipment list as one wrapped run with role="list".

The filter, the wiring and the markers are tested on made-up Markdown
(D-0119 call 4). `HandoutCounts` pins each handout's `action` and
`equipment` blocks to the ruled table, and the totals (D-0217, D-0222).
"""

import html
import json
import os
import re
import subprocess
import sys
import tempfile
import unittest
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PANDOC = os.environ.get("PANDOC", "pandoc")
FILTER = ROOT / "tools" / "filters" / "equipment.lua"
sys.path.insert(0, str(ROOT / "tools"))
import downloads                          # noqa: E402
import render                             # noqa: E402
from subset_fonts import covers           # noqa: E402

EQUIPMENT = "::: equipment\n- Meter stick\n- Cart with *two* masses\n- [Clamp](https://example.org/clamp)\n:::\n"
PLAIN = "- A plain item\n- Another\n"
RUN = ('<ul role="list"><li>Meter stick</li><li>Cart with <em>two</em> masses</li>'
       '<li><a href="https://example.org/clamp">Clamp</a></li></ul>')


def pandoc(text, to, *extra):
    return subprocess.run([PANDOC, "-f", render.FROM, "-t", to, "--wrap=none",
                           "--lua-filter", str(FILTER)] + list(extra),
                          input=text, capture_output=True, encoding="utf-8")


def word_bullets(docx):
    """The Word file's list paragraphs, each as its list's level-0 format:
    "bullet" for a bulleted list."""
    with zipfile.ZipFile(docx) as z:
        xml = z.read("word/document.xml").decode("utf-8")
        numbering = z.read("word/numbering.xml").decode("utf-8")
    abstract = dict(re.findall(r'<w:num w:numId="(\d+)"[^>]*>\s*<w:abstractNumId w:val="(\d+)"', numbering))

    def fmt(num_id):
        block = re.search(r'<w:abstractNum w:abstractNumId="{}".*?</w:abstractNum>'.format(abstract[num_id]),
                          numbering, re.S).group(0)
        return re.search(r'<w:lvl w:ilvl="0".*?<w:numFmt w:val="(\w+)"', block, re.S).group(1)
    return [fmt(n) for n in re.findall(r'<w:numId w:val="(\d+)"', xml)]


class Filter(unittest.TestCase):
    """tools/filters/equipment.lua on made-up Markdown."""

    def test_html_is_one_run_with_the_list_role(self):
        # "html" is Quarto's format name, "html5" the HTML download's.
        for to in ("html", "html5"):
            with self.subTest(to=to):
                out = pandoc(EQUIPMENT + "\n" + PLAIN, to)
                self.assertEqual(out.returncode, 0, out.stderr)
                self.assertIn('<div class="equipment">\n' + RUN + "\n</div>", out.stdout)
                # Any other list is Pandoc's own.
                self.assertIn("<ul>\n<li>A plain item</li>", out.stdout)

    def test_a_loose_list_is_one_run_too(self):
        out = pandoc("::: equipment\n- Meter stick\n\n- Ruler\n:::\n", "html")
        self.assertIn('<ul role="list"><li>Meter stick</li><li>Ruler</li></ul>', out.stdout)

    def test_word_keeps_the_bulleted_list(self):
        # The Markdown download is the source, copied (downloads.markdown).
        with tempfile.TemporaryDirectory() as tmp:
            docx = Path(tmp) / "out.docx"
            out = pandoc(EQUIPMENT, "docx", "-o", str(docx))
            self.assertEqual(out.returncode, 0, out.stderr)
            self.assertEqual(word_bullets(docx), ["bullet"] * 3)

    def test_an_item_of_more_than_one_line_fails(self):
        out = pandoc("::: equipment\n- Meter stick\n\n  More about it.\n:::\n", "html")
        self.assertNotEqual(out.returncode, 0)
        self.assertIn("an equipment item is one line of text", out.stderr)


class Wiring(unittest.TestCase):
    """Both HTML renders run the filter: the lab page (Quarto's front
    matter) and the HTML download (tools/downloads.py); Word does not."""

    def test_lab_pages_list_the_filter(self):
        pages = sorted((ROOT / "labs").glob("*/modern/index.qmd"))
        self.assertTrue(pages, "run tools/quarto_build.py first")
        for page in pages:
            with self.subTest(page=page.parent.parent.name):
                self.assertRegex(page.read_text(encoding="utf-8"), r'"[./]+/tools/filters/equipment\.lua"')

    def test_downloads_of_a_made_up_lab(self):
        with tempfile.TemporaryDirectory() as tmp:
            source = Path(tmp) / "fixture-lab.md"
            source.write_text('---\nid: "fixture-lab"\ntitle: "Fixture"\n---\n\n# Fixture\n\n'
                              + EQUIPMENT, encoding="utf-8", newline="\n")
            doc = {"path": str(source), "meta": render.pandoc_meta(str(source)),
                   "lab_dir": str(Path(tmp) / "labs" / "fixture-lab")}
            page, docx = Path(tmp) / "fixture-lab.html", Path(tmp) / "fixture-lab.docx"
            downloads.html(doc, str(page))
            downloads.word(doc, str(docx))
            # The download wraps long lines between words; never between items.
            self.assertIn(RUN, re.sub(r"\s+", " ", page.read_text(encoding="utf-8")))
            self.assertEqual(word_bullets(docx), ["bullet"] * 3)


# Each reclassified handout's (`action`, `equipment`) block counts, from the
# rows of docs/superpowers/specs/2026-12-03-action-blocks-by-meaning.md as
# D-0212 (3) and D-0215 amend them: a row the table gives as "action" or
# "action (legend)" stays `::: action`, and a list under an Equipment
# heading is `::: equipment`. One line per file, landed together (D-0222).
# The three Lab 1 legends' "action (legend)" rows went with the legends
# (D-0218), one each from PH 211, PH 212 and PH 213 Lab 1.
RECLASSIFIED = {
    "ph211-capstone-handout": (2, 4),
    "ph211-data-analysis-handout": (3, 1),
    "ph211-describing-an-experiment-handout": (5, 2),
    "ph211-designing-an-experiment-handout": (0, 1),
    "ph211-hypothesis-testing-handout": (0, 1),
    "ph211-team-building-handout": (4, 1),
    "ph211-uncertainty-handout": (1, 1),
    "ph212-capstone-handout": (0, 0),
    "ph212-data-analysis-handout": (3, 1),
    "ph212-designing-experiments-handout": (2, 1),
    "ph212-extending-a-model-handout": (3, 1),
    "ph212-hypothesis-testing-handout": (0, 1),
    "ph212-sharing-and-comparing-handout": (1, 1),
    "ph213-analysis-and-testing-handout": (1, 1),
    "ph213-capstone-handout": (2, 5),
    "ph213-data-analysis-handout": (1, 1),
    "ph213-data-taking-handout": (5, 1),
    "ph213-hypothesis-testing-handout": (0, 1),
    "ph213-model-building-handout": (0, 1),
    "ph21x-lab-handbook": (0, 0),
}


def divs(node, name):
    """How many Divs of class `name` Pandoc's parse holds, at any depth."""
    if isinstance(node, list):
        return sum(divs(n, name) for n in node)
    if not isinstance(node, dict):
        return 0
    here = node.get("t") == "Div" and name in node["c"][0][1]
    return int(here) + divs(node.get("c"), name)


class HandoutCounts(unittest.TestCase):
    """A reclassified handout holds the blocks its table rows say (D-0211,
    D-0212, D-0215), counted through Pandoc's parse of its source. Counts
    only: two lists in one file that swap classes still pass, so placement
    is checked in review, against the table."""

    def test_reclassified_handouts_match_the_table(self):
        sources = {p.stem: p for p in (ROOT / "curriculum").rglob("*.md")}
        for doc_id, expected in RECLASSIFIED.items():
            with self.subTest(handout=doc_id):
                out = subprocess.run([PANDOC, "-f", render.FROM, "-t", "json", str(sources[doc_id])],
                                     check=True, capture_output=True, encoding="utf-8")
                blocks = json.loads(out.stdout)["blocks"]
                self.assertEqual((divs(blocks, "action"), divs(blocks, "equipment")), expected)

    def test_every_handout_is_counted_and_the_totals_are_the_ruled_ones(self):
        # D-0217 (3): of the 152 blocks, 36 stayed `action` (33 steps and 3
        # legend items) and 26 are `equipment`; the other 90 are plain lists,
        # which no class marks. D-0218 deleted the three legends, so 33.
        files = {p.stem for p in (ROOT / "curriculum").rglob("*-handout.md")}
        self.assertEqual(set(RECLASSIFIED), files | {"ph21x-lab-handbook"})
        self.assertEqual(tuple(map(sum, zip(*RECLASSIFIED.values()))), (33, 26))


# A page as the lab page and the HTML download build it: the chrome's
# stylesheet, then the theme, the site's nav outside `main`, and in `main`
# one of each kind of list. The script writes each list's computed marker
# where --dump-dom prints it.
PAGE = """<!doctype html><html><head><meta charset="utf-8">{css}</head>
<body class="theme-modern fullcontent quarto-light">
<nav class="site-nav"><ul id="chrome"><li>Home</li></ul></nav>
<main id="content">
<nav class="page-contents"><ol id="contents"><li>Part 1<ol id="contents-nested"><li>Part 1a</li></ol></li></ol></nav>
<ul id="plain"><li>a<ul id="plain-nested"><li>b</li></ul></li></ul>
<ol id="numbered"><li>c<ul id="in-numbered"><li>d</li></ul></li></ol>
<div class="question"><ul id="in-question"><li>e</li></ul></div>
<div class="action"><ul id="steps"><li>f<ul id="steps-nested"><li>g</li></ul></li></ul></div>
<div class="box"><div class="action"><ul id="boxed-steps"><li>h</li></ul></div></div>
<div class="hint"><ul id="hint"><li>i</li></ul></div>
<div class="equipment">{run}</div>
</main>
<script>
const out = {{}};
for (const list of document.querySelectorAll("ul[id], ol[id]")) {{
  const li = list.querySelector(":scope > li");
  out[list.id] = getComputedStyle(li).listStyleType;
}}
const items = document.querySelectorAll(".equipment li");
out.equipment = [...items].map(li => [getComputedStyle(li).display, getComputedStyle(li, "::before").content]);
out.hintMark = getComputedStyle(document.querySelector("#hint > li"), "::before").content;
document.body.setAttribute("data-out", JSON.stringify(out));
</script></body></html>"""

DASH = '"–  "'
DOT = '" · " / ""'


class Markers(unittest.TestCase):
    """The theme's markers, as Chrome computes them (D-0212 (1) to (3))."""

    @classmethod
    def setUpClass(cls):
        css = "".join('<link rel="stylesheet" href="{}">'.format((ROOT / p).as_uri())
                      for p in ("site/site.css", "themes/modern.css"))
        with tempfile.TemporaryDirectory() as tmp:
            page = Path(tmp) / "page.html"
            page.write_text(PAGE.format(css=css, run=RUN), encoding="utf-8")
            dom = subprocess.run([downloads.CHROME, "--headless", "--disable-gpu", "--dump-dom",
                                  page.as_uri()], check=True, capture_output=True,
                                 encoding="utf-8").stdout
        cls.out = json.loads(html.unescape(re.search(r'data-out="([^"]*)"', dom).group(1)))

    def test_plain_lists_take_the_en_dash(self):
        for list_id in ("plain", "plain-nested", "in-numbered", "in-question"):
            with self.subTest(list=list_id):
                self.assertEqual(self.out[list_id], DASH)

    def test_steps_take_the_disc(self):
        for list_id in ("steps", "steps-nested", "boxed-steps"):
            with self.subTest(list=list_id):
                self.assertEqual(self.out[list_id], "disc")

    def test_the_rest_are_untouched(self):
        self.assertEqual(self.out["numbered"], "decimal")
        self.assertEqual(self.out["hint"], "none")
        self.assertEqual(self.out["hintMark"], "none")  # no arrow; its tab names it (D-0216 (1))
        self.assertEqual(self.out["chrome"], "disc")     # the browser's, outside main
        # The contents column (D-0210) is an ordered list inside main.
        self.assertEqual(self.out["contents"], "none")
        self.assertEqual(self.out["contents-nested"], "none")

    def test_equipment_is_one_run_between_dots(self):
        self.assertEqual(self.out["equipment"], [["inline", "none"], ["inline", DOT], ["inline", DOT]])

    def test_the_marks_are_in_open_sans(self):
        # D-0212: Open Sans has U+2013 and U+00B7, not U+25CF.
        css = (ROOT / "themes" / "modern.css").read_text(encoding="utf-8")
        self.assertNotIn("\\25CF", css.upper())
        for ch in "–·":
            with self.subTest(ch="U+{:04X}".format(ord(ch))):
                self.assertTrue(covers(ch))


if __name__ == "__main__":
    unittest.main()
