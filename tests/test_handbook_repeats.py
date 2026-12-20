"""The handbook repeats check (D-0228): in each course one lab holds a Lab
Handbook section in full, and later labs link to it.

`FULL` names that lab; `HANDBOOK_ONLY` names the sections no lab holds, which
any lab may link to (D-0233); `EXCEPTIONS` names the known repeats and
mismatches.
Spec: docs/superpowers/specs/2026-12-15-handbook-repeats-check.md. It matches
words, so a reworded copy passes; review covers that.
"""

import functools
import json
import os
import re
import subprocess
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "tools"))
import render  # noqa: E402

PANDOC = os.environ.get("PANDOC", "pandoc")
HANDBOOK = "ph21x-lab-handbook"
FLOOR = 6   # words: a shorter handbook sentence may appear anywhere

# (course, handbook section): the lab that holds the section word for word.
FULL = {
    ("PH211", "plot-elements"): "ph211-motion-graphs-handout",
    ("PH211", "linearization"): "ph211-motion-graphs-handout",
    ("PH211", "what-is-uncertainty"): "ph211-projectile-time-of-flight-handout",
    ("PH211", "sources-of-uncertainty"): "ph211-projectile-time-of-flight-handout",
    ("PH211", "do-two-results-agree"): "ph211-projectile-time-of-flight-handout",
    ("PH211", "uncertainty-in-a-slope"): "ph211-acceleration-on-a-ramp-handout",
    ("PH211", "predictions-hypotheses-models"): "ph211-projectile-landing-distance-handout",
    ("PH211", "graphical-analysis-tips"): "ph211-acceleration-on-a-ramp-handout",
    ("PH211", "variables-and-parameters"): "ph211-acceleration-on-a-ramp-handout",
    ("PH212", "plot-elements"): "ph212-pendulum-period-handout",
    ("PH212", "linearization"): "ph212-pendulum-period-handout",
    ("PH212", "what-is-uncertainty"): "ph212-pendulum-period-handout",
    ("PH212", "sources-of-uncertainty"): "ph212-pendulum-period-handout",
    ("PH212", "do-two-results-agree"): "ph212-pendulum-period-handout",
    ("PH212", "uncertainty-in-a-calculated-quantity"): "ph212-standing-waves-handout",
    ("PH212", "uncertainty-in-a-slope"): "ph212-moment-of-inertia-handout",
    ("PH213", "plot-elements"): "ph213-electrostatic-force-handout",
    ("PH213", "linearization"): "ph213-electrostatic-force-handout",
    ("PH213", "what-is-uncertainty"): "ph213-electrostatic-force-handout",
    ("PH213", "sources-of-uncertainty"): "ph213-cathode-ray-tube-handout",
    ("PH213", "do-two-results-agree"): "ph213-cathode-ray-tube-handout",
    ("PH213", "uncertainty-in-a-calculated-quantity"): "ph213-electric-fields-handout",
    ("PH213", "uncertainty-in-a-slope"): "ph213-resistance-handout",
    ("PH213", "variables-and-parameters"): "ph213-capstone-handout",
}

# Sections the handbook alone holds (D-0233): labs may link, never repeat.
HANDBOOK_ONLY = {"why-compare-results-this-way"}

# (handout, section): "pending", waiting for its course's review, or the
# number of the ruling that keeps it. An entry that is no longer needed fails.
EXCEPTIONS = {(doc_id, section): "pending" for doc_id, sections in {
    "ph211-motion-graphs-handout": ["plot-elements"],
    "ph211-projectile-landing-distance-handout": ["sources-of-uncertainty"],
    "ph211-acceleration-on-a-ramp-handout": ["predictions-hypotheses-models"],
    "ph212-pendulum-period-handout": ["plot-elements"],
    **dict.fromkeys(["ph212-pendulum-revisited-handout", "ph212-moment-of-inertia-handout",
                     "ph212-spring-oscillations-handout", "ph212-standing-waves-handout",
                     "ph212-capstone-handout"],
                    ["plot-elements", "linearization"]),
    **dict.fromkeys(["ph213-electrostatic-force-handout", "ph213-cathode-ray-tube-handout",
                     "ph213-electric-fields-handout", "ph213-resistance-handout",
                     "ph213-current-and-voltage-handout"],
                    ["plot-elements", "linearization"]),
    "ph213-capstone-handout": ["plot-elements", "linearization", "variables-and-parameters"],
}.items() for section in sections}
# Its short "two main kinds of uncertainty" paragraph stays.
EXCEPTIONS["ph213-electrostatic-force-handout", "sources-of-uncertainty"] = "instructor ledger 67"


def words(text):
    return " ".join(re.findall(r"[^\W_]+", text.lower()))


@functools.lru_cache(maxsize=None)
def parse(markdown):
    """(blocks, links) of a source: each block's plain text in order, a
    heading as (level, identifier, text), and every link target."""
    doc = json.loads(subprocess.run([PANDOC, "-f", render.FROM, "-t", "json"], input=markdown,
                                    capture_output=True, check=True, encoding="utf-8").stdout)
    blocks, links = [], []

    def text(node):
        if isinstance(node, list):
            return "".join(map(text, node))
        if not isinstance(node, dict):
            return ""
        kind, c = node["t"], node.get("c")
        if kind == "Str":
            return c
        if kind in ("Space", "SoftBreak", "LineBreak"):
            return " "
        if kind in ("Math", "Code"):
            return c[1]
        if kind == "Link":
            links.append(c[2][0])
        if kind == "Note":
            walk(c)
        if kind in ("Image", "Note", "RawInline"):
            return ""
        return text(c[1] if kind in ("Link", "Span", "Quoted", "Cite") else c)

    def walk(node):
        if isinstance(node, list):
            for n in node:
                walk(n)
        elif isinstance(node, dict):
            if node.get("t") in ("Para", "Plain"):
                blocks.append(text(node["c"]))
            elif node.get("t") == "Header":
                blocks.append((node["c"][0], node["c"][1][0], text(node["c"][2])))
            else:
                walk(node.get("c"))

    walk(doc["blocks"])
    return blocks, links


def handbook_sections(markdown):
    """{section identifier: [sentence]} for each level 2 heading."""
    sections, here = {}, None
    for block in parse(markdown)[0]:
        if isinstance(block, tuple):
            if block[0] == 2:
                here = sections.setdefault(block[1], [])
                continue
            block = block[2]
        if here is not None:
            here += [s for s in re.split(r"(?:(?<=[.?!])|(?<=[.?!]\)))\s+(?=[A-Z“(])", block) if words(s)]
    return sections


def problems(handbook, handouts, full, exceptions, only=()):
    """Every break of D-0228, one sentence each. `handouts` is
    {id: (course, sequence, markdown)}; `only` is HANDBOOK_ONLY."""
    sections = handbook_sections(handbook)
    found, needed = [], set()
    read = {}
    for doc_id, (_, _, markdown) in handouts.items():
        blocks, links = parse(markdown)
        held = [" " + words(b[2] if isinstance(b, tuple) else b) + " " for b in blocks]
        read[doc_id] = (held, [t.split("#", 1)[1] for t in links if t.startswith(HANDBOOK + "#")])

    for (course, section), doc_id in full.items():
        if section not in sections or doc_id not in handouts or handouts[doc_id][0] != course:
            found.append(f"FULL names {doc_id} for {course} {section}, which is not a {course} handout "
                         "and a handbook section")

    for section in only:
        if section not in sections or any(s == section for _, s in full):
            found.append(f"HANDBOOK_ONLY names {section}, which is not a handbook section that no lab holds")

    for doc_id, (course, sequence, _) in handouts.items():
        held, links = read[doc_id]
        for section, sentences in sections.items():
            has = {s for s in sentences if any(f" {words(s)} " in h for h in held)}
            if full.get((course, section)) == doc_id:
                wrong = [f"{doc_id} should hold the handbook's {section} in full, and lacks: {s}"
                         for s in sentences if s not in has]
            else:
                wrong = [f"{doc_id} repeats the handbook's {section} (link to it instead): {s}"
                         for s in sentences if s in has and len(words(s).split()) >= FLOOR]
            if wrong and (doc_id, section) in exceptions:
                needed.add((doc_id, section))
            else:
                found += wrong
        for section in dict.fromkeys(links):
            if section in only:
                continue
            first = full.get((course, section))
            if first not in handouts:
                found.append(f"{doc_id} links to the handbook's {section}, which no {course} lab holds in full")
            elif handouts[first][1] > sequence:
                found.append(f"{doc_id} links to the handbook's {section} before {first} explains it")

    found += [f"EXCEPTIONS lists {doc_id} {section}, which no longer needs it; delete the entry"
              for doc_id, section in exceptions if (doc_id, section) not in needed]
    return found


class Handouts(unittest.TestCase):

    def test_no_handout_repeats_the_handbook(self):
        docs = render.converted_documents()
        source = {i: Path(d["path"]).read_text(encoding="utf-8") for i, d in docs.items()}
        handouts = {i: (d["meta"]["course"], int(d["meta"]["sequence"]), source[i])
                    for i, d in docs.items() if i.endswith("-handout")}
        found = problems(source[HANDBOOK], handouts, FULL, EXCEPTIONS, HANDBOOK_ONLY)
        self.assertEqual(found, [], "\n" + "\n".join(found))

    def test_lab_order_is_the_course_pages_order(self):
        # The check orders labs by `sequence`; the site orders them by
        # site/courses.md, so a reorder has to reach both.
        order = {i: (d["meta"]["course"], str(d["meta"]["sequence"]))
                 for i, d in render.converted_documents().items() if i.endswith("-handout")}
        listed = {lab["document"]: (course["code"].replace(" ", ""), lab["number"])
                  for course in render.courses_meta()["courses"]
                  for lab in course.get("labs") or [] if lab.get("document")}
        self.assertEqual(order, listed)


class Rules(unittest.TestCase):
    """Each rule on a made-up handbook and handouts."""

    BOOK = ("# Book\n\nIntroduction that no handout has to carry at all.\n\n"
            "## Plots {#plots}\n\n- Always label *both* axes with their units.\n- Use scatter plots.\n\n"
            "## Lines {#lines}\n\nA straight line has one slope and one intercept. "
            "(It may also be perfectly flat.) For example, $y = 2x + 1$ has a slope of two.\n")
    PLOTS = "> Always label both axes, with their **units**. Use scatter plots.\n"
    LINK = f"See [plots]({HANDBOOK}#plots).\n"
    FULL = {("PH1", "plots"): "a"}

    def check(self, a=PLOTS, b=LINK, full=None, exceptions=(), order=(1, 2), courses=("PH1", "PH1"),
              only=()):
        return problems(self.BOOK, {"a": (courses[0], order[0], a), "b": (courses[1], order[1], b)},
                        full or self.FULL, dict.fromkeys(exceptions, "pending"), only)

    def one(self, found, *parts):
        self.assertEqual(len(found), 1, found)
        for part in parts:
            self.assertIn(part, found[0])

    def test_full_copy_then_a_link_passes(self):
        self.assertEqual(self.check(), [])

    def test_changed_word_in_the_full_copy_fails(self):
        self.one(self.check(a=self.PLOTS.replace("both", "the")), "a should hold", "plots", "label both axes")

    def test_short_sentence_missing_from_the_full_copy_fails(self):
        self.one(self.check(a=self.PLOTS.replace("Use scatter plots.", "")), "a should hold", "Use scatter plots.")

    def test_repeat_in_a_later_lab_fails(self):
        self.one(self.check(b=self.PLOTS), "b repeats", "plots", "label both axes")

    def test_repeat_in_an_earlier_lab_fails(self):
        self.one(self.check(a=self.PLOTS, b=self.PLOTS, full={("PH1", "plots"): "b"}), "a repeats")

    def test_repeat_of_a_section_no_lab_holds_fails(self):
        self.one(self.check(b="A straight line has one slope and one intercept.\n"), "b repeats", "lines")

    def test_one_sentence_out_of_a_paragraph_fails(self):
        self.one(self.check(b="For example, $y = 2x + 1$ has a slope of two.\n"), "b repeats", "lines", ": For example")

    def test_repeat_and_link_in_a_footnote_fail(self):
        note = f"Text.[^1]\n\n[^1]: Always label both axes with their units. [Lines]({HANDBOOK}#lines)\n"
        found = self.check(b=note)
        self.assertEqual([f.split()[1] for f in found], ["repeats", "links"], found)

    def test_link_to_the_labs_own_full_copy_passes(self):
        self.assertEqual(self.check(a=self.PLOTS + "\n" + self.LINK), [])

    def test_phrase_under_the_floor_passes(self):
        self.assertEqual(self.check(b="Use scatter plots.\n"), [])

    def test_link_before_the_full_copy_fails(self):
        self.one(self.check(a=self.LINK, b=self.PLOTS, full={("PH1", "plots"): "b"}), "a links", "before b")

    def test_two_labs_swapped_fails(self):
        self.one(self.check(order=(2, 1)), "b links", "before a")

    def test_link_to_a_section_no_lab_holds_fails(self):
        self.one(self.check(b=f"[lines]({HANDBOOK}#lines)\n"), "b links", "no PH1 lab")

    def test_handbook_only_section_may_be_linked_never_repeated(self):
        link = f"[lines]({HANDBOOK}#lines)\n"
        self.assertEqual(self.check(b=link, only={"lines"}), [])
        self.one(self.check(b="A straight line has one slope and one intercept.\n", only={"lines"}), "b repeats")

    def test_handbook_only_row_that_is_wrong_fails(self):
        self.one(self.check(only={"line"}), "HANDBOOK_ONLY names line")
        self.one(self.check(only={"plots"}), "HANDBOOK_ONLY names plots")

    def test_exception_is_allowed_then_stale(self):
        self.assertEqual(self.check(b=self.PLOTS, exceptions=[("b", "plots")]), [])
        self.one(self.check(exceptions=[("b", "plots")]), "EXCEPTIONS", "b plots")

    def test_each_course_has_its_own_full_copy(self):
        both = {("PH1", "plots"): "a", ("PH2", "plots"): "b"}
        self.assertEqual(self.check(b=self.PLOTS, full=both, courses=("PH1", "PH2")), [])

    def test_full_row_that_names_nothing_fails(self):
        for row in ({("PH1", "plot"): "a"}, {("PH1", "lines"): "c"}, {("PH2", "lines"): "a"}):
            with self.subTest(row=row):
                found = self.check(full={**self.FULL, **row})
                self.assertIn("FULL names", found[0])


if __name__ == "__main__":
    unittest.main()
