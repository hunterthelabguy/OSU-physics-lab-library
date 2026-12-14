# Action blocks by meaning, not by bullet (ruled, 2026-12-03)

Status: ruled. Ledger entry: D-0211 in `DECISIONS.md`, promoted with this
table as drafted ("Promote as proposed", the owner, 2026-12-03). Built
2026-12-14 in one PR for all 20 files (D-0222). D-0212 (ruled the same day) settles item 1 under "Open, before
building" and amends the rule for equipment lists: plain lists draw an en
dash, steps the browser's disc, and the 21 equipment lists become
`::: equipment`, shown as one wrapped run. Where this spec and D-0212
differ, D-0212 wins. D-0215 adds PH 213 Lab 6 (merged after the count,
#61): its 23 rows are the last table below, and its 5 Appendix C lists
are equipment, so D-0212's 21 becomes 26. It also corrects item 5 under
"Open, before building": the PH 213 legend is in Lab 1
(`ph213-data-analysis-handout`, `sequence: 1`), not Lab 2.

## What went wrong

The owner, 2026-12-03, reviewing option D of the style guide showcase
(`showcase/2026-11-30-style-guide`): "The equipment list is not a "THING TO
DO" and yet again, I say Question 14 does not need its bulleted items to be
listed as a THING TO DO either. Those are questions to answer, not things to
do. Rather than hot fixing just that and moving on, tell me what gave you
the impression that section needed a nested THING TO DO block so we can fix
that at the source."

The chain:

1. **The originals' legend.** PH 211 Lab 1's legend box: "Items with a
   round bullet are action items you'll need to do to progress through the
   lab." PH 212 Lab 1 and PH 213 Lab 2 carry a variant: "Bulleted items are
   activities or tasks you'll need to do to answer questions."
2. **Ledger 19 took the legend at its word.** "Handout blocks follow the
   glyph the reader sees. Round bullets are actions, arrows are hints, per
   the handout's own legend." `docs/conversion-spec.md`, "Handout
   conventions": "`::: action` wraps a list of round-bullet items." So every
   round-bullet list became `::: action` by its glyph, unread.
3. **The originals do not keep their legend.** Their authors used the round
   bullet as Word's default bullet: equipment lists, reflection prompts,
   reference lists and real steps alike. 129 `::: action` blocks in all.
4. **The site never showed the meaning.** `.action` drew only a round
   bullet, as the original did, so the gap could not be seen.
5. **The showcase turned the glyph into a claim.** Its options C and D
   labelled `.action` "Things to do", from the class name and the legend,
   without reading the blocks; its draft style guide says `::: action` is
   for "steps a student carries out, and for the equipment list". That
   label is what showed the owner the gap.

So `.action` today means "Word drew a round bullet here", not "the student
does this". The fix is at step 2.

## Proposal

- A list is `::: action` only when it is steps the student carries out in
  the lab. Every other round-bullet list becomes a plain Markdown list.
- **By rule (35):** a list under an Equipment heading (21) and a list
  directly inside a question (14) become plain lists. The heading or the
  question's own label already says what they are. Four of the 14 are
  instructions, not prompts ("Create a scatter plot ..."); they become plain
  too, since the question block already says the student must do them.
  They are marked in the table.
- **Read one by one (94):** 31 steps stay `::: action`; 60 become plain
  lists; 3 are the legend's own example item and stay `::: action`, since
  the legend describes that block.
- **Markup only.** No word, bold or number changes: `tools/check_unchanged.py`
  and `tools/check_numbers.py` do not read block classes, and no tool does
  (only three made-up test fixtures name `action`). All 20 files'
  changes land in one PR (D-0222, amending D-0211 (4)).

## Open, before building

1. **The legend's words.** A plain list still draws a round bullet, which
   the legend says means an action. Either the theme draws plain lists
   with another marker, or the legend sentence changes by a ruled passage
   (D-0168). The words are the originals', so this is the owner's call.
2. **Repeated lists.** 49 of the 60 plain-list rows are five lists
   repeated across handouts and the Lab Handbook: why linearize (15),
   the plot requirements (14), linearization background (10), examples of
   assumptions (8) and experiment-design advice (2). Many are appendix
   copies of the handbook's sections (D-0191); each list should take one
   class everywhere it appears.
3. **Word.** A plain list in the Word download draws Pandoc's default
   bullet; not yet compared with the `action` list's look in Word.

## Method

Every `action` Div was read through Pandoc's own parse of each file in
`curriculum/` (Quarto's bundled Pandoc, `render.FROM`), with its ancestors
and the nearest top-level heading before it; source lines were found by
matching each block's first item. The "Proposed" and "Why" columns of the
read rows are Claude's reading, for the owner to rule row by row or by
group. Counted at `origin/main` f5971ad.

## The table

Columns: source line (`file:line` of the first item), where it sits, item
count, first item (cut at 80 characters), proposed class, and why.

### Read one by one (94 blocks)

| # | Source line | Where | Items | First item | Proposed | Why |
|---|---|---|---|---|---|---|
| 1 | `ph211-capstone-handout:67` | Part 0: Review and select an experiment to repeat (top level) | 2 | Look at your submissions for labs 3, 4, 5, and 6. Considering the feedback from … | action | steps in the procedure |
| 2 | `ph211-capstone-handout:76` | Part 0: Review and select an experiment to repeat (top level) | 1 | Use the table below to identify what question you will be trying to answer in th… | action | steps in the procedure |
| 3 | `ph211-capstone-handout:160` | Part 2: Plan the Experiment (in a box) | 4 | To verify or test a relationship between quantities, we usually fit a particular… | plain | background facts inside a box |
| 4 | `ph211-capstone-handout:299` | Required Plot Elements (top level) | 6 | Do not connect the data points with lines. | plain | plot requirements, a reference checklist (one of 14 copies) |
| 5 | `ph211-capstone-handout:312` | Linearization (top level) | 3 | Mathematically, if two variables x and y have a linear relationship, we can expr… | plain | linearization background |
| 6 | `ph211-capstone-handout:326` | Linearization (top level) | 3 | Linear data is typically easier to understand and analyze. | plain | why linearize |
| 7 | `ph211-data-analysis-handout:62` | Importing (top level) | 2 | Copy your group’s data into Excel from the link above. | action | steps in the procedure |
| 8 | `ph211-data-analysis-handout:94` | Part 2: Adding a Trendline (top level) | 2 | Use Excel’s trendline feature to try different fits to the data. | action | steps in the procedure |
| 9 | `ph211-data-analysis-handout:124` | Part 3: Introduction to Linearization (in a box) | 3 | Mathematically, if two variables x and y have a linear relationship, we can expr… | plain | linearization background |
| 10 | `ph211-data-analysis-handout:165` | Part 3: Introduction to Linearization (in a box) | 3 | Linear data is typically easier to understand and analyze. | plain | why linearize |
| 11 | `ph211-data-analysis-handout:197` | Part 4: Collaboration and Linearization Practice (top level) | 1 | Copy the angle and slope data for the entire class into your own Excel spreadshe… | action | steps in the procedure |
| 12 | `ph211-describing-an-experiment-handout:114` | Part 2: Plan the Experiment (top level) | 1 | If your experiment uses the force sensor, refer to the instructions below on how… | action | a pointer to setup instructions below |
| 13 | `ph211-describing-an-experiment-handout:126` | Part 2: Plan the Experiment (top level) | 1 | Create a document that you will share with another lab group. Paste in your answ… | action | steps in the procedure |
| 14 | `ph211-describing-an-experiment-handout:146` | Part 3: Collect Data (top level) | 1 | If necessary, prepare the force sensor as described above. | action | steps in the procedure |
| 15 | `ph211-describing-an-experiment-handout:174` | Part 4: Reproduce Experimental Results (top level) | 1 | Create a report on this experiment including the following: | action | steps in the procedure |
| 16 | `ph211-describing-an-experiment-handout:185` | Part 4: Reproduce Experimental Results (top level) | 1 | Paste this information directly into the shared document you were given. | action | steps in the procedure |
| 17 | `ph211-describing-an-experiment-handout:234` | Required Plot Elements (top level) | 6 | Do not connect the data points with lines. | plain | plot requirements, a reference checklist |
| 18 | `ph211-describing-an-experiment-handout:247` | Linearization (top level) | 3 | Mathematically, if two variables x and y have a linear relationship, we can expr… | plain | linearization background |
| 19 | `ph211-describing-an-experiment-handout:261` | Linearization (top level) | 3 | Linear data is typically easier to understand and analyze. | plain | why linearize |
| 20 | `ph211-designing-an-experiment-handout:76` | Part 0: Getting familiar with new equipment (top level) | 2 | You can run Graphical Analysis in a Chrome browser (only Chrome) or use the app. | plain | facts about the app |
| 21 | `ph211-designing-an-experiment-handout:292` | Required Plot Elements (top level) | 6 | Do not connect the data points with lines. | plain | plot requirements, a reference checklist |
| 22 | `ph211-designing-an-experiment-handout:305` | Linearization (top level) | 3 | Mathematically, if two variables x and y have a linear relationship, we can expr… | plain | linearization background |
| 23 | `ph211-designing-an-experiment-handout:319` | Linearization (top level) | 3 | Linear data is typically easier to understand and analyze. | plain | why linearize |
| 24 | `ph211-hypothesis-testing-handout:232` | Required Plot Elements (top level) | 6 | Do not connect the data points with lines. | plain | plot requirements, a reference checklist |
| 25 | `ph211-hypothesis-testing-handout:245` | Linearization (top level) | 3 | Mathematically, if two variables x and y have a linear relationship, we can expr… | plain | linearization background |
| 26 | `ph211-hypothesis-testing-handout:259` | Linearization (top level) | 3 | Linear data is typically easier to understand and analyze. | plain | why linearize |
| 27 | `ph211-team-building-handout:32` | PH211 – General Physics with Calculus (in a box) | 1 | Items with a round bullet are action items you’ll need to do to progress through… | action (legend) | the legend's own example item |
| 28 | `ph211-team-building-handout:71` | Part 1: Inclusive and Collaborative Lab Environment (top level) | 5 | Recall or imagine a time when you came into a room – maybe a physics class – whe… | action | individual reflection done in the lab before discussion |
| 29 | `ph211-team-building-handout:89` | Part 2: Team Challenge (top level) | 2 | Individually, draw a sketch of how you might build the structure. You’ll include… | action | steps in the procedure |
| 30 | `ph211-team-building-handout:98` | Part 2: Team Challenge (top level) | 1 | Begin building. If you find your plan isn’t working, feel free to change your de… | action | steps in the procedure |
| 31 | `ph211-team-building-handout:124` | Part 3: Presentations (top level) | 3 | What design choices did you make, and why? | plain | prompts for the group's presentation |
| 32 | `ph211-team-building-handout:146` | Part 5: Submit Your Group’s Lab Report & Clean Up (top level) | 1 | Dispose of your structure and any leftover materials. Make sure your lab station… | action | steps in the procedure |
| 33 | `ph211-uncertainty-handout:159` | Part 3: Collect Data (top level) | 2 | Place the provided ball on your track and measure the height of the ball. Make t… | action | steps in the procedure |
| 34 | `ph212-capstone-handout:171` | Models and equations for each phenomenon (top level) | 3 | m is the mass of the object and θ is the angle of the ramp from horizontal. As i… | plain | definitions of the model's symbols |
| 35 | `ph212-capstone-handout:271` | Week 1 (top level) | 4 | The model / equation you were given. | plain | what the Week 1 plan contains |
| 36 | `ph212-capstone-handout:388` | Required Plot Elements (top level) | 6 | Do not connect the data points with lines. | plain | plot requirements, a reference checklist |
| 37 | `ph212-capstone-handout:436` | Linearization (top level) | 3 | Linear data is typically easier to understand and analyze. | plain | why linearize |
| 38 | `ph212-capstone-handout:448` | Assumptions (top level) | 3 | In free fall, we assume air resistance is negligible (so small that its effects … | plain | examples of assumptions |
| 39 | `ph212-capstone-handout:456` | Assumptions (top level) | 2 | A billiard ball on Earth falls for at least short distances with an acceleration… | plain | examples of assumptions |
| 40 | `ph212-capstone-handout:465` | Assumptions (top level) | 4 | Perform multiple trials, in which you repeat the same experiment, taking data ea… | plain | experiment-design advice |
| 41 | `ph212-data-analysis-handout:26` | PH 212 – General Physics with Calculus (in a box) | 1 | Bulleted items are activities or tasks you’ll need to do to answer questions. | action (legend) | the legend's own example item |
| 42 | `ph212-data-analysis-handout:67` | Installing Excel Software (top level) | 3 | Sign into Microsoft 365 at https://is.oregonstate.edu/microsoft using your ONID … | action | steps in the procedure |
| 43 | `ph212-data-analysis-handout:89` | Part 2: Plan the Experiment (top level) | 1 | As a group, develop a plan for an experiment to determine the period of a pendul… | action | steps in the procedure |
| 44 | `ph212-data-analysis-handout:163` | Part 3: Collect Data (top level) | 1 | Once your group has a final determination of the period, share it with your clas… | action | steps in the procedure |
| 45 | `ph212-designing-experiments-handout:165` | Part 2: Explore the Physical System (top level) | 1 | Disconnect the motion detector from the computer. Connect the photogate. | action | steps in the procedure |
| 46 | `ph212-designing-experiments-handout:217` | Create a procedure (top level) | 1 | Design an experiment to check your model equation and to use it to find the mome… | action | steps in the procedure |
| 47 | `ph212-designing-experiments-handout:431` | Required Plot Elements (top level) | 6 | Do not connect the data points with lines. | plain | plot requirements, a reference checklist |
| 48 | `ph212-designing-experiments-handout:479` | Linearization (top level) | 3 | Linear data is typically easier to understand and analyze. | plain | why linearize |
| 49 | `ph212-designing-experiments-handout:491` | Assumptions (top level) | 3 | In free fall, we assume air resistance is negligible (so small that its effects … | plain | examples of assumptions |
| 50 | `ph212-designing-experiments-handout:499` | Assumptions (top level) | 2 | A billiard ball on Earth falls for at least short distances with an acceleration… | plain | examples of assumptions |
| 51 | `ph212-extending-a-model-handout:109` | Part 2: Plan the Experiment (top level) | 1 | As a group, plan an experiment that allows you to test whether the model is vali… | action | steps in the procedure |
| 52 | `ph212-extending-a-model-handout:136` | Part 2: Plan the Experiment (in a question in a box) | 2 | Justification using physical reasonin: We assume air resistance is negligible fo… | plain | examples of justifications, inside a box in a question |
| 53 | `ph212-extending-a-model-handout:149` | Experimental design to minimize uncertainty: (top level) | 1 | Identify any source(s) of uncertainty in a measurement of the period (note that … | action | steps in the procedure |
| 54 | `ph212-extending-a-model-handout:157` | Experimental design to minimize uncertainty: (top level) | 4 | If you allow the pendulum to swing more than once during a single trial, will th… | action | two questions, then two steps |
| 55 | `ph212-extending-a-model-handout:258` | Required Plot Elements (top level) | 6 | Do not connect the data points with lines. | plain | plot requirements, a reference checklist |
| 56 | `ph212-extending-a-model-handout:306` | Linearization (top level) | 3 | Linear data is typically easier to understand and analyze. | plain | why linearize |
| 57 | `ph212-hypothesis-testing-handout:28` | PH212 – General Physics with Calculus (in a box) | 5 | Identify the quantity or quantities to measure – the dependent variables. | plain | experiment-design advice inside the opening box |
| 58 | `ph212-hypothesis-testing-handout:155` | Required Plot Elements (top level) | 6 | Do not connect the data points with lines. | plain | plot requirements, a reference checklist |
| 59 | `ph212-hypothesis-testing-handout:203` | Linearization (top level) | 3 | Linear data is typically easier to understand and analyze. | plain | why linearize |
| 60 | `ph212-hypothesis-testing-handout:215` | Assumptions (top level) | 3 | In free fall, we assume air resistance is negligible (so small that its effects … | plain | examples of assumptions |
| 61 | `ph212-hypothesis-testing-handout:223` | Assumptions (top level) | 2 | A billiard ball on Earth falls for at least short distances with an acceleration… | plain | examples of assumptions |
| 62 | `ph212-sharing-and-comparing-handout:111` | Rearrange your equation: (top level) | 1 | Rearrange your model equation to the form | action | steps in the procedure |
| 63 | `ph212-sharing-and-comparing-handout:219` | Required Plot Elements (top level) | 6 | Do not connect the data points with lines. | plain | plot requirements, a reference checklist |
| 64 | `ph212-sharing-and-comparing-handout:267` | Why Linearize? (top level) | 3 | Linear data is typically easier to understand and analyze. | plain | why linearize |
| 65 | `ph212-sharing-and-comparing-handout:279` | Assumptions (top level) | 3 | In free fall, we assume air resistance is negligible (so small that its effects … | plain | examples of assumptions |
| 66 | `ph212-sharing-and-comparing-handout:287` | Assumptions (top level) | 2 | A billiard ball on Earth falls for at least short distances with an acceleration… | plain | examples of assumptions |
| 67 | `ph212-sharing-and-comparing-handout:296` | Assumptions (top level) | 5 | Perform multiple trials, in which you repeat the same experiment, taking data ea… | plain | experiment-design advice |
| 68 | `ph213-analysis-and-testing-handout:104` | Part 1: Measure and Relate Voltage and Current (top level) | 3 | The app should default to showing two graphs, one for voltage and one for curren… | action | describes the app's display, then one step (zero the sensors) |
| 69 | `ph213-analysis-and-testing-handout:228` | Appendix – Reference Information (top level) | 6 | Do not connect the data points with lines. | plain | plot requirements, a reference checklist |
| 70 | `ph213-analysis-and-testing-handout:241` | Appendix – Reference Information (top level) | 3 | Mathematically, if two variables x and y have a linear relationship, we can expr… | plain | linearization background |
| 71 | `ph213-analysis-and-testing-handout:255` | Appendix – Reference Information (top level) | 3 | Linear data is typically easier to understand and analyze. | plain | why linearize |
| 72 | `ph213-data-analysis-handout:51` | Equipment (in a box) | 1 | Bulleted items are activities or tasks you’ll need to do to answer questions. | action (legend) | the legend's own example item |
| 73 | `ph213-data-analysis-handout:66` | Installing Excel Software (top level) | 3 | Sign into Office 365 at https://is.oregonstate.edu/microsoft using your ONID inf… | action | steps in the procedure |
| 74 | `ph213-data-analysis-handout:98` | Part 1: Create a Model (top level) | 1 | Note: The Force Calculator includes random uncertainty, just as if you had to ph… | plain | a note about the calculator |
| 75 | `ph213-data-analysis-handout:104` | Part 1: Create a Model (top level) | 3 | Charge 1 (Q1) | plain | the three variables |
| 76 | `ph213-data-analysis-handout:149` | Part 3: Analyze the Data (top level) | 3 | Evaluate if the plot makes sense. Are the axes correct? Do you have the right nu… | plain | plot requirements inside Part 3, the same items as Required Plot Elements |
| 77 | `ph213-data-taking-handout:85` | Part 1: Explore a Model (top level) | 1 | Sketch the electric field lines around a single point charge. Don’t include the … | action | steps in the procedure |
| 78 | `ph213-data-taking-handout:91` | Part 1: Explore a Model (top level) | 1 | Find the conductive sheet with the large ring and point at the center. Place one… | action | steps in the procedure |
| 79 | `ph213-data-taking-handout:101` | Part 1: Explore a Model (top level) | 1 | Turn on the power supply and set the output to 10 V. | action | steps in the procedure |
| 80 | `ph213-data-taking-handout:119` | Part 2: Calculate the Electric Field (top level) | 2 | Connect one lead to each of the electrodes in your chosen configuration. Again, … | action | steps in the procedure |
| 81 | `ph213-data-taking-handout:182` | Part 3: Map the Electric Potential (top level) | 3 | Use the graph paper to make a scale drawing of your electrode configuration. Mar… | action | steps in the procedure |
| 82 | `ph213-data-taking-handout:223` | Appendix – Reference Information (top level) | 6 | Do not connect the data points with lines. | plain | plot requirements, a reference checklist |
| 83 | `ph213-data-taking-handout:236` | Appendix – Reference Information (top level) | 3 | Mathematically, if two variables x and y have a linear relationship, we can expr… | plain | linearization background |
| 84 | `ph213-data-taking-handout:250` | Appendix – Reference Information (top level) | 3 | Linear data is typically easier to understand and analyze. | plain | why linearize |
| 85 | `ph213-hypothesis-testing-handout:106` | Part 2: Plan the Experiment (top level) | 3 | predicting what a graph of the deflection vs. each voltage should look like. | plain | completes the sentence before it |
| 86 | `ph213-hypothesis-testing-handout:244` | Appendix – Reference Information (top level) | 6 | Do not connect the data points with lines. | plain | plot requirements, a reference checklist |
| 87 | `ph213-hypothesis-testing-handout:257` | Appendix – Reference Information (top level) | 3 | Mathematically, if two variables x and y have a linear relationship, we can expr… | plain | linearization background |
| 88 | `ph213-hypothesis-testing-handout:271` | Appendix – Reference Information (top level) | 3 | Linear data is typically easier to understand and analyze. | plain | why linearize |
| 89 | `ph213-model-building-handout:201` | Appendix – Reference Information (top level) | 6 | Do not connect the data points with lines. | plain | plot requirements, a reference checklist |
| 90 | `ph213-model-building-handout:214` | Appendix – Reference Information (top level) | 3 | Mathematically, if two variables x and y have a linear relationship, we can expr… | plain | linearization background |
| 91 | `ph213-model-building-handout:228` | Appendix – Reference Information (top level) | 3 | Linear data is typically easier to understand and analyze. | plain | why linearize |
| 92 | `ph21x-lab-handbook:35` | Required Plot Elements (top level) | 6 | Do not connect the data points with lines. | plain | plot requirements, a reference checklist |
| 93 | `ph21x-lab-handbook:48` | Linearization (top level) | 3 | Mathematically, if two variables x and y have a linear relationship, we can expr… | plain | linearization background |
| 94 | `ph21x-lab-handbook:62` | Linearization (top level) | 3 | Linear data is typically easier to understand and analyze. | plain | why linearize |

### By rule (35 blocks)

| # | Source line | Where | Items | First item | Proposed | Why |
|---|---|---|---|---|---|---|
| 1 | `ph211-capstone-handout:231` | under Appendix A: Equipment list | 15 | Meter stick, Ruler, Calipers, Measuring tape | plain | equipment list |
| 2 | `ph211-capstone-handout:251` | under Appendix A: Equipment list | 4 | Pulleys, both free and table-clamp | plain | equipment list |
| 3 | `ph211-capstone-handout:261` | under Appendix A: Equipment list | 10 | Clips | plain | equipment list |
| 4 | `ph211-capstone-handout:276` | under Appendix A: Equipment list | 6 | Wireless data cart | plain | equipment list |
| 5 | `ph211-data-analysis-handout:37` | under Equipment | 2 | A computer with Excel installed. | plain | equipment list |
| 6 | `ph211-data-analysis-handout:206` | in a question | 1 | Create a scatter plot of acceleration vs. angle. Fit the plot with a linear tren… | plain | instructions inside the question |
| 7 | `ph211-data-analysis-handout:218` | in a question | 1 | Create a new scatter plot of the linearized data and add a linear trendline. Dis… | plain | instructions inside the question |
| 8 | `ph211-data-analysis-handout:249` | in a question | 3 | What does linearization allow you to do? | plain | prompts the question asks |
| 9 | `ph211-data-analysis-handout:259` | in a question | 4 | One new thing you've learned about analyzing data. | plain | prompts the question asks |
| 10 | `ph211-describing-an-experiment-handout:51` | under Equipment | 4 | Wooden block (two wood faces, two felt faces) | plain | equipment list |
| 11 | `ph211-describing-an-experiment-handout:60` | under Equipment | 2 | Adjustable ramp with the whiteboard clamped to it, and a protractor, or | plain | equipment list |
| 12 | `ph211-designing-an-experiment-handout:65` | under Equipment | 4 | A Go Direct cart and track | plain | equipment list |
| 13 | `ph211-designing-an-experiment-handout:210` | in a question | 3 | Does the data follow \mathbf{a\  = \ \beta\ sin(ϴ)}? Is that the best relationsh… | plain | prompts the question asks |
| 14 | `ph211-hypothesis-testing-handout:40` | under Equipment | 9 | Inclined metal ramp | plain | equipment list |
| 15 | `ph211-hypothesis-testing-handout:211` | in a question | 2 | What is one thing you learned about hypothesis testing during this activity? | plain | prompts the question asks |
| 16 | `ph211-team-building-handout:59` | under Equipment | 1 | Mystery equipment provided by your instructor. | plain | equipment list |
| 17 | `ph211-uncertainty-handout:50` | under Equipment | 7 | An inclined metal ramp | plain | equipment list |
| 18 | `ph211-uncertainty-handout:219` | in a question | 4 | Is the outcome of a successful measurement a single value or an interval? | plain | prompts the question asks |
| 19 | `ph212-capstone-handout:297` | in a question | 5 | What quantities will you calculate? | plain | prompts the question asks |
| 20 | `ph212-data-analysis-handout:53` | under Equipment | 7 | Computer with data analysis software (Excel and Graphical Analysis) | plain | equipment list |
| 21 | `ph212-data-analysis-handout:306` | in a question | 3 | One new thing you've learned about analyzing data. | plain | prompts the question asks |
| 22 | `ph212-designing-experiments-handout:61` | under Equipment | 8 | Flywheel | plain | equipment list |
| 23 | `ph212-designing-experiments-handout:237` | in a question | 3 | What will you hold constant and their values, if you determine them. | plain | prompts the question asks |
| 24 | `ph212-extending-a-model-handout:49` | under Equipment | 7 | Computer with data analysis software (Excel, Graphical Analysis, etc.) | plain | equipment list |
| 25 | `ph212-hypothesis-testing-handout:50` | under Equipment | 4 | Digital cart (with attachable masses) | plain | equipment list |
| 26 | `ph212-sharing-and-comparing-handout:56` | under Equipment | 6 | Oscillator | plain | equipment list |
| 27 | `ph213-analysis-and-testing-handout:52` | under Equipment | 5 | Power supply | plain | equipment list |
| 28 | `ph213-data-analysis-handout:39` | under Equipment | 2 | A computer with data analysis software (Excel & Graphical Analysis) | plain | equipment list |
| 29 | `ph213-data-analysis-handout:166` | in a question | 1 | When possible, add error bars to your plots to represent the uncertainty. Error … | plain | instructions inside the question |
| 30 | `ph213-data-analysis-handout:196` | in a question | 4 | One new thing you've learned about analyzing data. | plain | prompts the question asks |
| 31 | `ph213-data-taking-handout:40` | under Equipment | 7 | Conductive paper with electrodes painted in highly conductive ink – 3 patterns o… | plain | equipment list |
| 32 | `ph213-data-taking-handout:203` | in a question | 2 | One new thing you’ve learned about collecting data to learn about relationships … | plain | prompts the question asks |
| 33 | `ph213-hypothesis-testing-handout:22` | under Equipment | 5 | CRT | plain | equipment list |
| 34 | `ph213-model-building-handout:47` | under Equipment | 4 | Pieces of conductive paper of different dimensions with painted traces | plain | equipment list |
| 35 | `ph213-model-building-handout:119` | in a question | 2 | Depending on how you plotted the data, you can use Excel or Graphical Analysis t… | plain | instructions inside the question |

### PH 213 Lab 6 (23 blocks, D-0215)

| # | Source line | Where | Items | First item | Proposed | Why |
|---|---|---|---|---|---|---|
| 1 | `ph213-capstone-handout:36` | PH213 – General Physics with Calculus (top level) | 3 | In the first class you will compare your idea with those of your classmates to f… | plain | what the three weeks hold |
| 2 | `ph213-capstone-handout:94` | Before Lab (top level) | 4 | The question you want to answer, and the prediction you will test. | plain | what the plan contains |
| 3 | `ph213-capstone-handout:103` | Before Lab (top level) | 2 | It needs to be something you can do with the equipment we have available for lab… | plain | criteria for the experiment |
| 4 | `ph213-capstone-handout:110` | Before Lab (top level) | 3 | Appendix A has suggestions for coming up with ideas for an experiment. It review… | plain | pointers to the appendices |
| 5 | `ph213-capstone-handout:120` | Before Lab (top level) | 2 | The room will be neither dark nor quiet during your experiment. | plain | constraints of the room |
| 6 | `ph213-capstone-handout:145` | In Lab (top level) | 1 | Draw upon each person’s ideas for improving measurements and analyzing data to s… | action | a step in lab |
| 7 | `ph213-capstone-handout:154` | In Lab (in a box) | 3 | To verify or test a relationship between quantities, we usually fit a particular… | plain | background facts inside a box |
| 8 | `ph213-capstone-handout:194` | in a question | 3 | the uncertainty (both measurement and statistical) in your data | plain | prompts the question asks |
| 9 | `ph213-capstone-handout:206` | in a question | 1 | Remember to discuss uncertainty (both measurement and statistical) where appropr… | plain | a reminder inside the question |
| 10 | `ph213-capstone-handout:214` | in a question | 2 | If so, what conclusion did you reach? | plain | prompts the question asks |
| 11 | `ph213-capstone-handout:244` | Presentation Guidelines (top level) | 8 | List the members of the lab group. | plain | what the presentation contains |
| 12 | `ph213-capstone-handout:271` | Presentation Guidelines (top level) | 4 | Go to the google drive for presentations. You will need to be logged into google… | action | steps to upload the presentation |
| 13 | `ph213-capstone-handout:298` | Coming up with an experiment (top level) | 3 | Consider an experiment you already did. Did it leave you with any questions? Cou… | plain | advice for finding an idea |
| 14 | `ph213-capstone-handout:321` | Structure of a scientific experiment (top level) | 3 | Independent variable: In an experiment you will usually vary one quantity at a t… | plain | definitions |
| 15 | `ph213-capstone-handout:331` | Structure of a scientific experiment (top level) | 4 | Electromagnets | plain | a list of topics |
| 16 | `ph213-capstone-handout:398` | under APPENDIX C: List of Available Equipment | 42 | Meter stick, Ruler, Calipers, Measuring tape, Micrometer | equipment | equipment list (D-0212) |
| 17 | `ph213-capstone-handout:445` | under APPENDIX C: List of Available Equipment | 29 | Balloons | equipment | equipment list (D-0212) |
| 18 | `ph213-capstone-handout:479` | under APPENDIX C: List of Available Equipment | 6 | Motion detector | equipment | equipment list (D-0212) |
| 19 | `ph213-capstone-handout:490` | under APPENDIX C: List of Available Equipment | 6 | Accelerometer | equipment | equipment list (D-0212) |
| 20 | `ph213-capstone-handout:501` | under APPENDIX C: List of Available Equipment | 2 | Oscilloscopes | equipment | equipment list (D-0212) |
| 21 | `ph213-capstone-handout:518` | APPENDIX D: Reference Information (top level) | 6 | Do not connect the data points with lines. | plain | plot requirements, a reference checklist |
| 22 | `ph213-capstone-handout:531` | APPENDIX D: Reference Information (top level) | 3 | Mathematically, if two variables x and y have a linear relationship, we can expr… | plain | linearization background |
| 23 | `ph213-capstone-handout:545` | APPENDIX D: Reference Information (top level) | 3 | Linear data is typically easier to understand and analyze. | plain | why linearize |
