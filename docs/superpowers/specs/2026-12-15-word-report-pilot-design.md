# The Word handout as the lab report: the PH 212 Lab 1 pilot

Builds D-0225, for one lab. The owner approved the look and the typing from
four samples on 2026-12-15 ("Yes, build it").

## What a group gets

The Word download of PH 212 Lab 1 is the handout and the report in one file.

1. Under the title, a small table: three group members, the date and the Lab
   Instructor, each with a prompt ("Type a name", "Type the date").
2. The website's cards: an orange band for a question, a dark blue one for a
   box, a green edge for "Things to do", a blue one for a tip. Each label has
   one highlighted space on both sides. A card that runs onto the next page
   repeats its band there.
3. A gray answer box, one for each lettered part, or one at the end of a
   question without parts, with "Type your answer here". The questions that
   ask for a plot say "Paste your plot here" (Questions 8, 10, 12), and
   Question 2 gets a second box, "Paste your diagram here", under its typed
   answer: 22 boxes for 16 questions. `tools/answer-prompts.json` holds the
   words and lists those questions by id.
4. The handout's words, equations and question numbers, unchanged (D-0168).

The web page, the HTML and the PDF do not change. Nor do the other 18
handouts' Word files: the owner checks this one in Word and Google Docs and
tries it with a few TAs first.

## How typing works

Each prompt is a Word content control, with its words stored in the file as
Word stores its own, so that it clears when someone types. It is set to
remove itself at the first keystroke, with Word's own frame off. What the
owner found in the samples, and why:

| Sample | He saw | Cause |
|---|---|---|
| 1 | the prompt had to be deleted by hand | most likely the prompt's words were not stored in the file; not reproduced here |
| 2 | "Answer 1" labels in the boxes | students would delete them; dropped |
| 3 | a second box while typing; a copied answer pasted as a second box | the control stayed after typing |
| 4 | approved | the control removes itself |

Each box is a one-cell table. A bordered paragraph split in two when a
student pressed Enter twice and then Backspace (the owner, 2026-12-17):
Word's Backspace on an empty indented line moves the indent first, and a
line with another indent draws its own border. A cell cannot split.

Costs: an answer typed and then emptied leaves an empty box, with no prompt.
Word does not always keep an answer space on the page of the line before
it: in this build Question 6's part b, after its Tip, starts page 6
alone. Students' answers move every page break, so nothing more is done.
Google Docs has no such control, so there the prompt is plain text that a
student selects and types over.

## How it is built

- `tools/downloads.py` names the pilot in `REPORTS`. Those labs' Word files
  get `-M report=true`; when every lab is in, the list and the old box go.
- `tools/filters/questions.lua` still numbers and checks every question. For
  a report it hands the card on, its label and number as attributes.
- `tools/filters/report.lua` runs last and draws the cards, the name lines,
  the line under them on the Tab key (D-0230) and the answer spaces, colours
  from `themes/modern.css`.
- `downloads.report_parts()` finishes the file: the stored prompts, their
  style, and each question's last line kept with its answer space.

## Not in the pilot

- D-0076's AI-use slot: it appears only when its words file exists, and no
  words have been written or approved.
- The other 18 handouts.

## Ruled out

- "Type or paste your answer here": the owner, 2026-12-17, "No. Absolutely
  not. That reads like a tongue-in-cheek dig at students using AI."

## Tests

In the built Word file: one answer space per part or question, two for
Question 2, named for it, in order and inside its card; the listed
questions' prompts, and every listed id a question without parts; the name, date and Lab Instructor lines once, then the Tab line once (D-0230); each control
stores its prompt, removes itself and shows no frame; the bands and edges in
the theme's colours; the words otherwise the page's. No other handout's Word
file, and no page, HTML or PDF, has a prompt. What Word does on typing is
checked by hand in Word, since CI has none.
