"""The page contents column (D-0210; tools/filters/contents.lua,
site/contents.js; D-0141 item 3).

Made-up Markdown first (the filter alone, as D-0119 call 4 asks of a tool),
then the built site: every handout and the lab handbook carry the list,
[20] pages, and no other page does; the script is published.
"""

import os
import re
import subprocess
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
QSITE = ROOT / "build" / "quarto-site"
FILTER = ROOT / "tools" / "filters" / "contents.lua"
sys.path.insert(0, str(ROOT / "tools"))
import render          # noqa: E402
import quarto_build    # noqa: E402


OPEN = re.compile(r'<div class="contents-layout">\n<nav class="page-contents"[^>]*>.*?</nav>\n'
                  r'<div class="contents-body">\n?', re.S)
# Quarto leaves blank lines before the wrapper's close that the page
# without it does not have; they go with it.
CLOSE = re.compile(r"\s*</div>\n</div>\s*$")


def without_contents(main):
    """A page's <main> body with the contents list and its two wrapper divs
    taken out, for the tests that compare it with a plain render. Strict: a
    page with the list must hold exactly one, and the wrapper must close at
    the very end; a page without one comes back unchanged."""
    found = OPEN.findall(main)
    if not found:
        if "page-contents" in main:
            raise AssertionError("a contents list not in the shape contents.lua writes")
        return main
    if len(found) != 1 or not CLOSE.search(main):
        raise AssertionError("expected one contents list, its wrapper closing at the end")
    return CLOSE.sub("\n", OPEN.sub("", main, count=1), count=1)


def run(markdown, to="html5"):
    return subprocess.run(
        [render.PANDOC, "-f", render.FROM, "-t", to, "--lua-filter", str(FILTER)],
        input=markdown, capture_output=True, text=True, encoding="utf-8", check=True).stdout


SAMPLE = """# Lab 9 – Made Up

### PH299 – A course line

Opening paragraph.

## Part 1: First {#p1}

### A detail {#d1}

## Part 2: Second & last {#p2}

## Not listed {.unlisted}
"""


class Filter(unittest.TestCase):

    def test_title_and_course_line_stay_first(self):
        out = run(SAMPLE)
        self.assertLess(out.index("<h1"), out.index('class="contents-layout"'))
        self.assertLess(out.index("PH299"), out.index('class="contents-layout"'))
        # The course line is the page's head, not a contents entry.
        nav = re.search(r'<nav class="page-contents".*?</nav>', out, re.S).group(0)
        self.assertNotIn("PH299", nav)

    def test_entries_nest_and_escape(self):
        nav = re.search(r'<nav class="page-contents".*?</nav>', run(SAMPLE), re.S).group(0)
        self.assertEqual(re.findall(r'href="#([^"]+)"', nav), ["p1", "d1", "p2"])
        self.assertIn("Second &amp; last", nav)
        self.assertRegex(nav, r'<li><a href="#p1">Part 1: First</a>\s*<ol>\s*<li><a href="#d1">')
        self.assertIn('aria-label="On this page"', nav)

    def test_body_is_wrapped_once(self):
        out = run(SAMPLE)
        self.assertEqual(out.count('class="contents-body"'), 1)
        self.assertLess(out.index('class="contents-body"'), out.index("Opening paragraph"))

    def test_landscape_headings_are_listed_box_headings_are_not(self):
        out = run("# T\n\n### PH299 – A course line\n\n## One {#one}\n\n::: landscape\n## Rubric {#rubric}\n\n"
                  "::: box\n### Inside a box {#boxed}\n:::\n:::\n\n## Two {#two}\n")
        nav = re.search(r'<nav class="page-contents".*?</nav>', out, re.S).group(0)
        self.assertEqual(re.findall(r'href="#([^"]+)"', nav), ["one", "rubric", "two"])

    def test_no_headings_no_list(self):
        self.assertNotIn("page-contents", run("# Title\n\nJust a paragraph.\n"))

    def test_word_is_untouched(self):
        self.assertNotIn("page-contents", run(SAMPLE, to="markdown"))


class Built(unittest.TestCase):

    def setUp(self):
        if not QSITE.is_dir():
            self.fail("build/quarto-site is missing; run tools/quarto_build.py first")

    def test_handouts_and_handbook_only(self):
        """D-0210: exactly the [20] handout and handbook pages, and no other
        built page, carry the list and the script."""
        carrying = []
        for page in sorted(QSITE.rglob("*.html")):
            text = page.read_text(encoding="utf-8")
            rel = page.relative_to(QSITE).as_posix()
            if '<nav class="page-contents"' in text:
                carrying.append(rel)
                with self.subTest(page=rel):
                    self.assertEqual(text.count('<nav class="page-contents"'), 1)
                    self.assertIn("site/contents.js", text)
        want = sorted("labs/{}/modern/index.html".format(d)
                      for d in render.converted_documents() if quarto_build.carries_contents(d))
        self.assertEqual(carrying, want)
        self.assertEqual(len(want), 20)
        self.assertIn("labs/ph21x-lab-handbook/modern/index.html", want)

    def test_lab6_own_list_is_kept_for_downloads_only(self):
        """D-0210: PH 213 Lab 6's in-body contents list is wrapped, hidden on
        the site page on screen, and not an entry of the column."""
        text = (QSITE / "labs" / "ph213-capstone-handout" / "modern" / "index.html").read_text(encoding="utf-8")
        self.assertEqual(text.count('class="downloads-only"'), 1)
        nav = re.search(r'<nav class="page-contents".*?</nav>', text, re.S).group(0)
        self.assertNotIn("Ctrl-click", nav)
        self.assertIn("#rubric", nav)
        css = (ROOT / "site" / "site.css").read_text(encoding="utf-8")
        self.assertIn("@media screen { #quarto-content .downloads-only { display: none; } }", css)

    def test_script_is_published(self):
        self.assertTrue((QSITE / "site" / "contents.js").is_file())

    def test_downloads_carry_no_list(self):
        for doc_id in (d for d in render.converted_documents() if quarto_build.carries_contents(d)):
            page = QSITE / "labs" / doc_id / (doc_id + ".html")
            with self.subTest(doc=doc_id):
                self.assertNotIn('<nav class="page-contents"', page.read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main()
