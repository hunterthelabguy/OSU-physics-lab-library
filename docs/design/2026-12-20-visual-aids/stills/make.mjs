// make.mjs: draws this folder's still figures from code. No dependencies.
// Run from this folder: node make.mjs
// Each figure is a set of PANELS, one SVG file per panel, and stills.html lays the panels out
// in a row that wraps. The loops folder drew three panels in one wide SVG, which is unreadable
// at phone width; here a phone stacks the panels and each stays full size.
// test.mjs imports the functions below and checks the written files against them.
//
// Every number in a figure is ILLUSTRATIVE, chosen here, not measured in any lab.

import { writeFileSync } from "node:fs";
import { dirname, join } from "node:path";
import { fileURLToPath, pathToFileURL } from "node:url";
import { ORANGE, BLACK, WHITE, MUTED, LINE, TINT, linfit, tileData } from "../loops/make.mjs";

const FONT = `"Open Sans", system-ui, -apple-system, "Segoe UI", Roboto, Arial, sans-serif`;
const GREY = "#d9d9d9";
const r1 = (v) => Math.round(v * 10) / 10;
const esc = (s) => String(s).replace(/&/g, "&amp;").replace(/</g, "&lt;").replace(/>/g, "&gt;");

function svgOpen(w, h, id, title, desc) {
  return `<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 ${w} ${h}" role="img" aria-labelledby="${id}-t ${id}-d" font-family='${FONT}' font-size="15">\n` +
    `<title id="${id}-t">${esc(title)}</title>\n<desc id="${id}-d">${esc(desc)}</desc>\n` +
    `<rect width="${w}" height="${h}" fill="${WHITE}"/>\n` +
    `<text x="12" y="24" font-weight="700" font-size="16">${esc(title)}</text>\n`;
}

// ---------------------------------------------------------------------------------------------
// Figure 1. Adding in quadrature is a right triangle (catalog H5).
// Two independent sources are the legs; the total is the long side.

export const QUAD = { RATIOS: [1, 3, 10], SMALL: 1, LEG_PX: 240, X0: 40, Y0: 300 };

export function quadCase(ratio) {
  const large = ratio * QUAD.SMALL, small = QUAD.SMALL, total = Math.hypot(large, small);
  const extra = (total / large - 1) * 100;       // percent by which the total exceeds the larger source
  return {
    ratio, large, small, total, extra,
    // Two decimals in every panel, so the total shown beside its leg gives the percentage stated.
    totalText: total.toFixed(2),
    extraText: extra >= 1 ? String(Math.round(extra)) : extra.toFixed(1),
    legX: QUAD.LEG_PX, legY: QUAD.LEG_PX / ratio,
  };
}
export function quadSay(c) {
  if (c.ratio === 1) return [`Equal sources. The total is ${c.totalText}:`, `${c.extraText}% more than either one.`];
  return [`One source ${c.ratio} times the other. The total`, `is ${c.totalText}: ${c.extraText}% more than the larger.`];
}
export function quadPanel(i) {
  const c = quadCase(QUAD.RATIOS[i]), say = quadSay(c);
  const x0 = QUAD.X0, y0 = QUAD.Y0, x1 = x0 + c.legX, y1 = y0 - c.legY;
  let s = svgOpen(320, 380, `quad${i + 1}`, `${i + 1}. Sources of ${c.large.toFixed(1)} and ${c.small.toFixed(1)}`,
    `A right triangle. One leg is a source of uncertainty of ${c.large.toFixed(1)}, the other a source of ${c.small.toFixed(1)}. The long side, the total, is ${c.totalText}. ${say.join(" ")}`);
  s += `<path d="M${x0} ${y0}H${x1}V${r1(y1)}" fill="none" stroke="${BLACK}" stroke-width="2"/>\n`;
  s += `<path d="M${x1 - 12} ${y0}v-12h12" fill="none" stroke="${BLACK}" stroke-width="1"/>\n`;
  s += `<path d="M${x0} ${y0}L${x1} ${r1(y1)}" stroke="${ORANGE}" stroke-width="4" stroke-linecap="round"/>\n`;
  s += `<text x="${(x0 + x1) / 2}" y="${y0 + 22}" text-anchor="middle">${c.large.toFixed(1)}</text>\n`;
  s += `<text x="${x1 + 8}" y="${r1(Math.min(y0 - 4, (y0 + y1) / 2 + 5))}">${c.small.toFixed(1)}</text>\n`;
  // The total's label sits above the middle of the long side, clear of it.
  s += `<text x="${(x0 + x1) / 2 - 14}" y="${r1((y0 + y1) / 2 - 16)}" text-anchor="end" font-weight="700" fill="${BLACK}">total ${c.totalText}</text>\n`;
  say.forEach((line, k) => { s += `<text x="12" y="${346 + k * 21}">${esc(line)}</text>\n`; });
  return s + "</svg>\n";
}
export const QUAD_STEPS = [
  "Draw one source of uncertainty as one leg of a right triangle and the other source as the other leg. The long side is the total.",
  "Equal sources: the total is larger than either, but less than their sum.",
  "When one source is 3 times the other, the smaller one adds about 5%.",
  "When one source is 10 times the other, the smaller one adds half a percent. Leaving it out changes almost nothing.",
];

// ---------------------------------------------------------------------------------------------
// Figure 2. A reading is an interval (catalog H3).
// A block against a ruler, drawn large. The block and its length are made up.

export const RULER = { FROM: 7, TO: 8, EDGE: 7.36, LOW: 7.3, HIGH: 7.4, X0: 20, PX: 280, TOP: 150 };
export function rulerReading() {
  const best = (RULER.LOW + RULER.HIGH) / 2, unc = (RULER.HIGH - RULER.LOW) / 2;
  return { best, unc, text: `${best.toFixed(2)} cm ± ${unc.toFixed(2)} cm` };
}
const RX = (v) => r1(RULER.X0 + (v - RULER.FROM) / (RULER.TO - RULER.FROM) * RULER.PX);
export { RX as rulerX };

function rulerBase() {
  const R = RULER, top = R.TOP;
  let s = `<rect x="0" y="${top - 60}" width="${RX(R.EDGE)}" height="60" fill="${GREY}" stroke="${BLACK}" stroke-width="1.5"/>\n`;
  s += `<rect x="${R.X0 - 12}" y="${top}" width="${R.PX + 24}" height="64" fill="${TINT}" stroke="${BLACK}" stroke-width="1.5"/>\n`;
  for (let k = 0; k <= 10; k++) {
    const len = k % 10 === 0 ? 26 : k === 5 ? 20 : 14;
    s += `<path d="M${RX(R.FROM + k / 10)} ${top}v${len}" stroke="${BLACK}" stroke-width="${k % 10 === 0 ? 2 : 1.2}"/>\n`;
  }
  s += `<text x="${RX(R.FROM)}" y="${top + 48}" text-anchor="middle" font-weight="700">${R.FROM}</text>\n`;
  s += `<text x="${RX(R.TO)}" y="${top + 48}" text-anchor="middle" font-weight="700">${R.TO}</text>\n`;
  s += `<text x="${RX((R.FROM + R.TO) / 2)}" y="${top + 52}" text-anchor="middle" fill="${MUTED}" font-size="13">cm</text>\n`;
  return s;
}
export const RULER_TITLES = ["1. Where is the edge?", "2. Lowest and highest probable", "3. Value and uncertainty"];
export function rulerPanel(i) {
  const R = RULER, top = R.TOP, read = rulerReading();
  const desc = [
    `A block lies against a ruler marked in millimetres between ${R.FROM} and ${R.TO} centimetres. Its edge falls between two marks.`,
    `The same block and ruler. The lowest probable value for the edge is marked at ${R.LOW} cm and the highest probable value at ${R.HIGH} cm.`,
    `The same block and ruler. The interval from ${R.LOW} to ${R.HIGH} cm is reported as its middle, plus or minus half its width: ${read.text}.`,
  ][i];
  let s = svgOpen(320, 280, `ruler${i + 1}`, RULER_TITLES[i], desc) + rulerBase();
  if (i >= 1) {
    for (const v of [R.LOW, R.HIGH]) s += `<path d="M${RX(v)} ${top - 84}V${top + 14}" stroke="${ORANGE}" stroke-width="2.5" stroke-dasharray="5 3"/>\n`;
  }
  if (i === 1) {
    s += `<text x="${RX(R.LOW) - 6}" y="${top - 70}" text-anchor="end">lowest ${R.LOW}</text>\n`;
    s += `<text x="${RX(R.HIGH) + 6}" y="${top - 70}">highest ${R.HIGH}</text>\n`;
    s += `<text x="12" y="250">The edge is somewhere between</text>\n<text x="12" y="271">these two marks.</text>\n`;
  }
  if (i === 2) {
    s += `<path d="M${RX(R.LOW)} ${top - 84}H${RX(R.HIGH)}" stroke="${ORANGE}" stroke-width="7"/>\n`;
    s += `<circle cx="${RX(read.best)}" cy="${top - 84}" r="5" fill="${WHITE}" stroke="${BLACK}" stroke-width="2"/>\n`;
    s += `<text x="${RX(R.HIGH) + 8}" y="${top - 79}">middle ${read.best.toFixed(2)}</text>\n`;
    s += `<text x="12" y="250" font-weight="700" font-size="18">${read.text}</text>\n`;
    s += `<text x="12" y="271">The uncertainty is half the range.</text>\n`;
  }
  if (i === 0) s += `<text x="12" y="250">The edge is not on a mark, and no</text>\n<text x="12" y="271">one can say exactly where it is.</text>\n`;
  return s + "</svg>\n";
}
export const RULER_STEPS = [
  "The edge of the block falls between two marks on the ruler.",
  "Choose the lowest value the edge could probably have, and the highest.",
  "Report the middle of that interval, plus or minus half its width.",
];

// ---------------------------------------------------------------------------------------------
// Figure 3. A complete plot, and one with four things missing (catalog H1).
// The data are the tiles of the linearization loop: mass against side squared.

export const PLOT = { W: 360, H: 350, OX: 66, OY: 262, PW: 270, PH: 180, X_MAX: 100, Y_MAX: 32 };
export function plotFit() {
  const d = tileData(), f = linfit(d.map((p) => p.sq), d.map((p) => p.mass));
  const sign = f.intercept < 0 ? "−" : "+";
  return { ...f, equation: `y = ${f.slope.toFixed(3)}x ${sign} ${Math.abs(f.intercept).toFixed(2)}`, r2Text: `R² = ${f.r2.toFixed(4)}` };
}
export const PLOT_GOOD = [
  "A title that says what was plotted.",
  "A label on each axis, with its units.",
  "A scatter plot: points only, with no lines joining them.",
  "The trendline's equation and its R².",
  "No legend, because there is one set of data and the title describes it.",
];
export const PLOT_BAD = [
  "No title.",
  "Axis labels without units.",
  "Lines join the points.",
  "A trendline with no equation and no R².",
];
const marker = (x, y, n) => `<circle cx="${x}" cy="${y}" r="11" fill="${BLACK}"/><text x="${x}" y="${y + 5}" text-anchor="middle" font-size="13" font-weight="700" fill="${WHITE}">${n}</text>\n`;

export function plotPanel(i) {
  const P = PLOT, good = i === 0, d = tileData(), f = plotFit();
  const X = (v) => r1(P.OX + v / P.X_MAX * P.PW), Y = (v) => r1(P.OY - v / P.Y_MAX * P.PH);
  const list = (good ? PLOT_GOOD : PLOT_BAD).join(" ");
  let s = svgOpen(P.W, P.H, `plot${i + 1}`, good ? "1. Complete" : "2. Four things missing",
    good ? `A scatter plot titled Mass of square tiles against side squared, with five points and a dashed trendline. ${list}`
         : `The same data plotted badly. ${list}`);
  s += `<path d="M${P.OX} ${P.OY - P.PH}V${P.OY}H${P.OX + P.PW}" fill="none" stroke="${BLACK}" stroke-width="1.5"/>\n`;
  for (const v of [0, 25, 50, 75, 100]) s += `<path d="M${X(v)} ${P.OY}v5" stroke="${BLACK}"/><text x="${X(v)}" y="${P.OY + 20}" text-anchor="middle" font-size="13">${v}</text>\n`;
  for (const v of [0, 10, 20, 30]) s += `<path d="M${P.OX - 5} ${Y(v)}h5" stroke="${BLACK}"/><text x="${P.OX - 8}" y="${Y(v) + 4}" text-anchor="end" font-size="13">${v}</text>\n`;
  s += `<text x="${P.OX + P.PW / 2}" y="${P.OY + 44}" text-anchor="middle" font-weight="700">${good ? "side squared (cm²)" : "side squared"}</text>\n`;
  s += `<text transform="translate(18 ${P.OY - P.PH / 2}) rotate(-90)" text-anchor="middle" font-weight="700">${good ? "mass (g)" : "mass"}</text>\n`;
  s += `<path d="M${X(0)} ${Y(f.intercept)}L${X(100)} ${Y(f.slope * 100 + f.intercept)}" stroke="${BLACK}" stroke-width="1.5" stroke-dasharray="6 4"/>\n`;
  if (!good) s += `<polyline points="${d.map((p) => `${X(p.sq)},${Y(p.mass)}`).join(" ")}" fill="none" stroke="${ORANGE}" stroke-width="2"/>\n`;
  for (const p of d) s += `<circle cx="${X(p.sq)}" cy="${Y(p.mass)}" r="5" fill="${ORANGE}" stroke="${BLACK}" stroke-width="1.5"/>\n`;
  if (good) {
    s += `<text x="${P.OX + PLOT.PW / 2}" y="58" text-anchor="middle" font-weight="700" font-size="14">Mass of square tiles against side squared</text>\n`;
    s += `<text x="${P.OX + 40}" y="100" font-size="14">${f.equation}</text>\n<text x="${P.OX + 40}" y="119" font-size="14">${f.r2Text}</text>\n`;
    s += marker(P.OX - 34, 53, 1) + marker(P.OX + 30, P.OY + 39, 2) + marker(18, P.OY - P.PH - 2, 2);
    s += marker(X(d[3].sq) + 4, Y(d[3].mass) + 26, 3) + marker(P.OX + 22, 104, 4);
  }
  return s + "</svg>\n";
}

// ---------------------------------------------------------------------------------------------
// The page: no script. Panels sit in a row and wrap, so a phone stacks them.

export const FIGURES = [
  { id: "quad", heading: "Adding in quadrature is a right triangle", n: 3, panel: quadPanel, steps: QUAD_STEPS, ordered: true },
  { id: "ruler", heading: "A reading is an interval", n: 3, panel: rulerPanel, steps: RULER_STEPS, ordered: true },
  { id: "plot", heading: "A complete plot, and one with four things missing", n: 2, panel: plotPanel, steps: null },
];

export function stillsPage() {
  const lists = `<div class="panels cols"><div><p><b>The complete plot has:</b></p><ol>${PLOT_GOOD.map((t) => `<li>${esc(t)}</li>`).join("")}</ol></div>` +
    `<div><p><b>The other plot has:</b></p><ul>${PLOT_BAD.map((t) => `<li>${esc(t)}</li>`).join("")}</ul></div></div>`;
  const fig = (f) => `
<figure>
  <h2>${esc(f.heading)}</h2>
  <div class="panels">${Array.from({ length: f.n }, (_, i) => `<div>${f.panel(i)}</div>`).join("")}</div>
  <figcaption>${f.steps ? `<ol>${f.steps.map((t) => `<li>${esc(t)}</li>`).join("")}</ol>` : lists}</figcaption>
</figure>`;
  return `<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="robots" content="noindex">
<meta http-equiv="Content-Security-Policy" content="default-src 'none'; style-src 'unsafe-inline'; base-uri 'none'; form-action 'none'">
<title>Still figures drawn by a script: mockup</title>
<style>
  body { margin: 0 auto; max-width: 64rem; padding: 0 16px 48px; font-family: ${FONT}; line-height: 1.45; color: ${BLACK}; background: ${WHITE}; }
  h1 { font-size: 1.5rem; } h2 { font-size: 1.125rem; margin: 0 0 8px; }
  figure { margin: 32px 0; padding: 12px; border: 2px solid ${LINE}; border-radius: 8px; }
  .panels { display: grid; grid-template-columns: repeat(auto-fit, minmax(280px, 1fr)); gap: 12px; }
  .panels svg { display: block; width: 100%; max-width: 420px; height: auto; margin: 0 auto; }
  figcaption ol, figcaption ul { margin: 4px 0 0; padding-left: 1.4rem; }
  figcaption p { margin: 8px 0 0; }
  .note { color: ${MUTED}; font-size: 0.9375rem; }
</style>
</head>
<body>
<h1>Still figures drawn by a script: mockup</h1>
<p class="note">A mockup for the owner's ruling, not part of the site. Each panel is its own picture, so a wide screen shows a row and a phone stacks them at full size. Every number is invented for the figure. This page has no script. Written by <code>make.mjs</code>; do not edit by hand.</p>
${FIGURES.map(fig).join("\n")}
</body>
</html>
`;
}

export const FILES = { "stills.html": stillsPage };
for (const f of FIGURES) for (let i = 0; i < f.n; i++) FILES[`${f.id}-${i + 1}.svg`] = () => f.panel(i);

if (process.argv[1] && import.meta.url === pathToFileURL(process.argv[1]).href) {
  const here = dirname(fileURLToPath(import.meta.url));
  for (const [name, draw] of Object.entries(FILES)) { writeFileSync(join(here, name), draw()); console.log("wrote " + name); }
}
