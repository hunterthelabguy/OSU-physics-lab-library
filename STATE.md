# State

Volatile handoff, capped at one screen. Updated 2026-12-15 (after #124).

**Main (2026-12-15).** #124, 2026-12-15: Option D (D-0216, D-0218, D-0223):
banded cards, Tip and step labels from `tools/filters/labels.lua`, contents
that fit at 510 px, the Lab 1 legends deleted (instructor ledger 61). #123, 2026-12-14: PH 211 Labs 4 to 7 appendix
sections cut to links into the Lab Handbook (D-0192, D-0208); Labs 4 to 7
are all `ruled-change`. #122, 2026-12-14: lists by meaning, all 19 handouts
and the Lab Handbook (D-0222). #119, 2026-12-11: PH 212 Labs 4 to 6 name the
varied and measured variables the right way round (instructor ledger 59);
all three are now `ruled-change`.
Merges of 2026-12-08: #76 question labels as
headings (D-0176; the owner's Word, screen reader and Docs check green),
#77 Word downloads drop the build machine's path (D-0177), #118 "Who did
the work". Earlier: #95 sticky contents column
(D-0210) and #96 list markers (D-0212), 2026-12-04; #61 PH 213 Lab 6 (Word
check waived, D-0214) and #87 strip tool (D-0213), 2026-12-03.

**Reclassification (D-0211, D-0212, D-0215, D-0217, D-0222): landed, #122.**
- #97 to #116 closed unmerged, replaced by #122; their branches are kept.
- #117 `reclassify-all`: PREVIEW ONLY, never to merge. It also carries the
  box-spacing and hint-nesting fix and draft `legend-bullets`.
  Preview: https://reclassify-all.osu-physics-labs.pages.dev

**Owner's direction, 2026-12-15 (chat); none is a ledger entry yet.** Draft
each, paste it, build after his ruling.
- A light/dark toggle on the site: "it would be better to just build a
  toggle into the site". Claude adds: print must stay light whatever is chosen.
- The Markdown download button goes; no `.odt` in its place (he agreed to
  add one only if someone needs it). Amends D-0053.
- The Word handout to look like the website (its boxes are raw OpenXML in
  `tools/filters/questions.lua`, untouched by #124).
- Report template: names, date and Lab Instructor lines, "type your answer
  here". D-0074 to D-0080 already rule the template (pass 6). Its wait on
  the conversions is over, its target is Winter 2027, and it is unbuilt.
- D-0224 (lab-page link colour in dark mode): drafted on local branch
  `lab-link-colour`, waiting on his ruling in that session.

**Ledger: no entry `proposed` (2026-12-08).** That day's triage: 29
ruled, 5 superseded, D-0063 and D-0207 declined; D-0219 ruled (page breaks
never forced, short parts under half a page kept whole; replaces D-0207).
Ruled and unbuilt: D-0019 validator, D-0062 history scan before going
public, D-0064 build without the logo, D-0065 README cold test, D-0066
account holders by role, D-0206 Word tables kept whole with D-0219.

**Handout evaluation (instructor ledger 60, 2026-12-14): landing order.**
(1) the rulings on the instructor repo's main, done; (2) the
reclassification, done; (3) PH 211 Labs 4 to 7 appendix cuts (D-0192,
D-0208), done (#123), so the handbook may change again (D-0201 (3)); (4) next, #124 having landed: 34 approved cuts and two rewords, by course; (5) the
owner's item review: PH 212, PH 213, then PH 211. Every approved passage:
`landing-order.md` in the instructor repo's evaluation folder. CI speedup
declined: "Nevermind, then. Leave it alone." The reword and lengthen lists wait.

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
work. Labs 4 to 7 appendix cuts landed (#123).

**Cut for length 2026-12-08, not re-checked; read STATE.md at `3e415f5`:**
D-0091 TA minutes per report; paper vs typed; D-0057 Word legend box (may
fall to D-0216/D-0218); AI-crawler setting; D-0012 Marketing heads-up and
the OSU IT note; zip phone check; D-0070 measures; D-0051 actions upgrade;
pass 4 and 5 findings (rubric heading pages, 80ch, web-rubric break-out).
