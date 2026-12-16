# Read-only screen investigation brief (2026-12-14)

You investigate one or more input screens of a US tax return app (tax year 2026) before their redesign. You change NOTHING: no
edits in the repos, no Maven, no Karma, no e2e (another agent uses the shared e2e account and the dev servers), no git writes, no
background jobs. You MAY write your report file(s) in the scratchpad folder named in your task.

## Read
1. Research rules and sources: `C:/Users/alimu/AppData/Local/Temp/claude/9ad50816dc0c7184/5c0ffef6-bfb2-4d3e-9785-5bf752aa5428/scratchpad/research_brief.md`
   (IRS texts on disk first - `C:/us-tax/docs/books/2026`, `C:/us-tax/docs/IRS-Forms/2026`; TurboTax decoded screens; H&R Block
   .cxml screens; never present memory as evidence; say "not found").
2. The screen's review page in full: `C:/us-tax/ux-research/review-2026-12/forms/md/<tab>__<form-id>.md` (look at referenced tiles /
   screenshots under `C:/us-tax/ux-research/review-2026-12/` with the Read tool).
3. The standard `C:/us-tax/ux-research/review-2026-12/forms/_standard.md` (S1-S60) and `C:/us-tax/screen-review-checklist.md` - later
   owner rules win over the review page: sidebar names table (names.json + gen.py), word rules ("you" / "work out" / Clear, Clear all,
   Remove, Delete / Add + thing), one required mark only when a blank stops the return, MM/DD/YYYY, year-free names, every Yes / No is
   the shared `<app-yes-no>` control, no new saved field / migration / field delete without the owner, no layout change to Tax Return
   or statement forms; dependents are not always children; on a dependent's tab "you" is the signed-in parent and the dependent is
   called by first name.
4. The screen's code: UI component(s) under `C:/us-tax/us-tax-ui/src/app/forms`, help data, specs, how the shell lists it on the
   dependent's tab (and the production relevance rule in `utils/screen-relevance.ts`); backend readers in
   `C:/us-tax/us-tax-be/src/main/java` (entity, mapper, compute), the intake yaml in `C:/us-tax/yamls`, e2e specs in
   `C:/us-tax/us-tax-be/e2e/tests` (grep the form id).
5. Owner decisions already made for the dependent's tab (2026-12-14): a dependent's own-return input screens are listed only after
   the user says the dependent needs their own return (both competitors keep a child's return separate); one place to add a
   dependent; the dependent's own return gets the household's address (changeable) and its own digital assets question (owner
   2026-12-13, N-36 (8)); a young child's own-support answer is pre-set No, changeable.

## Deliver per screen (dense; tables where they fit)
A. Possible defects: the page's list, the "Tax wording to verify" points, plus anything you find - REAL / NOT REAL / ALREADY FIXED,
   with file:line evidence and a small hand-worked example where a figure changes.
B. The page's "Not checked" items: read the code paths and describe each state precisely; compare the yaml field by field with the
   screen's payload keys, the saved columns and what compute reads (table; list mismatches); check every help text against the IRS
   text (list wrong sentences with the IRS sentence).
C. Each "Question for the owner" on the page, researched: IRS text; TurboTax; H&R Block; verdict SETTLED BY IRS TEXT / IRS SILENT
   BOTH COMPETITORS AGREE / OPEN FOR THE OWNER, with a recommendation and a small example.
D. A build list: every finding, label rewrite, note, hide-when-not-relevant, ask-once, fill-in, quick win, bigger change and
   suggestion for the standard - DO / ADAPT (which later rule) / NEEDS OWNER (why) / SKIP (why); what the competitors do better;
   the e2e specs and unit tests that pin today's behaviour.
E. What you did not verify.

Write each screen's full report to `scratchpad/screen_<form-id>_investigation.md` (Write tool) and end with a short final message:
per screen, the file path, the count of REAL defects, the open owner questions in one line each.
