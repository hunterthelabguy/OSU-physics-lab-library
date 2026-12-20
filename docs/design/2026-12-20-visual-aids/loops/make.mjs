// make.mjs: draws this folder's figures from code. No dependencies.
// Run from this folder: node make.mjs
// Writes, for each figure, <name>.svg (animated, where the figure moves), <name>-still.svg
// (one frame that carries the point on paper) and loops.html (each figure as it would sit in
// a page: the still by default, the animation when the reader ticks "Play").
// test.mjs imports the functions below and checks the written files against them.
//
// Every number in a figure is ILLUSTRATIVE, chosen here, not measured in any lab.

import { writeFileSync } from "node:fs";
import { dirname, join } from "node:path";
import { fileURLToPath, pathToFileURL } from "node:url";

// Palette of the sims (sims/modified-electric-force): Beaver Orange, black, white, two neutrals.
export const ORANGE = "#D73F09", BLACK = "#000000", WHITE = "#FFFFFF", MUTED = "#4d4d4d", LINE = "#767676", TINT = "#fff3ee";
const FONT = `"Open Sans", system-ui, -apple-system, "Segoe UI", Roboto, Arial, sans-serif`;

const r1 = (v) => Math.round(v * 10) / 10;
const esc = (s) => String(s).replace(/&/g, "&amp;").replace(/</g, "&lt;").replace(/>/g, "&gt;");

// Ordinary least squares, y = slope * x + intercept, with R squared.
export function linfit(xs, ys) {
  const n = xs.length;
  const mx = xs.reduce((a, b) => a + b, 0) / n, my = ys.reduce((a, b) => a + b, 0) / n;
  let sxx = 0, sxy = 0, syy = 0;
  for (let i = 0; i < n; i++) { sxx += (xs[i] - mx) ** 2; sxy += (xs[i] - mx) * (ys[i] - my); syy += (ys[i] - my) ** 2; }
  const slope = sxy / sxx, intercept = my - slope * mx;
  let sse = 0;
  for (let i = 0; i < n; i++) sse += (ys[i] - (slope * xs[i] + intercept)) ** 2;
  return { slope, intercept, r2: 1 - sse / syy };
}

function svgOpen(w, h, id, title, desc) {
  return `<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 ${w} ${h}" role="img" aria-labelledby="${id}-t ${id}-d" font-family='${FONT}' font-size="14">\n` +
    `<title id="${id}-t">${esc(title)}</title>\n<desc id="${id}-d">${esc(desc)}</desc>\n` +
    `<rect width="${w}" height="${h}" fill="${WHITE}"/>\n`;
}

// ---------------------------------------------------------------------------------------------
// Figure 1. Linearization: a new column straightens the curve.
// Square tiles cut from one sheet: mass goes as side squared. K and SCATTER are made up.

export const TILE = {
  K: 0.3,                                   // g per cm^2
  SIDES: [2, 4, 6, 8, 10],                  // cm
  SCATTER: [0.2, -0.3, 0.4, -0.5, 0.3],     // g, added to K * side^2
};
export function tileData() {
  return TILE.SIDES.map((s, i) => ({ side: s, sq: s * s, mass: r1(TILE.K * s * s + TILE.SCATTER[i]) }));
}

export const LIN_PERIOD_S = 12;
export const LIN_STEPS = [
  "Mass against side: the points curve upward.",
  "Calculate a new column: side squared.",
  "Plot mass against the new column. The points do not all move by the same amount, so the spacing between them changes.",
  "Now the points lie along a straight line. Its slope is the constant in mass = constant × side squared.",
];

const MASS_MAX = 32, SIDE_MAX = 10, SQ_MAX = 100;

// A plot frame with its origin at (ox, oy), w wide and h tall. stage "A" is mass against side,
// "B" is mass against side squared.
function plotStatic(data, ox, oy, w, h, stage, small) {
  const fs = small ? 11 : 13;
  const X = (d) => ox + (stage === "A" ? d.side / SIDE_MAX : d.sq / SQ_MAX) * w;
  const Y = (m) => oy - (m / MASS_MAX) * h;
  let s = `<path d="M${ox} ${oy - h}V${oy}H${ox + w}" fill="none" stroke="${BLACK}" stroke-width="1.5"/>\n`;
  for (const m of [0, 10, 20, 30]) {
    s += `<path d="M${ox - 5} ${r1(Y(m))}H${ox}" stroke="${BLACK}"/><text x="${ox - 8}" y="${r1(Y(m) + 4)}" text-anchor="end" font-size="${fs}">${m}</text>\n`;
  }
  for (const d of data) {
    s += `<path d="M${r1(X(d))} ${oy}v5" stroke="${BLACK}"/><text x="${r1(X(d))}" y="${oy + 19}" text-anchor="middle" font-size="${fs}">${stage === "A" ? d.side : d.sq}</text>\n`;
  }
  s += `<text x="${ox + w / 2}" y="${oy + 38}" text-anchor="middle" font-size="${fs}" font-weight="700">${stage === "A" ? "side (cm)" : "side squared (cm²)"}</text>\n`;
  s += `<text transform="translate(${ox - 34} ${oy - h / 2}) rotate(-90)" text-anchor="middle" font-size="${fs}" font-weight="700">mass (g)</text>\n`;
  if (stage === "B") {
    const f = linfit(data.map((d) => d.sq), data.map((d) => d.mass));
    s += `<path d="M${ox} ${r1(Y(f.intercept))}L${ox + w} ${r1(Y(f.slope * SQ_MAX + f.intercept))}" stroke="${BLACK}" stroke-width="1.5" stroke-dasharray="6 4"/>\n`;
  }
  for (const d of data) s += `<circle cx="${r1(X(d))}" cy="${r1(Y(d.mass))}" r="${small ? 5 : 6}" fill="${ORANGE}" stroke="${BLACK}" stroke-width="1.5"/>\n`;
  return s;
}

// The data table at (x, y). cols is 2 or 3; cls, when given, is put on the third column.
function tableSvg(data, x, y, cols, cls) {
  const cw = [62, 62, 78], rh = 26, head = ["side", "mass", "side²"], unit = ["(cm)", "(g)", "(cm²)"];
  const total = cw.slice(0, cols).reduce((a, b) => a + b, 0);
  let s = `<rect x="${x}" y="${y}" width="${total}" height="${rh * 1.6}" fill="${TINT}"/>\n`;
  let cx = x;
  for (let c = 0; c < cols; c++) {
    const open = c === 2 && cls ? `<g class="${cls}">` : "<g>";
    let g = open;
    if (c === 2) g += `<rect x="${cx}" y="${y}" width="${cw[c]}" height="${rh * 1.6 + rh * data.length}" fill="none" stroke="${ORANGE}" stroke-width="2.5"/>`;
    g += `<text x="${cx + cw[c] / 2}" y="${y + 17}" text-anchor="middle" font-weight="700">${head[c]}</text>`;
    g += `<text x="${cx + cw[c] / 2}" y="${y + 34}" text-anchor="middle" font-size="12">${unit[c]}</text>`;
    data.forEach((d, i) => {
      const v = c === 0 ? d.side : c === 1 ? d.mass.toFixed(1) : d.sq;
      g += `<text x="${cx + cw[c] / 2}" y="${y + rh * 1.6 + rh * i + 18}" text-anchor="middle">${v}</text>`;
    });
    s += g + "</g>\n";
    cx += cw[c];
  }
  for (let i = 0; i <= data.length; i++) s += `<path d="M${x} ${y + rh * 1.6 + rh * i}h${total}" stroke="${LINE}" stroke-width="${i === 0 ? 1.5 : 0.5}"/>\n`;
  return s;
}

export function linearizeStill() {
  const data = tileData();
  let s = svgOpen(720, 330, "lin-still", "Linearization in three steps",
    "Three panels. First, mass plotted against side: five points that curve upward. Second, the data table with a new third column, side squared. Third, mass plotted against side squared: the same five points now lie along a straight line.");
  const heads = ["1. A curve", "2. A new column", "3. A straight line"];
  [20, 262, 492].forEach((x, i) => { s += `<text x="${x}" y="24" font-weight="700" font-size="15">${heads[i]}</text>\n`; });
  s += plotStatic(data, 62, 262, 170, 200, "A", true);
  s += tableSvg(data, 262, 60, 3, null);
  s += plotStatic(data, 536, 262, 170, 200, "B", true);
  s += `<text x="20" y="320" font-size="12" fill="${MUTED}">Illustrative numbers for square tiles cut from one sheet, not measurements.</text>\n`;
  return s + "</svg>\n";
}

export function linearizeAnimated() {
  const data = tileData(), T = LIN_PERIOD_S;
  const ox = 300, oy = 300, w = 390, h = 220;
  const XA = (d) => ox + (d.side / SIDE_MAX) * w, XB = (d) => ox + (d.sq / SQ_MAX) * w;
  const Y = (m) => oy - (m / MASS_MAX) * h;
  const f = linfit(data.map((d) => d.sq), data.map((d) => d.mass));
  const x1 = ox, y1 = Y(f.intercept), x2 = ox + w, y2 = Y(f.slope * SQ_MAX + f.intercept);
  const len = Math.ceil(Math.hypot(x2 - x1, y2 - y1));
  let s = svgOpen(720, 360, "lin", "Linearization: a new column straightens the curve",
    "An animation in four steps. " + LIN_STEPS.join(" "));
  s += `<style>
.lin-a{animation:${T}s linear infinite both}
.lin-pt{animation-name:lin-slide;animation-timing-function:ease-in-out}
@keyframes lin-slide{0%,32%{transform:translateX(0)}60%,100%{transform:translateX(var(--dx))}}
.lin-new{animation-name:lin-in}
@keyframes lin-in{0%,15%{opacity:0}27%,100%{opacity:1}}
.lin-la{animation-name:lin-la}
@keyframes lin-la{0%,60%{opacity:1}68%,100%{opacity:0}}
.lin-lb{animation-name:lin-lb}
@keyframes lin-lb{0%,62%{opacity:0}70%,100%{opacity:1}}
.lin-fit{stroke-dasharray:${len};animation-name:lin-fit}
@keyframes lin-fit{0%,68%{stroke-dashoffset:${len}}80%,100%{stroke-dashoffset:0}}
.lin-c1{animation-name:lin-c1}.lin-c2{animation-name:lin-c2}.lin-c3{animation-name:lin-c3}.lin-c4{animation-name:lin-c4}
@keyframes lin-c1{0%,13%{opacity:1}15%,100%{opacity:0}}
@keyframes lin-c2{0%,15%{opacity:0}17%,30%{opacity:1}32%,100%{opacity:0}}
@keyframes lin-c3{0%,32%{opacity:0}34%,66%{opacity:1}68%,100%{opacity:0}}
@keyframes lin-c4{0%,68%{opacity:0}70%,100%{opacity:1}}
</style>\n`;
  // The caption strip: one line showing at a time.
  const caps = [LIN_STEPS[0], LIN_STEPS[1], "The points move by unequal amounts: the spacing changes.", "A straight line. Its slope is the constant."];
  caps.forEach((c, i) => { s += `<text class="lin-a lin-c${i + 1}" x="20" y="28" font-size="16" font-weight="700">${esc(c)}</text>\n`; });
  s += tableSvg(data, 20, 70, 3, "lin-a lin-new");
  // Axes; the vertical one never changes.
  s += `<path d="M${ox} ${oy - h}V${oy}H${ox + w}" fill="none" stroke="${BLACK}" stroke-width="1.5"/>\n`;
  for (const m of [0, 10, 20, 30]) s += `<path d="M${ox - 5} ${r1(Y(m))}H${ox}" stroke="${BLACK}"/><text x="${ox - 8}" y="${r1(Y(m) + 4)}" text-anchor="end">${m}</text>\n`;
  s += `<text transform="translate(${ox - 38} ${oy - h / 2}) rotate(-90)" text-anchor="middle" font-weight="700">mass (g)</text>\n`;
  s += `<text class="lin-a lin-la" x="${ox + w / 2}" y="${oy + 42}" text-anchor="middle" font-weight="700">side (cm)</text>\n`;
  s += `<text class="lin-a lin-lb" x="${ox + w / 2}" y="${oy + 42}" text-anchor="middle" font-weight="700">side squared (cm²)</text>\n`;
  s += `<path class="lin-a lin-fit" d="M${x1} ${r1(y1)}L${x2} ${r1(y2)}" stroke="${BLACK}" stroke-width="1.5" fill="none"/>\n`;
  // Each tick and its point ride together from the side position to the side-squared position.
  for (const d of data) {
    const dx = r1(XB(d) - XA(d));
    s += `<g class="lin-a lin-pt" style="--dx:${dx}px"><path d="M${r1(XA(d))} ${oy}v5" stroke="${BLACK}"/>` +
      `<text class="lin-a lin-la" x="${r1(XA(d))}" y="${oy + 20}" text-anchor="middle">${d.side}</text>` +
      `<text class="lin-a lin-lb" x="${r1(XA(d))}" y="${oy + 20}" text-anchor="middle">${d.sq}</text>` +
      `<circle cx="${r1(XA(d))}" cy="${r1(Y(d.mass))}" r="6" fill="${ORANGE}" stroke="${BLACK}" stroke-width="1.5"/></g>\n`;
  }
  s += `<text x="20" y="350" font-size="12" fill="${MUTED}">Illustrative numbers for square tiles cut from one sheet, not measurements.</text>\n`;
  return s + "</svg>\n";
}

// ---------------------------------------------------------------------------------------------
// Figure 2. The three regions of a cathode ray tube. A schematic, not to scale.
// Lengths are picture units; the flight is the uniform-field model the handout describes:
// from rest under a constant push (1), a constant sideways push at constant forward speed (2),
// then a straight line (3).

export const CRT = { X0: 80, Y0: 232, L1: 160, L2: 160, L3: 260, FLIGHT_S: 4, RISE2: 30 };

// Forward acceleration aA over L1 from rest, sideways acceleration aD over L2, then no field
// over L3. Returns the times in each region and the sideways displacements.
export function crtFlight({ L1, L2, L3, aA, aD }) {
  const t1 = Math.sqrt(2 * L1 / aA), v = aA * t1, t2 = L2 / v, t3 = L3 / v;
  const rise2 = 0.5 * aD * t2 * t2, vy = aD * t2, rise3 = vy * t3;
  return { t1, t2, t3, v, vy, rise2, rise3, deflection: rise2 + rise3, total: t1 + t2 + t3 };
}

// The accelerations that make the picture: the whole flight takes FLIGHT_S and the rise inside
// region 2 is RISE2.
export function crtAccelerations(c = CRT) {
  const t1 = c.FLIGHT_S / (1 + c.L2 / (2 * c.L1) + c.L3 / (2 * c.L1));
  const aA = 2 * c.L1 / (t1 * t1), t2 = c.L2 / (aA * t1);
  return { aA, aD: 2 * c.RISE2 / (t2 * t2) };
}

// Position at time t after leaving the source, in picture coordinates (y grows downward).
export function crtPosition(t, c = CRT) {
  const { aA, aD } = crtAccelerations(c), f = crtFlight({ ...c, aA, aD });
  if (t <= f.t1) return { x: c.X0 + 0.5 * aA * t * t, y: c.Y0 };
  if (t <= f.t1 + f.t2) { const u = t - f.t1; return { x: c.X0 + c.L1 + f.v * u, y: c.Y0 - 0.5 * aD * u * u }; }
  const u = Math.min(t, f.total) - f.t1 - f.t2;
  return { x: c.X0 + c.L1 + c.L2 + f.v * u, y: c.Y0 - f.rise2 - f.vy * u };
}

export const CRT_STEPS = [
  "Region 1, the accelerating field: electrons start at rest and speed up along the tube.",
  "Region 2, the deflecting field: while they are between the plates they are pushed sideways and their path curves.",
  "Region 3, no field: they travel in a straight line to the screen.",
  "The total deflection is how far the spot lands from where an undeflected beam would land.",
];
export const CRT_STROBE = 20;   // dots in the still, equal times apart
export const CRT_KEYS = 40;     // keyframes in the animation
export const CRT_BEAM = 4;      // electrons in flight at once

function crtFrame(id, title, desc) {
  const c = CRT, x1 = c.X0 + c.L1, x2 = x1 + c.L2, x3 = x2 + c.L3;
  const { aA, aD } = crtAccelerations(c), f = crtFlight({ ...c, aA, aD });
  const land = c.Y0 - f.deflection;
  let s = svgOpen(720, 360, id, title, desc);
  s += `<defs><marker id="${id}-ah" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0L10 5L0 10z" fill="${BLACK}"/></marker></defs>\n`;
  // Region bands and their names.
  s += `<rect x="${c.X0}" y="66" width="${c.L1}" height="232" fill="${TINT}"/><rect x="${x2}" y="66" width="${c.L3}" height="232" fill="${TINT}"/>\n`;
  const names = [["1. Speed up", c.X0 + c.L1 / 2], ["2. Deflect", x1 + c.L2 / 2], ["3. Coast", x2 + c.L3 / 2]];
  for (const [n, x] of names) s += `<text x="${x}" y="54" text-anchor="middle" font-weight="700" font-size="16">${n}</text>\n`;
  // Source, the two accelerating electrodes (the second has a gap for the beam), deflection plates, screen.
  s += `<rect x="${c.X0 - 26}" y="${c.Y0 - 12}" width="22" height="24" fill="${BLACK}"/><text x="${c.X0 - 6}" y="${c.Y0 + 30}" text-anchor="end" font-size="12">source</text>\n`;
  s += `<path d="M${c.X0} 96V${c.Y0 - 12}M${c.X0} ${c.Y0 + 12}V282M${x1} 96V${c.Y0 - 12}M${x1} ${c.Y0 + 12}V282" stroke="${BLACK}" stroke-width="3"/>\n`;
  s += `<path d="M${x1 + 14} 178H${x2 - 14}M${x1 + 14} 268H${x2 - 14}" stroke="${BLACK}" stroke-width="5"/>\n`;
  s += `<path d="M${x3} 66V298" stroke="${BLACK}" stroke-width="6"/><text x="${x3}" y="54" text-anchor="middle" font-size="12">screen</text>\n`;
  // Field arrows show the push on an electron, not the field direction.
  s += `<path d="M${c.X0 + 40} 120H${x1 - 40}" stroke="${BLACK}" stroke-width="1.5" marker-end="url(#${id}-ah)"/><text x="${c.X0 + c.L1 / 2}" y="112" text-anchor="middle" font-size="12">push along the tube</text>\n`;
  s += `<path d="M${x1 + 34} 258V196" stroke="${BLACK}" stroke-width="1.5" marker-end="url(#${id}-ah)"/><text x="${x1 + 44}" y="254" font-size="12">sideways push</text>\n`;
  // The undeflected line and the deflection bracket at the screen.
  s += `<path d="M${x1} ${c.Y0}H${x3}" stroke="${LINE}" stroke-width="1.5" stroke-dasharray="3 5"/>\n`;
  s += `<path d="M${x3 + 16} ${c.Y0}V${r1(land)}" stroke="${BLACK}" stroke-width="1.5" marker-start="url(#${id}-ah)" marker-end="url(#${id}-ah)"/><text x="${x3 + 24}" y="${r1((c.Y0 + land) / 2 + 5)}" font-weight="700" font-size="16">Δy</text>\n`;
  // Lengths.
  const brace = (a, b, label) => `<path d="M${a + 2} 314H${b - 2}" stroke="${BLACK}" marker-start="url(#${id}-ah)" marker-end="url(#${id}-ah)"/><text x="${(a + b) / 2}" y="332" text-anchor="middle" font-size="13">${label}</text>\n`;
  s += brace(c.X0, x1, "L1") + brace(x1, x2, "L2") + brace(x2, x3, "L3");
  s += `<text x="20" y="352" font-size="12" fill="${MUTED}">A schematic of the model, not to scale.</text>\n`;
  return { s, f };
}

function crtPathD(samples) {
  const f = crtFlight({ ...CRT, ...crtAccelerations() });
  return Array.from({ length: samples + 1 }, (_, i) => crtPosition(f.total * i / samples))
    .map((p, i) => `${i ? "L" : "M"}${r1(p.x)} ${r1(p.y)}`).join("");
}

export function crtStill() {
  let { s, f } = crtFrame("crt-still", "An electron's path through the three regions of the tube",
    "A side view of the tube with dots marking one electron at equal time intervals. " + CRT_STEPS.join(" ") +
    " In region 1 the dots start close together and spread apart. In region 2 the path curves. In region 3 the dots are evenly spaced on a straight, slanted line.");
  s += `<path d="${crtPathD(80)}" fill="none" stroke="${ORANGE}" stroke-width="2"/>\n`;
  for (let i = 0; i <= CRT_STROBE; i++) {
    const p = crtPosition(f.total * i / CRT_STROBE);
    s += `<circle cx="${r1(p.x)}" cy="${r1(p.y)}" r="5" fill="${ORANGE}" stroke="${BLACK}" stroke-width="1.5"/>\n`;
  }
  s += `<text x="700" y="352" text-anchor="end" font-size="12" fill="${MUTED}">Dots: one electron at equal time intervals.</text>\n`;
  return s + "</svg>\n";
}

export function crtAnimated() {
  let { s, f } = crtFrame("crt", "Electrons crossing the three regions of the tube", "An animation. " + CRT_STEPS.join(" "));
  let keys = "";
  for (let i = 0; i <= CRT_KEYS; i++) {
    const p = crtPosition(f.total * i / CRT_KEYS);
    keys += `${r1(100 * i / CRT_KEYS)}%{transform:translate(${r1(p.x - CRT.X0)}px,${r1(p.y - CRT.Y0)}px)}`;
  }
  s += `<style>@keyframes crt-fly{${keys}}.crt-e{animation:crt-fly ${CRT.FLIGHT_S}s linear infinite both}</style>\n`;
  s += `<path d="${crtPathD(80)}" fill="none" stroke="${ORANGE}" stroke-width="1.5" stroke-dasharray="2 6"/>\n`;
  for (let i = 0; i < CRT_BEAM; i++) {
    s += `<circle class="crt-e" style="animation-delay:-${r1(CRT.FLIGHT_S * i / CRT_BEAM)}s" cx="${CRT.X0}" cy="${CRT.Y0}" r="6" fill="${ORANGE}" stroke="${BLACK}" stroke-width="1.5"/>\n`;
  }
  return s + "</svg>\n";
}

// ---------------------------------------------------------------------------------------------
// Figure 3. Do two measurements agree? A still in three panels; nothing moves.

export const overlap = (a, da, b, db) => Math.max(a - da, b - db) <= Math.min(a + da, b + db);
export const reaches = (a, da, expected) => a - da <= expected && expected <= a + da;

export const AGREE = {
  panels: [
    { head: "No overlap", say: ["The two measurements", "are distinct."], pts: [[0.46, 0.02, "A"], [0.53, 0.02, "B"]] },
    { head: "Overlap", say: ["Same values, larger uncertainty:", "you cannot rule out that", "they are the same."], pts: [[0.46, 0.05, "A"], [0.53, 0.05, "B"]] },
    { head: "Against a prediction", say: ["C's whole bar misses the line:", "C deviates from the prediction.", "D's bar reaches it: D does not."], pts: [[0.57, 0.04, "C"], [0.53, 0.04, "D"]], expected: 0.5 },
  ],
  lo: 0.38, hi: 0.64,
};

export function agreeStill() {
  const P = AGREE, top = 60, bot = 230;
  const Y = (v) => bot - (v - P.lo) / (P.hi - P.lo) * (bot - top);
  let s = svgOpen(720, 330, "agree", "Do two measurements agree? Three cases",
    "Three panels of points with error bars on a vertical scale. First: A is 0.46 plus or minus 0.02 and B is 0.53 plus or minus 0.02; the bars do not overlap, so the measurements are distinct. " +
    "Second: the same values with plus or minus 0.05; the bars overlap, so you cannot rule out that they are the same. " +
    "Third: a prediction of 0.50 drawn as a line. C is 0.57 plus or minus 0.04 and its whole bar is above the line, so C deviates from the prediction. D is 0.53 plus or minus 0.04 and its bar reaches the line, so D does not.");
  P.panels.forEach((p, i) => {
    const x0 = 20 + i * 235, ax = x0 + 44;
    s += `<text x="${x0}" y="26" font-weight="700" font-size="16">${i + 1}. ${p.head}</text>\n`;
    s += `<path d="M${ax} ${top - 8}V${bot + 8}" stroke="${BLACK}" stroke-width="1.5"/>\n`;
    for (const v of [0.4, 0.45, 0.5, 0.55, 0.6]) s += `<path d="M${ax - 5} ${r1(Y(v))}H${ax}" stroke="${BLACK}"/><text x="${ax - 8}" y="${r1(Y(v) + 4)}" text-anchor="end" font-size="12">${v.toFixed(2)}</text>\n`;
    if (p.expected !== undefined) {
      s += `<path d="M${ax} ${r1(Y(p.expected))}H${x0 + 205}" stroke="${BLACK}" stroke-width="2" stroke-dasharray="7 4"/><text x="${x0 + 205}" y="${r1(Y(p.expected) + 16)}" text-anchor="end" font-size="12">prediction</text>\n`;
    } else if (overlap(p.pts[0][0], p.pts[0][1], p.pts[1][0], p.pts[1][1])) {
      const lo = Math.max(p.pts[0][0] - p.pts[0][1], p.pts[1][0] - p.pts[1][1]), hi = Math.min(p.pts[0][0] + p.pts[0][1], p.pts[1][0] + p.pts[1][1]);
      s += `<rect x="${ax}" y="${r1(Y(hi))}" width="161" height="${r1(Y(lo) - Y(hi))}" fill="${TINT}" stroke="${ORANGE}" stroke-dasharray="4 3"/><text x="${x0 + 205}" y="${r1(Y(hi) - 5)}" text-anchor="end" font-size="12">shared range</text>\n`;
    }
    p.pts.forEach(([v, d, name], k) => {
      const x = ax + 50 + k * 60;
      s += `<path d="M${x} ${r1(Y(v + d))}V${r1(Y(v - d))}M${x - 9} ${r1(Y(v + d))}h18M${x - 9} ${r1(Y(v - d))}h18" stroke="${BLACK}" stroke-width="2"/>` +
        `<circle cx="${x}" cy="${r1(Y(v))}" r="6" fill="${ORANGE}" stroke="${BLACK}" stroke-width="1.5"/>` +
        `<text x="${x + 13}" y="${r1(Y(v) + 5)}" font-weight="700">${name}</text>\n`;
    });
    p.say.forEach((line, k) => { s += `<text x="${x0}" y="${266 + k * 19}" font-size="14">${esc(line)}</text>\n`; });
  });
  return s + "</svg>\n";
}

// ---------------------------------------------------------------------------------------------
// The page that shows each figure as it would sit in a handout page: no script at all.
// The still shows by default and prints; ticking "Play" swaps in the animation, so nothing
// moves until the reader asks, and unticking stops it.

export function loopsPage() {
  const fig = (id, heading, still, anim, steps) => `
<figure class="loop">
  <h2>${esc(heading)}</h2>
  ${anim ? `<input type="checkbox" id="play-${id}" class="play"><label for="play-${id}">Play the animation</label>` : ""}
  <p class="note narrow">On a narrow screen this figure scrolls sideways.</p>
  <div class="still">${still}</div>
  ${anim ? `<div class="anim">${anim}</div>` : ""}
  ${steps ? `<figcaption><ol>${steps.map((t) => `<li>${esc(t)}</li>`).join("")}</ol></figcaption>` : ""}
</figure>`;
  return `<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="robots" content="noindex">
<meta http-equiv="Content-Security-Policy" content="default-src 'none'; style-src 'unsafe-inline'; base-uri 'none'; form-action 'none'">
<title>Figures drawn by a script: mockup</title>
<style>
  body { margin: 0 auto; max-width: 46rem; padding: 0 16px 48px; font-family: ${FONT}; line-height: 1.45; color: ${BLACK}; background: ${WHITE}; }
  h1 { font-size: 1.5rem; } h2 { font-size: 1.125rem; margin: 0 0 8px; }
  figure.loop { margin: 32px 0; padding: 12px; border: 2px solid ${LINE}; border-radius: 8px; }
  figure.loop svg { display: block; width: 100%; min-width: 640px; height: auto; }
  /* Three panels side by side are unreadable at phone width, so the figure keeps a readable size and scrolls sideways there. */
  .still, .anim { overflow-x: auto; }
  .narrow { display: none; }
  @media (max-width: 700px) { .narrow { display: block; margin: 0 0 4px; } }
  .play { width: 24px; height: 24px; margin: 10px 8px 10px 0; vertical-align: middle; accent-color: ${ORANGE}; }
  .play + label { font-weight: 700; display: inline-block; padding: 10px 0; }
  .play:focus-visible { outline: 3px solid ${BLACK}; outline-offset: 2px; }
  .anim { display: none; }
  .play:checked ~ .anim { display: block; }
  .play:checked ~ .still { display: none; }
  figcaption ol { margin: 8px 0 0; padding-left: 1.4rem; }
  .note { color: ${MUTED}; font-size: 0.9375rem; }
  @media print { .anim { display: none !important; } .still { display: block !important; } .play, .play + label, .narrow { display: none !important; } figure.loop svg { min-width: 0; } }
</style>
</head>
<body>
<h1>Figures drawn by a script: mockup</h1>
<p class="note">A mockup for the owner's ruling, not part of the site. Each figure shows its still until you tick Play; the still is what a Word file, a PDF or a printout would carry. This page has no script. Written by <code>make.mjs</code>; do not edit by hand.</p>
${fig("linearize", "A new column straightens the curve", linearizeStill(), linearizeAnimated(), LIN_STEPS)}
${fig("crt", "The three regions of the tube", crtStill(), crtAnimated(), CRT_STEPS)}
${fig("agree", "Do two measurements agree?", agreeStill(), null, null)}
</body>
</html>
`;
}

export const FILES = {
  "linearize.svg": linearizeAnimated, "linearize-still.svg": linearizeStill,
  "crt.svg": crtAnimated, "crt-still.svg": crtStill,
  "agree-still.svg": agreeStill, "loops.html": loopsPage,
};

if (process.argv[1] && import.meta.url === pathToFileURL(process.argv[1]).href) {
  const here = dirname(fileURLToPath(import.meta.url));
  for (const [name, draw] of Object.entries(FILES)) { writeFileSync(join(here, name), draw()); console.log("wrote " + name); }
}
