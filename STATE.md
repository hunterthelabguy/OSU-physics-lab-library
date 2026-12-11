# State

Volatile handoff, capped at one screen. Updated 2026-12-11.

**Main (2026-12-11).** #119, 2026-12-11: PH 212 Labs 4 to 6 name the
varied and measured variables the right way round (instructor ledger 59);
all three are now `ruled-change`, so #101, #107 and #115 are reviewed on
them by diff, without the Word check (the owner: "Approve, fix first").
Merges of 2026-12-08: #76 question labels as
headings (D-0176; the owner's Word, screen reader and Docs check green),
#77 Word downloads drop the build machine's path (D-0177), #118 "Who did
the work". Earlier: #95 sticky contents column
(D-0210) and #96 list markers (D-0212), 2026-12-04; #61 PH 213 Lab 6 (Word
check waived, D-0214) and #87 strip tool (D-0213), 2026-12-03.

**Reclassification (D-0211, D-0212, D-0215, D-0217): built, unmerged.**
- Draft PRs #97 to #116, one per handout (19) plus the Lab Handbook; all
  green, none merged. Landing them as one PR would amend D-0211 (4): the
  owner's call. The last to land also pins the [152] totals (D-0217 (3)).
  Each now recomputes PH 211 Lab 1's pinned `<main>` digest
  (`tests/fixtures/main-bodies.json`), which #76 changed.
- #117 `reclassify-all`: PREVIEW ONLY, never to merge. The 20 branches plus
  the box-spacing and hint-nesting fix, draft `legend-bullets` and #118
  (merged since; main goes into this branch without conflict expected).
  Preview: https://reclassify-all.osu-physics-labs.pages.dev

**Option D (D-0216, ruled): the theme PR is not built.** Banded cards, Tip
box, box spacing fix, 2.6rem list indent. Mockups only, on branch
`showcase/2026-11-30-style-guide`, never merged. D-0218 (ruled 2026-12-08):
delete the "As you work through the lab" legend (PH 211, 212, 213
Lab 1) in that PR; the legend drafts on `reclassify-all` never land. The
PR's labels sit on #76's label headings.
Open for the build: "Tip" and "Things to do" written by the filter or drawn
by the theme; the off-palette `--rule` and `--tint`.

**Ledger: no entry `proposed` (2026-12-08).** That day's triage: 29
ruled, 5 superseded, D-0063 and D-0207 declined; D-0219 ruled (page breaks
never forced, short parts under half a page kept whole; replaces D-0207).
Ruled and unbuilt: D-0019 validator, D-0062 history scan before going
public, D-0064 build without the logo, D-0065 README cold test, D-0066
account holders by role, D-0206 Word tables kept whole with D-0219.

**Handout evaluation (2026-12-09, instructor repo `handout-evaluation-spec`).**
Q1 to Q7 ruled (`reviews/2026-12-03-handout-evaluation/rulings.md`); each
library change lands later as a declared, ruled passage (D-0168, D-0195).
Intent sheets wait on its notes-upgrade spec (DRAFT 1). CI speedup declined:
"Nevermind, then. Leave it alone."

**Showcase `showcase/2026-11-24-a11y-gate`: kept (owner, 2026-12-11).** "I
think it should be kept and we earmark an upgrade to a /jimify skill which
was planned in another recent session (not built). Meets JSON Image
Metadata specifications." Unmerged, no PR: the accessibility audit
(`tools/a11y_audit.mjs`), its test, and `PERTURB-REPORT.md` with asks A1 to
A4. The ground-truth script keeps flagging its age. The /jimify plan was
not found in this repo, the config repo's skills or this account's session
transcripts (searched 2026-12-11): locate it before building on it.

**Awaiting the owner**
- `docs/owner-tasks.md`, three open: the problem-solving strategy has no
  worked solution (ask its author for the source); "slams on its breaks";
  its license ask (D-0073, D-0159).
- The license text for the library (D-0007, D-0023); `noindex` stays.
- Unverified since 2026-11-07, re-ask: where the web app zeros the cart
  (PH 211 Lab 6); Vercel project deletion (leaning, 2026-10-02).

**Parked.** Stretch sandbox (D-0143 to D-0145): designed, not built (no
sandbox content on main); its wait on pass 5 is over, current status
unverified. Capstone restructure, web-only rubric (D-0141) after all other
work. Labs 4 to 7 appendix cuts may be planned (D-0208, ruled 2026-12-08).

**Cut for length 2026-12-08, not re-checked; read STATE.md at `3e415f5`:**
D-0091 TA minutes per report; paper vs typed; D-0057 Word legend box (may
fall to D-0216/D-0218); AI-crawler setting; D-0012 Marketing heads-up and
the OSU IT note; zip phone check; D-0070 measures; D-0051 actions upgrade;
pass 4 and 5 findings (rubric heading pages, 80ch, web-rubric break-out).
