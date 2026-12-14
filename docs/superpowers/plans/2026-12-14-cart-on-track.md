# Cart on a Track sim: build plan

Spec: `docs/superpowers/specs/2026-12-14-cart-on-track-design.md`. Ledger:
D-0220 (proposed). Written 2026-12-14 by Claude. Two files are made,
`sims/cart-on-track/index.html` and `sims/cart-on-track/test.mjs`; nothing
else in the repo changes (CI's "Sim tests" step already runs
`sims/*/test.mjs`, and the build lists every `sims/*/index.html`).

Em dashes are banned in both files (`tools/check_em_dash.py` scans `sims/`).

## Task 1. The page's shell

Copy from `sims/modified-electric-force/index.html`, unchanged: the head's
meta lines including the Content Security Policy, the two `@font-face`
lines, the `:root` palette, the base rules (body, `.wrap`, inputs, buttons,
`.primary`, focus, `.msg`, `.note`, `.sr-only`, `.topbar`, `details.pop`,
`.pop-body`, `.panel`), the reduced-motion rule, the footer and its About
disclosure without the "Created by" line, with "Version 1.0, 2026-12-14."
Title and h1: "Cart on a Track". Add `fieldset` and radio styles (44 px
rows). No `<form>` wraps the page: Run and Check readings are plain
buttons, and Enter in a box presses its own button.

## Task 2. The CORE block

Inside the page's one `<script>`, in an IIFE with `"use strict"`, exactly:

```js
  // BEGIN CORE (pure functions, no DOM access; test.mjs extracts and runs this block)
  const G = 9.81;                 // m/s^2
  const TRACK_M = 1.2;            // length of the track
  const ANGLE_MIN = 2, ANGLE_MAX = 80, ANGLE_DEFAULT = 10;   // whole degrees
  const TICKS = [0.05, 0.1, 0.2, 0.5];                       // seconds between marks
  const TICK_DEFAULT = 0.1;
  const JITTER_S = 0.005;         // one standard deviation of when a mark is made
  const READ_COUNT = 3;           // marks the student reads before the table opens
  const READ_TOLERANCE_CM = 1;    // a reading further than this from its mark is read again

  function acceleration(angleDeg) { return G * Math.sin(angleDeg * Math.PI / 180); }
  function positionAt(a, t) { return 0.5 * a * t * t; }
  function runDuration(angleDeg) { return Math.sqrt(2 * TRACK_M / acceleration(angleDeg)); }

  // One standard normal draw from a uniform source on [0, 1) (Box-Muller).
  function standardNormal(rand) {
    const u = 1 - rand(), v = rand();          // u in (0, 1], so the log is finite
    return Math.sqrt(-2 * Math.log(u)) * Math.cos(2 * Math.PI * v);
  }

  // A run: mark 0 is the release, at 0 exactly. Mark k is due at k * tick and is made at
  // k * tick + JITTER_S * z, with z a standard normal draw held to 3 either side. A mark is
  // made only if it is due at least 3 * JITTER_S before the cart reaches the end, so every
  // mark lands on the track and the number of marks does not depend on the draws.
  function markCount(angleDeg, tick) {
    return Math.max(0, Math.floor((runDuration(angleDeg) - 3 * JITTER_S) / tick + 1e-9));
  }
  function makeRun(angleDeg, tick, normal) {
    const a = acceleration(angleDeg);
    const marks = [{ k: 0, time: 0, madeAt: 0, cm: 0 }];
    for (let k = 1, n = markCount(angleDeg, tick); k <= n; k++) {
      const madeAt = k * tick + JITTER_S * Math.min(3, Math.max(-3, normal()));
      marks.push({ k, time: k * tick, madeAt, cm: roundTenth(positionAt(a, madeAt) * 100) });
    }
    return { angle: angleDeg, tick, a, duration: runDuration(angleDeg), marks };
  }
  function roundTenth(x) { return Math.round(x * 10) / 10; }

  // The marks to read: the last READ_COUNT, never the release. None when too few were made.
  function marksToRead(run) {
    const made = run.marks.length - 1;
    return made < READ_COUNT ? [] : run.marks.slice(-READ_COUNT).map((m) => m.k);
  }

  // Where the cart is drawn at animation time t (seconds since release), in cm.
  function cartCm(run, t) { return Math.min(TRACK_M, positionAt(run.a, Math.max(0, t))) * 100; }

  const NUMBER_RE = /^[+-]?(\d+\.?\d*|\.\d+)$/;
  function parseAngle(text) {
    const t = String(text).trim();
    if (t === "") return { ok: false, message: "Enter an angle." };
    if (!/^\d+$/.test(t)) return { ok: false, message: "Use a whole number of degrees, " + ANGLE_MIN + " to " + ANGLE_MAX + "." };
    const value = Number(t);
    if (value < ANGLE_MIN || value > ANGLE_MAX) return { ok: false, message: "The track tilts from " + ANGLE_MIN + " to " + ANGLE_MAX + " degrees." };
    return { ok: true, value };
  }
  function parseReading(text) {
    const t = String(text).trim().replace(",", ".");   // a decimal comma is read as a point
    if (t === "") return { ok: false, message: "Enter a reading in centimetres." };
    if (!NUMBER_RE.test(t)) return { ok: false, message: "Use a plain number, for example 43.2." };
    const value = Number(t);
    if (value < 0 || value > TRACK_M * 100) return { ok: false, message: "The ruler runs from 0 to " + TRACK_M * 100 + " cm." };
    return { ok: true, value };
  }

  // readings: numbers in cm, in the order of marksToRead(run).
  function checkReadings(run, readings) {
    const ks = marksToRead(run);
    const misses = ks.map((k, i) => roundTenth(Math.abs(readings[i] - run.marks[k].cm)));
    const off = ks.filter((k, i) => misses[i] > READ_TOLERANCE_CM);
    return { ok: off.length === 0, off, largest: Math.max(...misses) };
  }
  function missText(largest) { return largest < 0.1 ? "less than 0.1 cm" : largest.toFixed(1) + " cm"; }

  // Where a mark sits on the ruler, in words, for a reader who cannot see it.
  function tickText(cm) {
    const tenths = Math.round(cm * 10), whole = Math.floor(tenths / 10), part = tenths % 10;
    if (part === 0) return "on the " + whole + " cm tick";
    return "between the " + whole + " and " + (whole + 1) + " cm ticks, " + part + (part === 1 ? " tenth" : " tenths") + " of the way along";
  }

  const TABLE_HEADER = ["Angle (deg)", "Mark", "Time (s)", "Position (cm)"];
  function tableRows(run) {
    return run.marks.map((m) => [String(run.angle), String(m.k), m.time.toFixed(2), m.cm.toFixed(1)]);
  }
  function buildTsv(run) {
    return [TABLE_HEADER].concat(tableRows(run)).map((r) => r.join("\t")).join("\r\n") + "\r\n";
  }
  // END CORE
```

## Task 3. The test, written before the page's behaviour

`test.mjs` follows `sims/modified-electric-force/test-law.mjs`: read
`index.html`, lift the CORE block by the same regular expression, build it
with `new Function` returning every name it uses, `check(name, ok,
detail)`, a `section` printer, a final "N passed, M failed" line, exit 1
on any failure. A seeded generator in the test (a 32-bit linear
congruential one) feeds `standardNormal`, so simulated checks repeat.
Sections and what each asserts:

1. **Constants:** G 9.81, track 1.2, angles 2 and 80, ticks exactly
   [0.05, 0.1, 0.2, 0.5], jitter 0.005, three marks, tolerance 1.
2. **Hand-computed:** acceleration(30) is 4.905 to 1e-12 (9.81 x 0.5);
   positionAt(4.905, 0.4) is 0.3924; runDuration(2) rounds to 2.65.
3. **Mark counts:** the spec's table, all 28 cells: angles 2, 6, 7, 20,
   40, 41, 80 against the four ticks give 52 26 13 5 / 30 15 7 3 /
   28 14 7 2 / 16 8 4 1 / 12 6 3 1 / 11 5 2 1 / 9 4 2 0. For every angle
   2 to 80 and every tick, `makeRun` with draws of 0, 3 and -3 makes
   `markCount + 1` marks, numbered 0 up, times k x tick. The largest
   angle with three marks is 80, 80, 40, 6 by tick.
4. **The end of the track:** over every angle and tick with draws of 3,
   no mark is past 120 cm; the largest is 119.9. Mark 0 is 0 exactly.
5. **Jitter:** a draw of 10 is held to 3 (madeAt is k x tick + 0.015);
   over 20,000 seeded marks madeAt - time has mean within 0.0002 s of 0
   and standard deviation within 3% of 0.005.
6. **The three marks:** `marksToRead` is the last three k for a run with
   three or more marks after the release and empty otherwise (80 degrees
   at 0.5 s and at 0.2 s). Over every usable angle and tick, with the
   earlier mark drawn at 3 and the later at -3, the read marks are at
   least 1.72 cm apart (the minimum is 1.729).
7. **Spreads (seeded, 4000 runs each, within 15% of the spec):** spread
   of a 0.47%, 0.96%, 1.39%, 1.59% at (5, 0.2), (20, 0.1), (40, 0.1),
   (80, 0.05); the mean of a within 0.1% of g sin(angle) at each; g from
   the spec's first set of five runs has standard deviation 0.129 and
   mean within 0.02 of 9.81.
8. **Reading check:** exact readings pass with largest 0 and text "less
   than 0.1 cm"; one reading 0.3 off passes with "0.3 cm"; exactly 1.0
   off passes; 1.1 off fails and names that mark's k only; two off names
   both.
9. **Parsing:** angles "2", "80", " 45 " accepted; "", "1", "81", "12.5",
   "abc", "-5", "1e1" rejected, each with a message. Readings "43.2",
   "43,2", "0", "120", ".5" accepted (43,2 equals 43.2); "", "abc",
   "-1", "120.1", "1e2", "4 3" rejected with a message.
10. **Tick text:** 43.2 gives "between the 43 and 44 cm ticks, 2 tenths
    of the way along"; 43.1 "1 tenth"; 43 "on the 43 cm tick"; 0.4
    "between the 0 and 1 cm ticks, 4 tenths of the way along".
11. **Table:** for a zero-draw run at 30 degrees and 0.2 s the copied
    text is exactly the header line "Angle (deg)\tMark\tTime (s)\tPosition (cm)"
    and rows "30\t0\t0.00\t0.0", "30\t1\t0.20\t9.8", "30\t2\t0.40\t39.2",
    "30\t3\t0.60\t88.3", CRLF after every line; plain ASCII; no field
    starts with = or @.
12. **Static:** no em dash in `index.html` or `test.mjs` (build the
    character with `String.fromCharCode`); no network reference and no
    storage (the precedent's two expressions); the CSP; `noindex`; the
    title; the embedded font; the footer line; a native About disclosure;
    and, on the page with `data:` URIs and the script removed, none of
    "9.8", "m/s", "velocity", "speed", "acceleration".

Run `node test.mjs` in the folder: everything up to section 11 passes
once Task 2 is in.

## Task 4. Markup

In order inside `<main class="wrap layout">`:

- **Controls panel** (`<section aria-labelledby>` with an sr-only h2
  "Controls"): `<label for="angle">Angle (degrees)</label>`, `<input
  id="angle" type="text" inputmode="numeric" value="10"
  aria-describedby="angle-msg">`, `<p id="angle-msg" class="msg" hidden>`;
  a `<fieldset>` with legend "Mark every" and four radios named `tick`
  with values 0.05, 0.1, 0.2, 0.5 and labels "0.05 s" and so on, 0.1
  checked; `<button type="button" id="run" class="primary">Run</button>`;
  `<p id="run-status" role="status">`.
- **Track panel** (h2 sr-only "Track"): a small `<svg id="tilt"
  aria-hidden="true">` and `<p id="tilt-text">` ("Track tilted 10 degrees
  from the table."); a `<div class="track-scroll" tabindex="0"
  role="region" aria-label="Track and ruler">` holding `<svg id="track"
  viewBox="0 0 1260 150" aria-hidden="true">` with `min-width: 900px`;
  `<p id="track-text">` for the text equivalent (visible, small, under
  the track).
- **Reading check panel** (h2 "Reading check"): `<p id="read-intro">`;
  three rows, each `<label for="read-i">` and `<input id="read-i"
  type="text" inputmode="decimal" aria-describedby="read-msg">`, hidden
  until a run has three marks; `<button type="button"
  id="check">Check readings</button>`; `<p id="read-msg" class="msg"
  role="status">`.
- **Table panel** (h2 "Marks"): `<p id="table-note">`; `<button
  type="button" id="copy" hidden>Copy table</button>`; `<p
  id="copy-status" role="status">`; a focusable scrolling region holding
  a `<table>` with a `<caption>` and the four column headers, hidden
  until the check passes.

The top bar holds the h1 and a "How to use" disclosure with these steps
in plain words: set the angle and how often the cart is marked; press
Run; read the three numbered marks off the ruler, in centimetres; the
table opens; Copy table, then paste into cell A1 in Excel; each run
replaces the last and nothing is saved; if fewer than three marks fit,
choose a shorter time between marks.

## Task 5. Drawing

`#track`, in viewBox units: 0 cm at x = 30, 10 units per centimetre, so
120 cm is at x = 1230. The track is a black line at y = 60. Ruler: a
tick at every centimetre from y = 78 down 8, down 14 at every 5, down 20
at every 10 with the number under it (12 px, centred). Marks: a black
line from y = 36 to y = 98, width 2; the three to read, width 4 with
"Mark k" printed above at y = 28 (13 px, bold, centred, moved inward at
the ends so the text stays in the box). The cart: a 60 x 20 box with a
black 2 px outline and white fill and two wheels, its marking edge (the
front, a short pointer) at the cart's position, drawn above the track.
`#tilt`: an 80 x 60 right triangle showing the angle, the track as its
hypotenuse.

## Task 6. Behaviour

State: `run` (null or the current run), `running`, `unlocked`.

- **Run:** ignore while `running`. Parse the angle (show the message and
  focus the box on a bad value). Make the run from the chosen tick with
  `() => standardNormal(Math.random)`. Lock and empty the table, clear
  the reading boxes and messages, set `aria-disabled="true"` on Run. If
  `matchMedia("(prefers-reduced-motion: reduce)").matches`, finish at
  once. Otherwise animate with `requestAnimationFrame` from the first
  frame's timestamp: cart at `cartCm(run, t)`, each mark drawn once
  `t >= madeAt`; finish when `t >= run.duration`.
- **Finish:** draw every mark and the cart at 120 cm; clear
  `aria-disabled`; write `#run-status`, `#track-text`, the reading
  labels ("Mark 7 (cm)") or, with fewer than three marks, the message
  "Only N marks fit on the track at this angle. Choose a shorter time
  between marks." and no boxes.
  `#track-text`: "Run at A degrees, one mark every T s: N marks after
  the release. Mark 7: between the 43 and 44 cm ticks, 2 tenths of the
  way along. Mark 8: ... Mark 9: ..."
- **Check readings:** parse the three boxes (first bad one gets
  `aria-invalid`, its message, and focus). `checkReadings`. Pass: "Your
  readings were within X of the marks. The table is open." and show the
  table, caption "Run at A degrees, one mark every T s", and Copy.
  Fail: "Read mark 8 again." or "Read marks 8 and 9 again.", plus
  "Readings are in centimetres."
- **Copy:** `navigator.clipboard.writeText(buildTsv(run))`, falling back
  to a temporary textarea and `document.execCommand("copy")`; status
  "Copied N rows. Paste into cell A1 in Excel." or "Copy failed. Select
  the table and copy it by hand."
- Enter in the angle box presses Run; Enter in a reading box presses
  Check readings. Escape closes an open disclosure.

## Task 7. Verify

- `node test.mjs` in the folder: 0 failed.
- `python tools/check_em_dash.py`: clean.
- Open the page from disk. At 1280 x 720: no vertical scroll above the
  table (record the page's height); run at 10 degrees and 0.1 s, read the
  three marks, open the table, copy it. Run at 80 degrees and 0.5 s: the
  too-few-marks message. With reduced motion emulated: marks at once.
  At 375 px wide: the track scrolls inside its panel and nothing else
  scrolls sideways. No console errors.

## Executing critique

Executed in a scratch tree on 2026-12-14 by a reviewer that wrote none
of this plan: 109 assertions passed, 13 defects in the plan. The findings
and what was done with each are in the spec's "Executing critique of the
plan". The build that landed differs from the tasks above where that
record says so (layout, Check before a run, the mark drawing, the 1.72 cm
bound, the fit with an intercept, the added assertions); the spec, not
this plan, describes the page as built.
