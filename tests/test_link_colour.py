"""Links in a lab page's text take the site's link colour (D-0224).

Every built lab page and its HTML download, loaded by headless Chrome in
the light and the dark scheme; then a made-up page printed, since the
print rule in site/site.css must keep winning on paper.
Run `python tools/quarto_build.py` first.
"""

import re
import subprocess
import sys
import tempfile
import unittest
import zlib
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "tools"))
import downloads       # noqa: E402
from test_brand import AA_NORMAL, contrast  # noqa: E402
from test_option_d import QSITE, SEAFOAM, SOURCES, STAR, measure  # noqa: E402

FILES = {}
for _id in sorted(SOURCES):
    FILES[_id + " page"] = QSITE / "labs" / _id / "modern" / "index.html"
    FILES[_id + " download"] = QSITE / "labs" / _id / (_id + ".html")

LINKS = r"""(doc, win) => {
  const cs = el => win.getComputedStyle(el);
  const behind = el => {
    for (; el; el = el.parentElement) {
      const fill = cs(el).backgroundColor;
      if (fill !== "rgba(0, 0, 0, 0)") return fill;
    }
    return "none";
  };
  return [...doc.querySelectorAll("main a[href]")].map(a => ({
    text: a.textContent.trim().slice(0, 40), colour: cs(a).color, fill: behind(a),
    line: cs(a).textDecorationLine, contents: !!a.closest(".page-contents")}));
}"""


def hexed(rgb):
    return "{:02x}{:02x}{:02x}".format(*map(int, re.findall(r"\d+", rgb)))


class Screen(unittest.TestCase):
    """Each link's computed colour, against what is behind it."""

    def check(self, dark, colour):
        found = measure(dark, script=LINKS, files=FILES)
        self.assertEqual(sorted(found), sorted(FILES))
        for kind in ("page", "download"):
            with self.subTest(kind=kind):  # never a pass on no links
                self.assertTrue(any(not link["contents"] for name, links in found.items()
                                    if name.endswith(kind) for link in links))
        for name, links in found.items():
            for link in links:
                with self.subTest(file=name, link=link["text"]):
                    self.assertEqual(link["colour"], colour)
                    self.assertGreaterEqual(contrast(hexed(link["colour"]), hexed(link["fill"])), AA_NORMAL)
                    if not link["contents"]:
                        self.assertEqual(link["line"], "underline")

    def test_light_is_star_canvas(self):
        self.check(False, STAR)

    def test_dark_is_seafoam(self):
        self.check(True, SEAFOAM)


class Print(unittest.TestCase):
    """On paper a link is black, whichever stylesheet comes last: the lab
    page loads the theme last, the HTML download site.css."""

    def test_a_printed_link_is_black(self):
        sheets = [(ROOT / "site" / "site.css").as_uri(), (ROOT / "themes" / "modern.css").as_uri()]
        for order in (sheets, sheets[::-1]):
            with self.subTest(last=order[-1]), tempfile.TemporaryDirectory() as tmp:
                src, pdf = Path(tmp) / "page.html", Path(tmp) / "page.pdf"
                src.write_text('<!doctype html><html><head><meta charset="utf-8">'
                               + "".join('<link rel="stylesheet" href="{}">'.format(c) for c in order)
                               + '</head><body><main><p><a href="https://example.com">A link</a></p>'
                               "</main></body></html>", encoding="utf-8")
                subprocess.run([downloads.CHROME, "--headless", "--disable-gpu", "--no-pdf-header-footer",
                                "--print-to-pdf=" + str(pdf), src.as_uri()], check=True, capture_output=True)
                self.assertEqual(colours(pdf.read_bytes()), {(0, 0, 0)})


def colours(pdf):
    """The RGB fills and strokes a PDF's drawing sets, less white paper."""
    found = set()
    for stream in re.findall(rb"stream\r?\n(.*?)\r?\nendstream", pdf, re.S):
        try:
            drawn = zlib.decompress(stream)
        except zlib.error:
            continue  # not a compressed stream
        for rgb in re.findall(rb"(?<![\d.])([\d.]+) ([\d.]+) ([\d.]+) (?:rg|RG)\b", drawn):
            found.add(tuple(round(float(v) * 255) for v in rgb))
    return found - {(255, 255, 255)}


if __name__ == "__main__":
    unittest.main()
