"""Strip the identity-bearing parts of an Office original before it is committed.

Usage: python tools/strip_identity.py ORIGINAL STRIPPED [--redact LIST]

D-0086: every original is committed with its identity-bearing parts
stripped, in both repos; `source_sha256` names the stripped file, and an
entry records both hashes. This removes `dc:creator` and `cp:lastModifiedBy`
from docProps/core.xml and `Company`, `Manager` and `Template` from
docProps/app.xml (survey section 8). Every other part is copied byte for
byte, so no `w:t` changes and the parts docs/word-labels.json is keyed to
stay as they were (D-0112).

The rest of D-0086's list (comments and their authors, revision authors,
people.xml, custom properties, photo EXIF) is in none of the 19 handouts, so
this tool removes none of it: it stops, naming the part, so a new original
that has one is looked at before anything is committed. Custom properties
that only repeat app.xml's fields pass (`APP_FIELDS`). Prints both hashes.

D-0185: the custom property `ContentTypeId` passes too. SharePoint writes it
into a file kept in a document library; its value names the library's
content type, not a person. Such a file also carries `customXml` parts: a
form template, the content type's schema, and a properties record.
D-0213: all of it is removed, never read. The property goes from
custom.xml; each customXml item whose parsed root element is SharePoint's
goes with its itemProps part, its .rels, its relationship from the
document and its [Content_Types].xml override. Any other customXml item
stops the strip if it cannot be parsed or holds a person element.

D-0133: `--redact LIST` names a UTF-8 file, kept outside the repo, of
passages that must never be committed (one per line). In every XML part
each passage, raw or XML-escaped, becomes `MARKER`; in a .rels part, an
external target holding one becomes `REMOVED_TARGET`. The tool then stops if
any passage is left in any part, and never prints one: only counts. An
external target on a personal file store (`PERSONAL_STORE`) stops the strip
unless it is redacted, since no original may carry one (D-0104).
"""

import hashlib
import xml.etree.ElementTree as ET
import re
from xml.sax.saxutils import escape
import sys
import zipfile

REMOVE = {
    "docProps/core.xml": ("dc:creator", "cp:lastModifiedBy"),
    "docProps/app.xml": ("Company", "Manager", "Template"),
}
# A part D-0086 lists, and what in it would carry a person: Pandoc writes an
# empty comments.xml and custom.xml into every docx, which hold nobody.
STOP_PART = (
    (re.compile(r"(^|/)comments\w*\.xml$", re.I), re.compile(rb"<w:comment\b")),
    (re.compile(r"(^|/)(people|persons)\.xml$", re.I), re.compile(rb"<\w*:?person\b", re.I)),
    (re.compile(r"(^|/)threadedComments\d*\.xml$", re.I), re.compile(rb"<\w*:?threadedComment\b")),
)
# Custom properties that only repeat app.xml's own fields, as the PH 211
# rubric workbook's do; any other custom property stops the strip.
CUSTOM = "docProps/custom.xml"
APP_FIELDS = {"AppVersion", "DocSecurity", "HyperlinksChanged", "LinksUpToDate",
              "ScaleCrop", "ShareDoc"}
# D-0213 (amends D-0185): what SharePoint adds to a file kept in a document
# library is removed, never read: the custom property `ContentTypeId`, and
# each customXml item whose root is one of SharePoint's (the form template,
# the content type's schema, the properties record), with its itemProps
# part, its .rels and every reference to them.
SHAREPOINT_FIELDS = {"ContentTypeId"}
CONTENT_TYPE_ID = re.compile(r'<property\b[^>]*\bname="ContentTypeId"[^>]*?(/>|>.*?</property>)',
                             re.S)
CUSTOM_XML = re.compile(r"^customXml/item(\d+)\.xml$")
SHAREPOINT_ROOTS = {
    "{http://schemas.microsoft.com/sharepoint/v3/contenttype/forms}FormTemplates",
    "{http://schemas.microsoft.com/office/2006/metadata/contentType}contentTypeSchema",
    "{http://schemas.microsoft.com/office/2006/metadata/properties}properties",
}
PERSON_VALUE = re.compile(r"<([\w.-]+:)?(DisplayName|AccountId|UserInfo)\b")
PROPERTY_NAME = re.compile(rb'<property\b[^>]*\bname="([^"]*)"')
AUTHOR = re.compile(rb'\sw:author="')
EXIF = b"Exif\x00\x00"
MARKER = "[removed under D-0104]"
REMOVED_TARGET = "https://removed.invalid/"
PERSONAL_STORE = re.compile(rb'Target="[^"]*(sharepoint\.com|onedrive\.|1drv\.ms)[^"]*"', re.I)
EXTERNAL = re.compile(r'<Relationship\b[^>]*TargetMode="External"[^>]*>')
TARGET = re.compile(r'Target="([^"]*)"')


def element(tag):
    t = re.escape(tag)
    return re.compile(r"<{0}(\s[^>]*)?/>|<{0}(\s[^>]*)?>.*?</{0}>".format(t), re.S)


def as_text(data):
    """A part's bytes as text in the encoding its first bytes show, so a
    UTF-16 part is searched as UTF-16, not as raw bytes."""
    if data.startswith((b"\xff\xfe", b"\xfe\xff")) or data[:2] in (b"<\x00", b"\x00<"):
        return data.decode("utf-16", "replace")
    return data.decode("utf-8-sig", "replace")


def sharepoint_items(z):
    """The numbers of the customXml items SharePoint wrote (D-0213), known by
    their parsed root element. An item that does not parse is left for
    `refusals` to stop on."""
    found = set()
    for name in z.namelist():
        m = CUSTOM_XML.match(name)
        if m:
            try:
                root = ET.fromstring(z.read(name))
            except ET.ParseError:
                continue
            if root.tag in SHAREPOINT_ROOTS:
                found.add(m.group(1))
    return found


def sharepoint_parts(items):
    """Every part that goes with the SharePoint items: each item, its
    itemProps part and its .rels."""
    return {p for n in items for p in (f"customXml/item{n}.xml", f"customXml/itemProps{n}.xml",
                                       f"customXml/_rels/item{n}.xml.rels")}


def drop_references(name, text, items):
    """Remove the references to the dropped items from a .rels part and from
    [Content_Types].xml. Returns the new text and the count removed."""
    count = 0
    for n in items:
        if name == "[Content_Types].xml":
            pattern = rf'<Override\b[^>]*PartName="/customXml/itemProps{n}\.xml"[^>]*/>'
        else:
            pattern = rf'<Relationship\b[^>]*Target="(\.\./)?customXml/item{n}\.xml"[^>]*/>'
        text, k = re.subn(pattern, "", text)
        count += k
    return text, count


def custom_xml_refusal(data):
    """Why a customXml item that is not SharePoint's stops the strip, or None:
    one this tool cannot parse, or one holding a person element."""
    try:
        ET.fromstring(data)
    except ET.ParseError:
        return "a customXml item this tool cannot read"
    if PERSON_VALUE.search(as_text(data)):
        return "a customXml item that names a person"
    return None


def refusals(z):
    found = []
    dropped = sharepoint_parts(sharepoint_items(z))
    for name in z.namelist():
        if name in dropped:
            continue
        if any(part.search(name) and body.search(z.read(name)) for part, body in STOP_PART):
            found.append(f"{name}: a part D-0086 lists, which this tool does not strip")
        elif name == CUSTOM:
            other = sorted({n.decode("utf-8") for n in PROPERTY_NAME.findall(z.read(name))}
                           - APP_FIELDS - SHAREPOINT_FIELDS)
            if other:
                found.append(f"{name}: custom properties {', '.join(other)}")
        elif CUSTOM_XML.match(name) and (why := custom_xml_refusal(z.read(name))):
            found.append(f"{name}: {why}")
        elif name.startswith("word/") and name.endswith(".xml") and AUTHOR.search(z.read(name)):
            found.append(f"{name}: a revision or comment author (w:author)")
        elif name.lower().endswith((".jpg", ".jpeg")) and EXIF in z.read(name)[:65536]:
            found.append(f"{name}: EXIF data in a photo")
        elif name.endswith(".rels") and PERSONAL_STORE.search(z.read(name)):
            found.append(f"{name}: a link target on a personal file store (D-0104);"
                         " redact it with --redact")
    return found


def redact(name, text, passages):
    """Return the part's text with every passage removed, and the count."""
    count = 0
    if name.endswith(".rels"):
        def target(m):
            nonlocal count
            rel = m.group(0)
            if any(p in rel or escape(p) in rel for p in passages):
                count += 1
                return TARGET.sub('Target="' + REMOVED_TARGET + '"', rel)
            return rel
        return EXTERNAL.sub(target, text), count
    for p in passages:  # longest first, so a passage inside another goes with it
        for form in dict.fromkeys((escape(p), p)):
            count += text.count(form)
            text = text.replace(form, MARKER)
    return text, count


def strip(src, dst, passages=()):
    passages = sorted(set(passages), key=len, reverse=True)
    with zipfile.ZipFile(src) as z:
        stop = refusals(redacted_view(z, passages)) if passages else refusals(z)
        if stop:
            raise SystemExit(f"{src}: not stripped:\n  " + "\n  ".join(stop))
        removed = []
        items = sharepoint_items(z)
        dropped = sharepoint_parts(items)
        with zipfile.ZipFile(dst, "w") as out:
            for info in z.infolist():
                if info.filename in dropped:
                    removed.append(f"{info.filename} (SharePoint, D-0213)")
                    continue
                data = z.read(info)
                if items and (info.filename == "[Content_Types].xml"
                              or info.filename.endswith(".rels")):
                    text, n = drop_references(info.filename, data.decode("utf-8"), items)
                    if n:
                        removed.append(f"{info.filename} {n} SharePoint reference(s)")
                        data = text.encode("utf-8")
                if info.filename == CUSTOM:
                    text, n = CONTENT_TYPE_ID.subn("", data.decode("utf-8"))
                    if n:
                        removed.append(f"{info.filename} ContentTypeId")
                        data = text.encode("utf-8")
                for tag in REMOVE.get(info.filename, ()):
                    text, n = element(tag).subn("", data.decode("utf-8"))
                    if n:
                        removed.append(f"{info.filename} {tag}")
                        data = text.encode("utf-8")
                if passages and xml_part(info.filename):
                    text, n = redact(info.filename, data.decode("utf-8"), passages)
                    if n:
                        removed.append(f"{info.filename} redacted x{n}")
                        data = text.encode("utf-8")
                if any(p.encode("utf-8") in data or escape(p).encode("utf-8") in data
                       for p in passages):
                    raise SystemExit(f"{src}: a redacted passage is left in {info.filename}")
                out.writestr(info, data, compress_type=info.compress_type)
    return removed


def xml_part(name):
    return name.endswith((".xml", ".rels"))


class redacted_view:
    """The archive as `refusals` sees it once the passages are redacted."""

    def __init__(self, z, passages):
        self.z, self.passages = z, passages

    def namelist(self):
        return self.z.namelist()

    def read(self, name):
        data = self.z.read(name)
        if xml_part(name):
            data = redact(name, data.decode("utf-8"), self.passages)[0].encode("utf-8")
        return data


def sha256(path):
    with open(path, "rb") as fh:
        return hashlib.sha256(fh.read()).hexdigest()


def main(argv):
    passages = []
    if len(argv) == 4 and argv[2] == "--redact":
        with open(argv[3], encoding="utf-8") as fh:
            passages = [line.strip() for line in fh if line.strip()]
        if not passages:
            raise SystemExit(f"{argv[3]}: no passages")
        argv = argv[:2]
    if len(argv) != 2:
        raise SystemExit(__doc__.split("\n\n")[1])
    src, dst = argv
    removed = strip(src, dst, passages)
    print("removed: " + (", ".join(removed) or "nothing"))
    print(f"original sha256: {sha256(src)}")
    print(f"stripped sha256: {sha256(dst)}")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
