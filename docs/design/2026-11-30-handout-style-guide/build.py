"""Build the handout style guide's review copies (showcase 2026-11-30).

Usage: python docs/design/2026-11-30-handout-style-guide/build.py

Writes, beside this file:
  handout-style-guide.docx  for review in Word: the handouts' own reference
                            document and question boxes, and a contents list
                            (Word asks to update it on opening; its
                            Navigation Pane shows the same headings)
  handout-style-guide.html  one self-contained page: the handout theme, the
                            OSU header, and the sticky contents column
  box-options.html          the color coding and box options (2026-12-03),
                            built the same way with options.css on top

Neither is published: nothing in _quarto.yml or tools/quarto_build.py names
this folder. Needs PANDOC (Quarto's bundled Pandoc), as the build does.
"""

import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(HERE)))
sys.path.insert(0, os.path.join(ROOT, "tools"))

import render      # noqa: E402
import downloads   # noqa: E402

SOURCE = os.path.join(HERE, "handout-style-guide.md")
FILTERS = os.path.join(ROOT, "tools", "filters")


def p(*parts):
    return os.path.join(*parts).replace(os.sep, "/")


def pandoc(args, source=SOURCE):
    render.run([render.PANDOC, "-f", render.FROM, source,
                "-M", "theme=" + downloads.THEME] + args,
               capture_output=True, text=True, encoding="utf-8")


def docx():
    pandoc(["--lua-filter", p(HERE, "guide.lua"),
            "--lua-filter", p(FILTERS, "questions.lua")]
           + downloads.box_colours()
           + ["--reference-doc", downloads.REFERENCE_DOCX,
              "-o", p(HERE, "handout-style-guide.docx")])


def html(source=SOURCE, out="handout-style-guide.html", extra=()):
    url = render.LIBRARY_URL
    site = ["-M", "homehref=" + url, "-M", "indexhref=" + url + "courses/",
            "-M", "methodhref=" + url + render.METHOD_PATH,
            "-M", "simshref=" + url + "sims/",
            "-M", "logo=" + url + render.SITE_LOGO_URL]
    pandoc(["--lua-filter", p(FILTERS, "questions.lua"),
            "--lua-filter", p(FILTERS, "contents.lua"),
            "--lua-filter", p(HERE, "guide.lua"),
            "-M", "guide-css=" + p(HERE, "guide.css")] + list(extra) + [
            "-M", "contents-js=" + p(ROOT, "site", "contents.js"),
            "-t", "html5", "--standalone", "--embed-resources", "--mathml",
            "--template", p(ROOT, "tools", "template.html"),
            "-M", "css=" + p(ROOT, "themes", downloads.THEME + ".css"),
            "-M", "chromecss=" + p(ROOT, "site", "site.css")]
           + site
           + ["-o", p(HERE, out)], source)


if __name__ == "__main__":
    docx()
    html()
    html(p(HERE, "box-options.md"), "box-options.html",
         ["-M", "options-css=" + p(HERE, "options.css")])
    print("wrote handout-style-guide.docx, handout-style-guide.html and box-options.html")
