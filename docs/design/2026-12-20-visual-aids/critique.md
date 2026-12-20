# Critique of the visual aid proposals

Run 2026-12-20 from `CRITIQUE-BRIEF.md`, unattended, by an orchestrating
Claude session with Opus and Sonnet subagents. Nothing here is ruled. The
synthesis below was written by one Opus agent from the other agents'
structured reports; the appendix holds those reports as returned.

## Changes from round 0

Round 0 was one Opus agent in fresh context, given the brief, the owner's
request and the names of what is under critique, and nothing else. It
proposed fifteen changes, classed all of them agent mechanics, and held
none. The orchestrating session applied them as below and wrote them into
the brief as amendments A1 to A14.

**Held for the owner: none.** No change touched what was asked for, opened
the instructor repo or an answer key, or took the run past sixteen agents.
The run used sixteen: round 0, ten attackers, a defender, a rebuttal agent,
a checker, the synthesis, and a second checker added by the orchestrator
afterwards (note 3 below).

**One applied change he may want to veto (A1).** The brief withheld
`PERTURB-REPORT.md` section 6 from critics and also listed the two bets in
it as under critique, so no critic could attack them. Lenses 3 and 6 were
given section 6 (and section 5, which was never withheld), to be read after
their catalog rows. The orchestrator read the brief's hold rule on "what
the agents may read" as the instructor repo and answer keys, which its own
parenthesis names. If that reading is wrong, discard the B-1, B-2 and P-
rows; the catalog rows were written before those lines were read.

| # | Change | Reason | Applied |
|---|---|---|---|
| 1 | Lens 2 takes all three findings; lenses 3 and 6 take the nine pieces and two bets; the table covers 59 rows, not 45 | As written the bets were hidden from every critic, and the pieces and two findings reached nobody | Yes (A1) |
| 2 | A rebuttal agent, Opus, fresh context, without the author's rationale, writes the attackers' replies | The brief asked for replies from agents that had already finished and counted no agent to write them | Yes (A2); fifteen agents |
| 3 | Fixed report shape; merged verdict is the most severe lens verdict; two lenses at cut or change are "converging" | Ten free-form reports cannot become one table cell per row | Yes (A3), as a schema the agents must fill |
| 4 | Lens 3 ranks all 37 into thirds by gain per build cost; bottom third presumed cut | A row that is slightly useful passes every single-axis lens | In part (A4): the ranking is in the table; the presumption was not applied, since a quota of twelve cuts is not a critique and the directive allows "no objection found" |
| 5 | The synthesis opens with a decision sheet: at most 7 yes/no questions, at most 8 "these need you" | A 59-row table is not a ruling in minutes | Yes (A5) |
| 6 | Only rows not at keep go to the defender; round 3 capped at 25 with a neutral question per item | One defender and one checker cannot take 200 objections, and "the deciding fact" needs a question | Yes (A6), with one difference: each critic writes its row's neutral question and the script passes the checker the questions alone, so no extra agent and no orchestrator wording stands between critic and checker. The exponent-hint question was written by the orchestrator |
| 7 | Lens 1 owns answer risk, lens 2 owns numbers and checks the catalog's citations, lens 6 keeps claims about the record | Duplicate objections; the catalog's own citations were unchecked | Yes (A7) |
| 8 | Lens 4 judges the four forms; the built pages' criterion audit goes to the mockup reviewers | A criterion grid over unbuilt rows is mostly "untested" | Yes (A8) |
| 9 | Lens 6 flags proposals that need a handout wording change | That is a second ruling under D-0168 hidden in a picture | Yes (A9) |
| 10 | Mockup reviewers run `node test.mjs` only, check `git status` before and after, and say "not opened" without a browser | `make.mjs` may write into a shared worktree | Yes (A10) |
| 11 | Raw reports kept as an appendix; the synthesis cannot overwrite this section | Charter floor 12 | Yes (A11): agents return text, the orchestrator writes the file |
| 12 | The commit gate gets an exit | An unattended run needs one | Yes (A12) |
| 13 | Round 0's changes are written into the brief | The brief allowed either reading | Yes, as an amendments section; the first text is left as written |
| 14 | "Slice" defined; other branches read by `git show`; lenses 4 and 5 read only cited passages | Unattended ambiguities, and reading cost | Yes (A13) |
| 15 | Read the handout passage before the row's rationale | The catalog row carries its own defence | Yes (A14); it cannot be enforced |

Round 0 also named things it left alone as sound: the read-only and
student-data rules, the ban on the instructor repo and answer keys, and the
split of models.

## Orchestrator's notes: read before the decision sheet

Written by the orchestrating session after the synthesis, from the raw
rows in the appendix. The synthesis below is left as its agent returned it.

**1. Question 1 bundles two kinds of cut.** Of its 23 proposals, 11 were
cut by two or more lenses and 12 by one lens alone, which the merge rule
(most severe verdict wins) treats alike.

- Two or more lenses: H4, H13, 211-2a, 211-3a, 211-5a, 212-3b, 212-4a,
  212-5b, 213-2b, 213-3a, 213-4a.
- Lens 3 alone ("the sentence is already enough"): H11, H12, 211-2b,
  212-1a, 212-3a, 212-5a, 212-5c, 212-Ca, 213-2a, 213-3b, 213-5a; and
  piece P-G. Lens 6 alone: H8.

Lens 3 cut 22 of its 48 rows; no other lens cut more than 12. Its cuts
are a judgment about teaching value, which is the owner's ground. Rule the
two lists apart.

**2. "Conceded" means undefended, not confirmed.** The defender conceded
142 of 147 objections. The orchestrator's prompt told it that a defence
without evidence was worth nothing and that conceding was right where the
critic was right; that wording probably tilted it. So round 2 did little
to test the attack, and the checks are the only independent test: round 3
answered 33 questions on 25 items and returned no "cannot tell".

**3. Nine items had no check, so the sixteenth agent ran one (round 3b,
at the end of the appendix).** Eight lens 3 cuts had come back with a
blank deciding question, and the one contested row fell past the cap. The
orchestrator wrote a neutral question for each. What the checker found,
against the objection it bears on:

| Item | Objection's premise | Check |
|---|---|---|
| 211-2b | The handout already narrates the class chart | Partly: it says the instructor adds the angles; it never says who makes the chart or how groups report to it |
| 212-1a | "Period" is defined and a real pendulum is at the bench | Defined in a parenthesis, yes; but Part 2 is planning, and the swinging starts later |
| 212-3a | a = αr is printed and the flywheel is on the bench | Printed, yes; Part 1 does not say the apparatus is at hand (hands-on starts in Part 2) |
| 212-5a | The oscillator's own knob is the scrubber | Holds, if the group chose frequency as its variable |
| 212-5c | Whiteboards already put the groups' values side by side | Values, yes; the whiteboard list does not ask for the uncertainty, which is what the picture's bars add |
| 212-Ca | Duplicates H12 and previews the try-it's values | Not the same as H12 (a line against a three-parameter curve); whether it shows a sign or size cannot be told from the row |
| 213-3b | The hint names each representation | Holds: two ways named, the choice left to the student, no question asks for it |
| P-G | The lab already prints a tube schematic and offers a disassembled tube | Holds on both |
| 211-4b (contested) | No line says how d is measured, and Part 2 asks students to define it | Holds for the attackers: plumb bob and carbon paper appear only in the equipment list; `experimental-setup` and `data-to-collect` ask for it. Medium, not Low |

So "These need you" item 6 has an answer on the facts, and the lens 3
cuts of 212-5c and 212-Ca rest on premises the check does not bear out.

**4. Thirds.** Only lens 3 was asked to rank; lenses 1 and 2 also
returned a ranking, unasked and with uneven groups. They are in the
appendix and should be ignored.

## Decision sheet

**Counts by merged verdict**

| Group | cut | change | owner's call | keep |
|---|---|---|---|---|
| Proposals (37) | 23 | 13 | 0 | 1 (H6) |
| Mockups (8) | 0 | 8 | 0 | 0 |
| Mineable pieces (9) | 1 (P-G) | 7 | 1 (P-D) | 0 |
| Bets (2) | 0 | 1 (B-1) | 1 (B-2) | 0 |
| Findings (3) | 0 | 0 | 0 | 3 |

Lens 4's form rows are counted apart from these: FORM-still, FORM-loop and FORM-scrubber are at change, and FORM-sim is an owner's call. Every lens reported. The defence conceded every objection except five, on four rows: 211-4a (L6), 211-4b (L1 and L6), P-D (L6) and B-2 (L6).

**Questions to answer aloud**

1. Cut all 24 of these: H4, H8, H11, H12, H13, 211-2a, 211-2b, 211-3a, 211-5a, 212-1a, 212-3a, 212-3b, 212-4a, 212-5a, 212-5b, 212-5c, 212-Ca, 213-2a, 213-2b, 213-3a, 213-3b, 213-4a, 213-5a, and piece P-G?
2. Keep these six per-lab ideas, each with its stated edit and re-flagged risk: 211-4a, 211-4b, 211-6a, 212-2a, 213-4b, 21X-Pa?
3. Make these fixes to the handbook stills and their mockups: H1 with M-H1, H3 with M-H3, H5 with M-H5, H7 with M-H7, and M-213-2a's plates (moot if 213-2a is cut)?
4. Hold H9, M-H9, P-B and P-E until you rule on the exponent hint, with P-B landing as one PR across all six handouts inside the PH 212/213 item review?
5. Move H10, M-H10 and P-F off Lab 4's own pair of rules, and remove the printed intercept, the verdict and the score?
6. Fold H2 into D-0221's ruler (drop the zoom claim and fix M-H2's caption), fold P-I into D, and decide P-D and B-2 by the same ruling?
7. Correct the report's and the catalog's framing in P-A, P-C, B-1 and P-H, and widen the WCAG cells of FORM-still, FORM-loop and FORM-scrubber?

**These need you**

1. Exponent physics: for w = x², is Δw/w = 2Δx/x, which would make the hint printed in six handouts wrong? Question 4 waits on this.
2. Which carries "a power is not a zoom": H2's loop or D-0221's Stretch the Axis? This also decides P-D (L3's owner's call).
3. B-2: do TAs spend the lab's opening minutes projecting loops? Its payoff rests on your post-lab reflection, which no critic opened.
4. FORM-sim: must a new sim pass the full WCAG 2.2 AA audit (including 2.5.7 Dragging and 1.4.10 Reflow), or only the sims' existing floor?
5. H10 and P-F: change the rule pair, or keep it and rate PH 211 Lab 4 High? And does the range page keep a score?
6. 211-4b, the one contested row, left unchecked: is it Medium and a still (L1, L3, L6), or Low (the defence)?
7. H7's home: pin panel 3 to PH 212 Lab 2, the only handout that prints the rule for deviating from a prediction, or write a handbook section on agreement first under D-0201 (4)?

Defaulted to the merged verdict:
- H2, L3's owner's call: defaults to change.
- H9, owner's call from L1 and L2: defaults to change.
- 211-3a, L1's owner's call: defaults to cut.

## 1. The table

Lenses:
- L1: answer risk
- L2: physics and statistics
- L3: earns its place
- L4: accessibility
- L5: build cost
- L6: the record
- M-x: the mockup critics

"Asked, no answer" means the row was put to the round 3 checker but no answer came back.

### Proposals (37)

| id and short title | verdict (lens; converging?) | strongest objection | defence | check | L3 third |
|---|---|---|---|---|---|
| H1 Complete plot vs four missing | change (L2) | Draws five items, not the handbook's six: it merges "no lines" with "scatter not line" and leaves out "evaluate if it makes sense" | conceded | not checked | top |
| H2 New column straightens the curve | change (L5, L6; converging) | Repeats D-0221's "a power is not a zoom"; also, no build path places an authored animated SVG inline with Play | conceded | not checked | top |
| H3 A reading is an interval | change (L1, L2, L3, L6; converging) | Panels 2 and 3 settle the lowest and highest values and halve the range, which is what Lab 3's group question and the centimetre question ask students to do; re-flag Medium and drop "half the range" | conceded | not checked | top |
| H4 What the last digit hides | cut (L1, L3, L6; converging) | States the general digital-instrument rule that Lab 3's fill-in-blanks-rule asks students to write; the row itself says "high" | conceded | Supports the objection: the handout asks for the general rule, the handbook does not state it, and the handout already has the display table | bottom |
| H5 Quadrature triangle | change (L6) | three-estimates (a) asks students to judge dominates vs negligible; rate Medium and drop the 10:1 panel | conceded | not checked | top |
| H6 Repeated readings build a spread | keep | No standing objection; L3 says weak, since Lab 3 already gives both methods in one sentence each | none needed | not checked | top |
| H7 Do two measurements agree? | change (L1, L2, L6; converging) | Panel 2 answers Lab 3 q4b; "stricter rule" is wrong; it has no handbook home, and the handouts word the rule three ways | conceded | not checked | top |
| H8 How uncertain is a slope? | cut (L6; converging, also L2, L3, L5 change) | LINEST takes no error bars, so a line rocking between them does not explain LINEST's second number; no handout teaches steepest and shallowest lines | conceded | Supports the objection: no steepest/shallowest method in any handout; LINEST takes the y and x ranges only (seven handouts) | middle |
| H9 Interval through a formula | change (L5, L6; converging) | Its factor of 2 contradicts the √2 in the hint printed in six handouts; as an inline scrubber it needs script, which the HTML download forbids | conceded | not checked directly; the F-exponent check confirms the conflict | top |
| H10 How wide a range? | change (L1, L2, L3, L6; converging) | Its two rules are Lab 4's two hypotheses; it draws the graphs and the zero test that Lab 4 asks students to devise; at the default range the intercept decides, not R² | conceded | not checked | middle |
| H11 Which is which? | cut (L3; converging, L2, L5 change) | Which quantity is independent is a design choice handouts ask students to make; "four labs" is at least eight | conceded | Supports the objection: PH 212 Lab 3, PH 211 Lab 5 and PH 212 Lab 5 ask students to choose | middle |
| H12 What a fit does | cut (L3; converging, L2, L6 change) | Teaches fitting as a search, which no handout uses; least squares is closed-form; D-0221 declined to show R² | conceded | Supports the objection: no handout mentions least squares or how a trendline's parameters are found | middle |
| H13 Cycle of an experiment | cut (L3, L5, L6; converging) | The catalog itself says "low payoff, the words already do it"; the box is in two capstones, not three | conceded | Supports the objection: the handbook has prose only; the list is in the PH 211 and PH 212 capstones only | bottom |
| 211-2a Scatter, not line | cut (L3, L6; converging, L2, L5 change) | Duplicates H1's flawed panel; the handout already gives the reason; the handout is still `converted` | conceded | Supports the objection: plot-2.svg joins its points; :70 gives the reason | middle |
| 211-2b Ten groups, one graph | cut (L3; converging, L1, L2, L5, L6 change) | The instructor builds the class chart live; plots slope where a is reported; waits on D-0220; the handout is converted | conceded | asked, no answer | bottom |
| 211-3a What the stopwatch times | cut (L2, L3, L6; converging, L5 change) | Animates the event that section C excludes for this same lab; the bold sentence already says it | conceded | Supports the objection: section C excludes it and the row animates it (the row calls itself a Loop, not a Sim) | bottom |
| 211-4a The hill is the ramp | change (L1, L2, L5; converging) | The bench panel labelled h and d is the labelled diagram that Part 2 asks students to draw; it is apparatus art, not S | conceded L1, L2, L5; held L6 (the mapping is printed in recommendation a) | not checked | top |
| 211-4b Where did it land? | change (L1, L3, L6; converging) | The handout never says d runs from the plumb point to the mark, and data-to-collect asks students to plan that; motion is not needed, so a still at S | contested (L1, L6: rebuttals rejected); conceded L3 | not checked (round 3 cap) | middle |
| 211-5a Which part is the roll? | cut (L1, L2, L3, L6; converging, L5 change) | Labels the phases that part b asks students to find; the end is a bounce, not a stop; the real cart's graphs are on screen at that step | conceded | Supports the objection: part b asks where in the plot (without the word "rolling"), the end is a bounce, and part a runs a real cart | bottom |
| 211-6a Friction pushes back | change (L1, L2, L5, L6; converging) | "Low to medium" is not on the scale; a tilt needs μs·mg·cosθ; a tilt slider is Experiment 1 on screen; a Word still cannot show the growth | conceded | not checked | top |
| 212-1a One full swing | cut (L3) | The parenthesis defines a period, and the pendulum swings at the bench | conceded | asked, no answer | middle |
| 212-2a What the photogate times | change (L1, L3, L6; converging) | Marking which crossings bound a period answers procedure (b); belongs at Part 2's uncertainty action; re-flag Medium | conceded | not checked | top |
| 212-3a One string, two motions | cut (L3; converging, L2, L6 change) | a = αr is printed and the flywheel is on the bench; the drawn radius is wrong (it is the post's) | conceded | asked, no answer | bottom |
| 212-3b What each sensor sees | cut (L1, L2, L3, L6; converging, L5 change) | Its content is part a of both sensor questions; drawing the sensors would mean inventing hardware | conceded | Supports the objection: part a of both asks what is measured directly | bottom |
| 212-4a Reading a period off the graph | cut (L3, L6; converging) | Labs 1 and 2 already cover it; record-observations never mentions reading a period | conceded | Supports the objection: record-observations does not mention reading a period | middle |
| 212-5a Is it a standing wave yet? | cut (L3; converging, L2, L5 change) | The oscillator knob is the scrubber, live at the bench; it needs a driven, damped model that no mockup has | conceded | asked, no answer | bottom |
| 212-5b Modes of a string | cut (L1, L6; converging, L3 change) | λ = 2L/n is printed; the labelled modes are the sketches perform-experiment asks students to draw | conceded | Supports the objection: both are confirmed | middle |
| 212-5c Do the groups agree? | cut (L3; converging, L1, L2, L6 change) | H7 with more points; whiteboards already show the values; "the band they share" is not the handouts' pairwise rule (28% vs 84%) | conceded | asked, no answer | bottom |
| 212-Ca What a custom fit does | cut (L3; converging, L1, L2, L6 change) | Duplicates H12; settling on the practice data gives away A, B and C and which one is negative | conceded | asked, no answer | middle |
| 213-2a Three regions of the tube | cut (L3; converging, L1, L6 change) | The handout prints the schematic and offers a disassembled tube; the desc states the Δy reference that measurement-plan asks for | conceded | Supports the objection: schematic and tube both present | middle |
| 213-2b A new zero each time | cut (L1, L2, L3, L6; converging) | Showing the undeflected spot as the zero completes the answer to measurement-plan | conceded | Supports the objection: the handout says only that the zero moves, never what it is | bottom |
| 213-3a Swing the probe | cut (L1, L2, L3, L6; converging) | A meter bar over the swing shows where the max and min fall, which probe-sweep and compare-prediction ask students to find | conceded | Supports the objection: all three questions confirmed | bottom |
| 213-3b Length, weight or colour | cut (L3) | The two-line hint already names each representation | conceded | asked, no answer | middle |
| 213-4a Two points always make a line | cut (L3, L6; converging) | The hint already states the idea and the reason | conceded | Supports the objection: :86 states it | bottom |
| 213-4b In a row, side by side, stacked | change (L2, L6; converging) | Where the leads touch decides series vs parallel, which predict-combinations asks; draw sheets only and rate Medium | conceded | not checked | top |
| 213-5a Push and flow | cut (L3; converging, L2, L6 change) | The table maps resistance to viscosity, but the picture draws a narrow pipe; voltage is a difference; students discover the relation themselves | conceded | Supports the objection: the table says viscosity, not pipe width | bottom |
| 21X-Pa A sketch is not a diagram | change (L1, L5, L6; converging) | The example ends at its problem statement, so the diagram is step 1 of the author's solution; the page is converted; hold for the author's source | conceded | not checked | top |

### Mockups (8)

| id | verdict | strongest objection | defence | check |
|---|---|---|---|---|
| M-H1 | change (M-stills) | Markers cover four of six handbook items; the catalog says "six-item list"; plot text renders at 11.4 px at 375 px | conceded | not checked |
| M-H3 | change (M-stills) | Panel 2 fixes the interval at the adjacent marks, which teaches "half a division" as the answer to the handout's own questions | conceded | not checked |
| M-H5 | change (M-stills) | "total 3.2" beside "3.0" reads as 7%, not the stated 5%; "10.05" has more digits than its inputs; caption 4 answers three-estimates | conceded | not checked |
| M-H2 | change (M-loops) | "Each point moves by its own amount" is false: the moves are −62.4, −93.6, −93.6, −62.4, 0; the test passes over it | conceded | not checked |
| M-H7 | change (M-loops) | Panel 3's deviation rule is printed in PH 212 Lab 2 only; the bars are unlabelled | conceded | not checked |
| M-213-2a | change (M-loops) | The plates (254 to 386) are shorter than L2 (242 to 398), contradicting the handout schematic | conceded | not checked |
| M-H9 | change (M-interval) | Prints "2.0 times" beside the handout's √2 with no reconciliation; footer claims a method only one handout uses; the ± is symmetric about the mean | conceded | not checked |
| M-H10 | change (M-range) | Prints the intercept ±, the y² column and the "Yes, this machine follows" verdict and score that Lab 4 asks students to produce | conceded | not checked |

### Mineable pieces (9)

| id and short title | verdict | strongest objection | defence | check |
|---|---|---|---|---|
| P-A Rule the catalog | change (L3, L6; converging) | "Everything else waits on it" is false: B, H and I touch no catalog row | conceded | not checked |
| P-B The exponent hint | change (L6) | Land one PR across all six copies inside the PH 212/213 item review (STATE step 5) | conceded | not checked |
| P-C Stills into the handbook | change (L3, L6; converging) | Reach is five PH 211 handouts, not "most"; gated on the D-0201 appendix cuts; H5 and H7 have no handbook passage | conceded | not checked |
| P-D Motion on the site | owner's call (L3) | H2 or D-0221 for linearizing; one to two sessions of motion infrastructure buys a second tool for it | held (L6's "D-0221 already holds that lesson" answered and accepted); conceded L3 | not checked |
| P-E Interval scrubber as sim | change (L6) | Ship after B; the catalog calls H9 a scrubber at M, this piece calls it a sim | conceded | not checked |
| P-F Range sim | change (L3, L6; converging) | The rules are Lab 4's hypotheses; rule on the score first | conceded | not checked |
| P-G Tube loop into PH 213 Lab 2 | cut (L3; converging, L6 change) | Depends on D, serves one lab, and that lab already prints the schematic | conceded | asked, no answer |
| P-H Stopwatch alt text | change (L6) | PH 211 Lab 3 is ruled-change, not converted: a declared ruled passage under D-0195, not "minutes" | conceded | not checked |
| P-I Two patterns in agent-reference | change (L3) | Fold it into D; alone it documents patterns nothing on the site uses | conceded | not checked |

### Bets (2)

| id | verdict | strongest objection | defence | check |
|---|---|---|---|---|
| B-1 Build no per-lab ideas first | change (L3, L6; converging) | False that the 13 carry no lab's answer (H4, H10) or reach nearly every handout (PH 212/213 keep their own copies); H2 belongs to D-0221 | conceded | not checked |
| B-2 The loop as the TA's prop | owner's call (L3) | Spends the intro time the bet calls short; payoff rests on an unchecked reflection | held (L6 answered and accepted in substance; the rebuttal moved the cited line to PERTURB-REPORT.md:242) | not checked |

### Findings (3)

| id | verdict | strongest objection | defence | check |
|---|---|---|---|---|
| F-exponent | keep (L2) | The finding is right: the hint adds two copies of x in quadrature as if independent | none needed | Supports: all six handouts are low by √2; at 4 ± 0.4 the correct value is 0.20, the handouts give 0.141 |
| F-stopwatch | keep (L2) | Right: the image shows 01.6, the alt text and file name say 0.16 | none needed | not checked |
| F-stretch | keep (L2) | Right and understated: the slider stops at +0.2, and a weakening force needs a negative γ | none needed | not checked |

### Lens 4 form rows (apply to every proposal of that form; L4 named no proposal row)

| row | verdict | objection | defence |
|---|---|---|---|
| FORM-still | change | "1.1.1 only" is too narrow. Data stills also need 1.4.1, 1.4.11, 1.4.5 (Word/PDF get PNGs, so their text is an image of text) and a long description; SVG title/desc do not survive into the PNG | conceded |
| FORM-loop | change | No prefers-reduced-motion rule; the 640 px min-width scroll container has no tabindex (2.1.1, 1.4.10); standalone SVGs autoplay forever (2.2.2 is met only by the page wrapper) | conceded |
| FORM-scrubber | change | The visible radio label is aria-hidden and the spoken name differs (2.5.3 risk); 1.4.1, 1.4.11, 2.5.8, 4.1.2 are unlisted; it does nothing without script | conceded |
| FORM-sim | owner's call | The cell points at the sims' floor, which omits 2.5.7 and 1.4.10; is the full AA audit required? | conceded |

## 2. Grouped for ruling by voice

**1. Cut all of these?**
- H4: states the rule Lab 3 asks students to write.
- H8: LINEST takes no error bars; no handout teaches the method.
- H11: the independent variable is the student's design choice.
- H12: fitting as a search appears in no handout; R² is already explained in words.
- H13: the catalog concedes the words already do it.
- 211-2a: duplicates H1's flawed panel.
- 211-2b: built live in class; plots slope for a; waits on D-0220.
- 211-3a: section C excludes it for this lab.
- 211-5a: answers part b; the real cart is on the bench.
- 212-1a: defined in the parenthesis; the pendulum is on the bench.
- 212-3a: a = αr is printed; wrong radius.
- 212-3b: is part a of both sensor questions.
- 212-4a: covered in Labs 1 and 2; the question never asks for it.
- 212-5a: the knob is the scrubber; needs a damped model.
- 212-5b: is the required mode sketch.
- 212-5c: H7 again; not the handouts' pairwise rule.
- 212-Ca: duplicates H12 and gives away A, B, C.
- 213-2a: schematic and tube already present.
- 213-2b: completes measurement-plan's answer.
- 213-3a: shows where the max and min fall.
- 213-3b: the hint already names the representations.
- 213-4a: the hint already states it.
- 213-5a: contradicts the table (viscosity).
- P-G: depends on D, serves one lab, the lab has the schematic.

**2. Keep these six with their edits?**
- 211-4a: re-flag Medium; the labelled bench panel is Part 2's diagram (L6's mapping point held).
- 211-4b: re-flag Medium, make it a still at S, place it after Part 3 (contested, unchecked).
- 211-6a: flag Low; drop "(or the tilt)"; draw the maximum as μs·mg·cosθ if a tilt stays; a three-frame strip for Word.
- 212-2a: re-flag Medium; place at Part 2's uncertainty action; L6 would fold it into 212-1a.
- 213-4b: re-flag Medium; draw the sheets only, no leads, strips or current.
- 21X-Pa: hold until the author supplies her source; the page is converted.

**3. Fix the handbook stills and mockups?**
- H1 and M-H1: say five or four items, or add markers for the legend and sense-check; the plot text is 11.4 px on a phone.
- H3 and M-H3: re-flag Medium; drop "The uncertainty is half the range"; label panel 2's interval as the reader's own judgement.
- H5 and M-H5: re-flag Medium, drop the 10:1 panel (L6), and give totals as multiples of the larger leg.
- H7 and M-H7: drop "the stricter rule"; re-flag Medium for Lab 3; pin panel 3 to PH 212 Lab 2 or rule a handbook home.
- M-213-2a: make the plates span L2 (moot if 213-2a is cut).

**4. Hold the exponent family behind your physics ruling?**
- H9: the factor of 2 contradicts the hint; placement is unpriced.
- M-H9: prints 2.0 times with no reconciliation.
- P-B: one PR, six copies, inside the item review.
- P-E: after B; settle scrubber vs sim.

**5. Move the range family off Lab 4's rules?**
- H10: the rules are Lab 4's hypotheses; rewrite "What it carries" to the sim's own tests.
- M-H10: drop the printed intercept, the y² column, the verdict and the score.
- P-F: same rules; rule on the score first.

**6. Let D-0221 carry the linearization lesson?**
- H2: drop the zoom claim or fold it into D-0221's ruler; price the loop host separately.
- M-H2: the caption is false (the moves are symmetric).
- P-D: owner's call: H2 or D-0221.
- P-I: fold into D.
- B-2: owner's call: TA-projected loops.

**7. Correct the framing?**
- P-A: B, H and I do not wait on the catalog.
- P-C: five PH 211 handouts; gated on the D-0201 cuts.
- B-1: answer risk in H4 and H10; reach is PH 211 only.
- P-H: a ruled passage, not minutes.
- FORM-still, FORM-loop, FORM-scrubber: widen the WCAG cells.

## 3. What the critics could not check, and a do-not-claim list

**Left unchecked by the round 3 cap:** 211-4b, the only contested row.

**Asked in round 3, no answer returned:** 211-2b, 212-1a, 212-3a, 212-5a, 212-5c, 212-Ca, 213-3b, P-G. Each of these verdicts is an L3 cut whose deciding question was blank.

**Not checked at all in round 3:**
- Proposals: H1, H2, H3, H5, H7, H9, H10, 211-4a, 211-6a, 212-2a, 213-4b, 21X-Pa.
- All eight mockup rows.
- P-A to P-F, P-H, P-I.
- B-1, B-2.
- F-stopwatch, F-stretch.

**Lenses:** none failed to report. L4 read sources only, ran no browser, and did not read the per-row text, so it named no proposal.

**Mockups and browser use:**
- M-stills opened stills.html at 375 and 320 px.
- M-loops read loops.html's DOM at a 504 px pane, took no screenshot and never ticked Play.
- M-interval opened the page but not at 375 px.
- M-range opened at 375 px but not at 320 px.
- L1 did not view the stopwatch images, the H1/H2 renders or the interval page.
- L3 rendered nothing except the stopwatch PNG.
- No real screen reader was run on any mockup. The standalone SVGs were not tested in a page.

**Other items unchecked:**
- Pandoc SVG-in-docx behaviour and Word rendering. Only you can check what Word draws.
- Your post-lab reflections behind B-2, P-D and note 1.
- The report's "fourteen agents" and its "3 asked; 22 made".
- The 21X original PDF.
- The source of H2's "the sentence students ask about".
- L2 did not see the D-0220/D-0221 text; L3 and L6 read those branches.
- The placement of H6, H8 and H12 against handbook lines.
- 1.4.12 Text Spacing in all mockups.

**Do not claim:**
- That handbook figures reach "most" or "nearly every" handout. Five PH 211 handouts link to the handbook, and the PH 212/213 copies are still pending.
- That the 13 handbook ideas carry no lab's answer. H4 and H10 do.
- That H10's risk is "None", or that R² decides at the default range. The intercept decides at 60 to 100.
- That H8 explains LINEST's second number.
- That H1 is "the six-item list".
- That every point in H2 moves "by its own amount".
- That quad-2's displayed numbers show 5%.
- That the Play tick box meets 2.2.2 for the standalone SVGs.
- "Four labs ask for the variables list". At least eight do.
- That the five-step box is in "the capstones". It is in two of three.
- That P-H is "minutes on a converted file".
- That everything waits on piece A.
- The report's Taylor citation. It has no year, edition or section, and its author marks it unchecked.
- That "Linearization" is in 17 handouts and "Sources of Uncertainty" in 13. That holds only for a case-sensitive grep; case-insensitive counts are 18 and 16.
- That the PH 211 Capstone Analysis Methods box holds H8. It has no slope uncertainty.
- That Lab 3 has a "quadrature box". It is question three-estimates.
- That Lab 2 has "ten groups". The handout says ten data sets.
- That sims/modified-electric-force serves PH 213 Lab 1, or that both sims serve Lab 2. This conflicts with LEDGER 52 and D-0220.
- That the interval page works "the way the lab handouts do". One handout uses that method.
- That B-2's payoff is shown. Its cited lines 204 to 210 are wrong; the "TA's prop" text is at :242.

**Handout defects found in passing, outside the rows:**
- PH 211 Lab 4's quadrature hint prints (x₂)² with no Δ (L2 cites ph211-hypothesis-testing :112, L6 cites :123).
- ph213-data-analysis:132 calls R² "the correlation coefficient".
- ph211-data-analysis:201 says "slope data" where :186 says the value of a.
- ph213-capstone:549 and model-building:252 name f where the formula uses w; model-building:254 writes δw.

## 4. The three findings

**F-exponent: keep (L2).**
- Claim: for w = x², Δw/w = 2Δx/x. The hint in all six handouts adds (Δx/x)² + (Δx/x)², which gives √2·Δx/x.
- Where: ph212-sharing-and-comparing:170, ph212-capstone:460, ph213-data-taking:171, model-building:260, analysis-and-testing:284, ph213-capstone:557.
- interval/test.mjs passes 43/43, with a ratio of 1.98.
- Checker: confirmed. The six handouts are low by √2: at 4 ± 0.4 the correct value is 0.20 and the handouts give 0.141.
- Unresolved: is the printed equation itself wrong, or only the hint?
  - The defence says the LaTeX {α(Δx/x)}² literally means α², so only the hint is wrong.
  - The checker and M-interval read the formula as α(Δx/x)², with α outside the square.
  - L2: the fix needs the hint plus visible brackets in the equation.

**F-stopwatch: keep (L2).**
- Claim: ph211-uncertainty-handout.md:125 has alt text "The numbers 0.16" (and the file name says 0-16) beside the inference 1.55 to 1.65 s, but the image shows 01.6.
- L3 viewed the PNG and confirms it reads 01.6.
- Checker: not checked in round 3. The H4 check quotes the same alt text and interval.
- Related: the report's P-H wrongly calls the file converted; it is ruled-change.

**F-stretch: keep (L2), understated.**
- Claim: the slider's minimum is 0.2 (index.html:156, POWER_MIN :206), so no negative power is offered. The PH 213 form F = kQ1^α Q2^β d^γ needs a negative γ for a force that weakens with distance.
- L6 adds that D-0221 lists negative powers among its alternatives and takes rising data only.
- Checker: not checked.

## 5. Framing attacks

**Answer-risk flag.**
- "None" assumes no question asks for a method, but several do. "Low" is checked only against the adjacent passage. Risk belongs to the idea-and-lab pair, not the idea.
- "Medium: the owner decides" defines no risk. The scale is not applied (H4's "high" is still proposed; "Low to medium" is not a level). No level covers a picture that contradicts a printed method (H9).

**Ladder of forms.**
- It omits the bench rung (ten ideas picture apparatus in the student's hands) and the no-picture rung (nine ideas restate a printed sentence). It never tests loop against still.
- Word and PDF print the still anyway. "Scrubber" is stretched, and L5 says M for a scrubber is a sim in all but name.

**Section C.**
- L1 found nothing in it wrongly excluded, but it is applied unevenly. By its own rule it should also hold 211-5a, 212-3b, 213-3a, H4, and H10 for Lab 4.
- Its line :223 bans what 211-3a animates (:100). The medium-risk list omits H3, H7, 211-4a, 212-2a, 212-5c, 212-Ca, 213-2a, 21X-Pa and 211-6a.
- L6: a tilt slider in 211-6a is the bench substitute section C forbids.

**Cost scale.**
- S/M/L prices the figure only. It leaves out:
  - the loop host (only `drawn` SVGs are inlined)
  - Word PNGs and an owner Word check
  - link rules
  - the `<script` ban in the HTML download
  - HTML caps (H1 to H7 together burst the handbook's 20,694 B headroom)
  - first ruled changes on converted files
  - the per-figure D-0168 queue, CI wiring for make.mjs, fonts, and maintenance
- Labels are mis-set: H10 is L yet built in session; 211-3a should be M; 211-5a straddles two forms.

**Catalog number and citation mismatches.**
- The case-sensitive counts (17 and 13) and the "four labs" / "five-step box" claims, as listed above.
- H1's "four things missing" includes one thing added. H10's "What it carries" contradicts its own test.
- Section A's premise is false today: only 5 handouts link the handbook. The Taylor citation is incomplete. B-2's line citation is wrong.
- The form tallies (16 stills, 16 loops, 4 scrubbers, 1 sim), the 56,000 words, the quadrature numbers and the tile fit all check out.

## Appendix: the reports as returned

Every row each agent returned, unedited except that line breaks and table bars inside a cell are escaped. The synthesis above is one agent's reading of these; where they differ, these are the record.

### Round 1: attack

#### L1-answer-risk

| id | verdict | objection | evidence | confidence | deciding question |
|---|---|---|---|---|---|
| H1 | keep | No objection found. Every element it calls out is already printed as a list, and no question asks students to work the list out. | curriculum/ph21x/ph21x-lab-handbook.md:34-39 prints all six elements; ph211-data-analysis-handout.md:111 "Make sure your plot includes all the required elements" | high |  |
| H2 | keep | No objection found. The tiles follow a square law, as r ∝ t² does, but PH 211 Lab 2 already prints both the model and the step that squares the column. | loops/make.mjs:41 "Square tiles cut from one sheet: mass goes as side squared"; ph211-data-analysis-handout.md:142 "r is proportional to t^2", :148 "create a new column ... that calculates t^2" | med |  |
| H3 | change | Re-flag Medium. Panels 2 and 3 choose the lowest and highest probable values and halve the range, which is exactly what Lab 3's discussion question asks groups to settle; panel 1 answers a reflection bullet. | ph211-uncertainty-handout.md:84 "Discuss with your group what you think the lowest probable value is ... What about the highest"; :213 "Can the 'true' value of a measurand ever be known?"; stills/ruler-1.svg "no one can say exactly where it is"; ruler-3.svg "The uncertainty is half the range."; the handbook is linked from Lab 3 at :237 | med | In curriculum/ph211/ph211-uncertainty-handout.md, does a question ask students to decide the lowest and highest probable values of a reading for themselves, and do docs/design/2026-12-20-visual-aids/stills/ruler-2.svg and ruler-3.svg show that decision already made for a ruler reading? |
| H4 | cut | Its stated content, "the rule for a digital instrument", is the rule Lab 3 asks students to write. Moving it to a balance display does not change the rule, and the row's own flag says "high", which the catalog's scale puts under Not proposed. | ph211-uncertainty-handout.md:119 "Write a description of the general rule for estimating the uncertainty in a digital instrument"; ph21x-lab-handbook.md:75 states no such rule; catalog.md:29-30 "High: it is the answer; listed under 'Not proposed'" vs catalog.md:53 "high on the stopwatch rows" | high | Does curriculum/ph211/ph211-uncertainty-handout.md ask students to write the general rule for a digital instrument's uncertainty, and does curriculum/ph21x/ph21x-lab-handbook.md state that rule anywhere? |
| H5 | keep | No objection found. The figure uses invented legs, the dominance terms are defined in the question itself, and its numbers check: √2 = 1.414, √10 = 3.162, √101 = 10.05. | ph211-uncertainty-handout.md:181 defines dominates and negligible; stills/quad-1..3.svg totals 1.4, 3.2, 10.05 (41%, 5%, 0.5%) recomputed | high |  |
| H6 | keep | No objection found. Both brackets are methods the handouts print word for word. | ph211-uncertainty-handout.md:170-171 half the difference and standard deviation; ph212-data-analysis-handout.md:112 "statistical uncertainty cannot be found until after you've taken your measurements" | med |  |
| H7 | change | Re-flag Medium for PH 211 Lab 3. Panel 2's caption, "same values, larger uncertainty: you cannot rule out that they are the same", is the general answer to Lab 3's question 4b, which no Lab 3 text prints. | ph211-uncertainty-handout.md:201 "How do those conclusions depend on the uncertainties?"; loops/agree-still.svg panel 2 text; catalog.md:96 lists H7 as serving Lab 3 | med | Does any text in curriculum/ph211/ph211-uncertainty-handout.md state how a verdict of agreement changes when the uncertainties grow, and does panel 2 of docs/design/2026-12-20-visual-aids/loops/agree-still.svg state it? |
| H8 | keep | No objection found. No question asks what the slope's uncertainty means; the handouts print how to get it. | ph212-capstone-handout.md:434-446 LINEST and its labelled output; ph211-designing-an-experiment-handout.md:196 | med |  |
| H9 | owner's call | He must rule on the printed propagation hint first. Beside it, the scrubber gives a different answer from the formula students are told to use. | ph212-sharing-and-comparing-handout.md:170 (also ph213-data-taking:171, model-building:260, analysis-and-testing:284, capstones) gives 2(Δx/x)² under the root, which is √2·Δx/x for w = x²; d(x²)/x² = 2·dx/x, the factor the scrubber shows (catalog.md:70-74) | high | For w = x², does the hint in curriculum/ph212/ph212-sharing-and-comparing-handout.md line 170 give a relative uncertainty of √2·Δx/x, and does the scrubber in docs/design/2026-12-20-visual-aids/interval/index.html give 2·Δx/x? |
| H10 | change | Re-flag High for PH 211 Lab 4, because its two rules are that lab's two hypotheses. The sim draws the two linearized graphs and their zero-intercepts, which is what Lab 4's analysis-plan question asks students to devise. | range/index.html:57-58 "Rule A: y is proportional to x" / "Rule B: y squared is proportional to x"; :143 "The two graphs a student would make: y against x, and y squared against x"; ph211-hypothesis-testing-handout.md:57 d ∝ h vs d² ∝ h; :137-138 "Describe the graphs you will use ... stating explicitly the outcomes that would either support or refute"; :163 zero height | high | Are the two rules in docs/design/2026-12-20-visual-aids/range/index.html the same pair of proportionalities as the two hypotheses in curriculum/ph211/ph211-hypothesis-testing-handout.md, and does the sim produce the graphs that that handout's analysis-plan question asks students to describe? |
| H11 | keep | No objection found. It is a worked example on an apparatus from no lab, of definitions the handbook prints. | ph21x-lab-handbook.md:102-108; ph211-designing-an-experiment-handout.md:164-174 asks for the list for the student's own experiment | med |  |
| H12 | keep | No objection found. | ph211-data-analysis-handout.md:89 already prints the reading of R² | med |  |
| H13 | keep | No objection found. The cycle and both outcomes are printed. | ph212-capstone-handout.md:181-189 five-step box with supported/modified | high |  |
| 211-2a | keep | No objection found. What the connecting lines claim is printed in the hint the picture sits beside, and no question asks it. | ph211-data-analysis-handout.md:70 "Adding lines to a scatter plot implies a relationship between the data points that might not exist." | high |  |
| 211-2b | change | Re-flag Medium. A class graph built from fitted constants against angle shows the shape of the a-versus-θ data, which acceleration-vs-angle parts a and e ask students to judge. | ph211-data-analysis-handout.md:194 "Copy the angle and slope data for the entire class"; :200 "What fit ... could you use to support or refute the model"; :214 "does the data support the model" | low | In curriculum/ph211/ph211-data-analysis-handout.md, does question acceleration-vs-angle ask students to judge the shape of the class's acceleration-versus-angle data, and would the class graph placed before it (catalog.md line 94) plot that same data? |
| 211-3a | owner's call | He must decide whether a loop of the ball leaving the ramp falls under section C's ban on "any simulation of the ball leaving the ramp" for this same lab. | catalog.md:223 "PH 211 Lab 3: any simulation of the ball leaving the ramp." vs catalog.md:100 "One roll: the ball leaves the ramp (start) and reaches the pad (stop)" | med | Does docs/design/2026-12-20-visual-aids/catalog.md propose, for PH 211 Lab 3, an animation of the same event that its section C excludes for that lab? |
| 211-4a | change | Re-flag Medium. The bench panel, labelled h, d and the drop, is the labelled set-up diagram that Part 2 asks students to draw, whatever Part 6 prints. | ph211-hypothesis-testing-handout.md:90 "Include a clearly labeled diagram that defines the relevant variables (such as h and d) and represents all important aspects of the experiment"; catalog.md:107 "the same labels on both: h, d, and the drop below the launch point" | med | Does curriculum/ph211/ph211-hypothesis-testing-handout.md ask students to draw a labelled diagram defining h and d for their set-up, and does catalog.md row 211-4a's bench panel carry those labels? |
| 211-4b | change | Re-flag Medium. The plumb-bob-to-mark measurement of d answers how d is measured, which the data-to-collect and set-up questions ask students to plan. | ph211-hypothesis-testing-handout.md:94 "what quantities will you need to measure ... List the steps you will follow"; :90 diagram question; only the equipment list hints at it, :46 | low | Does curriculum/ph211/ph211-hypothesis-testing-handout.md say anywhere outside its equipment list that d is measured from the plumb-bob point to the carbon-paper mark? |
| 211-5a | cut | The scrubber marks waiting, rolling and stopping on the three graphs. That is Part 0's question b, answered. | ph211-designing-an-experiment-handout.md:107 "Which part of the cart's motion are you interested in analyzing? Describe how you can identify where in your plot that part of the motion is happening."; catalog.md:114 | high | Does question get-familiar-with-data part b in curriculum/ph211/ph211-designing-an-experiment-handout.md ask students to identify where in the plot the rolling motion happens, which catalog.md row 211-5a shows labelled? |
| 211-6a | change | Flag it Low. "Low to medium" is not a level on the catalog's scale, and the handout prints both what the scrubber shows and when the block moves. | catalog.md:120 "Low to medium" vs the four levels at :26-30; ph211-describing-an-experiment-handout.md:71 "it will be only as large as needed"; :74 "At the moment the other forces exceed the maximum ... the object will begin to move" | low |  |
| 212-1a | keep | No objection found. One full swing is printed as the definition of period. | ph212-data-analysis-handout.md:68 "(how long it takes to complete one full swing cycle)" | med |  |
| 212-2a | change | Re-flag Medium. Marking which photogate crossings bound one period answers procedure part b, which asks how a period is obtained from each measurement. | ph212-extending-a-model-handout.md:161 "Make sure to address how you will get a value for the period from each measurement."; :183 the hint names the mode only | med | Does curriculum/ph212/ph212-extending-a-model-handout.md print which photogate crossings bound one period, or does it leave that to procedure part b? |
| 212-3a | keep | No objection found. The relation the loop shows is printed before the question that asks for it. | ph212-designing-experiments-handout.md:84 "a = αr"; :96 asks for that equation | high |  |
| 212-3b | cut | Its stated content, what each sensor measures before the software calculates anything, is the first half of both sensor questions, word for word. | ph212-designing-experiments-handout.md:142 "What quantity is the motion detector measuring directly and what quantities are being calculated"; :176 same for the photogate; catalog.md:148 | high | Do questions linear-motion-detector (a) and rotational-photogate (a) in curriculum/ph212/ph212-designing-experiments-handout.md ask what each sensor measures directly, which catalog.md row 212-3b says the picture shows? |
| 212-4a | keep | No objection found. A trace at one angle reveals nothing about how the period depends on angle. | ph212-hypothesis-testing-handout.md:112 record-observations asks for sources, not the method | med |  |
| 212-5a | keep | No objection found. The scrubber has no numbers, and what to look for is printed in the tips it sits beside. | ph212-sharing-and-comparing-handout.md:138 "Look for sharper nodes, larger antinodes, and less vibration at the oscillator." | med |  |
| 212-5b | cut | λ = 2L/n and "n counts antinodes" are already printed. The only thing the picture adds is the deliverable: the mode sketches students must draw from what they find. | ph212-sharing-and-comparing-handout.md:64 "λn = 2L/n ... counts the number of anti-nodes"; :131 "Include a sketch of each mode that you find." | med | Does question perform-experiment in curriculum/ph212/ph212-sharing-and-comparing-handout.md require a sketch of each mode found, and is λ = 2L/n with n counting antinodes already printed in that handout? |
| 212-5c | change | Re-flag Medium. Showing agreement as "the band they share" sets the criterion for several groups, which groups-agree asks students to define. | ph212-sharing-and-comparing-handout.md:190 "Did the results from every group agree? ... (Think about what is meant by significant.)"; catalog.md:162 "the band they share or do not" | med | Does curriculum/ph212/ph212-sharing-and-comparing-handout.md print a criterion for when more than two values agree, or does question groups-agree leave it to students? |
| 212-Ca | change | Re-flag Medium, and the loop must not use the practice file's data. A fit settling on that data shows A, B and C and their signs, which the try-it hint asks students to find. | ph212-capstone-handout.md:118 "Find the values for A, B, and C ... Which parameter is negative? What does that mean?"; catalog.md:168 "settles onto the practice data's form" | med | Does the hint at curriculum/ph212/ph212-capstone-handout.md line 118 ask students to find the practice data's A, B and C and which of them is negative? |
| 213-2a | change | Re-flag Medium and drop the undeflected-beam sentence. The built loop's text says where Δy is measured from, which measurement-plan asks students to explain. | loops/crt.svg desc "The total deflection is how far the spot lands from where an undeflected beam would land."; ph213-hypothesis-testing-handout.md:137 "include an explanation of how you'll find the zero point from which to measure Δy" | high | Does the text alternative in docs/design/2026-12-20-visual-aids/loops/crt.svg state the reference point for Δy, and does curriculum/ph213/ph213-hypothesis-testing-handout.md ask students to explain that reference point? |
| 213-2b | cut | The printed hint already says the zero moves. The picture adds the one remaining part of the answer: the undeflected spot is the zero. | ph213-hypothesis-testing-handout.md:137 measurement-plan; :140 "Each time you change VA you will change the zero-point"; catalog.md:183 "The undeflected spot, the deflected spot, and the measurement between them" | med | Does curriculum/ph213/ph213-hypothesis-testing-handout.md print what the zero point for Δy is, as opposed to only that it moves? |
| 213-3a | cut | A meter bar that changes as the black probe swings shows where the maximum and minimum fall. That is what probe-sweep and compare-prediction ask students to find, and field-direction-method asks them to describe the method. | ph213-data-taking-handout.md:105 "mark ... the position of the black probe that gave the largest potential difference ... smallest"; :109; :130 | high | Do questions probe-sweep, compare-prediction and field-direction-method in curriculum/ph213/ph213-data-taking-handout.md ask students to find where the reading is largest and smallest as the probe swings, and to describe that method? |
| 213-3b | keep | No objection found. All three representations are printed in the hint, and the choice stays with the student. | ph213-data-taking-handout.md:138-142 | high |  |
| 213-4a | keep | No objection found. The hint prints this exact point. | ph213-model-building-handout.md:86 "it takes at least three points to test the prediction of a straight line" | high |  |
| 213-4b | keep | No objection found. The arrangements and their series and parallel names are printed. | ph213-model-building-handout.md:156-166 | med |  |
| 213-5a | keep | No objection found. The table already prints resistance as the ratio of push to flow. | ph213-analysis-and-testing-handout.md:65-67 | med |  |
| 21X-Pa | change | Re-flag Medium. The page's car example is left unworked, so its free-body diagram, including which way friction points, is step 1 of the solution. | ph21x-problem-solving-strategy.md:48 is the last line, the problem statement only; :27-28 the sketch, diagram and coordinate system are step 1 | med | Does curriculum/ph21x/ph21x-problem-solving-strategy.md include any worked solution or diagram for its car-on-a-hill example, or does it end at the problem statement? |

- Thirds, top: H10, H4, 211-5a, 212-3b, 213-3a, 212-5b, 213-2b, 213-2a
- Thirds, middle: H3, H7, H9, 211-4a, 212-2a, 212-5c, 212-Ca, 21X-Pa, 211-3a, 211-2b, 211-4b, 211-6a
- Thirds, bottom: H1, H2, H5, H6, H8, H11, H12, H13, 211-2a, 212-1a, 212-3a, 212-4a, 212-5a, 213-3b, 213-4a, 213-4b, 213-5a

Notes beyond the rows:

```text
ATTACK ON THE FOUR-LEVEL DEFINITION (catalog.md:25-30).
(1) "None" means "about method and uses no lab's apparatus or data". That assumes no question asks for a method, and several do: ph211-uncertainty:119 (the digital-instrument rule), :201 (how conclusions depend on uncertainty), ph211-hypothesis-testing:137-138 (which graphs, which outcomes), ph212-designing-experiments:142/176 (what each sensor measures directly), ph212-sharing-and-comparing:190 (what "significant" means). So a None picture can be the answer: H4 and H10 are, and H3 and H7 nearly are.
(2) "Low" is checked only against the passage the picture sits beside. One handout carries many questions, and the picture is visible before all of them. 211-4a sits in Part 6 but answers the Part 2 diagram question (:90). 213-2a's alt text answers measurement-plan (:137).
(3) The flag is set per idea, but a handbook idea attaches to every lab. Risk belongs to the idea-and-lab pair: H4 is harmless in PH 212 and the answer in PH 211 Lab 3, and H10 is safe elsewhere but High in PH 211 Lab 4. The handbook is linked from inside those labs (ph211-uncertainty:237, ph211-hypothesis-testing:219).
(4) "Medium: the owner decides" defines no risk. It moves the decision to him without saying what the picture gives away.
(5) The scale is not applied. Row H4 carries "high" yet stays proposed, against :29-30; 211-6a's "Low to medium" is not a level; H2, H5 and 212-5c attach conditions ("with the invented tiles", "with invented values") that the level does not record.
(6) No level covers a picture that contradicts a printed method. H9 shows a factor of 2 where the hint gives √2, so a student following the picture gets a different number than the formula gives.

SECTION C ("Not proposed").
I found nothing in C wrongly excluded. Each bullet I checked is the lab's result or an answered question: find-constant-a :170-176, circuit-diagram :130, the damped-equation factors :170, the amplitude-period result in PH 212 Lab 2.
C is applied unevenly, though. By its own rule ("a student could read the answer off it") it should also hold 211-5a, 212-3b, 213-3a, H4 and H10 for PH 211 Lab 4. Its first bullet (:223) bans for PH 211 Lab 3 the same event that 211-3a animates (:100). The medium-risk list at :240-241 omits H3, H7 (for Lab 3), 211-4a, 212-2a, 212-5c, 212-Ca, 213-2a and 21X-Pa.

NUMBERS RECOMPUTED. quad panels: √2 = 1.414 (+41%), √10 = 3.162 (+5.4%, shown as 5%), √101 = 10.050 (+0.5%), all correct. ruler: interval 7.3 to 7.4 gives 7.35 ± 0.05, correct. Note 2: d(x²)/x² = 2·dx/x, while the printed hint gives √(2(Δx/x)²) = 1.414·Δx/x, so the discrepancy is real.

NOT CHECKED. I did not view the stopwatch images, the H1/H2 renders or the interval/ page in a browser. ph211-uncertainty:125-127 pairs alt text "The numbers 0.16" with the interval 1.55 to 1.65 s, which looks inconsistent; I could not confirm what the image shows. I did not read the sim-cart-on-track or sim-stretch-the-axis branches, PERTURB-REPORT, LEDGER, DECISIONS or DECLINED. I relied on catalog descriptions for unbuilt rows (211-2b, 211-4a/b, 212-2a, 212-Ca, 213-3a), so a build could make them safer or riskier.
```

#### L2-physics-stats

| id | verdict | objection | evidence | confidence | deciding question |
|---|---|---|---|---|---|
| H1 | change | Say it shows five items, not the six-item list: 'no connecting lines' and 'Scatter not Line Plots' are drawn as one, and 'Evaluate if it makes sense' is missing. | ph21x-lab-handbook.md:34-39 lists six items, two of them separate ('Do not connect the data points with lines.' / 'Make sure you create Scatter Plots and not Line Plots.'). stills/make.mjs PLOT_GOOD has 5 entries, one of them 'A scatter plot: points only, with no lines joining them.'; PLOT_BAD's 'Lines join the points.' adds something, it is not one of the 'four things missing'. | med | How many separate items does the Required Plot Elements list in curriculum/ph21x/ph21x-lab-handbook.md lines 34-39 have, and how many entries do PLOT_GOOD and PLOT_BAD in docs/design/2026-12-20-visual-aids/stills/make.mjs have? |
| H2 | keep | No objection found. Mass going as side squared for tiles cut from one sheet is true, and the fit recomputes to y = 0.301x - 0.01, R² = 0.9988. | loops/make.mjs:43-49 (K 0.3, sides 2-10, scatter); recomputed by node: slope 0.30067, intercept -0.0094, R² 0.99885 | high |  |
| H3 | change | Change the risk from Low to Medium: half a millimetre division (7.35 ± 0.05 cm) is, by direct analogy, the answer to the centimetre-markings question. | ph211-uncertainty-handout.md:107 'How might your estimate ... change if the meter stick only had markings for each centimeter ... What might your uncertainty be'; stills/ruler-3.svg '7.35 cm ± 0.05 cm', 'The uncertainty is half the range.' | med | Does curriculum/ph211/ph211-uncertainty-handout.md ask students what the uncertainty would be for a meter stick with only centimetre markings, and does stills/ruler-3.svg show a reading's uncertainty as half of one smallest division? |
| H4 | change | Change the risk to High for Lab 3: a balance display still states the 'general rule' for digital instruments that fill-in-blanks-rule asks students to write. | ph211-uncertainty-handout.md:119 'Write a description of the general rule for estimating the uncertainty in a digital instrument based on the information in the table.'; catalog.md:53 gives the risk as 'None on a balance display' | high | Does question fill-in-blanks-rule in curriculum/ph211/ph211-uncertainty-handout.md ask for a rule specific to stopwatches, or a general rule for any digital instrument? |
| H5 | keep | The triangle holds only for independent legs (make.mjs says so). Lab 3's reaction time and repeat spread are not independent, so no caption should tie the triangle to them. | stills/make.mjs:29 'Two independent sources are the legs'; ph211-uncertainty-handout.md:179 combines 'the stopwatch reading, the reaction time, and the statistical uncertainty'. Numbers check out: sqrt2 = 1.414 (41%), sqrt10 = 3.162 (5.4%), sqrt101 = 10.050 (0.50%) | med |  |
| H6 | keep | No objection found. Both brackets are the handout's own two methods. For five normal readings the half-range averages 1.16σ and the SD 0.94σ (simulated), so the two brackets honestly differ. | ph211-uncertainty-handout.md:170-171; node simulation 100,000 sets of n=5: half-range 1.163, SD 0.940 | med |  |
| H7 | change | Drop 'the stricter rule'. Panel 3 is the same overlap test applied to a prediction with zero width, not a stricter one. | ph212-extending-a-model-handout.md:168 'To confirm that a data point deviates ... the full range of its error bars should be outside your expectation'; agree-still.svg panel 3 'C's whole bar misses the line' | med | In curriculum/ph212/ph212-extending-a-model-handout.md line 168, is the condition for deviating from an expectation the same non-overlap test as for two points, applied to a single expected value? |
| H8 | change | Stop presenting the rocking line as 'what LINEST's second number means'. LINEST takes only the x and y data and gives a standard error from the scatter; error bars are not an input. | ph211-designing-an-experiment-handout.md:251 '=LINEST(y-data range, x-data range, TRUE, TRUE)'; ph213-analysis-and-testing-handout.md:288-292 (y and x ranges only); catalog.md:57 'What LINEST's second number means' | high | Do the LINEST instructions in curriculum/ph211/ph211-designing-an-experiment-handout.md and curriculum/ph213/ph213-analysis-and-testing-handout.md give LINEST any input other than the y and x data ranges? |
| H9 | owner's call | He must first rule on the exponent physics. Shown beside the six handouts, the scrubber's factor of 2 contradicts their hint, which gives a factor of √2. | interval/test.mjs section 2: relative uncertainty in 10%, out 19.8% (16.16 ± 3.2); ph212-sharing-and-comparing-handout.md:170 '2(Δx/x)^2, which is why exponents become multiplication factors' | high | For w = x², what relative uncertainty does the hint in curriculum/ph212/ph212-sharing-and-comparing-handout.md line 170 imply, and what does docs/design/2026-12-20-visual-aids/interval/test.mjs assert? |
| H10 | change | Rewrite 'What it carries' to match the sim's own tests: the value at zero already decides on the default 60-100 range; R² needs the wide 5-100 range. | range/test.mjs:90 '60 to 100: but the wrong line misses zero in over 98% of machines'; :91 '5 to 100: the right graph has the higher R squared in over 97%'; range/index.html:105 LO_DEFAULT = 60, HI_DEFAULT = 100. A node run: at 60-100 the intercept picks the right rule 99.5% (rule A) and 99.8% (rule B) | high | In docs/design/2026-12-20-visual-aids/range/test.mjs and index.html, does the intercept test already reject the wrong rule at the default 60-100 range, and at which range is R² shown to decide? |
| H11 | change | Correct 'four labs ask students to make this list'. At least eight handouts ask for the independent and dependent variables and the parameters. | ph211-capstone:133-134; ph211-describing-an-experiment:100; ph211-designing-an-experiment:167-174; ph212-capstone:221,253-254; ph212-designing-experiments:91-92; ph212-hypothesis-testing:101; ph212-sharing-and-comparing:93; ph213-data-analysis:96 | high | How many handouts in curriculum/ph21[123]/ contain a question asking students to identify the independent variable, the dependent variable and the parameters (or quantities held constant)? |
| H12 | change | Drop 'a trendline as a search': Excel computes a least-squares line in one closed-form step. Also, R² is a fraction of the variance, not a measure of the misses. | catalog.md:61 'A trendline as a search, and R² as a measure of the misses'; range/index.html:131-140 computes the same fit in closed form, with r2 = 1 - sse/syy | med | Is the ordinary least-squares slope in docs/design/2026-12-20-visual-aids/range/index.html linfit computed directly from sums, with no iteration, and is R² there defined relative to syy? |
| H13 | keep | Small point: the five-step box is in the PH 211 and PH 212 capstones only. PH 213's capstone says it in prose. | ph211-capstone-handout.md:90-99; ph212-capstone-handout.md:181-189; ph213-capstone-handout.md:81 (prose) | high |  |
| 211-2a | change | Show the Line Plot's real failure, x values drawn as evenly spaced categories, rather than a scatter with joining lines. The handbook gives these as two separate rules. | ph21x-lab-handbook.md:34 'Do not connect the data points with lines.' and :35 'Make sure you create Scatter Plots and not Line Plots.' are separate items; catalog.md:93 shows only 'what the connecting lines claim' | med | Does curriculum/ph21x/ph21x-lab-handbook.md list 'do not connect the data points' and 'Scatter Plots and not Line Plots' as one rule or as two separate rules? |
| 211-2b | change | Plot each group's reported a, not its fitted constant. The r-vs-t² slope is a/2, so 'a slope can be a data point' repeats line 201's slip. | ph211-data-analysis-handout.md:140 r = ½at²; :186 'Once all of the groups have reported the value of a'; :201 'Copy the angle and slope data'; :184-207 model a = g sinθ | med | In curriculum/ph211/ph211-data-analysis-handout.md, is the class graph's quantity the acceleration a (line 186, model a = g sinθ) or the trendline slope of r vs t², and how are the two related through r = ½at²? |
| 211-3a | cut | It animates the ball leaving the ramp, which the catalog's own section C rules out as 'any simulation of the ball leaving the ramp'. | catalog.md:223 'PH 211 Lab 3: any simulation of the ball leaving the ramp.'; catalog.md:100 'One roll: the ball leaves the ramp (start) and reaches the pad (stop)' | med | Does the Not-proposed list in docs/design/2026-12-20-visual-aids/catalog.md (section C) exclude any simulation of the ball leaving the ramp in PH 211 Lab 3, and does row 211-3a animate that event? |
| 211-4a | change | Change the risk from Low to at least Medium: a bench drawing labelled h and d is the 'clearly labeled diagram' the experimental-setup question asks students to draw. | ph211-hypothesis-testing-handout.md:90 'Include a clearly labeled diagram that defines the relevant variables (such as h and d)'; catalog.md:107 'Low: the mapping is printed in items A to C' | high | Does question experimental-setup in curriculum/ph211/ph211-hypothesis-testing-handout.md ask students to draw a labelled diagram defining h and d? |
| 211-4b | keep | No objection found. Measuring d from the plumb-bob point to the carbon mark, and reading the cluster as source f, is true and matches the handout. | ph211-hypothesis-testing-handout.md:45-46, 154-156 | med |  |
| 211-5a | cut | Tying each motion phase to the graphs answers part b. The physics is also off: the third phase is a bounce off the foam, not 'stopping'. | ph211-designing-an-experiment-handout.md:106 'Describe how you can identify where in your plot that part of the motion is happening ... after it bounces against the foam' | med | Does part b of get-familiar-with-data in curriculum/ph211/ph211-designing-an-experiment-handout.md ask students to identify where in the plot the rolling happens, and does it describe the end of the run as a bounce? |
| 211-6a | change | For the tilt, draw the maximum friction falling as μs·mg·cosθ. A fixed maximum is true only for the level pull. | ph211-describing-an-experiment-handout.md:65 'F^s ≤ μs F^N'; :77 the perpendicular part of gravity makes the normal force; :80 'tan(θ) ≤ μs' | high | In curriculum/ph211/ph211-describing-an-experiment-handout.md, does the maximum static friction μs·F^N on a ramp depend on the ramp angle through the normal force? |
| 212-1a | keep | No objection found. One there-and-back is the handout's own definition of a period. | ph212-data-analysis-handout.md:68 'how long it takes to complete one full swing cycle' | high |  |
| 212-2a | keep | No objection found. A gate at the bottom is blocked twice per swing, and crossings 1 to 3 bound one period, which is what the photogate's period mode reports. | ph212-extending-a-model-handout.md:183 'set the mode to "Timer or Period"' | med |  |
| 212-3a | change | Say the drop is the string post's radius r times the angle, not the flywheel's radius. A mark on the flywheel's rim would draw the wrong relation. | ph212-designing-experiments-handout.md:72 'string wound around the center post of the flywheel'; :80 'r is the distance from the attachment point of the string to the axis' | med | In curriculum/ph212/ph212-designing-experiments-handout.md, is r in a = αr the radius of the centre post the string winds on, or the radius of the flywheel? |
| 212-3b | cut | By the catalog's own scale this is High risk: what each sensor measures directly is the answer to part a of both sensor questions. | ph212-designing-experiments-handout.md:142 'What quantity is the motion detector measuring directly'; :176 'What quantity is the photogate measuring directly'; catalog.md:29 'High: it is the answer' | high | Do questions linear-motion-detector and rotational-photogate in curriculum/ph212/ph212-designing-experiments-handout.md ask what quantity each sensor measures directly? |
| 212-4a | keep | No objection found. Timing several periods and dividing reduces the reading uncertainty by the count, which is true. | ph212-hypothesis-testing-handout.md:111-112 | med |  |
| 212-5a | change | Show the driven end quiet only relative to the growing antinodes. A fixed-amplitude driver's own motion does not shrink at resonance. | ph212-sharing-and-comparing-handout.md:138 'Look for sharper nodes, larger antinodes, and less vibration at the oscillator.' | low | Does curriculum/ph212/ph212-sharing-and-comparing-handout.md line 138 say what 'less vibration at the oscillator' refers to: the string's driven end, or the oscillator unit itself? |
| 212-5b | keep | The physics is true (λ = 2L/n, n counts antinodes). Its only overlap is with the mode sketches that perform-experiment asks for, which the catalog already flags. | ph212-sharing-and-comparing-handout.md:64, :131 | med |  |
| 212-5c | change | Drop 'the band they share'. Six agreeing groups with ±1σ bars share one common band only about 28% of the time, and the handouts' rule is pairwise overlap. | node simulation, 200,000 sets, P(range ≤ 2σ): n=2 0.84, n=5 0.38, n=6 0.28; ph212-data-analysis-handout.md:196 and ph212-extending-a-model-handout.md:168 define agreement for two bars | high | Do the agreement rules in curriculum/ph212/ph212-data-analysis-handout.md line 196 and ph212-extending-a-model-handout.md line 168 compare two error bars at a time, or require one interval shared by all values? |
| 212-Ca | change | Use invented data, not the practice file. A curve settled on that file shows which parameter is negative, a question the hint asks. | ph212-capstone-handout.md:118 'Find the values for A, B, and C ... Which parameter is negative? What does that mean?' | med | Does the practice-data hint in curriculum/ph212/ph212-capstone-handout.md ask students which fitted parameter is negative? |
| 213-2a | keep | No objection found. The loop's kinematics (from rest, then a parabola at constant forward speed, then a straight line) are exactly the handout's three-region model. | ph213-hypothesis-testing-handout.md:53-55; loops/make.mjs:182-202 | high |  |
| 213-2b | cut | Showing the undeflected spot as the zero, then moving it, answers measurement-plan's request to explain how the zero point is found. | ph213-hypothesis-testing-handout.md:137 'include an explanation of how you’ll find the zero point from which to measure Δy' | high | Does question measurement-plan in curriculum/ph213/ph213-hypothesis-testing-handout.md ask students to explain how they will find the zero point for Δy? |
| 213-3a | cut | Any true sweep shows the reading peaking along the field and near zero across it. That is the answer to compare-prediction, even with no field drawn. | ph213-data-taking-handout.md:105 marks max and min positions; :109 'Compare your prediction of the electric field to the directions of maximum and minimum ΔV' | med | Does question compare-prediction in curriculum/ph213/ph213-data-taking-handout.md ask how the directions of maximum and minimum ΔV relate to the field? |
| 213-3b | keep | No objection found. Length, and width or colour, are the handout's own two options. | ph213-data-taking-handout.md:138-142 | high |  |
| 213-4a | keep | No objection found. It draws the hint's own statement. | ph213-model-building-handout.md:86 'it takes at least three points to test the prediction of a straight line' | high |  |
| 213-4b | change | Draw the sheets without the meter leads. Where the leads touch decides series versus parallel, which is the prediction Part 5 asks for. | ph213-model-building-handout.md:153-163 'predict what you will get ... One after the other ... Side-by-side ... Stacked' | low | Does Part 5 of curriculum/ph213/ph213-model-building-handout.md ask students to predict the combined resistance of each arrangement before measuring? |
| 213-5a | change | Label voltage's analogue as the pressure difference across the narrow pipe, not pressure. The table defines voltage as a difference between two points. | ph213-analysis-and-testing-handout.md:65 'energy difference per unit charge between two points ... Water Pressure (psi)' | med | In the table in curriculum/ph213/ph213-analysis-and-testing-handout.md line 65, is voltage described as a quantity at one point or as a difference between two points? |
| 21X-Pa | keep | No objection found. A car skidding up a slope has weight, normal force and kinetic friction down the slope, all derivable from the page's statement. | ph21x-problem-solving-strategy.md:27, :48 | med |  |
| F-exponent | keep | The finding is right. For w = x², Δw/w = 2Δx/x, but the hint's sum gives √2·Δx/x because it adds two copies of the same x in quadrature as if independent. | Derivation: dw = 2x dx, so Δw/w = 2Δx/x; in general \|α\|Δx/x, so the term under the root must be α²(Δx/x)². The hint reads in all six handouts: ph212-sharing-and-comparing:170, ph212-capstone:460, ph213-data-taking:171, ph213-model-building:260, ph213-analysis-and-testing:284, ph213-capstone:557, each saying 'we would add (Δx/x)^2 + (Δx/x)^2 = 2(Δx/x)^2, which is why exponents become multiplication factors'. interval/test.mjs passes 43/43 (ratio 0.198/0.1 = 1.98; simulation within 0.06 of 2) | high | For w = x² with uncertainty Δx, is the relative uncertainty Δw/w equal to 2Δx/x or √2·Δx/x, and which does the hint at curriculum/ph212/ph212-sharing-and-comparing-handout.md line 170 give? |
| F-stopwatch | keep | The finding is right. The picture shows 01.6 and the row says 1.55 to 1.65 s, but the alt text, and the file name too, say 0.16. | ph211-uncertainty-handout.md:125 '![The numbers 0.16 in a stopwatch display](...stopwatch-display-0-16.png)'; :127 '1.55 sec and 1.65 sec'; the image shows '01.6' | high | What number does curriculum/ph211/ph211-uncertainty-handout-media/stopwatch-display-0-16.png display, and what does its alt text at line 125 of the handout say? |
| F-stretch | keep | The finding is right and understated. The slider stops at +0.2, so no negative power is offered, and a force that weakens with distance needs a negative γ. | sim-stretch-the-axis:sims/stretch-the-axis/index.html:156 'min="0.2" max="4"'; :206 POWER_MIN = 0.2; ph213-data-analysis-handout.md:73 'F = kQ1^α Q2^β d^γ' | med | What is the lowest power the slider in sims/stretch-the-axis/index.html on branch sim-stretch-the-axis allows, and in what form does curriculum/ph213/ph213-data-analysis-handout.md give the exponent on distance? |

- Thirds, top: H8, H10, F-exponent, H9, 212-5c, 212-3b, 211-6a, H4, 213-2b, 211-2b, 211-3a, 213-3a
- Thirds, middle: H11, H7, H12, 211-4a, 211-5a, 212-Ca, 213-5a, H1, H3, 211-2a, 212-3a, F-stretch, F-stopwatch
- Thirds, bottom: H2, H5, H6, H13, 211-4b, 212-1a, 212-2a, 212-4a, 212-5a, 212-5b, 213-2a, 213-3b, 213-4a, 213-4b, 21X-Pa

Notes beyond the rows:

```text
NUMBER MISMATCHES. (1) Catalog section A: 'the word Linearization is in 17 handouts' and 'Sources of Uncertainty in 13' hold only for a case-sensitive grep. Case-insensitive counts are 18 (lowercase in ph213-data-analysis) and 16 (ph211-uncertainty, ph212-data-analysis, ph213-hypothesis-testing). Required Plot Elements 14 and What is Uncertainty 12 check out. (2) H11 'four labs ask students to make this list': at least 8 handouts do (row H11). (3) Section B, PH 211 Capstone: 'Analysis Methods box is a list of H7, H8 and H12 in words'. ph211-capstone-handout.md:152-155 holds trendline fit (H12), error-bar overlap (H7) and a constant from the slope. Nothing in it is slope uncertainty (H8). (4) H13 'the capstones' five-step box' is in two of three capstones (PH 211 lines 90-99, PH 212 lines 181-189); PH 213 has prose only (line 81). (5) H1 'four things missing': one of the four ('Lines join the points') is something added, not missing. (6) Section C's list of medium-risk items omits 211-6a, rated 'Low to medium'. (7) H10's 'What it carries' contradicts its own range/test.mjs:90-91.
VERIFIED, NO MISMATCH: 37 rows = 13 + 24; forms 16 stills, 16 loops, 4 scrubbers, 1 sim (tallied row by row); 8 built; handbook has 7 sections; 18 of 19 handouts link to the handbook or carry a section title (team-building has none); LINEST in 7 handouts; propagation in 6; Stretch powers 0.2 to 4; 'Ten groups' (the appendix has 10 data columns); quadrature stills 1.4/41%, 3.2/5%, 10.05/0.5% (sqrt2 = 1.4142, sqrt10 = 3.1623, sqrt101 = 10.0499); tile fit y = 0.301x - 0.01, R² = 0.9988 (recomputed); ruler 7.35 ± 0.05; report 'six handouts' with lab numbers checked against title lines; report 1.98 = 19.8%/10% (3.2/16.16 over 0.4/4); '20,000 values finds 2 within 3%' (the test's tolerance is 0.06 on 2); '56,000 words' (56,415 with front matter, 55,323 without). Read-only node runs pass: interval 43/0, range 51/0, loops 60/0, stills 71/0.
F-EXPONENT DETAIL: The LaTeX source in all six, {\alpha(\Delta x/x)}^{2}, would strictly mean α²(Δx/x)², which is correct. But it renders with no outer brackets, and every hint states the α(Δx/x)² reading explicitly. So a fix needs the hint, plus visible brackets in the equation. Side defects in the same boxes: ph213-capstone:549 and ph213-model-building:252 name the quantity f while the formula uses w; model-building:254 writes δw on the left.
CITATIONS: The report's 'Taylor, An Introduction to Error Analysis, chapter 3; I have not checked the section number' fails the exact-citation rule: no year, no edition, no section, and the author says it is unchecked. Cut it or complete it. The catalog makes no literature citations; note 1's appeal to the owner's post-lab reflection could not be checked here.
OTHER HANDOUT PHYSICS DEFECTS SEEN WHILE READING (outside the slice, for the owner): ph211-hypothesis-testing-handout.md:112 quadrature formula has (x_2)² where it should have (Δx_2)²; ph213-data-analysis-handout.md:132 calls R² 'the correlation coefficient' (r is; R² is the coefficient of determination); ph211-data-analysis-handout.md:201 says 'slope data' where :186 says the value of a.
NOT CHECKED: report's 'fourteen agents' and 'Rulings asked of the owner: 3; made by Claude: 22' (outside the lines I may read); D-0220/D-0221 text (not in DECISIONS.md on this branch); the 21X original PDF.
```

#### L3-earns-its-place

| id | verdict | objection | evidence | confidence | deciding question |
|---|---|---|---|---|---|
| H1 | keep | No objection found. The six-item list has no picture, and the built 'four things missing' panel also shows the connected-line error. | ph21x-lab-handbook.md:34-39 (six bullets, no figure); stills/plot-2.svg has a <polyline> joining the points plus missing units and title | high |  |
| H2 | owner's call | He must decide which one carries 'a power is not a zoom' for linearization: H2's loop or Stretch the Axis (D-0221). Building both pays twice for the same idea. | catalog.md:51 'The uneven slide is what separates a power from a zoom'; git show sim-stretch-the-axis:DECISIONS.md D-0221 title 'straightens a pasted graph by raising x to a power, and shows that this is not a zoom' | high | Do catalog.md row H2 and D-0221 (DECISIONS.md on branch sim-stretch-the-axis) both state that their purpose is to show that raising x to a power differs from a zoom? |
| H3 | change | Put it on the handbook page only. In Lab 3's box it rehearses, one question early, the lowest/highest/half-range exercise students do on Figure 1. | ph211-uncertainty-handout.md:63 photo of meter stick and ball; :83-88 'lowest probable value... highest' then hint 'half of the range' | med | In ph211-uncertainty-handout.md, does the 'What is Uncertainty?' box sit directly before a question asking for the lowest and highest probable values on a ruler photograph, followed by a half-the-range hint? |
| H4 | cut | The handout already shows this picture (displays beside intervals) and asks students to derive the rule from it. H4 states the rule the question asks for. | ph211-uncertainty-handout.md:119 'Write a description of the general rule for estimating the uncertainty in a digital instrument'; :125-136 three stopwatch displays with intervals | high | Does ph211-uncertainty-handout.md already contain a table of digital display images paired with value intervals, with a question asking students to state the general rule for a digital instrument's uncertainty? |
| H5 | keep | Minor: the lab's formula has three terms and a triangle has only two legs. The 10:1 panel holds: √101 = 10.05, 0.5% longer than the long leg. | ph211-uncertainty-handout.md:184 three-term quadrature formula; stills/quad-3.svg legs 240 and 24 px | med |  |
| H6 | keep | Weak: Lab 3 gives both methods in one plain sentence each. The loop adds only that a spread needs several trials. | ph211-uncertainty-handout.md:170-171 'half of the difference between the largest and smallest' / 'standard deviation' | low |  |
| H7 | keep | No objection found. The overlap rule and the stricter deviation rule are a dense paragraph in the handout, and drawn error bars are what the rule is about. | ph212-extending-a-model-handout.md:168 'To confirm that a data point deviates from your expectations, the full range of its error bars should be outside' | high |  |
| H8 | change | Drop the LINEST claim. A line rocking within the error bars is the max-min slope method, and LINEST takes no error bars, so the picture misexplains its second number. | ph212-designing-experiments-handout.md:342 '=LINEST(y-data range, x-data range, TRUE, TRUE)' (no uncertainty argument); :350 'uncertainty in slope' is the second cell; catalog.md:57 'What LINEST's second number means' | high | Do the LINEST arguments shown in ph212-designing-experiments-handout.md include any input for the data's error bars or measurement uncertainties? |
| H9 | keep | No objection found. It draws the plus-and-minus method a handout prints, and its 1/x² case shows asymmetry that words do not. | ph212-designing-experiments-handout.md:120-124 'Calculate the acceleration using the measurement minus its uncertainty' | med |  |
| H10 | change | Use a rule pair other than Lab 4's. The sim's Rule A (y ∝ x) and Rule B (y² ∝ x) are Lab 4's two hypotheses, so a student rehearses the lab's own decision. | range/index.html:57-58 'Rule A: y is proportional to x' / 'Rule B: y squared is proportional to x'; ph211-hypothesis-testing-handout.md:57 '(d ∝ h)' and '(d² ∝ h)'; catalog.md:102 lists H10 under Lab 4 | high | Are the two rules offered in range/index.html the same proportionalities as the two hypotheses in ph211-hypothesis-testing-handout.md's introduction? |
| H11 | cut | Which quantity is independent is a design choice, not something visible on an apparatus. A labelled drawing shows one arbitrary choice, and the handbook already gives examples. | ph21x-lab-handbook.md:106 'Examples could be the length of a track or the mass of an object'; ph212-designing-experiments-handout.md:92 'Which quantity might be used as the independent variable...' | med | Does any handout question ask students to choose which quantity in a given system serves as the independent variable, rather than read it off the apparatus? |
| H12 | cut | It teaches fitting as a search, which no handout uses or asks about. R² is already explained in words where trendlines are introduced. | ph211-data-analysis-handout.md:89 R² explained in words with cutoffs; grep -i 'least squares' curriculum/*/*.md returns nothing | med | Does any handout in curriculum/ mention least squares or ask how a trendline's parameters are found? |
| H13 | cut | The catalog itself concedes low payoff. The capstones already list the steps as a numbered list. | catalog.md:62 'low payoff, the words already do it'; ph211-capstone-handout.md:93-97 numbered steps from hypothesis to validity statement | high |  |
| 211-2a | cut | This duplicates H1's built second panel, which already draws connected points. The handout's sentence already gives the reason. | stills/plot-2.svg <polyline points=...>; ph211-data-analysis-handout.md:70 'Adding lines to a scatter plot implies a relationship between the data points that might not exist.' | high | Does stills/plot-2.svg draw its data points joined by a line, and does ph211-data-analysis-handout.md state why points should not be connected? |
| 211-2b | cut | Students do this live in class: the instructor adds the angles to the class chart. The handout narrates it in one paragraph. | ph211-data-analysis-handout.md:183 'your instructor will add additional information to the chart - the angle of the incline' | med |  |
| 211-3a | cut | The handout bolds the start and stop events already, and two events need no motion. The form is one rung too high and the sentence is enough. | ph211-uncertainty-handout.md:112 '**starting from when it leaves the ramp and ending when it hits the ground**' | med |  |
| 211-4a | keep | Weak: item a names the correspondence in words. Still, matching real heights to bench heights is spatial, and Figure 1 shows only the real side. | ph211-hypothesis-testing-handout.md:188 'dividing the height of the cliff... by the height from the floor to the bottom of the ramp'; :61 Figure 1 shows the cliff only | med |  |
| 211-4b | change | Make it a still, cost S. A carbon mark, the plumb point, the d arrow and a cluster are all static, and the equipment list already explains the plumb bob. | ph211-hypothesis-testing-handout.md:45-46 'Carbon paper' / 'Plumb bob (a pointed weight hanging directly below where the ball leaves the ramp)' | med |  |
| 211-5a | cut | At this exact step the student is running the real cart, with its three live graphs on screen. An M-to-L scrubber simulates the bench in front of them. | ph211-designing-an-experiment-handout.md:101 'measure a trial run of the cart going down the ramp'; :104 hint on displaying acceleration vs time | high | Does the get-familiar-with-data question in ph211-designing-an-experiment-handout.md have students record a real cart run and view its graphs in the software before part b? |
| 211-6a | keep | No objection found. The ≤ sign is abstract, a force sensor shows the pull but never the friction, and a slider is the right rung. | ph211-describing-an-experiment-handout.md:70 'it will be only as large as needed to keep the object stationary' | med |  |
| 212-1a | cut | The parenthesis already defines a period, and a real pendulum swings at the bench. A loop adds nothing that a third-term reader lacks. | ph212-data-analysis-handout.md:68 '(how long it takes to complete one full swing cycle)' | med |  |
| 212-2a | change | Place it at Part 2's uncertainty action, where students judge the period's uncertainty. In Part 3 it arrives after that judgment is made. | ph212-extending-a-model-handout.md:134-136 'Identify any source(s) of uncertainty in a measurement of the period' precedes :183 photogate hint in Part 3 | med | In ph212-extending-a-model-handout.md, does the action asking students to identify uncertainty sources in the period come before the Part 3 photogate hint? |
| 212-3a | cut | a = αr is printed, and the next question's answer is that printed line. The flywheel sits on the bench, so a loop at cost M restates one equation. | ph212-designing-experiments-handout.md:84 '$a = \alpha r$'; :97 'what is the equation that expresses one in terms of the other?' | med |  |
| 212-3b | cut | The picture is the content of the two questions it sits beside: what each sensor measures directly. | ph212-designing-experiments-handout.md:142 'What quantity is the motion detector measuring directly'; :176 'What quantity is the photogate measuring directly' | high | Do the two questions in ph212-designing-experiments-handout.md Week 1 Part 2 ask what each sensor measures directly? |
| 212-4a | cut | By Lab 4, students have measured periods in Labs 1 and 2. Lab 2 already makes them reason about timing several swings. | ph212-extending-a-model-handout.md:143 'If you allow the pendulum to swing more than once during a single trial, will that increase or decrease your measurement uncertainty?' | med |  |
| 212-5a | cut | The oscillator's frequency knob is the scrubber, live at the bench. The three tips are plain, and a simulated resonance rehearses a one-minute physical task. | ph212-sharing-and-comparing-handout.md:137-139 'Look for sharper nodes, larger antinodes, and less vibration at the oscillator.' | med |  |
| 212-5b | change | Make it a still of the four mode envelopes. Mode shapes are static, and the motion adds nothing to λ = 2L/n. | ph212-sharing-and-comparing-handout.md:64 'λn = 2L/n... counts the number of anti-nodes' | med |  |
| 212-5c | cut | This is H7 with more points. Minutes earlier the class's whiteboards put the real group values side by side. | ph212-sharing-and-comparing-handout.md:178-184 whiteboard with each group's measured value; catalog.md:162 'H7 with more than two values' | high |  |
| 212-Ca | cut | GA does this in one click on the practice file. It duplicates H12, and settling onto the practice data's form previews the parameter values the try-it asks for. | ph212-capstone-handout.md:107 'GA will find the best values of each parameter'; :118 'Find the values for A, B, and C... Which parameter is negative?' | med |  |
| 213-2a | cut | The handout already prints a CRT schematic of the bent beam and offers a disassembled tube to inspect. The loop adds only the speed-up, which the text states. | ph213-hypothesis-testing-handout.md:57 'A disassembled tube is also available for inspection'; :61 schematic image; :53 'accelerated horizontally' | med | Does ph213-hypothesis-testing-handout.md already include a schematic of the CRT showing the beam deflected, and mention a disassembled tube available to students? |
| 213-2b | cut | The hint right under the question already says it in one sentence. | ph213-hypothesis-testing-handout.md:140 'Each time you change V_A you will change the zero-point on the screen. Make sure you make each measurement from the new zero point.' | high |  |
| 213-3a | cut | With the holder in hand, the procedure takes a minute to grasp. A bar rising and falling with the probe's angle is the data the next question asks about. | ph213-data-taking-handout.md:105 'swing the black probe in a circle around it using the holder'; :109 'Compare your prediction... to the directions of maximum and minimum ΔV' | med |  |
| 213-3b | cut | The two-line hint names each representation concretely. A student needs no picture to know what a longer arrow means. | ph213-data-taking-handout.md:138-139 'length of the arrow proportional to its magnitude' / 'heavier arrows or different colors' | med |  |
| 213-4a | cut | The hint states the idea and its reason already, including the always-a-line-through-two-points example. | ph213-model-building-handout.md:86 'it takes at least three points to test the prediction of a straight line, since you can always draw a straight line between two points' | high |  |
| 213-4b | keep | No objection found. 'Side-by-side' is ambiguous for sheets with contact strips at opposite ends, and words cannot say which edges meet. | ph213-model-building-handout.md:162-163 'Side-by-side' / 'Stacked on top of each other'; :71 strips at opposite ends | med |  |
| 213-5a | cut | The table maps resistance to viscosity, but the proposal draws a narrow pipe, so the picture contradicts the table it animates. The lab's non-ohmic bulb is outside the analogy. | ph213-analysis-and-testing-handout.md:67 'Resistance to flow / viscosity'; catalog.md:203 'a narrow pipe and a resistor' | med | Does the water-analogy column of the table in ph213-analysis-and-testing-handout.md map resistance to viscosity or to pipe width? |
| 21X-Pa | keep | No objection found on value. Note that the page is a converted document credited to another instructor, so any figure is a ruled change to her page. | ph21x-problem-solving-strategy.md:27 '(the sketch and diagram are different!)'; :8 credit line; :11 status: converted; no image in file | high |  |
| P-A | change | Drop 'everything else waits on it'. B (exponent hint) and H (alt text) need no catalog ruling and can go first. | PERTURB-REPORT.md:186 'Everything else waits on it'; :187 B and :193 H touch no catalog row; cat curriculum/*/*.md \| wc -w = 56415 (the 56,000 holds) | high | Do pieces B and H in PERTURB-REPORT.md section 5 depend on any ruling of a catalog.md row? |
| P-B | keep | No objection found. The hint gives √2 for a square where the correct factor is 2. The six copies are confirmed across PH 212 and PH 213. | grep 'which is why exponents become multiplication factors' hits 6 files (2 in ph212, 4 in ph213); e.g. ph212-sharing-and-comparing-handout.md:170 | high |  |
| P-C | change | Gate it after the PH 211 appendix cuts (D-0201) and restate its reach as five handouts. No PH 212/213 handout links the handbook, so 'reaches most handouts' fails. | grep -l 'ph21x-lab-handbook' ph21[123]/*.md returns 5 files, all PH 211; ph211 Labs 3-7 still have '## Appendix – Reference Information'; DECISIONS.md D-0201 (3) 'the handbook changes ... only after PH 211 Labs 3 to 7's appendix copies are cut' | high | How many PH 212 and PH 213 handouts in curriculum/ link to ph21x-lab-handbook, and have PH 211 Labs 3 to 7's appendix copies been cut as DECISIONS.md D-0201 requires before the handbook grows? |
| P-D | owner's call | He must decide whether H2 or Stretch the Axis (D-0221) fills the linearizing gap. One to two sessions of motion infrastructure buys a second tool for it. | PERTURB-REPORT.md:189 payoff 'nearly every group needed help linearizing'; sim-stretch-the-axis:DECISIONS.md D-0221 targets the same skill | med | Do D-0221 (branch sim-stretch-the-axis) and catalog row H2 both target students' linearization of data? |
| P-E | keep | Weak: promoting a scrubber to a full house-sequence sim cuts against the catalog's own 'lowest form' rule. The one-session cost is plausible. | catalog.md:13 'Each idea gets the lowest form that carries its meaning'; PERTURB-REPORT.md:190 | low |  |
| P-G | cut | It depends on D and serves one lab. That lab already prints a CRT schematic and offers a disassembled tube. | ph213-hypothesis-testing-handout.md:57,61 | med |  |
| P-F | change | Before building, change the rules from Lab 4's own pair (y ∝ x, y² ∝ x). As specced it rehearses Lab 4's decision. | range/index.html:57-58; ph211-hypothesis-testing-handout.md:57 | high | Are the two rules in range/index.html the same proportionalities as the hypotheses in ph211-hypothesis-testing-handout.md line 57? |
| P-H | keep | No objection found. The image reads 01.6 but its alt text says 0.16, so a screen reader is told the wrong number. The fix takes minutes. | ph211-uncertainty-handout.md:125 alt 'The numbers 0.16 in a stopwatch display'; the PNG shows '01.6'; row's interval 1.55 to 1.65 s (:127) | high |  |
| P-I | change | Fold it into D as one of D's tasks. On its own it documents patterns nothing on the site uses unless D is ruled. | PERTURB-REPORT.md:194 'Minutes, with D'; docs/agent-reference.md has no motion or Play section (grep -i play/motion: none) | med |  |
| B-1 | change | The cost and reach do not hold. Handbook figures are gated on the PH 211 appendix cuts and reach only five linking handouts; PH 212/213 read their own appendix copies. | PERTURB-REPORT.md:200-201 'serve nearly every handout... one ruled change each in one file'; grep -l ph21x-lab-handbook = 5 PH 211 files; tests/test_handbook_repeats.py EXCEPTIONS lists PH 212/213 copies 'pending'; D-0201 (3) | high | Do the PH 212 and PH 213 handouts in curriculum/ link to the Lab Handbook, or carry their own copies of its sections (see tests/test_handbook_repeats.py EXCEPTIONS)? |
| B-2 | owner's call | He must decide whether TAs spend lab-intro minutes projecting loops. The payoff rests on his reflection, which I could not check, and it spends the intro time the bet calls short. | PERTURB-REPORT.md:204-210 'projected during the lab's first minutes'; 'the introduction is where the time is short' | med |  |

- Thirds, top: H1, H7, H5, H3, H9, 213-4b, 21X-Pa, 211-6a, H2, 211-4a, H6, 212-2a
- Thirds, middle: H8, H10, 213-2a, 211-4b, 212-5b, H11, 212-1a, 213-3b, 211-2a, H12, 212-Ca, 212-4a
- Thirds, bottom: H4, H13, 211-2b, 211-3a, 211-5a, 212-3a, 212-3b, 212-5a, 212-5c, 213-2b, 213-3a, 213-4a, 213-5a

Notes beyond the rows:

```text
THE LADDER AS A FRAMING. (1) It leaves out its strongest rung, the bench. Ten of the 24 per-lab ideas picture something the student is holding or watching at that moment: 211-5a (live cart graphs), 212-1a (pendulum), 212-3a (flywheel), 212-5a (oscillator knob), 213-2a (disassembled tube offered at line 57), 213-3a (probe holder), and others. 'Lowest form that carries its meaning' (catalog.md:13) is applied only among screen forms, so the ladder never asks whether the apparatus already carries the meaning. (2) It also leaves out the no-picture rung, 'the handout's sentence is enough'. Nine ideas restate a sentence that already states the point plainly: 211-2a :70, 211-3a :112, 213-2b :140, 213-4a :86, 213-3b :138-139, 212-3a :84, and others. (3) The loop/sim test ('watching gets a loop, predicting gets a sim', :22-23) never tests loop against still. Most loops show a static result in motion: 211-4b, 212-5b, 212-2a, 213-4a, 211-3a. And because Word and PDF print the still (:18), every loop must already work as a still for the download readers, so its motion is extra cost for screen readers alone. (4) 'Scrubber' is stretched: H9's second control is a formula radio set, and H10 is labelled cost L yet was built in-session as a mockup. The cost column is not comparable across rungs.
PREMISE OF SECTION A, FALSE TODAY. The grep counts hold: Linearization 17, Required Plot Elements 14, Sources of Uncertainty 13, What is Uncertainty 12, and 18 of 19 handouts match. But matching means each handout carries its own copy. Only 5 handouts link to ph21x-lab-handbook (all PH 211), and test_handbook_repeats.py EXCEPTIONS marks the PH 212/213 copies 'pending'. So a handbook figure reaches about 5 handouts, not 'most of the labs' (:45-46). D-0201 (3) also forbids handbook growth until PH 211 Labs 3-7's appendix copies are cut, and all five still have '## Appendix – Reference Information'.
NUMBERS RECHECKED. The form counts hold: 16 stills, 16 loops, 4 scrubbers, 1 sim, 37 in all. In quad-3 the 10:1 hypotenuse is √101 = 10.05, 0.5% over the long leg, as claimed. The H2/H1 tile data give slope ≈0.30 g/cm², consistent with plot-1's 'y = 0.301x'. Note 2's physics is right: for w = x², Δw/w = 2Δx/x, while the handout hint gives √2 (6 files confirmed). The perturb report's 56,000 words checks out at 56,415 (all curriculum .md).
FOUND IN PASSING. The PH 211 Lab 3 stopwatch PNG reads '01.6' but its alt text says '0.16' (ph211-uncertainty-handout.md:125), which confirms P-H. H8's 'what LINEST's second number means' is wrong physics: LINEST takes no error-bar input (:342 of the PH 212 Lab 3 handout).
NOT CHECKED. I did not open the owner's reflection notes, so B-2's and P-D's payoff claims are unverified. I did not see the 'fourteen agents' figure in the withheld brief. I did not render any mockup visually except the stopwatch PNG.
```

#### L4-accessibility

| id | verdict | objection | evidence | confidence | deciding question |
|---|---|---|---|---|---|
| FORM-still | change | Catalog says text alternative only (1.1.1); stills carry data, colour and text that also need 1.4.1, 1.4.11, 1.4.5 and, for multi-panel strips, a long description. Widen the WCAG cell. | catalog.md:17 'text alternative only (1.1.1)'. loops.html:37-39 shows a three-panel still with role=img and a one-paragraph desc. Word/PDF get a PNG (CLAUDE.md Pictures: 'PNG (headless Chrome)'), so labels inside are images of text (1.4.5) and the SVG title/desc do not travel; only Word descr alt text does. | med | In loops/loops.html, what text does a screen reader receive for the still at line 37, and do the SVG title/desc elements survive into the PNG that tools/media.py puts in the Word and PDF downloads? |
| FORM-loop | change | Catalog claims Play-tick satisfies 2.2.2. Weaker than stated: the built loop runs forever at 12 s with no reduced-motion rule, and sideways scroll at 375 px is the main reflow risk. | loops.html:97 '.lin-a{animation:12s linear infinite both}'; no prefers-reduced-motion rule in the file (grep). loops.html:13 'svg min-width: 640px' with 14 px SVG text, and :15 '.still, .anim { overflow-x: auto; }' with no tabindex, so a keyboard user cannot scroll it (2.1.1 Keyboard; 1.4.10 Reflow at 320 px, diagrams are a plausible exemption). Unticking the box is the stop control (2.2.2 Pause, Stop, Hide), so 2.2.2 is met, but the tick box is 24 px (loops.html:18), which is fine under 2.5.8. Colour: orange #D73F09 electrons rely on shape plus position, ok (1.4.1). | med | In loops/loops.html, does any rule respect prefers-reduced-motion, and does the horizontally scrolling .still/.anim container have tabindex or any other keyboard route to scroll? |
| FORM-scrubber | change | Catalog lists only 1.3.1, 2.1.1, 4.1.3. The built scrubber hides its visible radio labels from AT and supplies different spoken text, risking 2.5.3 Label in Name; it also needs 1.4.1, 1.4.11, 2.5.8 and 4.1.2. | catalog.md:19. interval/index.html:161 '<span aria-hidden="true">${f.label}</span><span style="position:absolute;left:-9999px">${f.say}</span>' so the accessible name differs from the visible label (2.5.3 Label in Name, 1.3.1). Positives: :167 aria-valuetext, :62 role=status aria-live=polite, :28 44 px slider. Dependence on script means the Word, PDF and plain-HTML downloads get a still only, which the catalog does say. | med | In interval/index.html around line 161, what is the visible text of each formula radio and what accessible name does it expose, and does the name contain the visible text? |
| FORM-sim | owner's call | The WCAG cell is a pointer to an existing floor, not a claim. Owner must decide whether a new sim must pass the full 2.2 AA audit (1.4.10 reflow, 2.5.7 Dragging, 2.5.8) or only the floor, since 'labels, status regions, 44 px targets' omits 2.5.7 and 1.4.10. | catalog.md:20 'the sims' existing floor: labels, status regions, 44 px targets, no colour-only meaning'. The floor omits 2.5.7 Dragging Movements (any canvas drag, as in a cart-on-track sim), 1.4.10 Reflow and 1.2.x/1.1.1 for canvas content. Read docs/agent-reference.md 'Sims' to confirm the floor's exact list. | low | What accessibility requirements does the 'Sims' section of docs/agent-reference.md list, and does it mention dragging alternatives, reflow at 320 px, or a text equivalent for canvas output? |

Notes beyond the rows:

```text
Hardest criteria by form. Still: 1.1.1 for dense figures (needs long description), 1.4.5 images of text in Word/PDF PNGs, 1.4.1. Loop: 2.2.2, 2.1.1 (unfocusable scroll region), 1.4.10 at 375 px (640 px min-width forces sideways scroll; diagram exemption is arguable), 1.2.1 (the figcaption ol is the alternative), reduced motion absent. Scrubber: 2.5.3, 4.1.2, 4.1.3, 1.4.11, and no function without script. Sim: 2.5.7, 1.4.10, 2.1.1 for canvas. Hard catalog rows: I did not read the per-row text, so none named from evidence. Only scroll behaviour and the HTML/Word downloads were not tested; I read sources only and ran no browser. Orange #D73F09 on white computes to about 4.56:1 (my arithmetic), passing 1.4.3 for text.
```

#### L5-build-cost

| id | verdict | objection | evidence | confidence | deciding question |
|---|---|---|---|---|---|
| H1 | keep | No objection found on cost: a script-drawn still with a test is S; shared integration costs are in extra. | docs/design/2026-12-20-visual-aids/stills/make.mjs (14,624 B), plot-1.svg 3,493 B, plot-2.svg 2,422 B; handbook lines 32-39 list six bullets, matching the six-item claim. | med | Does curriculum/ph21x/ph21x-lab-handbook.md under 'Required Plot Elements' hold exactly six list items? |
| H2 | change | Cost S counts only the figure; no build path places an authored animated SVG inline with a Play control, so price the loop host as its own item. | tools/filters/media.lua:126-141 inlines SVG only for class `drawn`; tools/media.py:105 builds those from `figures.svg(original, f["drawings"])` (the original Word file's drawings). Any other picture becomes `<img>` (media.lua:77-81, needs Word inch sizes), where loops.html's checkbox-sibling Play CSS cannot reach. | high | In tools/filters/media.lua and tools/media.py, can an SVG that does not come from a drawing in the original Word file be written inline into a lab page? |
| H3 | keep | No objection found on cost: three static ruler panels, S, built with a test. | stills/ruler-1..3.svg (1,738/2,011/2,131 B), stills/make.mjs rulerPanel() line 95. | med | Do stills/ruler-1.svg, ruler-2.svg and ruler-3.svg exist beside stills/make.mjs, and does stills/test.mjs check them? |
| H4 | keep | No objection found on cost: a display beside a number line is the same kind of figure as the built ruler panels. | stills/make.mjs rulerBase() line 81 already draws a scale; handbook line 76 'c) the sensitivity of your instruments (e.g. the digital scale)'. | low | Does the Lab Handbook's Sources of Uncertainty list item c name a digital instrument? |
| H5 | keep | No objection found on cost: three right-triangle panels, S, built. | stills/quad-1..3.svg (1,139/1,169/1,187 B), make.mjs quadCase() line 33. | med | Do stills/quad-1.svg to quad-3.svg exist and does stills/test.mjs check them? |
| H6 | keep | No objection found on cost: S to M is honest for one-at-a-time readings plus two brackets; no physics model. | loops/make.mjs linearizeAnimated() line 121 shows a staged-reveal loop at 6,554 B; the same machinery serves. | low | Is loops/linearize.svg a staged-reveal animation of about 6.5 KB drawn by loops/make.mjs? |
| H7 | keep | No objection found on cost: three panels, S, built as a still. | loops/agree-still.svg 5,186 B; loops/make.mjs agreeStill() line 292. | med | Does loops/make.mjs define agreeStill() and write loops/agree-still.svg? |
| H8 | change | Rocking the line between error-bar extremes does not show what LINEST's second number is, so M prices a figure that teaches the wrong quantity; show the extreme-slope method and drop the LINEST claim. | catalog.md:57 'What LINEST's second number means'; the handouts only say 'The uncertainty in the slope is the second box down' (ph212-capstone-handout.md:442). That box is Excel's standard error of the slope, which comes from residual scatter and never uses the error bars; the extreme-lines half-range is a different number. | med | In the handouts that use LINEST (for example curriculum/ph212/ph212-capstone-handout.md near line 442), do they say the slope uncertainty is computed from the data's error bars or from the fit's scatter? |
| H9 | change | M and 'built' hide the placement: as a sims/ page it costs the sim sequence and a handout link rule; as an inline scrubber it needs script, which the HTML download forbids. | interval/index.html (177 lines, 10,126 B) has no @font-face (0 matches; sims embed Open Sans per D-0026) and its interval/test.mjs sits in docs/design, never run by .github/workflows/verify.yml:64 (globs sims/*/test*.mjs only). tests/test_downloads.py:612 `assertNotIn("<script", text)`. No curriculum file links to sims/ (grep 0 hits). | high | Does tests/test_downloads.py's HTML-download test assert that the file contains no `<script` text? |
| H10 | keep | No objection found on cost: L is right and the mockup is already most of the code; remaining work is the font embed, moving it under sims/, and the sequence. | range/index.html 273 lines, range/test.mjs 11,242 B; Cart on a Track took 5 commits and +1,493 lines (spec 353, plan 284, sim 575, test 271) per `git diff --stat` of sim-cart-on-track from merge-base. | med | How many lines does the branch sim-cart-on-track add over its merge-base with this branch, and in which files? |
| H11 | change | S is priced from graphs and rulers; a labelled apparatus drawing with no source apparatus is illustration, not a plot, and none of the eight mockups is one. | stills/make.mjs functions are quadCase, rulerPanel, plotPanel only (lines 33-185); tools/figures.py exists because Word-drawn apparatus needed measured layout rules (docs/agent-reference.md:265-273). | low | Do any of the eight built mockups draw a physical apparatus (not a plot, ruler or triangle)? |
| H12 | keep | No objection found on cost: M for a settling-line loop with a computed R² is believable; linfit() exists. | loops/make.mjs linfit() lines 22-31 returns slope, intercept and r2. | low | Does loops/make.mjs export a function returning slope, intercept and r2 for given points? |
| H13 | cut | The catalog itself says low payoff and that the words already do it; a figure costs the full integration chain for nothing. | catalog.md:62 'S; low payoff, the words already do it'. Integration chain in extra. | high | Does the Lab Handbook's 'Predictions, Hypotheses, and Models' section already list the experiment cycle's steps in words? |
| 211-2a | change | Cost omits that this handout is still `converted`: one added picture fails check_unchanged until a first ruled change flips its status and retires both Word checks. | curriculum/ph211/ph211-data-analysis-handout.md:11 `status: converted`; tools/check_unchanged.py:117-134 (rebaselined only for ruled-change); CLAUDE.md 'Conversion first, then ruled changes'. The handbook already says 'Do not connect the data points with lines' (handbook:34). | high | What is the `status:` line in the front matter of curriculum/ph211/ph211-data-analysis-handout.md? |
| 211-2b | change | Same status block as 211-2a (a `converted` handout takes no new picture), and the loop also needs the inline-loop host: S to M understates both. | ph211-data-analysis-handout.md:11 `status: converted`; media.lua:126-141 inlines only `drawn` figures; Part 4 begins at line 179. | high | What is the `status:` line of curriculum/ph211/ph211-data-analysis-handout.md, and does tools/filters/media.lua inline any non-`drawn` image? |
| 211-3a | change | By the catalog's own scale a loop with physics is M, and a ball rolling then flying to a pad is physics; S is mislabelled. | catalog.md:34 'M: a loop with physics or a scrubber'; built crt.svg (a flight model, 41 keyframes, loops/crt.svg:22) is rated M at catalog.md:182. | med | In catalog.md's Cost definitions, which form is rated M, and how is the built CRT loop (213-2a) rated? |
| 211-4a | change | Two-panel scale-model illustration (cliff, river, town beside a bench) is apparatus art, not an S plot, and the handout already carries its own Figure 1 to match. | curriculum/ph211/ph211-hypothesis-testing-handout.md:61 existing figure of cliff, river and town; stills/make.mjs has no illustration primitives (functions at lines 20-185). | low | Does ph211-hypothesis-testing-handout.md already include a figure of the cliff, river and town at about line 61? |
| 211-4b | keep | No objection found on cost: M for a landing-cluster loop with invented scatter is believable. | Comparable to loops/crt.svg (6,020 B, M). | low | Is loops/crt.svg an animated SVG under 10 KB? |
| 211-5a | change | M to L straddles two classes: a cart with three linked graphs and a cursor is a sim by the catalog's own definition, with synthetic motion data and a Word still that cannot show a moving cursor. | catalog.md:36 'L: a sim taken through the house sequence'; the Cart on a Track sim (sims/cart-on-track on branch sim-cart-on-track) is 575 lines plus a 271-line test; catalog.md:114 itself notes risk Medium and lists it droppable at :241. | med | How many lines are sims/cart-on-track/index.html and test.mjs on branch sim-cart-on-track? |
| 211-6a | change | A Word still 'at one setting' cannot show an inequality that is about how the arrow grows then stops; cost needs a three-frame strip as well as the scrubber. | catalog.md:18-19 scrubber row says 'a still at one setting' for Word; catalog.md:120 'grows to match it, stops growing at its maximum'. Inline script is barred in the HTML download (tests/test_downloads.py:612). | med | Does the catalog's Form table say what a scrubber becomes in Word and PDF, and does tests/test_downloads.py forbid `<script` in the HTML download? |
| 212-1a | keep | No objection found on cost: S to M for a pendulum counter loop is believable. | Sinusoidal keyframes as in loops/crt.svg style; no new physics. | low | Is a pendulum loop's motion a closed-form function of time computed in a make script like loops/make.mjs crtPosition()? |
| 212-2a | keep | No objection found on cost: S to M, the same loop family as 212-1a. | As 212-1a. | low | Does loops/make.mjs generate animation keyframes from a position function? |
| 212-3a | keep | No objection found on cost: M for a coupled rotation and fall loop with marks is believable. | Geometry only (drop = r times angle); no solver. | low | Can the drop and the angle in this loop be computed from one closed-form relation without a solver? |
| 212-3b | change | S assumes the sensors' look is known; nothing in the handout or repo gives the motion detector, shield or photogate geometry, so drawing them means inventing hardware or measuring it. | Charter floor 5 'Nothing invented'; docs/agent-reference.md:265-273 shows hardware layout was measured from Word PDFs for original figures; no equipment drawing is among the eight mockups. | low | Does any file in the repo carry a drawing or dimensions of the PH 212 Lab 3 motion detector, shield or photogate spoke? |
| 212-4a | keep | No objection found on cost: a brackets-on-a-trace still with invented data is S. | plotPanel() stills/make.mjs:152 already draws traces. | low | Does stills/make.mjs draw a data plot with annotations? |
| 212-5a | change | M understates a resonance scrubber: nodes sharpening, antinodes growing and the driven end quieting needs a driven damped-string response model, and its Word still at one setting loses the point. | catalog.md:160; scrubber Word form is 'a still at one setting' (catalog.md:18). The built interval/ scrubber is a single function (177 lines), nothing like a driven-string model. | low | Does any built mockup compute a driven or damped resonance response? |
| 212-5b | keep | No objection found on cost: four sine shapes with labels, M is generous. | Closed-form standing waves; loops/make.mjs keyframe code exists. | low | Is a standing-wave mode shape a closed-form sine in x and t? |
| 212-5c | keep | No objection found on cost: same figure family as built agree-still.svg, S. | loops/agree-still.svg 5,186 B. | med | Does loops/agree-still.svg draw values with error bars on a common axis? |
| 212-Ca | keep | No objection found on cost: y = Ax + Bx^2 + C sin x is linear in A, B, C, so closed-form least squares gives the settling path; S to M holds. | curriculum/ph212/ph212-capstone-handout.md:118 gives the form. | med | Is the model y = A*x + B*x^2 + C*sin(x) linear in A, B and C? |
| 213-2a | keep | No objection found on cost: M, built, 6,020 B, with a test. | loops/crt.svg, loops/crt-still.svg 6,071 B; handout line 61 already has crt-schematic.png beside it, a layout matter not a cost one. | med | Do loops/crt.svg and loops/crt-still.svg exist and does loops/test.mjs check them? |
| 213-2b | keep | No objection found on cost: three simple panels, S. | Static geometry only. | low | Is this figure three static panels with no motion? |
| 213-3a | keep | No objection found on cost: M for a circular-sweep loop with a changing bar is believable. | Parametric circular motion plus a bar; no solver. | low | Can the probe's path and the bar be written as closed-form functions of time? |
| 213-3b | keep | No objection found on cost: one data set drawn three ways, S. | Static; colour must not carry meaning alone (catalog.md:21) adds a second cue, still S. | low | Is this figure static? |
| 213-4a | keep | No objection found on cost: a line, two points and a third, S. | Static geometry plus a short reveal. | low | Is this figure a plot of three points and a line with no model? |
| 213-4b | keep | No objection found on cost: three rectangle arrangements, S. | curriculum/ph213/ph213-model-building-handout.md:71 already pictures a rectangle with strips; rectangles are easy to script. | low | Does the ph213 model-building handout picture a rectangle with conductive strips at line 71? |
| 213-5a | keep | No objection found on cost: M for two synchronized flow animations is believable. | Parametric particle motion; same family as crt.svg. | low | Is each animation a set of particles moving along fixed paths at set speeds? |
| 21X-Pa | change | Cost omits that this page is `converted`: a new picture fails check_unchanged until its first ruled change; a sketch plus free-body diagram is also illustration, not S plot art. | curriculum/ph21x/ph21x-problem-solving-strategy.md:11 `status: converted`; tools/check_unchanged.py:117-134; its HTML cap 190,000 vs 164,146 measured (tests/test_downloads.py:581). | high | What is the `status:` line in curriculum/ph21x/ph21x-problem-solving-strategy.md? |

Notes beyond the rows:

```text
Costs the S/M/L scale leaves out entirely (each read from the code, none run):
1. Loop host. Only class `drawn` is written inline (tools/filters/media.lua:126-141), and drawn SVGs come from the original Word file's drawings (tools/media.py:105). An authored loop is therefore an `<img>` (media.lua:77-81, which also demands Word-inch width/height) and the checkbox-sibling Play CSS in loops.html cannot reach it. Needs a new filter path, Play CSS in themes/modern.css with dark tokens listed twice (D-0226, tests/test_theme_switch.py), a print rule hiding the control (the PDF is the built page printed by Chrome), and a quarto-only/QuartoOnlyCss check if it lands in site.css. Roughly 16 loop rows pay this once, not per row.
2. Word. media.py makes PNGs only for drawn figures (media.py:109). An authored still needs a committed PNG pinned by sha256 in `images:` (media.py:90-97) with Chrome-rendered bytes, or a new SVG-to-PNG step. I could not confirm Pandoc embeds SVG in docx. Only the owner can check what Word draws (CLAUDE.md Build), so each figure needs an owner Word check.
3. "A link back to the page" in Word, PDF, HTML: media.lua Link only rewrites `<lab>-media/<file>` and `<id>#<heading id>` (lines 142+); a figure needs an anchor and a rule, and tests/test_lab_handbook.py covers heading ids. For a sim there is no link rule at all, and no handout links to sims/ (grep 0 hits). Links point at LIBRARY_URL (render.py:40, the unlisted pages.dev host), so a printed link depends on that host.
4. Scripts. tests/test_downloads.py:612 forbids `<script` in the HTML download, so every scrubber (H9, 211-5a, 211-6a, 212-5a) is either a linked sims/ page or needs per-format stripping.
5. HTML caps. HTML_CAPS (test_downloads.py:573-595) are 10-30 KB over measured. Handbook headroom is 190,000 - 169,306 = 20,694 B. The five built stills (15,290 B) plus agree-still (5,186) and linearize-still (6,233) are 26,709 B raw, about 35.6 KB as base64 data URIs, so H1-H7 together burst the handbook cap; recap needs a measurement and an edit per lab.
6. Status. Two files are still `converted` (ph211-data-analysis-handout.md, ph21x-problem-solving-strategy.md), so 211-2a, 211-2b, 21X-Pa each need a first ruled change (D-0195) first.
7. Ruling and review: each passage is a D-0168 ruled change, ledgered in the instructor repo with drafter and approver; the owner reviews per figure. Landing is one PR at a time, with a production deploy read per merge (CLAUDE.md). That is a per-figure queue cost, not an hour.
8. CI wiring: the mockups' tests sit in docs/design and are not run; verify.yml:64 globs sims/*/test*.mjs only. Each make.mjs needs a CI step and a rule for regenerating, or the committed SVG drifts from its constants. Sims (H9, H10, scrubbers) also need Open Sans embedded (D-0026); the interval and range mockups embed none.
9. Sim sequence: Cart on a Track was 5 commits, +1,493 lines (spec 353, plan 284, sim 575, test 271) plus a D-0220 entry; the catalog's L matches that, but its M for scrubbers is a sim in all but name.
10. Maintenance: figures carry constants and wording; no test ties a figure to the handout text it sits beside, and test_handbook_repeats matches exact words so figure labels that restate a handbook passage are a review cost (D-0228).
11. The catalog's "serves 18 of 19 labs" holds for the Handbook page only; lab pages link to it (media.lua doc#id), so the lab's own Word and PDF carry a link, not the picture.
Could not check: Pandoc SVG-in-docx behavior; Word rendering; the per-row Handbook line placement for H6, H8, H12.
```

#### L6-record

| id | verdict | objection | evidence | confidence | deciding question |
|---|---|---|---|---|---|
| H1 | keep | No objection to the picture. Reach is overstated: only PH 211 handouts link the handbook, PH 212 and 213 keep their own copies. | grep 'ph21x-lab-handbook#' finds links only under curriculum/ph211/; curriculum/ph212/ph212-capstone-handout.md:356 carries its own '### Required Plot Elements'; DECISIONS.md:2082 (D-0202 (2)) downloads keep a link, no section filled in. | med | Which handouts under curriculum/ link to ph21x-lab-handbook, and do the PH 212 and PH 213 handouts hold their own Required Plot Elements text? |
| H2 | change | Change: fold it into D-0221's ruler or drop it; do not draw a second picture of 'a power is not a zoom'. | catalog.md:51 'The uneven slide is what separates a power from a zoom'; branch sim-stretch-the-axis DECISIONS.md:2335 'The uneven ruler is the one picture that separates a power from a zoom'; its spec lines 47-53. | high | In the Stretch the Axis design (D-0221 and its spec on branch sim-stretch-the-axis), which picture is named as the one that separates a power from a zoom? |
| H3 | change | Change: rate Medium and drop 'The uncertainty is half the range'; Lab 3 says 'One way' and the handbook never states the method. | stills/ruler-3.svg text 'The uncertainty is half the range.'; ph211-uncertainty-handout.md:83-88 question lowest-highest-probable plus hint 'One way of quantifying...'; ph21x-lab-handbook.md:61-65 has no lowest/highest/half-range. | high | What does the hint after question lowest-highest-probable in PH 211 Lab 3 say about half the range, and does the handbook section What is Uncertainty? state that method? |
| H4 | cut | Cut: it draws the rule that Lab 3 question fill-in-blanks-rule asks students to write; the catalog's own note concedes high risk. | ph211-uncertainty-handout.md:118-120 'Write a description of the general rule for estimating the uncertainty in a digital instrument'; catalog.md:53 'high on the stopwatch rows'. | high | What does question fill-in-blanks-rule in PH 211 Lab 3 ask the student to produce? |
| H5 | change | Change: rate Medium and drop the 10:1 panel; question three-estimates (a) has students judge 'dominates' versus 'negligible'. | ph211-uncertainty-handout.md:178-187 (three-estimates a: 'we say that source dominates ... negligible'); the passage is a question, not a 'quadrature box' (catalog.md:54); stills/quad-3.svg 'One source 10 times the other'. | med | In PH 211 Lab 3, what does part a of question three-estimates ask students to decide about their three uncertainty values? |
| H6 | keep | No objection found beyond one gap: the handout says only 'standard deviation', so the figure must pick sample or population. | ph211-uncertainty-handout.md:171 'calculate the standard deviation of your measurements' (no convention). | low | Does PH 211 Lab 3 specify sample or population standard deviation? |
| H7 | change | Change: name its home first; no handbook section exists, and the overlap rule is worded three different ways across the handouts. | ph211-uncertainty-handout.md:200 'we say that those measurements agree'; ph211-capstone-handout.md:153 'we cannot conclude that the measurements are distinct'; ph212-extending-a-model-handout.md:168 'you cannot rule out'; DECISIONS.md:2071 (D-0201 (4)) absorption is a later pass, one row per difference. | med | How do PH 211 Lab 3, the PH 211 Capstone and PH 212 Lab 2 each word the rule for when two error-barred measurements agree, and does the handbook have a section on it? |
| H8 | cut | Cut: steepest-and-shallowest lines is a method no handout teaches, and LINEST's second number takes no error bars, so it cannot explain it. | grep steepest\|shallowest over curriculum/ returns nothing; ph212-sharing-and-comparing-handout.md:290 '=LINEST(y-data range, x-data range, TRUE, TRUE)' and the line after: 'The uncertainty in the slope is the second box down'. | med | Does any handout teach a steepest-and-shallowest-line method for slope uncertainty, and what inputs does the LINEST call printed in the handouts take? |
| H9 | change | Change: ship only after the printed exponent hint is ruled; the scrubber's factor of 2 contradicts it, a handout wording change. | ph212-sharing-and-comparing-handout.md:170 (and ph213-data-taking-handout.md:171, four more) hint gives 2(dx/x)^2 under the root; the formula above it squares alpha*(dx/x), i.e. a factor 2; catalog.md:70-74 Note 2. | high | For w = x squared, what factor on the relative uncertainty does the printed formula give, and what does the printed hint under it give? |
| H10 | change | Change: its rules (y ∝ x, y² ∝ x) are Lab 4's two hypotheses and zero-height test; pick another pair or rate Lab 4 High. | range/index.html:57-58 'Rule A: y is proportional to x. Rule B: y squared is proportional to x'; ph211-hypothesis-testing-handout.md:76 'either d ∝ h or d^2 ∝ h'; :163 zero-height question; catalog.md:59 'None: the rule is drawn at random'. | high | Which two relationships does PH 211 Lab 4 have students test, and which two rules does range/index.html offer? |
| H11 | keep | No objection found. |  | low |  |
| H12 | change | Change: drop the counting R²; D-0221's design declines to show R² because a curved fit scoring near 0.93 is the trouble it answers. | branch sim-stretch-the-axis, docs/superpowers/specs/2026-12-14-stretch-the-axis-design.md:316 'Slope, intercept, R^2 ... a curved line scoring an R^2 near 0.93 is the trouble this tool answers'; catalog.md:61 'R² counts up as it settles'. | med | What reason does the Stretch the Axis design (section 11) give for not showing R squared? |
| H13 | cut | Cut: the catalog rates it 'low payoff, the words already do it'; the five-step box is in two capstones, not three. | catalog.md:62; ph211-capstone-handout.md:91 and ph212-capstone-handout.md:181 'Remember, an experiment always:'; no such box in ph213-capstone-handout.md though catalog.md:205 assigns it H13; handbook :80-86 has no five steps. | high | Which capstone handouts contain the 'Remember, an experiment always:' list? |
| 211-2a | cut | Cut: H1's flawed panel already shows joined lines, and Lab 2's hint already gives the reason (a relationship 'that might not exist'). | ph211-data-analysis-handout.md:70 'implies a relationship between the data points that might not exist'; stills/make.mjs PLOT_BAD 'Lines join the points.' | med | Does the H1 figure set already show a plot whose points are joined by lines, and what reason does the Lab 2 plotting hint give for not joining them? |
| 211-2b | change | Change: hold until D-0220's Lab 2 handout change and drop 'ten': students there set their own angles instead of getting ten supplied data sets. | ph211-data-analysis-handout.md:57 'ten data sets, each collected at a different ramp angle'; branch sim-cart-on-track DECISIONS.md:2333-2334 'students measure and set the angle'; STATE.md 'Lab 2's three cuts go with its sim's handout change'. | med | Under D-0220 (branch sim-cart-on-track), who sets the ramp angle, and what does STATE.md say goes with Lab 2's handout change? |
| 211-3a | cut | Cut: section C refuses 'any simulation of the ball leaving the ramp' for Lab 3; this loop is one; its pace sets a flight time. | catalog.md:223 vs :100 (ball leaves the ramp, reaches the pad); ph211-uncertainty-handout.md:112 bold sentence is already printed. | high | Does catalog section C list a Lab 3 simulation of the ball leaving the ramp as not proposed, and does row 211-3a animate that event? |
| 211-4a | change | Change: rate Medium: 'which bench length stands for which real one' is recommendation (a), the scaling factor; Figure 1 has no 'drop' label. | ph211-hypothesis-testing-handout.md:188 'Determine the scaling factor ... dividing the height of the cliff ... by the height from the floor to the bottom of the ramp'; Figure 1 alt (line 61) labels only h and d; catalog.md:107. | med | What does part a of question recommendation in PH 211 Lab 4 ask the student to determine, and which quantities does Figure 1 label? |
| 211-4b | change | Change: rate Medium and place it after Part 3; Part 2 questions experimental-setup and data-to-collect have students define how d is measured. | ph211-hypothesis-testing-handout.md:90 'diagram that defines the relevant variables (such as h and d)'; :93 data-to-collect; equipment line defines the plumb bob. | low | Which PH 211 Lab 4 questions before Part 3 ask students to define or plan the measurement of d? |
| 211-5a | cut | Cut: it labels waiting, rolling and stopping, which get-familiar-with-data (b) asks students to find on their own plot; the catalog rates it Medium. | ph211-designing-an-experiment-handout.md:107 'Which part of the cart's motion ... how you can identify where in your plot'; :192 'only evaluate data taken during the time the cart was rolling'; catalog.md:114,241. | high | What does part b of question get-familiar-with-data in PH 211 Lab 5 ask the student to identify? |
| 211-6a | change | Change: drop '(or the tilt)'; a tilt slider where the block goes is Experiment 1 itself, the bench substitute section C forbids. | ph211-describing-an-experiment-handout.md:89 Experiment 1 'block will start moving at a ramp angle ... tan(θ) = μs'; :83 'the key is noting values just as the block begins to move'; catalog.md:218-219 (section C rule), :120. | med | In PH 211 Lab 6, what does Experiment 1 have students find, and does row 211-6a's tilt slider let a student find it on screen? |
| 212-1a | keep | No objection found; it should be the only 'period' picture, since 212-2a and 212-4a repeat it. | ph212-data-analysis-handout.md:68 'how long it takes to complete one full swing cycle'. | low |  |
| 212-2a | change | Change: fold into 212-1a and rate Medium; procedure (b) makes students say how they get a period, and marking which crossings bound it answers that. | ph212-extending-a-model-handout.md:161 'Make sure to address how you will get a value for the period'; :183 photogate hint says only 'Timer or Period'; catalog.md:140 rates Low. | med | What does part b of question procedure in PH 212 Lab 2 ask, and what does the photogate hint say about which crossings give a period? |
| 212-3a | change | Change: draw only the printed a = αr; 'drop equals radius times angle' is a displacement relation the handout never prints. | ph212-designing-experiments-handout.md:84 prints 'a = \alpha r' only; catalog.md:147 'marks show the drop equal to the radius times the angle turned' while claiming 'the printed relation between the two accelerations'. | med | Which relation does PH 212 Lab 3 Week 1 Part 1 print between the hanging mass and the flywheel? |
| 212-3b | cut | Cut: both sensor questions open with 'what quantity is measured directly'; the still answers them, High risk by the catalog's own definition. | ph212-designing-experiments-handout.md:139-142 (linear-motion-detector a) and :173-176 (rotational-photogate a) 'What quantity is the ... measuring directly'; catalog.md:29-30 defines High; :148. | high | What does part a of each of the two sensor questions in PH 212 Lab 3 Week 1 Part 2 ask? |
| 212-4a | cut | Cut: Part 3 never mentions reading a period; how it is collected is Part 2's describe-experiment (c), and 212-1a already covers 'period'. | ph212-hypothesis-testing-handout.md:102 'Describe your procedure for data collection'; :111 record-observations text has no period or graph reading; the 'several beat one' point is in PH 212 Lab 2 (ph212-extending-a-model-handout.md:~140). | med | What does question record-observations in PH 212 Lab 4 ask, and does it mention reading a period off a graph? |
| 212-5a | keep | No objection found. |  | low |  |
| 212-5b | cut | Cut: perform-experiment asks students to sketch each mode they find; a labelled n = 1 to 4 loop is that sketch. | ph212-sharing-and-comparing-handout.md:131 'Include a sketch of each mode that you find'; :~60 hint prints λn = 2L/n; catalog.md:161 concedes Medium. | high | What does question perform-experiment in PH 212 Lab 5 ask students to include for each mode? |
| 212-5c | change | Change: draw pairwise overlap, the handouts' rule; a 'band they share' is a stricter common-intersection test no handout states. | ph212-extending-a-model-handout.md:168 'if the error bars for two measurements overlap, you cannot rule out ... the same'; ph211-uncertainty-handout.md:200; catalog.md:162 'the band they share'. | med | Do the handouts state the agreement rule for two measurements or for every group sharing one common band? |
| 212-Ca | change | Change: merge into H12 and show no fitted values; the practice asks for A, B, C and 'which parameter is negative'. | ph212-capstone-handout.md:118 'Find the values for A, B, and C ... Which parameter is negative? What does that mean?'; catalog.md:61 vs :168 same fit-settling loop. | med | What does the Try it out box in the PH 212 Capstone ask students to find from the practice file? |
| 213-2a | change | Change: say what it adds to Figure 1, which already draws these regions with VA and VD; call region 2 'vertical'. | ph213-hypothesis-testing-handout.md:61 Figure 1 alt: 'horizontal accelerating region ... vertical deflecting region'; loops/crt.svg labels 'sideways push'. | low | What regions and labels does Figure 1 in PH 213 Lab 2 already show, and what does crt.svg call the second region? |
| 213-2b | cut | Cut: its panels (undeflected spot, then a moved zero) answer measurement-plan and restate the hint printed under it. | ph213-hypothesis-testing-handout.md:136-137 'explain how you'll find the zero point'; :140 'Each time you change VA you will change the zero-point'; catalog.md:183. | high | What does question measurement-plan in PH 213 Lab 2 ask, and what does the hint under it already say? |
| 213-3a | cut | Cut: its meter-reading bar shows where the reading peaks, which probe-sweep and compare-prediction have students find; section C bars the same for Lab 3. | ph213-data-taking-handout.md:105 'mark ... the black probe that gave the largest potential difference'; :109 compare-prediction; catalog.md:189 'a bar shows the meter reading changing'; :235 section C. | med | What do questions probe-sweep and compare-prediction in PH 213 Lab 3 ask students to find, and does 213-3a show it? |
| 213-3b | keep | No objection found. |  | low |  |
| 213-4a | cut | Cut: the hint already says 'you can always draw a straight line between two points'; the catalog cuts H13 on that ground. | ph213-model-building-handout.md:86; catalog.md:62 vs :196. | low | Does the PH 213 Lab 4 hint on the minimum number of data points already state that two points always make a line? |
| 213-4b | change | Change: rate Medium; draw sheets only, no strips, leads or current, since where they connect decides series versus parallel (predict-combinations). | ph213-model-building-handout.md:160-166 list (series / side-by-side / stacked, hints name series and parallel); :172 predict-combinations; catalog.md:197 rates Low. | low | What does question predict-combinations in PH 213 Lab 4 ask, and what do the list's hints say about series and parallel? |
| 213-5a | change | Change: show no flow-to-push proportion (the lab has students discover it) and use the table's 'resistance to flow / viscosity', not a narrow pipe. | ph213-analysis-and-testing-handout.md:36 'you will discover this relationship for yourself'; :67 'Resistance to flow / viscosity'; catalog.md:203 caption 'where the analogy stops' is new handout wording, a separate D-0168 passage. | med | What water analogy does the PH 213 Lab 5 table give for resistance, and what does the lab's opening say students will discover? |
| 21X-Pa | change | Change: hold until the author supplies her source; the page stops at the problem statement, so a diagram would write step 1 of her solution. | docs/owner-tasks.md 'the example stops at its problem statement, with no worked solution. Ask the author'; ph21x-problem-solving-strategy.md:10 credit 'Dr. Rebecka Tumblin', :48 problem statement; status converted. | med | Does the problem-solving page include a worked solution to its example, and what does docs/owner-tasks.md say to do about that? |
| P-A | change | Change: say B, H and I do not wait on the catalog; they fix printed handouts or document patterns, not catalog rows. | PERTURB-REPORT.md:186 'Everything else waits on it' vs :187 B (exponent hint), :193 H (alt text), :194 I (prose). | med | Does piece B, H or I depend on any catalog row being ruled? |
| P-B | change | Change: land one PR across all six copies inside the PH 212 and PH 213 item review (STATE step 5), not as its own pass. | grep 'exponents become multiplication factors': ph212-capstone, ph212-sharing-and-comparing, ph213-analysis-and-testing, ph213-capstone, ph213-data-taking, ph213-model-building (six); STATE.md '(5) next, the owner's item review: PH 212, PH 213, then PH 211'; D-0191 same-PR rule. | med | Which handouts carry the exponent hint, and what does STATE.md name as the next landing step for PH 212 and PH 213? |
| P-C | change | Change: H5 and H7 have no handbook passage; handbook figures reach only PH 211's web pages (D-0202), and the figure path draws from an original. | catalog.md:54,56 'handbook has no passage'/'no handbook section yet'; DECISIONS.md:2082 D-0202 (2); tools/media.py:~108 figures.svg(original, ...); DECISIONS.md:2049 D-0199. | med | Which handbook sections exist, which handouts link to them, and what does tools/media.py draw figures from? |
| P-D | change | Change: drop the linearization loop; D-0221, where the owner chose a tool over teaching the rule, already holds that lesson. | PERTURB-REPORT.md:189; branch sim-stretch-the-axis DECISIONS.md:2335 'Asked whether to teach the rule in Excel or build the tool, he ruled the standalone tool'; no motion decision exists in DECISIONS.md (grep). | med | What did the owner rule in D-0221 when asked whether to teach the linearization rule in Excel or build a tool? |
| P-E | change | Change: ship only after B and settle its form: the catalog calls H9 a half-session scrubber, this row a house-sequence sim. | PERTURB-REPORT.md:190 vs catalog.md:58 'Scrubber ... M'; DECISIONS.md:2335 on sim-cart-on-track: 'The handout is not changed and the site does not say which lab' (LEDGER.md:314 entry 52). | med | Does the catalog classify H9 as a scrubber of cost M or as a sim, and does LEDGER 52 allow the site to say which lab a sim serves? |
| P-F | change | Change: the rules are Lab 4's own hypotheses, so the 'usable in any lab' payoff is also a Lab 4 answer risk; rule on a score first. | range/index.html:57-58 and :257 (state.checked, state.right score); ph211-hypothesis-testing-handout.md:76; PERTURB-REPORT.md:191. | high | Do the two rules in range/index.html match the two hypotheses in PH 211 Lab 4, and does the page keep a score? |
| P-G | change | Change: Figure 1 in that lab already draws the three regions; state what the loop adds, and it waits on D's motion ruling. | ph213-hypothesis-testing-handout.md:61 (Figure 1 alt text), :51-55 three-item list; PERTURB-REPORT.md:192. | low | Does PH 213 Lab 2 already include a schematic of the CRT's regions? |
| P-H | change | Change: PH 211 Lab 3 is ruled-change, not converted, so the alt-text fix is a declared ruled passage under D-0195, not 'minutes'. | ph211-uncertainty-handout.md:11 'status: ruled-change'; DECISIONS.md:1958 D-0195; CLAUDE.md 'A wording change comes after ... Each change is reviewed in its PR's diff'; alt on handout :125 reads 'The numbers 0.16' beside inference 1.55-1.65. | high | What is the status line in PH 211 Lab 3's front matter? |
| P-I | keep | No objection found; it must wait for D's ruling, as its own row says. |  | low |  |
| B-1 | change | Change: false that all 13 carry no lab's answer (H4, H10) or reach most handouts (PH 212, 213 keep copies); H2 belongs to D-0221. | ph211-uncertainty-handout.md:118-120 (H4); ph211-hypothesis-testing-handout.md:76,163 (H10); no handbook links in curriculum/ph212 or ph213; D-0201 (4) DECISIONS.md:2071 defers absorbing their copies; D-0221. | high | Which handouts link to the Lab Handbook, and which lab questions do H4 and H10 overlap? |
| B-2 | change | Change: project D-0221's ruler, not a new loop; the owner chose a student tool over teaching the rule, which a TA-led loop reopens. | PERTURB-REPORT.md:204-210; branch sim-stretch-the-axis DECISIONS.md:2335 rationale (tool ruled over teaching the rule in Excel). | low | Which option did the owner rule in D-0221 for first teaching linearization, and what does bet B-2 propose instead? |

Notes beyond the rows:

```text
RECORD CHECKS NOT IN A ROW. (1) Wording changes flagged (separate ruled passages under D-0168/D-0195, apart from the picture): H3 (the 'half the range' sentence), H7 (no home; needs a handbook section via D-0201 (4)), H9 and P-B (the exponent hint, six handouts), 213-5a (caption on where the analogy stops), 21X-Pa (page is still status converted; first change flips it), 211-2b (waits on the Lab 2 handout change under D-0220), H13 (handbook lacks the five-step text). Every handout except PH 211 Lab 2 and the problem-solving page is ruled-change, so any picture added to one is a declared passage. No ruling yet covers a picture authored here: D-0198 (4) pins pictures drawn from the original's source_part, D-0199 leaves figures from an original unchecked; the first such picture sets precedent. (2) Catalog claims against the record: Lab 3's 'quadrature box' is inside question three-estimates (ph211-uncertainty-handout.md:178-187), not a box. 'Already on the site: the Modified Electric Force sim' under PH 213 Lab 1 contradicts LEDGER.md:314 (entry 52, no claim which lab a sim serves) and the handout links an outside 'Force Calculator' (ph213-data-analysis-handout.md:77); likewise D-0220 says 'the site does not say which lab' while catalog.md:87-89 names Lab 2 for both sims. The Lab 1 note on D-0221's 0.2 to 4 range is understated: D-0221 lists negative powers among its alternatives and takes rising data only, so a falling force law is outside it. The catalog says Lab 2 data are 'ten groups'; the handout says ten data sets shared by groups. (3) Section A reach: only PH 211 Labs 3 to 7 link the handbook; PH 212 Labs 1 to 5 and the capstone each carry their own copies of Required Plot Elements, What is Uncertainty?, Sources and Linearization; D-0201 (4) defers absorbing them, and D-0202 (2) keeps downloads to a link, so the catalog's 'works in Word and PDF' holds only for a picture placed in the handout itself. (4) Overlaps with the two proposed sims: H2 and H12 with D-0221; 211-5a and 211-2b with D-0220 (it deliberately shows no velocity or acceleration; 211-5a shows both). Nothing duplicates sims/modified-electric-force. (5) Handout error found on the way, not in a row: PH 211 Lab 4's quadrature hint prints (x2)^2 without the delta (ph211-hypothesis-testing-handout.md:123); it would sit beside H5. (6) NOT CHECKED: Note 1's 'owner's own post-lab reflection' lives outside the repo (not opened); H2's 'the sentence students ask about' has no source in the repo; the mockups' accessibility and Play behaviour (another lens). (7) Incidental: a grep for 'stopwatch' printed PERTURB-REPORT.md lines 77 to 80 in its output, outside my range; P-H's verdict rests on the handout alone (ph211-uncertainty-handout.md:125 alt '0.16' against the 1.55 to 1.65 inference), not on those lines.
```

#### M-stills

| id | verdict | objection | evidence | confidence | deciding question |
|---|---|---|---|---|---|
| M-H1 | change | Change: add numbered markers for the handbook's legend rule and sense-check, or say in the catalog that the picture covers only four of the six items. As built, it is cut to 360-wide, shrinking to 11.4 px text at 375 px. | curriculum/ph21x/ph21x-lab-handbook.md:34-39 lists six bullets (no lines; scatter not line; evaluate if the plot makes sense; title, labels, units; legend rule; equation and R²). make.mjs:170-171 places only markers 1,2,2,3,4. The legend rule appears only as caption item 5 in stills.html:219, and 'evaluate if the plot makes sense' appears nowhere. catalog.md:50 says 'the six-item list as one picture'. Browser at 375 px: plot svgs render at scale 0.876, so the 13-unit tick text is 11.4 px, while test.mjs 'no wider than 360, so a phone shows it near full size' passes. | high | How many bullets does the 'Required Plot Elements' section of curriculum/ph21x/ph21x-lab-handbook.md contain, and how many distinct numbered markers (the 5 circles r=11) do the plot-1.svg and stills/make.mjs lines 168-172 draw? |
| M-H3 | change | Change: panel 2 should not fix the interval at the two neighbouring marks; label it as the reader's own judgement. Otherwise it teaches 'half a division' as the answer to the handout's own discussion questions. | curriculum/ph211/ph211-uncertainty-handout.md:78-79 (#ph211-uncertainty:lowest-highest-probable) asks groups to decide the lowest and highest probable values. Lines 107-108 (centimeter-markings) ask what the uncertainty would be with coarser marks. ruler-2.svg draws the two dashed lines on the adjacent mm marks 7.3 and 7.4 and says 'The edge is somewhere between these two marks.' Panel 3 gives 7.35 ± 0.05 and 'The uncertainty is half the range.' The block edge is drawn at 7.36 (make.mjs:73 EDGE: 7.36), so a narrower honest interval exists. Panel 1 says no one can say where the edge is, but panel 2 asserts certainty between marks while the heading says 'probable'. The catalog's 'Low' answer risk only considers the invented block, not the transferable rule. Tests (test.mjs section 3) assert the marks are neighbouring (HIGH-LOW=0.1), which pins the convention and does not check the picture needs it. | med | In curriculum/ph211/ph211-uncertainty-handout.md Part 1, what do the questions at ids lowest-highest-probable and centimeter-markings ask the student to decide for themselves, and does stills/ruler-2.svg state or draw a particular choice of lowest and highest? |
| M-H5 | change | Change: drop the absolute totals and give each total as a multiple of the larger leg (1.41, 1.05, 1.005). As built, 'total 3.2' beside '3.0' reads as 7% more, not the stated 5%, and '10.05' has more digits than its 10.0 and 1.0 inputs. | quad-2.svg: legs '3.0' and '1.0', 'total 3.2', caption '5% more than the larger'. 3.2/3.0 = 1.067, while sqrt(10)/3 = 1.054 (node). quad-3.svg: legs to one decimal, 'total 10.05'; make.mjs:38 switches to toFixed(2) when total >= 10, so the digit count changes between panels. Rounded to the legs' precision the total would be 10.0, equal to the leg. Two legs only, but curriculum/ph211/ph211-uncertainty-handout.md:186 and ph211-capstone-handout.md:183 add three or more sources, and ph211-hypothesis-testing-handout.md:121 states the independence condition; neither limit appears on screen. Caption line 4, 'Leaving it out changes almost nothing', answers handout three-estimates (a)/(b) (lines 180-186), which ask the student to judge dominates/negligible. test.mjs:2 checks only that the strings equal make.mjs's own rounding, never that the labelled numbers reproduce the stated percent. | high | In stills/quad-2.svg the larger leg is labelled 3.0 and the total 3.2, and the caption gives a percentage; is the percentage computed from the displayed 3.2 and 3.0, or from sqrt(10)/3, and do those two give the same whole-number percent? |

Notes beyond the rows:

```text
git status --short before and after: identical, two untracked paths only (PERTURB-REPORT.md and docs/design/2026-12-20-visual-aids/). Folder files: make.mjs, plot-1/2.svg, quad-1..3.svg, ruler-1..3.svg, stills.html, test.mjs. node test.mjs run: 71 passed, 0 failed. make.mjs was not run. Page opened read-only in the browser pane (file://) at 375 and 320 px and then reset to desktop.

TEST QUALITY. Section 1 (nine checks) asserts only that disk equals the generator's output, so it passes for any drawing. Section 4: 'five numbered markers' counts r="11" circles and never checks the numerals or where they sit. 'No title, no units' is absence of a few strings, not a check that the bad plot is otherwise the same. The fit is independently correct: I recomputed slope 0.3007, intercept -0.0094 and R² 0.99885 from the tile data, which matches 'y = 0.301x − 0.01 / R² = 0.9988'. sqrt(2), sqrt(10)/3 and sqrt(101) also match (1.414, 1.054, 10.0499). The quadrature and ruler tests do assert real geometry, with the long side corner to corner and 28 px per millimetre. The 'no wider than 360 so near full size' test is false for the plots: they render at 0.876 on a 375 px phone.

BAD INPUT. There is none: there are no inputs, no script, and a CSP of default-src none (stills.html:7). The only failure mode is stale files, caught by section 1.

ANSWER HANDOVER. The catalog row (H3) claims low risk, but ruler-2/3 show the adjacent-marks convention. quad caption 4 states the negligibility conclusion. The plot-2 title 'Four things missing' and its desc enumerate the flaws a student is meant to spot.

OVERSTATEMENT. The plot figure draws four numbered items. The catalog says 'each required element' and 'six-item list'. The legend item has no marker and the sense-check item is absent.

WCAG 2.2 (static page, no Play box, no controls):
- 1.1.1 Non-text Content: met in form. Each svg has role="img" and aria-labelledby on title and desc (make.mjs svgOpen; plot1-t plot1-d). The plot-1 desc repeats the figcaption list and says nothing of the numbered markers. The accessibility tree shows the svg as img with its children.
- 1.3.1 Info and Relationships: met. Figure, figcaption and ol are used. The numbered markers 1 to 4 refer to a list that is outside the svg, and that link is exposed to a screen reader only by the matching digits.
- 1.4.1 Use of Color: met. Meaning is carried by labels, dashes and shape. The orange line in plot-2 and the orange hypotenuse are also labelled 'total'. Not met if the tick text is considered, none.
- 1.4.3 Contrast (Minimum): met. #4d4d4d on white is 8.45:1 and black on #d9d9d9 is 14.9:1. Orange is used only for graphics.
- 1.4.11 Non-text Contrast: met. #D73F09 is 4.56:1 on white and 4.19:1 on the ruler fill #fff3ee. The markers are white on black.
- 1.4.4 Resize Text: met by scaling, since svg text zooms with the page. Untested beyond that.
- 1.4.10 Reflow: met at 375 px, where scrollWidth is 375 and there is no sideways scroll. At 320 px the document does not scroll (scrollWidth 320), but the svg is 280 px wide inside a 260 px figure interior (grid minmax(280px,1fr), stills.html:13), so it overflows the figure border by about 20 px. Marginal fail of the intent, untested visually.
- 1.4.12 Text Spacing: untested. Text in the svg is fixed positions with no wrapping, so extra spacing would collide.
- Text size at 375 px: not a WCAG criterion, but the plots render at 11.4 px (13 x 0.876) and the quad and ruler panels at 12.8 px (13 x 0.985). At 320 px the plots render at 10.1 px.
- 2.1.1 Keyboard, 2.4.7 Focus Visible, 2.5.8 Target Size: not applicable. There is no interactive element and no Play tick box in this folder, so I could not check one.
- 2.4.2 Page Titled: met (stills.html:8). 3.1.1 Language: met (lang="en").
- 2.3.3 / 2.2.2 Motion: met, since nothing moves (the test asserts no animation).
- 4.1.2 Name, Role, Value: met for the img role. The marker numerals are not named separately.
- Screen reader gets: figure heading, then each svg as one image with title and desc, plus figcaption text. The panel titles are repeated inside the svg text and in the title element.
```

#### M-loops

| id | verdict | objection | evidence | confidence | deciding question |
|---|---|---|---|---|---|
| M-H2 | change | Change the caption and desc: 'Each point moves sideways by its own amount' is false as drawn. Two pairs slide identically (62.4, 93.6, 93.6, 62.4 px) and the last point does not move. | linearize.svg:46-50 style="--dx:-62.4px", -93.6, -93.6, -62.4, 0px; linearize.svg:25 and :3 state the claim. test.mjs:43-46 checks only that side/10 values differ (true of any five distinct sides), not that the moves differ; test.mjs:42 checks only that five --dx values exist. node test.mjs: 60 passed, 0 failed, so the test passes over the false claim. Cause: dx = 39s - 3.9s^2 is symmetric about s=5. | high | In loops/linearize.svg, what are the five --dx values on the point groups, and are all five different from each other and non-zero? |
| M-H7 | change | Change: panel 3's 'whole bar misses the line = deviates' rule is printed in only one handout (ph212 extending-a-model). Pin the still to that lab, or get a handbook ruling first; the handbook has no such section. | agree-still.svg:39-41 states the deviation rule. Handouts state only the overlap rule: ph211-uncertainty-handout.md:200, ph211-capstone-handout.md:153, ph212-data-analysis-handout.md:196. The prediction rule appears only at ph212-extending-a-model-handout.md:168 ('the full range of its error bars should be outside your expectation'). ph211-designing-an-experiment-handout.md:208 and :242 ask students whether a value is 'consistent' or 'within the error bars' with no rule given, so the still would supply the rule there. Panel 3's overlap/deviation verdicts are arithmetic-correct (recomputed: C 0.53-0.61 vs 0.50; D 0.49-0.57). test.mjs:76-79 only compares the generator's own numbers. The bars are unlabelled (plus or minus one what?). | med | Which handouts or the Lab Handbook under curriculum/ state a rule for when a measurement deviates from a prediction (as opposed to when two measurements agree), and at which lines? |
| M-213-2a | change | Change: the drawn deflecting plates (x 254-386, 132 units) are shorter than the L2 arrow (x 242-398, 160 units) and region 2 shading, contradicting the handout's schematic, where L2 is the plate length. | crt-still.svg:12 plates 'M254 178H386'; :19 L2 arrow 'M242 314H398'; :6 region 2 spans x=240-400. The handout schematic (ph213-hypothesis-testing-handout-media/crt-schematic.png, alt text at ph213-hypothesis-testing-handout.md:61) puts L2 exactly under the plate. crt-still.svg:22 starts curving at x~243, before the plates. test.mjs:50-71 tests the path and Delta-y but never plate extent versus L2. Weaker: the handout already has this schematic (ph213 ...hypothesis-testing-handout.md:49-61) naming the same three stages, so only the dot spacing is new; one fixed beam does nothing for the Part 2 task of predicting the dependence on V_A and V_D. | med | In ph213-hypothesis-testing-handout-media/crt-schematic.png, does the L2 dimension line span the full length of the deflecting plate, and in loops/crt-still.svg do the plate lines (line 12) span the same horizontal extent as the L2 arrow (line 19)? |

Notes beyond the rows:

```text
git status --short before and after: identical (?? PERTURB-REPORT.md, ?? docs/design/2026-12-20-visual-aids/). Nothing written. Folder files: agree-still.svg, crt-still.svg, crt.svg, linearize-still.svg, linearize.svg, loops.html, make.mjs, test.mjs. node test.mjs: 60 passed, 0 failed (section 1 only proves disk equals make.mjs output, i.e. code equals itself). I did not run make.mjs. Browser: opened loops.html read-only in the Browser pane (file://; pane width 504 px); read the DOM, not a screenshot; did not tick Play or press keys.

Test thickness: sections 2-4 assert generator maths (R^2, closed form, continuity, overlap) that the pictures need; but nothing asserts what is drawn against what is claimed (see the three rows). Section 5 greps strings for the Play CSS, not behaviour. Bad input: no input exists (no script, CSP default-src 'none', loops.html:7). Standalone .svg files carry no CSP. test.mjs:22-26 fails if a file is missing.

Answer risk from the questions' own words: H2 uses invented tiles (mass vs side), not ph211-data-analysis r vs t^2 (handout :131-148), so no answer handed over; the caption 'Its slope is the constant' (loops.html:145) states a result the handouts ask students to interpret; I did not read that question, so untested. H7 gives the overlap rule that ph211-uncertainty-handout.md:200 already states in its question stem. 213-2a gives nothing about Psi or V_D/V_A (handout :62-70); one claim beyond the catalog row: crt.svg/ crt-still.svg label forces 'push along the tube' and 'sideways push' (lines 14-15), where the handout speaks of electric fields.

Catalog count mismatch: catalog.md:246 says eight mockups built; this folder holds the three figures (H2, H7, 213-2a); H1, H3, H5, H9, H10 live in stills/, interval/, range/ (not reviewed here).

WCAG 2.2 for the built files:
- 1.1.1 Non-text Content: met, every SVG has role=img with title and desc (linearize.svg:1-3, crt-still.svg:1-3, agree-still.svg:1-3). The test (test.mjs:93) checks presence only, not accuracy. Linearize desc says 'Each point moves sideways' (false, see row).
- 1.3.1 Info and Relationships: met for the Play control (checkbox id play-* with label for=, loops.html:35,150). Figure has h2 but figure itself has no accessible name; low risk. The still's table (linearize-still.svg:25-34) is drawn text, not a table; the desc summarises it but the values (1.4, 4.5 ... 30.3) are exposed to a screen reader only if text nodes are read inside role=img, which most readers do not do. The numbers are therefore absent from the text alternative: untested with a reader, likely fails to convey the data.
- 1.4.1 Use of Colour: met. Points share one colour and are labelled A-D; the new column has a header 'side^2' as well as the orange outline (linearize.svg:30); shared range has dashed outline plus text (agree-still.svg:23); the prediction is dashed with text.
- 1.4.3 / 1.4.11 Contrast: met by estimate (#000 and #4d4d4d on white; #D73F09 about 4.8:1, #767676 4.5:1; light fill #fff3ee carries no meaning alone). Not measured with a tool.
- 1.4.4 Resize Text: untested at zoom; SVG text scales with the image, but see 1.4.10 for size.
- 1.4.10 Reflow: figures set min-width 640 px (loops.html:13), so at 375 px they scroll sideways inside .still/.anim (overflow-x:auto, loops.html:15); page body itself did not overflow (scrollWidth 489 at pane width 504). Diagram exception plausibly applies; a visible note is given (loops.html:17,36). Sideways scroll exists by design: 'meets by exception', not clean. At 640 px wide for 720 viewBox, 11-unit text renders about 9.8 px, 12-unit about 10.7 px (computed 640/720 = 0.889); small, but no SC sets a minimum. Standalone SVG files have no min-width and scale freely, so at 375 px their text is about 5.7-7.3 px (computed 375/720 x 11-14): effectively unreadable if embedded alone in a phone page. The scroll container is not tabindex'd (loops.html:15): keyboard reach to the scrolled part is browser-dependent, untested.
- 2.1.1 Keyboard: the checkbox is natively focusable and toggles with Space; focus-visible outline 3 px (loops.html:20). Met for Play; untested by key press.
- 2.2.2 Pause, Stop, Hide: met in loops.html (animation hidden until ticked; unticking stops it, loops.html:21-22). Fails for the standalone linearize.svg and crt.svg: both autoplay and loop forever (linearize.svg:6 infinite; crt.svg:22 infinite) with no control, longer than 5 s (12 s and 4 s cycles). The catalog's claim that 2.2.2 is met holds only for the page wrapper.
- 2.3.1 Three Flashes: met; no flashing (opacity fades, translations).
- 2.3.3 Animation from Interactions / reduced motion: untested best-practice item; no prefers-reduced-motion rule (grep of loops.html and the svgs finds none), but animation is opt-in.
- 2.4.7 Focus Visible: met for the checkbox (loops.html:20).
- 2.5.8 Target Size (Minimum): met; checkbox 24 x 24 (measured in the page), label has 10 px padding (loops.html:19).
- 1.3.4 / 1.4.12 text spacing: SVG text is not reflowable, untested.
- 4.1.2 Name, Role, Value: met for the checkbox (label gives name; role native). 4.1.3 Status Messages: not applicable (no status; ticking Play swaps the content with no announcement, so a screen reader user is not told the animation replaced the still; untested).
- 1.2.x time-based media: the loops are CSS animations, not media; the figcaption lists the steps as text (loops.html:145,227), but the still is also shown with the animation's four-step caption, which describes steps absent from the still (loops.html:145): a mismatch for sighted users of the still.
- Print: stills show, play control hidden (loops.html:26); met.
Screen reader gets: Play checkbox with label; then the still's role=img name and desc, in full; hidden .anim is display:none so is not read until ticked (loops.html:21). Not tested with a real screen reader.
```

#### M-interval

| id | verdict | objection | evidence | confidence | deciding question |
|---|---|---|---|---|---|
| M-H9 | change | Change: the page prints '2.0 times' for a square while the handout formula in the student's hands gives √2 (14%); have the page carry the reconciliation or hold it until the handout passage is ruled. | interval/index.html growthText (CORE) prints 'The relative uncertainty of w is 2.0 times that of x.' and table row w = 16.2 ± 3.2, 20%. Handout curriculum/ph212/ph212-sharing-and-comparing-handout.md:163-171 has Δw = w·sqrt(α(Δx/x)²), so for α=2, Δx/x=10%, Δw/w = 14.1%, and the hint at :171 says the exponent 'becomes a multiplication factor'. Same formula in ph213-analysis-and-testing-handout.md:276-285. Page never mentions the conflict; Note 2 sits only in catalog.md:70-74, and the Risk column says 'None'. Also the page footer claims 'the way the lab handouts do', but grep for 'minus its uncertainty' finds one handout only (ph212-designing-experiments-handout.md:122-126). The picture claims 'why the low and high sides can differ', but the table reports a symmetric ± about the arithmetic mean: for 1/x² at x=2, w(x)=0.25, ends 0.391 and 0.174, the page shows 0.282 ± 0.109 and never shows w(x). Handbook ph21x-lab-handbook.md:65 allows +Δ1/-Δ2. Tests: test.mjs section 5 and 6 largely assert strings the code just wrote (svg.includes(f.say), includes('role="status"')); draw(), radio wiring and aria-valuetext sit outside CORE and are untested. Growth ranges 1.92 to 2.00 for the square across the slider (computed), so the 'doubles' claim reads 1.9 at x=2. | high | For w = x² with a relative uncertainty in x of 10%, what relative uncertainty in w does the displayed 'Propagating Uncertainty' formula (and its exponent hint) in curriculum/ph212/ph212-sharing-and-comparing-handout.md and curriculum/ph213/ph213-analysis-and-testing-handout.md give, and is it 20%, 14%, or something else? |

Notes beyond the rows:

```text
Git: `git status --short` before and after identical (?? PERTURB-REPORT.md, ?? docs/design/2026-12-20-visual-aids/); no difference. Folder files: index.html (10126 B), test.mjs (6776 B). `node test.mjs`: 43 passed, 0 failed. Page opened read-only in the Browser pane via file://; accessibility tree read; scrollWidth 489 = clientWidth 489 at a 504 px viewport (no sideways scroll there). Not opened at 375 px emulation (no resize run, to stay read-only), so 375 px items below are from code.

Bad input: no free-text input exists; slider min 2, max 10, step 0.1 clamp x, radios are a closed set, so NaN/Infinity cannot arise (x-0.4 >= 1.6). With JavaScript off the page shows empty controls and no message (no <noscript>). Nothing stored, CSP default-src 'none'.

Answer risk: the page states the answer to its own stated lesson (relative uncertainty of w as a multiple of x's) for every power, including 1/x², which is the shape of a = 2d/t² in the PH212 Lab 3 task (ph212-designing-experiments-handout.md:119-126); the handout does not ask for that multiple, so it is a hint, not a leak. Header text 'x = 4.00 ± 0.4' (sig(x,3) with sig(dx,1)) shows a value to more places than its uncertainty, which the handbook example (line 65, '2.45 s ± 0.03 s') does not model. 'Numbers have no units on purpose' is stated.

WCAG 2.2, built files:
1.1.1 Non-text Content: met in form; SVG role=img with aria-label giving the x and w intervals (plotSvg, `role="img" aria-label`). The label omits relative uncertainty, which the table carries.
1.3.1 Info and Relationships: met; fieldset/legend for the formula, label for=x, th scope col/row, table caption (position:absolute left:-9999px, inline style, not a shared sr-only class). Radio label contains aria-hidden visible text plus an off-screen spoken name: met, but the tree dump showed both strings in the label name; untested with a real reader.
1.3.4 Orientation, 1.3.5: met (no lock; no personal-data fields).
1.4.1 Use of Color: met. Meaning is carried by position on the axes and the table; both bands use the same orange, distinguished by location, not by colour.
1.4.3 Contrast (Minimum): untested numerically; text is black, muted #4d4d4d on white, orange #D73F09 only on bars/borders and a 4 px message border. Ratios not computed by me.
1.4.4 Resize Text: untested; root font rem-based, text-size-adjust 100%. 
1.4.10 Reflow: met at 504 px (scrollWidth equal clientWidth); grid collapses at max-width 720 px (media query); table is width 100% with td white-space nowrap, so at 320 to 375 px a 3-column table with '16.2 ± 3.2' may overflow its column: untested at 375 px.
1.4.11 Non-text Contrast: --line #767676 on white is about 4.5:1 by the standard figure; met for borders; the dashed band stroke on #fff3ee is untested.
1.4.12 Text Spacing: untested; fixed min-heights only on controls, so likely met.
1.4.13: n/a, no hover content.
2.1.1 Keyboard: met; native radios and range input, no custom handlers except input/change.
2.4.7 Focus Visible and 2.4.11 Focus Not Obscured: met by `:focus-visible { outline: 3px solid #000; outline-offset: 2px }`; no sticky header.
2.2.2 Pause, Stop, Hide and the Play tick box: n/a, the page has no animation, no Play control, no timer; nothing moves unless the slider is moved.
2.5.8 Target Size (Minimum): met; labels min-height 44 px, radio 22 px, range height 44 px.
2.5.3 Label in Name: met; visible 'w = x²' vs spoken 'w equals x squared' differ in wording, so a voice user who says 'w = x²' hits a name that does not contain the visible text literally (spoken form is in the label, visible text is aria-hidden); borderline, untested.
3.1.1 Language: met (lang=en). 3.3.x: n/a, no text entry.
4.1.2 Name, Role, Value: range input gets aria-valuetext set in draw() (index.html, `slider.setAttribute("aria-valuetext"...)`); met. 4.1.3 Status Messages: met in form (`role="status" aria-live="polite"` on #growth) but it re-announces on every slider step, so a keyboard user holding an arrow key gets a stream; no debounce. The table is rewritten with innerHTML each step, which can reset a reader's position inside it.
Small text at 375 px: SVG font-size 19 in a 560-wide viewBox scales to about 0.61 at 375 px, giving about 11.6 px axis numbers and labels; legible but small, no minimum set. No <main> or other landmark; one h1 only.
Screen reader: not run with NVDA; everything above from the markup and the accessibility tree.
```

#### M-range

| id | verdict | objection | evidence | confidence | deciding question |
|---|---|---|---|---|---|
| M-H10 | change | Change: drop the printed 'line meets x = 0 at v ± u' sentence and the y² table column, so the student must find the zero test; also drop the 'Yes/No, this machine follows' reveal and score. | Handout ph211-hypothesis-testing-handout.md:163 asks the student to work out the zero-height prediction and judge fit quality; :78 says hypotheses are not called correct or incorrect. range/index.html:172 prints R² and the intercept ± uncertainty for both graphs; :208 supplies the y² column; :216 'Yes. This machine follows Rule B'; :219 'Machines identified: n of m'. Catalog row H10 says answer risk 'None'. My run of 3000 seeded machines (n=5, 60 to 100): the wrong line is within two uncertainties of zero in 0.3% of machines, while R² picks the right graph only 47% (Rule B) to 70% (Rule A). So the printed intercept settles it at the default range. Test line 90 asserts the same ('misses zero in over 98%'). | high | In ph211-hypothesis-testing-handout.md, do Part 4 question 'analyze-data' (parts a and b) and the Part 5 conclusion ask the student to produce the two graphs, R² and the zero-height value themselves? Does range/index.html print those values for the student on screen? |

Notes beyond the rows:

```text
GIT STATUS: before and after identical: "?? PERTURB-REPORT.md" and "?? docs/design/2026-12-20-visual-aids/". No difference. Files in range/: index.html (15317 bytes), test.mjs (11242 bytes). I ran only "node test.mjs": 51 passed, 0 failed. I also ran a scratch script in the session scratchpad (outside the repo) that loads the CORE block; it writes nothing to the repo. Page opened in the Browser pane (file://), read-only; I called the page's own Measure click via script at 375 px, then reset the viewport.

OTHER ATTACKS (the row holds one objection; these are supporting).
1. Tests. Section 1 (test.mjs:34-38) checks each constant equals itself, so it asserts nothing the picture needs. Section 7 line 130 ('rule never written into the page', regex data-rule|title="Rule") would pass if the rule were in an aria-label. Section 4 is real: it simulates 2000 machines per case. But it runs only n=5, while the page offers n=3 to 8. My 3000-machine runs show n matters. Rule A, 5 to 100, n=3: wrong line within 2 SE of zero in 100% (1 degree of freedom), vs 0.4% at n=8. Rule B, 60 to 100: R² picks the right graph 53% (n=3), 47% (n=5), 43% (n=8), below a coin flip, so a longer series does not help R² there. None of this is tested.
2. Catalog claim 'narrow range: R² cannot choose'. At 80 to 100, n=5, R² picks right 59% (A) and 45% (B), so the claim is true. At 90 to 100 the intercept also fails (wrong line within 2 SE of zero 67%). The page's default 60 to 100 is not narrow for the intercept, which already decides at 99.7%. The page's default opening state therefore teaches 'use the intercept' rather than 'range matters'.
3. Realism. Under either rule the true graph is exactly through zero and exactly straight. Handout :78 says models are only models. Scatter is 3% of y plus 0.3, and OLS is unweighted on y², where relative error doubles; the page does not say this.
4. Measuring is free. The handout (line 100, hint list) says finishing in the allotted time conflicts with a wide range and many repeats. The page has no cost or time for range or repeats, so 'measure 5 to 100 with 8 points and repeat' always wins.
5. The ± on the intercept (index.html:172) is the standard error of the intercept (:139). The page never says so. The catalog row does not claim an uncertainty on the zero value. It is more than claimed and is the quantity the handout's 'sense-making' asks for.
6. Bad input. parseX (:149) refuses '.5', '5.', '5,0', '1e2', '-5' with the single message 'Type a number...', which does not say decimals need a leading digit. Out-of-range and too-narrow ranges give clear messages. Reversed range gives the 'at least 5 more' message. A failed Measure leaves the earlier graphs on screen under the error. No NaN path found (test line 117 covers it).

WCAG 2.2 for range/index.html (no Play tick box exists; the page has no animation, autoplay or timer, so 2.2.2 does not apply).
- 1.1.1 Non-text Content: met. Each SVG has role="img" and an aria-label with the point count, x range, R² and intercept (:191-192). Browser run confirmed the label text. The label duplicates the visible paragraph (:246-247); that is noise, not a failure.
- 1.3.1 Info and Relationships: met. Labels for lo, hi, n (:64-66); fieldset with legend (:82-83); table with caption and th scope="col" (:208).
- 1.4.1 Use of Color: met. Measured vs unmeasured is solid vs dashed (:200-201); the open circle differs by shape (:202); the error input has a thicker black border plus text (:29); the shaded band (:194) carries nothing alone.
- 1.4.3 Contrast: met. Orange #D73F09 on white is about 4.56:1 (my calculation); muted #4d4d4d and black on white pass.
- 1.4.4 Resize Text: untested for browser zoom. Text in the SVG scales with image width, not font size: at 375 px the SVG is 343 px wide for a 440 viewBox, so 16 px axis text renders near 12.5 px. Body text is rem-based and scales. Rated met for the HTML, untested for the SVG labels.
- 1.4.10 Reflow: met at 375 px. scrollWidth 375 = clientWidth 375, and no element's right edge exceeds the viewport. The plots stack under 720 px (:40). Not tested at 320 px.
- 1.4.11 Non-text Contrast: met. Input borders #767676 (about 4.5:1); the 2 px black chart strokes pass.
- 1.4.12 Text Spacing: untested.
- 2.1.1 Keyboard: met. Native buttons, inputs, select and radios; Enter in the lo and hi fields runs Measure (:269). I did not drive the keys.
- 2.4.7 Focus Visible: met, :36 gives a 3 px black outline.
- 2.5.8 Target Size (Minimum): met. Buttons, inputs and radio labels are at least 44 px (:27, :30, :47); the radio control itself is 22 px inside a 44 px label.
- 3.3.1 Error Identification: met. #problem is role="alert" (:70) and aria-invalid is set on both fields (:237-238). The error is not tied to the fields by aria-describedby. #limits describes both fields, but the error text is not referenced.
- 3.3.3 Error Suggestion: partly met. Range errors name the limits; the number-format error does not say what is accepted (item 6).
- 4.1.2 Name, Role, Value: met. All controls are native.
- 4.1.3 Status Messages: FAILS for Measure. When Measure succeeds, the results block goes from hidden to shown (:249) and no live region announces it. Focus stays on the button, so a screen reader user hears nothing. The Check outcome is correctly role="status" (:94). The 'choose one of the three answers' message also goes into that region (:254), which is met. A screen reader user finds the new data only by moving to it.
- 2.4.3 Focus Order: met, DOM order matches reading order. Focus is not moved to the results after Measure, which is acceptable.
- 2.5.7 Dragging, 2.4.11 Focus Not Obscured, 3.2.6 Consistent Help, 3.3.7 Redundant Entry, 3.3.8 Accessible Authentication: not applicable (no drag, no sticky header, no help link, no repeated entry, no login).
What a screen reader is given: the SVG labels, the stat paragraphs, the table, and a status for Check only.
```

### Round 2: defence

| id | lens | response | text | evidence |
|---|---|---|---|---|
| H3 | L1-answer-risk | concede | Panels 2 and 3 settle the lowest/highest probable values and halve the range, which the lab's group discussion and hint leave to students. Re-flag Medium. | ph211-uncertainty-handout.md lowest-highest-probable: 'Discuss with your group what you think the lowest probable value is'; hint 'taking it as half of the range' |
| H3 | L2-physics-stats | concede | Half of one division transfers directly to the centimetre-markings question. Medium, not Low. | ph211-uncertainty-handout.md centimeter-markings: 'What might your uncertainty be in that case?'; stills/ruler-3.svg '7.35 cm ± 0.05 cm' |
| H3 | L3-earns-its-place | concede | The question that follows the box asks for this exact exercise. Placing it on the handbook page only is the critic's own change. | ph211-uncertainty-handout.md: the box ends, then question lowest-highest-probable and its half-range hint |
| H3 | L6-record | concede | The handbook section does not state the half-range method. The lab's hint says 'One way'. The figure's 'The uncertainty is half the range' is stronger than either source. | ph21x-lab-handbook.md:61-65 What is Uncertainty? has no half-range; hint 'One way of quantifying the uncertainty ... half of the range' |
| H4 | L1-answer-risk | concede | Lab 3 asks students to write the general digital-instrument rule, and the handbook does not state it. By catalog.md:29-30 that is High, so the row belongs under Not proposed. | ph211-uncertainty-handout.md fill-in-blanks-rule: 'Write a description of the general rule for estimating the uncertainty in a digital instrument' |
| H4 | L2-physics-stats | concede | The question asks for a general rule, not a stopwatch-specific one, so a balance display gives it away too. | ph211-uncertainty-handout.md fill-in-blanks-rule: 'general rule ... in a digital instrument' |
| H4 | L3-earns-its-place | concede | The handout's own table of displays and intervals is the picture, and the students derive the rule from it. | ph211-uncertainty-handout.md Part 2: 'Below is a table showing a digital readout of a stopwatch with different levels of sensitivity' |
| H4 | L6-record | concede | Cut. The row's own risk cell already concedes 'high'. | catalog.md:53 'high on the stopwatch rows PH 211 Lab 3 leaves blank' |
| H7 | L1-answer-risk | concede | Panel 2 states in general form how the verdict changes with uncertainty, which question 4b asks. Medium for Lab 3. | ph211-uncertainty-handout.md analyze-class-results b: 'How do those conclusions depend on the uncertainties?' |
| H7 | L2-physics-stats | concede | A bar missing a point is the overlap test applied to a prediction with zero width. Calling it 'stricter' is wrong. | ph212-extending-a-model-handout.md:168 'the full range of its error bars should be outside your expectation' |
| H7 | L6-record | concede | No handbook section exists, the three handouts word the rule differently, and the catalog says only 'no handbook section yet'. | catalog.md:56 '(error bars; no handbook section yet)'; ph211-uncertainty :200, ph212-extending :168 differ |
| H9 | L1-answer-risk | concede | Agreed: the owner rules the printed hint first. The report already routes this through piece B before E, but the catalog's risk cell 'None' should name the conflict. | PERTURB-REPORT.md:190 'Best mined after B'; hint: '2(Δx/x)^2, which is why exponents become multiplication factors' |
| H9 | L2-physics-stats | concede | Same as L1. The hint gives √2; the power rule and the scrubber give 2. The owner's physics ruling comes first. | ph212-sharing-and-comparing-handout.md hint '... = 2(Δx/x)^2'; catalog.md:70-74 Note 2 |
| H9 | L5-build-cost | concede | An inline scrubber cannot go into the HTML download, and the mockup embeds no font. The 'M' cost leaves out the placement. | tests/test_downloads.py test_self_contained: self.assertNotIn("<script", text); agent-reference.md:349 sims carry Open Sans (D-0026) |
| H9 | L6-record | concede | Ship only after the exponent hint is ruled. That ordering is already in the report, and the row should state it. | PERTURB-REPORT.md:187,190; the formula's LaTeX {\alpha(\Delta x/x)}^{2} literally gives α², the hint gives 2 |
| H10 | L1-answer-risk | concede | The rules are Lab 4's two hypotheses, and the sim draws the graphs and the zero test that Lab 4's analysis plan asks students to devise. | range/index.html:57-58 'Rule A: y is proportional to x' / 'Rule B: y squared'; ph211-hypothesis-testing-handout.md: 'either d ∝ h or d^2 ∝ h' |
| H10 | L2-physics-stats | concede | Per the sim's own test, the intercept already decides at the default 60 to 100. R² needs 5 to 100. 'What it carries' misstates this. | range/test.mjs:90 '60 to 100: but the wrong line misses zero in over 98%'; :91 '5 to 100: ... higher R squared in over 97%'; index.html:105 LO_DEFAULT = 60 |
| H10 | L3-earns-its-place | concede | Same pair of proportionalities as Lab 4's hypotheses. | range/index.html:57-58; ph211-hypothesis-testing-handout.md '(d ∝ h)' and '(d^{2} ∝ h)' |
| H10 | L6-record | concede | Risk 'None' is wrong for Lab 4. Change the pair or rate Lab 4 High. | catalog.md:59 'None: the rule is drawn at random'; ph211-hypothesis-testing analyze-data b zero-height question |
| 211-2b | L1-answer-risk | concede | The row does not say the values are invented. A class a-versus-θ graph would show the shape that acceleration-vs-angle asks students to judge. | ph211-data-analysis-handout.md:194 'analyze the behavior of the a vs. θ data'; catalog.md:94 risk 'Low' |
| 211-2b | L2-physics-stats | concede | Groups report a, and the r-vs-t² slope is a/2. 'A slope can be a data point' repeats the handout's slip. | ph211-data-analysis-handout.md:140 r = ½at²; :186 'reported the value of a'; :201 'Copy the angle and slope data' |
| 211-2b | L3-earns-its-place | concede | The instructor builds the class chart live, and the handout narrates it. | ph211-data-analysis-handout.md:186 'your instructor will add additional information to the chart - the angle of the incline' |
| 211-2b | L5-build-cost | concede | The handout is still converted, and an authored picture needs a host that the media filter lacks. | grep ^status: ph211-data-analysis-handout.md:11 'status: converted'; media.lua Image inlines only class 'drawn' |
| 211-2b | L6-record | concede | Under D-0220 students set their own angles, so 'ten groups' with supplied sets may not survive. Hold until that lab's handout change. | git show sim-cart-on-track:DECISIONS.md:2334 'students measure and set the angle' |
| 211-3a | L1-answer-risk | concede | The row animates the very event that section C excludes for the same lab. The catalog contradicts itself. | catalog.md:223 'any simulation of the ball leaving the ramp' vs :100 'the ball leaves the ramp (start) and reaches the pad' |
| 211-3a | L2-physics-stats | concede | Cut, by the catalog's own section C. | catalog.md:223 vs :100 |
| 211-3a | L3-earns-its-place | concede | The bold sentence already names the start and stop events. | catalog.md:100 'What it carries: The bold sentence about when timing starts and ends' |
| 211-3a | L5-build-cost | concede | A rolling-then-flying ball is a loop with physics, which the catalog rates M. The built CRT loop is rated M. | catalog.md:34 'M: a loop with physics'; :182 213-2a 'M, built' |
| 211-3a | L6-record | concede | Cut: section C refuses it. | catalog.md:223 |
| 211-4a | L1-answer-risk | concede | The picture is visible before Part 2's labelled-diagram question and carries h and d. Medium. | ph211-hypothesis-testing-handout.md experimental-setup: 'Include a clearly labeled diagram that defines the relevant variables (such as h and d)' |
| 211-4a | L2-physics-stats | concede | Same point: a labelled bench drawing is the diagram students are asked to draw. | ph211-hypothesis-testing-handout.md experimental-setup question text |
| 211-4a | L5-build-cost | concede | Figure 1 already draws the cliff, river and town. Apparatus art is outside the plot primitives that make.mjs has. | ph211-hypothesis-testing-handout.md:61 alt 'A diagram showing the cliff on the left, a river in the center, and a town' |
| 211-4a | L6-record | answer | Recommendation (a) prints the mapping itself: which bench height corresponds to the cliff. A picture of that mapping restates printed text, which is Low by catalog.md:27-28. The Part 2 diagram concern is conceded under L1/L2. | ph211-hypothesis-testing-handout.md recommendation a: 'dividing the height of the cliff in the actual real-world situation (A) by the height from the floor to the bottom of the ramp' |
| 211-4b | L1-answer-risk | answer | The handout prints where zero is: the plumb bob 'directly below where the ball leaves the ramp', with carbon paper listed beside it. The picture shows printed apparatus, which is Low by definition. Low confidence. | ph211-hypothesis-testing-handout.md:46 'Plumb bob (a pointed weight hanging directly below where the ball leaves the ramp)'; :45 'Carbon paper' |
| 211-4b | L3-earns-its-place | concede | Mark, plumb point, d arrow and cluster are static. A still at cost S carries it. | catalog.md:108 lists all four elements; none needs motion |
| 211-4b | L6-record | answer | The zero point and the carbon-paper mark are printed in the equipment list, so the row shows what is printed. The row already sits at Part 3 data-table, not Part 2. | catalog.md:108 'Part 3, data-table'; ph211-hypothesis-testing-handout.md:46 plumb bob definition |
| 211-5a | L1-answer-risk | concede | Labelling waiting, rolling and stopping answers part b. | ph211-designing-an-experiment-handout.md:107 'Describe how you can identify where in your plot that part of the motion is happening' |
| 211-5a | L2-physics-stats | concede | It answers part b, and the run ends in a bounce, not a stop. | ph211-designing-an-experiment-handout.md:107 '... after it bounces against the foam' |
| 211-5a | L3-earns-its-place | concede | The student has the real cart and its live graphs at that step. | ph211-designing-an-experiment-handout.md get-familiar-with-data: 'measure a trial run of the cart' |
| 211-5a | L5-build-cost | concede | 'M to L' straddles two forms. A cart with three linked graphs is a sim by the catalog's own ladder. | catalog.md:114 'M to L'; :36 L defined as a sim |
| 211-5a | L6-record | concede | Cut. The catalog already lists it as droppable at Medium. | catalog.md:241 '211-5a' |
| 211-6a | L1-answer-risk | concede | 'Low to medium' is not a level on the catalog's scale. The handout prints both behaviours, so the flag should be Low. | catalog.md:120 'Low to medium' vs :26-30; describing-an-experiment:71,74 |
| 211-6a | L2-physics-stats | concede | On a tilt the normal force, and so the maximum, falls as μs·mg·cosθ. A fixed maximum is wrong there. | ph211-describing-an-experiment-handout.md:80 free-body diagram leads to tan(θ) ≤ μs |
| 211-6a | L5-build-cost | concede | A single still cannot show growth that then stops, and script is barred in the HTML download. | catalog.md:19 'a still at one setting'; test_downloads.py assertNotIn('<script') |
| 211-6a | L6-record | concede | A tilt slider is Experiment 1 on screen. Dropping '(or the tilt)' is the critic's change. | ph211-describing-an-experiment-handout.md:89 'Use the block on the ramp to determine the coefficient of static friction' |
| 212-2a | L1-answer-risk | concede | Procedure (b) leaves to students how a period comes from each measurement. Medium. | ph212-extending-a-model-handout.md:161 'how you will get a value for the period from each measurement' |
| 212-2a | L3-earns-its-place | concede | The uncertainty judgement comes earlier, in Part 2. | ph212-extending-a-model-handout.md:134-136 precede the :183 photogate hint |
| 212-2a | L6-record | concede | Medium, for the same reason as L1. | ph212-extending-a-model-handout.md:161 |
| 212-3b | L1-answer-risk | concede | Both sensor questions open by asking what is measured directly, which is the row's stated content. High. | ph212-designing-experiments-handout.md:142,176 'What quantity is the ... measuring directly' |
| 212-3b | L2-physics-stats | concede | High by catalog.md:29. | ph212-designing-experiments-handout.md:142,176 |
| 212-3b | L3-earns-its-place | concede | The picture is the content of both questions. | ph212-designing-experiments-handout.md:142,176 |
| 212-3b | L5-build-cost | concede | No source in the repo gives the sensor geometry. Drawing it would invent hardware. | catalog.md:148 gives no drawing source; no equipment drawing among the eight mockups |
| 212-3b | L6-record | concede | Cut. | ph212-designing-experiments-handout.md:142,176; catalog.md:29-30 |
| 212-5b | L1-answer-risk | concede | λ = 2L/n is already printed, and the labelled mode shapes are the sketches students must produce. | ph212-sharing-and-comparing-handout.md:131 'Include a sketch of each mode that you find' |
| 212-5b | L3-earns-its-place | concede | Mode envelopes are static. Motion adds nothing. | catalog.md:161 'λ = 2L/n as shapes' |
| 212-5b | L6-record | concede | Cut. | ph212-sharing-and-comparing-handout.md:131 |
| 212-5c | L1-answer-risk | concede | 'The band they share' sets a criterion that groups-agree leaves to students. | catalog.md:162 'the band they share or do not'; groups-agree '(Think about what is meant by significant.)' |
| 212-5c | L2-physics-stats | concede | The handout rule is pairwise. A common band is a different, stricter test: for six equal ±1σ bars, P(range ≤ 2σ) ≈ 0.28, against ≈0.84 for a pair. | ph212-extending-a-model-handout.md:168 two-measurement rule; for a pair P(\|Z\|≤√2)=0.843 |
| 212-5c | L3-earns-its-place | concede | The class whiteboards already set the real values side by side. | catalog.md:162 'H7 with more than two values' |
| 212-5c | L6-record | concede | Draw pairwise overlap, which is the critic's change. | ph212-extending-a-model-handout.md:168 |
| 212-Ca | L1-answer-risk | concede | Settling on the practice data shows the values and signs that the try-it asks for. | ph212-capstone-handout.md:118 'Find the values for A, B, and C ... Which parameter is negative?' |
| 212-Ca | L2-physics-stats | concede | Use invented data. | ph212-capstone-handout.md:118 |
| 212-Ca | L3-earns-its-place | concede | It duplicates H12's fit-settling loop and previews the practice result. | catalog.md:61 vs :168 |
| 212-Ca | L6-record | concede | Merge into H12 and show no fitted values. | catalog.md:61,168; ph212-capstone-handout.md:118 |
| 213-2a | L1-answer-risk | concede | The desc's undeflected-beam sentence states the Δy reference that measurement-plan asks students to explain. | ph213-hypothesis-testing-handout.md measurement-plan: 'how you'll find the zero point from which to measure Δy' |
| 213-2a | L3-earns-its-place | concede | The handout prints a schematic of the regions and offers a disassembled tube. The loop adds only motion. | ph213-hypothesis-testing-handout.md:57 'A disassembled tube is also available for inspection'; :61 schematic alt |
| 213-2a | L6-record | concede | Figure 1 already labels a horizontal accelerating region and a vertical deflecting region. Say what the loop adds. | ph213-hypothesis-testing-handout.md:61 alt 'horizontal accelerating region ... vertical deflecting region' |
| 213-2b | L1-answer-risk | concede | Showing the undeflected spot as the zero completes the answer. | ph213-hypothesis-testing-handout.md measurement-plan question and its 'Hint: Each time you change VA ...' |
| 213-2b | L2-physics-stats | concede | It answers measurement-plan. | ph213-hypothesis-testing-handout.md measurement-plan |
| 213-2b | L3-earns-its-place | concede | The hint already says that the zero moves. | 'Each time you change V_A you will change the zero-point on the screen.' |
| 213-2b | L6-record | concede | Cut. | catalog.md:183; handout measurement-plan and hint |
| 213-3a | L1-answer-risk | concede | A meter bar that varies with the swing shows where the maximum and minimum fall. | ph213-data-taking-handout.md:105,109 maximum and minimum ΔV |
| 213-3a | L2-physics-stats | concede | Any honest sweep reveals the max/min directions. | ph213-data-taking-handout.md:109 |
| 213-3a | L3-earns-its-place | concede | The holder in hand teaches the procedure. | ph213-data-taking-handout.md:105 'using the holder' |
| 213-3a | L6-record | concede | Cut. | catalog.md:189 'a bar shows the meter reading changing' |
| 21X-Pa | L1-answer-risk | concede | The example stops at its problem statement, so a free-body diagram would be step 1 of the solution. | ph21x-problem-solving-strategy.md ends at 'Problem Statement: A car of mass m ...' |
| 21X-Pa | L5-build-cost | concede | The page is still converted. | ph21x-problem-solving-strategy.md:11 'status: converted' |
| 21X-Pa | L6-record | concede | Hold for the author's source. | docs/owner-tasks.md:43-45 'the example stops at its problem statement ... Ask the author for the full source document.' |
| H1 | L2-physics-stats | concede | The list has six items. The picture merges two of them and omits 'Evaluate if the plot makes sense'. | ph21x-lab-handbook.md:34-39 six bullets |
| H8 | L2-physics-stats | concede | LINEST takes only the y and x ranges, so its standard error comes from scatter, not error bars. | handouts: '=LINEST(y-data range, x-data range, TRUE, TRUE)' |
| H8 | L3-earns-its-place | concede | The picture shows max-min slopes, not LINEST's number. | catalog.md:57 'What LINEST's second number means' |
| H8 | L5-build-cost | concede | It prices a figure that teaches the wrong quantity. | catalog.md:57 |
| H8 | L6-record | concede | No handout teaches steepest-and-shallowest lines, and the LINEST claim is wrong. | grep -i 'steepest\|shallowest' curriculum/*/*.md: no output |
| H11 | L2-physics-stats | concede | 'Four labs' undercounts; the critic lists eight. | catalog.md:60 'four labs ask students to make this list' |
| H11 | L3-earns-its-place | concede | Handouts ask students to choose the independent variable, so one labelled choice is arbitrary. | ph212-designing-experiments-handout.md:92 'Which quantity might be used as the independent variable' |
| H11 | L5-build-cost | concede | An apparatus drawing is illustration, and none of the mockups is one. | stills/make.mjs draws only plots, rulers and triangles |
| H12 | L2-physics-stats | concede | Least squares is closed-form, and R² is a fraction of the variance. | catalog.md:61 'A trendline as a search' |
| H12 | L3-earns-its-place | concede | No handout uses or asks about fitting as a search. | grep -i 'least squares' curriculum: no output |
| H12 | L6-record | concede | D-0221 lists showing R² among its declined alternatives. | git show sim-stretch-the-axis:DECISIONS.md:2335 alternatives include 'showing the fit's slope or R^2' |
| 211-2a | L2-physics-stats | concede | The handbook gives two separate rules. | ph21x-lab-handbook.md:34-35 |
| 211-2a | L3-earns-its-place | concede | It duplicates H1's flawed panel. | stills/make.mjs PLOT_BAD 'Lines join the points.' |
| 211-2a | L5-build-cost | concede | The handout is still converted. | ph211-data-analysis-handout.md:11 'status: converted' |
| 211-2a | L6-record | concede | Cut. | ph211-data-analysis-handout.md:70 'might not exist' |
| 212-3a | L2-physics-stats | concede | r is the post radius. The row's 'radius' is ambiguous. | ph212-designing-experiments-handout.md:72 'center post of the flywheel' |
| 212-3a | L3-earns-its-place | concede | a = αr is printed, and the flywheel is on the bench. | ph212-designing-experiments-handout.md:84 '$a = \alpha r$' |
| 212-3a | L6-record | concede | The handout prints only the acceleration relation. | ph212-designing-experiments-handout.md:84; catalog.md:147 |
| 212-5a | L2-physics-stats | concede | The quieting should be drawn relative to the antinodes. | ph212-sharing-and-comparing-handout.md:138 |
| 212-5a | L3-earns-its-place | concede | The bench knob is the scrubber. | ph212-sharing-and-comparing-handout.md:137-139 |
| 212-5a | L5-build-cost | concede | It needs a driven, damped response model, and no mockup has one. | catalog.md:160 'M' |
| 213-4b | L2-physics-stats | concede | Leads would fix series versus parallel. Draw the sheets only. | ph213-model-building-handout.md Part 5 predict list |
| 213-4b | L6-record | concede | Sheets only. | ph213-model-building-handout.md predict-combinations |
| 213-5a | L2-physics-stats | concede | The table defines voltage between two points, so the analogue is a pressure difference. | ph213-analysis-and-testing-handout.md:65 'energy difference per unit charge between two points' |
| 213-5a | L3-earns-its-place | concede | The table's analogue for resistance is viscosity, not a narrow pipe. | ph213-analysis-and-testing-handout.md:67 'Resistance to flow / viscosity.' |
| 213-5a | L6-record | concede | Students are told they will discover the relation themselves. | ph213-analysis-and-testing-handout.md:36 'you will discover this relationship for yourself!' |
| H2 | L3-earns-its-place | concede | The owner should rule which artifact carries 'a power is not a zoom'. The row claims the same thing as D-0221. | catalog.md:51; sim-stretch-the-axis DECISIONS.md:2329 '...shows that this is not a zoom' |
| H2 | L5-build-cost | concede | Only 'drawn' SVGs from the original are inlined. A loop host is its own item. | tools/filters/media.lua Image: 'if drawn then ... RawInline svg' else picture_html |
| H2 | L6-record | concede | Drop the zoom claim, or fold it into D-0221's ruler. | DECISIONS.md (sim-stretch-the-axis):2334 'The uneven ruler is the one picture that separates a power from a zoom' |
| H13 | L3-earns-its-place | concede | The catalog itself says the words already do it. | catalog.md:62 'low payoff, the words already do it' |
| H13 | L5-build-cost | concede | Cut. | catalog.md:62 |
| H13 | L6-record | concede | The box is in two capstones, not three. | grep: ph211-capstone:91, ph212-capstone:181 only |
| 212-1a | L3-earns-its-place | concede | The parenthesis defines a period, and the pendulum is on the bench. | ph212-data-analysis-handout.md:68 |
| 212-4a | L3-earns-its-place | concede | Lab 2 already makes students reason about multiple swings. | ph212-extending-a-model-handout.md:143 |
| 212-4a | L6-record | concede | Cut. | ph212-hypothesis-testing-handout.md:111 |
| 213-3b | L3-earns-its-place | concede | The hint names each representation. | ph213-data-taking-handout.md:138-139 |
| 213-4a | L3-earns-its-place | concede | The hint states the idea and the reason. | ph213-model-building-handout.md:86 |
| 213-4a | L6-record | concede | Cut, on the same ground as H13. | ph213-model-building-handout.md:86 |
| P-A | L3-earns-its-place | concede | B and H touch no catalog row. | PERTURB-REPORT.md:186 'Everything else waits on it' vs :187,:193 |
| P-A | L6-record | concede | B, H and I do not wait on the catalog. | PERTURB-REPORT.md:187,193,194 |
| P-C | L3-earns-its-place | concede | Only five handouts link the handbook, all PH 211. 'Reaches most handouts' fails. | grep -l ph21x-lab-handbook: ph211 capstone, describing, designing, hypothesis-testing, uncertainty (plus the handbook itself) |
| P-C | L6-record | concede | H5 and H7 have no handbook passage, and the reach is PH 211 only. | catalog.md:54,56; grep result above |
| P-D | L3-earns-its-place | concede | The owner should rule whether H2 or D-0221 fills linearizing. | sim-stretch-the-axis DECISIONS.md:2334 'first lesson of linearization' |
| P-D | L6-record | answer | D-0221 chose a tool over teaching the stretch/compress rule in Excel. H2 pictures a different handbook method, the calculated new column, so D-0221 does not settle it. The zoom overlap is conceded under H2. | sim-stretch-the-axis DECISIONS.md:2334 'if the graph curves up, stretch the horizontal axis ... Asked whether to teach the rule in Excel or build the tool'; catalog.md:51 'Calculating a new column of data' |
| P-G | L3-earns-its-place | concede | It depends on D, serves one lab, and that lab already has a schematic. | ph213-hypothesis-testing-handout.md:57,61 |
| P-G | L6-record | concede | State what the loop adds over Figure 1. | PERTURB-REPORT.md:192 |
| P-F | L3-earns-its-place | concede | The rules are Lab 4's pair. | range/index.html:57-58 |
| P-F | L6-record | concede | The rules match Lab 4, and the page keeps a score. | range/index.html:219 'Machines identified' |
| P-I | L3-earns-its-place | concede | Fold it into D. | PERTURB-REPORT.md:194 'Minutes, with D' |
| B-1 | L3-earns-its-place | concede | Handbook figures reach five PH 211 handouts, not nearly every one. | grep -l ph21x-lab-handbook result |
| B-1 | L6-record | concede | H4 and H10 carry Lab 3 and Lab 4 answers, and reach is PH 211 only. | fill-in-blanks-rule; range/index.html:57-58 |
| B-2 | L3-earns-its-place | concede | The owner's call. The payoff rests on his unverified reflection. | PERTURB-REPORT.md:204-210 |
| B-2 | L6-record | answer | D-0221 ruled a tool versus Excel instruction for the linearization rule. It does not rule on TA-projected figures generally, and B-2 is about any loop. | sim-stretch-the-axis DECISIONS.md:2334 'Asked whether to teach the rule in Excel or build the tool'; PERTURB-REPORT.md:204 'Make the loop the TA's prop' |
| FORM-still | L4-accessibility | concede | The WCAG cell is too narrow for data stills and their PNG copies. | catalog.md:17 'text alternative only (1.1.1)' |
| FORM-loop | L4-accessibility | concede | There is no reduced-motion rule, and the scroll container is not focusable. | loops.html:13 'min-width: 640px'; grep prefers-reduced-motion/tabindex: none |
| FORM-scrubber | L4-accessibility | concede | The visible label is aria-hidden, and the spoken name differs. | interval/index.html:161 aria-hidden label plus off-screen say |
| FORM-sim | L4-accessibility | concede | The owner should rule the full AA scope. The floor cell omits 2.5.7 and 1.4.10. | catalog.md:20 |
| H5 | L6-record | concede | three-estimates (a) asks students to judge dominates versus negligible. | stills/quad-3.svg 'One source 10 times the other' |
| P-B | L6-record | concede | One PR across all six copies inside the item review is reasonable sequencing. | hint text 'exponents become multiplication factors' in six handouts |
| P-E | L6-record | concede | The form is inconsistent between the catalog (scrubber, M) and the report (sim). | catalog.md:58 vs PERTURB-REPORT.md:190 |
| P-H | L6-record | concede | PH 211 Lab 3 is ruled-change, not converted. The report is wrong. | ph211-uncertainty-handout.md:11 'status: ruled-change'; PERTURB-REPORT.md:193 'a converted file's alt text' |
| M-H1 | M-stills | concede | Six bullets, but the markers cover four items. | ph21x-lab-handbook.md:34-39 |
| M-H3 | M-stills | concede | Panel 2 fixes the interval at the adjacent marks. | ruler-2.svg 'somewhere between these two marks' |
| M-H5 | M-stills | concede | 3.2/3.0 = 1.067 reads as 7%, while √10/3 = 1.054. The caption's 5% does not follow from the displayed numbers. | quad-2.svg 'total 3.2' and 'is 3.2: 5% more than the larger.' |
| M-H2 | M-loops | concede | The moves pair up symmetrically and the last point is still. | linearize.svg --dx: -62.4, -93.6, -93.6, -62.4, 0px |
| M-H7 | M-loops | concede | The deviation rule is printed only in PH 212 Lab 2. | ph212-extending-a-model-handout.md:168; agree-still.svg:39 |
| M-213-2a | M-loops | concede | The plates span 254 to 386, but L2 spans 242 to 398. | crt-still.svg:12 'M254 178H386'; :19 'M242 314H398' |
| M-H9 | M-interval | concede | The page prints a factor of 2 beside the handout's √2 and does not acknowledge the conflict. | interval/index.html growthText 'times that of x.'; handout hint |
| M-H10 | M-range | concede | The page prints the intercept ± and the verdict that the handout asks students to produce. | range/index.html:219; ph211-hypothesis-testing analyze-data b |

Defender's notes:

```text
Defence summary: I conceded nearly everything and answered four rows: 211-4a L6, 211-4b L1 and L6, P-D L6, and B-2 L6. Systemic concessions:
(1) The Section A premise is false today. Only 5 handouts (PH 211 Labs 3-6 and Capstone) link ph21x-lab-handbook, so 'serves most labs' and B-1/P-C reach fail.
(2) Catalog.md contradicts itself. :223 bans the event that 211-3a animates (:100). H4 carries 'high' yet is proposed. 'Low to medium' is not on the scale.
(3) H10's rules are Lab 4's exact hypotheses (d ∝ h, d² ∝ h). Its own test shows the intercept decides at the default range.
(4) H8's LINEST claim is wrong: LINEST takes only the x and y ranges.
(5) Mockup defects are real: linearize --dx is symmetric (-62.4, -93.6, -93.6, -62.4, 0); quad-2 displays 3.2/3.0 (6.7%) but captions 5%; crt-still plates are shorter than L2.
(6) PERTURB-REPORT P-H mislabels PH 211 Lab 3 as converted; it is ruled-change.
One fact for the checker: the printed propagation LaTeX {\alpha(\Delta x/x)}^{2} is literally α²(Δx/x)², so the equation is right and only the hint is wrong. Only ph211-data-analysis and ph21x-problem-solving-strategy are status: converted.
```

### Round 2: rebuttal for the attackers

| id | lens | reply | text | evidence |
|---|---|---|---|---|
| 211-4b | L1-answer-risk | reject | The handout prints the plumb bob's position, never that d runs from it to the carbon mark. That procedure is what data-to-collect asks students to list, so it is Medium. | Grep 'plumb\|carbon' over ph211-hypothesis-testing-handout.md hits only :45 'Carbon paper' and :46 the plumb bob item. :94 asks 'what quantities will you need to measure ... List the steps you will follow'. The loop's cluster also previews :154 'range ... of your measured values of d'. |
| 211-4a | L6-record | accept | Right. Recommendation a prints the bench-to-real correspondence (cliff to floor-to-ramp-bottom), and b prints ramp height to boulder height. The mapping panel restates printed text. | ph211-hypothesis-testing-handout.md:188 'dividing the height of the cliff ... (A) by the height from the floor to the bottom of the ramp'; :189 'the height on the ramp that corresponds to the height of the highest boulder (B)'. |
| 211-4b | L6-record | reject | The equipment list names the zero point, not the measurement from zero to the mark. Placing the row at Part 3 does not hide it from Part 2's planners, who read the same page. | ph211-hypothesis-testing-handout.md:46 (plumb bob only), :90 'diagram that defines the relevant variables (such as h and d)', :94 'List the steps'. Plumb and carbon appear nowhere else (grep). catalog.md:108 'Part 3, data-table'. |
| P-D | L6-record | accept | The quote is accurate, and D-0221 weighs tool against Excel instruction for the rule. It is still status proposed and does not settle a handbook loop. The zoom overlap is already conceded. | git show sim-stretch-the-axis:DECISIONS.md, line 2334: 'Asked whether to teach the rule in Excel or build the tool, he ruled the standalone tool'. Line 2330: '- status: proposed'. catalog.md:51 H2 'Calculating a new column of data'. |
| B-2 | L6-record | accept | In substance, D-0221 rules only tool against Excel instruction, not TA-projected figures. The cited line is wrong: the 'TA's prop' phrase is at PERTURB-REPORT.md:242, not :204, and the objection's 204-210 is wrong too. | grep -n "TA's prop" PERTURB-REPORT.md gives 242; lines 204-210 are rulings 20-21. D-0221 at sim-stretch-the-axis DECISIONS.md:2334 'teach the rule in Excel or build the tool'; :2330 status proposed. |

### Round 3: independent check

Questions as given to the checker, with no argument attached:

- **H4** (L1-answer-risk): Does curriculum/ph211/ph211-uncertainty-handout.md ask students to write the general rule for a digital instrument's uncertainty, and does curriculum/ph21x/ph21x-lab-handbook.md state that rule anywhere?
- **H4** (L3-earns-its-place): Does ph211-uncertainty-handout.md already contain a table of digital display images paired with value intervals, with a question asking students to state the general rule for a digital instrument's uncertainty?
- **H4** (L6-record): What does question fill-in-blanks-rule in PH 211 Lab 3 ask the student to produce?
- **211-5a** (L1-answer-risk): Does question get-familiar-with-data part b in curriculum/ph211/ph211-designing-an-experiment-handout.md ask students to identify where in the plot the rolling motion happens, which catalog.md row 211-5a shows labelled?
- **211-5a** (L2-physics-stats): Does part b of get-familiar-with-data in curriculum/ph211/ph211-designing-an-experiment-handout.md ask students to identify where in the plot the rolling happens, and does it describe the end of the run as a bounce?
- **211-5a** (L3-earns-its-place): Does the get-familiar-with-data question in ph211-designing-an-experiment-handout.md have students record a real cart run and view its graphs in the software before part b?
- **211-5a** (L6-record): What does part b of question get-familiar-with-data in PH 211 Lab 5 ask the student to identify?
- **212-3b** (L1-answer-risk): Do questions linear-motion-detector (a) and rotational-photogate (a) in curriculum/ph212/ph212-designing-experiments-handout.md ask what each sensor measures directly, which catalog.md row 212-3b says the picture shows?
- **212-3b** (L2-physics-stats): Do questions linear-motion-detector and rotational-photogate in curriculum/ph212/ph212-designing-experiments-handout.md ask what quantity each sensor measures directly?
- **212-3b** (L3-earns-its-place): Do the two questions in ph212-designing-experiments-handout.md Week 1 Part 2 ask what each sensor measures directly?
- **212-3b** (L6-record): What does part a of each of the two sensor questions in PH 212 Lab 3 Week 1 Part 2 ask?
- **212-5b** (L1-answer-risk): Does question perform-experiment in curriculum/ph212/ph212-sharing-and-comparing-handout.md require a sketch of each mode found, and is λ = 2L/n with n counting antinodes already printed in that handout?
- **212-5b** (L6-record): What does question perform-experiment in PH 212 Lab 5 ask students to include for each mode?
- **213-2b** (L1-answer-risk): Does curriculum/ph213/ph213-hypothesis-testing-handout.md print what the zero point for Δy is, as opposed to only that it moves?
- **213-2b** (L2-physics-stats): Does question measurement-plan in curriculum/ph213/ph213-hypothesis-testing-handout.md ask students to explain how they will find the zero point for Δy?
- **213-2b** (L6-record): What does question measurement-plan in PH 213 Lab 2 ask, and what does the hint under it already say?
- **213-3a** (L1-answer-risk): Do questions probe-sweep, compare-prediction and field-direction-method in curriculum/ph213/ph213-data-taking-handout.md ask students to find where the reading is largest and smallest as the probe swings, and to describe that method?
- **213-3a** (L2-physics-stats): Does question compare-prediction in curriculum/ph213/ph213-data-taking-handout.md ask how the directions of maximum and minimum ΔV relate to the field?
- **213-3a** (L6-record): What do questions probe-sweep and compare-prediction in PH 213 Lab 3 ask students to find, and does 213-3a show it?
- **211-3a** (L2-physics-stats): Does the Not-proposed list in docs/design/2026-12-20-visual-aids/catalog.md (section C) exclude any simulation of the ball leaving the ramp in PH 211 Lab 3, and does row 211-3a animate that event?
- **211-3a** (L6-record): Does catalog section C list a Lab 3 simulation of the ball leaving the ramp as not proposed, and does row 211-3a animate that event?
- **H11** (L3-earns-its-place): Does any handout question ask students to choose which quantity in a given system serves as the independent variable, rather than read it off the apparatus?
- **H12** (L3-earns-its-place): Does any handout in curriculum/ mention least squares or ask how a trendline's parameters are found?
- **H13** (L5-build-cost): Does the Lab Handbook's 'Predictions, Hypotheses, and Models' section already list the experiment cycle's steps in words?
- **H13** (L6-record): Which capstone handouts contain the 'Remember, an experiment always:' list?
- **211-2a** (L3-earns-its-place): Does stills/plot-2.svg draw its data points joined by a line, and does ph211-data-analysis-handout.md state why points should not be connected?
- **211-2a** (L6-record): Does the H1 figure set already show a plot whose points are joined by lines, and what reason does the Lab 2 plotting hint give for not joining them?
- **212-4a** (L6-record): What does question record-observations in PH 212 Lab 4 ask, and does it mention reading a period off a graph?
- **213-2a** (L3-earns-its-place): Does ph213-hypothesis-testing-handout.md already include a schematic of the CRT showing the beam deflected, and mention a disassembled tube available to students?
- **213-4a** (L6-record): Does the PH 213 Lab 4 hint on the minimum number of data points already state that two points always make a line?
- **213-5a** (L3-earns-its-place): Does the water-analogy column of the table in ph213-analysis-and-testing-handout.md map resistance to viscosity or to pipe width?
- **H8** (L6-record): Does any handout teach a steepest-and-shallowest-line method for slope uncertainty, and what inputs does the LINEST call printed in the handouts take?
- **F-exponent** (fixed): In the propagation box of the handouts for PH 212 Lab 5, the PH 212 Capstone, and PH 213 Labs 3, 4, 5 and the PH 213 Capstone (under curriculum/), quote by file and line what each says about the uncertainty term for a squared quantity x^2. Then derive from first principles the relative uncertainty of w = x^2 when x is one measurement with relative uncertainty dx/x. Is what each handout says equal to your result, and if not, by what factor does it differ? Check numerically at x = 4 +/- 0.4.

| id | lens | result | answer | evidence |
|---|---|---|---|---|
| H4 | L1-answer-risk | answered | Yes, the handout asks for the general rule. The handbook does not state it anywhere: its Sources of Uncertainty item c only names 'the sensitivity of your instruments (e.g. the digital scale)'. | curriculum/ph211/ph211-uncertainty-handout.md:119 'Write a description of the general rule for estimating the uncertainty in a digital instrument'; curriculum/ph21x/ph21x-lab-handbook.md:75 'c)  the sensitivity of your instruments (e.g. the digital scale)'; no other digital passage in the handbook |
| H4 | L3-earns-its-place | answered | Yes. Three stopwatch display images (0.16, 01.64, 01.642), each paired with 'lies between ___ sec and ___ sec'. Row 1 is filled (1.55 to 1.65), rows 2 and 3 are blank. Question fill-in-blanks-rule asks for the general rule. | curriculum/ph211/ph211-uncertainty-handout.md:116-136, question at 118-120; row 1 alt 'The numbers 0.16' with '1.55 sec and 1.65 sec' (line 125-127) |
| H4 | L6-record | answered | Students fill in the low and high times for the last two table rows (01.64 and 01.642), then write a description of the general rule for estimating a digital instrument's uncertainty from the table. | curriculum/ph211/ph211-uncertainty-handout.md:119 'Fill in the blanks in the last two rows of the table. Write a description of the general rule...'; title line 27 'Lab 3 – Uncertainty' |
| 211-5a | L1-answer-risk | answered | Mostly. Part b asks which part of the motion students want to analyze and how to identify where in the plot it happens. It does not use the word 'rolling'. The row's labels (waiting, rolling, stopping) mark exactly the regions part b asks students to find. | curriculum/ph211/ph211-designing-an-experiment-handout.md:107 'Which part of the cart's motion are you interested in analyzing? Describe how you can identify where in your plot that part of the motion is happening.'; catalog.md:114 |
| 211-5a | L2-physics-stats | answered | It asks where in the plot the chosen part of the motion happens, without naming it 'rolling'. Yes, it describes the end as a bounce: data may be recorded 'after it bounces against the foam'. The catalog row calls the end 'stopping'. | curriculum/ph211/ph211-designing-an-experiment-handout.md:107 '(Note that ... the detector might record data before the cart starts to move or after it bounces against the foam.)'; catalog.md:114 'waiting, rolling, stopping' |
| 211-5a | L3-earns-its-place | answered | Yes. Part a has students measure a trial run of the cart down the ramp at a low angle in Graphical Analysis and say what data is shown. Its hint explains how to display the acceleration graph and the raw position, velocity and acceleration data. | curriculum/ph211/ph211-designing-an-experiment-handout.md:101 'Open up Graphical Analysis and measure a trial run of the cart going down the ramp at a low angle. What data is shown in the software?'; hint 104 |
| 211-5a | L6-record | answered | The part of the cart's motion the student wants to analyze, and how to identify where in the plot it happens. A note warns of pre-motion data and data from after the bounce against the foam. The hint suggests the position vs time graph. | curriculum/ph211/ph211-designing-an-experiment-handout.md:107, 110; title line 42 'Lab 5 – Designing an Experiment' |
| 212-3b | L1-answer-risk | answered | Yes. Part a of both questions asks what quantity the sensor measures directly and what Graphical Analysis calculates. The 212-3b row says the picture shows what each instrument measures before the software calculates anything. | curriculum/ph212/ph212-designing-experiments-handout.md:142 'What quantity is the motion detector measuring directly and what quantities are being calculated in Graphical Analysis?'; :176 same for the photogate; catalog.md:148 |
| 212-3b | L2-physics-stats | answered | Yes, in part a of each. Each part a also asks how to find the average acceleration, or average angular acceleration, from the recorded data. | curriculum/ph212/ph212-designing-experiments-handout.md:142 and :176 |
| 212-3b | L3-earns-its-place | answered | Yes, the two sensor questions do, in part a. Week 1 Part 2 holds six questions in all: linear-by-hand, linear-motion-detector, compare-linear, rotational-by-hand, rotational-photogate and compare-rotational. Only the two sensor ones ask this. | curriculum/ph212/ph212-designing-experiments-handout.md Part 2 heading line 103; questions at 131, 139, 149, 165, 173, 183; part a at 142, 176 |
| 212-3b | L6-record | answered | Each part a asks what quantity the sensor (motion detector, or photogate in Angular Motion mode with one spoke) measures directly, and what Graphical Analysis calculates. It also asks how to find the average (angular) acceleration from the data. | curriculum/ph212/ph212-designing-experiments-handout.md:142, :174-176; title line 21 'Lab 3 – Designing Experiments (2 weeks)' |
| 212-5b | L1-answer-risk | answered | Yes to both. perform-experiment says 'Include a sketch of each mode that you find.' The handout prints λn = 2L/n, with n the mode number that 'counts the number of anti-nodes, or maxima'. | curriculum/ph212/ph212-sharing-and-comparing-handout.md:131; :64 'λn = 2L/n ... counts the number of anti-nodes, or maxima' |
| 212-5b | L6-record | answered | A sketch of each mode found, inside data recorded in an organized form. Students changing the mode should find as many modes as possible. | curriculum/ph212/ph212-sharing-and-comparing-handout.md:131 'Include a sketch of each mode that you find.'; title line 27 'Lab 5 – Sharing & Comparing' |
| 213-2b | L1-answer-risk | answered | No. The handout says only that the zero point changes each time V_A changes. It never says what the zero point is (for example the undeflected spot). The schematic's alt text defines total deflection as the source-to-landing height difference, a geometric definition, not an on-screen zero. | curriculum/ph213/ph213-hypothesis-testing-handout.md:140 'Each time you change V_A you will change the zero-point on the screen. Make sure you make each measurement from the new zero point.'; :61 alt text |
| 213-2b | L2-physics-stats | answered | Yes. It asks for an explanation of how students will find the zero point from which to measure Δy in each of their two experiments. | curriculum/ph213/ph213-hypothesis-testing-handout.md:137 'include an explanation of how you'll find the zero point from which to measure Δy in each of your two experiments.' |
| 213-2b | L6-record | answered | It asks how measurements will be made with the equipment, including how the zero point for Δy is found in each experiment. The hint says each change of V_A changes the zero point, so each measurement is made from the new zero. | curriculum/ph213/ph213-hypothesis-testing-handout.md:137, :140; title line 18 'Lab 2 – Hypothesis Testing' |
| 213-3a | L1-answer-risk | answered | Yes. probe-sweep has students swing the black probe round the red one and mark where the potential difference is largest and smallest. compare-prediction relates those directions to the field. field-direction-method asks for a method to find field magnitude and direction with the holder and multimeter. | curriculum/ph213/ph213-data-taking-handout.md:105, :109, :130 |
| 213-3a | L2-physics-stats | answered | Yes. It asks students to compare their predicted field to the directions of maximum and minimum ΔV and say how they are related. | curriculum/ph213/ph213-data-taking-handout.md:109 'Compare your prediction of the electric field to the directions of maximum and minimum ΔV. How are they related?' |
| 213-3a | L6-record | answered | probe-sweep: the black-probe positions with the largest and smallest ΔV, marked on the sketch. compare-prediction: how those directions relate to the predicted field. 213-3a is unbuilt; its row draws a reading bar changing over the swing and no field, which would show where the reading peaks. | curriculum/ph213/ph213-data-taking-handout.md:105, :109; catalog.md:189 'a bar shows the meter reading changing. No field is drawn.'; catalog.md:246 built list excludes 213-3a |
| 211-3a | L2-physics-stats | answered | Yes, section C excludes 'any simulation of the ball leaving the ramp' for PH 211 Lab 3. Row 211-3a is a Loop that animates one roll, with the ball leaving the ramp as the start event. The catalog's form table separates a loop (watch only) from a sim (choose). | catalog.md:223 '- PH 211 Lab 3: any simulation of the ball leaving the ramp.'; catalog.md:100 'One roll: the ball leaves the ramp (start) and reaches the pad (stop)', Form 'Loop'; catalog.md:18-23 |
| 211-3a | L6-record | answered | Yes on both: section C lists it as not proposed, and row 211-3a animates the ball leaving the ramp. The row calls itself a Loop, not a Sim. | catalog.md:223; catalog.md:100 |
| H11 | L3-earns-its-place | answered | Yes. PH 212 Lab 3 asks which quantity might serve as the independent variable. PH 211 Lab 5 has students list quantities and pick the one they will change. PH 212 Lab 5 has them choose one of hanging mass, frequency or mode number. | curriculum/ph212/ph212-designing-experiments-handout.md:91 'Which quantity might be used as the independent variable...?'; ph211/ph211-designing-an-experiment-handout.md:167; ph212/ph212-sharing-and-comparing-handout.md:80 'Choose one that you will vary in a controlled way – your independent variable.' |
| H12 | L3-earns-its-place | answered | No. No handout mentions least squares, and none asks how a trendline's parameters are found. The nearest is the PH 212 Capstone line 'GA will find the best values of each parameter', which does not say how. PH 211 Lab 5 shows RMSE without explaining it. | grep -rni 'least.squares\|least-squares\|minimi\|best values' curriculum/ -> only ph212-capstone-handout.md:107 plus unrelated 'minimize uncertainty/damage' lines; ph211-designing-an-experiment-handout.md:119 RMSE |
| H13 | L5-build-cost | answered | Not as a step list. The section describes hypothesis, model, prediction, designing so data can agree or disagree, and supported or refuted, in three prose paragraphs. The numbered five-step list appears only in the capstones. | curriculum/ph21x/ph21x-lab-handbook.md:80-86 (prose, no list) |
| H13 | L6-record | answered | Two: the PH 211 Capstone and the PH 212 Capstone. The PH 213 Capstone does not have the list. | grep -rn 'Remember, an experiment always' curriculum/ -> ph211/ph211-capstone-handout.md:91, ph212/ph212-capstone-handout.md:181 |
| 211-2a | L3-earns-its-place | answered | Yes on both. plot-2.svg draws a polyline joining its five points; its desc says 'Lines join the points.' The Lab 2 handout says lines on a scatter plot imply a relationship between the points that might not exist. | docs/design/2026-12-20-visual-aids/stills/plot-2.svg:3, :19 polyline through the five circle centres; curriculum/ph211/ph211-data-analysis-handout.md:70 'Adding lines to a scatter plot implies a relationship between the data points that might not exist.' |
| 211-2a | L6-record | answered | Yes, plot-2 of the H1 set ('Four things missing') joins its points with a line. The hint's reason: adding lines to a scatter plot implies a relationship between the data points that might not exist. | stills/plot-2.svg:2-3, :19; curriculum/ph211/ph211-data-analysis-handout.md:70 |
| 212-4a | L6-record | answered | It asks students to perform the experiment and record observations clearly, with any significant uncertainty sources in the dependent variable estimated and stated. It does not mention reading a period off a graph. | curriculum/ph212/ph212-hypothesis-testing-handout.md:112 'Perform the experiment and record your observations in a clear form. If there are any significant sources of measurement uncertainty in the dependent variable, estimate and record those values as well and state the sources.' |
| 213-2a | L3-earns-its-place | answered | Yes on both. A schematic of the tube shows the beam bent upward by the deflecting region. The text says 'A disassembled tube is also available for inspection.' | curriculum/ph213/ph213-hypothesis-testing-handout.md:57 'A schematic of the tube is shown below. A disassembled tube is also available for inspection.'; :61 alt text '...causing the beam to bend upwards' |
| 213-4a | L6-record | answered | Yes, in substance though not in those words. The hint says it takes at least three points to test a straight-line prediction, since a straight line can always be drawn between two points. | curriculum/ph213/ph213-model-building-handout.md:86 '...it takes at least three points to test the prediction of a straight line, since you can always draw a straight line between two points.' |
| 213-5a | L3-earns-its-place | answered | Viscosity. The water-analogy cell for resistance reads 'Resistance to flow / viscosity.' Pipe width is not mentioned. The catalog row's 'narrow pipe' is not in the table. | curriculum/ph213/ph213-analysis-and-testing-handout.md:67 '\| Resistance \| ... \| Ohm (Ω) = 1 V/A \| Resistance to flow / viscosity. \|' |
| H8 | L6-record | answered | No handout teaches a steepest-and-shallowest-line method. The LINEST call printed in the handouts takes y-data range, x-data range, TRUE, TRUE: no error bars or uncertainties go in. Seven handouts carry LINEST. | grep -rni 'steepest\|shallowest\|worst' curriculum/ -> none; ph212/ph212-designing-experiments-handout.md:344 '=LINEST(y-data range, x-data range, TRUE, TRUE)'; same at ph211-designing-an-experiment:251, ph212-capstone:438, ph212-sharing-and-comparing:290; ph213 alt text '=LINEST(B2:B10,A2:A10, TRUE,TRUE)' in analysis-and-testing:290, capstone:563, model-building:127 |
| F-exponent | fixed | answered | All six handouts print α(Δx/x)² under the root, giving √2·Δx/x for x². The correct result for one measurement is 2·Δx/x, so the handouts are low by a factor of √2 (about 1.414). At x = 4 ± 0.4: correct is 0.20, the handouts give 0.141. | Formula with α outside the square: ph212-sharing-and-comparing:164, ph212-capstone:454, ph213-data-taking:165, ph213-model-building:141 (δw at :252), ph213-analysis-and-testing:278, ph213-capstone:551. Hint 'we would add (Δx/x)²+(Δx/x)²=2(Δx/x)²': ph212-sharing:170, ph212-capstone:460, ph213-data-taking:171, model-building:260, analysis-and-testing:284, ph213-capstone:557. Derivation: dw/w=2dx/x. node: (3.6²,4.4²)=(12.96,19.36), half-range 3.2, /16 = 0.200; 2*0.1=0.2; √2*0.1=0.1414 |

Left unchecked by the cap: 211-4b (contested change).

### Round 3b: the sixteenth agent

Run after the synthesis, so the synthesis and its table do not reflect it. Questions written by the orchestrator from the objections, given to a fresh Opus checker with no argument attached:

- **211-2b**: In curriculum/ph211/ph211-data-analysis-handout.md, around Part 4 and the question acceleration-vs-angle: does the handout itself describe how the class chart or table of each group's fitted value and angle gets built, and who builds it? Quote the lines.
- **212-1a**: In curriculum/ph212/ph212-data-analysis-handout.md Part 2: does the handout define "period" in its own words where it first uses it, and does the lab have students work with a physical pendulum at that point? Quote the lines.
- **212-3a**: In curriculum/ph212/ph212-designing-experiments-handout.md Week 1 Part 1: is the relation a = alpha r printed, and what does the next question after it ask the student to state? Is the flywheel apparatus in front of the student at that point? Quote the lines.
- **212-5a**: In curriculum/ph212/ph212-sharing-and-comparing-handout.md, "Tips when searching for standing waves": what do the tips say to look for, and at that point does the student have a physical oscillator whose frequency they vary themselves? Quote the lines.
- **212-5c**: In curriculum/ph212/ph212-sharing-and-comparing-handout.md Part 5 near the question groups-agree: before that question, does the handout have groups put their measured values (with uncertainties?) side by side, for example on whiteboards? Quote the lines. Separately, in docs/design/2026-12-20-visual-aids/catalog.md, how does row 212-5c describe its own relation to row H7?
- **212-Ca**: In curriculum/ph212/ph212-capstone-handout.md, "Creating a custom curve fit": what does the handout say the software does, what does the try-it there ask the student to find, and would an animation of a three-parameter curve settling onto data of the form y = A x + B x^2 + C sin x show the sign or size of any parameter the try-it asks for? In catalog.md, what does row H12 show, and does 212-Ca show the same thing?
- **213-3b**: In curriculum/ph213/ph213-data-taking-handout.md Part 2, "Representing field strength": which ways of drawing field strength does the handout name, in what words, and does any question there ask the student to choose among them? Quote the lines.
- **P-G**: In curriculum/ph213/ph213-hypothesis-testing-handout.md: does the handout already print a schematic or picture of the cathode ray tube showing its regions, and does it offer students a disassembled tube to look at? Quote the lines and name the picture file.
- **211-4b**: In curriculum/ph211/ph211-hypothesis-testing-handout.md: (a) does any line state that the distance d is measured from the point under the plumb bob to the mark the ball leaves on the carbon paper? (b) Which questions before Part 3 ask students to plan, list or define how d or the data are measured? Quote the lines with their question ids.

| id | result | answer | evidence |
|---|---|---|---|
| 211-2b | answered | Partly. The handout says groups report their fitted a and the instructor adds each set's angle to "the chart". It never says who makes the chart, what it is (board, spreadsheet) or how a group reports to it. Students are then told to copy the class's angle and slope data. | curriculum/ph211/ph211-data-analysis-handout.md:183 "Once all of the groups have reported the value of $a$ from the fit to their linearized data, your instructor will add additional information to the chart - the angle of the incline"; :57 "you'll be given the value of your angle and share your results with your class"; :194 "Copy the angle and slope data for the entire class into your own Excel spreadsheet." |
| 212-1a | answered | Yes, in a parenthesis in the first sentence of Part 2 (the source's own word order: "period the of"). The lab uses a real simple pendulum, a mass on a string, not a physical pendulum. Part 2 is planning; the swinging starts after a class consensus and 'proceed with the experiment'. | curriculum/ph212/ph212-data-analysis-handout.md:68 "determine period the of a simple pendulum (how long it takes to complete one full swing cycle)"; :39 "Simple pendulum consisting of a mass on a light string"; :75 "get the pendulum length ... from your instructor. Then proceed with the experiment." |
| 212-3a | answered | Yes, $a = \alpha r$ is printed at line 84. The next question, model-variables, asks for the independent and dependent variables. The one after it, dependent-variables-relation, asks for the equation linking the two dependent variables. The flywheel is on the equipment list, but the hands-on work starts in Part 2; Part 1 does not say whether the apparatus is at hand. | curriculum/ph212/ph212-designing-experiments-handout.md:84 "$a = \alpha r$"; :91 "Which quantity might be used as the independent variable"; :96 "what is the equation that expresses one in terms of the other?"; :54 "- Flywheel"; :103 "### Part 2: Explore the Physical System" |
| 212-5a | answered | The tips say: go slowly in small steps; try small variations near a suspected standing wave; look for sharper nodes, larger antinodes and less vibration at the oscillator; and let one wave guide you to others. Yes: the students have an oscillator and a frequency generator and set the frequency themselves, if they chose frequency as their variable. | curriculum/ph212/ph212-sharing-and-comparing-handout.md:138 "Look for sharper nodes, larger antinodes, and less vibration at the oscillator."; :137 "especially true when varying frequency"; :49-50 "Oscillator" / "Frequency generator"; :84 "You can vary the frequency of oscillations using the frequency generator." |
| 212-5c | answered | Yes: each group puts its measured mass density on a whiteboard, and the instructor may also collect results on the front board, all before groups-agree. The whiteboard list does not ask for the uncertainty, though students computed it earlier (uncertainty-expression). In the catalog, row 212-5c calls itself "H7 with more than two values." | ph212-sharing-and-comparing-handout.md:180 "prepare a whiteboard. They may also collect your results to put on the front board"; :185 "The measured value of the mass density for your string."; :175 uncertainty-expression; catalog.md:162 "H7 with more than two values." |
| 212-Ca | answered | Handout: GA "will find the best values of each parameter", and can show their uncertainties. The try-it asks for A, B and C with uncertainties, which parameter is negative, and what that means. The catalog row names only the data's form, so whether the animation shows a sign or size cannot be told from it. H12: a line swinging to the smallest misses, with R². 212-Ca: a three-parameter curve, not the same. | ph212-capstone-handout.md:107 "GA will find the best values of each parameter"; :118 "Find the values for A, B, and C as well as their associated uncertainties. Which parameter is negative?"; catalog.md:61 H12 "A line swings and slides until the misses are smallest"; :168 212-Ca "settles onto the practice data's form" |
| 213-3b | answered | Two ways are named: Length (arrow length proportional to magnitude) and Width or color (equal-length arrows, heavier or coloured for larger fields). The handout leaves the choice to the student, in a sentence. No question asks the student to choose among them or justify a choice; vector-map asks only for the map. | curriculum/ph213/ph213-data-taking-handout.md:138 "Length: Often the strength of the field is represented by making the length of the arrow proportional"; :139 "Width or color: ... using heavier arrows or different colors"; :142 "The choice of representation is up to you."; :145 vector-map |
| P-G | answered | Yes on both. It prints a schematic, file ph213-hypothesis-testing-handout-media/crt-schematic.png. Its alt text describes the source, the accelerating region (VA), the deflecting region (VD) and the screen; a third zero-field region is named only in text. It also says a disassembled tube is available for inspection. | curriculum/ph213/ph213-hypothesis-testing-handout.md:57 "A schematic of the tube is shown below. A disassembled tube is also available for inspection."; :61 "![Schematic diagram of a cathode ray tube...](ph213-hypothesis-testing-handout-media/crt-schematic.png)"; :53-55 three stages L1, L2, L3 |
| 211-4b | answered | (a) No. Plumb bob and carbon paper appear only in the equipment list; no line says d runs from below the bob to the mark. (b) experimental-setup asks for a labeled diagram defining h and d; data-to-collect asks what to measure, the range, and the steps; uncertainty-sources a asks about uncertainty in d; analysis-plan asks for the graphs. | ph211-hypothesis-testing-handout.md:45 "Carbon paper"; :46 "Plumb bob (a pointed weight hanging directly below where the ball leaves the ramp)"; :90 experimental-setup "diagram that defines the relevant variables (such as *h* and *d*)"; :94 data-to-collect "List the steps you will follow"; :117; :137 |
