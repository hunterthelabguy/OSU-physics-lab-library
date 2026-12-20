"""Every Word download holds nothing but text, pictures, hyperlinks and page
fields, and opens in Word as a current document (D-0229 (7), D-0234).

Safe: no macros, no embedded or linked objects, no external template, no
link but to a web page, no field but the footer's PAGE and NUMPAGES. The
lab reports in downloads.REPORTS may also hold their content controls and
the glossary part that stores the prompts' words (tools/filters/report.lua,
downloads.report_parts). Each rule is an allowlist: a part, relationship,
content type or field the list does not name fails, and every allowance is
one a real file uses. The made-up files at the end break each rule, to show
it fails.

A missing build is an error, never a skip (LEDGER 53). Reads
build/quarto-site/; run tools/quarto_build.py first.
"""

import io
import re
import sys
import unittest
import zipfile
from pathlib import Path
from xml.etree import ElementTree

ROOT = Path(__file__).resolve().parent.parent
QSITE = ROOT / "build" / "quarto-site"
sys.path.insert(0, str(ROOT / "tools"))
import downloads  # noqa: E402

# 19 handouts, the Lab Handbook and the course-wide document (D-0160).
WORD_FILES = 21

W = "{http://schemas.openxmlformats.org/wordprocessingml/2006/main}"
OFFICE = "http://schemas.openxmlformats.org/officeDocument/2006/relationships/"
PACKAGE = "http://schemas.openxmlformats.org/package/2006/relationships/metadata/"
ML = "application/vnd.openxmlformats-officedocument.wordprocessingml."

PARTS = re.compile(
    r"\[Content_Types\]\.xml|_rels/\.rels|docProps/(core|app|custom)\.xml"
    r"|word/(document|styles|settings|webSettings|fontTable|numbering|footnotes|comments)\.xml"
    r"|word/(footer\d+|theme/theme\d+)\.xml|word/_rels/(document|footnotes)\.xml\.rels"
    r"|word/media/[\w.-]+\.(png|jpe?g)")
REPORT_PARTS = re.compile(r"word/glossary/(document|styles)\.xml|word/glossary/_rels/document\.xml\.rels")

RELATIONSHIPS = {OFFICE + kind for kind in (
    "officeDocument", "extended-properties", "custom-properties", "styles", "settings", "webSettings",
    "fontTable", "numbering", "footnotes", "comments", "footer", "theme", "image", "hyperlink")}
RELATIONSHIPS.add(PACKAGE + "core-properties")
REPORT_RELATIONSHIPS = {OFFICE + "glossaryDocument"}

CONTENT_TYPES = {
    "application/vnd.openxmlformats-package.relationships+xml",
    "application/vnd.openxmlformats-package.core-properties+xml",
    "application/vnd.openxmlformats-officedocument.extended-properties+xml",
    "application/vnd.openxmlformats-officedocument.custom-properties+xml",
    "application/vnd.openxmlformats-officedocument.theme+xml",
    "image/png", "image/jpeg"} | {ML + kind + "+xml" for kind in (
        "document.main", "styles", "settings", "webSettings", "fontTable", "numbering", "footnotes",
        "comments", "footer")}
REPORT_CONTENT_TYPES = {ML + "document.glossary+xml"}

# A hyperlink may lead only to a web page (a file:// or UNC link would send
# the student's Windows sign-in to that host).
SCHEMES = ("http://", "https://")
# Fields: the page footer's two (tools/make_reference_docx.py). A field split
# over several instrText runs is read run by run: every run's first word must
# be one of these, so a split can only add words after PAGE or NUMPAGES.
FIELDS = {"PAGE", "NUMPAGES"}
# Elements that carry code, objects, other files or form fields.
FORBIDDEN = ("object", "control", "altChunk", "subDoc", "ffData", "fldData", "attachedTemplate",
             "dataBinding", "docVars", "mailMerge", "embedRegular", "embedBold", "embedItalic", "embedBoldItalic")
REPORT_ELEMENTS = ("sdt",)


def problems(data, report=False, seen=None):
    """What in a Word file, given as bytes, is not text, a picture, a
    hyperlink or a page field (plus a report's content controls). `seen`,
    a dict of sets, collects the content types, relationships and fields
    the file uses."""
    found = []
    seen = seen if seen is not None else {}
    for key in ("types", "relationships", "fields"):
        seen.setdefault(key, set())
    z = zipfile.ZipFile(io.BytesIO(data))
    names = z.namelist()
    for name in names:
        if not (PARTS.fullmatch(name) or report and REPORT_PARTS.fullmatch(name)):
            found.append("part " + name)
    # Each part's own type: Pandoc also declares a default for font files
    # (.odttf) that no part uses.
    types = ElementTree.fromstring(z.read("[Content_Types].xml"))
    defaults = {t.get("Extension").lower(): t.get("ContentType") for t in types if t.get("Extension")}
    overrides = {t.get("PartName"): t.get("ContentType") for t in types if t.get("PartName")}
    for name in names:
        if name == "[Content_Types].xml":
            continue
        kind = overrides.get("/" + name, defaults.get(name.rsplit(".", 1)[-1].lower()))
        seen["types"].add(kind)
        if not (kind in CONTENT_TYPES or report and kind in REPORT_CONTENT_TYPES):
            found.append("content type {} of {}".format(kind, name))
    for name, kind in overrides.items():
        if name[1:] not in names:
            found.append("content type {} of missing {}".format(kind, name))
    for name in (n for n in names if n.endswith(".rels")):
        for rel in ElementTree.fromstring(z.read(name)):
            kind = rel.get("Type")
            seen["relationships"].add(kind)
            if not (kind in RELATIONSHIPS or report and kind in REPORT_RELATIONSHIPS):
                found.append("relationship {} in {}".format(kind, name))
            if rel.get("TargetMode") == "External" and not (
                    kind == OFFICE + "hyperlink" and rel.get("Target", "").lower().startswith(SCHEMES)):
                found.append("external {} {} in {}".format(kind.rsplit("/", 1)[-1], rel.get("Target"), name))
    allowed_elements = REPORT_ELEMENTS if report else ()
    for name in (n for n in names if n.endswith(".xml") and n.startswith("word/")):
        root = ElementTree.fromstring(z.read(name))
        for el in root.iter():
            local = el.tag[len(W):] if el.tag.startswith(W) else None
            if local in FORBIDDEN or local in REPORT_ELEMENTS and local not in allowed_elements:
                found.append("element w:{} in {}".format(local, name))
            instr = el.get(W + "instr") if local == "fldSimple" else el.text if local == "instrText" else None
            if instr is not None:
                seen["fields"].add((instr.split() or [""])[0])
            if instr is not None and (instr.split() or [""])[0] not in FIELDS:
                found.append("field {!r} in {}".format(instr.strip(), name))
            if el.tag.startswith("{urn:schemas-microsoft-com:office:office}OLEObject"):
                found.append("OLE object in " + name)
    return found


def compatibility_mode(data):
    settings = ElementTree.fromstring(zipfile.ZipFile(io.BytesIO(data)).read("word/settings.xml"))
    return [s.get(W + "val") for s in settings.iter(W + "compatSetting")
            if s.get(W + "name") == "compatibilityMode"]


def word_files():
    files = sorted(QSITE.glob("labs/*/*.docx"))
    if not files:
        raise RuntimeError("build/quarto-site is missing: run tools/quarto_build.py first")
    return files


class Built(unittest.TestCase):

    def test_twenty_one_word_files(self):
        self.assertEqual(len(word_files()), WORD_FILES)
        self.assertEqual(sorted(QSITE.rglob("*.docx")), word_files())

    def test_each_holds_only_text_pictures_hyperlinks_and_page_fields(self):
        for path in word_files():
            with self.subTest(file=path.name):
                self.assertEqual(problems(path.read_bytes(), path.stem in downloads.REPORTS), [])

    def test_each_opens_as_a_current_document(self):
        # 15: Word 2013 and later. Without it Word opened all 21 in
        # Compatibility Mode (12, Word 2007), checked by COM 2026-12-20.
        for path in word_files():
            with self.subTest(file=path.name):
                self.assertEqual(compatibility_mode(path.read_bytes()), ["15"])

    def test_every_allowance_is_used(self):
        # No allowance is there "just in case": each is something a real
        # file holds, so removing any one fails a real file.
        seen = {}
        for path in word_files():
            problems(path.read_bytes(), path.stem in downloads.REPORTS, seen)
        self.assertEqual(seen["types"], CONTENT_TYPES | REPORT_CONTENT_TYPES)
        self.assertEqual(seen["relationships"], RELATIONSHIPS | REPORT_RELATIONSHIPS)
        self.assertEqual(seen["fields"], FIELDS)
        pictures = {p.rsplit(".", 1)[-1] for f in word_files() for p in zipfile.ZipFile(f).namelist()
                    if p.startswith("word/media/")}
        self.assertEqual(pictures, {"png", "jpg"})

    def test_the_report_needs_its_allowance(self):
        # Without its allowance the pilot fails, so the allowance does a job.
        for lab in downloads.REPORTS:
            data = (QSITE / "labs" / lab / (lab + ".docx")).read_bytes()
            self.assertTrue(problems(data))
            self.assertTrue(any("glossary" in p for p in problems(data)))
            self.assertTrue(any("w:sdt" in p for p in problems(data)))


def changed(data, edits=(), add=()):
    """`data`, a Word file, with `edits` (part, old, new) applied once each
    and the parts in `add` (name, bytes) added."""
    src = zipfile.ZipFile(io.BytesIO(data))
    out = io.BytesIO()
    with zipfile.ZipFile(out, "w") as z:
        for info in src.infolist():
            part = src.read(info)
            for name, old, new in edits:
                if name == info.filename:
                    if part.count(old) != 1:
                        raise AssertionError("expected one {!r} in {}".format(old, name))
                    part = part.replace(old, new)
            z.writestr(info, part)
        for name, part in add:
            z.writestr(name, part)
    return out.getvalue()


class MadeUp(unittest.TestCase):
    """Break each rule once on a real download."""

    @classmethod
    def setUpClass(cls):
        cls.data = next(p for p in word_files() if p.stem not in downloads.REPORTS).read_bytes()
        if problems(cls.data):
            raise AssertionError("the unbroken file already fails: {}".format(problems(cls.data)))

    def fails(self, data, what):
        found = problems(data)
        self.assertTrue(any(what in p for p in found), found)

    def test_a_macro(self):
        rels = "word/_rels/document.xml.rels"
        self.fails(changed(self.data, [
            (rels, b"</Relationships>", b'<Relationship Id="rIdVba" Type="http://schemas.microsoft.com/'
             b'office/2006/relationships/vbaProject" Target="vbaProject.bin"/></Relationships>'),
            ("[Content_Types].xml", b"</Types>", b'<Override PartName="/word/vbaProject.bin" '
             b'ContentType="application/vnd.ms-office.vbaProject"/></Types>')],
            [("word/vbaProject.bin", b"\0")]), "part word/vbaProject.bin")
        self.fails(changed(self.data, [(rels, b"</Relationships>", b'<Relationship Id="rIdVba" Type="http://'
                                        b'schemas.microsoft.com/office/2006/relationships/vbaProject" '
                                        b'Target="vbaProject.bin"/></Relationships>')]),
                   "relationship http://schemas.microsoft.com/office/2006/relationships/vbaProject")
        self.fails(changed(self.data, [("[Content_Types].xml", b"</Types>", b'<Override PartName="/word/'
                                        b'vbaProject.bin" ContentType="application/vnd.ms-office.vbaProject"/>'
                                        b'</Types>')]), "content type application/vnd.ms-office.vbaProject")

    def test_a_macro_enabled_document(self):
        main = ML.encode() + b"document.main+xml"
        self.fails(changed(self.data, [("[Content_Types].xml", main,
                                        b"application/vnd.ms-word.document.macroEnabled.main+xml")]),
                   "macroEnabled")

    def test_an_embedded_object(self):
        self.fails(changed(self.data, [("word/document.xml", b"</w:body>",
                                        b'<w:p><w:r><w:object/></w:r></w:p></w:body>')],
                           [("word/embeddings/oleObject1.bin", b"\0")]), "w:object")
        self.fails(changed(self.data, add=[("word/embeddings/oleObject1.bin", b"\0")]), "embeddings")

    def test_an_external_template(self):
        self.fails(changed(self.data, [("word/settings.xml", b"<w:compat>",
                                        b'<w:attachedTemplate r:id="rIdT"/><w:compat>')],
                           [("word/_rels/settings.xml.rels",
                             b'<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/'
                             b'relationships"><Relationship Id="rIdT" Type="' + OFFICE.encode()
                             + b'attachedTemplate" Target="file:///C:/t.dotm" TargetMode="External"/>'
                             b'</Relationships>')]), "attachedTemplate")

    def test_another_field(self):
        for field in (b"DATE", b"INCLUDETEXT &quot;C:/x.docx&quot;", b"HYPERLINK &quot;https://x&quot;"):
            with self.subTest(field=field):
                self.fails(changed(self.data, [("word/document.xml", b"</w:body>",
                                                b'<w:p><w:fldSimple w:instr=" ' + field
                                                + b' "/></w:p></w:body>')]), "field")
        self.fails(changed(self.data, [("word/document.xml", b"</w:body>",
                                        b'<w:p><w:r><w:instrText> MACROBUTTON x </w:instrText></w:r></w:p>'
                                        b'</w:body>')]), "MACROBUTTON")

    def test_a_linked_picture(self):
        rels = "word/_rels/document.xml.rels"
        self.fails(changed(self.data, [(rels, b"</Relationships>",
                                        b'<Relationship Id="rIdX" Type="' + OFFICE.encode()
                                        + b'image" Target="https://example.com/x.png" TargetMode="External"/>'
                                        b"</Relationships>")]), "external")

    def test_a_link_to_a_file_share(self):
        rels = "word/_rels/document.xml.rels"
        for target in (b"file://///host/share/x.docx", b"\\\\host\\share", b"ms-msdt:x"):
            with self.subTest(target=target):
                self.fails(changed(self.data, [(rels, b"</Relationships>",
                                                b'<Relationship Id="rIdX" Type="' + OFFICE.encode()
                                                + b'hyperlink" Target="' + target + b'" TargetMode="External"/>'
                                                b"</Relationships>")]), "external hyperlink")

    def test_mail_merge(self):
        self.fails(changed(self.data, [("word/settings.xml", b"<w:compat>",
                                        b'<w:mailMerge><w:mainDocumentType w:val="formLetters"/>'
                                        b'<w:query w:val="SELECT * FROM x"/></w:mailMerge><w:compat>')]),
                   "w:mailMerge")

    def test_an_ole_object_in_vml(self):
        self.fails(changed(self.data, [("word/document.xml", b"</w:body>",
                                        b'<w:p><w:r><o:OLEObject xmlns:o="urn:schemas-microsoft-com:office:office"'
                                        b' ProgID="Package"/></w:r></w:p></w:body>')]), "OLE object")

    def test_a_content_control_outside_a_report(self):
        self.fails(changed(self.data, [("word/document.xml", b"</w:body>",
                                        b"<w:sdt><w:sdtContent><w:p/></w:sdtContent></w:sdt></w:body>")]),
                   "w:sdt")

    def test_compatibility_mode(self):
        self.assertEqual(compatibility_mode(changed(self.data, [
            ("word/settings.xml", re.search(rb"<w:compat>.*?</w:compat>",
                                            zipfile.ZipFile(io.BytesIO(self.data)).read("word/settings.xml"))
             .group(0), b"")])), [])


if __name__ == "__main__":
    unittest.main()
