// test.mjs: checks for the Cart on a Track sim. No dependencies.
// Run from this folder: node test.mjs
// Loads the CORE block out of index.html (the same code the page runs), then checks the
// numbers of the spec's section 5, the reading check, parsing, the copied table, and a few
// static properties of the files.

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
return { G, TRACK_M, ANGLE_MIN, ANGLE_MAX, ANGLE_DEFAULT, TICKS, TICK_DEFAULT, JITTER_S, READ_COUNT,
  READ_TOLERANCE_CM, acceleration, positionAt, runDuration, standardNormal, markCount, makeRun,
  roundTenth, marksToRead, cartCm, NUMBER_RE, parseAngle, parseReading, checkReadings, missText,
  tickText, TABLE_HEADER, tableRows, buildTsv };`)();

let failures = 0, passes = 0;
function check(name, ok, detail = "") {
  if (ok) { passes++; return; }
  failures++;
  console.log("FAIL: " + name + (detail !== "" ? "  (" + detail + ")" : ""));
}
function section(name) { console.log("-- " + name); }

// A seeded 32-bit linear congruential generator (Numerical Recipes constants), uniform on [0, 1).
function lcg(seed) {
  let s = seed >>> 0;
  return () => { s = (Math.imul(1664525, s) + 1013904223) >>> 0; return s / 4294967296; };
}
const seededNormal = (seed) => { const r = lcg(seed); return () => core.standardNormal(r); };
const constant = (z) => () => z;
const near = (a, b, tol) => Math.abs(a - b) <= tol;
const angles = Array.from({ length: core.ANGLE_MAX - core.ANGLE_MIN + 1 }, (_, i) => core.ANGLE_MIN + i);
const mean = (xs) => xs.reduce((a, b) => a + b, 0) / xs.length;
const sd = (xs) => { const m = mean(xs); return Math.sqrt(xs.reduce((a, x) => a + (x - m) ** 2, 0) / (xs.length - 1)); };

// ---------------------------------------------------------------------------
section("1. constants");
check("G is 9.81", core.G === 9.81);
check("track is 1.2 m", core.TRACK_M === 1.2);
check("angles 2 to 80", core.ANGLE_MIN === 2 && core.ANGLE_MAX === 80);
check("ticks exactly [0.05, 0.1, 0.2, 0.5]", JSON.stringify(core.TICKS) === "[0.05,0.1,0.2,0.5]");
check("jitter 0.005 s", core.JITTER_S === 0.005);
check("three marks to read", core.READ_COUNT === 3);
check("tolerance 1 cm", core.READ_TOLERANCE_CM === 1);

// ---------------------------------------------------------------------------
section("2. hand-computed");
check("acceleration(30) is 4.905", near(core.acceleration(30), 4.905, 1e-12), core.acceleration(30));
check("positionAt(4.905, 0.4) is 0.3924 (to 1e-12)", near(core.positionAt(4.905, 0.4), 0.3924, 1e-12), core.positionAt(4.905, 0.4));
check("runDuration(2) rounds to 2.65", core.runDuration(2).toFixed(2) === "2.65", core.runDuration(2));
const longest = Math.max(...angles.map(core.runDuration));
check("the longest run is at 2 degrees and under 5 s", longest === core.runDuration(2) && longest < 5, longest);
for (const [angle, want] of [[6, "1.53"], [7, "1.42"], [20, "0.85"], [40, "0.62"], [41, "0.61"], [80, "0.50"]]) {
  check(`runDuration(${angle}) rounds to ${want}`, core.runDuration(angle).toFixed(2) === want, core.runDuration(angle));
}

// ---------------------------------------------------------------------------
section("3. mark counts");
const TABLE = { 2: [52, 26, 13, 5], 6: [30, 15, 7, 3], 7: [28, 14, 7, 2], 20: [16, 8, 4, 1],
  40: [12, 6, 3, 1], 41: [11, 5, 2, 1], 80: [9, 4, 2, 0] };
for (const [angle, counts] of Object.entries(TABLE)) {
  core.TICKS.forEach((tick, i) => {
    const n = core.markCount(Number(angle), tick);
    check(`markCount(${angle}, ${tick}) is ${counts[i]}`, n === counts[i], n);
  });
}
let shapeBad = [];
for (const angle of angles) for (const tick of core.TICKS) for (const z of [0, 3, -3]) {
  const r = core.makeRun(angle, tick, constant(z));
  const n = core.markCount(angle, tick);
  const ok = r.marks.length === n + 1 && r.marks.every((m, i) => m.k === i && m.time === i * tick);
  if (!ok) shapeBad.push(`${angle}/${tick}/${z}`);
}
check("every run makes markCount + 1 marks, numbered 0 up, times k x tick", shapeBad.length === 0, shapeBad.slice(0, 5).join(" "));
const largestWithThree = core.TICKS.map((tick) => Math.max(...angles.filter((a) => core.markCount(a, tick) >= 3)));
check("largest angle with three marks is 80, 80, 40, 6 by tick", JSON.stringify(largestWithThree) === "[80,80,40,6]", largestWithThree);

// ---------------------------------------------------------------------------
section("4. the end of the track");
let largestCm = -Infinity, release0 = true;
for (const angle of angles) for (const tick of core.TICKS) {
  const r = core.makeRun(angle, tick, constant(3));
  for (const m of r.marks) largestCm = Math.max(largestCm, m.cm);
  if (!(r.marks[0].cm === 0 && r.marks[0].time === 0 && r.marks[0].madeAt === 0)) release0 = false;
}
check("no mark past 120 cm", largestCm <= 120, largestCm);
check("largest mark is 119.9", largestCm === 119.9, largestCm);
check("mark 0 is 0 exactly", release0);

// ---------------------------------------------------------------------------
section("5. jitter");
{
  const r = core.makeRun(10, 0.1, constant(10));
  check("a draw of 10 is held to 3", r.marks.slice(1).every((m) => near(m.madeAt, m.k * 0.1 + 0.015, 1e-12)),
    r.marks[1].madeAt - r.marks[1].time);
  const normal = seededNormal(12345);
  const diffs = [];
  while (diffs.length < 20000) {
    const run = core.makeRun(2, 0.05, normal);
    for (const m of run.marks.slice(1)) { if (diffs.length < 20000) diffs.push(m.madeAt - m.time); }
  }
  const m = mean(diffs), s = sd(diffs);
  console.log(`   20000 marks: mean ${m.toExponential(2)} s, sd ${s.toFixed(5)} s`);
  check("mean of madeAt - time within 0.0002 s of 0", Math.abs(m) < 0.0002, m);
  check("sd of madeAt - time within 3% of 0.005", Math.abs(s - 0.005) / 0.005 < 0.03, s);
}

// ---------------------------------------------------------------------------
section("6. the three marks");
{
  const r = core.makeRun(10, 0.1, constant(0));
  const n = r.marks.length - 1;
  check("marksToRead is the last three k", JSON.stringify(core.marksToRead(r)) === JSON.stringify([n - 2, n - 1, n]), core.marksToRead(r));
  check("80 degrees at 0.5 s reads none", core.marksToRead(core.makeRun(80, 0.5, constant(0))).length === 0);
  check("80 degrees at 0.2 s reads none", core.marksToRead(core.makeRun(80, 0.2, constant(0))).length === 0);
  let minGap = Infinity, minPlain = Infinity, where = "";
  for (const angle of angles) for (const tick of core.TICKS) {
    const n = core.markCount(angle, tick);
    if (n < core.READ_COUNT) continue;
    const a = core.acceleration(angle);
    for (let k = n - 2; k < n; k++) {
      const gap = 100 * (core.positionAt(a, (k + 1) * tick - 3 * core.JITTER_S) - core.positionAt(a, k * tick + 3 * core.JITTER_S));
      if (gap < minGap) { minGap = gap; where = `${angle} deg, ${tick} s, marks ${k} and ${k + 1}`; }
      minPlain = Math.min(minPlain, 100 * (core.positionAt(a, (k + 1) * tick) - core.positionAt(a, k * tick)));
    }
  }
  console.log(`   smallest gap with the worst jitter: ${minGap.toFixed(4)} cm at ${where}`);
  check("read marks at least 1.72 cm apart under the worst jitter (the minimum is 1.729)", minGap >= 1.72 && minGap.toFixed(3) === "1.729", minGap);
  check("read marks at least 4.32 cm apart before jitter", minPlain.toFixed(2) === "4.32", minPlain);
  check("the worst gap is wider than the tolerance, so a reading cannot match the wrong mark", minGap > core.READ_TOLERANCE_CM);
}

// ---------------------------------------------------------------------------
section("7. spreads (seeded, 4000 runs each)");
// a is twice the slope of position (m) against time squared (s^2), least squares with an
// intercept, over every mark of the run including the release, as a student would fit the table.
function fitA(run) {
  const xs = run.marks.map((m) => m.time * m.time), ys = run.marks.map((m) => m.cm / 100);
  const mx = mean(xs), my = mean(ys);
  let sxy = 0, sxx = 0;
  for (let i = 0; i < xs.length; i++) { sxy += (xs[i] - mx) * (ys[i] - my); sxx += (xs[i] - mx) ** 2; }
  return 2 * sxy / sxx;
}
{
  const normal = seededNormal(2026);
  for (const [angle, tick, claim, lastClaim] of [[5, 0.2, 0.0047, 0.67], [20, 0.1, 0.0096, 1.35], [40, 0.1, 0.0139, 1.90], [80, 0.05, 0.0159, 2.16]]) {
    const as = [], lasts = [];
    for (let i = 0; i < 4000; i++) { const r = core.makeRun(angle, tick, normal); as.push(fitA(r)); lasts.push(r.marks.at(-1).cm); }
    check(`${angle} deg, ${tick} s: spread of the last mark within 15% of ${lastClaim} cm`, Math.abs(sd(lasts) - lastClaim) / lastClaim < 0.15, sd(lasts));
    const truth = core.G * Math.sin(angle * Math.PI / 180);
    const spread = sd(as) / mean(as), bias = mean(as) / truth - 1;
    console.log(`   ${angle} deg, ${tick} s: spread of a ${(100 * spread).toFixed(3)}% (spec ${(100 * claim).toFixed(2)}%), bias ${(100 * bias).toFixed(3)}%`);
    check(`${angle} deg, ${tick} s: spread of a within 15% of ${100 * claim}%`, Math.abs(spread - claim) / claim < 0.15, spread);
    check(`${angle} deg, ${tick} s: mean of a within 0.05% of g sin(angle)`, Math.abs(bias) < 0.0005, bias);
  }
  // g: the slope of a against sin(angle), least squares with an intercept, five runs per group.
  for (const [set, claim] of [
    [[[5, 0.2], [20, 0.1], [40, 0.1], [60, 0.05], [80, 0.05]], 0.129],
    [[[2, 0.1], [4, 0.1], [6, 0.1], [8, 0.1], [10, 0.1]], 0.062],
    [[[10, 0.1], [30, 0.1], [50, 0.1], [65, 0.1], [80, 0.1]], 0.192]]) {
    const xs = set.map(([angle]) => Math.sin(angle * Math.PI / 180)), mx = mean(xs);
    const sxx = xs.reduce((s, x) => s + (x - mx) ** 2, 0);
    const gs = [];
    for (let i = 0; i < 4000; i++) {
      const ys = set.map(([angle, tick]) => fitA(core.makeRun(angle, tick, normal))), my = mean(ys);
      gs.push(xs.reduce((s, x, j) => s + (x - mx) * (ys[j] - my), 0) / sxx);
    }
    const name = set.map(([angle]) => angle).join(", ");
    console.log(`   angles ${name}: g sd ${sd(gs).toFixed(4)}, mean ${mean(gs).toFixed(4)}`);
    check(`angles ${name}: sd of g within 15% of ${claim}`, Math.abs(sd(gs) - claim) / claim < 0.15, sd(gs));
    check(`angles ${name}: mean of g within 0.02 of 9.81`, Math.abs(mean(gs) - 9.81) < 0.02, mean(gs));
  }
}

// ---------------------------------------------------------------------------
section("8. reading check");
{
  const r = core.makeRun(10, 0.1, constant(0));
  const ks = core.marksToRead(r);
  const exact = ks.map((k) => r.marks[k].cm);
  let c = core.checkReadings(r, exact);
  check("exact readings pass with largest 0", c.ok && c.largest === 0, JSON.stringify(c));
  check("exact readings report less than 0.1 cm", core.missText(c.largest) === "less than 0.1 cm", core.missText(c.largest));
  c = core.checkReadings(r, [exact[0] + 0.3, exact[1], exact[2]]);
  check("one reading 0.3 off passes with 0.3 cm", c.ok && core.missText(c.largest) === "0.3 cm", JSON.stringify(c));
  c = core.checkReadings(r, [exact[0], exact[1] - 1.0, exact[2]]);
  check("exactly 1.0 off passes", c.ok, JSON.stringify(c));
  c = core.checkReadings(r, [exact[0], exact[1] + 1.04, exact[2]]);
  check("1.04 off fails, though it reports as 1.0 cm", !c.ok && core.missText(c.largest) === "1.0 cm", JSON.stringify(c));
  c = core.checkReadings(r, [exact[0], exact[1], exact[2] + 1.1]);
  check("1.1 off fails and names that mark only", !c.ok && JSON.stringify(c.off) === JSON.stringify([ks[2]]), JSON.stringify(c));
  c = core.checkReadings(r, [exact[0] - 2, exact[1] + 5, exact[2]]);
  check("two off names both", !c.ok && JSON.stringify(c.off) === JSON.stringify([ks[0], ks[1]]), JSON.stringify(c));
}

// ---------------------------------------------------------------------------
section("9. parsing");
for (const [text, value] of [["2", 2], ["80", 80], [" 45 ", 45]]) {
  const p = core.parseAngle(text);
  check(`angle ${JSON.stringify(text)} accepted as ${value}`, p.ok && p.value === value, JSON.stringify(p));
}
for (const text of ["", "1", "81", "12.5", "abc", "-5", "1e1"]) {
  const p = core.parseAngle(text);
  check(`angle ${JSON.stringify(text)} rejected with a message`, !p.ok && typeof p.message === "string" && p.message.length > 0, JSON.stringify(p));
}
for (const [text, value] of [["43.2", 43.2], ["43,2", 43.2], ["0", 0], ["120", 120], [".5", 0.5]]) {
  const p = core.parseReading(text);
  check(`reading ${JSON.stringify(text)} accepted as ${value}`, p.ok && p.value === value, JSON.stringify(p));
}
for (const text of ["", "abc", "-1", "120.1", "1e2", "4 3"]) {
  const p = core.parseReading(text);
  check(`reading ${JSON.stringify(text)} rejected with a message`, !p.ok && typeof p.message === "string" && p.message.length > 0, JSON.stringify(p));
}

// ---------------------------------------------------------------------------
section("10. tick text");
check("43.2", core.tickText(43.2) === "between the 43 and 44 cm ticks, 2 tenths of the way along", core.tickText(43.2));
check("43.1", core.tickText(43.1) === "between the 43 and 44 cm ticks, 1 tenth of the way along", core.tickText(43.1));
check("43", core.tickText(43) === "on the 43 cm tick", core.tickText(43));
check("0.4", core.tickText(0.4) === "between the 0 and 1 cm ticks, 4 tenths of the way along", core.tickText(0.4));

// ---------------------------------------------------------------------------
section("11. table");
{
  const tsv = core.buildTsv(core.makeRun(30, 0.2, constant(0)));
  const want = ["Angle (deg)\tMark\tTime (s)\tPosition (cm)", "30\t0\t0.00\t0.0", "30\t1\t0.20\t9.8",
    "30\t2\t0.40\t39.2", "30\t3\t0.60\t88.3"].map((l) => l + "\r\n").join("");
  check("copied text is exact", tsv === want, JSON.stringify(tsv));
  check("copied text is plain ASCII", /^[\x09\x0a\x0d\x20-\x7e]*$/.test(tsv));
  check("no field starts with = or @", tsv.split("\r\n").every((l) => l.split("\t").every((f) => !/^[=@]/.test(f))));
}

// ---------------------------------------------------------------------------
section("12. static checks on shipped files");
const EM = String.fromCharCode(0x2014);
for (const name of ["index.html", "test.mjs"]) {
  const text = read(name);
  check(`${name} has no em dash`, !text.includes(EM) && (name === "test.mjs" || !/&mdash;|&#8212;|&#x2014;/i.test(text)));
}
check("index.html makes no network references", !/https?:\/\//i.test(html) && !/\bfetch\s*\(|XMLHttpRequest|WebSocket|EventSource|sendBeacon|<link[^>]+stylesheet|<script[^>]+src=/i.test(html));
check("index.html persists nothing", !/localStorage|sessionStorage|indexedDB|document\.cookie/i.test(html));
check("index.html has a CSP that blocks network access", /Content-Security-Policy" content="default-src 'none'/.test(html));
check("index.html has noindex", /<meta name="robots" content="noindex">/.test(html));
check("index.html title is Cart on a Track", /<title>Cart on a Track<\/title>/.test(html));
check("index.html embeds Open Sans", /@font-face\s*\{[^}]*font-family:\s*"Open Sans"/.test(html) && /font-src data:/.test(html));
check("footer attribution present", html.includes("Oregon State University, Department of Physics"));
check("About panel is a native disclosure", /<details class="about[^"]*">\s*<summary>About<\/summary>/.test(html));
// What the page can show: the file without embedded data and without the CORE block, so the
// messages the script writes are read too.
const shown = html.replace(/data:[^"')\s]+/g, "data:").replace(block[0], "").toLowerCase();
for (const word of ["9.8", "m/s", "velocity", "speed", "acceleration", "uncertainty"]) {
  check(`the page never shows ${JSON.stringify(word)}`, !shown.includes(word));
}
// Nothing outside the CORE block reads g or a run's acceleration, so no message can carry them.
check("the page script never reads g or a run's acceleration", !/\brun\.a\b|\bG\b|\bacceleration\s*\(/.test(html.replace(block[0], "")));
// LEDGER 52: the page does not say which lab it serves.
check("the page names no course or lab", !/\bph ?21\d|\blab \d/i.test(shown));

// ---------------------------------------------------------------------------
console.log(`\n${passes} passed, ${failures} failed`);
process.exit(failures ? 1 : 0);
