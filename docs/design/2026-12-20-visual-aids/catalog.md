# Visual aid ideas for the PH 21X labs

Written by Claude, 2026-12-20, on the showcase branch
`showcase/2026-12-20-sim-ideas`, for the owner to rule on. Nothing here is
ruled and no handout is changed. Sources: the 19 handouts, the Lab Handbook
and the problem-solving page under `curriculum/` at 9569c6e, read in full.

**Main has moved since this file was written** (D-0232 renamed the handout
files; D-0233 rewrote the handbook's uncertainty sections). The branch
report's section 9 says which rows that touches: at the least H3, H5, H6,
H7, H8 and H9, and section E's count of five handouts.

**Read `critique.md` beside this file before ruling.** It attacks every row
here, and section E at the end lists the statements in this file that it
showed to be wrong. Sections A to D are left as the critics read them.

This file is written so it could be public: it says what each picture would
show, and never what a lab's data turn out to say.

## How to read it

**Form.** Each idea gets the lowest form that carries its meaning.

| Form | What the student does | Works in Word and PDF | WCAG |
|---|---|---|---|
| Still | reads one frame, or a strip of three to five | yes, as it is | text alternative only (1.1.1) |
| Loop | watches a process; changes nothing | its still, or a link to the page | starts only when the reader ticks Play, so 2.2.2 is met without a time limit; the still is the default and what prints |
| Scrubber | moves one control over a fixed picture | a still at one setting | keyboard-operable control, results as text (1.3.1, 2.1.1, 4.1.3) |
| Sim | makes a choice and sees its consequence | no; a link | the sims' existing floor: labels, status regions, 44 px targets, no colour-only meaning |

The test between a loop and a sim is what the student does, not what it
costs: watching gets a loop, predicting gets a sim.

**Answer risk.** A picture can hand over what a question asks the student
to work out. *None*: the picture is about method and uses no lab's
apparatus or data. *Low*: it shows the lab's apparatus but only what the
handout already prints. *Medium*: it overlaps a question; the owner decides
whether it helps or tells. *High*: it is the answer; listed under "Not
proposed".

**Cost.** Order of magnitude, from this session's own builds. *S*: a
script-drawn figure with its test, about an hour. *M*: a loop with physics
or a scrubber, with its test, about half a session. *L*: a sim taken
through the house sequence (spec, critique, build, review), one to two
sessions, as Cart on a Track was.

**Built** marks the eight mockups in this folder.

## A. Ideas that serve every lab: the Lab Handbook

The handbook has seven sections, and 18 of the 19 lab handouts either link
to it or carry one of its section titles (a count by grep at 9569c6e: the
word Linearization is in 17 handouts, Required Plot Elements in 14, Sources
of Uncertainty in 13, What is Uncertainty in 12). So one picture made for a
handbook section serves most of the labs. These come first for that reason.

| ID | Idea | Form | Handbook section | What it carries | Risk | Cost |
|---|---|---|---|---|---|---|
| H1 | **A complete plot, and one with four things missing.** Each required element called out by a numbered label. | Still | Required Plot Elements | The six-item list as one picture a student can hold a plot against. | None | S, **built** (`stills/plot-*.svg`) |
| H2 | **A new column straightens the curve.** A table gains a calculated column; each point slides sideways by its own amount; a line appears. | Loop | Linearization | "Calculating a new column of data" is the sentence students ask about. The uneven slide is what separates a power from a zoom. | None with the invented tiles; see note 1 | S, **built** (`loops/linearize.svg`) |
| H3 | **A reading is an interval.** A ruler edge between two marks; the lowest and highest probable values; half the range; A ± ΔA. | Still, three panels | What is Uncertainty? | The handbook's hardest paragraph: no single true value, an interval instead. | Low: PH 211 Lab 3 asks for the lowest and highest probable values on its own photograph; this shows the method on an invented block | S, **built** (`stills/ruler-*.svg`) |
| H4 | **What the last digit hides.** A digital display beside a number line: the display covers every value that rounds to it. | Still | Sources of Uncertainty, item c | The rule for a digital instrument. | None on a balance display; high on the stopwatch rows PH 211 Lab 3 leaves blank | S |
| H5 | **Adding in quadrature is a right triangle.** Two uncertainties as the legs, the total as the long side, drawn for legs of 1:1, 3:1 and 10:1. | Still, three panels | PH 211 Lab 3's quadrature box, where the formula is taught; the handbook has no passage on it yet | Why one source "dominates" and another is "negligible": at 10:1 the long side is barely longer than the long leg. | Low: that lab asks students to compare their own three sources; the figure uses invented ones | S, **built** (`stills/quad-*.svg`) |
| H6 | **Repeated readings build a spread.** Readings land on a number line one at a time; a half-range bracket and a standard-deviation bracket appear. | Loop | Sources of Uncertainty, item f | Statistical uncertainty as something that exists only after several trials, and the two ways to quote it. | None | S to M |
| H7 | **Do two measurements agree?** Three panels: no overlap; the same values with larger bars; a point against a prediction. | Still | (error bars; no handbook section yet) | The overlap rule, that the verdict changes with the uncertainty, and the stricter rule for deviating from a prediction. | None | S, **built** (`loops/agree-still.svg`) |
| H8 | **How uncertain is a slope?** The line rocks between the steepest and shallowest the error bars allow; the slope's range is read off. | Loop | (slope uncertainty; LINEST is named in seven handouts) | What LINEST's second number means before a student types the function. | None | M |
| H9 | **Push an interval through a formula.** The low and high ends of x go through w = x, x², √x or 1/x²; the interval in w is read off the other axis. | Scrubber | (propagation; named in six handouts) | Why a squared quantity doubles the relative uncertainty; why the low and high sides can differ. | None; see note 2 | M, **built** (`interval/`) |
| H10 | **How wide a range?** A machine follows one of two rules. The student chooses where to measure and how many settings, then decides which rule. | Sim | Predictions, Hypotheses, and Models | Over a narrow range both graphs look straight and R² cannot choose; a wider range and the line's value at zero can. | None: the rule is drawn at random for each machine | L, **built** as a mockup (`range/`) |
| H11 | **Which is which?** One apparatus from no lab, with its independent variable, dependent variable and parameters labelled. | Still | Variables and Parameters | The three definitions on one drawing. | None if the apparatus is not a lab's; four labs ask students to make this list | S |
| H12 | **What a fit does.** A line swings and slides until the misses are smallest; R² counts up as it settles. | Loop | (trendlines; first met in PH 211 Lab 2 and PH 212 Lab 1) | A trendline as a search, and R² as a measure of the misses. | None | M |
| H13 | **The cycle of an experiment.** Hypothesis, prediction, experiment, comparison, and the two ways out. | Still | Predictions, Hypotheses, and Models | The capstones' five-step box as a diagram. | None | S; low payoff, the words already do it |

Note 1. The owner's own post-lab reflection argues that the introduction to
PH 211 Lab 2 should walk through that lab's own case. The figure is one
constant away from that: swap the tiles for the lab's quantities in
`loops/make.mjs`. With the lab's quantities the risk for that lab's
linearization question is his to rule.

Note 2. Building H9 turned up a discrepancy in the handouts, recorded in
the branch report and not changed here: the hint under the propagation
formula says an exponent becomes a multiplying factor on the squared term.
The scrubber's test, and a 20,000-value simulation in it, give a factor of
2 on the relative uncertainty for a square, not the square root of 2.

## B. Ideas by lab

Titles are each handout's own title line. "Serves" lists the handbook ideas
above that the lab would use as they are.

### PH 211

**Lab 1 – Team Building.** No visual proposed. The lab's content is a
discussion and a build with equipment the handout keeps unnamed; a picture
would name it.

**Lab 2 – Fundamentals of Data Analysis.** Serves: H1, H2, H12. Already
proposed on other branches: Cart on a Track (D-0220) and Stretch the Axis
(D-0221).

| ID | Idea | Form | Sits beside | What it carries | Risk | Cost |
|---|---|---|---|---|---|---|
| 211-2a | **Scatter, not line.** The same data drawn as a scatter plot and as a connected line plot, with what the connecting lines claim. | Still | the Plotting hints | Why "do not connect data points" is a rule about meaning. | None | S |
| 211-2b | **Ten groups, one graph.** Each group's fitted constant becomes one point on a class graph. | Loop | Part 4, before `acceleration-vs-angle` | Where the class table comes from, and that a slope can be a data point. | Low | S to M |

**Lab 3 – Uncertainty.** Serves: H3, H4, H5, H6, H7.

| ID | Idea | Form | Sits beside | What it carries | Risk | Cost |
|---|---|---|---|---|---|---|
| 211-3a | **What the stopwatch times.** One roll: the ball leaves the ramp (start) and reaches the pad (stop); the roll down the ramp is greyed as not timed. | Loop | the first paragraph of Part 2 | The bold sentence about when timing starts and ends. | Medium: one height only, no numbers; two heights would be the answer to Part 4 | S |

**Lab 4 – Hypothesis Testing.** Serves: H5, H7, H10 (the Department Head's
advice on wide ranges and on zero height is what H10 lets a student try).

| ID | Idea | Form | Sits beside | What it carries | Risk | Cost |
|---|---|---|---|---|---|---|
| 211-4a | **The hill is the ramp.** Figure 1's cliff, river and town beside the bench, with the same labels on both: h, d, and the drop below the launch point. | Still, two panels | Part 6, `recommendation` | The scale model in one look: which bench length stands for which real one. | Low: the mapping is printed in items A to C | S |
| 211-4b | **Where did it land?** The ball marks the carbon paper; the plumb bob marks zero; d runs from one to the other; repeated landings make a cluster. | Loop | Part 3, `data-table` | How one landing becomes a number, and what the cluster is (source f). | Low | M |

**Lab 5 – Designing an Experiment.** Serves: H8, H11, H12.

| ID | Idea | Form | Sits beside | What it carries | Risk | Cost |
|---|---|---|---|---|---|---|
| 211-5a | **Which part is the roll?** A time cursor ties a cart on a ramp to its position, velocity and acceleration graphs: waiting, rolling, stopping. | Scrubber | Part 0, `get-familiar-with-data` | The link between a motion and three graphs of it, which students first meet here on new software. | Medium: part b asks students to find the rolling part themselves | M to L |

**Lab 6 – Describing an Experiment.** Serves: H6, H7.

| ID | Idea | Form | Sits beside | What it carries | Risk | Cost |
|---|---|---|---|---|---|---|
| 211-6a | **Friction pushes back only as hard as it must.** One slider raises the pull (or the tilt). The friction arrow grows to match it, stops growing at its maximum, and the block goes. | Scrubber | Part 1, the paragraph on the less-than-or-equal sign | The inequality: the hardest sentence in the handout, and the reason both experiments watch for one moment. | Low to medium | M |

**Capstone – Putting it All Together.** No new visual; it reuses whichever
of H1 to H13 the chosen lab uses. Its "Analysis Methods" box is a list of
H7, H8 and H12 in words.

### PH 212

**Lab 1 – Data Analysis.** Serves: H1, H2 (with a square root; Stretch the
Axis compresses), H3, H5, H6, H7 (the two-amplitude question), H12.

| ID | Idea | Form | Sits beside | What it carries | Risk | Cost |
|---|---|---|---|---|---|---|
| 212-1a | **One full swing.** A pendulum with a counter that ticks once for each there-and-back; a half swing shown as the common miscount. | Loop | Part 2, the first sentence | What "period" counts. | Low | S to M |

**Lab 2 – Extending a Model.** Serves: H5, H6, H7 (its third panel is this
handout's paragraph on deviating from an expectation).

| ID | Idea | Form | Sits beside | What it carries | Risk | Cost |
|---|---|---|---|---|---|---|
| 212-2a | **What the photogate times.** The bob crosses the beam; each crossing is numbered; a period is marked across the crossings that bound one full swing. | Loop | Part 3, the photogate hint | What the instrument reports, so a student can say why its own uncertainty is small or large. | Low | S to M |

**Lab 3 – Designing Experiments (2 weeks).** Serves: H5, H8, H9 (the
handout's own minus-and-plus method is what H9 draws), H11.

| ID | Idea | Form | Sits beside | What it carries | Risk | Cost |
|---|---|---|---|---|---|---|
| 212-3a | **One string, two motions.** The flywheel turns, the string unwinds, the mass falls; marks show the drop equal to the radius times the angle turned. | Loop | Week 1 Part 1, under a = αr | The printed relation between the two accelerations as something seen. | Low: the relation is printed | M |
| 212-3b | **What each sensor sees.** The motion detector ranging to the falling mass past its shield; the photogate counting one spoke. | Still, two panels | Week 1 Part 2, the two sensor questions | What each instrument measures before the software calculates anything. | Medium: both questions ask what is measured directly | S |

**Lab 4 – Hypothesis Testing.** Serves: H5, H6, H7, H11.

| ID | Idea | Form | Sits beside | What it carries | Risk | Cost |
|---|---|---|---|---|---|---|
| 212-4a | **Reading a period off the graph.** A position trace with one period bracketed, then several bracketed and divided. | Still | Part 3, `record-observations` | How a period is read from the software's graph, and why several beat one. | Low | S |

**Lab 5 – Sharing & Comparing.** Serves: H7, H8, H9, H11.

| ID | Idea | Form | Sits beside | What it carries | Risk | Cost |
|---|---|---|---|---|---|---|
| 212-5a | **Is it a standing wave yet?** One dial moves the frequency through a resonance, with no numbers on it: the nodes sharpen, the antinodes grow, the driven end quiets. | Scrubber | "Tips when searching for standing waves" | What to look for at the bench; three lines of tips as one picture. | Low | M |
| 212-5b | **Modes of a string.** n = 1 to 4, nodes and antinodes labelled, the wavelength bracketed. | Loop | Part 1, the standing-wave hint | λ = 2L/n as shapes. | Medium: question `perform-experiment` asks for a sketch of each mode found | M |
| 212-5c | **Do the groups agree?** Six groups' values with their bars on one line, and the band they share or do not. | Still | Part 5, `groups-agree` | H7 with more than two values. | None with invented values | S |

**Capstone – Design an Experiment.** Serves: H7, H8, H9, H12.

| ID | Idea | Form | Sits beside | What it carries | Risk | Cost |
|---|---|---|---|---|---|---|
| 212-Ca | **What a custom fit does.** A curve with three parameters settles onto the practice data's form, y = A x + B x² + C sin x. | Loop | "Creating a custom curve fit" | What the software is doing when it "finds the best values". | Low | S to M |

### PH 213

**Lab 1 – Data Analysis.** Serves: H2, H6, H7, H12. Already on the site:
the Modified Electric Force sim. One note for D-0221: Stretch the Axis
offers powers from 0.2 to 4, and this lab's model puts an unknown exponent
on distance; whether that range is enough is worth checking against the
lab before the tool is offered for it.

**Lab 2 – Hypothesis Testing.** Serves: H5, H7, H8.

| ID | Idea | Form | Sits beside | What it carries | Risk | Cost |
|---|---|---|---|---|---|---|
| 213-2a | **The three regions of the tube.** Electrons speed up, are pushed sideways while between the plates, then coast to the screen. | Loop | "Understanding the CRT" | A three-item paragraph about something inside a sealed tube. | Low: one fixed beam, the handout's own model | M, **built** (`loops/crt.svg`) |
| 213-2b | **A new zero each time.** The undeflected spot, the deflected spot, and the measurement between them; then the zero moved. | Still, three panels | Part 2, `measurement-plan` | What Δy is measured from. | Medium: the question asks how the zero will be found | S |

**Lab 3 – Data Collection.** Serves: H5, H9.

| ID | Idea | Form | Sits beside | What it carries | Risk | Cost |
|---|---|---|---|---|---|---|
| 213-3a | **Swing the probe.** The red probe stays put; the holder carries the black probe round it at a fixed spacing; a bar shows the meter reading changing. No field is drawn. | Loop | Part 1, `probe-sweep` | The procedure, which is hard to follow from a sentence. | Medium: procedure only, but it sits on the question | M |
| 213-3b | **Length, weight or colour.** The same three field values drawn three ways. | Still | Part 2, "Representing field strength" | The representation choice the handout leaves to the student. | None | S |

**Lab 4 – Model Building.** Serves: H8, H9, H12.

| ID | Idea | Form | Sits beside | What it carries | Risk | Cost |
|---|---|---|---|---|---|---|
| 213-4a | **Two points always make a line.** A line passes through any two points; a third can refuse it. | Loop | Part 2, the hint on the minimum number of points | Why a test needs the chance to fail. | None | S |
| 213-4b | **In a row, side by side, stacked.** The three arrangements of two sheets, drawn. | Still | Part 5, the list of configurations | Which arrangement the words mean. | Low: the arrangements are printed; nothing about the result | S |

**Lab 5 – Analysis and Testing.** Serves: H7, H8, H12.

| ID | Idea | Form | Sits beside | What it carries | Risk | Cost |
|---|---|---|---|---|---|---|
| 213-5a | **Push and flow.** A water loop beside a circuit: pressure and voltage, flow and current, a narrow pipe and a resistor. | Loop | "Circuits Background", the analogy table | The table's three rows moving. | Low; the caption should say where the analogy stops | M |

**PH 213 Capstone Project.** No new visual; H13 and whichever of H1 to H12
the chosen experiment uses.

### PH 21X

**General Physics Problem-Solving Strategy.**

| ID | Idea | Form | Sits beside | What it carries | Risk | Cost |
|---|---|---|---|---|---|---|
| 21X-Pa | **A sketch is not a diagram.** The page's own example, the car on the hill: a sketch of the scene beside its free-body diagram with a coordinate system. | Still, two panels | step 1, "the sketch and diagram are different!" | The distinction the parenthesis insists on and never shows. | None | S |

**Lab Handbook.** H1 to H13 attach here.

## C. Not proposed, and why

Each of these would be the lab's result on a screen. A student could read
the answer off it, or take data from it in place of the bench.

- PH 211 Lab 3: any simulation of the ball leaving the ramp.
- PH 211 Lab 2: a picture that matches the trendline's terms to the model's
  (it is question `find-constant-a` done for the student).
- PH 212 Lab 2: a pendulum whose amplitude can be set.
- PH 212 Lab 3: a picture weighing the terms of the model equation against
  each other.
- PH 212 Lab 4: a spring and cart on a ramp whose angle can be set.
- PH 212 Capstone: sliders for the five factors of the damped-oscillation
  equation (the handout asks students to interpret each factor first), and
  a plot of the two drag models' curves.
- PH 213 Lab 2: a tube with working voltage controls.
- PH 213 Lab 3: the potential drawn as a landscape with field arrows. It is
  the strongest picture on this list and could follow the lab.
- PH 213 Lab 4: a resistance that responds to length and width.
- PH 213 Lab 5: a bulb with a voltage control; and where the two probes
  connect (it is question `circuit-diagram`).

Medium-risk ideas the owner may prefer to drop for the same reason, listed
above so he can rule each: 211-3a, 211-5a, 212-3b, 212-5b, 213-2b, 213-3a.

## D. Count

37 ideas: 13 for the handbook and 24 by lab. By form: 16 stills, 16 loops,
4 scrubbers and 1 sim. Eight are built as mockups in this folder (H1, H2, H3, H5, H7, H9,
H10 and 213-2a). The two tools proposed on other branches and the sim
already on the site are not counted.

## E. Corrections after the critique (2026-12-20)

`critique.md` read sections A to D as they stand above (commit 3af8b5d).
These statements in them are wrong. Where this section differs from the
rows above, this section wins. The verdict on each idea is in
`critique.md`, not here.

- **Section A's premise.** A figure placed in the handbook reaches the five
  PH 211 handouts that link to it. The PH 212 and PH 213 handouts carry
  their own copies of the handbook's sections. The counts 17 and 13 are
  case-sensitive; ignoring case they are 18 and 16.
- **H1** is not "the six-item list". The mockup draws five items and marks
  four. One of its "four things missing" is a thing added.
- **H2.** Each point does not move "by its own amount": the moves are
  symmetric. The spacing between points changes. The mockup now says so.
- **H3, H5, H7.** Each sits on a question in PH 211 Lab 3 that asks for
  what the figure shows. Their risk there is Medium. H5's home is the
  question `three-estimates`, which is not a box. H7's "stricter rule" is
  not what the handouts say.
- **H4.** The row itself says High for PH 211 Lab 3, which by section C's
  own rule should have kept it off the list.
- **H8** does not explain LINEST's second number: LINEST takes no error
  bars, and no handout teaches steepest and shallowest lines. The PH 211
  capstone's Analysis Methods box has no slope uncertainty.
- **H10's risk is not None.** Its two rules are PH 211 Lab 4's two
  hypotheses. At its opening range the line's value at zero decides, not
  R².
- **H11.** At least eight labs ask for the variables list, not four.
- **H13.** The five-step box is in two capstones, not three.
- **211-2b.** The handout says ten data sets, not ten groups.
- **212-3a** names the wrong radius; **213-5a** draws a narrow pipe where
  the handout's table says viscosity.
- **Naming a lab beside a sim.** "Already on the site: the Modified Electric
  Force sim" under PH 213 Lab 1, and the two proposed sims under PH 211
  Lab 2, say which lab a sim serves. Ledger 52 keeps that off the site;
  strike those lines before any of this text is published.
- **The risk scale.** "Low to medium" is not a level, and section C's
  medium-risk list omits rows that the critique rates Medium.
- **The cost scale** prices the figure only. It leaves out the build path
  for an inline animated SVG, the Word and PDF copies, the HTML download's
  ban on script, and the ruled change each handout needs.
