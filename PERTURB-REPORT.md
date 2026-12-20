# PERTURB-REPORT: visual aids for the labs

Branch `showcase/2026-12-20-sim-ideas`, cut from `origin/main` at 9569c6e;
the work is commit be7a090.
Written by Claude, 2026-12-20. A showcase to mine, never to merge whole.
**Read section 9 first: main moved under this branch, and parts of what
follows, and of `critique.md`, describe handouts that main has replaced.**

## 1. Goal

Give the owner a visual aid idea for every lab, each in the lowest form
that carries its meaning, with enough built to rule on which are worth
building.

## 2. Tour, in reading order

Everything is under `docs/design/2026-12-20-visual-aids/`.

1. **`catalog.md`**: 37 ideas, 13 for the Lab Handbook and 24 by lab, as
   tables: form, the passage it would sit beside, what it carries, answer
   risk, rough cost. Section C lists what is not proposed because it would
   put a lab's result on a screen. This is the thing to rule on.
2. **`index.html`**: a four-link page for opening the mockups on a phone.
3. **`loops/loops.html`**: the owner's ruled format in use. Three figures
   drawn by `loops/make.mjs`: a linearization loop (H2), a cathode ray tube
   loop (213-2a) and an agreement strip (H7). The page has no script. The
   still shows until the reader ticks "Play the animation", so nothing
   starts by itself, and the still is what prints.
4. **`stills/stills.html`**: three more figures as stills (H5 quadrature,
   H3 a reading as an interval, H1 a complete plot), eight panels drawn by
   `stills/make.mjs`. One SVG per panel in a row that wraps. This layout
   exists because of a finding at stop 3: at 375 px the wide three-panel
   strips shrink to under half size.
5. **`interval/index.html`**: a scrubber (H9). One slider moves x, four
   radio buttons change the formula, and the interval in x is carried
   through the curve to an interval in w.
6. **`range/index.html`**: a simulation (H10). The student chooses where to
   measure, reads two graphs, and decides which of two rules a machine
   follows. Its test is the evidence that the lesson is real: over 80 to
   100 the higher R² picks the right rule about half the time, and over 5
   to 100 it does in more than 97% of 2,000 seeded machines.
7. **`*/test.mjs`**: 225 checks across four files. They pin the physics
   (the tube's path is continuous across its regions; doubling the
   deflecting push doubles the deflection), the statistics, the words on
   screen, and the static floor (no network, the sims' policy, labels).
8. **`README.md`**: what each feature is for, and what a mined copy still
   needs.
9. **`CRITIQUE-BRIEF.md`**: the owner asked, late in the session, for a
   swarm of Sonnet and Opus subagents to critique every proposal before he
   rules. `/perturb` refuses subagents, so this is the brief for the fresh
   session that runs it: one agent first critiques the brief itself (the
   owner's addition), then six lenses and four mockup reviewers attack, one
   agent defends and takes rebuttals, one checks, one writes `critique.md`.

### Checked, and not checked

Checked in the browser pane at desktop and at the 375 px preset: the
gallery, the loops page, the stills page, the interval page, and the range
page before Measure. The two loops were watched running as files.

Not checked, because the guard refuses clicks, scrolling and the console:
the Play tick boxes, the slider and radio buttons, and the range page's
Measure, Check and New machine buttons. The range page's graphs were seen
only through a scratch page that called its drawing function. No screen
reader pass, and no Word or PDF copy of any figure was made. To try them:
tick Play under each loop; drag the slider and change the formula; on the
range page press Measure, choose an answer, press Check.

### Noticed, not changed

- **The exponent hint in the propagation box.** Six handouts (PH 212 Lab 5
  and Capstone; PH 213 Labs 3, 4, 5 and Capstone) say that for x² the term
  under the square root is 2(Δx/x)², "which is why exponents become
  multiplication factors". That gives a relative uncertainty of √2 · Δx/x.
  The power rule gives 2 · Δx/x, because the two factors of x are the same
  measurement and not independent (Taylor, *An Introduction to Error
  Analysis*, chapter 3; I have not checked the section number). The
  interval scrubber's test finds a ratio of 1.98 at x = 4 ± 0.4, and a
  simulation of 20,000 values finds 2 within 3%.
- **A stopwatch picture's alt text.** In PH 211 Lab 3 the picture
  `stopwatch-display-0-16.png` shows 01.6 and the row beside it says the
  time lies between 1.55 and 1.65 s, but its alt text reads "The numbers
  0.16 in a stopwatch display".
- **Stretch the Axis (D-0221, proposed) offers powers from 0.2 to 4.**
  PH 213 Lab 1's model puts an unknown exponent on distance. I did not
  read the answer key, so I do not know whether that range covers it.

## 3. Verify, at the head

The repo names its verify command in CLAUDE.md; this is the CI `verify`
job run by hand in order, with the four mockup tests added (CI does not run
those).

**Run 1**, before the first commit, on 9569c6e plus the uncommitted mockup
folder. It started before `stills/`, `CRITIQUE-BRIEF.md` and this report
existed; `stills/` was there for the unit tests, the other two arrived
during them. All three are under `docs/` or at the root, outside the build.
The four mockup tests were rerun after the last edit: 60, 71, 43 and 51
passed, 0 failed.

    == head: 9569c6e 1 uncommitted path(s)
    == check_em_dash
    exit 0
    == check_unchanged (21 files)
    exit 0
    == check_numbers
    exit 0
    == sims/modified-electric-force/test-law.mjs
    147 passed, 0 failed, 1 skipped
    == docs/design/2026-12-20-visual-aids/interval/test.mjs (not in CI)
    43 passed, 0 failed
    == docs/design/2026-12-20-visual-aids/loops/test.mjs (not in CI)
    60 passed, 0 failed
    == docs/design/2026-12-20-visual-aids/range/test.mjs (not in CI)
    51 passed, 0 failed
    == quarto_build
    [29/29] labs\ph21x-problem-solving-strategy\modern\index.qmd
    Output created: build\quarto-site\index.html
    exit 0
    == unittest
    Ran 479 tests in 2036.125s
    OK
    exit 0

**Run 2**, started at the pushed head be7a090. While it ran, the critique
session committed 2107182 (`critique.md` and five lines of the brief, both
under `docs/design`), so it finished on that head.

    == head: be7a090, started 14:04
    == check_em_dash
    exit 0
    == check_unchanged (21 files)      [21 lines of ok or skip]
    exit 0
    == check_numbers                   [21 lines of ok or skip]
    exit 0
    == sims/modified-electric-force/test-law.mjs
    147 passed, 0 failed, 1 skipped
    == docs/design/2026-12-20-visual-aids/interval/test.mjs (not in CI)
    43 passed, 0 failed
    == docs/design/2026-12-20-visual-aids/loops/test.mjs (not in CI)
    60 passed, 0 failed
    == docs/design/2026-12-20-visual-aids/range/test.mjs (not in CI)
    51 passed, 0 failed
    == docs/design/2026-12-20-visual-aids/stills/test.mjs (not in CI)
    71 passed, 0 failed
    == quarto_build
    [29/29] labs\ph21x-problem-solving-strategy\modern\index.qmd
    Output created: build\quarto-site\index.html
    exit 0
    == unittest
    Ran 479 tests in 1870.604s
    OK
    exit 0
    == finished 14:45, head 2107182

**After run 2**, the commit that carries this text changed three mockup
files and their tests (section 8). The four mockup tests at that commit:
62, 72, 43 and 51 passed, 0 failed. The repo's own sequence was not run a
third time; nothing it reads was touched.

## 4. Rulings

Ruled by the owner this session: a Word or PDF copy of an animation may
carry a still "or a link back to the HTML page"; the format is an animated
SVG drawn by a script ("ah, yes"); go, with this branch name. The owner's
idea, before the go: embedded animations in place of images, since "maybe a
full simulation isnt needed for each lab".

1. Ruling (Claude): base the branch on origin/main, not the main
   checkout's `problem-solving-strategy`; why: that branch holds an
   unpushed commit that is not mine; cost if wrong: a rebase.
2. Ruling (Claude): worktree at
   `~/src/.worktrees/OSU-physics-lab-library/showcase-2026-12-20-sim-ideas`;
   why: the repo's worktree rule; cost if wrong: a move.
3. Ruling (Claude): everything lives under `docs/design/`, nothing in
   `sims/` or `curriculum/`; why: a handout changes only by a ruled passage
   (D-0168) and nothing on the site may say which lab a sim serves (ledger
   52); cost if wrong: CI does not run these tests, and a miner moves files.
4. Ruling (Claude): do not re-propose Cart on a Track (D-0220) or Stretch
   the Axis (D-0221); why: both are already proposed on their own branches;
   cost if wrong: none.
5. Ruling (Claude): a ladder of forms (still, loop, scrubber, sim) and the
   lowest rung that carries the meaning; why: the owner's fold-in; the test
   between a loop and a sim is whether the student watches or predicts;
   cost if wrong: an idea is built one rung too low and rebuilt.
6. Ruling (Claude): every idea carries an answer-risk flag, no idea
   simulates a lab's own experiment, and the catalog states no lab's
   answer; why: the repo will be public and a sim of the experiment would
   replace the measurement; cost if wrong: some strong pictures (PH 213
   Lab 3's potential landscape) are held back until the owner says.
7. Ruling (Claude): the handbook ideas come first in the catalog; why: 18
   of the 19 lab handouts link to the handbook or carry one of its section
   titles (grep at 9569c6e); cost if wrong: reading order only.
8. Ruling (Claude): the generators are Node with no dependencies; why: the
   sim tests already need Node, and the figures can be tested with the same
   runner; cost if wrong: the Python build needs a port or a node step.
9. Ruling (Claude): the Play control is a tick box and CSS, with the still
   as the default; why: nothing auto-starts, so WCAG 2.2.2 holds with no
   script, and the same still serves print, Word and PDF; cost if wrong: a
   reader who never ticks the box never sees the motion.
10. Ruling (Claude): invented data (square tiles, mass against side
    squared) for the linearization loop, not PH 211 Lab 2's own
    quantities; why: answer risk; cost if wrong: one constant block in
    `loops/make.mjs` to swap. The owner's post-lab reflection argues for
    the lab's own case, so this one is likely to be re-ruled.
11. Ruling (Claude): the mockups name Open Sans and fall back to the
    system font; why: embedding the font is D-0026's job at mining; cost if
    wrong: text widths shift slightly when the font is embedded.
12. Ruling (Claude): the tube loop is one fixed beam, not to scale, with
    no controls, and its arrows show the push on an electron; why: it shows
    only what the handout states and cannot yield data; cost if wrong: the
    owner wants field arrows and the labels change.
13. Ruling (Claude): no GIF or video was made for comparison; why: the
    owner ruled the format; cost if wrong: none.
14. Ruling (Claude): interval scrubber: Δx fixed at 0.4, x from 2 to 10,
    four formulas (x, x², √x, 1/x²), result reported as the middle of the
    two ends plus or minus half their difference; why: one control, and the
    report form is the one PH 212 Lab 3 teaches; cost if wrong: constants.
15. Ruling (Claude): range sim: rules y ∝ x and y² ∝ x, both giving 100
    at x = 100; scatter of 3% plus 0.3; opens at 60 to 100 with 5
    settings; why: at the opening range the wrong graph still reaches R² of
    0.95 in over a third of machines, so the student meets the problem
    before solving it; cost if wrong: constants, and the test's bounds.
16. Ruling (Claude): the range sim draws nothing until Measure is pressed,
    and "I cannot tell from this data" is an answer that reveals nothing;
    why: the choice of range is the student's first act; cost if wrong: an
    emptier first screen.
17. Ruling (Claude): new stills are one SVG per panel in a wrapping row,
    and `loops.html` scrolls its wide strips sideways below 640 px; why:
    the 375 px check; cost if wrong: Word and PDF need the panels placed in
    a row by the build, and the three wide strips still need redrawing.
18. Ruling (Claude): plot text on the two interactive pages was enlarged
    after the 375 px check; why: the interval page's tick labels were under 9 px; cost if
    wrong: none.
19. Ruling (Claude): the quadrature figure is placed beside PH 211 Lab 3's
    quadrature box, not in the handbook; why: the handbook has no passage
    on quadrature; cost if wrong: a row in the catalog.
20. Ruling (Claude): the three findings above are reported and not fixed;
    why: each is a wording change to a handout or a proposed decision,
    which is the owner's; cost if wrong: none.
21. Ruling (Claude): all wording a student would read in a mockup is a
    draft; why: student-facing words are the owner's to rule; cost if
    wrong: none, nothing here reaches a student.
22. Ruling (Claude): the critique pass the owner asked for is laid out as
    fourteen agents: a fresh critique of the brief itself (the owner's
    addition), then attack, defence with rebuttal, and an independent check; and the critics are not shown the author's
    rationale; why: agent mechanics are mine to call with his veto, and a
    critic who reads the defence first tends to confirm it; cost if wrong:
    the brief is edited before the run.
23. Ruling (Claude): after the critique, fix only statements in the
    mockups that it showed to be false, and record every other correction
    in section 8 without rewriting the text the critics read; why: a false
    sentence should not wait for a ruling, and the critique cites this
    report and the catalog as they stood at 3af8b5d; cost if wrong: three
    mockup rows in `critique.md` describe text that has since changed.

## 5. Mineable pieces

Estimates are orders of magnitude. "Session" means one working session
with its PR.

| Piece | Cost and complexity | Time | Risk against payoff |
|---|---|---|---|
| A. Rule the catalog | A critique pass first (`CRITIQUE-BRIEF.md`: fourteen agents, most of the cost is reading 56,000 words of handouts six times), then the owner's time: 37 rows, grouped for ruling | One fresh session, then about 30 minutes by voice | No risk. Everything else waits on it. |
| B. The exponent hint | A ruled change to one sentence in six handouts; needs the owner's physics ruling first | Under one session | Low risk. High payoff: a correctness fix in the method students use in two courses. |
| C. Stills into the handbook (H1, H3, H5, H7) | One new build step that turns a script-drawn SVG into a figure with alt text, then a ruled change per figure. The repo's drawn-figure path is the model. | One session for the step, then small PRs | Low risk. Reaches most handouts at once. |
| D. Motion on the site (the linearization loop and the Play pattern) | First moving picture on the site: needs a decision entry on motion, the embed rule, and the still-or-link rule for Word and PDF | One to two sessions | Medium risk (accessibility review, three download formats). Payoff: the owner's own note that nearly every group needed help linearizing. |
| E. Interval scrubber as a sim | The house sequence: spec, critique, build, review; fonts and header bar | One session | Low risk. Best mined after B, since it shows the same fact. |
| F. Range sim | The house sequence, plus wording and a ruling on whether a score belongs | One to two sessions | Medium risk: the pedagogy is the owner's. Payoff: the range advice in PH 211 Lab 4, usable in any lab with a model choice. |
| G. Tube loop into PH 213 Lab 2 | Depends on D; then one ruled change | Half a session after D | Low risk, one lab. |
| H. The stopwatch alt text | One ruled change to a converted file's alt text | Minutes | Low risk, small payoff, an accessibility fix. |
| I. The two patterns (Play tick box; one SVG per panel) as a section of `docs/agent-reference.md` | Prose only | Minutes, with D | Saves the next figure from the phone-width mistake made here. |

## 6. Conjugate bets

1. **Build none of the per-lab ideas first.** Generator: invert an
   assumption. Assumption broken: the lab is the unit of design ("a
   simulation for each lab"). The 13 handbook figures serve nearly every
   handout, carry no lab's answer, and need one ruled change each in one
   file. The per-lab list would then be judged against a handbook that
   already has pictures.
2. **Make the loop the TA's prop, not the student's.** Generator: change
   frame. Assumption broken: the reader is a student alone with the
   handout. The same loop, projected during the lab's first minutes with a
   three-sentence talk track in the instructor repo, spends no student
   reading time and needs no ruled change to a handout. The owner's
   reflection after PH 211 Lab 2 says the introduction is where the time
   is short.

## 7. Count

Rulings asked of the owner: 3; made by Claude: 24 (ruling 24 is in section 9)

## 8. After the critique

The owner asked for a critique of every proposal before he rules. A second
session ran it from `CRITIQUE-BRIEF.md` with sixteen subagents and
committed `docs/design/2026-12-20-visual-aids/critique.md` (2107182).
**Rule from that file, not from this report's sections 5 and 6.** Its
merged verdicts: 23 of the 37 proposals at cut, 13 at change, 1 at keep;
all eight mockups at change; the three findings stand, the exponent hint
confirmed by an independent check. Its own notes say the defence conceded
142 of 147 objections, so the cuts made by one lens alone (12 proposals)
were tested only by the checks.

It read this report and the catalog as they stood at 3af8b5d. Sections 1
to 7 above are left as it read them, apart from section 3's run 2 and
ruling 23. Where this section differs from them, this section wins.

### Statements above that are wrong

Each was found by the critique. "Re-checked" means I confirmed it against
the files afterwards.

- **Reach of a handbook figure** (ruling 7, piece C, bet 1). Five PH 211
  handouts link to the handbook; the PH 212 and PH 213 handouts carry their
  own copies of its sections. A figure placed in the handbook reaches five
  handouts today, not most. My count of 18 of 19 counted a repeated copy as
  reach. Re-checked: `grep -li handbook` finds five lab handouts. The
  counts 17 and 13 were also case-sensitive; ignoring case they are 18 and
  16.
- **"The 13 handbook figures carry no lab's answer"** (bet 1). False for H4
  and H10. H10's two rules are the two hypotheses of PH 211 Lab 4, and the
  page draws the graphs and the zero test that lab asks students to devise.
  Re-checked against that handout's line 57. Ruling 15's choice of rules is
  the cause; the critique's question 5 puts the fix to the owner.
- **"Everything else waits on it"** (piece A). Pieces B, H and I touch no
  catalog row and wait on nothing.
- **The stopwatch alt text is "minutes" on "a converted file"** (piece H).
  PH 211 Lab 3's status is `ruled-change`. The fix is a declared ruled
  passage under D-0195. Re-checked in the file's front matter.
- **"PH 211 Lab 3's quadrature box"** (ruling 19). It is a question
  (`three-estimates`), and that question asks students to judge which
  source dominates, so H5's risk there is Medium, not Low.
- **The Taylor citation** (first finding). It has no year, edition or
  section and I had not checked it. Withdrawn. The finding does not need
  it: the interval test computes the ratio, and the critique's checker
  re-derived it (at 4 ± 0.4 the correct relative uncertainty of x² is
  0.20; the hint gives 0.141).
- **"Fourteen agents"** (ruling 22, piece A). The run used sixteen.
- **Bet 2's support.** It rests on my reading of the owner's post-lab note,
  a file outside this repo that no critic opened. Treat it as unverified.

The catalog's own wrong statements are listed in its new section E.

### Still open inside the first finding

The critics disagree on whether the printed propagation equation is itself
wrong or only its hint: one reads the exponent factor as inside the square,
two as outside it. That is the owner's physics ruling (the critique's
"These need you" item 1).

### What changed in the mockups after the critique

Three false statements, each with a test that now pins the true one:

- Linearization loop (row M-H2): "Each point moves sideways by its own
  amount" was false. The moves are symmetric about the middle of the axis.
  It now says the points move by unequal amounts and the spacing changes.
- Quadrature still (row M-H5): "total 3.2" beside a leg of 3.0 read as 7%,
  against a caption of 5%. Totals now show two decimals (1.41, 3.16,
  10.05), which give the percentages stated.
- Interval page (row M-H9): the footer said the result is reported "the way
  the lab handouts do". One handout uses that method. The claim is gone.

Every other objection to a mockup is a design or wording change and waits
for the owner's ruling on the critique's questions 3 to 6.

### Handout defects the critics found in passing

Four, outside any proposal, listed at the end of section 3 of
`critique.md`. Not checked by me and not changed.

## 9. Main moved under this branch (found at close)

The ground truth run for the closing block shows `origin/main` at 4b2142f,
two merges past this branch's base, 9569c6e:

- #135, D-0232: labs are named for their experiments, and the handout
  files are renamed.
- #133, D-0233: the Lab Handbook gains four uncertainty sections and 17
  handouts change. It merged at 14:20 on 2026-12-20, while this session
  and the critique session were both reading 9569c6e.

The `uncertainty-text` branch was in the ground truth I ran at 13:06 and I
did not look at what it changed. So the catalog, the mockups, sections 1 to
8 of this report and all of `critique.md` describe handouts as they were
two merges ago. What follows was checked against `origin/main` at 4b2142f
with `git grep` and by reading the handbook's new sections.

**Settled by main already**

- **The exponent hint (first finding, piece B).** No handout on main
  carries it. The handbook's new "Uncertainty in a Calculated Quantity"
  prints the power rule with the exponent inside the square, and a worked
  example with 2 × δv/v. The critique's "These need you" item 1 and the
  hold in its question 4 are moot. The interval page now agrees with the
  handbook, where at 9569c6e it contradicted the handouts.

**Wrong against main**

- **H7 and its mockup.** They teach that two results agree when their
  error bars overlap. The handbook's new "Do Two Results Agree?" replaces
  that with an agreement ratio in three ranges and says "Error bars alone
  do not settle it". It also has a drawn figure, `agreement-ratio.svg`:
  three rows with the same gap, where only the uncertainty changes. That is
  H7's idea, already on main in the method main teaches.
- **Notation and the meaning of ±.** Main writes an uncertainty as δ, keeps
  Δ for a change, and defines δA as about one standard deviation, with
  SD/√N for an average. Every mockup here writes Δx. H3's "the uncertainty
  is half the range" and H6's half-range bracket must be re-read against
  that; "half of the difference" survives on main in four handouts as "one
  method for calculating the spread".
- **Reach, again.** On main 16 lab handouts mention the handbook (5 in
  PH 211, 6 in PH 212, 5 in PH 213). Section 8's "five" and catalog
  section E's are right for 9569c6e only. The catalog's section A premise,
  which section 8 withdrew, is close to true on main.
- **Every handout path** in the catalog, this report and `critique.md` is
  a file name from before D-0232.

**Changed, not judged**

- H5: the quadrature formula, and "if one source is much smaller than the
  others, you can leave it out", are now in the handbook's "Sources of
  Uncertainty". The figure has a handbook home.
- H8: the handbook has "Finding Uncertainty in a Slope".
- Piece C: the handbook on main already holds a drawn SVG figure, so the
  build step that piece prices may exist. I did not read how it is built.

**Not rechecked against main:** each of the 37 rows; the critique's 23
cuts and their line citations; the stopwatch alt text; the power range of
Stretch the Axis.

24. Ruling (Claude): record the drift here and change nothing else: no
    rebase, no rewrite of the catalog, no edit to `critique.md`; why: the
    critique and both correction sections cite 9569c6e, and which rows to
    redo against main is the owner's steer; cost if wrong: the owner opens
    the critique's decision sheet without seeing this section and rules on
    a question main has already answered.

**Before ruling:** the decision sheet in `critique.md` needs one pass
against main. At the least: drop its question 4 hold and "These need you"
item 1, move H7 to cut, and re-read H3, H5, H6, H8 and H9 against the
handbook's new sections.
