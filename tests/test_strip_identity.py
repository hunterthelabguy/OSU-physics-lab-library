"""The strip tool (D-0086): identity parts go, every other part stays byte for byte."""

import os
import subprocess
import sys
import tempfile
import unittest
import zipfile
from pathlib import Path
from xml.sax.saxutils import escape

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "tools"))
import strip_identity  # noqa: E402

PANDOC = os.environ.get("PANDOC", "pandoc")
NAME = "Test Author Name"


class Strip(unittest.TestCase):

    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.dir = Path(self.tmp.name)
        src = self.dir / "src.md"
        src.write_text("Some words.\n\n1.  A list.\n", encoding="utf-8")
        made = self.dir / "made.docx"
        subprocess.run([PANDOC, str(src), "-M", "author=" + NAME, "-o", str(made)], check=True)
        # Add what Word writes and Pandoc does not.
        with zipfile.ZipFile(made) as z:
            parts = {i.filename: z.read(i) for i in z.infolist()}
        core = parts["docProps/core.xml"].decode("utf-8")
        core = core.replace("</cp:coreProperties>",
                            "<cp:lastModifiedBy>" + NAME + "</cp:lastModifiedBy></cp:coreProperties>")
        parts["docProps/core.xml"] = core.encode("utf-8")
        app = parts["docProps/app.xml"].decode("utf-8")
        app = app.replace("</Properties>",
                          "<Template>C:\\Users\\someone\\Normal.dotm</Template>"
                          "<Manager>" + NAME + "</Manager>"
                          "<Company>" + NAME + "</Company></Properties>")
        parts["docProps/app.xml"] = app.encode("utf-8")
        self.parts = parts
        self.original = self.write("original.docx", parts)

    def tearDown(self):
        self.tmp.cleanup()

    def write(self, name, parts):
        path = self.dir / name
        with zipfile.ZipFile(path, "w", zipfile.ZIP_DEFLATED) as z:
            for n, data in parts.items():
                z.writestr(n, data)
        return path

    def test_identity_removed_and_other_parts_identical(self):
        out = self.dir / "stripped.docx"
        removed = strip_identity.strip(self.original, out)
        self.assertEqual(sorted(removed), sorted([
            "docProps/core.xml dc:creator", "docProps/core.xml cp:lastModifiedBy",
            "docProps/app.xml Company", "docProps/app.xml Manager",
            "docProps/app.xml Template"]))
        with zipfile.ZipFile(self.original) as a, zipfile.ZipFile(out) as b:
            self.assertEqual(a.namelist(), b.namelist())
            for name in a.namelist():
                if name.startswith("docProps/"):
                    self.assertNotIn(NAME.encode(), b.read(name))
                    self.assertNotIn(b"someone", b.read(name))
                else:
                    self.assertEqual(a.read(name), b.read(name), name)

    def test_parts_it_does_not_strip_stop_it(self):
        for name, data in (
                ("word/comments.xml", b'<w:comments><w:comment w:id="0"/></w:comments>'),
                ("word/people.xml", b'<w15:people><w15:person w15:author="A"/></w15:people>'),
                ("docProps/custom.xml", b'<Properties><property name="Owner"/></Properties>')):
            with self.subTest(part=name):
                path = self.write("extra.docx", {**self.parts, name: data})
                with self.assertRaises(SystemExit) as stop:
                    strip_identity.strip(path, self.dir / "out.docx")
                self.assertIn(name, str(stop.exception))

    def test_custom_properties_repeating_app_fields_pass(self):
        # The PH 211 rubric workbook's six, which name no one.
        custom = (b'<Properties><property name="AppVersion"/><property name="DocSecurity"/>'
                  b'<property name="ScaleCrop"/><property name="ShareDoc"/>'
                  b'<property name="LinksUpToDate"/><property name="HyperlinksChanged"/></Properties>')
        path = self.write("custom.docx", {**self.parts, "docProps/custom.xml": custom})
        strip_identity.strip(path, self.dir / "out.docx")
        with zipfile.ZipFile(self.dir / "out.docx") as z:
            self.assertEqual(z.read("docProps/custom.xml"), custom)

    # D-0185 as amended by D-0213: SharePoint's parts in the namespaces it
    # writes, as in the instructor notes' originals.
    CT = b'xmlns:ct="http://schemas.microsoft.com/office/2006/metadata/contentType"'
    P = (b'xmlns:p="http://schemas.microsoft.com/office/2006/metadata/properties" '
         b'xmlns:xsi="http://www.w3.org/2001/XMLSchema-instance"')
    CONTENT_TYPE = b'<Properties><property name="ContentTypeId"/></Properties>'

    def record(self, fields):
        return (b'<?xml version="1.0"?><p:properties ' + self.P
                + b'><documentManagement>' + fields + b'</documentManagement></p:properties>')

    def sharepoint(self, record, custom=None):
        return self.write("sharepoint.docx", {
            **self.parts,
            "docProps/custom.xml": custom or self.CONTENT_TYPE,
            "customXml/item1.xml":
                b'<ct:contentTypeSchema ' + self.CT + b'><xsd:schema '
                b'xmlns:xsd="http://www.w3.org/2001/XMLSchema"><xsd:element name="UserInfo"/>'
                b'<xsd:element name="DisplayName"/></xsd:schema></ct:contentTypeSchema>',
            "customXml/item2.xml": record})

    def assertStops(self, path, *words):
        with self.assertRaises(SystemExit) as stop:
            strip_identity.strip(path, self.dir / "out.docx")
        for w in words:
            self.assertIn(w, str(stop.exception))

    def test_sharepoint_content_type_passes_when_it_names_no_one(self):
        # The schema declares person fields; the record's fields are empty
        # or nil, as SharePoint writes them for a file shared with no one.
        record = self.record(
            b'<_activity xmlns="urn:x" xsi:nil="true"/><SharedWithUsers xmlns="urn:x">'
            b'<UserInfo><DisplayName/><AccountId xsi:nil="true"/></UserInfo></SharedWithUsers>')
        path = self.sharepoint(record)
        strip_identity.strip(path, self.dir / "out.docx")
        with zipfile.ZipFile(path) as src, zipfile.ZipFile(self.dir / "out.docx") as z:
            for name in ("docProps/custom.xml", "customXml/item1.xml", "customXml/item2.xml"):
                self.assertEqual(z.read(name), src.read(name))

    def test_sharepoint_properties_naming_a_person_stop_it(self):
        self.assertStops(self.sharepoint(self.record(
            b'<SharedWithUsers><UserInfo><DisplayName>A</DisplayName></UserInfo>'
            b'</SharedWithUsers>')), "customXml/item2.xml", "DisplayName")

    def test_any_filled_field_stops_it_whatever_its_name(self):
        # An allowlist (D-0213): the reviewer's bypasses of D-0185's denylist.
        for fields, word in (
                (b'<SharedWithDetails>a login</SharedWithDetails>', "SharedWithDetails"),
                (b'<Owner_x0020_Name xmlns="urn:x">A</Owner_x0020_Name>', "Owner_x0020_Name"),
                (b'<n-1:UserInfo xmlns:n-1="urn:x"><n-1:AccountId>7</n-1:AccountId>'
                 b'</n-1:UserInfo>', "AccountId"),
                (b'<Note>contentTypeSchema</Note>', "Note"),
                (b'<AccountId xsi:nil="false">7</AccountId>', "AccountId"),
                (b'<Owner who="A"/>', "Owner")):
            with self.subTest(field=word):
                self.assertStops(self.sharepoint(self.record(fields)), "customXml/item2.xml", word)

    def test_what_the_parser_drops_or_the_root_holds_stops_it(self):
        # PR 87's second review: the root itself, a nil that is not "true",
        # and what ElementTree drops unread (comments, instructions, DOCTYPE).
        head = b'<?xml version="1.0"?>'
        doc = b'<p:properties ' + self.P + b'>'
        for record, word in (
                (doc + b'A<documentManagement/></p:properties>', "properties"),
                (b'<p:properties who="A" ' + self.P + b'><documentManagement/></p:properties>',
                 "properties"),
                (self.record(b'<Owner xsi:nil="A"/>'), "Owner"),
                (self.record(b'<!-- A -->'), "comment"),
                (head + b'<!-- A -->' + self.record(b'')[len(head):], "comment"),
                (self.record(b'<?note A?>'), "instruction"),
                (head + b'<!DOCTYPE p [<!ENTITY n "A">]>' + self.record(b'')[len(head):],
                 "DOCTYPE")):
            with self.subTest(word=word, record=record[-60:]):
                self.assertStops(self.sharepoint(record), "customXml/item2.xml", word)

    def test_tail_text_in_a_record_stops_it(self):
        self.assertStops(self.sharepoint(self.record(b'<Owner/>A')),
                         "customXml/item2.xml", "Owner")

    def test_a_schema_holding_values_stops_it(self):
        xsd = b'xmlns:xsd="http://www.w3.org/2001/XMLSchema"'
        ma = b'xmlns:ma="urn:ma"'
        for body, word in (
                (b'<xsd:element name="UserInfo">A</xsd:element>', "element"),
                (b'<xsd:element name="Owner" ma:default="A"/>', "element")):
            schema = (b'<ct:contentTypeSchema ' + self.CT + b' ' + ma + b'><xsd:schema ' + xsd
                      + b'>' + body + b'</xsd:schema></ct:contentTypeSchema>')
            path = self.write("schema.docx", {**self.parts,
                                              "docProps/custom.xml": self.CONTENT_TYPE,
                                              "customXml/item1.xml": schema})
            with self.subTest(body=body):
                self.assertStops(path, "customXml/item1.xml", word)

    def test_a_schema_documents_its_fields_and_passes(self):
        xsd = b'xmlns:xsd="http://www.w3.org/2001/XMLSchema"'
        schema = (b'<ct:contentTypeSchema ' + self.CT + b'><xsd:schema ' + xsd
                  + b'><xsd:element name="_activity"><xsd:annotation><xsd:documentation>'
                  b'Describes the field</xsd:documentation></xsd:annotation></xsd:element>'
                  b'</xsd:schema></ct:contentTypeSchema>')
        path = self.write("schema.docx", {**self.parts, "docProps/custom.xml": self.CONTENT_TYPE,
                                          "customXml/item1.xml": schema})
        strip_identity.strip(path, self.dir / "out.docx")

    def test_a_schema_with_unread_markup_or_text_after_documentation_stops_it(self):
        # PR 87's third review: test gaps in the schema branch.
        xsd = b'xmlns:xsd="http://www.w3.org/2001/XMLSchema"'
        for inner, word in (
                (b'<!-- A -->', "comment"),
                (b'<xsd:annotation><xsd:documentation>ok</xsd:documentation>A'
                 b'</xsd:annotation>', "documentation")):
            schema = (b'<ct:contentTypeSchema ' + self.CT + b'><xsd:schema ' + xsd + b'>'
                      + inner + b'</xsd:schema></ct:contentTypeSchema>')
            path = self.write("schema.docx", {**self.parts, "docProps/custom.xml": self.CONTENT_TYPE,
                                              "customXml/item1.xml": schema})
            with self.subTest(word=word):
                self.assertStops(path, "customXml/item1.xml", word)

    def test_a_schema_with_an_empty_default_passes(self):
        schema = (b'<ct:contentTypeSchema ' + self.CT + b' xmlns:ma="urn:ma"><xsd:schema '
                  b'xmlns:xsd="http://www.w3.org/2001/XMLSchema"><xsd:element name="Owner" '
                  b'ma:default=""/></xsd:schema></ct:contentTypeSchema>')
        path = self.write("schema.docx", {**self.parts, "docProps/custom.xml": self.CONTENT_TYPE,
                                          "customXml/item1.xml": schema})
        strip_identity.strip(path, self.dir / "out.docx")

    def test_a_utf16_part_is_read_as_text(self):
        record = self.record(b'<!-- A -->').replace(b'<?xml version="1.0"?>',
                                                    b'<?xml version="1.0" encoding="UTF-16"?>')
        self.assertStops(self.sharepoint(record.decode("utf-8").encode("utf-16")),
                         "customXml/item2.xml", "comment")
        other = '<?xml version="1.0" encoding="UTF-16"?><r><UserInfo/></r>'.encode("utf-16")
        self.assertStops(self.write("other.docx", {**self.parts, "customXml/item3.xml": other}),
                         "customXml/item3.xml", "names a person")

    def test_another_custom_xml_item_naming_a_person_stops_it(self):
        path = self.write("other.docx", {**self.parts, "customXml/item3.xml":
                                         b'<r xmlns:n-1="urn:x"><n-1:UserInfo/></r>'})
        self.assertStops(path, "customXml/item3.xml", "names a person")

    def test_an_unreadable_custom_xml_item_stops_it(self):
        self.assertStops(self.sharepoint(b'<p:properties><documentManagement>'),
                         "customXml/item2.xml", "cannot read")

    def test_content_type_with_another_property_stops_it(self):
        self.assertStops(self.sharepoint(
            self.record(b''), b'<Properties><property name="ContentTypeId"/>'
            b'<property name="Author"/></Properties>'), "Author")

    def test_revision_author_stops_it(self):
        doc = self.parts["word/document.xml"].replace(
            b"<w:body>", b'<w:body><w:p><w:ins w:id="1" w:author="Someone"/></w:p>', 1)
        path = self.write("tracked.docx", {**self.parts, "word/document.xml": doc})
        with self.assertRaises(SystemExit):
            strip_identity.strip(path, self.dir / "out.docx")


# Made up for the test (D-0119 call 4): no real code or address.
CODE = "QZ7XK2PLM9"
URL = "https://vendor.example/app/?key=" + CODE + "&lang=en"
PERSONAL = "https://someone-my.sharepoint.com/personal/someone/doc.docx"


class Redact(unittest.TestCase):
    """D-0133: named passages and the link targets holding them never leave."""

    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.dir = Path(self.tmp.name)
        src = self.dir / "src.md"
        src.write_text(
            "Install from <" + URL + ">.\n\n"
            "The activation code is **" + CODE + "**.\n\n"
            "Copy [your](" + PERSONAL + ") document and [the app page](" + URL + ").\n",
            encoding="utf-8")
        self.original = self.dir / "original.docx"
        subprocess.run([PANDOC, str(src), "-o", str(self.original)], check=True)
        with zipfile.ZipFile(self.original) as z:
            doc = z.read("word/document.xml").decode("utf-8")
        # The address is also the link's own text, as in PH 212 Lab 2.
        self.assertIn(escape(URL), doc)

    def tearDown(self):
        self.tmp.cleanup()

    def everything(self, path):
        with zipfile.ZipFile(path) as z:
            return {n: z.read(n) for n in z.namelist()}

    def test_passages_and_their_targets_are_removed(self):
        out = self.dir / "out.docx"
        removed = strip_identity.strip(self.original, out, [CODE, URL, PERSONAL])
        self.assertTrue(any("redacted" in r for r in removed))
        parts = self.everything(out)
        for name, data in parts.items():
            for p in (CODE, URL, PERSONAL, escape(URL)):
                self.assertNotIn(p.encode("utf-8"), data, name)
        doc = parts["word/document.xml"].decode("utf-8")
        self.assertIn("The activation code is<", doc)
        self.assertIn(strip_identity.MARKER, doc)
        rels = parts["word/_rels/document.xml.rels"].decode("utf-8")
        self.assertEqual(rels.count(strip_identity.REMOVED_TARGET), 2)  # one per address
        self.assertIn(">your<", doc)  # the linked word stays
        before = self.everything(self.original)
        for name in before:
            if not name.startswith(("docProps/", "word/document.xml", "word/_rels/")):
                self.assertEqual(before[name], parts[name], name)

    def test_redacted_file_reads_as_words_with_the_marker(self):
        out = self.dir / "out.docx"
        strip_identity.strip(self.original, out, [CODE, URL, PERSONAL])
        text = subprocess.run([PANDOC, str(out), "-t", "plain"], check=True,
                              capture_output=True, encoding="utf-8").stdout
        self.assertIn("The activation code is " + strip_identity.MARKER, text)
        self.assertNotIn(CODE, text)

    def test_personal_store_target_stops_an_unredacted_strip(self):
        with self.assertRaises(SystemExit) as stop:
            strip_identity.strip(self.original, self.dir / "out.docx")
        self.assertIn("personal file store", str(stop.exception))
        strip_identity.strip(self.original, self.dir / "out.docx", [PERSONAL])

    def test_a_passage_left_in_a_part_stops_it(self):
        parts = self.everything(self.original)
        parts["word/media/blob.bin"] = CODE.encode("utf-8")
        path = self.dir / "blob.docx"
        with zipfile.ZipFile(path, "w", zipfile.ZIP_DEFLATED) as z:
            for n, data in parts.items():
                z.writestr(n, data)
        with self.assertRaises(SystemExit) as stop:
            strip_identity.strip(path, self.dir / "out.docx", [CODE, URL, PERSONAL])
        self.assertIn("word/media/blob.bin", str(stop.exception))
        self.assertNotIn(CODE, str(stop.exception))

    def test_command_line_prints_no_passage(self):
        listing = self.dir / "passages.txt"
        listing.write_text(CODE + "\n" + URL + "\n" + PERSONAL + "\n", encoding="utf-8")
        run = subprocess.run(
            [sys.executable, str(ROOT / "tools" / "strip_identity.py"), str(self.original),
             str(self.dir / "out.docx"), "--redact", str(listing)],
            check=True, capture_output=True, encoding="utf-8")
        for p in (CODE, URL, PERSONAL):
            self.assertNotIn(p, run.stdout + run.stderr)


class CommittedOriginals(unittest.TestCase):
    """No committed original links to a personal file store (D-0104, D-0133)."""

    def test_no_personal_store_targets(self):
        found = sorted(ROOT.glob("originals/**/*.docx"))
        self.assertTrue(found)
        for path in found:
            with zipfile.ZipFile(path) as z:
                for name in z.namelist():
                    if name.endswith(".rels"):
                        self.assertIsNone(strip_identity.PERSONAL_STORE.search(z.read(name)),
                                          f"{path.name} {name}")


if __name__ == "__main__":
    unittest.main()
