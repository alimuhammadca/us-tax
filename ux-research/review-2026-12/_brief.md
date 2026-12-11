# Brief: UI/UX analysis of the whole application (2026-12-10) - ANALYSIS ONLY

You are one of several reviewers. The owner wants a complete UI and UX analysis "down to very minute details", from all
angles. **No implementation: do not edit any file under us-tax-ui / us-tax-be / yamls, do not commit, do not push, do not
deploy, never touch production.** Your only outputs are files under `C:/us-tax/ux-research/review-2026-12/`.

## The product
US individual tax return web app (tax year 2026). Angular 21 + PrimeNG, zoneless. UI source `C:/us-tax/us-tax-ui/src/app`
(shell/, forms/ ~458 component files, components/, auth/, account/, payment/, support/, messages/, styles in
`C:/us-tax/us-tax-ui/src/styles.scss`). Sidebar per person tab: Statements -> Incomes -> Deductions -> Personal -> Tax Return.
Three kinds of screens:
1. **Statement screens** (Form W-2, 1099-*, 1098-*, K-1 ...): look like the IRS paper form. LAYOUT IS FROZEN.
2. **Tax return forms** (Form 1040, schedules, other forms; previews): look like the IRS form. LAYOUT IS FROZEN.
3. **Personal input screens** (everything the user answers: filing status, identification, employment income, deductions ...):
   fully open to redesign. This is where most of the analysis goes.
For 1 and 2 only the UI *around* them is in scope (finding, adding, upload, toolbar, navigation, help, print, wrappers).

## Owner's direction (2026-12-10) - treat as requirements
- Laptop only. No phone layout. Judge at 1366x768, 1440x900 and 1920x1080.
- The navigation model may change (guided flow vs today's list). Brand and colours may change; the product NAME stays (TaxBeans).
- Main customer is undecided: the owner cannot say. Assume ordinary filers who are NOT tax people: they do not understand
  technical language and will not remember form numbers. Every label, note, help text and warning must work for them.
- Goal: save the user's time; never confuse.
- Tax Return section today lists ALL possible return forms (for debugging). Production must show only the forms relevant to
  this return, ordered Form 1040 first, then schedules, then other forms.
- Each return form has Print. Also wanted: one action that zips all the return forms and downloads them.
- "Show all fields" on each return form is a debugging aid; it must not show in production.
- Design must be consistent across all screens; inconsistencies are findings.
- Input screens: some are very long. A user must not see sections/questions that are not relevant (gated sections exist for
  this). Look at screen length, section hierarchy (section / sub-section / question), and the flow/order of questions.
- UI, not only UX: gaps between sections, questions, instructions and boxes; shapes and sizes of boxes; alignment.

## How to write findings
One file per reviewer in `findings/`, markdown. Each finding:
`### <ID> <short title>` then: Screen(s) (form id + component file:line) | Kind (UX / UI / Language / Consistency / A11y /
Trust) | Severity (High = blocks or misleads, Medium = slows or confuses, Low = polish) | What the user sees (concrete, quote
the text) | Why it hurts | Suggested direction (one or two lines, no code) | How many screens share it.
Prefer patterns over one-offs: when the same issue appears on many screens, write it once and list the screens. Give counts.
Quote real labels. Plain words; no speculation presented as fact - if you did not see it, say "from code, not seen live".
End the file with: top 10 issues, and what you did NOT cover.
Existing material: `C:/us-tax/screen-review-checklist.md` (777 lines, the house checklist), `C:/us-tax/ux-research/`
(TurboTax 2024 and H&R Block 2025 desktop studies, cross-product-patterns.md).

## Live app
Dev servers are already running: UI http://localhost:4200, backend http://localhost:8080. Do NOT start, stop or restart them,
and run no Maven/npm build. Only the reviewer explicitly told to use the browser may log in (one shared test account, not
parallel-safe); everybody else works from source and from the captured screenshots/metrics in `screens/` and `data/`.
Keep your final message short: file written, counts by severity, top 5.

## Owner's addition (2026-12-10, later)
- Think about what is MISSING, not only what exists: e.g. the flow to submit a return online (cannot be built yet, but must be
  thought through), how users are shown the issues in their input, and what interface they get to correct or override them.
  "Think everything." Note any missing piece you notice in your area under a heading "Missing".
