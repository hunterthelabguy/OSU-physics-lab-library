"""The Word handout as the group's lab report (D-0225; spec
docs/superpowers/specs/2026-12-15-word-report-pilot-design.md).

The built Word files, then a made-up lab through the same filters. That Word
clears a prompt on typing is checked by hand, since CI has no Word; what it
needs to do so is pinned here. Needs build/quarto-site/.
"""

import html
import json
import re
import subprocess
import sys
import tempfile
import unittest
import xml.dom.minidom
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
QSITE = ROOT / "build" / "quarto-site"
sys.path.insert(0, str(ROOT / "tools"))
import downloads       # noqa: E402
import render          # noqa: E402

DOCS = render.converted_documents()
PILOT = "ph212-pendulum-period-handout"
NAMES = ["Group member 1", "Group member 2", "Group member 3", "Date", "Lab Instructor"]
ASKED = json.loads((ROOT / "tools" / "answer-prompts.json").read_text(encoding="utf-8"))
PROMPTS = dict({"Lab" + k: v for k, v in ASKED["prompts"].items()}, LabName="Type a name", LabDate="Type the date")
TAB_HINT = "In Word, Tab in an answer box adds a row: press Ctrl+Z to remove it."  # D-0230, ruled words
CONTROL = re.compile(r"<w:sdt>.*?</w:sdt>", re.S)


def part(path, name="word/document.xml"):
    with zipfile.ZipFile(path) as z:
        return z.read(name).decode("utf-8")


def text(xml_text):
    return html.unescape("".join(re.findall(r"<w:t(?: [^>]*)?>([^<]*)</w:t>", xml_text)))


def titles(xml_text):
    return re.findall(r'<w:sdtPr><w:alias w:val="([^"]*)"', xml_text)


def tables(xml_text):
    """Every table, nested ones too, each whole with its nested tables."""
    out, open_at = [], []
    for m in re.finditer(r"<w:tbl>|</w:tbl>", xml_text):
        if m.group(0) == "<w:tbl>":
            open_at.append(m.start())
        else:
            out.append(xml_text[open_at.pop():m.end()])
    return out


def questions(path):
    """(id, lettered part letters) of each question in a source, in order,
    read from Pandoc's own blocks."""
    blocks = json.loads(subprocess.run([render.PANDOC, "-f", render.FROM, "-t", "json", str(path)],
                                       check=True, capture_output=True, encoding="utf-8").stdout)["blocks"]
    out = []

    def walk(blocks):
        for b in blocks:
            if b["t"] != "Div":
                continue
            if "question" not in b["c"][0][1]:
                walk(b["c"][1])
                continue
            out.append((b["c"][0][0], [chr(96 + lst["c"][0][0] + k) for lst in b["c"][1]
                                       if lst["t"] == "OrderedList" and lst["c"][0][1]["t"] == "LowerAlpha"
                                       for k in range(len(lst["c"][1]))]))
    walk(blocks)
    return out


def spaces(path):
    """(title, prompt) of each answer space a source asks for: one for each
    lettered part, or those tools/answer-prompts.json lists, or one."""
    out = []
    for n, (qid, parts) in enumerate(questions(path), 1):
        title = "Answer to Question {}".format(n)
        out.extend([(title + ", part " + p, ASKED["prompts"]["text"]) for p in parts]
                   or [(title + (", " + k if i else ""), ASKED["prompts"][k])
                       for i, k in enumerate(ASKED["questions"].get(qid, ["text"]))])
    return out


def wanted(path):
    """The answer spaces' titles, in order."""
    return [title for title, _ in spaces(path)]


class Pilot(unittest.TestCase):

    @classmethod
    def setUpClass(cls):
        cls.path = QSITE / "labs" / PILOT / (PILOT + ".docx")
        cls.doc = part(cls.path)

    def test_one_lab_is_a_report(self):
        # D-0225 (6): the others wait for the owner's check (D-0234 retired the TAs' try).
        self.assertEqual(downloads.REPORTS, (PILOT,))

    def test_name_lines_then_an_answer_space_per_part(self):
        want = wanted(DOCS[PILOT]["path"])
        self.assertEqual(len(want), 22)
        self.assertEqual(titles(self.doc), NAMES + want)
        for name in NAMES:
            self.assertEqual(self.doc.count("<w:t>" + name + "</w:t>"), 1)
        # Under the title, before the handout's first paragraph.
        self.assertLess(self.doc.index("Lab Instructor</w:t>"), self.doc.index("Experimental goal"))

    def test_the_tab_line_follows_the_name_lines(self):
        # D-0230: once, after the name lines, before the handout's first paragraph.
        self.assertEqual(text(self.doc).count(TAB_HINT), 1)
        self.assertLess(self.doc.index("Lab Instructor</w:t>"), self.doc.index(TAB_HINT))
        self.assertLess(self.doc.index(TAB_HINT), self.doc.index("Experimental goal"))

    def test_each_answer_space_is_in_its_own_card(self):
        # A card's own table holds its answers; a card nested in it closes
        # before them, so the answers lie between its band and its end.
        cards = [t for t in tables(self.doc) if re.match(r"<w:tbl>(?:(?!<w:tbl>).)*?<w:t>Question \d+</w:t>", t, re.S)]
        self.assertEqual(len(cards), 16)
        inside = []
        for card in cards:
            label = re.search(r"<w:t>(Question \d+)</w:t>", card).group(1)
            for title in titles(card):
                with self.subTest(card=label):
                    self.assertEqual(title.split(",")[0], "Answer to " + label)
                inside.append(title)
        self.assertEqual(inside, wanted(DOCS[PILOT]["path"]))

    def test_each_prompt_clears_and_leaves_nothing_behind(self):
        # What Word needs to clear a prompt on typing (its words stored
        # under the name the control gives), to remove the control at the
        # first keystroke, and to draw no frame round it.
        stored = {re.search(r'<w:name w:val="(\w+)"', p).group(1): text(p) for p in
                  re.findall(r"<w:docPart>.*?</w:docPart>", part(self.path, "word/glossary/document.xml"), re.S)}
        self.assertEqual(stored, PROMPTS)
        # Every space's own prompt, and the listed questions' where the spec
        # puts them.
        words = {title: text(c) for title, c in zip(titles(self.doc), CONTROL.findall(self.doc))}
        self.assertEqual([(t, words[t]) for t in wanted(DOCS[PILOT]["path"])], spaces(DOCS[PILOT]["path"]))
        self.assertEqual(words["Answer to Question 2"], "Type your answer here")
        self.assertEqual(words["Answer to Question 2, diagram"], "Paste your diagram here")
        for n in (8, 10, 12):
            self.assertEqual(words["Answer to Question {}".format(n)], "Paste your plot here")
        # And Word finds them: the part is linked and typed, with its styles.
        self.assertRegex(part(self.path, "word/_rels/document.xml.rels"),
                         r'Type="[^"]*/glossaryDocument" Target="glossary/document.xml"')
        types = part(self.path, "[Content_Types].xml")
        self.assertIn('PartName="/word/glossary/document.xml" ContentType="application/vnd.openxmlformats-'
                      'officedocument.wordprocessingml.document.glossary+xml"', types)
        self.assertIn('PartName="/word/glossary/styles.xml"', types)
        self.assertIn("PlaceholderText", part(self.path, "word/glossary/styles.xml"))
        controls = CONTROL.findall(self.doc)
        self.assertEqual(len(controls), len(NAMES) + 22)
        for c in controls:
            with self.subTest(control=titles(c)):
                name = re.search(r'<w:placeholder><w:docPart w:val="(\w+)"/></w:placeholder>', c).group(1)
                self.assertEqual(text(c), PROMPTS[name])
                for setting in ("<w:temporary/>", "<w:showingPlcHdr/>", '<w15:appearance w15:val="hidden"/>'):
                    self.assertIn(setting, c)
        ids = re.findall(r'<w:id w:val="(\d+)"/>', "".join(controls))
        self.assertEqual(len(set(ids)), len(controls))

    def test_each_label_has_its_headings_level(self):
        # D-0176: label for label with the page.
        html = (QSITE / "labs" / PILOT / "index.html").read_text(encoding="utf-8")
        levels = re.findall(r'<h([2-6]) class="(?:question|checkpoint)-label">', html)
        self.assertEqual(len(levels), 16)
        self.assertEqual(re.findall(r'<w:pStyle w:val="QuestionLabel(\d)"/>', self.doc), levels)

    def test_the_line_before_an_answer_space_stays_with_it(self):
        for before in self.doc.split('<w:sdt><w:sdtPr><w:alias w:val="Answer to ')[:-1]:
            last = before[before.rindex("<w:p>"):]
            with self.subTest(line=text(last)[:40]):
                self.assertIn("<w:keepNext", last)

    def test_the_cards_wear_the_themes_colours(self):
        css = (ROOT / "themes" / "modern.css").read_text(encoding="utf-8")
        token = lambda name: re.search(name + r":\s*#(\w{6})", css).group(1).upper()
        bands = re.findall(r'<w:tblHeader/>.*?w:fill="(\w{6})".*?<w:color w:val="(\w{6})".*?<w:t>([^<]*)</w:t>',
                           self.doc, re.S)
        for fill, ink, title in bands:
            with self.subTest(band=title):
                self.assertEqual((fill, ink), (token("--accent" if title.startswith("Question ") else "--box-edge"),
                                               "FFFFFF"))
        self.assertEqual(sum(t.startswith("Question ") for _, _, t in bands), 16)
        for words, name in (("Tip", "--tip"), ("Things to do", "--steps")):
            fills = re.findall(r'w:fill="(\w{6})"/></w:rPr><w:t>\u00a0' + words + "\u00a0</w:t>", self.doc)
            self.assertTrue(fills)
            self.assertEqual(set(fills), {token(name)})

    def test_no_default_grid_line_under_a_band(self):
        for table in self.doc.split("<w:tbl>")[1:]:
            if "<w:tblHeader/>" in table.split("</w:tr>")[0]:
                self.assertIn('<w:insideH w:val="nil"/>', table.split("</w:tblBorders>")[0])

    def test_every_part_is_well_formed(self):
        with zipfile.ZipFile(self.path) as z:
            self.assertEqual(len(z.namelist()), len(set(z.namelist())))
            for name in z.namelist():
                if name.endswith((".xml", ".rels")):
                    xml.dom.minidom.parseString(z.read(name))


class Prompts(unittest.TestCase):
    """tools/answer-prompts.json names real questions without parts, and
    words for every kind it uses."""

    def test_every_listed_question_exists_without_parts(self):
        ids = dict(q for doc in DOCS.values() for q in questions(doc["path"]))
        for qid, kinds in ASKED["questions"].items():
            with self.subTest(question=qid):
                self.assertIn(qid, ids)
                self.assertEqual(ids[qid], [])
                self.assertTrue(kinds)
                for kind in kinds:
                    self.assertIn(kind, ASKED["prompts"])


class Elsewhere(unittest.TestCase):

    def test_no_other_file_has_a_prompt(self):
        # D-0225 (5) and (6): not the pages, the HTML, or another lab's Word.
        for path in QSITE.rglob("*.docx"):
            if path.stem != PILOT:
                with self.subTest(file=path.name):
                    self.assertNotIn("<w:sdt>", part(path))
                    self.assertNotIn("word/glossary/document.xml", zipfile.ZipFile(path).namelist())
                    self.assertNotIn("Ctrl+Z", text(part(path)))
        for path in QSITE.rglob("*.html"):
            with self.subTest(file=path.relative_to(QSITE).as_posix()):
                page = path.read_text(encoding="utf-8")
                self.assertNotIn("Type your answer here", page)
                self.assertNotIn("Tab in an answer box", page)


MADE_UP = """# A lab

## Part 1

| a | b |
|---|---|
| 1 | 2 |

::: {.checkpoint #c}
Show your setup.
:::

::: box
No title & no band.
:::

::: box
## Mass & length < 2 m

Inside.
:::

::: {.question #q}
**Stem.**

a.  One.

b.  Two.

::: action
- Between the parts.
:::

c.  Three.
:::

::: {.question #t}
**Fill in the table.**

| x | y |
|---|---|
|   |   |
:::
"""


class MadeUp(unittest.TestCase):
    """What the pilot lab has none of."""

    @classmethod
    def setUpClass(cls):
        with tempfile.TemporaryDirectory() as tmp:
            out = Path(tmp) / "m.docx"
            args = [render.PANDOC, "-f", render.FROM, "-t", "docx", "-o", str(out), "-M", "report=true",
                    "--reference-doc", downloads.REFERENCE_DOCX]
            for lua in (downloads.FILTER, downloads.LABELS_FILTER, downloads.REPORT_FILTER):
                args += ["--lua-filter", lua]
            subprocess.run(args + downloads.box_colours(True), input=MADE_UP, check=True,
                           capture_output=True, encoding="utf-8")
            cls.doc = part(out)

    def test_parts_after_a_break_in_the_list_keep_their_letters(self):
        self.assertEqual(titles(self.doc)[len(NAMES):],
                         ["Answer to Question 1, part " + p for p in "abc"] + ["Answer to Question 2"])

    def test_a_checkpoint_takes_no_answer(self):
        card = self.doc[self.doc.index("Checkpoint 1"):self.doc.index("No title")]
        self.assertNotIn("<w:sdt>", card)

    def test_a_box_without_a_title_has_no_band(self):
        before = self.doc[:self.doc.index("No title")]
        self.assertNotIn("<w:tblHeader/>", before[before.rindex("<w:tbl>"):])

    def test_a_title_with_markup_characters_reads_true(self):
        self.assertIn("Mass &amp; length &lt; 2 m</w:t>", self.doc)
        self.assertIn("Mass & length < 2 m", text(self.doc))

    def test_tables_never_touch(self):
        self.assertNotRegex(self.doc, r"</w:tbl>\s*<w:tbl[\s>]")


if __name__ == "__main__":
    unittest.main()
