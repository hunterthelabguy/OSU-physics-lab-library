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
  lab3-option-c.html,       PH 211 Lab 3's page drawn in option C, the
  lab3-option-c2.html,      two-level C and option D, and PH 211 Lab 2's in
  lab3-option-d.html,       C and D (2026-12-03), from its own source and
  lab2-option-c.html, lab2-option-d.html
                            media, as its HTML download is; needs the lab's
                            media built first (tools/quarto_build.py)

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


def site_meta():
    url = render.LIBRARY_URL
    return ["-M", "homehref=" + url, "-M", "indexhref=" + url + "courses/",
            "-M", "methodhref=" + url + render.METHOD_PATH,
            "-M", "simshref=" + url + "sims/",
            "-M", "logo=" + url + render.SITE_LOGO_URL]


def lab_option(wrap, out, doc_id="ph211-uncertainty-handout"):
    """A lab's page in one option: the download's own Pandoc run (its
    pictures and figures), plus the contents column, the site header and
    options.css, the whole body wrapped in the option's class."""
    doc = render.converted_documents()[doc_id]
    downloads.pandoc(doc, render.body_after_front_matter(doc["path"]),
                     ["--lua-filter", p(FILTERS, "contents.lua"),
                      "--lua-filter", p(HERE, "guide.lua"),
                      "-M", "options-css=" + p(HERE, "options.css"),
                      "-M", "wrap-class=" + wrap,
                      "-M", "contents-js=" + p(ROOT, "site", "contents.js"),
                      "-t", "html5", "--standalone", "--embed-resources", "--mathml",
                      "--template", p(ROOT, "tools", "template.html"),
                      "-M", "title=" + doc["meta"]["title"],
                      "-M", "css=" + p(ROOT, "themes", downloads.THEME + ".css"),
                      "-M", "chromecss=" + p(ROOT, "site", "site.css")]
                     + site_meta() + ["-o", p(HERE, out)])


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
    lab_option("opt-c", "lab3-option-c.html")
    lab_option("opt-c2", "lab3-option-c2.html")
    lab_option("opt-d", "lab3-option-d.html")
    lab_option("opt-c", "lab2-option-c.html", "ph211-data-analysis-handout")
    lab_option("opt-d", "lab2-option-d.html", "ph211-data-analysis-handout")
    print("wrote the guide's .docx and .html, box-options.html and the "
          "lab option pages")
