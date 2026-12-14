# Stretch the Axis tool: build plan

Spec: `docs/superpowers/specs/2026-12-14-stretch-the-axis-design.md`.
Ledger: D-0221 (proposed). Written 2026-12-14 by Claude. Two files are
made, `sims/stretch-the-axis/index.html` and
`sims/stretch-the-axis/test.mjs`; nothing else in the repo changes (CI's
"Sim tests" step already runs `sims/*/test.mjs`, and the build lists every
`sims/*/index.html`).

Em dashes are banned in both files (`tools/check_em_dash.py` scans `sims/`).

## Task 1. The page's shell

Copy from `sims/modified-electric-force/index.html`, unchanged: the head's
meta lines including the Content Security Policy, the two `@font-face`
lines, the `:root` palette, the base rules (body, `.wrap`, inputs, buttons,
focus, `.msg`, `.note`, `.sr-only`, `.topbar`, `details.pop`, `.pop-body`,
`.panel`), the reduced-motion rule, the footer and its About disclosure
without the "Created by" line, with "Version 1.0, 2026-12-14." Title and
h1: "Stretch the Axis". Add `textarea` and `select` styles to match the
text inputs. No `<form>`.

## Task 2. The CORE block

Inside the page's one `<script>`, in an IIFE with `"use strict"`, exactly:

```js
  // BEGIN CORE (pure functions, no DOM access; test.mjs extracts and runs this block)
  const POWER_MIN = 0.2, POWER_MAX = 4, POWER_DEFAULT = 1;   // the slider moves in tenths
  const MIN_POINTS = 5;           // the S-shape test fits four numbers and needs one spare point
  const MAX_ROWS = 500;
  // Fractions of the graph's height. A bow or an S-shape between SMALL and BIG is reported only
  // when it stands clear of the scatter of the points; past BIG it is reported regardless.
  const BOW_SMALL = 0.01, BOW_BIG = 0.04, WAVE_SMALL = 0.03, WAVE_BIG = 0.05;
  const ON_LINE = 0.02;           // "straight" also needs every point this close to the line
  const EXAMPLE = "Edge (cm)\tVolume (cm^3)\r\n1\t1\r\n2\t8\r\n3\t27\r\n4\t64\r\n5\t125\r\n6\t216\r\n";
  // Two-sided 95% points of Student's t for 1 to 10 spare points; 2 beyond that.
  const T95 = [12.71, 4.30, 3.18, 2.78, 2.57, 2.45, 2.36, 2.31, 2.26, 2.23];

  // Slider positions are whole tenths, so 3 steps of 0.1 never show as 0.30000000000000004.
  function snapPower(p) {
    const q = Math.round(Number(p) * 10) / 10;
    return Number.isFinite(q) ? Math.min(POWER_MAX, Math.max(POWER_MIN, q)) : POWER_DEFAULT;
  }

  const NUMBER_RE = /^[+-]?(\d+\.?\d*|\.\d+)([eE][+-]?\d+)?$/;
  function toNumber(cell) {
    const t = String(cell).trim();
    return NUMBER_RE.test(t) && Number.isFinite(Number(t)) ? Number(t) : null;
  }

  // Pasted text to a table. Cells are split on tabs if any line has one, else on commas if any
  // line has one, else on runs of spaces. The first line is a header when any of its cells is
  // not a number. Columns empty in every row (Excel's trailing tabs) are dropped. Rows past
  // MAX_ROWS are counted in `cut` and not used.
  function parseTable(text) {
    const lines = String(text).split(/\r\n|\r|\n/).filter((l) => l.trim() !== "");
    if (lines.length === 0) return { headers: [], rows: [], cut: 0 };
    const split = lines.some((l) => l.includes("\t")) ? (l) => l.split("\t")
      : lines.some((l) => l.includes(",")) ? (l) => l.split(",")
      : (l) => l.trim().split(/\s+/);
    let cells = lines.map((l) => split(l).map((c) => c.trim()));
    const width = Math.max(...cells.map((r) => r.length));
    const keep = Array.from({ length: width }, (_, i) => i).filter((i) => cells.some((r) => (r[i] || "") !== ""));
    cells = cells.map((r) => keep.map((i) => r[i] || ""));
    const named = cells[0].some((c) => toNumber(c) === null) ? cells.shift() : [];
    const headers = keep.map((_, i) => named[i] || "Column " + (i + 1));
    return { headers, rows: cells.slice(0, MAX_ROWS), cut: Math.max(0, cells.length - MAX_ROWS) };
  }

  // The column to start on: x is the second to last, y the last.
  function defaultColumns(table) {
    const n = table.headers.length;
    return n < 2 ? null : { x: n - 2, y: n - 1 };
  }

  // A column that is neither x nor y, is headed "Angle...", and changes value: the paste holds
  // more than one run of the Cart on a Track sim. Returns its header, or null.
  function mixedRuns(table, xCol, yCol) {
    for (let i = 0; i < table.headers.length; i++) {
      if (i === xCol || i === yCol || !/^angle/i.test(table.headers[i])) continue;
      if (new Set(table.rows.map((r) => r[i])).size > 1) return table.headers[i];
    }
    return null;
  }

  // The points for two columns: rows where both cells are numbers and x is not negative.
  function pickPoints(table, xCol, yCol) {
    const points = []; let skipped = 0;
    for (const row of table.rows) {
      const x = toNumber(row[xCol]), y = toNumber(row[yCol]);
      if (x === null || y === null || x < 0) skipped++; else points.push({ x, y });
    }
    return { points, skipped };
  }

  // Least squares polynomial of the given degree in z. Returns the coefficients, each one's
  // standard error, and the spare points, or null when the points cannot carry the fit.
  function polyFit(zs, ys, degree) {
    const m = degree + 1, n = zs.length;
    if (n <= m) return null;
    const a = Array.from({ length: m }, (_, r) => Array.from({ length: 2 * m }, (_, c) =>
      c < m ? zs.reduce((s, z) => s + z ** (r + c), 0) : (c - m === r ? 1 : 0)));
    for (let i = 0; i < m; i++) {                       // Gauss-Jordan with row pivoting
      let p = i;
      for (let r = i + 1; r < m; r++) if (Math.abs(a[r][i]) > Math.abs(a[p][i])) p = r;
      if (Math.abs(a[p][i]) < 1e-10) return null;
      [a[i], a[p]] = [a[p], a[i]];
      const d = a[i][i];
      for (let c = 0; c < 2 * m; c++) a[i][c] /= d;
      for (let r = 0; r < m; r++) if (r !== i) { const f = a[r][i]; for (let c = 0; c < 2 * m; c++) a[r][c] -= f * a[i][c]; }
    }
    const inv = a.map((row) => row.slice(m));
    const rhs = Array.from({ length: m }, (_, r) => zs.reduce((s, z, i) => s + z ** r * ys[i], 0));
    const coef = inv.map((row) => row.reduce((s, v, c) => s + v * rhs[c], 0));
    const rss = zs.reduce((s, z, i) => s + (ys[i] - coef.reduce((y, k, j) => y + k * z ** j, 0)) ** 2, 0);
    const spare = n - m;
    return { coef, se: inv.map((row, i) => Math.sqrt(Math.max(0, rss / spare * row[i]))), spare };
  }

  // The shape of y against u = x^p. z runs from -1 to 1 across the range of u; `height` is
  // the spread of y. All four numbers are fractions of the height.
  //   bow: in the best parabola, the middle sits this far below the line joining the ends.
  //        Positive: the points curve up.
  //   wave: in the best cubic, the S-shaped part swings this far either side of the line.
  //   off: the furthest point from the best straight line.
  function analyze(points, p) {
    if (points.length < MIN_POINTS) return null;
    const us = points.map((q) => Math.pow(q.x, p)), ys = points.map((q) => q.y);
    const uMin = Math.min(...us), uMax = Math.max(...us), height = Math.max(...ys) - Math.min(...ys);
    if (!(uMax > uMin) || !(height > 0)) return null;
    const zs = us.map((u) => (u - uMin) / (uMax - uMin) * 2 - 1);
    const line = polyFit(zs, ys, 1), quad = polyFit(zs, ys, 2), cubic = polyFit(zs, ys, 3);
    if (!line || !quad || !cubic) return null;
    const crit = (fit) => T95[fit.spare - 1] || 2;
    const S = 2 / (3 * Math.sqrt(3));    // the largest swing of z^3 - z between -1 and 1
    return {
      rising: line.coef[1] > 0,
      bow: quad.coef[2] / height, bowClear: Math.abs(quad.coef[2]) > crit(quad) * quad.se[2],
      wave: Math.abs(cubic.coef[3]) * S / height, waveClear: Math.abs(cubic.coef[3]) > crit(cubic) * cubic.se[3],
      off: Math.max(...zs.map((z, i) => Math.abs(ys[i] - line.coef[0] - line.coef[1] * z))) / height,
      // the straight line, in graph units: y = intercept + slope * u
      slope: line.coef[1] * 2 / (uMax - uMin),
      intercept: line.coef[0] - line.coef[1] * (uMax + uMin) / (uMax - uMin),
    };
  }

  // "few" | "falling" | "up" | "down" | "wave" | "straight" | "scatter"
  function shape(result) {
    if (!result) return "few";
    if (!result.rising) return "falling";
    const bow = Math.abs(result.bow);
    if (bow > BOW_BIG || (bow > BOW_SMALL && result.bowClear)) return result.bow > 0 ? "up" : "down";
    if (result.wave > WAVE_BIG || (result.wave > WAVE_SMALL && result.waveClear)) return "wave";
    return result.off <= ON_LINE ? "straight" : "scatter";
  }
  function percent(fraction) { return (Math.abs(fraction) * 100).toFixed(1) + "%"; }

  // Both x scales are drawn from 0 to the largest x. The upper half of the x scale then takes
  // (1 - 0.5^p) / 0.5^p times the room of the lower half. A zoom gives 1 at every setting.
  function halvesRatio(p) { return Math.pow(2, p) - 1; }
  // Where a tick at x sits along the axis, as a fraction of its width.
  function tickPlace(x, xMax, p) { return Math.pow(x / xMax, p); }

  function excelFormula(p) { return p === 1 ? "=A2" : "=A2^" + snapPower(p); }

  // Round tick values from 0 up to max, about `count` of them.
  function niceTicks(max, count) {
    if (!(max > 0)) return [0];
    const raw = max / count, mag = Math.pow(10, Math.floor(Math.log10(raw)));
    const step = [1, 2, 5, 10].map((s) => s * mag).find((s) => s >= raw * (1 - 1e-9));
    const ticks = [];
    for (let i = 0; i * step <= max * (1 + 1e-9); i++) ticks.push(Number((i * step).toPrecision(12)));
    return ticks;
  }
  // END CORE
```

## Task 3. The test, written before the page's behaviour

`test.mjs` follows `sims/modified-electric-force/test-law.mjs`: read
`index.html`, lift the CORE block by the same regular expression, build it
with `new Function` returning every name it uses, `check(name, ok,
detail)`, a `section` printer, a final "N passed, M failed" line, exit 1
on any failure. Simulated checks use a seeded generator in the test.
Percentages below are compared after rounding to the places shown.

1. **Constants:** powers 0.2 to 4, default 1; five points; 500 rows;
   thresholds 0.01, 0.04, 0.03, 0.05, 0.02; T95 starts 12.71, 4.30, 3.18.
2. **snapPower:** 0.1 + 0.2 gives 0.3 exactly; 7 gives 4; 0 gives 0.2;
   "abc" gives 1. All 39 slider positions from 0.2 to 4 survive a round
   trip.
3. **Exact squares** (x = 0 to 1.2 by 0.1, y = x^2): bow 25.00%, 1.85%,
   0.00%, -1.75%, -14.14% at p = 1, 1.9, 2, 2.1, 3; status up, up,
   straight, down, down; over all 39 powers the only status that is not
   up or down is "straight" at 2, with up below it and down above.
4. **The example** parses to headers "Edge (cm)" and "Volume (cm^3)" and
   six rows; bow 1.17%, 0.00%, -1.14% at 2.9, 3, 3.1; status up,
   straight, down.
5. **Exact square roots** (x = 0, 1, 4, 9, 16, 25, 36; y = sqrt(x)):
   down at 1, straight at 0.5, up at 0.4.
6. **Sine** (y = 9.81 sin(x degrees)): for the ten angles 5, 10, 15, 20,
   25, 30, 40, 50, 65, 80 the smallest bow is at p = 0.6 with bow -1.61%,
   wave 4.53%, off 4.30%, status "wave"; for 5, 20, 40, 60, 80 it is at
   0.5 with 1.33%, 5.06%, 4.24%, "wave"; neither set is "straight" at any
   power; for 10, 15, 20, 25, 30 it is at 0.9 with -0.26%, 0.20%, 0.21%,
   "straight". Each set against x = sin(angle) at p = 1 is "straight"
   with off under 0.001%.
7. **Falling, few, flat:** y = 1/x on 1 to 6 is "falling" at every
   power; four points are "few"; five points with one x value are "few";
   five points with one y value are "few".
8. **Noisy cart-like runs.** The test builds its own runs: s = (1/2) a
   t^2 in centimetres with a = 981 sin(angle), marks at k x tick while
   due 15 ms before the end, each made 5 ms (seeded normal, held to 3)
   early or late, positions rounded to 0.1. 1000 runs each at (5, 0.2),
   (20, 0.1), (80, 0.05): p = 2 is "straight" or "scatter" in at least
   93%, 82% and 80% of runs; in no run is any power from 2.3 up "up", or
   any power from 1.7 down "down".
9. **Parser:** tabs beat commas beat spaces; a header row is found and a
   table without one gets "Column 1", "Column 2"; trailing tabs make no
   column; blank lines are dropped; "1,5" under tabs is not a number and
   its row is skipped and counted; a negative x is skipped; x = 0 is
   used; 502 data rows give 500 rows and cut 2; scientific notation
   parses; "Infinity", "0x10", "" do not.
10. **Columns and runs:** the header "Angle (deg)\tMark\tTime (s)\tPosition (cm)"
    with rows gives default x = 2, y = 3; one angle value: `mixedRuns`
    null; two angle values: "Angle (deg)"; with the angle column chosen
    as x: null.
11. **Halves and ticks:** `halvesRatio` 0.414, 1, 3, 7 at 0.5, 1, 2, 3
    (three places); `tickPlace(0.6, 1.2, 2)` is 0.25 and
    `tickPlace(1.2, 1.2, p)` is 1 for every power; `niceTicks(1.2, 6)`
    is 0, 0.2, ..., 1.2 and `niceTicks(36, 6)` is 0, 10, 20, 30;
    `excelFormula` "=A2", "=A2^2", "=A2^0.5".
12. **Static:** as the precedent: no em dash in either file (build the
    character with `String.fromCharCode`); no network reference; no
    storage; the CSP; `noindex`; the title; the embedded font; the footer
    line; a native About disclosure; and on the visible page (script and
    `data:` URIs removed) none of "R\u00b2", "R^2", "R-squared",
    "trendline", "slope", "intercept".

## Task 4. Markup

Top bar: h1 and a "How to use" disclosure: copy two or more columns from
Excel or a sim's table and paste them; choose which column is x and which
is y; move the power until the page says the points are straight; use
decimal points, not commas; at least five rows; nothing is saved.

Inside `<main class="wrap layout">`:

- **Data panel** (h2 "Data"): `<label for="paste">Paste your data</label>`,
  `<textarea id="paste" rows="5" spellcheck="false">`, `<button
  type="button" id="use" class="primary">Use this data</button>`,
  `<button type="button" id="example">Load the example</button>`,
  `<label for="xcol">Horizontal (x)</label><select id="xcol">`,
  `<label for="ycol">Vertical (y)</label><select id="ycol">`, `<p
  id="data-status" role="status">`.
- **Graph panel** (h2 sr-only "Graph"): `<svg id="graph" viewBox="0 0 640
  400" aria-hidden="true">`; then the power control: `<label
  for="power">Power on x</label>`, `<input id="power" type="range"
  min="0.2" max="4" step="0.1" value="1">`, `<output id="power-text"
  for="power">`, `<button type="button" id="compress">Compress (lower
  the power)</button>`, `<button type="button" id="stretch">Stretch
  (raise the power)</button>`.
- **Reading panel** (h2 "What the graph says"): `<p id="status"
  aria-live="polite">`, `<p id="numbers">`, `<p id="halves">`, `<p
  id="ticks">`, `<p id="formula">`, and two fixed paragraphs (below).
- **Table panel** (h2 "Table"): a focusable scrolling region holding a
  table with caption and three column headers.

Fixed paragraphs, word for word:

> A power that straightens the points describes them. It does not prove a
> law. If a model names another function of x, such as the sine of an
> angle, calculate that column in Excel (its SIN needs radians), paste it
> here as x, and check it at power 1.

> Stretching the vertical axis does the same job from the other side.
> This page changes only the horizontal axis.

## Task 5. Drawing

`#graph`, viewBox units: plot box from x = 70 to 620 and y = 20 to 320.
Horizontal: x = 0 at the left edge, the largest x at the right edge, a
point at `70 + 550 * tickPlace(x, xMax, p)`. Vertical: from the smaller
of 0 and the smallest y at the bottom to the largest y at the top (if
they are equal, no drawing). Points: black circles, radius 4. The best
straight line (`slope`, `intercept` from `analyze`, in y against x^p):
dashed, drawn across the plot box and clipped to it, only when there is
a fit. Left scale: `niceTicks` of the y range with numbers. Bottom ruler:
a tick and number at each `niceTicks(xMax, 6)` value, placed by
`tickPlace`; a number is left out when it would sit within 26 units of
the one drawn before it (the tick stays). Under the ruler, centred: the
x header, then " (ticks placed at the power P)" when p is not 1.

## Task 6. Behaviour

State: `table`, `points`, `skipped`, `p`.

- **Use this data / Load the example** (the example fills the text area
  first): `parseTable`; fill both menus with the headers and choose
  `defaultColumns`; fewer than two columns: `#data-status` "Paste at
  least two columns." and clear the picture. Then **select**.
- **Select** (also on either menu's change): if x and y are the same
  column, say "Choose two different columns."; if `mixedRuns` names a
  column, say "This paste holds more than one run (the HEADER column
  changes). Paste one run at a time." and clear the picture; otherwise
  `pickPoints` and `#data-status` "N rows used." plus ", M skipped (not
  a number, or x below zero)" and ", K past row 500 not read" when not
  zero. Then **render**.
- **Power:** on the slider's `input` event and on either button (a step
  of one tenth through `snapPower`, the slider kept in step): **render**
  at once, except `#status`, which is written 500 ms after the last
  change (one timer, restarted).
- **Render:** the drawing; `#power-text` and the slider's
  `aria-valuetext` ("power 2: x squared", "power 3: x cubed", "power
  0.5: the square root of x", "power 1: x itself", else "power P");
  `#numbers` "Bow B of the graph's height. Furthest point O from the
  line." (percent text; absent with no fit); `#halves` "With power P,
  the upper half of the x scale takes R times the room of the lower
  half. A zoom would keep them equal." (R to one decimal; at power 1,
  "With power 1 the two halves of the x scale take equal room, as on
  any ordinary axis."); `#ticks` "Where the ticks sit, as a percent of
  the axis width: 0 at 0%, 0.2 at 3%, ..."; `#formula` "In Excel, the
  stretched column is a calculated column: =A2^2 (with x in column A)";
  the table (x, x^p to four significant figures, y).
- **Status text** by `shape`:
  - few: "Needs at least five rows with different x values and
    different y values."
  - falling: "These points fall from left to right. The rule on this
    page is for points that rise; it does not apply here."
  - up: "The points curve up. Stretch the horizontal axis: raise the
    power."
  - down: "The points curve down. Compress the horizontal axis: lower
    the power."
  - wave: "The points wind around the line in an S. No power on x makes
    these points straight."
  - straight: "The points lie along a straight line."
  - scatter: "No steady curve shows through the scatter of the points."

## Task 7. Verify

- `node test.mjs` in the folder: 0 failed.
- `python tools/check_em_dash.py`: clean.
- Open the page from disk. At 1280 x 720: graph, power control and
  status show without scrolling (record the page's height). Load the
  example: status "curve up"; press Stretch until it reads straight at
  power 3; the ticks bunch to the left. Paste a cart table (four columns
  with header): menus start on Time and Position. Paste two runs: the
  refusal. Keyboard only: every control reachable, the slider moves with
  arrows. At 375 px wide: one column, no sideways scroll outside the
  table. No console errors.

## Executing critique

Executed in a scratch tree on 2026-12-14 by a reviewer that wrote none
of this plan: 110 assertions passed, 12 defects in the plan. The findings
and what was done with each are in the spec's "Executing critique of the
plan". The build that landed differs from the tasks above where that
record says so (layout, the even ruler with joining lines, the
end-of-slider status, the shape read on x over its largest value, the
parser and run-detection rules, the six-row cart test); the spec, not
this plan, describes the page as built.
