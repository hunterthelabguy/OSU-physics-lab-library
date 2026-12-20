"""Lab downloads: Word, HTML and PDF (D-0052, D-0053, D-0227).

Run by tools/quarto_build.py after the site is built and dressed; never on
its own. Every file comes from the modern presentation, carries no draft
banner (D-0156) and names the Department of Physics in place of the
logo, and is written beside the presentations as labs/<id>/<id>.<ext>, so
a saved file is named after the lab. The Markdown source is not
published (D-0227). Word is Pandoc's, from the source, with the department in
its page footer, from
tools/reference.docx with the page size and question label (D-0057). HTML is
a plain Pandoc render of the source: the department line and
the modern theme, everything embedded and no site chrome, so it opens
from disk; its equations are MathML (D-0040). Pictures and drawn figures
come from the lab's media folder, which tools/quarto_build.py fills
(tools/media.py) and tools/filters/media.lua places (four-items call 4.3;
D-0117, D-0118). A `::: landscape` block is a landscape page in Word and
in print, as the original has it (tools/filters/landscape.lua; pass 4).
A missing tool is an error, never a skip (LEDGER 53).
"""

import os
import pathlib
import re
import shutil
import subprocess
import zipfile
from html import escape as html_escape

import media
import render

THEME = "modern"
CHROME = os.environ.get("CHROME", "google-chrome")
EXTENSIONS = ("docx", "html", "pdf")
# The owner's words in every download, in place of the logo (chat, 2026-10-01).
PHYSICS = "Department of Physics, Oregon State University"
REFERENCE_DOCX = os.path.join(render.ROOT, "tools", "reference.docx")
FILTER = os.path.join(render.ROOT, "tools", "filters", "questions.lua")
MEDIA_FILTER = os.path.join(render.ROOT, "tools", "filters", "media.lua")
LANDSCAPE_FILTER = os.path.join(render.ROOT, "tools", "filters", "landscape.lua")
EQUIPMENT_FILTER = os.path.join(render.ROOT, "tools", "filters", "equipment.lua")
LABELS_FILTER = os.path.join(render.ROOT, "tools", "filters", "labels.lua")
REPORT_FILTER = os.path.join(render.ROOT, "tools", "filters", "report.lua")
# The labs whose Word file is also the group's lab report (D-0225): one, until
# the owner has checked it (D-0234 retired the TAs' try).
REPORTS = ("ph212-pendulum-period-handout",)
# The section-break markers tools/filters/landscape.lua writes in Word.
SECTION_MARKER = re.compile(r"<w:sectPr><!--section:(portrait|landscape)--></w:sectPr>")


def lab_dir(doc):
    """The generated labs/<id>/ folder, whose <id>-media/ holds the built
    media; a test's made-up lab names its own ("lab_dir")."""
    return doc.get("lab_dir") or os.path.join(render.ROOT, "labs", doc["meta"]["id"])


def media_dir(doc):
    return os.path.join(lab_dir(doc), media.folder_name(doc["meta"]["id"]))


def is_relative(url):
    """True for a path inside the site; false for a scheme, //host, or #."""
    return not re.match(r"(?:[a-z][a-z0-9+.-]*:|#|//)", url, re.I)


def pandoc(doc, text, args):
    """Pandoc on the source text, modern question labels, the tip and step
    labels, pictures and figures from the lab's media folder; a warning
    fails."""
    proc = subprocess.run(
        [render.PANDOC, "-f", render.FROM, "--lua-filter", MEDIA_FILTER, "--lua-filter", FILTER,
         "--lua-filter", LABELS_FILTER, "--lua-filter", LANDSCAPE_FILTER,
         "--lua-filter", EQUIPMENT_FILTER,
         "-M", "theme=" + THEME, "--resource-path", lab_dir(doc),
         "-M", "library-url=" + render.LIBRARY_URL,
         "-M", "media-dir=" + media_dir(doc).replace(os.sep, "/")] + args,
        input=text, capture_output=True, text=True, encoding="utf-8")
    if proc.returncode != 0 or "[WARNING]" in proc.stderr:
        raise SystemExit("Pandoc failed on {}:\n{}".format(doc["path"], proc.stderr))


def box_colours(report=False):
    """The Word boxes' rules and fills, from the light :root block of
    themes/modern.css, as Pandoc metadata for tools/filters/questions.lua: a
    question's --accent and --tint (D-0057, D-0082), a checkpoint's
    --checkpoint-rule and --checkpoint-fill (D-0115); and, for a lab report,
    the edges of its other cards (D-0225)."""
    with open(os.path.join(render.ROOT, "themes", THEME + ".css"), encoding="utf-8") as fh:
        root = re.search(r":root\s*\{(.*?)\}", fh.read(), re.S).group(1)
    tokens = dict(re.findall(r"(--[\w-]+):\s*#([0-9a-fA-F]{6})\b", root))
    meta = {"box-rule": "--accent", "box-fill": "--tint",
            "checkpoint-rule": "--checkpoint-rule", "checkpoint-fill": "--checkpoint-fill"}
    if report:
        meta.update({"box-edge": "--box-edge", "tip": "--tip", "steps": "--steps"})
    args = []
    for key, token in meta.items():
        args += ["-M", key + "=" + tokens[token].upper()]
    return args


def word(doc, dest):
    """The source alone in the body; tools/reference.docx supplies the
    department line and page count as the page footer, the page, and the question label's style (D-0057); the
    filter draws each question as a one-cell table (D-0082), or, for a lab in
    REPORTS, the whole file as the group's lab report (D-0225)."""
    report = doc["meta"]["id"] in REPORTS
    pandoc(doc, render.body_after_front_matter(doc["path"]),
           ["-t", "docx", "--reference-doc", REFERENCE_DOCX, "-M", "lang=en"]
           + (["--lua-filter", REPORT_FILTER, "-M", "report=true"] if report else [])
           + box_colours(report) + ["-o", dest])
    if report:
        report_parts(dest)
    crop_pictures(dest, media.lab_media(doc)["crops"])
    landscape_sections(dest)


WORD_XML = "http://schemas.openxmlformats.org/wordprocessingml/2006/main"
WORD_2013 = "http://schemas.microsoft.com/office/word/2012/wordml"
# The prompts' gray, 7:1 on white (WCAG 1.4.3).
PROMPT_STYLE = ('<w:style w:type="character" w:styleId="PlaceholderText"><w:name w:val="Placeholder Text"/>'
                '<w:basedOn w:val="DefaultParagraphFont"/><w:uiPriority w:val="99"/>'
                '<w:rPr><w:color w:val="595959"/></w:rPr></w:style>')
PROMPT = re.compile(r'<w:docPart w:val="(\w+)"/></w:placeholder>.*?(<w:r>.*?</w:r>)', re.S)


def report_parts(path):
    """Finish a lab report's Word file (tools/filters/report.lua). Word
    clears a prompt on typing when the file also stores its words, in a
    glossary part, as Word's own files do. And the line before an answer
    space stays on its page."""
    with zipfile.ZipFile(path) as z:
        infos = z.infolist()
        parts = {i.filename: z.read(i.filename) for i in infos}

    def put(name, old, new):
        text = parts[name].decode("utf-8")
        if text.count(old) != 1:
            raise SystemExit("{}: expected one {} in {}".format(path, old, name))
        parts[name] = text.replace(old, new).encode("utf-8")

    doc = keep_with_answers(parts["word/document.xml"].decode("utf-8"))
    parts["word/document.xml"] = doc.encode("utf-8")
    root = re.search(r"<w:document\b[^>]*>", doc).group(0)
    put("word/document.xml", root, root[:-1] + ' xmlns:w15="{}" xmlns:mc="http://schemas.openxmlformats.org/'
        'markup-compatibility/2006" mc:Ignorable="w15">'.format(WORD_2013))
    put("word/styles.xml", "</w:styles>", PROMPT_STYLE + "</w:styles>")
    office = "http://schemas.openxmlformats.org/officeDocument/2006/relationships/"
    put("word/_rels/document.xml.rels", "</Relationships>", '<Relationship Id="rIdGlossary" Type="' + office
        + 'glossaryDocument" Target="glossary/document.xml"/></Relationships>')
    kind = "application/vnd.openxmlformats-officedocument.wordprocessingml."
    put("[Content_Types].xml", "</Types>",
        '<Override PartName="/word/glossary/document.xml" ContentType="{0}document.glossary+xml"/>'
        '<Override PartName="/word/glossary/styles.xml" ContentType="{0}styles+xml"/></Types>'.format(kind))
    stored = "".join(
        '<w:docPart><w:docPartPr><w:name w:val="{}"/><w:category><w:name w:val="General"/>'
        '<w:gallery w:val="placeholder"/></w:category><w:types><w:type w:val="bbPlcHdr"/></w:types>'
        '<w:behaviors><w:behavior w:val="content"/></w:behaviors></w:docPartPr>'
        '<w:docPartBody><w:p>{}</w:p></w:docPartBody></w:docPart>'.format(name, words)
        for name, words in sorted(set(PROMPT.findall(doc))))
    head = '<?xml version="1.0" encoding="UTF-8" standalone="yes"?>\n'
    glossary = {
        "document.xml": head + '<w:glossaryDocument xmlns:w="{}"><w:docParts>{}</w:docParts></w:glossaryDocument>'
                        .format(WORD_XML, stored),
        "_rels/document.xml.rels": head + '<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/'
                                   'relationships"><Relationship Id="rId1" Type="' + office
                                   + 'styles" Target="styles.xml"/></Relationships>',
        "styles.xml": parts["word/styles.xml"].decode("utf-8")}
    with zipfile.ZipFile(path, "w") as z:
        for i in infos:
            z.writestr(i, parts[i.filename])
        for name, text in glossary.items():
            entry = zipfile.ZipInfo("word/glossary/" + name, infos[0].date_time)
            entry.compress_type = zipfile.ZIP_DEFLATED
            z.writestr(entry, text.encode("utf-8"))


def keep_with_answers(doc):
    """`doc`, a Word file's XML, with the paragraph before each answer space
    kept on the space's page. Word ignores this in a card longer than a page."""
    for m in reversed(list(re.finditer(r'<w:sdt><w:sdtPr><w:alias w:val="Answer to ', doc))):
        start = doc.rindex("<w:p>", 0, m.start()) + len("<w:p>")
        found = re.compile(r"\s*<w:pPr>(?:\s*<w:pStyle\b[^>]*/>)?").match(doc, start)
        at, keep = (found.end(), "<w:keepNext/>") if found else (start, "<w:pPr><w:keepNext/></w:pPr>")
        if not doc.startswith("<w:keepNext", at):
            doc = doc[:at] + keep + doc[at:]
    return doc


def landscape_sections(path):
    """Fill tools/filters/landscape.lua's section-break markers from the
    document's own last section (page, margins and footer): a portrait
    marker as it is, a landscape one with its page turned. A section with
    no footer reference would print none, so each carries the references
    itself."""
    with zipfile.ZipFile(path) as z:
        infos = z.infolist()
        parts = {i.filename: z.read(i.filename) for i in infos}
    doc = parts["word/document.xml"].decode("utf-8")
    if not SECTION_MARKER.search(doc):
        return
    own = [s for s in re.findall(r"<w:sectPr\b.*?</w:sectPr>", doc, re.S) if "<!--section:" not in s][-1]
    size = re.search(r'<w:pgSz\b[^>]*?w:h="(\d+)"[^>]*?w:w="(\d+)"[^>]*/>', own)
    if not size:
        raise SystemExit("{}: no page size in the section to copy".format(path))
    turned = own.replace(size.group(0), '<w:pgSz w:w="{}" w:h="{}" w:orient="landscape" />'.format(
        size.group(1), size.group(2)))
    doc = SECTION_MARKER.sub(lambda m: own if m.group(1) == "portrait" else turned, doc)
    parts["word/document.xml"] = doc.encode("utf-8")
    with zipfile.ZipFile(path, "w") as z:
        for i in infos:
            z.writestr(i, parts[i.filename])


def crop_pictures(path, crops):
    """Word's crop (srcRect) on each cropped picture, in document order;
    Pandoc's Word writer has no crop of its own (D-0118)."""
    if not any(crops):
        return
    with zipfile.ZipFile(path) as z:
        infos = z.infolist()
        parts = {i.filename: z.read(i.filename) for i in infos}
    doc = parts["word/document.xml"].decode("utf-8")
    fills = list(re.finditer(r"(<pic:blipFill>\s*<a:blip\b[^>]*?(?:/>|>.*?</a:blip>))", doc, re.S))
    if len(fills) != len(crops):
        raise SystemExit("{}: {} pictures in Word, {} in the source".format(path, len(fills), len(crops)))
    for m, crop in reversed(list(zip(fills, crops))):
        if crop:
            l, t, r, b = crop.split()
            rect = '<a:srcRect l="{}" t="{}" r="{}" b="{}"/>'.format(l, t, r, b)
            doc = doc[:m.end()] + rect + doc[m.end():]
    parts["word/document.xml"] = doc.encode("utf-8")
    with zipfile.ZipFile(path, "w") as z:
        for i in infos:
            z.writestr(i, parts[i.filename])


def html(doc, dest):
    """The old template with no site variables set: no header, nav or
    footer chrome, so nothing in it links into the site."""
    css = lambda *p: os.path.join(render.ROOT, *p).replace(os.sep, "/")
    pandoc(doc, PHYSICS + "\n\n" + render.body_after_front_matter(doc["path"]),
           ["-t", "html5", "--standalone", "--embed-resources", "--mathml",
            "--template", os.path.join(render.ROOT, "tools", "template.html"),
            "-M", "title=" + doc["meta"]["title"],
            "-M", "css=" + css("themes", THEME + ".css"),
            "-M", "chromecss=" + css("site", "site.css"),
            "-o", dest])
    with open(dest, encoding="utf-8") as fh:
        text = fh.read()
    cleaned = grouped_functions(without_empty_image_role(text))
    if cleaned != text:
        text = cleaned
        with open(dest, "w", encoding="utf-8", newline="\n") as fh:
            fh.write(text)
    left = [u for u in re.findall(r'\b(?:src|href)="([^"]*)"', text) if is_relative(u)]
    if left:
        raise SystemExit("{} links into the site, which a download cannot: {}".format(dest, left[:5]))


def without_empty_image_role(text):
    """Pandoc's --embed-resources gives every picture role="img" and an
    aria-label of its alt text. Where Word's alt text is empty (D-0132
    call 6) that names the picture with nothing, and role="img" undoes the
    empty alt that marks it decorative (WCAG 1.1.1). Such a picture keeps
    only alt="", as the modern page writes it."""
    def one(m):
        tag = m.group(0)
        if not re.search(r'\saria-label(?:="")?[\s>]', tag):
            return tag
        tag = re.sub(r'\srole="img"', "", tag)
        tag = re.sub(r'\saria-label(?:="")?(?=[\s>])', "", tag)
        return re.sub(r'\salt(?=[\s>])', ' alt=""', tag)
    return re.sub(r"<img\b[^>]*>", one, text)



# D-0181: Pandoc writes a function's name and U+2061 as an mrow of their own;
# before a bracket MathCAT then reads "cosine of times (...)".
APPLY = "(?:\u2061|&#8289;|&#x2061;)"
FUNCTION_GROUP = re.compile(r'<mrow>(<mi[^>]*>[^<]+</mi><mo>' + APPLY + r'</mo>)</mrow>'
                            r'(?=(?:<mrow>)?<mo[^>]*>\(</mo>)')
MATH_TOKEN = re.compile(r'<mo\b[^>]*>([()])</mo>|<(/?)\w+\b[^>]*>')


def argument_end(text, start):
    """End of the brackets that open at start: just past the ")" that closes
    the first "(" among the same row's children."""
    depth = parens = 0
    for m in MATH_TOKEN.finditer(text, start):
        if m.group(1):
            if depth == 0:
                parens += 1 if m.group(1) == "(" else -1
                if parens == 0:
                    return m.end()
        elif m.group(2):
            depth -= 1
            if depth < 0:
                break
        else:
            depth += 1
    raise SystemExit("D-0181: a function's bracket does not close in its own row: "
                     + text[start:start + 120])


def grouped_functions(text):
    """D-0181: a function's name, U+2061 and its bracketed argument in one
    mrow, the grouping MathCAT reads as "cosine of (...)"."""
    out, pos = [], 0
    for m in FUNCTION_GROUP.finditer(text):
        if m.start() < pos:
            continue  # inside an argument already rewritten
        start = m.end()
        fenced = text.startswith("<mrow>", start)
        first = start + len("<mrow>") if fenced else start
        end = argument_end(text, first)
        if fenced:
            if not text.startswith("</mrow>", end):
                raise SystemExit("D-0181: a function's bracketed group holds more"
                                 " than its brackets: " + text[start:end + 40])
            arg, end = text[first:end], end + len("</mrow>")
        else:
            arg = text[start:end]
        out += [text[pos:m.start()], "<mrow>", m.group(1),
                "<mrow>", grouped_functions(arg), "</mrow>", "</mrow>"]
        pos = end
    return "".join(out) + text[pos:]


def pdf(page_path, dest):
    """Headless Chrome prints the built modern page with the site's print
    rules, which hide the header, nav and footer and supply the running
    header, the department line and page numbers (site/site.css, @page).
    --no-pdf-header-footer turns off Chrome's own."""
    if shutil.which(CHROME) is None and not os.path.isfile(CHROME):
        raise SystemExit("Chrome not found; set CHROME to the browser (LEDGER 53)")
    proc = subprocess.run(
        [CHROME, "--headless", "--disable-gpu", "--no-pdf-header-footer",
         "--print-to-pdf=" + os.path.abspath(dest),
         pathlib.Path(os.path.abspath(page_path)).as_uri()],
        capture_output=True, text=True)
    if proc.returncode != 0 or not os.path.isfile(dest) or os.path.getsize(dest) == 0:
        raise SystemExit("Chrome did not print {}:\n{}".format(page_path, proc.stderr[-2000:]))


def word_title(meta):
    """The document title a screen reader announces (WCAG 2.4.2): the
    handout's title and its course, since the courses share lab titles. A
    course-wide document, and a title that names its course, stand alone."""
    course = re.sub(r"^PH", "PH ", meta["course"])
    if meta["course"] == render.COURSE_WIDE or course in meta["title"]:
        return meta["title"]
    return meta["title"] + " \u2013 " + course


def set_word_title(path, title):
    """The title in the file's properties only: as Pandoc metadata it would
    also print a title line above the handout's own."""
    with zipfile.ZipFile(path) as z:
        infos = z.infolist()
        parts = {i.filename: z.read(i.filename) for i in infos}
    core = parts["docProps/core.xml"].decode("utf-8")
    empty = "<dc:title></dc:title>"
    if core.count(empty) != 1:
        raise SystemExit("{}: expected one empty title in docProps/core.xml".format(path))
    core = core.replace(empty, "<dc:title>{}</dc:title>".format(html_escape(title, quote=False)))
    parts["docProps/core.xml"] = core.encode("utf-8")
    with zipfile.ZipFile(path, "w") as z:
        for i in infos:
            z.writestr(i, parts[i.filename])


def build(out, docs):
    """Write every lab's downloads into out/labs/<id>/."""
    for doc_id, doc in docs.items():
        folder = os.path.join(out, "labs", doc_id)
        word(doc, os.path.join(folder, doc_id + ".docx"))
        set_word_title(os.path.join(folder, doc_id + ".docx"), word_title(doc["meta"]))
        html(doc, os.path.join(folder, doc_id + ".html"))
        pdf(os.path.join(folder, "index.html"), os.path.join(folder, doc_id + ".pdf"))
