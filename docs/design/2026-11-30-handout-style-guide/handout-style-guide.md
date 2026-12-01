---
title: "Lab Handout Style Guide"
---

# Lab Handout Style Guide

### For anyone who writes or edits a lab handout in the Physics Lab Library {.unlisted}

**A handout is one Markdown file. The library builds everything a reader sees
from it: the web page and the Word, PDF, HTML and Markdown downloads. This
guide says what goes in that file and what each reader then sees.**

Each rule is marked. A rule with no mark is how the library works today, with
the decision that set it. A rule marked [Proposed]{.proposed} is new: it is
offered for ruling and binds nothing until it is ruled.

## Principles {#principles}

### One cue, one meaning {#one-cue}

Every visual cue in a handout means exactly one thing, so a reader never has
to guess. A graded question is a labelled block, so bold is free to mean
emphasis (ledger 29). A round bullet is something to do; an arrow is a hint.
Light, consistent cueing helps readers; heavy cueing helps no more than none
(docs/presentation-evidence.md, source 2).

### Mark what it is, not how it looks {#structure-not-settings}

The source says what a passage *is*: a question, a hint, a box, a heading.
It never says how big, how indented or which font. Those come from the
theme, so every handout looks the same and a change of look reaches every
lab at once. The old Word settings (fonts, points, indents) were tuned to a
printed page; on a screen the display decides them, held to WCAG 2.2 SC
1.4.8 (docs/presentation-evidence.md).

### Every reader, every format {#every-reader}

A handout is read on a laptop, on a phone, on paper and by a screen reader.
A rule that works for one and fails another is not a rule here. Colour never
carries meaning alone: a checkpoint is told from a question by its label
word, not its colour (themes/modern.css).

### Words change only by ruling {#ruled-words}

A converted handout's words are its original's, proven by the word check. A
change to what a student reads is a declared, ruled passage, never folded
into a format change (D-0168, D-0195). This guide governs markup and look;
it changes no handout's words.

## Anatomy of a handout {#anatomy}

### Title and course line {#title}

The title is the file's one `#` heading, "Lab N – Title" or "Capstone –
Title", as every handout in the library writes it. The line under it names the course at the next level
down, and the page draws it as a quiet line with a rule beneath, not as a
section heading (themes/modern.css, "course line").

```markdown
# Lab 3 – Uncertainty

### PH211 – General Physics with Calculus
```

### The opening, in order {#opening}

[Proposed]{.proposed} Every handout opens with the same four parts, in this
order, so a student who has done one lab knows where to look in the next:

1.  **Experimental goal:** one bold sentence.
2.  **Learning Objectives:** a heading, the learning goal, then a numbered
    list of objectives.
3.  **Equipment:** a heading and a round-bullet list (`::: action`).
4.  The parts of the lab.

PH 211 Lab 3 already opens this way; the proposal makes its order the rule.

### Parts and weeks {#parts}

Each part of the lab is a section heading, "Part 1: …". Where the lab
allows it, the parts follow one order: create a model, plan the experiment,
collect data, analyze the data, draw conclusions
(docs/presentation-evidence.md).

A lab that runs more than one week puts each week one level above its parts,
so a part stays under its week for a screen reader as well as for the eye:
a week is `##`, its parts `###`, and their subsections `####` (D-0120). A
one-week lab's parts are `##`.

[Proposed]{.proposed} Never skip a heading level for its look. A heading's
level says where it sits in the outline; the page sets its size (WCAG
1.3.1).

## The blocks {#blocks}

A block is a fenced passage, `::: name` to `:::`, that tells the build what
kind of passage it holds. These are all of them (docs/conversion-spec.md).

### Question {#question}

**Use it for** anything a student must include in the lab report: a question
to answer, data, a plot, a drawing.

**Write** `::: {.question #<lab>:<descriptor>}`. The id names the question,
never its number: the number is counted when the page is built, in order
down the page, so moving a question renumbers the lab safely (ledger 14).
`.restart` starts the count again where a new week does (D-0112). The block
must open with a paragraph, the question's stem; its parts follow as a
lettered list.

**The reader sees** a block labelled "Question N" with a Beaver Orange rule
down its left; in Word, the same as a one-cell shaded table (D-0082). The
build removes bold inside it: the block itself marks it as graded (ledger
29).

::: {.question #style-guide:question-example}
**Discuss with your lab partners how each of you would determine the height
of this ball. (For example, which part of the ball do you measure to?) Come
to a consensus on how you should do this. What did you decide, and why did
you choose this method?**
:::

*Example: PH 211 Lab 3's first question, as the page shows it.*

### Checkpoint {#checkpoint}

**Use it for** a numbered item a student does or shows but does not answer
in the report.

**Write** `::: {.checkpoint #<lab>:<descriptor>}`.

**The reader sees** "Checkpoint N" on its own count, in the same block as a
question in Candela with a Luminance rule; the questions keep their own
numbers (D-0110, D-0115).

::: {.checkpoint #style-guide:checkpoint-example}
Show your setup to your TA before you collect data.
:::

*Example: made up for this guide.*

### Things to do {#action}

**Use it for** steps a student carries out, and for the equipment list.

**Write** a bullet list inside `::: action`.

**The reader sees** a round bullet (themes/modern.css).

::: action
- An inclined metal ramp
- A metal ball
- Landing pad
:::

*Example: the start of PH 211 Lab 3's equipment list.*

### Hints and tips {#hint}

**Use it for** advice a student may use and need not act on.

**Write** a bullet list inside `::: hint`.

**The reader sees** an arrow beside a thin rule, so a hint never reads as a
step.

::: hint
- One way of quantifying the *uncertainty* in your measurement is by taking
  it as half of the range between these two estimates.
:::

*Example: a hint from PH 211 Lab 3, shown here without the bold its
original sets.*

### Box {#box}

**Use it for** a key idea a student will come back to: a definition, a
method, a safety note.

**Write** `::: box`. A box opens with its title as a heading.
[Proposed]{.proposed} The title is one level below the section the box
sits in, as in PH 211 Lab 3; a box that only holds a warning needs none.

**The reader sees** a bordered, tinted panel. Its words are on the page, so
a box carries no alt text: alt text that repeats them would be read twice
(D-0120).

::: box
#### What is Uncertainty?

*Uncertainty* is the acknowledgement that we cannot measure things exactly,
and so any conclusion based on measurements will always include a range of
possible answers.
:::

*Example: the opening of PH 211 Lab 3's first box.*

### Report item {#report-item}

**Use it for** something the report must contain that is not a numbered
question, such as the list of what a report includes.

**Write** `::: report-item`. Nothing numbers it.

**The reader sees** it as written, with no box (docs/conversion-spec.md,
S11).

### Ordered lists {#numbered}

**Use them for** learning objectives and procedures.
[Proposed]{.proposed} A procedure's steps are never bold: bold steps read
as graded.

**Write** a plain numbered list, outside any block.

## Text {#text}

### Bold and italics {#emphasis}

A question's text is stored bold, as its original sets it, and the page
removes that bold inside the block (ledger 23, ledger 29). Outside a
question, bold is emphasis.

[Proposed]{.proposed} In a new or ruled passage, bold is for a word or two
that a reader must not miss, never a whole sentence, and never as a sign
that something is graded: the question block says that. Italics name a
term where it is defined, as *uncertainty* is above.

### Equations, symbols and units {#equations}

An equation is TeX between dollar signs, `$A \pm \Delta A$`. The page shows
it as MathML, which a screen reader reads as maths and which needs no script
(D-0040); Word shows an equation. [Proposed]{.proposed} A symbol is typed as itself, never drawn as a
picture.

[Proposed]{.proposed} A value and its unit are separated by a space,
"2.45 s"; a value with its uncertainty is written "2.45 s ± 0.03 s", as PH
211 Lab 3 writes it.

### Dashes {#dashes}

Titles take an en dash, "Lab 3 – Uncertainty". The library's
own wording carries no em dash: a check on every build fails on one, and a
converted handout keeps whatever its original holds until its first ruled
change (D-0103, D-0195).

### Links {#links}

A link's words say where it goes, so it makes sense read alone (WCAG
2.4.4). A link to a heading in the same handout points at that heading's
id.

## Pictures, figures and tables {#media}

### Pictures {#pictures}

Every picture has alt text that tells a reader who cannot see it what they
need from it. A converted picture keeps its original's alt text word for
word, and its size and crop (D-0118). [Proposed]{.proposed} A new picture's
alt text says what the picture shows that the text does not, in one or two
sentences; a purely decorative picture has empty alt text.

### Drawn figures {#figures}

A figure drawn in Word is redrawn by the build as an inline SVG on the page
and as a picture in Word, with its labels where Word put them (D-0117).
Its background stays white in both colour schemes, so its lines stay
visible (themes/modern.css).

### Tables {#tables}

A table is drawn as a thin full grid in Rogue Wave, so a fill-in table's
cells read as cells on the page, in print and in Word (D-0130). A table
wider than the column scrolls on its own; the page never scrolls sideways.

## The look {#look}

The look is the library's modern theme, in the OSU palette. A writer never
sets any of it; it is here so a reviewer knows what to expect.

### Type {#type}

| Element | Size | Notes |
|---|---|---|
| Body | 17 px, line height 1.6 | Open Sans, served by the library itself (D-0039) |
| Title | 2rem | Star Canvas, bold |
| Section heading | 1.35rem | |
| Subsection | 1.1rem | |
| Fourth level | 1rem | Under the subsection at every width (D-0120) |
| Line length | at most 68 characters | Left aligned, never justified |

On a screen 90rem wide or more the type grows to 19 px; the line keeps its
68 characters (themes/modern.css).

### Colour {#colour}

| Role | Light | Dark | Contrast |
|---|---|---|---|
| Body text | Paddletail Black on white | near-white on near-black | |
| Headings | Star Canvas | Seafoam | 11.8:1 on white; 14.5:1 on black |
| Accent: a question's rule | Beaver Orange | Beaver Orange | Accents only, never text |
| Quiet text: labels | Rogue Wave | Moondust | 8.9:1 on white |
| Checkpoint | Candela fill, Luminance rule | dark tint, Luminance rule | Black on Candela 14.6:1 |

Colours come from the OSU palette (OSU-branding). Beaver Orange on white is
4.56:1, which passes for text by too little to rely on, so it is used for
rules and buttons, never for words. Secondary colours are used sparingly and
never as a page's main colour; the palette allows no tints or shades.

### Print {#print}

The PDF download is the page printed on Letter paper with 0.75 inch
margins, "Department of Physics, Oregon State University" at the foot of
every page and "Page N of M" beside it. A question, checkpoint, box or
figure is kept whole on one page where it fits, and a heading is kept with
what follows it (site/site.css, themes/modern.css).

## Before a handout ships {#checklist}

::: action
- The title is "Lab N – Title", with the course line under it.
- Every graded item is a `::: question` with an id that names it.
- Bullets match their meaning: `::: action` to do, `::: hint` to consider.
- Headings follow the outline; none is chosen for its size.
- Every picture has alt text; a decorative one has empty alt text.
- Every equation is TeX between dollar signs.
- Every link's words say where it goes.
- The page, the Word download and the PDF have each been opened and read.
:::
