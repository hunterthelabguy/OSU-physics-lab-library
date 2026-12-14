// test.mjs: checks for the Stretch the Axis tool. No dependencies.
// Run from this folder: node test.mjs
// Loads the CORE block out of index.html (the same code the page runs), then checks the
// constants, the shape reading on exact and simulated data, the parser, the ruler, and a
// few static properties of the files.

import { readFileSync } from "node:fs";
import { dirname, join } from "node:path";
import { fileURLToPath } from "node:url";

const here = dirname(fileURLToPath(import.meta.url));
const read = (name) => readFileSync(join(here, name), "utf8");
const html = read("index.html");

const block = html.match(/\/\/ BEGIN CORE[^\n]*\n([\s\S]*?)\/\/ END CORE/);
if (!block) {
  console.error("FAIL: no CORE block found in index.html");
  process.exit(1);
}
const core = new Function(block[1] + `
return { POWER_MIN, POWER_MAX, POWER_DEFAULT, MIN_POINTS, MAX_ROWS, BOW_SMALL, BOW_BIG,
  WAVE_SMALL, WAVE_BIG, ON_LINE, EXAMPLE, T95, snapPower, toNumber, parseTable, defaultColumns,
  mixedRuns, pickPoints, polyFit, analyze, shape, percent, halvesRatio, tickPlace, excelFormula,
  niceTicks, stuck, rulerTicks };`)();

let failures = 0, passes = 0;
function check(name, ok, detail = "") {
  if (ok) { passes++; return; }
  failures++;
  console.log("FAIL: " + name + (detail !== "" ? "  (" + detail + ")" : ""));
}
function section(name) { console.log("-- " + name); }

const round = (v, places) => Math.round(v * 10 ** places) / 10 ** places;
const pct2 = (f) => round(f * 100, 2);
const POWERS = Array.from({ length: 39 }, (_, k) => (k + 2) / 10);
const statusAt = (pts, q) => core.shape(core.analyze(pts, q));

// ---------------------------------------------------------------------------
section("1. constants");
check("powers 0.2 to 4, default 1", core.POWER_MIN === 0.2 && core.POWER_MAX === 4 && core.POWER_DEFAULT === 1);
check("five points", core.MIN_POINTS === 5);
check("500 rows", core.MAX_ROWS === 500);
check("thresholds", core.BOW_SMALL === 0.01 && core.BOW_BIG === 0.04 && core.WAVE_SMALL === 0.03 && core.WAVE_BIG === 0.05 && core.ON_LINE === 0.02);
check("T95 starts 12.71, 4.30, 3.18", core.T95[0] === 12.71 && core.T95[1] === 4.30 && core.T95[2] === 3.18);

// ---------------------------------------------------------------------------
section("2. snapPower");
check("0.1 + 0.2 gives 0.3 exactly", core.snapPower(0.1 + 0.2) === 0.3, core.snapPower(0.1 + 0.2));
check("7 gives 4", core.snapPower(7) === 4);
check("0 gives 0.2", core.snapPower(0) === 0.2);
check('"abc" gives 1', core.snapPower("abc") === 1);
check("all 39 slider positions survive a round trip",
  POWERS.every((q) => core.snapPower(String(q)) === q && core.snapPower(q) === q && String(core.snapPower(q)) === String(q)));

// ---------------------------------------------------------------------------
section("3. exact squares");
const squares = Array.from({ length: 13 }, (_, i) => ({ x: i / 10, y: (i / 10) ** 2 }));
for (const [q, bow, st] of [[1, 25.00, "up"], [1.9, 1.85, "up"], [2, 0.00, "straight"], [2.1, -1.75, "down"], [3, -14.14, "down"]]) {
  const r = core.analyze(squares, q);
  check(`squares at ${q}: bow ${bow}%`, r && pct2(r.bow) === bow, r && pct2(r.bow));
  check(`squares at ${q}: ${st}`, core.shape(r) === st, core.shape(r));
}
{
  const sts = POWERS.map((q) => statusAt(squares, q));
  const others = POWERS.filter((q, i) => sts[i] !== "up" && sts[i] !== "down");
  check("squares: only 2 is not up or down, and it is straight", others.length === 1 && others[0] === 2 && statusAt(squares, 2) === "straight", others.join(","));
  check("squares: up below 2, down above", POWERS.every((q, i) => q < 2 ? sts[i] === "up" : q > 2 ? sts[i] === "down" : true), sts.join(","));
}

// ---------------------------------------------------------------------------
section("4. the example");
const ex = core.parseTable(core.EXAMPLE);
check("example headers", ex.headers.length === 2 && ex.headers[0] === "Edge (cm)" && ex.headers[1] === "Volume (cm^3)", JSON.stringify(ex.headers));
check("example has six rows", ex.rows.length === 6 && ex.cut === 0, ex.rows.length);
const exPts = core.pickPoints(ex, 0, 1).points;
for (const [q, bow, st] of [[2.9, 1.17, "up"], [3, 0.00, "straight"], [3.1, -1.14, "down"]]) {
  const r = core.analyze(exPts, q);
  check(`example at ${q}: bow ${bow}%`, r && pct2(r.bow) === bow, r && pct2(r.bow));
  check(`example at ${q}: ${st}`, core.shape(r) === st, core.shape(r));
}

// ---------------------------------------------------------------------------
section("5. exact square roots");
const roots = [0, 1, 4, 9, 16, 25, 36].map((x) => ({ x, y: Math.sqrt(x) }));
check("roots: down at 1", statusAt(roots, 1) === "down", statusAt(roots, 1));
check("roots: straight at 0.5", statusAt(roots, 0.5) === "straight", statusAt(roots, 0.5));
check("roots: up at 0.4", statusAt(roots, 0.4) === "up", statusAt(roots, 0.4));

// ---------------------------------------------------------------------------
section("6. sine");
const sine = (angles) => angles.map((a) => ({ x: a, y: 9.81 * Math.sin(a * Math.PI / 180) }));
function smallestBow(pts) {
  let best = null;
  for (const q of POWERS) {
    const r = core.analyze(pts, q);
    if (r && (best === null || Math.abs(r.bow) < Math.abs(best.r.bow))) best = { q, r };
  }
  return best;
}
const sineSets = [
  { angles: [5, 10, 15, 20, 25, 30, 40, 50, 65, 80], q: 0.6, bow: -1.61, wave: 4.53, off: 4.30, st: "wave", neverStraight: true },
  { angles: [5, 20, 40, 60, 80], q: 0.5, bow: 1.33, wave: 5.06, off: 4.24, st: "wave", neverStraight: true },
  { angles: [10, 15, 20, 25, 30], q: 0.9, bow: -0.26, wave: 0.20, off: 0.21, st: "straight", neverStraight: false },
];
for (const set of sineSets) {
  const name = "sine " + set.angles.join(",");
  const pts = sine(set.angles);
  const b = smallestBow(pts);
  check(`${name}: smallest bow at ${set.q}`, b.q === set.q, b.q);
  const r = core.analyze(pts, set.q);
  check(`${name}: bow ${set.bow}%`, pct2(r.bow) === set.bow, pct2(r.bow));
  check(`${name}: wave ${set.wave}%`, pct2(r.wave) === set.wave, pct2(r.wave));
  check(`${name}: off ${set.off}%`, pct2(r.off) === set.off, pct2(r.off));
  check(`${name}: ${set.st}`, core.shape(r) === set.st, core.shape(r));
  const lin = set.angles.map((a) => ({ x: Math.sin(a * Math.PI / 180), y: 9.81 * Math.sin(a * Math.PI / 180) }));
  check(`${name}: against a calculated sin column, straight at 1 and curved at 2`, statusAt(lin, 1) === "straight" && statusAt(lin, 2) === "down", statusAt(lin, 2));
  if (set.neverStraight) {
    const straight = POWERS.filter((q) => statusAt(pts, q) === "straight");
    check(`${name}: never straight`, straight.length === 0, straight.join(","));
  }
}

// ---------------------------------------------------------------------------
section("7. falling, few, flat");
const inv = [1, 2, 3, 4, 5, 6].map((x) => ({ x, y: 1 / x }));
check("1/x falls at every power", POWERS.every((q) => statusAt(inv, q) === "falling"));
check("four points are few", statusAt(squares.slice(1, 5), 1) === "few");
check("five points, one x value, are few", statusAt([1, 2, 3, 4, 5].map((y) => ({ x: 2, y })), 1) === "few");
check("five points, one y value, are few", statusAt([1, 2, 3, 4, 5].map((x) => ({ x, y: 2 })), 1) === "few");

{
  // The size of x does not matter: the shape is read on a scale where the largest x is 1.
  const huge = squares.map((q) => ({ x: q.x * 1e80, y: q.y }));
  const tiny = squares.map((q) => ({ x: q.x * 1e-90, y: q.y }));
  check("squares with x near 1e80: down at 4, straight at 2", statusAt(huge, 4) === "down" && statusAt(huge, 2) === "straight", statusAt(huge, 4));
  check("squares with x near 1e-90: down at 4, straight at 2", statusAt(tiny, 4) === "down" && statusAt(tiny, 2) === "straight", statusAt(tiny, 4));
  const r = core.analyze(squares, 2);
  check("the line of exact squares at 2 runs from 0 to the top", Math.abs(r.intercept) < 1e-9 && Math.abs(r.slope - 1.44) < 1e-9, r.intercept + " " + r.slope);
  const fifth = [1, 2, 3, 4, 5, 6].map((x) => ({ x, y: x ** 5 }));
  check("x^5 still curves up at 4, and the page is stuck there", statusAt(fifth, 4) === "up" && core.stuck("up", 4) && !core.stuck("up", 3.9) && !core.stuck("down", 4));
  check("stuck at the low end only when curving down", core.stuck("down", 0.2) && !core.stuck("up", 0.2) && !core.stuck("straight", 0.2));
}

{
  // A straight line with every other point pushed up or down: no bow, no S, only scatter.
  const zig = (size) => Array.from({ length: 13 }, (_, i) => ({ x: i, y: i + (i % 2 ? size : -size) * 12 }));
  const near = core.analyze(zig(0.015), 1), far = core.analyze(zig(0.03), 1);
  check("points 1.5% of the height off a line read straight", core.shape(near) === "straight" && near.off < 0.02, core.shape(near) + " " + near.off);
  check("points 3% of the height off a line read scatter", core.shape(far) === "scatter" && far.off > 0.02, core.shape(far) + " " + far.off);
}

// ---------------------------------------------------------------------------
section("8. noisy cart-like runs (1000 each)");
// Seeded generator: mulberry32, normal by Box-Muller.
function mulberry32(seed) {
  return function () {
    seed |= 0; seed = (seed + 0x6D2B79F5) | 0;
    let t = Math.imul(seed ^ (seed >>> 15), 1 | seed);
    t = (t + Math.imul(t ^ (t >>> 7), 61 | t)) ^ t;
    return ((t ^ (t >>> 14)) >>> 0) / 4294967296;
  };
}
const rand = mulberry32(20261214);
function normal() {
  let u = 0; while (u === 0) u = rand();
  return Math.sqrt(-2 * Math.log(u)) * Math.cos(2 * Math.PI * rand());
}
// The Cart on a Track sim's rule: a 120 cm track, marks from the release (k = 0), timing
// jitter of 5 ms held to 3 standard deviations, a mark made only if due 15 ms before the
// cart reaches the end, positions to 0.1 cm.
const TRACK_CM = 120, JITTER = 0.005;
function cartRun(angle, tick) {
  const a = 981 * Math.sin(angle * Math.PI / 180);
  const tEnd = Math.sqrt(2 * TRACK_CM / a);
  const pts = [];
  for (let k = 0; k * tick <= tEnd - 0.015 + 1e-12; k++) {
    const t = k * tick;
    const e = Math.max(-3, Math.min(3, normal())) * JITTER;
    const tt = Math.max(0, t + e);
    pts.push({ x: Number(t.toFixed(6)), y: Math.round(0.5 * a * tt * tt * 10) / 10 });
  }
  return pts;
}
for (const [angle, tick, count, need] of [[5, 0.2, 9, 0.94], [10, 0.1, 12, 0.90], [20, 0.1, 9, 0.84], [40, 0.1, 7, 0.82], [80, 0.05, 10, 0.80], [80, 0.1, 5, 0.80]]) {
  let ok = 0, wrongUp = 0, wrongDown = 0, n = 0;
  for (let run = 0; run < 1000; run++) {
    const pts = cartRun(angle, tick);
    n = pts.length;
    const s2 = statusAt(pts, 2);
    if (s2 === "straight" || s2 === "scatter") ok++;
    for (const q of POWERS) {
      const s = statusAt(pts, q);
      if (q >= 2.3 - 1e-9 && s === "up") wrongUp++;
      if (q <= 1.7 + 1e-9 && s === "down") wrongDown++;
    }
  }
  console.log(`   ${angle} degrees, ${tick} s, ${n} points: p = 2 not curved in ${(ok / 10).toFixed(1)}%; wrong-way calls ${wrongUp} up, ${wrongDown} down`);
  check(`${angle} deg ${tick} s: ${count} points`, n === count, n);
  check(`${angle} deg ${tick} s: p = 2 straight or scatter in at least ${need * 100}%`, ok >= need * 1000, ok / 1000);
  check(`${angle} deg ${tick} s: never "up" from 2.3 up`, wrongUp === 0, wrongUp);
  check(`${angle} deg ${tick} s: never "down" from 1.7 down`, wrongDown === 0, wrongDown);
}

// ---------------------------------------------------------------------------
section("9. parser");
{
  const t = core.parseTable("a,b c\td\n1,2 3\t4\n");
  check("tabs beat commas and spaces", t.headers.length === 2 && t.headers[0] === "a,b c", JSON.stringify(t.headers));
  const c = core.parseTable("a b,c\n1 2,3\n");
  check("commas beat spaces", c.headers.length === 2 && c.headers[0] === "a b", JSON.stringify(c.headers));
  const s = core.parseTable("a  b\n1   2\n");
  check("runs of spaces split", s.headers.length === 2 && s.rows[0][1] === "2", JSON.stringify(s));
  const h = core.parseTable("t\ts\n1\t2\n");
  check("a header row is found", h.headers[0] === "t" && h.rows.length === 1);
  const n = core.parseTable("1\t2\n3\t4\n");
  check('no header gives "Column 1", "Column 2"', n.headers[0] === "Column 1" && n.headers[1] === "Column 2" && n.rows.length === 2, JSON.stringify(n.headers));
  const tr = core.parseTable("t\ts\t\t\n1\t2\t\t\n3\t4\t\t\n");
  check("trailing tabs make no column", tr.headers.length === 2 && tr.rows.every((r) => r.length === 2), JSON.stringify(tr));
  const bl = core.parseTable("t\ts\n\n1\t2\n   \n3\t4\n\n");
  check("blank lines are dropped", bl.rows.length === 2);
  const dc = core.parseTable("t\ts\n1,5\t2\n3\t4\n5\t6\n");
  const dp = core.pickPoints(dc, 0, 1);
  check('"1,5" under tabs is skipped and counted', dc.headers.length === 2 && dp.points.length === 2 && dp.skipped === 1, JSON.stringify(dp));
  const ng = core.pickPoints(core.parseTable("t\ts\n-1\t2\n0\t4\n1\t5\n"), 0, 1);
  check("a negative x is skipped", ng.skipped === 1 && ng.points.every((q) => q.x >= 0));
  check("x = 0 is used", ng.points.some((q) => q.x === 0));
  const many = "t\ts\n" + Array.from({ length: 502 }, (_, i) => i + "\t" + i).join("\n");
  const mt = core.parseTable(many);
  check("502 data rows give 500 rows and cut 2", mt.rows.length === 500 && mt.cut === 2, mt.rows.length + " " + mt.cut);
  const nh = core.parseTable("1\t2\t\n3\t4\t\n5\t6\t\n");
  check("no header and trailing tabs: the first row stays data", nh.rows.length === 3 && nh.headers[0] === "Column 1" && nh.headers.length === 2, JSON.stringify(nh));
  check("one column gives no default columns", core.defaultColumns(core.parseTable("t\n1\n2\n")) === null);
  const sp = core.parseTable("Time (s) Position (cm)\n0 0\n0.1 1.2\n");
  check("under spaces, a header split inside its names is set aside", sp.headers.length === 2 && sp.headers[0] === "Column 1" && sp.rows.length === 2, JSON.stringify(sp));
  const cs = core.parseTable("t,s,note\n1,2\n3,4\n");
  check("under commas, a longer header keeps its names", cs.headers.length === 3 && cs.headers[2] === "note" && cs.rows[0].length === 3, JSON.stringify(cs));
  check("scientific notation parses", core.toNumber("1.5e3") === 1500 && core.toNumber("-2E-2") === -0.02 && core.toNumber(" 3.0e+1 ") === 30);
  for (const bad of ["Infinity", "0x10", ""]) check(`${JSON.stringify(bad)} is not a number`, core.toNumber(bad) === null);
}

// ---------------------------------------------------------------------------
section("10. columns and runs");
{
  const head = "Angle (deg)\tMark\tTime (s)\tPosition (cm)\n";
  const one = core.parseTable(head + "5\t1\t0\t0\n5\t2\t0.1\t1\n5\t3\t0.2\t2\n");
  const d = core.defaultColumns(one);
  check("default x = 2, y = 3", d && d.x === 2 && d.y === 3, JSON.stringify(d));
  check("one angle value: mixedRuns null", core.mixedRuns(one, 2, 3) === null);
  const two = core.parseTable(head + "5\t1\t0\t0\n5\t2\t0.1\t1\n10\t1\t0\t0\n10\t2\t0.1\t2\n");
  check('two angle values: "Angle (deg)"', core.mixedRuns(two, 2, 3) === "Angle (deg)");
  check("angle chosen as x: null", core.mixedRuns(two, 0, 3) === null);
  const same = core.parseTable(head + "5\t1\t0\t0\n5.0\t2\t0.1\t1\n\t3\t0.2\t2\n");
  check('"5", "5.0" and a blank are one run', core.mixedRuns(same, 2, 3) === null);
  const ramp = core.parseTable("Ramp angle\tt\ts\n5\t0\t0\n10\t0\t0\n");
  check('"Ramp angle" counts as an angle column', core.mixedRuns(ramp, 1, 2) === "Ramp angle");
}

// ---------------------------------------------------------------------------
section("11. halves and ticks");
{
  const hr = [[0.5, 0.414], [1, 1], [2, 3], [3, 7]];
  for (const [q, v] of hr) check(`halvesRatio(${q}) is ${v}`, round(core.halvesRatio(q), 3) === v, core.halvesRatio(q));
  check("tickPlace(0.6, 1.2, 2) is 0.25", core.tickPlace(0.6, 1.2, 2) === 0.25, core.tickPlace(0.6, 1.2, 2));
  check("tickPlace(1.2, 1.2, p) is 1 for every power", POWERS.every((q) => core.tickPlace(1.2, 1.2, q) === 1));
  check("niceTicks(1.2, 6)", JSON.stringify(core.niceTicks(1.2, 6)) === JSON.stringify([0, 0.2, 0.4, 0.6, 0.8, 1, 1.2]), JSON.stringify(core.niceTicks(1.2, 6)));
  check("niceTicks(36, 6)", JSON.stringify(core.niceTicks(36, 6)) === JSON.stringify([0, 10, 20, 30]), JSON.stringify(core.niceTicks(36, 6)));
  check("rulerTicks(6) ends on 6", JSON.stringify(core.rulerTicks(6)) === JSON.stringify([0, 1, 2, 3, 4, 5, 6]), JSON.stringify(core.rulerTicks(6)));
  check("rulerTicks(1.6) ends on 1.6 and drops the crowding 1.5", JSON.stringify(core.rulerTicks(1.6)) === JSON.stringify([0, 0.5, 1, 1.6]), JSON.stringify(core.rulerTicks(1.6)));
  check("excelFormula", core.excelFormula(1) === "=A2" && core.excelFormula(2) === "=A2^2" && core.excelFormula(0.5) === "=A2^0.5");
}

// ---------------------------------------------------------------------------
section("12. static checks");
const EM = String.fromCharCode(0x2014);
for (const name of ["index.html", "test.mjs"]) {
  const text = read(name);
  check(`${name} has no em dash`, !text.includes(EM) && (name === "test.mjs" || !/&mdash;|&#8212;|&#x2014;/i.test(text)));
}
check("index.html makes no network references", !/https?:\/\//i.test(html) && !/\bfetch\s*\(|XMLHttpRequest|WebSocket|EventSource|sendBeacon|<link[^>]+stylesheet|<script[^>]+src=/i.test(html));
check("index.html persists nothing", !/localStorage|sessionStorage|indexedDB|document\.cookie/i.test(html));
check("index.html has a CSP that blocks network access", /Content-Security-Policy" content="default-src 'none'/.test(html));
check("index.html has noindex", /<meta name="robots" content="noindex">/.test(html));
check("index.html title is Stretch the Axis", /<title>Stretch the Axis<\/title>/.test(html));
check("index.html embeds Open Sans", /@font-face\s*\{[^}]*font-family:\s*"Open Sans"/.test(html) && /font-src data:/.test(html));
check("footer attribution present", html.includes("Oregon State University, Department of Physics"));
check("About panel is a native disclosure", /<details class="about[^"]*">\s*<summary>About<\/summary>/.test(html));
const visible = html.replace(/<script[\s\S]*?<\/script>/gi, "").replace(/data:[^"')\s]+/g, "data:");
// LEDGER 52: the site never says which lab a sim serves.
for (const word of ["R²", "R^2", "R-squared", "trendline", "slope", "intercept", "PH 21", "Lab 2", "handout"]) {
  check(`visible page does not say ${JSON.stringify(word)}`, !visible.toLowerCase().includes(word.toLowerCase()));
}

// ---------------------------------------------------------------------------
console.log(`\n${passes} passed, ${failures} failed`);
process.exit(failures ? 1 : 0);
