// test.mjs: checks for the script-drawn figures. No dependencies.
// Run from this folder: node test.mjs
// Not run by CI: the verify job only runs sims/*/test.mjs. Run it by hand before a commit here.

import { readFileSync } from "node:fs";
import { dirname, join } from "node:path";
import { fileURLToPath } from "node:url";
import * as m from "./make.mjs";

const here = dirname(fileURLToPath(import.meta.url));
let failures = 0, passes = 0;
function check(name, ok, detail = "") {
  if (ok) { passes++; return; }
  failures++;
  console.log("FAIL: " + name + (detail !== "" ? "  (" + detail + ")" : ""));
}
const section = (name) => console.log("-- " + name);
const near = (a, b, tol) => Math.abs(a - b) <= tol;

// ---------------------------------------------------------------------------
section("1. the files on disk are what the script draws");
for (const [name, draw] of Object.entries(m.FILES)) {
  let disk = null;
  try { disk = readFileSync(join(here, name), "utf8"); } catch { /* missing */ }
  check(name + " matches make.mjs (run node make.mjs)", disk === draw());
}

// ---------------------------------------------------------------------------
section("2. linearization figure");
const data = m.tileData();
check("five tiles", data.length === 5);
check("the new column is the side squared", data.every((d) => d.sq === d.side * d.side));
const raw = m.linfit(data.map((d) => d.side), data.map((d) => d.mass));
const lin = m.linfit(data.map((d) => d.sq), data.map((d) => d.mass));
check("against side squared the slope is the made-up constant within 2%", near(lin.slope, m.TILE.K, 0.02 * m.TILE.K), lin.slope);
check("against side squared R squared is above 0.995", lin.r2 > 0.995, lin.r2);
check("against side a straight line fits worse", raw.r2 < lin.r2 - 0.03, `${raw.r2} vs ${lin.r2}`);
check("the straight line's intercept is within 1 g of zero", Math.abs(lin.intercept) < 1, lin.intercept);
check("four steps, and the description carries all of them", m.LIN_STEPS.length === 4 && m.LIN_STEPS.every((t) => m.linearizeAnimated().includes(t.replace(/&/g, "&amp;"))));
// The points travel different distances: that is the difference between a power and a zoom.
const moves = [...m.linearizeAnimated().matchAll(/--dx:(-?[\d.]+)px/g)].map((x) => Number(x[1]));
check("five points move", moves.length === 5, moves.join(" "));
// Corrected after critique.md (M-H2): the moves are symmetric about the middle of the axis, so the
// first claim made here, that each point moves by its own amount, was false.
check("the moves are not all equal, and the caption does not say each differs", new Set(moves.map((v) => v.toFixed(1))).size > 1 && new Set(moves.map((v) => v.toFixed(1))).size < moves.length && !m.LIN_STEPS.join(" ").includes("its own amount") && !m.linearizeAnimated().includes("its own amount"), moves.join(" "));
check("even spacing before, widening spacing after", (() => { const d = m.tileData(); const gaps = (k) => d.slice(1).map((p, i) => p[k] - d[i][k]); return gaps("side").every((g) => g === 2) && gaps("sq").every((g, i, a) => i === 0 || g > a[i - 1]); })());
check("no two neighbours share a ratio of new to old position (not a zoom)", (() => {
  const ratios = data.map((d) => (d.sq / 100) / (d.side / 10));
  return new Set(ratios.map((r) => r.toFixed(3))).size === ratios.length;
})());

// ---------------------------------------------------------------------------
section("3. cathode ray tube figure");
const acc = m.crtAccelerations(), f = m.crtFlight({ ...m.CRT, ...acc });
check("the flight lasts FLIGHT_S", near(f.total, m.CRT.FLIGHT_S, 1e-9), f.total);
check("the rise inside region 2 is RISE2", near(f.rise2, m.CRT.RISE2, 1e-9), f.rise2);
check("hand-computed: deflection is 127.5 picture units", near(f.deflection, 127.5, 1e-9), f.deflection);
const base = { L1: 0.02, L2: 0.03, L3: 0.2, aA: 5e15, aD: 2e14 };
const d0 = m.crtFlight(base).deflection;
check("doubling the sideways push doubles the deflection", near(m.crtFlight({ ...base, aD: 2 * base.aD }).deflection, 2 * d0, 1e-12 * d0));
check("doubling the forward push halves the deflection", near(m.crtFlight({ ...base, aA: 2 * base.aA }).deflection, d0 / 2, 1e-12 * d0));
check("closed form: aD L2 (L2/2 + L3) / (2 aA L1)", near(d0, base.aD * base.L2 * (base.L2 / 2 + base.L3) / (2 * base.aA * base.L1), 1e-12 * d0), d0);
// The path is continuous, and so is its slope, where the regions meet.
const eps = 1e-6;
for (const [name, t] of [["1 to 2", f.t1], ["2 to 3", f.t1 + f.t2]]) {
  const a = m.crtPosition(t - eps), b = m.crtPosition(t + eps), p0 = m.crtPosition(t - 2 * eps), p1 = m.crtPosition(t + 2 * eps);
  check(`position is continuous from region ${name}`, near(a.x, b.x, 1e-3) && near(a.y, b.y, 1e-3));
  check(`velocity is continuous from region ${name}`, near((a.x - p0.x) / eps, (p1.x - b.x) / eps, 0.01) && near((a.y - p0.y) / eps, (p1.y - b.y) / eps, 0.01));
}
const end = m.crtPosition(f.total);
check("the electron ends on the screen", near(end.x, m.CRT.X0 + m.CRT.L1 + m.CRT.L2 + m.CRT.L3, 1e-9) && near(end.y, m.CRT.Y0 - 127.5, 1e-9), `${end.x}, ${end.y}`);
check("in region 1 it never leaves the axis", [0.1, 0.5, 0.9].every((u) => m.crtPosition(u * f.t1).y === m.CRT.Y0));
check("the still has STROBE + 1 dots", (m.crtStill().match(/<circle/g) || []).length === m.CRT_STROBE + 1);
check("the animation has KEYS + 1 keyframes and BEAM electrons",
  (m.crtAnimated().match(/%\{transform/g) || []).length === m.CRT_KEYS + 1 && (m.crtAnimated().match(/class="crt-e"/g) || []).length === m.CRT_BEAM);

// ---------------------------------------------------------------------------
section("4. agreement figure");
const [p1, p2, p3] = m.AGREE.panels;
check("panel 1: the bars do not overlap", !m.overlap(p1.pts[0][0], p1.pts[0][1], p1.pts[1][0], p1.pts[1][1]));
check("panel 2: the same values, and the bars overlap", p2.pts[0][0] === p1.pts[0][0] && p2.pts[1][0] === p1.pts[1][0] && m.overlap(p2.pts[0][0], p2.pts[0][1], p2.pts[1][0], p2.pts[1][1]));
check("panel 3: C misses the prediction, D reaches it", !m.reaches(p3.pts[0][0], p3.pts[0][1], p3.expected) && m.reaches(p3.pts[1][0], p3.pts[1][1], p3.expected));
check("touching bars count as overlap", m.overlap(1, 0.5, 2, 0.5) && !m.overlap(1, 0.49, 2, 0.5));

// ---------------------------------------------------------------------------
section("5. static properties");
const page = m.loopsPage();
check("the page has no script", !/<script/i.test(page));
check("the page loads nothing from the network", !/(src|href)\s*=\s*["']https?:/i.test(page) && !/url\(\s*["']?https?:/i.test(page));
check("the policy allows styles only", page.includes(`content="default-src 'none'; style-src 'unsafe-inline'; base-uri 'none'; form-action 'none'"`));
check("each animated figure has a Play checkbox with a label", (page.match(/class="play"/g) || []).length === 2 && (page.match(/<label for="play-/g) || []).length === 2);
check("the animation is hidden until Play is ticked, and never printed",
  page.includes(".anim { display: none; }") && page.includes(".play:checked ~ .anim { display: block; }") && page.includes("@media print { .anim { display: none !important; }"));
for (const [name, draw] of Object.entries(m.FILES)) {
  if (!name.endsWith(".svg")) continue;
  const svg = draw();
  check(name + " has a title and a description", /<title id=/.test(svg) && /<desc id=/.test(svg) && /role="img"/.test(svg));
  check(name + " has no script and no outside reference", !/<script/i.test(svg) && !/href\s*=\s*["']https?:/i.test(svg));
  check(name + " has no em dash", !svg.includes("\u2014"));
  const ids = [...svg.matchAll(/ id="([^"]+)"/g)].map((x) => x[1]);
  check(name + " ids are unique", new Set(ids).size === ids.length);
}
const allIds = [...page.matchAll(/ id="([^"]+)"/g)].map((x) => x[1]);
check("ids are unique across the page", new Set(allIds).size === allIds.length, allIds.filter((x, i) => allIds.indexOf(x) !== i).join(" "));
const keyframes = [...page.matchAll(/@keyframes ([\w-]+)/g)].map((x) => x[1]);
check("keyframe names are unique and prefixed by figure", new Set(keyframes).size === keyframes.length && keyframes.every((k) => /^(lin|crt)-/.test(k)));

console.log(`\n${passes} passed, ${failures} failed`);
process.exit(failures ? 1 : 0);
