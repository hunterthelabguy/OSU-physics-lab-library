# Handout style guide, 2026-11-30 (showcase)

A new Lab Handout Style Guide for the library, written from what the
library does today (`themes/modern.css`, `docs/conversion-spec.md`, the
ledgers) and the OSU palette. It is not a copy of the 2024 Word guide, and
it quotes nothing from it. Made on the showcase branch
`showcase/2026-11-30-style-guide` under `/perturb`: material to mine, not
a ruling. Nothing here is published, since neither `_quarto.yml` nor
`tools/quarto_build.py` names this folder.

| File | What it is |
|---|---|
| `handout-style-guide.md` | The source, in the handouts' own markup, so its examples are real question, checkpoint, action, hint and box blocks |
| `handout-style-guide.docx` | The review copy. Built with the handouts' `tools/reference.docx` and question boxes. Word asks to update the contents list on opening (say yes); its Navigation Pane (View, Navigation Pane) shows the same headings as a left sidebar. Google Docs shows no contents list until one is inserted there |
| `handout-style-guide.html` | One self-contained page: the OSU header, the handout theme, and the sticky contents column on the left (`tools/filters/contents.lua`, `site/contents.js`). Its header links point at the production library |
| `box-options.md`, `box-options.html`, `options.css` | Three color-coding and box options for the owner's ruling (2026-12-03): edge-only, pale fill per type, and a colored label band, each with the Tip box (ruled "Yes, (c)") and the box spacing fix. Palette values at full strength only |
| `lab3-option-c.html`, `lab3-option-c2.html` | PH 211 Lab 3's page (51% of its words inside blocks) in option C and in the two-level C (bands on questions, checkpoints and boxes; Tip with option A's edge; things to do as plain bullets), built from the lab's own source and media as its HTML download is (2026-12-03) |
| `lab3-option-d.html`, `lab2-option-c.html`, `lab2-option-d.html` | Option D, colored tabs (2026-12-03): questions, checkpoints and boxes are banded cards; a tip and a things-to-do list keep their own color as a 4px edge and a small label tab; a block inside another block never becomes a card. PH 211 Lab 2 (9 nested blocks) in C and D. Options C and D also indent lists from the text edge |
| `build.py` | Rebuilds them all: `python docs/design/2026-11-30-handout-style-guide/build.py`, with `PANDOC` set as for the build |
| `guide.lua`, `guide.css` | The guide's own marks: the "Proposed" label, code, Word's title and contents list |

Rules marked **Proposed** are new and bind nothing until ruled. Every other
rule names the decision or file it comes from.

To view the HTML, open it in a browser, or serve the repo root
(`python -m http.server <port> --directory <repo>`) and open
`docs/design/2026-11-30-handout-style-guide/handout-style-guide.html`.
