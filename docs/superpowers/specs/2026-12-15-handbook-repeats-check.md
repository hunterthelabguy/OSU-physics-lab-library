# The handbook repeats check

2026-12-15. Ruled as D-0228 and built in the same PR.

## What it protects

The owner's rule, 2026-12-09: in each course, a Lab Handbook passage is
explained in full the first time a handout uses it, and after that the
handout links to the handbook. They asked for "a deterministic check" so that
"when later revisions and potential reordering come around, we can be fully
confident that we're not missing anything."

## What the check does

One new test file, `tests/test_handbook_repeats.py`, run by the `verify` job
with the other tests. It reads the Markdown sources through Pandoc's parse,
with no build. Lab order comes from each handout's own `course` and
`sequence`. Text is compared word for word, ignoring case, punctuation and
markup. It fails when:

1. **The full copy is missing or has drifted.** A table in the test names,
   for each course and handbook section, the one lab that holds it in full.
   That lab must hold every sentence of the section as the handbook has it.
2. **A passage is repeated.** Any other handout in that course holds a
   handbook sentence of six words or more.
3. **A link comes too early.** A handout links to a handbook section before
   the lab that holds it in full. Reordering labs trips this one.
4. **An exception is stale.** A listed exception is no longer needed.

Each failure names the handout, the section and the sentence.

Added in the build: the site's course pages take their lab order from
`site/courses.md`, and nothing tied that to `sequence`. A second test holds
the two equal, so a reorder made in one place alone fails.

**Exceptions.** One table, keyed by handout and section. Each entry is either
`pending`, a known repeat or mismatch waiting for its course's review, or the
number of the ruling that keeps it. Rule 4 means the list can only shrink
unless someone adds to it in a diff the owner sees.

## Tried on main, 2026-12-15

A prototype of rules 1 and 2 read all 19 handouts at `6e01a42`, with the
six-word floor:

| Course | Later repeats (handout and section) | Full copies not yet word for word |
|---|---|---|
| PH 211 | 2 | 3 |
| PH 212 | 20 | 2 |
| PH 213 | 15 | 4 |

So the check would start green with 46 `pending` entries, and each course's
review removes its own. Lowering the floor to four words found no further
handout or section.

The two PH 211 repeats were not on the handout evaluation's lists: Lab 4's
main text lists the sources of uncertainty (its Part 4 refers to "item f)" of
that list), and Lab 5's restates what a hypothesis is. Both wait for PH 211's
review as `pending`.

No PH 211 handout links to a section before the lab that explains it. PH 212
and PH 213 have no handbook links yet.

## What it cannot see

- **Reworded copies.** PH 212 Lab 1's "Not connect the data points with
  lines" does not match the handbook's "Do not connect...". Fuzzy matching
  would catch it and also raise false alarms, so review covers this: the PR
  checklist line the owner already ruled, "does this change restate a
  handbook passage without the marker?", becomes "does this change restate a
  handbook passage in other words?".
- **Changes inside a `pending` entry.** An entry covers its whole handout and
  section, so a full copy listed as `pending` can drift further unseen until
  its course's review removes the entry.
- **Order, signs and additions in a full copy.** Every handbook sentence must
  be there, but words added to one, sentences reordered, or a plus sign
  changed to a minus all pass.
- **Unusual markup.** A sentence split over two paragraphs, or a handbook link
  written as a full web address, is not recognized. No handout has either.
- **A use with no link.** A lab can ask for a linearized plot and neither
  explain nor link. No text match shows that.

## One change from the rule as ruled

The 2026-12-09 ruling has the full copies marked in the handouts. This draft
marks nothing there. The table in the test says the same thing, the text
itself proves it, and 19 handouts stay free of a marker that only a machine
reads. The cost: someone editing a full copy sees no warning in the file, and
learns of it when the check fails.

## Tests of the check

On made-up handouts and a made-up handbook, one case each: all correct
passes; a changed word in the full copy; a repeat in a later lab; a repeat in
an earlier lab; a link before the full copy; two labs swapped; a stale
exception; a short phrase under the floor that must not fail; the same text
in two different courses, which must not fail.

## Out of scope

Any handout or handbook wording. Sections the owner may add to the handbook
join the check by their heading, plus one table row per course.
