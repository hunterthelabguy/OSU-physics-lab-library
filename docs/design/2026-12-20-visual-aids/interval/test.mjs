// test.mjs: checks for the Push an Interval Through a Formula page. No dependencies.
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
return { DX, X_MIN, X_MAX, X_STEP, X_DEFAULT, FORMULAS, FORMULA_DEFAULT, evaluate, pushInterval, sig, percent,
  growthText, plotSvg, niceStep, rowsHtml };`)();

let failures = 0, passes = 0;
function check(name, ok, detail = "") {
  if (ok) { passes++; return; }
  failures++;
  console.log("FAIL: " + name + (detail !== "" ? "  (" + detail + ")" : ""));
}
const section = (name) => console.log("-- " + name);
const near = (a, b, tol) => Math.abs(a - b) <= tol;
function lcg(seed) {
  let s = seed >>> 0;
  return () => { s = (Math.imul(1664525, s) + 1013904223) >>> 0; return s / 4294967296; };
}
function normal(rand) { return Math.sqrt(-2 * Math.log(1 - rand())) * Math.cos(2 * Math.PI * rand()); }

// ---------------------------------------------------------------------------
section("1. constants");
check("the uncertainty in x is 0.4", core.DX === 0.4);
check("x runs 2 to 10 in tenths, starting at 4", core.X_MIN === 2 && core.X_MAX === 10 && core.X_STEP === 0.1 && core.X_DEFAULT === 4);
check("four formulas with powers 1, 2, 0.5, -2", JSON.stringify(core.FORMULAS.map((f) => f.power)) === "[1,2,0.5,-2]");
check("the page opens on the square", core.FORMULAS.find((f) => f.id === core.FORMULA_DEFAULT).power === 2);

// ---------------------------------------------------------------------------
section("2. hand-computed");
const sq = core.pushInterval(2, 4, 0.4);
check("x squared at 4 ± 0.4: ends 12.96 and 19.36", near(sq.lo, 12.96, 1e-12) && near(sq.hi, 19.36, 1e-12), `${sq.lo} ${sq.hi}`);
check("middle 16.16, half-difference 3.2", near(sq.mid, 16.16, 1e-12) && near(sq.half, 3.2, 1e-12));
check("relative uncertainty in 10%, out 19.8%", near(sq.relIn, 0.1, 1e-12) && near(sq.relOut, 3.2 / 16.16, 1e-12));
const inv = core.pushInterval(-2, 5, 0.4);
check("one over x squared at 5 ± 0.4: the high end of x gives the low end of w", near(inv.lo, 1 / 5.4 ** 2, 1e-15) && near(inv.hi, 1 / 4.6 ** 2, 1e-15));
check("w = x leaves the relative uncertainty alone", near(core.pushInterval(1, 7, 0.4).growth, 1, 1e-12));

// ---------------------------------------------------------------------------
section("3. the growth is the size of the power, at every slider position");
for (const f of core.FORMULAS) {
  let worst = 0;
  for (let x = core.X_MIN; x <= core.X_MAX + 1e-9; x += core.X_STEP) {
    worst = Math.max(worst, Math.abs(core.pushInterval(f.power, x, core.DX).growth / Math.abs(f.power) - 1));
  }
  // The two-ends method is exact for a straight line and within 6% of the power elsewhere on this page.
  check(`${f.label}: growth within 6% of ${Math.abs(f.power)}`, worst < 0.06, worst);
}
check("growth of the square is nearer 2 than the square root of 2 everywhere",
  (() => { for (let x = 2; x <= 10; x += 0.1) { const g = core.pushInterval(2, x, 0.4).growth; if (Math.abs(g - 2) > Math.abs(g - Math.SQRT2)) return false; } return true; })());

// ---------------------------------------------------------------------------
section("4. agreement with repeated measurement (20000 simulated values)");
{
  const rand = lcg(20261220), xs = [], ws = [];
  for (let i = 0; i < 20000; i++) { const x = 4 + 0.4 * normal(rand); xs.push(x); ws.push(x * x); }
  const mean = (a) => a.reduce((p, q) => p + q, 0) / a.length;
  const sd = (a) => { const mu = mean(a); return Math.sqrt(a.reduce((p, q) => p + (q - mu) ** 2, 0) / (a.length - 1)); };
  const simulated = (sd(ws) / mean(ws)) / (sd(xs) / mean(xs));
  check("the spread of x squared is about twice the spread of x, relative to each", near(simulated, 2, 0.06), simulated);
  check("and the two-ends method agrees with it within 3%", near(core.pushInterval(2, 4, 0.4).growth, simulated, 0.03 * simulated), simulated);
}

// ---------------------------------------------------------------------------
section("5. what the page says");
check("sig: 16.16 to 3 figures is 16.2", core.sig(16.16, 3) === "16.2");
check("sig: 0.03429 to 2 figures is 0.034", core.sig(0.03429, 2) === "0.034");
check("sig: 100 to 3 figures is 100", core.sig(100, 3) === "100");
check("percent: 0.198 is 20%", core.percent(0.198) === "20%");
check("growth text for the square at 4", core.growthText(sq) === "The relative uncertainty of w is 2.0 times that of x.", core.growthText(sq));
check("growth text for w = x", core.growthText(core.pushInterval(1, 4, 0.4)) === "The relative uncertainty of w is the same as that of x.");
const rows = core.rowsHtml(2, 4, 0.4);
check("the table reports x as 4.00 ± 0.4 and w as 16.2 ± 3.2", rows.includes("4.00 ± 0.4") && rows.includes("16.2 ± 3.2"), rows);
check("the table shows both ends", rows.includes(">13.0<") && rows.includes(">19.4<"));
{
  const ticks = [...core.plotSvg(2, 4, 0.4).matchAll(/text-anchor="end">([^<]*)</g)].map((t) => t[1]);
  check("the square's w axis reads 0, 20, 40, 60, 80, 100", ticks.join(",") === "0,20,40,60,80,100", ticks.join(","));
}
for (const f of core.FORMULAS) {
  for (const x of [2, 4, 10]) {
    const svg = core.plotSvg(f.power, x, core.DX);
    check(`${f.label} at ${x}: the picture is labelled and has no bad number`, svg.includes('role="img"') && svg.includes(f.say) && !/NaN|Infinity|undefined/.test(svg));
  }
}

// ---------------------------------------------------------------------------
section("6. static properties");
check("loads nothing from the network", !/(src|href)\s*=\s*["']https?:/i.test(html) && !/url\(\s*["']?https?:/i.test(html));
check("the policy is the sims' policy", html.includes(`default-src 'none'; script-src 'unsafe-inline'; style-src 'unsafe-inline'; img-src data:; font-src data:; base-uri 'none'; form-action 'none'`));
check("stores nothing", !/localStorage|sessionStorage|indexedDB|document\.cookie/.test(html));
check("no em dash", !html.includes("\u2014"));
check("one h1, a label for the slider, a legend for the choices", (html.match(/<h1/g) || []).length === 1 && html.includes('<label for="x">') && html.includes("<legend>"));
check("the result line is a status region", html.includes('id="growth" role="status" aria-live="polite"'));

console.log(`\n${passes} passed, ${failures} failed`);
process.exit(failures ? 1 : 0);
