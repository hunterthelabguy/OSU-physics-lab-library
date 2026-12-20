"""The light and dark switch (D-0226; site/theme.js, tools/brandheader.html).

The stylesheets' two copies of the dark look first, then the built pages,
worked in headless Chrome under a light and a dark device.
Run `python tools/quarto_build.py` first.
"""

import html
import json
import re
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
QSITE = ROOT / "build" / "quarto-site"
sys.path.insert(0, str(ROOT / "tools"))
import downloads       # noqa: E402
from test_brand import contrast  # noqa: E402
from test_link_colour import colours  # noqa: E402

SHEETS = [ROOT / "themes" / "modern.css", ROOT / "site" / "site.css"]
LAB = QSITE / "labs" / "ph212-pendulum-period-handout" / "modern" / "index.html"
HOME = QSITE / "index.html"
# Every page that carries the OSU header, and no other, has the switch.
HEADED = [p for p in sorted(QSITE.rglob("*.html")) if '<header class="osu-header">' in p.read_text(encoding="utf-8")]


def dark_lists(css):
    """(for a dark device, for a reader's choice): each one's tokens."""
    device = re.search(r'@media screen and \(prefers-color-scheme: dark\) \{\s*'
                       r':root:not\(\[data-theme="light"\]\) \{(.*?)\}', css, re.S)
    chosen = re.search(r'@media screen \{\s*:root\[data-theme="dark"\] \{(.*?)\}', css, re.S)
    return [dict(re.findall(r"(--[\w-]+):\s*([^;]+);", m.group(1))) for m in (device, chosen)]


class Sheets(unittest.TestCase):

    def test_both_ways_to_dark_set_the_same_colours(self):
        for sheet in SHEETS:
            with self.subTest(sheet=sheet.name):
                device, chosen = dark_lists(sheet.read_text(encoding="utf-8"))
                self.assertTrue(device)
                self.assertEqual(device, chosen)

    def test_a_tips_edge_shows_on_the_dark_page(self):
        dark = dark_lists(SHEETS[0].read_text(encoding="utf-8"))[0]
        pair = [re.match(r"#(\w{6})", dark[t]).group(1) for t in ("--tip-edge", "--paper")]
        self.assertGreaterEqual(contrast(*pair), 3)  # WCAG 1.4.11

    def test_dark_prints_light(self):
        # The themes' ink is black on paper, though dark was chosen.
        with tempfile.TemporaryDirectory() as tmp:
            src, pdf = Path(tmp) / "page.html", Path(tmp) / "page.pdf"
            src.write_text('<!doctype html><html data-theme="dark"><head><meta charset="utf-8">'
                           + "".join('<link rel="stylesheet" href="{}">'.format(s.as_uri()) for s in SHEETS)
                           + "</head><body><main><p>Words.</p></main></body></html>", encoding="utf-8")
            subprocess.run([downloads.CHROME, "--headless", "--disable-gpu", "--no-pdf-header-footer",
                            "--print-to-pdf=" + str(pdf), src.as_uri()], check=True, capture_output=True)
            self.assertEqual(colours(pdf.read_bytes()), {(0, 0, 0)})


# One frame, loaded again and again as a reader moves about: each step's
# look and button, read from the page.
STEPS = """<!doctype html><html><head><meta charset="utf-8"></head><body>
<iframe style="width:%(width)dpx;height:800px;border:0"></iframe>
<script>
const LAB = %(lab)s, HOME = %(home)s, TOKENS = %(tokens)s;
const frame = document.querySelector("iframe");
const go = url => new Promise(done => { frame.onload = done; frame.src = url; });
const look = () => {
  const doc = frame.contentDocument, win = frame.contentWindow;
  const b = doc.querySelector(".theme-switch"), r = b.getBoundingClientRect();
  const root = win.getComputedStyle(doc.documentElement);
  return {name: b.textContent.trim(), role: b.getAttribute("role"), on: b.getAttribute("aria-checked"),
    tab: b.tabIndex, width: r.width, height: r.height, right: r.right, window: win.innerWidth,
    scroll: doc.documentElement.scrollWidth,
    page: win.getComputedStyle(doc.body).backgroundColor,
    tokens: Object.fromEntries(TOKENS.map(t => [t, root.getPropertyValue(t).trim()]))};
};
const press = () => frame.contentDocument.querySelector(".theme-switch").click();
window.addEventListener("load", async () => {
  localStorage.removeItem("theme");
  const out = {};
  await go(LAB); out.first = look();
  press(); out.pressed = look();
  await go(LAB + "?again"); out.reloaded = look();
  await go(HOME); out.home = look();
  press(); out.back = look();
  out.kept = localStorage.getItem("theme");
  localStorage.removeItem("theme");
  document.body.setAttribute("data-out", JSON.stringify(out));
});
</script></body></html>"""


def steps(dark, width=1440):
    tokens = sorted({t for s in SHEETS for t in dark_lists(s.read_text(encoding="utf-8"))[0]})
    with tempfile.TemporaryDirectory() as tmp:
        page = Path(tmp) / "steps.html"
        page.write_text(STEPS % {"lab": json.dumps(LAB.as_uri()), "home": json.dumps(HOME.as_uri()),
                                 "tokens": json.dumps(tokens), "width": width}, encoding="utf-8")
        dom = subprocess.run([downloads.CHROME, "--headless", "--disable-gpu", "--allow-file-access-from-files",
                              "--virtual-time-budget=30000"] + (["--force-dark-mode"] if dark else [])
                             + ["--dump-dom", page.as_uri()], check=True, capture_output=True,
                             encoding="utf-8").stdout
    found = re.search(r'data-out="([^"]*)"', dom)
    if not found:
        raise AssertionError("the script wrote nothing; is the site built?")
    return json.loads(html.unescape(found.group(1)))


class Pages(unittest.TestCase):

    @classmethod
    def setUpClass(cls):
        cls.light, cls.dark = steps(False), steps(True)

    def test_follows_the_device_until_pressed(self):
        self.assertEqual((self.light["first"]["on"], self.dark["first"]["on"]), ("false", "true"))
        self.assertNotEqual(self.light["first"]["tokens"], self.dark["first"]["tokens"])

    def test_the_switch_turns_every_colour_both_ways(self):
        self.assertEqual(self.light["pressed"]["tokens"], self.dark["first"]["tokens"])
        self.assertEqual(self.dark["pressed"]["tokens"], self.light["first"]["tokens"])
        self.assertEqual(self.light["pressed"]["page"], self.dark["first"]["page"])
        self.assertEqual((self.light["pressed"]["on"], self.dark["pressed"]["on"]), ("true", "false"))

    def test_the_choice_lasts_to_a_reload_and_another_page(self):
        for found in (self.light, self.dark):
            want = found["pressed"]
            for step in ("reloaded", "home"):
                with self.subTest(step=step, want=want["on"]):
                    self.assertEqual(found[step]["on"], want["on"])
                    self.assertEqual(found[step]["tokens"]["--chrome-paper"], want["tokens"]["--chrome-paper"])
        self.assertEqual((self.light["back"]["on"], self.light["kept"]), ("false", "light"))
        self.assertEqual((self.dark["back"]["on"], self.dark["kept"]), ("true", "dark"))

    def test_name_role_and_target(self):
        # WCAG 4.1.2, 2.1.1 (a native button in the tab order), 2.5.8.
        phone = steps(False, width=375)
        for found in (self.light["first"], self.light["home"], phone["first"], phone["home"]):
            with self.subTest(window=found["window"]):
                self.assertEqual((found["name"], found["role"], found["tab"]), ("Dark mode", "switch", 0))
                self.assertGreaterEqual(min(found["width"], found["height"]), 24)
                self.assertLessEqual(found["right"], found["window"])
                self.assertLessEqual(found["scroll"], found["window"], "the page scrolls sideways")

    def test_the_script_sets_the_look_as_it_loads(self):
        # Not once the page is ready, which would flash the other look.
        with tempfile.TemporaryDirectory() as tmp:
            page = Path(tmp) / "page.html"
            page.write_text('<!doctype html><html><head><script>localStorage.setItem("theme", "dark")</script>'
                            '<script src="{}"></script><script>'
                            'document.documentElement.dataset.then = document.documentElement.dataset.theme;'
                            'localStorage.removeItem("theme")</script></head><body></body></html>'
                            .format((ROOT / "site" / "theme.js").as_uri()), encoding="utf-8")
            dom = subprocess.run([downloads.CHROME, "--headless", "--disable-gpu", "--dump-dom", page.as_uri()],
                                 check=True, capture_output=True, encoding="utf-8").stdout
        self.assertIn('data-then="dark"', dom)

    def test_every_headed_page_sets_the_look_before_it_draws(self):
        self.assertGreater(len(HEADED), 21)
        for path in HEADED:
            text = path.read_text(encoding="utf-8")
            with self.subTest(page=path.relative_to(QSITE).as_posix()):
                self.assertEqual(text.count('class="theme-switch"'), 1)
                self.assertRegex(re.search(r'<button[^>]*class="theme-switch"[^>]*>', text).group(0), r"\bhidden\b")
                tag = re.findall(r'<script src="((?:\.\./)*)site/theme\.js"></script>', text)
                self.assertEqual(len(tag), 1)
                self.assertLess(text.index("site/theme.js"), text.index("<link"), "before any stylesheet")
                self.assertTrue((path.parent / tag[0] / "site" / "theme.js").resolve().is_file())

    def test_no_download_or_sim_carries_it(self):
        others = [p for p in QSITE.rglob("*.html") if p not in HEADED]
        self.assertTrue(others)
        for path in others:
            with self.subTest(page=path.relative_to(QSITE).as_posix()):
                self.assertNotIn("theme-switch\"", path.read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main()
