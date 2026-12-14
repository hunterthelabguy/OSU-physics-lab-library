# Cart on a Track sim: design

Status: draft for the owner's review, 2026-12-14. Written by Claude in an
unattended session. Ledger: D-0220 (proposed). The ledger entry wins over
this file. Revised once after a critique from a fresh context (section 11).

## 1. Purpose

A second sim, `sims/cart-on-track/`: a cart released from rest on a tilted,
frictionless track. The student sets the angle, presses Run, and the cart
leaves a mark on the track at each tick of a metronome. The student reads
mark positions off a ruler. It lets a data-analysis lab use data the
students take and read themselves, in place of a supplied table.

The sim ships alone. No handout changes in this PR (D-0168, D-0195), and
nothing on the site says which lab the sim serves (LEDGER 52). Passages a
handout would need are drafted for the owner in the instructor repo.

## 2. What the owner ruled

In chat, 2026-12-11 and 2026-12-14. His words are recorded in the
instructor repo and are not copied here (that repo's rule on copying into
this one); the entry is promoted with his quoted word in the usual way.

- The sim is for winter term's PH 211 Lab 2. The cart is frictionless.
- Students take the measurements, and students set the angle.
- Each run replaces the last; nothing is saved.
- No numerical derivative and no velocity display in the first version.
- A mark at each metronome tick, read off the track; tick choices of 0.1,
  0.2 and 0.5 s.
- The marking has a fixed jitter that students cannot change.
- The page has a table of mark positions.
- The first angle cap of 30 degrees is replaced by a higher one, with at
  least one high-angle measurement as part of the lab. He set no value.
- His idea, not a ruling on its form: a step in which the student
  estimates the reading uncertainty, which unlocks the table, so that
  reading the track is kept while time is saved.
- Design latitude for this session, given when he ruled the companion
  tool (D-0221) and confirmed by the session brief he started it with.

## 3. Claude's calls

None of these is ruled. Each is open to veto.

1. **Track 1.2 m; angle 2 to 80 degrees in whole degrees,** typed into one
   box. 80 is Claude's value for the cap the owner raised.
2. **A fourth tick, 0.05 s,** added to the three he ruled. Above 40
   degrees the 0.2 s tick leaves fewer than three marks after the release
   (section 5), so the high-angle run he wants needs a faster tick.
3. **Ruler and table in centimetres.** What is read is what is listed.
   Section 9, O2.
4. **No sound. No pause control.** The longest run lasts 2.65 s, and a
   control that exists for under 3 s cannot be reached in time. An earlier
   list of Claude's calls had a pause; it is dropped as a part with no job.
5. **Timing jitter of 5 ms** (one standard deviation). Each mark after the
   release is made a little early or late, as a hand with a marker would
   make it, and lands where the cart was at that moment. A fast cart's
   marks scatter more than a slow cart's. Section 5 has the sizes and why
   position jitter was not enough.
6. **The reading check.** After a run the last three marks are numbered.
   The student types a reading for each. If all three are within 1 cm of
   their marks, the page says how far off the worst one was and opens the
   table. If not, it names each mark to read again. This is Claude's form
   of the owner's idea. An earlier form used the first three marks; those
   crowd the release point (at 10 degrees and 0.05 s they are at 0.21,
   0.85 and 1.92 cm).
7. **The check runs on every run.** Each run locks the table again.
8. **The page calls it a reading check, not an uncertainty.** It reports
   "your readings were within X cm of the marks". Whether a handout calls
   that an uncertainty is the handout's business.
9. **A run with fewer than three marks after the release has no table.**
   The page says how many marks fit and to choose a faster metronome.
10. **The table carries the angle in every row** (Angle (deg), Mark,
    Time (s), Position (cm)), so rows pasted into Excel from several runs
    stay labelled. One Copy table button; no file download.
11. **The track is drawn flat** with the ruler under it; a small side
    picture shows the tilt. A ruler drawn at 80 degrees cannot be read.
12. **g is 9.81 m/s^2** in the code. The page never shows it, nor the
    acceleration, nor any speed.
13. **No "Created by" line** in the footer (roles, not names).
14. **The text alternative before the table opens covers only the three
    marks to read,** and says where each sits between two ruler ticks
    (section 7). All positions as plain numbers appear only in the table.

## 4. Goals, non-goals, done

- **G1.** One self-contained page at `sims/cart-on-track/index.html` that
  works opened from disk, offline (`docs/agent-reference.md`, "Sims").
- **G2.** The run of section 6.
- **G3.** A keyboard user can do every step. A screen-reader user has an
  equivalent of every step (section 7); not verified with a screen reader
  in this session.
- **G4.** `sims/cart-on-track/test.mjs`, no dependencies, run by CI's
  "Sim tests" step, asserting the numbers of section 5.

Non-goals: a numerical derivative or velocity display; a noise control;
saving, history or runs side by side; sound; friction or a rolling body; a
class-wide table; any handout change; saying which lab the sim serves.
The check is a nudge, not a lock: a student who wants to skip it can.

Done: CI's `verify` green on the draft PR; cleared by a reviewer who wrote
none of the diff; the owner has run the two-minute trial in the PR body.

## 5. The physics and its numbers

From rest, s(t) = (1/2) g sin(angle) t^2, g = 9.81 m/s^2. The run lasts
T = sqrt(2 x 1.2 / (g sin(angle))). Mark 0 is the release, at 0 cm
exactly. Mark k is due at k x tick and is made only if it is due at least
15 ms (three standard deviations) before T. It is made at
k x tick + 5 ms x z, where z is a standard normal draw held between -3 and
3, fresh for every mark of every run. So every mark lands on the track,
no mark is ever piled at the end, and the number of marks depends only on
the angle and the tick.

Numbers below were computed in the session from the same functions the
page runs; `test.mjs` asserts each.

Marks after the release:

| Angle | Run lasts | 0.05 s | 0.1 s | 0.2 s | 0.5 s |
|---|---|---|---|---|---|
| 2 | 2.65 s | 52 | 26 | 13 | 5 |
| 6 | 1.53 s | 30 | 15 | 7 | 3 |
| 7 | 1.42 s | 28 | 14 | 7 | 2 |
| 20 | 0.85 s | 16 | 8 | 4 | 1 |
| 40 | 0.62 s | 12 | 6 | 3 | 1 |
| 41 | 0.61 s | 11 | 5 | 2 | 1 |
| 80 | 0.50 s | 9 | 4 | 2 | 0 |

- At least three marks after the release: up to 80 degrees at 0.05 s and
  0.1 s, up to 40 degrees at 0.2 s, up to 6 degrees at 0.5 s.
- The longest run is 2.65 s, at 2 degrees.
- The three marks to read are at least 4.32 cm apart before jitter (2
  degrees, 0.05 s) and at least 1.72 cm apart with the worst jitter (the smallest gap is 1.729), so
  they never swap and a 1 cm tolerance cannot match the wrong mark.
- The last mark is never past 119.9 cm.

What 5 ms does (4000 simulated runs each; "a" is twice the slope of
position against time squared):

| Setting | Marks | Spread of the last mark | Spread of a | Bias of a |
|---|---|---|---|---|
| 5 degrees, 0.2 s | 8 | 0.7 cm | 0.5% | under 0.05% |
| 20 degrees, 0.1 s | 8 | 1.4 cm | 1.0% | under 0.05% |
| 40 degrees, 0.1 s | 6 | 1.9 cm | 1.4% | under 0.05% |
| 80 degrees, 0.05 s | 9 | 2.2 cm | 1.6% | under 0.05% |

The spread in g that a class sees depends on the angles its groups choose.
Fitting a against sin(angle), each simulated 4000 times:

| A group's five runs | Spread of g |
|---|---|
| 5 at 0.2 s; 20 and 40 at 0.1 s; 60 and 80 at 0.05 s | 0.13 m/s^2 (1.3%) |
| 2, 4, 6, 8, 10, all at 0.1 s | 0.06 m/s^2 (0.6%) |
| 10, 30, 50, 65, 80, all at 0.1 s | 0.19 m/s^2 (2.0%) |

The jitter's one job is that spread: groups get values of g that differ
by an amount worth comparing, centred on 9.81. It does not make R^2 a
useful judge. The linearized fit's R^2 stays above 0.998 on average, and a
straight line through position against time scores about 0.93 with or
without jitter (computed here from the model). Jitter in position alone,
at 0.3 cm, gave a spread in g of 0.2%; timing jitter of 10 ms gives 2.7%
on the first set above and scatters a at 80 degrees by more than 3%.

## 6. The page

One page, title "Cart on a Track", in the Electric Force sim's visual
language: the same palette, embedded Open Sans (D-0026), 44 px controls,
orange top rule, the footer line "Oregon State University, Department of
Physics" and an About disclosure with the license placeholder (D-0073).

1. **Controls.** Angle (degrees): one text box, whole numbers 2 to 80.
   "Mark every": four radio buttons, 0.05, 0.1, 0.2 and 0.5 s, 0.1 chosen.
   Run.
2. **Track.** A flat track, 0 to 120 cm, over a ruler with a tick every
   centimetre, a longer tick every 5 and a number every 10. A small
   picture shows the tilt, with the angle in words. On Run the cart moves
   in real time and each mark appears as its moment passes, the release
   mark included. With reduced motion set, the marks and the resting cart
   appear at once. While the cart moves, Run is marked unavailable and
   does nothing; it is never removed from the tab order, so focus is not
   lost. A new angle or tick takes effect at the next Run; the table on
   screen keeps saying which run it came from.
3. **Reading check.** The last three marks are drawn taller and
   numbered, at the same width as every other mark, so a wider line does
   not blur where it crosses the ruler. Three boxes, one per mark, in centimetres; a decimal comma is
   read as a point. "Check readings". All within 1 cm: "Largest miss:
   0.3 cm. The table is open." (or "less than 0.1 cm"), and the table
   opens. Check before any run says to press Run first. Otherwise each mark that is off is named, with a reminder
   that readings are in centimetres, and the table stays shut.
4. **Table.** Angle (deg), Mark, Time (s), Position (cm); positions to
   0.1 cm, times k x tick to two decimals. "Copy table" puts it on the
   clipboard, tab-separated with its header and CRLF line ends, with the
   precedent sim's fallback when the clipboard API is refused. The next
   run empties and locks it. Nothing is stored or sent.

The page draws from `Math.random`; nothing is seeded. The test passes its
own source of draws to the same functions.

Layout: the controls and the tilt picture share the top row, the track
is the second, and the reading check and the table sit side by side in
the third. At 1280 x 720 with the site's 34 px bar (686 px for the page)
the whole page shows without scrolling, with the table open (measured:
page height 686); the table scrolls inside its own panel. At 1280 px a centimetre is about
10 px. Below about 900 px the track keeps its width and scrolls sideways
inside its panel.

## 7. Accessibility

No ruling in `DECISIONS.md` binds a sim's accessibility (read in full:
D-0166 and its kin govern site pages). The Electric Force sim is the
precedent. WCAG 2.2 effect of each call:

- **Text for the picture (1.1.1).** The drawing is hidden from assistive
  technology. After a run, visible text under it states the run (angle, tick,
  number of marks). A second line, for assistive technology only so that
  a sighted student still reads the ruler, says for each of the three
  marks to read where it sits: "Mark 7: between the 43 and 44 cm ticks, 2 tenths of the way
  along." The screen-reader user turns that into 43.2 and types it. This
  is an equivalent of reading the ruler, not the same task: the text is
  exact, so the check will report "less than 0.1 cm". Section 9, O5.
- **Motion (2.3.3; 2.2.2 does not apply).** Motion starts only when the
  student presses Run, lasts at most 2.65 s, and is skipped under
  `prefers-reduced-motion`. 2.2.2 covers motion that starts by itself.
- **Colour and contrast (1.4.1, 1.4.3, 1.4.11).** Marks, ruler ticks and
  numbers are black on white (21:1). The three marks to read differ by
  height and by their printed numbers, never by colour. The cart
  has a black outline. Text uses the precedent's palette.
- **Keyboard and names (2.1.1, 2.4.3, 2.4.7, 3.3.1, 3.3.2, 4.1.2,
  4.1.3).** Native inputs, buttons and a radio group in a fieldset;
  visible focus; a bad value is named in text tied to its box; the run's
  result and the check's result are status messages; focus stays where
  the student left it.
- **Targets:** 44 px, above the 24 px of 2.5.8. **Reflow (1.4.10):** the
  track is a diagram that needs its width; it scrolls inside its own
  focusable region, and everything else is one column at 320 px.

## 8. The test

`sims/cart-on-track/test.mjs` lifts the page's CORE block (pure functions,
no DOM) as the Electric Force test does. It checks: hand-computed
positions; every count in section 5 and the mark-count rule over all 79
angles and four ticks; the three-marks bullets; that no mark passes the
end under the worst draws; the jitter's spread and its hold at 3; the
spreads of section 5 by seeded simulation (within 15%); which marks are
read; the tolerance and the reported miss; angle and reading parsing; the
tick-position text; the copied table's exact text; and static properties
of the file: no network reference, the `default-src 'none'` policy,
`noindex`, no storage, no em dash, the embedded font, and that the
visible page shows no value of g, no acceleration and no speed.

## 9. Open for the owner

- **O1. The reading check's form.** His idea was a step that estimates
  the uncertainty; this builds a check against the marks, on every run,
  and reports the worst miss. The student's own readings do not feed the
  table. Veto or reshape.
- **O2. Centimetres.** The handout's model gives a in m/s^2 only from
  metres. The drafted passage has the student convert in a calculated
  column. The other way is a table in metres under a centimetre ruler.
- **O3. The jitter's size,** 5 ms, and the cap, 80 degrees.
- **O4. Whether reading marks fits the session.** Not timed by anyone.
  The PR body has a two-minute trial.
- **O5. The screen-reader equivalent** of reading the ruler (section 7).

## 10. Declined

| Considered | Why not |
|---|---|
| Jitter in position only | 0.2% spread in g at 0.3 cm; nothing to compare |
| Jitter of 10 ms or more | 2.7% and up in g; a at 80 degrees scatters by over 3% |
| Marks stopped by where the jittered mark lands | Biases a low near the end (critique, section 11) and makes the count change run to run |
| A pause control | Section 3, call 4 |
| The first three marks as the check | Section 3, call 6 |
| A check on the first run only | Later runs would never be read |
| Accepting any three numbers | No check |
| Every mark's position as text before the table opens | It is the table; the check would do nothing |
| An angle slider beside the box | One control does it; whole degrees type quickly |
| CSV download | Copy reaches Excel in one step |
| Sound for the metronome | The marks show each tick; a shared lab room |
| A tilted drawing of the track | Unreadable ruler at high angles |
| Angles in tenths of a degree | No use in the lab; more to validate |
| Half-centimetre ruler ticks | 5 px apart at 1280 px |
| Unsaved-data prompt on leaving | The ruling is that nothing is kept |

## 11. Critique record

2026-12-14, a fresh-context critic (Opus) on the first draft. Eleven
findings; ten taken, one in part:

- The screen-reader list of every mark's position was the table under
  another name and opened the check for anyone: now call 14.
- The stop rule as written biased a low by up to 0.6% near the track end
  and let the mark count change from run to run: now the 15 ms rule, with
  counts fixed by angle and tick.
- The 4.24 cm gap measured the wrong pair of marks: recomputed, 4.32 cm,
  and the worst case with jitter added.
- The owner's words were quoted from the private repo: removed.
- Calls marked "kept" that he never ruled (the cap's value, the 0.05 s
  tick, the reported miss): section 3 now marks every call as unruled.
- "Largest miss" named as an uncertainty: now a reading check (call 8).
  Reporting to 0.5 cm, as the critic suggested, was not taken: the table
  is in tenths, and the report is of the student's own typed numbers.
- The class spread stated for one set of angles as if general: three sets
  now. Jitter's effect on R^2 overstated: corrected.
- Focus lost when Run is disabled; contrast pairs unstated; the wrong
  reason given for 2.2.2: section 7.
- Seeding, the release mark, a changed angle with a table open, the
  clipboard fallback: section 6.
- The angle's slider dropped.

The executing critique of the plan is recorded in the plan file.

### Executing critique of the plan (2026-12-14)

A second reviewer built the plan as written in a scratch tree (109
assertions passed there) and compared the result with this spec. Taken,
all of them:

- The page did not fit 1280 x 720: the layout of section 6 is the fix.
- Check before any run threw an error: it now says to press Run first.
- An empty message drew an orange bar; the cart sat half off the drawing
  at the release; the resting cart covered the last mark; three close
  marks' numbers overlapped (the middle number is now raised).
- A literal SVG namespace address in the script would have failed the
  test's own no-network check: the page reads it from the drawing.
- "At least 1.73 cm" was false (the smallest gap is 1.729): 1.72 above.
- The 40 degree run lasts 0.62 s, not 0.61.
- The fit for a must have an intercept: through the origin the spread of
  g is 0.086, not the 0.13 of section 5. The test fits with one.
- The test gained the 4.32 cm gap, the run durations, the last-mark
  spreads, the other two sets of angles and a check that the page names
  no lab or course.

Found in the browser afterwards: with the table open the page was 30 px
too tall (the table panel is now 8 rem and its note one line), and the
tick-position text was visible to sighted students, who could have typed
it in place of reading the ruler (now for assistive technology only).

### Clearing review (2026-12-14)

A reviewer that wrote none of the diff (Opus, read-only, at eadd4e4)
found nothing blocking and recomputed section 5's numbers. Taken: the
1 cm tolerance is tested on the miss itself (1.04 cm passed before); a
failed check marks the boxes that are off; Check after a run with too
few marks says so; the two panels close on a click elsewhere, as the
precedent's do; the test asserts that nothing outside the CORE block
reads g or a run's acceleration (130 assertions).

Left for the owner: the text for assistive technology can be selected
and copied by a sighted student, so the check is a nudge and not a lock
(O5); the page script (run, check, unlock, relock, copy) has no
automated test, only the browser checks listed in the PR.
