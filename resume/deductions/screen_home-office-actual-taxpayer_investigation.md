# Home office, Form 8829 (`home-office-actual-taxpayer`) - read-only investigation (2026-12-19)

Sources: review page `taxpayer__home-office-actual-taxpayer.md`; UI `forms/form-home-office-actual.component.ts` (554 lines),
`data/home-office-help.ts`, `utils/screen-relevance.ts:110-111`, `utils/dependent-screens.ts:27-56`, shell 704-705 / 757-758 / 1388-1390 /
2311-2337; backend `TaxReturnComputeService` 22300-22345 (carryover aggregate vs per office), 22440-22460 (routing), 24240-24370
(`computeHomeOfficeDeduction`, `sumAppliedPerOfficeCarryover`), 42950-42993 (`withHomeOfficeScheduleAParts`, HOME_OFFICE_SCHEDULE_A_OVERLAP_CHECK,
blocking), `ScheduleCHomeOfficeRules` (FORM_8829_MORTGAGE_INTEREST_NOT_DIRECT, HOME_OFFICE_NOT_MATCHED_TO_BUSINESS_*), `Wave2FieldsW3a`
(line 8), `HomeOfficeCarryoverBridge`, `HomeOfficeUntaken`, `personal/HomeOfficeMapper.java`; yamls `home-office-actual-taxpayer.yaml` /
`-spouse.yaml`. IRS: **2026 draft Instructions for Form 8829** (`docs/books/2026/i8829.pdf`), 2026 Form 8829. Competitors: TurboTax
static screens fdi10103864, fdi10103877/78/79, fdi10103868, fdi10103882, fdi1616, fdi1628, fdi10102655, fdi10102658; H&R Block
`F8829SE.cxml` (installed 2025), `H&RBlock2025.md` 1178-1180.

Copies (all one component):
- Spouse `home-office-actual-spouse`: "your spouse" wording, spouse's Schedule C names, saves `spouseHomeOffices`. The page's grammar slip
  ("figure") is fixed: subtitle now "your spouse works out" (`homeOfficeSubtitle`).
- **Dependent `home-office-actual-dependent` (V798.6)**: same component with `[dependentId]`; reads/saves the dependent-scoped envelope
  (`getDependentScopedForm` / `saveDependentScopedForm`, "you" keys `taxpayerHomeOffices`); business names from the dependent's own Self-employment
  and business screen (`dependentScheduleCNames`); gate pre-answer from that screen's `homeOfficeMethod`; links to `business-income-dependent`;
  title "Home office (<first name>)", questions name the dependent ("Did Emma use part of the home ..."). Listed only when the dependent has their
  own return AND a business (`DEPENDENT_BUSINESS_SCREENS`, `dependentOwnScreenApplies`) or saved answers - matches the owner's 2026-12-14 rule.
  Differences that are wrong: help popups still say "you/your" (= the parent on that tab) - A4; the "also entered on Standard or itemized
  deductions?" question is asked although the dependent's tab has no such screen - A5. Backend: `HomeOfficeMapper` / `PersonalResource` /
  `DependentLine1Forms` / `DependentRowsCleanup` register it.

## A. Possible defects

| # | Item | Verdict | Evidence / example |
|---|---|---|---|
| A1 | Gate Yes with no Schedule C business opens all 30+ boxes under the warning | REAL (UI) | template :104-124 - warning shows, cards still open; compute then has no business to attach to (advisory HOME_OFFICE_NOT_MATCHED, not blocking). Warning text now has a link (page point "plain text" ALREADY FIXED). |
| A2 | Two carryover pairs (screen level + per office) | REAL (clarity, not a figure) | compute treats the per-office value as a restatement: the aggregate is reduced by applied per-office amounts and the rest goes to the first office without its own value (:22322-22335, :22447-22460) - $500 in both places counts once. Help `carryover` explains it, but a user cannot see that on the screen. IRS: carryover is per Form 8829 and "Use a separate Form 8829 for each home" (i8829 Purpose). |
| A3 | No check that the office area is not larger than the home; no check on stop date (in 2026, after start) | REAL (validation) | `missingAnswers` :458-469 only checks blanks; compute silently uses `bizSqft.min(totalSqft)` (:24254) - a typo of 1,500 / 150 sq ft becomes 100% business use. |
| A4 | Help popups say "you / your" on the spouse and dependent copies | REAL (wording) | `HOME_OFFICE_HELP` is static ("used exclusively and regularly as your principal place of business", "The date you first used the home"); on a dependent's tab "you" is the parent (owner rule). |
| A5 | Dependent copy asks "Are the full mortgage interest and real estate taxes also entered on Standard or itemized deductions?" | REAL (dependent UI) | the dependent's tab has no Standard or itemized deductions screen (`dependentDeductionItems` = Schedule 1-A + this). i8829 lines 9-11: "If you claim the standard deduction, you will not include any mortgage interest ... on line 10"; compute moves them to lines 16/17 itself (help `expenses`). Hide it on the dependent copy (not verified how the dependent's own return treats a Yes - see E). |
| A6 | Carryover labels give THIS year's line ("Operating expenses not deducted last year (line 25)") while the user copies from last year's line 43 / 44 | REAL (label) | i8829 line 25: "Enter any amount from your 2025 Form 8829, line 43"; line 31: "... line 44". Help says it; labels don't. |
| A7 | Disabled "Indirect only" box in the direct mortgage column | REAL (UI) - the blocking itself is right | i8829 line 10: "do not claim mortgage interest in column (a) as a direct expense, even if you use a separate structure"; compute also moves a direct amount (FORM_8829_MORTGAGE_INTEREST_NOT_DIRECT). Replace the box with a dash. |
| A8 | yamls lack 8 saved keys (`daycareHoursPerDay`, `businessUseStartDate`, `businessUseStopDate`, `bindingContractBeforeMay131993`, `qppSpecialAllowanceElected`, `line8HomeUseGainLoss`, `grossIncomeFromHomePercent`, `mortgageTaxesAlsoOnScheduleA`); spouse yaml also lacks the 2 screen-level carryovers; no dependent yaml | REAL (docs drift) | yaml field lists vs `HomeOfficeMapper` keys. Mapper = payload = compute (no code mismatch). |
| A9 | Local CSS: unused `.radio-group` / `.radio-option`; own `.section-remove` / `.toolbar-button` copies | REAL (consistency) | styles. |
| A10 | Title carries the person's name in brackets | REAL (S1) | :91. |
| A11 | Listed for every filer | ALREADY FIXED in production | relevance: only `freelance-gig` lists it (`SITUATION_SCREENS`), or saved answers; dev build shows all. Not listed for a farm (correct: Form 8829 "is for a business on Schedule C" - help `hasActualHomeOffice`). |
| A12 | Spouse purpose sentence "figure" / no-business text not a link / direct boxes unlabelled / YYYY-MM-DD | ALREADY FIXED | `homeOfficeSubtitle` ("works out"); `form-link` :110-111; `[ariaLabel]` on both columns :185-189; shared `app-date-input` placeholder MM/DD/YYYY. |
| A13 | The gate can contradict Business income | NOT REAL as a figure | No here with a `form8829` business -> offices cleared, no deduction; Yes with a simplified business -> advisory HOME_OFFICE_NOT_MATCHED. UX point -> Q1. |

Tax wording to verify (page list):
- "Regularly and exclusively" - help `hasActualHomeOffice` keeps it (storage / daycare exceptions) - keep in any plain rewrite.
- Form 8829 only for Schedule C - help says partners / Schedule F use the Pub. 587 worksheet, employees cannot deduct - correct (i8829).
- Line 37: "cost or other basis of your home (including land), or, if less, the fair market value of your home on the date you first used the
  home for business"; line 38 the land on the same basis - a plain label must keep "whichever is less" and "when you started"; note the app's
  label asks for the amount "without" land only in help ("without the land") while the boxes are basis and land separately - correct.
- **Merging "deductible" and "excess" mortgage interest is NOT safe for itemizers over the debt limit**: i8829 line 16 "If the amount you
  figured in Step 1 ... was less than the full amount of interest you paid because of the limits on deducting home mortgage interest ... include
  the excess ... in column (b) of line 16"; the app splits only for the standard deduction. Keep two rows (rename: "Mortgage interest you can
  deduct on Schedule A" / "Mortgage interest over the loan limit (rare)").
- Line 8 can be negative ("minus any loss ... not allocable to the use of the home") - help says "a net loss is negative" - correct.

## B. Not checked on the page

States: gate blank / No -> gate card only (No clears offices and screen-level carryovers on save). Gate unanswered + Business income has a
`form8829` business -> pre-answered Yes with "We answered Yes because ..." note. Yes -> screen carryover card + one office card (added
automatically); one Schedule C business -> office named automatically. Daycare hours only with daycare days; 1993 contract question only for a
start date May 13 - Dec 31, 1993; QPP election only for a start date after July 4, 2025; disaster question only with a casualty amount; the 4
casualty facts only on disaster Yes. Save clears every hidden answer and always `mortgageInterestDirect` (`normalizeForSave`).

Yaml / payload / columns / compute: A8 only. Legacy `priorYearHomeOfficeCarryover` still round-trips and is the compute fallback (:22315).

Help vs IRS 2026 draft - no wrong sentence found: area (lines 1-2, "any other reasonable method"), daycare (hours / hours available, license
condition is in IRS text but not in help - add), line 8 text, columns (a)/(b) incl. the $800 / 10% idea, mortgage interest never direct, lines
16/17 for standard-deduction filers, line 25/31 = last year's 43/44, line 41 table (2.564%, 1993 binding contract, before 1987), QPP conditions
(construction after Jan 19 2025 and before 2029, placed in service after July 4 2025; IRS adds "and before January 1, 2031" - help omits it),
casualty line 9 "federally or state declared disaster". Missing from screen: additions and improvements after business use began (IRS lines
37-42 "Attach your own statement ... see the instructions for line 42") - not verified whether the Depreciable assets screen covers them (E).

## C. Owner questions

**Q1. Remove the gate and open the form from the method chosen on Business income?**
- IRS: silent on the interview; Form 8829 is attached to the business (Schedule C line 30) and is used only when the simplified method is
  not chosen for that home (i8829 Purpose: "Use either Form 8829 or, if applicable, follow the simplified method").
- TurboTax: the method is chosen inside the business per home office - fdi10103864 "How do you want to enter home office expenses for
  {business}? Each year, you can choose the method ..."; the office list is under the business (fdi1616 "Home office summary").
- H&R Block: inside the business interview (F8829SE, "Your home office can be a valuable deduction!", no separate yes/no item).
- Verdict: **IRS SILENT, BOTH COMPETITORS AGREE** (method asked once, inside the business). Recommendation: drop the visible gate; keep the
  saved `hasActualHomeOffice` but set it from Business income (Yes when any business has `form8829`), show "From Self-employment and business:
  <business> deducts real home office costs - change"; with no such business show one line + link and no boxes. No field delete. Same as the
  page's recommendation.

**Q2. Keep mortgage interest blocked in the "office only" column?**
- IRS: i8829 line 10 - "do not claim mortgage interest in column (a) as a direct expense, even if you use a separate structure in your home".
- TurboTax shows an office-only mortgage line (fdi10103878 "These expenses are for your home office only ... Mortgage Interest"); H&R Block
  has "Entire Home / Office Only" columns with mortgage interest rows (F8829SE).
- Verdict: **SETTLED BY IRS TEXT** - keep it blocked (IRS wins over competitors, owner rule 2026-12-01); show a dash, not a disabled box.

**Q3. If the screen-level carryover boxes go, move saved values to the first office?**
- IRS: carryover is per Form 8829, one Form 8829 per home (lines 25 / 31 = last year's 43 / 44 of that form).
- TurboTax: per home office (fdi10103882 "Look on last year's Form 8829 ... and enter: Operating Expenses Not ..."; fdi1616 creates an office
  "Home Office" to hold a prior-year carryover). H&R Block: one pair per Form 8829 ("2024 Line 43: Operating expenses / 2024 Line 44").
- Verdict: **SETTLED BY IRS TEXT** that it belongs to each office (home). Data: no move needed - not in production (owner 2026-11-14, no
  data-copy migrations) and compute already routes the screen-level amount to the first office without its own value. Recommendation: show one
  pair per office; keep the screen-level field as the next-year bridge target (`HomeOfficeCarryoverBridge` writes it; no bridge can fire this
  season) and show it read-only on the first office only when it holds a value. No field delete.

**Q4. "Add a home office" button or small link?**
- IRS: "Use a separate Form 8829 for each home you used for business during the year" - a second card means a second home, not a second room.
- TurboTax: a summary list with add, and "What if I had more than one home office" (fdi1628). H&R Block: a `vMultipleHO` help screen and the
  question "You have more than one home office in the same home" (F8829SE) - not a prominent add button found.
- Verdict: **IRS SILENT ON THE CONTROL, COMPETITORS SIMILAR** (secondary placement). Recommendation: a text link "Add another home used for
  business"; also say "one card per home, not per room" (several businesses in one home share one Form 8829, line 36 split - compute advisory
  already says so).

## D. Build list

| # | Item | Call |
|---|---|---|
| D1 | Q1: hide the gate; derive the answer from Business income; one line + link when no business uses actual costs, no boxes (fixes A1) | DO (UI; field kept) |
| D2 | Q3: one carryover pair per office, labels "Running costs not allowed last year (last year's Form 8829 line 43)" / "Depreciation and casualty losses not allowed last year (line 44)"; screen-level card shown only when it holds a value (A2, A6) | DO |
| D3 | Field checks: office area <= home area; stop date in 2026 and after start date (A3) | DO |
| D4 | "Business share of the home: N%" under the two areas; result line from the computed Form 8829 line 36 / carryover | DO (read-only) |
| D5 | Replace the disabled mortgage box with a dash (A7, Q2) | DO |
| D6 | Order: business, areas, start date, costs, depreciation; daycare / stop date / income share / gain / casualty under "Less common situations" (each behind a yes/no that is UI-only state derived from the value) | DO |
| D7 | Office-only column revealed by "Did you pay for anything just for the office?" (UI-only, derived from any direct value) | DO |
| D8 | Mortgage interest / real estate tax read from Form 1098 / Standard or itemized deductions, remove the Schedule A question | NEEDS OWNER (changes what is saved / asked; H&R Block does exactly this: "Total Amount / Amount for This Home ... The amounts won't affect your deductions for interest or taxes"). Interim: keep the question, plainer label. |
| D9 | Keep two mortgage rows, renamed (see Tax wording) | ADAPT (page wanted one row; IRS line 16 needs the excess row for itemizers over the limit) |
| D10 | Spouse / dependent wording in help (A4); hide the Schedule A question on the dependent copy (A5) | DO |
| D11 | Title name on its own line; line numbers out of labels into a muted reference; plain rewrites from the page | DO |
| D12 | "Own or rent?" yes/no to hide mortgage / tax / depreciation rows for renters | NEEDS OWNER only if saved; UI-only derived from amounts -> DO as a UI toggle (H&R Block asks "Do you own or rent your home?") |
| D13 | Help: shorten popups (stop-date formula to one line), add the daycare license condition and QPP "before January 1, 2031" | DO |
| D14 | Move under Business income in navigation | NEEDS OWNER (sidebar change) |
| D15 | yaml sync incl. a dependent yaml (A8); CSS cleanup (A9) | DO |
| D16 | Copy sizes / start date / basis forward from last year's entry | SKIP this season (2026 is the first year here); revisit for 2027 |
| D17 | Standard suggestions: two-column amount table rule; "depends on an empty form" state rule; carry-forward label names last year's line | DO (standard) |

Competitors do better: both read the mortgage interest and taxes already entered (D8); TurboTax shows a result page "Your Home Office Deduction
... carryover to {year} is ..." (D4); H&R Block asks own/rent first (D12).

Pinned today: e2e `home-office-screen.spec.ts`, `home-office-actual-save-load.spec.ts`, `home-office-per-office-carryover.spec.ts`,
`home-office-carryforward-bridge.spec.ts`, `se-home-office-280a-tiers.spec.ts`, `open-questions-b110-form8829-line9-disaster.spec.ts`,
`open-questions-b111-form8829-line35-line44.spec.ts`, `open-questions-b24-home-office-itemize-or-standard.spec.ts`,
`mfs-depreciation-home-office-and-optimizer-se.spec.ts`, `mfs-spouse-se-income.spec.ts`, `owner-approved-fields-w3a.spec.ts`,
`owner-answers-d26-batch2.spec.ts`, `open-questions-batch-1018-ui.spec.ts`, `schedule-c-depreciation.spec.ts`, `attached-forms-previews.spec.ts`,
`form5405-screen.spec.ts`, `personal-forms-show-saved-data.spec.ts`. D1 / D2 move selectors in `home-office-screen.spec.ts` and the carryover specs.

## E. Not verified
Not run live; screenshots not reopened. How the dependent's own return treats `mortgageTaxesAlsoOnScheduleA` (A5) and whether it gets the
lines 16/17 move; whether improvements after first business use can be entered on Depreciable assets; i8829 is a 2026 draft.
