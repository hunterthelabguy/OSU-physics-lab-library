# Visual aids for the labs: ideas and mockups (2026-12-20)

Made on the showcase branch `showcase/2026-12-20-sim-ideas` under
`/perturb`. The owner asked for a simulation idea for each lab, to rule on
which are worth building, and added before the go that an animation may do
where a full simulation is not needed. He ruled the animation format
(an animated SVG drawn by a script) and that a Word or PDF copy may carry
either a still or a link back to the page.

Nothing here is ruled, rendered by the build, or linked from a handout.
A mockup, never the source of truth for what the site does. No decision has
come from it yet; when one does, name it here.

## What is here

| File | What it is |
|---|---|
| `catalog.md` | The ideas: 13 for the Lab Handbook, 24 by lab, each with its form, where it would sit, what it carries, its answer risk and a rough cost. Start here. |
| `CRITIQUE-BRIEF.md` | The owner asked for a hard critique of every proposal by subagents before he rules. This is the brief for the fresh session that runs it; its result will be `critique.md`. |
| `index.html` | A page that links the mockups, for opening on a phone. |
| `loops/make.mjs` | The script that draws every figure in `loops/`. Change a number here and run it; never edit the SVG files. |
| `loops/loops.html` | The figures as a reader would meet them: the still shows, and ticking "Play the animation" swaps in the loop. No script on the page. |
| `loops/*.svg` | Each figure alone. A `-still` file is the frame strip for Word and PDF; the other is the loop. |
| `stills/make.mjs`, `stills/stills.html`, `stills/*.svg` | Three more figures, stills only (catalog H1, H3, H5), each panel its own SVG so a phone stacks them. |
| `interval/index.html` | Scrubber: "Push an Interval Through a Formula" (catalog H9). |
| `range/index.html` | Sim: "How Wide a Range?" (catalog H10). |
| `*/test.mjs` | Each folder's checks. |

## Open and run

Each page opens from disk with a double click; nothing loads from a
network. To redraw the figures and run the checks, from this folder:

    node loops/make.mjs
    node loops/test.mjs
    node stills/make.mjs
    node stills/test.mjs
    node interval/test.mjs
    node range/test.mjs

CI does not run these: the `verify` job runs `sims/*/test.mjs` only. A
piece that moves to `sims/` brings its test under CI with it.

## What each feature is for

**The Play tick box (loops page).** A loop that starts by itself and runs
longer than five seconds needs a way to pause it (WCAG 2.2.2). Here nothing
moves until the reader ticks the box, and unticking stops it. The still is
what a reader sees first, what prints, and what a Word or PDF copy carries.

**The numbered list under each figure.** The same steps in words, for a
reader who cannot see the figure and for one who wants to check what they
saw. Each SVG also carries a title and a description.

**Linearization loop.** The points slide sideways by unequal amounts, so
the spacing between them changes (corrected after `critique.md`: the first
wording, that every point moves by a different amount, was false; the
moves are symmetric about the middle of the axis).
That is the feature that separates "calculate a new column" from "zoom the
axis": a zoom would move every point in proportion. The tiles and their
masses are invented so the figure belongs to no lab.

**CRT loop.** Dots are drawn at equal time steps, so wide spacing means
fast. The path is computed from constant acceleration in each of the
handout's three regions and the test holds it continuous at the two
boundaries. One fixed beam and no controls: it shows the model the handout
states and cannot be used to take data.

**Agreement strip.** The middle panel repeats the left panel's two values
with larger bars, so the only thing that changed is the uncertainty.

**One SVG per panel (stills page).** The three-panel strips in `loops/` are
one wide picture, and at phone width their text is under half its
drawn size (a 720-unit picture in a 343 px column); that page now scrolls the strip sideways as a stopgap. The
stills page draws each panel as its own picture in a row that wraps, so a
phone stacks them at full size. A mined strip should be redrawn this way.

**Quadrature triangles.** The larger leg is the same length in all three
panels, so the eye compares only how much longer the long side is.

**Ruler.** Drawn large, one centimetre across the panel, so the gap between
two marks is wide enough to show an edge inside it.

**The two plots.** The same five points twice. The numbered markers on the
complete plot match the numbered list under it.

**Interval scrubber.** The shaded column is the interval in x and the
shaded row is the interval in w; the curve is what turns one into the
other. The table reports w the way PH 212 Lab 3 has students do it: the
middle of the two results, plus or minus half their difference.

**Range sim.** Both rules give y = 100 at x = 100, so the size of a reading
gives nothing away. The x axis of each graph always runs from 0 to 100 and
the measured part is shaded, so a narrow range looks narrow. The open
circle is where the fitted line meets x = 0: the wrong rule's line misses
zero, which is the check R² cannot make over a narrow range. The test
measures this on 2,000 seeded machines per case.

## What a mined copy still needs

- Open Sans as data: URIs (D-0026). The mockups name it and fall back to
  the system font.
- The sims' header bar and logo, a spec, and a `proposed` decision entry.
- Wording ruled by the owner. Every sentence a student would read here is a
  draft.
- For a figure in a handout: a ruled change to that handout (D-0168), and a
  rule for how the build embeds a script-drawn SVG and its still.
