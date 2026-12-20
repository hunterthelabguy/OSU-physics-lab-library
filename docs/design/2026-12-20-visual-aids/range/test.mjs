// test.mjs: checks for the How Wide a Range? page. No dependencies.
// Run from this folder: node test.mjs
// Not run by CI: the verify job only runs sims/*/test.mjs. Run it by hand before a commit here.

import { readFileSync } from "node:fs";
import { dirname, join } from "node:path";
import { fileURLToPath } from "node:url";

const here = dirname(fileURLToPath(import.meta.url));
const html = readFileSync(join(here, "index.html"), "utf8");
const block = html.match(/\/\/ BEGIN CORE[^\n]*\n([\s\S]*?)\/\/ END CORE/);
if (!block) { console.error("FAIL: no CORE block found in index.html"); process.exit(1); }
const core = new Function(block[1] + `
return { X_LOW, X_HIGH, MIN_WIDTH, N_MIN, N_MAX, N_DEFAULT, LO_DEFAULT, HI_DEFAULT, SCATTER_REL, SCATTER_ABS, RULES,
  settings, standardNormal, measure, linfit, analyse, parseX, problemWith, plusMinus, statText, niceStep, plotSvg,
  tableHtml, outcomeText, scoreText };`)();

let failures = 0, passes = 0;
function check(name, ok, detail = "") {
  if (ok) { passes++; return; }
  failures++;
  console.log("FAIL: " + name + (detail !== "" ? "  (" + detail + ")" : ""));
}
const section = (name) => console.log("-- " + name);
const near = (a, b, tol) => Math.abs(a - b) <= tol;
// A seeded 32-bit linear congruential generator (Numerical Recipes constants), uniform on [0, 1).
function lcg(seed) {
  let s = seed >>> 0;
  return () => { s = (Math.imul(1664525, s) + 1013904223) >>> 0; return s / 4294967296; };
}

// ---------------------------------------------------------------------------
section("1. constants");
check("x from 5 to 100, at least 5 wide", core.X_LOW === 5 && core.X_HIGH === 100 && core.MIN_WIDTH === 5);
check("3 to 8 settings, 5 to start", core.N_MIN === 3 && core.N_MAX === 8 && core.N_DEFAULT === 5);
check("the page opens on 60 to 100", core.LO_DEFAULT === 60 && core.HI_DEFAULT === 100);
check("scatter is 3% plus 0.3", core.SCATTER_REL === 0.03 && core.SCATTER_ABS === 0.3);
check("both rules give 100 at x = 100", core.RULES.line.f(100) === 100 && core.RULES.root.f(100) === 100);
check("rule B's square is proportional to x", near(core.RULES.root.f(36) ** 2 / 36, core.RULES.root.f(81) ** 2 / 81, 1e-9));

// ---------------------------------------------------------------------------
section("2. hand-computed");
check("settings(60, 100, 5) is 60, 70, 80, 90, 100", JSON.stringify(core.settings(60, 100, 5)) === "[60,70,80,90,100]");
check("settings(5, 100, 3) is 5, 52.5, 100", JSON.stringify(core.settings(5, 100, 3)) === "[5,52.5,100]");
const exact = core.linfit([1, 2, 3, 4], [3, 5, 7, 9]);
check("a fit to y = 2x + 1 returns slope 2, intercept 1, R squared 1", near(exact.slope, 2, 1e-12) && near(exact.intercept, 1, 1e-12) && near(exact.r2, 1, 1e-12));
const known = core.linfit([1, 2, 3], [2, 2, 5]);
// By hand: mean x 2, mean y 3, Sxx 2, Sxy 3, slope 1.5, intercept 0; SSE 1.5, Syy 6, R squared 0.75;
// s = sqrt(1.5), intercept uncertainty s * sqrt(1/3 + 4/2) = sqrt(3.5).
check("a three-point fit matches the hand calculation", near(known.slope, 1.5, 1e-12) && near(known.intercept, 0, 1e-12) && near(known.r2, 0.75, 1e-12) && near(known.seIntercept, Math.sqrt(3.5), 1e-12), JSON.stringify(known));
check("with no scatter, rule A is a line through zero", (() => { const xs = core.settings(20, 100, 5); const f = core.linfit(xs, xs.map(core.RULES.line.f)); return near(f.intercept, 0, 1e-9) && near(f.r2, 1, 1e-12); })());
check("with no scatter, rule B's square is a line through zero", (() => { const xs = core.settings(20, 100, 5); const f = core.linfit(xs, xs.map((x) => core.RULES.root.f(x) ** 2)); return near(f.intercept, 0, 1e-9) && near(f.r2, 1, 1e-12); })());

// ---------------------------------------------------------------------------
section("3. the scatter");
{
  const rand = lcg(4242), zs = Array.from({ length: 20000 }, () => core.standardNormal(rand));
  const mean = zs.reduce((a, b) => a + b, 0) / zs.length, sd = Math.sqrt(zs.reduce((a, z) => a + (z - mean) ** 2, 0) / (zs.length - 1));
  check("standardNormal has mean 0 and spread 1 (20000 draws)", near(mean, 0, 0.03) && near(sd, 1, 0.03), `${mean} ${sd}`);
  const ys = Array.from({ length: 5000 }, () => core.measure("line", [50], rand)[0]);
  const my = ys.reduce((a, b) => a + b, 0) / ys.length, sy = Math.sqrt(ys.reduce((a, y) => a + (y - my) ** 2, 0) / (ys.length - 1));
  check("readings at x = 50 under rule A centre on 50 with spread 1.8", near(my, 50, 0.1) && near(sy, 0.03 * 50 + 0.3, 0.1), `${my} ${sy}`);
  check("readings are to a tenth", ys.every((y) => near(y * 10, Math.round(y * 10), 1e-9)));
  check("no reading is negative, even at the lowest x (5000 draws each rule)",
    ["line", "root"].every((r) => Array.from({ length: 5000 }, () => core.measure(r, [core.X_LOW], rand)[0]).every((y) => y > 0)));
}

// ---------------------------------------------------------------------------
section("4. what the range does (2000 seeded machines per case, 5 settings)");
// For each case: how often the wrong rule's graph has R squared of 0.95 or more, how often the
// right rule's graph has the higher R squared, and how often the wrong graph's line meets x = 0
// within two uncertainties of zero.
function survey(lo, hi, rule) {
  const N = 2000, out = { wrongHigh: 0, rightBetter: 0, wrongThroughZero: 0 };
  for (let k = 0; k < N; k++) {
    const xs = core.settings(lo, hi, 5), a = core.analyse(xs, core.measure(rule, xs, lcg(1000 + k)));
    const right = rule === "line" ? a.direct : a.squared, wrong = rule === "line" ? a.squared : a.direct;
    if (wrong.r2 >= 0.95) out.wrongHigh++;
    if (right.r2 > wrong.r2) out.rightBetter++;
    if (Math.abs(wrong.intercept) <= 2 * wrong.seIntercept) out.wrongThroughZero++;
  }
  for (const k of Object.keys(out)) out[k] /= N;
  return out;
}
for (const rule of ["line", "root"]) {
  const narrow = survey(80, 100, rule), start = survey(60, 100, rule), wide = survey(5, 100, rule);
  check(`${rule}, 80 to 100: the higher R squared picks the right rule no better than 65% of the time`, narrow.rightBetter > 0.4 && narrow.rightBetter < 0.65, narrow.rightBetter);
  check(`${rule}, 80 to 100: the wrong line passes within two uncertainties of zero at least 20% of the time`, narrow.wrongThroughZero > 0.2, narrow.wrongThroughZero);
  check(`${rule}, 60 to 100: the wrong graph still reaches R squared 0.95 over a third of the time`, start.wrongHigh > 0.35, start.wrongHigh);
  check(`${rule}, 60 to 100: but the wrong line misses zero in over 98% of machines`, start.wrongThroughZero < 0.02, start.wrongThroughZero);
  check(`${rule}, 5 to 100: the right graph has the higher R squared in over 97% of machines`, wide.rightBetter > 0.97, wide.rightBetter);
}

// ---------------------------------------------------------------------------
section("5. typing and messages");
check("parseX reads 60, 7.5 and padded 100", core.parseX("60") === 60 && core.parseX("7.5") === 7.5 && core.parseX(" 100 ") === 100);
check("parseX refuses words, signs, exponents and blanks", ["", "abc", "-5", "1e2", "5.", ".5", "5,0"].every((t) => core.parseX(t) === null));
check("a usable range has no problem", core.problemWith(60, 100) === "" && core.problemWith(5, 10) === "");
check("a missing number", core.problemWith(null, 100) === "Type a number for the lowest and the highest x.");
check("outside the machine's range", core.problemWith(2, 100) === "The machine only accepts x from 5 to 100." && core.problemWith(60, 120) === "The machine only accepts x from 5 to 100.");
check("too narrow, or backwards", core.problemWith(60, 62).startsWith("The highest x must be at least 5 more") && core.problemWith(80, 60) !== "");
check("plusMinus rounds the value to the uncertainty's first figure", core.plusMinus(47.3, 4.2) === "47 ± 4" && core.plusMinus(412, 638) === "400 ± 600" && core.plusMinus(0.412, 0.038) === "0.41 ± 0.04", [core.plusMinus(47.3, 4.2), core.plusMinus(412, 638), core.plusMinus(0.412, 0.038)].join(" | "));
check("statText", core.statText({ r2: 0.9794, intercept: 47.3, seIntercept: 4.2 }) === "R² = 0.979. The line meets x = 0 at 47 ± 4.");
check("outcome: right", core.outcomeText("root", "root") === "Yes. This machine follows Rule B: y squared is proportional to x.");
check("outcome: wrong", core.outcomeText("root", "line") === "No. This machine follows Rule A: y is proportional to x.");
check("outcome: cannot tell reveals nothing", core.outcomeText("none", "line") === "Then change where you measure, and measure again." && core.outcomeText("none", "root") === core.outcomeText("none", "line"));
check("score", core.scoreText(0, 0) === "" && core.scoreText(2, 3) === "Machines identified: 2 of 3.");

// ---------------------------------------------------------------------------
section("6. the picture and the table");
{
  const xs = core.settings(60, 100, 5), ys = core.measure("root", xs, lcg(7)), a = core.analyse(xs, ys);
  const svg = core.plotSvg("y against x", "y", xs, ys, a.direct);
  check("five data points and one open circle at x = 0", (svg.match(/fill="#D73F09"/g) || []).length === 5 && (svg.match(/<circle[^>]*fill="#fff"/g) || []).length === 1);
  check("the x axis is labelled 0 to 100 whatever was measured", [0, 20, 40, 60, 80, 100].every((v) => svg.includes(`text-anchor="middle">${v}</text>`)));
  check("the label says what was measured and repeats the numbers", svg.includes("5 points from x = 60 to x = 100") && svg.includes(core.statText(a.direct)));
  check("no bad number in either picture", !/NaN|Infinity|undefined/.test(svg + core.plotSvg("y squared against x", "y²", xs, ys.map((y) => y * y), a.squared)));
  const steep = core.linfit([80, 90, 100], [6400, 8100, 10000]);
  check("a line that meets x = 0 below zero still draws", !/NaN|Infinity|undefined/.test(core.plotSvg("t", "y²", [80, 90, 100], [6400, 8100, 10000], steep)) && steep.intercept < 0);
  const table = core.tableHtml(xs, ys);
  check("the table has a caption, three headed columns and five rows", table.includes("<caption") && (table.match(/scope="col"/g) || []).length === 3 && (table.match(/<tr><td>/g) || []).length === 5);
}

// ---------------------------------------------------------------------------
section("7. static properties");
check("loads nothing from the network", !/(src|href)\s*=\s*["']https?:/i.test(html) && !/url\(\s*["']?https?:/i.test(html));
check("the policy is the sims' policy", html.includes(`default-src 'none'; script-src 'unsafe-inline'; style-src 'unsafe-inline'; img-src data:; font-src data:; base-uri 'none'; form-action 'none'`));
check("stores nothing", !/localStorage|sessionStorage|indexedDB|document\.cookie/.test(html));
check("no em dash", !html.includes("\u2014"));
check("the rule is never written into the page before Check", !/data-rule|title="Rule/.test(html));
check("one h1; every input has a label; the choices have a legend", (html.match(/<h1/g) || []).length === 1 && ["lo", "hi", "n"].every((id) => html.includes(`<label for="${id}">`)) && html.includes("<legend>"));
check("problems are announced, and the outcome is a status region", html.includes('id="problem" role="alert"') && html.includes('id="outcome" role="status" aria-live="polite"'));

console.log(`\n${passes} passed, ${failures} failed`);
process.exit(failures ? 1 : 0);
