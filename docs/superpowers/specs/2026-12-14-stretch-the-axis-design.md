# Stretch the Axis tool: design

Status: draft for the owner's review, 2026-12-14. Written by Claude in an
unattended session. Ledger: D-0221 (proposed). The ledger entry wins over
this file. Revised after a critique from a fresh context and again after
the plan was executed in a scratch tree (section 12).

## 1. Purpose

A standalone page, `sims/stretch-the-axis/`, that teaches the first lesson
of linearization: a graph that curves is straightened by stretching or
compressing its horizontal axis, and that stretch is raising x to a power.
The student pastes two columns of data, moves one control, and watches the
points come into line.

It is a tool for an idea, not a fitting program. It reports no slope, no
intercept and no R^2; a lab's fitting stays in Excel.

It ships alone. No handout changes in this PR (D-0168, D-0195), and
nothing on the site says which lab it serves (LEDGER 52).

## 2. What the owner ruled

In chat, 2026-12-14. His words are recorded in the instructor repo and are
not copied here (that repo's rule on copying into this one).

- Proposed by the owner: the lesson, as a rule of thumb. If the graph
  curves up, stretch the horizontal axis; if it curves down, compress it
  (or stretch the vertical), until the data lies along a straight line.
- His worry about it: students may take stretching for zooming in or out
  rather than raising x to a power.
- Ruled: a standalone tool, over teaching the rule in Excel with an
  exponent cell.
- Design latitude for this session. He described the tool he pictured as
  quick and simple, with stretch and compression of the axes.

Everything below is Claude's design, every line open to veto.

## 3. Claude's calls

1. **One control: the power p on x,** 0.2 to 4 in tenths, starting at 1.
   The graph plots y against x^p. Either side of the slider, two buttons
   name the directions: "Compress (lower)" on the left and "Stretch
   (raise)" on the right. At an end of the slider, when the points still
   curve that way, the page says no power on the slider makes them
   straight, and does not send the student against the stop.
2. **The x scale is a ruler whose ticks move unevenly.** The horizontal
   axis keeps the numbers of the original x. As p changes, each tick moves
   to x^p: the far ticks spread more than the near ones. The numbers
   themselves sit just below, on an even ruler that never moves, and a
   line joins each number to its tick on the graph's axis. At power 1 the
   lines stand straight up; a power slants the middle ones and leaves the
   two ends alone, which no zoom does. This is the one picture that
   separates a power from a zoom. The even ruler carries the same numbers
   of x, never x^p (section 11's first row is a different thing), and
   since the numbers are evenly spaced they never crowd. The last number is
   always the largest x itself, so the end that no power moves is
   labelled; a round number within 7% of it is left out. Both axes start
   at zero, so the picture and the sentence below always agree.
3. **The same thing in words and numbers,** for every reader:
   - a sentence: "With power 2, the upper half of the x scale takes 3
     times the room of the lower half. A zoom would keep them equal." The
     ratio is 2^p - 1; at power 1 the sentence says the halves are equal,
     as on any ordinary axis;
   - a line listing where each tick sits, as a percent of the axis width;
   - the data table, with a calculated column x^p beside x and y;
   - the Excel formula that makes that column (`=A2^2`).
4. **The page says which way to go, from the data** (section 5): the
   points curve up, so stretch; curve down, so compress; wind around the
   line in an S, so no power will do; or lie along a straight line.
5. **Data comes in by paste:** a table copied from Excel or from a sim's
   Copy button. Two menus choose x and y; they start on the last two
   columns, which for the Cart on a Track table are Time and Position. A
   paste that holds more than one cart run is refused with a reason
   (section 7). An example (the volume of a cube against its edge) loads
   on request; it is no lab's answer.
6. **Powers only, on x only.** No y power, no negative powers, no menu of
   functions. Section 6 says what the tool does when the model's function
   is not a power.
7. **Rising data only.** Points that fall from left to right need a
   negative power; the page says its rule does not apply to them.
8. **At least five points.** Telling a bow from an S-shape takes five.

## 4. Goals, non-goals, done

- **G1.** One self-contained page at `sims/stretch-the-axis/index.html`,
  working from disk, offline (`docs/agent-reference.md`, "Sims").
- **G2.** A student who pastes position against time from the cart sim
  and follows the page's directions arrives at powers around 2, and the
  page never sends them the wrong way. Measured in section 5: p = 2 is in
  the stretch of powers the page does not call curved in 84 to 99% of
  simulated runs; that stretch is 1 to 4 slider steps wide; in 6,000
  seeded runs the page never called for a move away from 2 at any power
  0.3 or more from it.
- **G3.** A reader who cannot see the graph gets the lesson from text
  (section 8). Not verified with a screen reader in this session.
- **G4.** `sims/stretch-the-axis/test.mjs`, no dependencies, run by CI's
  "Sim tests" step, asserting the numbers of sections 5 and 6.

Non-goals: fitting (slope, intercept, R^2, equation); a y power; negative
powers and falling data; functions other than a power; logarithmic axes;
error bars; saving or export; several data sets at once; decimal commas;
any handout change.

Done: CI's `verify` green on the draft PR; cleared by a reviewer who wrote
none of the diff; the owner has tried it on a cart table.

## 5. Reading the shape

With u = (x / largest x)^p, which is x^p on a scale where the largest x
is 1 (the shape is the same and no power of a very large or small x
overflows), and z running from -1 to 1 across the range of u, three
least-squares fits of y against z: a line, a parabola, a cubic. "Height"
is the spread of y (largest minus smallest). Four numbers, each a fraction
of the height:

- **bow**: the parabola's z^2 coefficient. The middle of the parabola sits
  that far below the straight line joining its ends. Positive: the points
  curve up.
- **wave**: the size of the cubic's z^3 coefficient times 0.385, the
  largest swing of z^3 - z. It is how far an S-shape carries the points to
  either side of the line.
- **off**: the furthest point from the best straight line.
- each coefficient's standard error, from its own fit. A bow or wave is
  **clear** when it exceeds its standard error times the 95% point of
  Student's t for the fit's spare points (12.71 for one, 4.30 for two,
  falling to 2).

The status, first match wins:

1. fewer than five usable points, or no spread in x or y: says what is
   needed;
2. the line's slope is not positive: the rule does not apply (falling);
3. bow over 4%, or over 1% and clear: **curves up** (stretch: raise the
   power) or **curves down** (compress: lower it);
4. wave over 5%, or over 3% and clear: **S-shaped**: "At this power the
   points wind around the line in an S. If they do at every power that
   takes out the bow, no power on x makes them straight." The page reads
   one power at a time, so it does not claim more; on a steep, noisy cart
   run it can show the S at one power and "straight" at the next (in up
   to 4% of the reviewer's 1000 simulated 80 degree, 0.1 s runs);
5. off at most 2%: **straight**;
6. otherwise **scattered**: "No steady curve shows through the scatter of
   the points", with how far off the line they sit.

Every status with a fit gives the bow and the off as percents, so the bow
can be driven toward zero and two candidates compared.

Computed, and asserted by the test:

| Data | p | Bow | Status |
|---|---|---|---|
| y = x^2 exactly, x = 0 to 1.2 by 0.1 | 1 | 25.00% | curves up |
| | 1.9 | 1.85% | curves up |
| | 2 | 0.00% | straight |
| | 2.1 | -1.75% | curves down |
| | 3 | -14.14% | curves down |
| The example, y = x^3, x = 1 to 6 | 2.9 | 1.17% | curves up |
| | 3 | 0.00% | straight |
| | 3.1 | -1.14% | curves down |

On clean data one slider step either side of the right power is called
curved. On cart data (the Cart on a Track sim's rule: 120 cm track, 5 ms
timing jitter, position against time). The third column is the test's own
seeded run of 1000 per setting, which asserts the floor beside it and that
no run is sent the wrong way; the last column is from the 2000-run sizing
script used to choose the thresholds:

| Run | Points | p = 2 not called curved (floor asserted) | Powers not called curved (mean) |
|---|---|---|---|
| 5 degrees, 0.2 s | 9 | 99.0% (94%) | 1.1 |
| 10 degrees, 0.1 s | 12 | 96.3% (90%) | 1.2 |
| 20 degrees, 0.1 s | 9 | 90.5% (84%) | 1.8 |
| 40 degrees, 0.1 s | 7 | 87.4% (82%) | 2.8 |
| 80 degrees, 0.05 s | 10 | 85.7% (80%) | 2.7 |
| 80 degrees, 0.1 s | 5 | 84.5% (80%) | 3.7 |

A steep, fast run is noisy enough that 1.9, 2 and 2.1 cannot be told
apart; the page says "straight" or "scattered" for each and shows the bow,
and the smallest bow is the best power the data can name. That is a true
statement about the data. The thresholds were chosen on these runs: with
a 1% threshold and a flat factor of 2, p = 2 was called curved in up to
30% of four-point runs and "S-shaped" in up to 10% of steep ones.

## 6. When the function is not a power

The rule gives a direction, not a function. The case in hand: acceleration
against ramp angle follows the sine of the angle. For exact
a = 9.81 sin(angle), taking the best power as the one with the smallest
bow:

| Angles (degrees) | Best p | Bow | Wave | Off | Status there |
|---|---|---|---|---|---|
| 5, 10, 15, 20, 25, 30, 40, 50, 65, 80 | 0.6 | -1.6% | 4.5% | 4.3% | S-shaped |
| 5, 20, 40, 60, 80 | 0.5 | 1.3% | 5.1% | 4.2% | S-shaped |
| 10, 15, 20, 25, 30 | 0.9 | -0.3% | 0.2% | 0.2% | straight |

Over a wide range of angles no power straightens sine data, and the page
says so: at the powers where the bow is gone, it reports the S. Over a
narrow range a power near 1 fits as well as anything can; nothing in such
data says the function is a sine. Only the model does. The same three
sets against a calculated sin(angle) column, at power 1, read "straight"
with off 0.0%.

What the tool does about it, and why:

- **It stays a tool for powers.** A sin(x) control would make the page a
  menu of functions, and the function would look like something the tool
  offers. The lesson is the reverse: the function comes from the model.
- **It names the S-shape** when it can see one, as above.
- **It says, always visible:** "A power that straightens the points
  describes them. It does not prove a law. If a model names another
  function of x, such as the sine of an angle, calculate that column in
  Excel (its SIN needs radians), paste it here as x, and check it at
  power 1."
- **It reports off** beside the bow, so a student who tries both sees
  the difference in one number.

The cost of the menu not taken: one more control and a wrong idea about
where functions come from. The cost of this: a lab's second linearization
is done in Excel and only checked here. With noisy data from five angles
the S may not stand clear of the scatter; then the page says "scattered"
and gives the off, and the model sentence carries the point.

## 7. Data in

- Lines are split on tabs if any line has a tab; else on commas if any
  line has a comma; else on runs of spaces. Blank lines are dropped.
- The first line is a header when any of its cells is not a number;
  otherwise columns are named "Column 1", "Column 2". Header text is
  shown as pasted, units and all.
- Under spaces, a header line with more cells than any data row was split
  inside its names ("Time (s)"); it is set aside and the columns are
  numbered.
- A column that is empty in every row (Excel's trailing tab) is dropped.
- A number is plain or scientific notation with a decimal point. A
  decimal comma is not a number: under tabs the row is skipped and
  counted; under commas it cannot be detected, and the page's help says
  to use decimal points.
- A row is used when its x and y cells are numbers and x is not negative
  (zero is fine). Other rows are skipped and counted on the page.
- At most 500 rows are read; any beyond are counted on the page.
- If a column other than x and y has "angle" in its header and holds more
  than one value (blank cells passed over; "5" and "5.0" one value), the
  paste holds several cart runs: the page says so, asks
  for one run at a time, and draws nothing.

## 8. Accessibility

No ruling in `DECISIONS.md` binds a sim's accessibility (read in full).
The Electric Force sim is the precedent. WCAG 2.2 effect of each call:

- **Text for the picture (1.1.1).** The graph is hidden from assistive
  technology. What it shows is also text: the status, the halves
  sentence, the tick-position line, the formula, the table.
- **The control (2.1.1, 4.1.2).** A native range input; its spoken value
  is text ("power 2: x squared", "power 0.5: the square root of x",
  "power 1.3"), not a bare number. The two buttons step it by a tenth.
- **Status (4.1.3).** The status is a polite live region, updated half a
  second after the control stops moving. The halves sentence, tick line
  and formula update at once and are not live: they are read on demand.
- **Colour (1.4.1, 1.4.3, 1.4.11).** Points, line, ticks and text are
  black on white; nothing is told by colour.
- **No motion.** The picture changes only as the control moves.
- **Targets:** 44 px, above the 24 px of 2.5.8. **Reflow (1.4.10):** one
  column at 320 px. The graph is a diagram that needs its width: below
  about 34 rem it keeps that width, so its numbers stay near 12 px, and
  scrolls inside its own focusable region, as the table does. Checked at
  320 px: nothing else scrolls sideways.
- **Untrusted text.** A pasted header is written to the page as text,
  never as markup (checked with a header holding an image tag).

## 9. The page

Title "Stretch the Axis", in the Electric Force sim's visual language
(palette, embedded Open Sans per D-0026, orange top rule, footer line,
About with the license placeholder of D-0073, no "Created by" line).

1. **Graph and power** (left). The status in bold, with the bow and the
   furthest point under it (which way it bows in words); the graph:
   points, the best straight line, dashed, a y scale at the left, the x
   ruler of call 2 beneath, titled with the x column's header and the
   power; the slider between its two buttons, the power in words, and one
   sentence on how to read the ruler.
2. **Data** (right). A text area, "Use this data", "Load the example",
   the two column menus, and a line counting rows used, skipped and cut.
3. **Table** (right). x, x^p, y, headed from the pasted header.
4. **What the power does** (below the graph). The halves sentence, the
   tick line, the formula (at power 1: no calculated column is needed),
   the fixed sentence of section 6, and one sentence that stretching the
   vertical axis does the same job from the other side.

Layout: at 1280 x 720 with the site's 34 px bar (686 px for the page),
the status, the graph and the power control show without scrolling
(measured: the power row ends at 584 px); "What the power does" is below
the fold. The table scrolls inside its panel. Nothing is stored or sent.

## 10. Open for the owner

- **O1. One axis.** His rule names the vertical too. The page says so in
  a sentence and offers only x. A y power is a second slider.
- **O2. The slider's range and step:** one half and whole powers are on
  it; one third is not.
- **O3. The words** "bow", "stretch", "compress" and "S-shaped".
- **O4. Where a lab uses it.** Drafted in the instructor repo's proposal.

## 11. Declined

| Considered | Why not |
|---|---|
| A second x scale showing x^p with even ticks | Its end number grows as the slider moves, which is what a zoom looks like (critique) |
| "The graph fills its frame, so a zoom changes nothing" as a device | True only of one meaning of zoom; dropped for the ruler |
| A y power as well | Two controls for one idea |
| Negative powers, falling data | "Stretch" stops meaning anything when the points' order flips |
| A menu of functions (sin, log, exp) | Section 6 |
| Slope, intercept, R^2 or the fitted equation | The fitting is Excel's; a curved line scoring an R^2 near 0.93 is the trouble this tool answers |
| A "find the best power" button | Moving the control is the lesson |
| Free zoom and pan | The misunderstanding the page exists to prevent |
| File upload | Paste covers Excel and the sims |
| Typing the power | Tenths reach every power the labs use |
| A flat "twice the standard error" test | Section 5: wrong too often with few points |
| Picking one run out of a several-run paste | A third menu; one run at a time is one sentence |
| A "Back to 1" button | The slider shows where 1 is |
| Starting with the example loaded | The page is for the student's data |

## 12. Critique record

2026-12-14, a fresh-context critic (Opus) on the first draft. Eleven
findings, all taken:

- The page would have called sine data "straight, within the scatter" at
  its best power, on data with no scatter: now the S-shape status, the
  off bound on "straight", and "scattered" worded as what it is.
- Two cart runs pasted together read "straight" at every power from 0.5
  to 4: now refused (section 7).
- A table row for three points, which the page could never show, and
  "best p" undefined: fixed in section 6.
- The halves ratio 2^p - 1 assumed an axis from zero that the draft did
  not pin: pinned (call 2).
- "Reaches p = 2 by following the page" was not assured on noisy runs:
  G2 restated with measured rates; thresholds retuned.
- The even x^p scale read as a zoom: dropped, and the ruler made primary.
- Accessibility: the target-size criterion misnumbered; reflow unstated
  at 320 px; live-region timing unstated; no text for tick positions:
  section 8 and call 3.
- Parser rules left to the build: section 7.
- The owner's words quoted from the private repo: removed (found by the
  companion spec's critic).
- Buttons with no job: "Back to 1" dropped; the two step buttons kept
  for their labels.

### Executing critique of the plan (2026-12-14)

A second reviewer (Opus, fresh context) built the plan as written in a
scratch tree (110 assertions passed there) and compared the result with
this spec. Twelve defects; what was done with each:

- The status would not have fit 1280 x 720: it now sits above the graph,
  the graph's height is capped, and the power row is one line.
- "Could a first-year still take it for a zoom? Yes": the ticks' motion
  had to be inferred from a before and an after. Taken: the even ruler
  and joining lines of call 2.
- Tick numbers collided for long labels and rendered near 6 px on a
  phone: the numbers now sit on the even ruler, and the graph keeps a
  minimum width.
- x^5 and exponentials read "raise the power" at the top of the slider:
  the end-of-slider status.
- x near 1e80 overflowed and read "falling": the shape is now read on
  x over its largest value.
- "5" and "5.0", or a blank cell, counted as two runs; "Ramp angle" was
  missed; a space-separated header with units gave four columns: section 7.
- Pasted header text could have run as markup: written as text.
- An all-zero x column gave no drawing rule; negative y had no ticks:
  both handled in the drawing.
- When the status is written after a paste was unstated: at once, and a
  pending half-second timer is cancelled.
- The plan's simulated-run details were unstated and its floors looser
  than section 5: the test states the cart sim's rule, runs all six rows
  and asserts the floors in the table.
- One sine assertion tested nothing (y exactly proportional to x): cut.
- Unused style rules copied from the precedent: cut.
- The bow's sign was not shown: "curving up" or "curving down" in words.

Not taken: the two status regions (rows used; the shape) still speak one
after the other on a paste. Each says a different thing and both are
polite.

### Clearing review (2026-12-14)

A reviewer that wrote none of the diff (Opus, read-only, at 00f4073)
found nothing blocking. Taken:

- A paste with no header and a trailing tab lost its first row to the
  header test: an empty cell no longer counts as a name.
- The S-shape sentence claimed "no power" from a reading at one power:
  reworded as in section 5.
- With every y negative the left scale dropped its top tick.
- The sentence said a power leaves the ends where they are, but the last
  number drawn was a round one short of the end: the ruler now ends on
  the largest x.
- "Scattered", the 2% bound on "straight", the sine-column check and the
  no-columns case had no assertion that could fail: added (143 in all).
- Section 4 said 85% where the table says 84.5%.

Left for the owner: the power in words is a live region, so a slider user
hears each step twice; a header with "angle" anywhere in it (even
"Triangle") counts as the cart sim's angle column; quoted CSV is read as
text; the page script's drawing has no automated test.
