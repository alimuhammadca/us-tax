# Common rules for a screen build agent working in SEPARATE working copies (2026-12-13)

You build one input screen's redesign and defect fixes for a US tax return app (tax year 2026, 2026 returns only).
Two other agents work at the same time on other screens; one of them owns the shared e2e account and the dev servers.

## Where you work
- Backend: ONLY your backend working copy (given in your brief; a git worktree of `C:/us-tax/us-tax-be` on its own branch).
  Maven runs there only (`./mvnw -q -o test -Dtest=...`; if the first offline run cannot resolve something, drop `-o` once).
  The first run compiles everything and can be slow: run `./mvnw -q -o test-compile` on its own first.
- UI: ONLY your UI working copy (a git worktree of `C:/us-tax/us-tax-ui`; `node_modules` is a link to the main install - never
  delete, clean or reinstall it). Karma there: `npx ng test --watch=false --include=<glob>`; type-check with
  `npx ngc --noEmit -p tsconfig.app.json`. Do not run `ng build` or `npm start`.
- NEVER edit the main trees `C:/us-tax/us-tax-be` or `C:/us-tax/us-tax-ui`, and never run e2e: the shared test account and the
  dev servers belong to another agent. Write and update e2e specs in YOUR backend copy (`e2e/tests`), do not run them - I run
  them after merging. NEVER edit the notes in `C:/us-tax` (history.md, rules.md, outstanding.md, screen-review-checklist.md,
  the review standard, yamls): instead put the exact text for each notes file in your final report (I write them).
- Commit your work on your branch in each copy at the end (`git add -A` is fine INSIDE your worktrees only - they hold nothing
  else; message "wip: <screen>"), so I can cherry-pick it. Do not push, do not merge, do not touch other branches.

## Read first
- `C:/us-tax/CLAUDE.md`.
- The review standard `C:/us-tax/ux-research/review-2026-12/forms/_standard.md` (S1-S60) and `C:/us-tax/screen-review-checklist.md`
  (items 1-33; apply it). Every Yes / No question is the shared `<app-yes-no>` control (S60, `components/yes-no.component.ts`).
- The screen's investigation report and owner answers (path in your brief) - it is your work list. Verify each item against
  the current code before changing it.
- At least two recently redesigned screens for the look (`components/about-person-form.component.ts`,
  `forms/form-digital-assets*.ts`, `forms/form-address-taxpayer.component.ts`).

## Owner rules (do not break)
- IRS texts are the only reference (`C:/us-tax/docs/books/2026`, `C:/us-tax/docs/IRS-Forms/2026`; if no 2026 edition, the latest
  on file, and say which). Where the IRS text contradicts anything (including an owner answer), the IRS text wins - report it.
- Words: speak to "you" (the spouse's copy speaks ABOUT your spouse); "work out", never compute / calculate / figure; buttons
  Clear / Clear all / Remove / Delete / Add + thing; never "taxpayer"; name forms in full on first mention; dependents are not
  always children. One required mark, only on a blank that STOPS the return (red sentence and aria-required follow it).
  Dates MM/DD/YYYY. Year-free field names (no "2026" in a key or column).
- NO new saved field / migration / field delete unless your brief says it is approved. NO change to the layout of any Tax
  Return form or statement form. Sidebar names come from `names.json` + `gen.py` (the generated table); a new name only if your
  brief gives it.
- Blocking messages say where to go or what to change ("open the ... screen"); a stop that cannot be passed goes in
  `NonOverrideableFlags`. Put new backend logic in small classes: `TaxReturnComputeService` is near the JVM constant-pool limit
  - one-line call sites only.
- Every change has a unit test (JUnit without @QuarkusTest; Karma), with figures hand-worked from the IRS text.
- Migrations: next free number is given in your brief; Liquibase header like the neighbours; register in
  `db.changelog-master.xml`; column names match the entity `@Column`; no comment line starting with "-- property"; check
  `changes/*.sql` for trigger functions that read a column you change; a new uid-scoped table goes in `UserDataBulkDelete`.
- Guards to run in your backend copy at the end: `BlockingFlagMessagesTest, NonOverrideableFlagMessagesTest,
  FlagFormLinksDriftTest, RequiredFieldErrorsTest, YearFreeFieldNamesTest, ScreenNamesDriftTest`, then `FlagWordsGuardTest`
  alone (~150-200 s), then the whole backend suite in alphabetical chunks each under 170 s (e.g. `-Dtest='A*,B*,C*'`; report
  each chunk). UI: the screen's specs, `all-components`, `yes-no-guard.spec.ts`, and anything you touched.
- Mechanics: Read / Edit / Write tools; a scripted edit must assert one match per file, keep line endings, and be reported.
  Never start a background job on purpose; every command in the foreground and under 170 s (if the harness moves one to the
  background, wait for it and start nothing else meanwhile).
- Do not ask me questions: put each open question in your report with a recommendation and a small example, and keep working.

## Final report (your final message)
Lead with what I must know before merging (migrations, files touched outside the screen, anything risky). Then item by item
against the investigation's lists: done / adapted (how) / not done (why, what it needs). New or changed flag codes with
message text and whether they can be overridden. Tests added and run with counts; suite chunks; e2e specs written or changed
(not run) and which existing specs to run after the merge; anything not verified; the exact notes text for history.md (a
top entry), rules.md, outstanding.md (a new entry with an index line), screen-review-checklist.md (rows / item), the
standard (new S rules if any); open questions with recommendations; the commit hashes on your two branches.
