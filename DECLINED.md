# Declined decisions

Full entries for decisions the owner rejected, same format as `DECISIONS.md`,
which carries a one-line index of each. Not loaded by default; search it
before proposing anything resembling an indexed decline. Declines do not
expire; re-proposing one requires stated new evidence.

### D-0003  Name the site in text, never the logo
- status: declined
- proposed-by: claude
- ruled-by: owner
- date: 2026-09-21
- decision: Identify the site as "Oregon State University, Department of Physics" in plain text, and never use the official logo.
- rationale: Declined because the owner answered "yes, we're going to put the official logo on it" when offered text only as one of the options (D-0002). The option came from the first brainstorm round, where text-only naming looked like the safe way to follow the policy against unit logos. It was also meant to keep a draft site from looking university-endorsed.
- alternatives: logo after the license settles, or logo now; timing is open in D-0011.
- binds: site/, tools/render.py

### D-0017  Add a light grid pattern to the header area
- status: declined
- proposed-by: claude
- ruled-by: owner
- date: 2026-09-21
- decision: Use the brand guide's basic grid pattern, at low contrast, in the landing page header area only.
- rationale: Declined by the owner in chat 2026-09-21; no reason was stated. As proposed: It is the brand guide's approved "feels like OSU" element. Only the landing page gets it, because sims have no height to spare.
- alternatives: no pattern.
- binds: site/landing

### D-0021  Keep the system font inside sims
- status: declined
- proposed-by: claude
- ruled-by: owner
- date: 2026-09-21
- decision: Pages built by the site use Open Sans (D-0006), but the published sims and their injected bar keep the system font stack.
- rationale: Declined by the owner in chat 2026-09-21: "Sims can adjust their font." How is open in D-0026. As proposed: A spec gap caught before code. The sim's Content Security Policy is `default-src 'none'` with no `font-src`, which blocks every font, embedded ones included. The policy lives in the sim's source, which LEDGER 51 keeps byte for byte. So D-0006's "keeps sims inside their no-network policy" cannot mean sims get Open Sans.
- alternatives: add `font-src data:` to the sim's policy (edits the untouchable source); rewrite the policy in the published copy only (the copy would no longer match the file that ships to students).
- binds: D-0006, tools/render.py (SIM_CHROME)

### D-0093  Keep instructor notes and rubrics git-ignored in this repo
- status: declined
- proposed-by: owner
- ruled-by: owner
- date: 2026-10-07
- decision: Instructor notes and rubric workbooks kept in this repo's working tree, git-ignored, never tracked.
- rationale: Declined by the owner in the critique round of 2026-10-07, choosing the private instructor repo (D-0081). As proposed (chat, 2026-10-06; spec 3.11): never tracked in a repo that will be public. Against it: an ignored file has no history, which the rubric lockstep needs; it is not durable (charter floor 12); a check that reads ignored files cannot run in CI and passes everywhere but one machine (floor 2); one `git add -f` would put answer keys into a public repo's permanent history.
- alternatives: tracked in the private instructor repo (D-0081, chosen).
- binds: spec 3.11 and section 7; LEDGER 2

### D-0094  A no-print pre-scan of the originals before any is read
- status: declined
- proposed-by: claude
- ruled-by: owner
- date: 2026-10-07
- decision: Before any in-scope original is read, a script prints counts and locations only (document properties, comment and revision authors, `people.xml`, email and nine-digit patterns); only flagged spots are read, by the main session or the owner (critique F3).
- rationale: Declined by the owner, 2026-10-07: "These are lab handouts; no student PII is in them. Is there still any need for a pre-scan?" With his word recorded as the vetting ruling (D-0084), the pre-scan's one remaining job, finding names in metadata, belongs to the strip (D-0086). As proposed: "never quoted in a report" protects the report, not the reader's context, so delegated vetting put unvetted text into more transcripts. A pre-scan cannot see a name in prose in any case.
- alternatives: the owner's word plus a stop-and-report line in readers' prompts (D-0084, chosen).
- binds: spec sections 6 and 9.1

### D-0095  Hold pass 6 until the paper-or-typed decision is made
- status: declined
- proposed-by: claude
- ruled-by: owner
- date: 2026-10-07
- decision: Passes 1 to 5 proceed; pass 6 (the template) starts only once typed reports are ruled, or once the owner rules that B ships regardless (critique F7).
- rationale: Declined by the owner, 2026-10-07: "B ships regardless and record the reason: if paper wins, the templates already exist and serve as the starting point for the paper worksheets." As proposed: if paper wins, the template has no user.
- alternatives: B ships regardless (D-0074, chosen).
- binds: spec 3.3 and section 6

### D-0096  No target term for the templates until the paper decision and the license settle
- status: declined
- proposed-by: claude
- ruled-by: owner
- date: 2026-10-07
- decision: Set no term for students to have the templates; revisit when the paper decision or the license (D-0073) settles (critique finding 5).
- rationale: Declined by the owner, 2026-10-07, choosing Winter 2027 with the template's own distribution ruling (D-0080). As proposed: two unruled gates stood between a template and a student, and a date set first would drive the pass order for a file the draft notice says is not for distribution.
- alternatives: Winter 2027, distribution ruled (D-0080, chosen); Spring 2027.
- binds: D-0052, spec call 4.3

### D-0097  Build the template after pass 3 rather than after all 18 conversions
- status: declined
- proposed-by: claude
- ruled-by: owner
- date: 2026-10-07
- decision: Amend rule 3.10: once pass 3 has converted the two hardest handouts and PH 211's six, build the template on those fixtures; every later lab gets one as it converts, and a structure first seen in pass 4 or 5 adds its case there.
- rationale: Declined by the owner, 2026-10-07: "3.10 holds; Winter slips" (D-0080). As proposed: the Winter 2027 target and the hardest-two-first order, both ruled the same day, were new evidence against 3.10, since the hardest structures would be converted by the end of pass 3.
- alternatives: 3.10 with a cut-off date; 3.10 holding and the date slipping (D-0080, chosen).
- binds: spec 3.10 and section 6

### D-0098  Cross-reference each converted handout against its instructor notes during the conversion passes
- status: declined
- proposed-by: claude
- ruled-by: owner
- date: 2026-10-07
- decision: Once per course in passes 3 to 5, a Sonnet dispatch compares each converted handout with its instructor notes; findings name misalignments only and land in the instructor repo (spec section 6; critique finding 10 kept it).
- rationale: Declined by the owner, 2026-10-07, who moved it to a separate pass after the rest of the work (D-0083), taking F12's point that in a format-only phase its findings change nothing, without F12's deletion: "F12 but instead of deleting it and waiting until content changes, we do it in a separate pass once the rest of the work is done."
- alternatives: deleted until content changes begin (F12); pass 7 with a named job (D-0083, chosen).
- binds: spec sections 6 and 7

### D-0146  A skim-only dry run by a TA before a stretch ships
- status: declined
- proposed-by: claude
- ruled-by: owner
- date: 2026-10-15
- decision: Before students see a page with collapsible sections, a TA runs the lab from it with every section closed and none opened; valid data, or it does not ship.
- rationale: Declined by the owner, 2026-10-15: "Skip the dry run gate." As proposed, it was the check behind the rule that the always-visible text alone must produce valid data. Context (Claude): sandbox labs are not a course's graded handouts, and D-0143's rule R5 keeps stretches out of converted labs, so the question returns when a stretch is first proposed for one.
- alternatives: none built; R5 (D-0143).
- binds: D-0143

### D-0147  PH211H, 212H and 213H as the sandbox course codes
- status: declined
- proposed-by: owner
- ruled-by: owner
- date: 2026-10-15
- decision: The sandbox courses are coded PH211H, PH212H and PH213H.
- rationale: Superseded at the owner's word, 2026-10-15, by PH 211 Sandbox, PH 212 Sandbox and PH 213 Sandbox ("That works."; "Sandbox."). OSU's Ecampus schedule lists "PH 211 or PH 211H" as the PH 212 prerequisite, so on a public page PH 211H reads as the Honors course.
- alternatives: the Sandbox names (D-0144, chosen).
- binds: D-0144

### D-0148  Sandbox courses unlisted, reached by address only
- status: declined
- proposed-by: claude
- ruled-by: owner
- date: 2026-10-15
- decision: The sandbox courses are reachable by address and a small `/sandbox/` page, and absent from the course tiles, tabs and navigation.
- rationale: Declined by the owner, 2026-10-15: "Listed within the site is fine, but to be clear I want it part of the existing osu-physics-labs.pages.dev site, not a separate site." As proposed, it kept students and colleagues from meeting edited copies of co-owned labs presented like courses.
- alternatives: listed in their own group on the course index (D-0144, chosen).
- binds: D-0144

### D-0063  Ask OSU Digital Experience about the domain and the logo in one conversation
- status: declined
- proposed-by: owner
- ruled-by: owner
- date: 2026-12-08
- decision: The owner asks OSU Digital Experience, in one request, (a) whether the site may live at a physics.oregonstate.edu address, and (b) whether the logo files may be redistributed in a public repo and shown on the deployed site. Until they answer, the site stays on its Cloudflare Pages address and the logo stays under D-0007's exclusion. The owner raised the domain request; the logo question was added to the same request on the lean of D-0064.
- rationale: Declined by the owner, 2026-12-08: "D-0063 declined. I might re-raise it later if it ever matters." As proposed (2026-10-02): The owner said the domain is open and may be requested from OSU Digital Experience, and that the logo files were behind a login and may have to be dropped while the prose stays (chat, 2026-10-02). Both questions go to the same kind of office, and one answer may settle both. This is the follow-through of D-0001 and D-0012 (a compliant site, shown to University Marketing, eventually under physics.oregonstate.edu).
- alternatives: ask about the domain alone and decide the logo privately (leaves a trademark question unanswered in a public repo); drop the logo now (loses the branding D-0002 ruled on before anyone has said it is not allowed).
- binds: D-0001, D-0002, D-0007, D-0012
- test: none; the answers are recorded as new entries when they arrive.

### D-0207  The originals' hard page breaks are carried as an empty `::: page-break` div, into the Word download and the PDF only
- status: declined
- proposed-by: claude
- ruled-by: owner
- date: 2026-12-08
- decision: Part B of `docs/superpowers/specs/2026-11-23-word-pagination-design.md`. (1) A hard page break in an original becomes an empty fenced div, `::: page-break` then `:::`, immediately before the block that follows it; nothing else makes one. (2) Word: `tools/filters/landscape.lua` writes a paragraph holding only `<w:br w:type="page"/>`, the form the originals use. PDF: `themes/modern.css` prints `.page-break { break-before: page; }`. The web page and the HTML download show nothing; the Markdown download is the source. (3) All 33 breaks in the 15 originals are carried as the originals have them (30 before a heading, 1 before a table, 2 before a paragraph), inserted once by a script kept outside the repo that asserts each target is found exactly once. In the 3 re-baselined handouts (7 breaks) this is a ruled format change citing this entry (D-0195); the other 12 handouts stay `converted`. (4) `docs/conversion-spec.md` gains the rule. (5) Checks: `tests/test_page_breaks.py` holds each `converted` source's markers equal to its original's breaks by following text; each Word download holds one page break per marker; Lab 3's PDF starts a page with "Part 1: Uncertainty in a Single Measurement"; the owner's check of PH 211 Lab 3 and PH 212 Lab 3 in Word and Google Docs. No WCAG effect. (6) Its own PR, after D-0206's.
- rationale: Declined by the owner, 2026-12-08 ("Yes, rule both", asked "Rule D-0219 as drafted and decline D-0207?"), on his question: "The files will change and where each header begins will change, so the originals would slowly become a stale reference." Replaced by D-0219. As proposed (2026-11-23): The owner's Word check of PH 211 Lab 3, 2026-11-23: "page should break before 'Part 1: Uncertainty in a Single Measurement' but it does not", then "Part 1 header shows up on page 1". Claude, from the originals: the conversion drops every hard page break (33 in 15 handouts), and no ruling covers it. Probed 2026-11-23: Pandoc reads the empty div as an empty block, and with three in PH 211 Lab 4 both Word checks pass unchanged. `::: landscape` (pass 4) is the precedent: a print-layout fact from the original, carried as a div and ignored on screen. Cost, named in the spec: D-0192 keeps the PH 211 appendix headings and their link lists, so the breaks before Labs 4 to 6's reference appendices will start pages holding only that short list. The owner, 2026-11-23, to four leans including this form and scope: "Take all four".
- alternatives: a class on the heading with a div for the three other cases (two forms); choosing breaks one by one (no record to check a judgement against); breaks on screen; leaving them out
- binds: D-0168; D-0192; D-0195; D-0198; D-0203; D-0206; docs/conversion-spec.md; tools/filters/landscape.lua; themes/modern.css
- test: tests/test_page_breaks.py; the Word download count; Lab 3's PDF; the owner's check
