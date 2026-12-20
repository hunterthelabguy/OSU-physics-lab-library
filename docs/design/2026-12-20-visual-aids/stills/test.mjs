// test.mjs: checks for the still figures. No dependencies.
// Run from this folder: node test.mjs
// Not run by CI: the verify job only runs sims/*/test.mjs. Run it by hand before a commit here.

import { readFileSync } from "node:fs";
import { dirname, join } from "node:path";
import { fileURLToPath } from "node:url";
import * as m from "./make.mjs";
import { tileData } from "../loops/make.mjs";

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
const names = Object.keys(m.FILES);
check("nine files: the page and eight panels", names.length === 9, names.join(" "));
for (const name of names) {
  let disk = null;
  try { disk = readFileSync(join(here, name), "utf8"); } catch { /* reported below */ }
  check(`${name} matches make.mjs (run node make.mjs)`, disk === m.FILES[name]());
}

// ---------------------------------------------------------------------------
section("2. quadrature");
const [equal, three, ten] = m.QUAD.RATIOS.map(m.quadCase);
check("legs of 1 and 1 give 1.41, 41% more", equal.totalText === "1.41" && equal.extraText === "41" && near(equal.total, Math.SQRT2, 1e-12));
check("legs of 3 and 1 give 3.16, 5% more", three.totalText === "3.16" && three.extraText === "5" && near(three.total, Math.sqrt(10), 1e-12));
check("legs of 10 and 1 give 10.05, 0.5% more", ten.totalText === "10.05" && ten.extraText === "0.5" && near(ten.total, Math.sqrt(101), 1e-12));
check("the larger leg is drawn the same length in every panel; the smaller in proportion", [equal, three, ten].every((c) => c.legX === 240 && near(c.legY * c.ratio, 240, 1e-9)));
for (let i = 0; i < 3; i++) {
  const c = m.quadCase(m.QUAD.RATIOS[i]), svg = m.quadPanel(i);
  const hyp = svg.match(/<path d="M(\S+) (\S+)L(\S+) (\S+)" stroke="#D73F09"/);
  check(`panel ${i + 1}: the long side runs corner to corner`, hyp && Number(hyp[1]) === 40 && Number(hyp[2]) === 300 && Number(hyp[3]) === 280 && near(Number(hyp[4]), 300 - c.legY, 0.06));
  check(`panel ${i + 1}: the drawn long side has the stated ratio to the larger leg`, near(Math.hypot(240, c.legY) / 240, c.total / c.large, 1e-9));
  check(`panel ${i + 1}: says the total and both sentences`, svg.includes(`total ${c.totalText}`) && m.quadSay(c).every((line) => svg.includes(line)));
}
// Corrected after critique.md (M-H5): 3.2 beside 3.0 read as 7%, not the stated 5%.
check("the total as displayed gives the percentage as displayed", [equal, three, ten].every((c) => { const shown = (Number(c.totalText) / c.large - 1) * 100; return (shown >= 1 ? String(Math.round(shown)) : shown.toFixed(1)) === c.extraText; }));
check("the caption's 5% and half a percent are the computed ones", m.QUAD_STEPS[2].includes("5%") && three.extraText === "5" && m.QUAD_STEPS[3].includes("half a percent") && ten.extraText === "0.5");

// ---------------------------------------------------------------------------
section("3. the ruler");
const R = m.RULER, read = m.rulerReading();
check("the edge lies between the two chosen marks", R.LOW < R.EDGE && R.EDGE < R.HIGH);
check("the chosen marks are neighbouring millimetre marks", near(R.HIGH - R.LOW, 0.1, 1e-12));
check("the reading is 7.35 cm ± 0.05 cm", read.text === "7.35 cm ± 0.05 cm" && near(read.best, 7.35, 1e-12) && near(read.unc, 0.05, 1e-12));
check("the ruler is drawn to scale: 28 px to a millimetre", near(m.rulerX(7.1) - m.rulerX(7.0), 28, 1e-9) && m.rulerX(7) === 20 && m.rulerX(8) === 300);
check("panel 1 marks no interval", !m.rulerPanel(0).includes("stroke-dasharray"));
check("panel 2 marks both ends and names them", (m.rulerPanel(1).match(/stroke-dasharray="5 3"/g) || []).length === 2 && m.rulerPanel(1).includes("lowest 7.3") && m.rulerPanel(1).includes("highest 7.4"));
check("panel 3 states the reading", m.rulerPanel(2).includes(read.text) && m.rulerPanel(2).includes("middle 7.35"));
check("every panel has eleven tick marks", [0, 1, 2].every((i) => (m.rulerPanel(i).match(/<path d="M[\d.]+ 150v\d+"/g) || []).length === 11));

// ---------------------------------------------------------------------------
section("4. the two plots");
const fit = m.plotFit(), good = m.plotPanel(0), bad = m.plotPanel(1);
check("the printed equation is the fit to the tile data", fit.equation === "y = 0.301x − 0.01" && fit.r2Text === "R² = 0.9988", fit.equation + " " + fit.r2Text);
check("the fit's slope is within 2% of the tiles' constant", near(fit.slope, 0.3, 0.006));
check("the complete plot has a title, units on both axes, the equation and R squared", good.includes("Mass of square tiles against side squared") && good.includes("side squared (cm²)") && good.includes("mass (g)") && good.includes(fit.equation) && good.includes(fit.r2Text));
check("the complete plot joins no points", !good.includes("<polyline"));
check("the complete plot has five numbered markers, 1 to 4, with 2 twice", (good.match(/r="11"/g) || []).length === 5);
check("the other plot has no title, no units, no equation, and joins the points", !bad.includes("Mass of square tiles") && !bad.includes("(cm²)") && !bad.includes("(g)") && !bad.includes(fit.equation) && !bad.includes("R² =") && bad.includes("<polyline"));
check("both plots draw the same five points", [good, bad].every((s) => (s.match(/r="5" fill="#D73F09"/g) || []).length === tileData().length));
check("four things are listed as missing, five as present", m.PLOT_BAD.length === 4 && m.PLOT_GOOD.length === 5);

// ---------------------------------------------------------------------------
section("5. static properties");
const page = m.stillsPage();
check("no script anywhere", names.every((n) => !/<script|javascript:|\son\w+=/i.test(m.FILES[n]())));
check("loads nothing from the network", names.every((n) => !/(src|href)\s*=\s*["']https?:/i.test(m.FILES[n]().replace(/xmlns="http:\/\/www\.w3\.org\/2000\/svg"/g, ""))));
check("the page's policy allows styles only", page.includes(`default-src 'none'; style-src 'unsafe-inline'; base-uri 'none'; form-action 'none'`));
check("nothing moves", names.every((n) => !/@keyframes|<animate|animation:/.test(m.FILES[n]())));
check("no em dash", names.every((n) => !m.FILES[n]().includes("\u2014")));
const ids = [...page.matchAll(/\sid="([^"]+)"/g)].map((x) => x[1]);
check("ids are unique across the page", new Set(ids).size === ids.length, ids.length);
for (const n of names.filter((x) => x.endsWith(".svg"))) {
  const svg = m.FILES[n]();
  check(`${n}: role, title and description`, svg.includes('role="img"') && /<title id="[^"]+">[^<]+<\/title>/.test(svg) && /<desc id="[^"]+">[^<]{40,}<\/desc>/.test(svg));
  const sizes = [...svg.matchAll(/font-size="(\d+)"/g)].map((x) => Number(x[1]));
  check(`${n}: no text smaller than 13`, sizes.every((v) => v >= 13), sizes.join(" "));
  const w = Number(svg.match(/viewBox="0 0 (\d+)/)[1]);
  check(`${n}: no wider than 360, so a phone shows it near full size`, w <= 360, w);
}
check("panels wrap: the row is a grid that fits as many 280 px columns as it can", page.includes("repeat(auto-fit, minmax(280px, 1fr))"));

console.log(`\n${passes} passed, ${failures} failed`);
process.exit(failures ? 1 : 0);
