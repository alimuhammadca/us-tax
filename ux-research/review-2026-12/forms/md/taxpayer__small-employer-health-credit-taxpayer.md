# Small employer health insurance credit (Form 8941)

- Tab: taxpayer | Section: Deductions | Form id: `small-employer-health-credit-taxpayer`
- Component: `us-tax-ui/src/app/forms/form-own-business-credit.component.ts:37 (shared by 4 credit screens) + config us-tax-ui/src/app/data/own-business-credit-config.ts:113-168`
- Spouse copy: `small-employer-health-credit-spouse` - Seen (screens/spouse/small-employer-health-credit-spouse.default.png): identical - same title with '(spouse)', same subtitle and the same gate 'Did the business pay employee health insurance premiums in 2026?' (not reworded to 'your spouse's business'). The business list is the spouse's own businesses (from code). A spouse with no business still gets the whole screen.
- Purpose: If you run a small business and paid at least half of your employees' health insurance bought through the government's small-business marketplace (SHOP), you may get a tax credit for part of what you paid.
- Who needs it: Very rare: only a sole proprietor or farmer with employees (fewer than 25 full-time equivalents, average pay under about $69,000) who bought SHOP coverage and has not already used the credit's two years. Nobody without a business on the return.
- Proposed name: **Health insurance for your employees (credit)** - For small businesses that pay at least half of their employees' health insurance through the SHOP marketplace.
- Placement: move out of the general Deductions list: show only when a business or farm exists, grouped with the other business credits (Forms 6765, 8826, 8844, 8881, 3800) under one 'Business credits' entry reached from the business screens.

## Scores (1 poor - 5 good)

| Area | Score | Why |
|---|---|---|
| layout | 2 | Fits a window when closed, but open it is full-width boxes with 460 px single inputs, a ten-field employee grid with yes/no radios in cells, an unstyled browser button, an unstyled black result line and a Remove pill under a long row. |
| language | 2 | 'Lines A-C', 'Worksheets 1-4', '(line A)', '(line C)', 'rating area', 'SHOP Marketplace (or does an exception apply)', 'Hours of service', 'Wages subject to Medicare tax', 'full-time equivalents', '(line A Yes and a positive line 12)'. |
| sections | 2 | Sections are named after form parts; one box holds a single yes/no, another a single optional amount; the first is called 'The credit'. |
| flow | 2 | The two questions that rule the credit out (SHOP coverage, credit already used in two earlier years) come third, after choosing the business; the county comes before the employees it only matters for. |
| speed | 3 | For the rare user it is workable: 5-9 fields per employee and the worksheets are done for them. But the business is picked through two dropdowns even when there is one business. |
| relevance | 1 | Shown to every filer, including the 95%+ with no business; no check for a business on file; a spouse copy for every spouse. |
| consistency | 2 | Title differs from the sidebar ('premiums credit' vs 'credit'); raw 'Add an employee' button; Remove without confirmation styled as Clear; two-column grid here, three-column on siblings; 'Saved. Still to answer: whether there is a credit' on an untouched screen. |

## Today

Every filer finds this item in the Deductions list. It opens with a title that carries two brackets in a row - 'Small employer health insurance premiums credit (Form 8941) (E2E)' - a dense 3-line subtitle of limits, and one box 'The credit' with one yes/no and a Clear pill. A Yes opens four more boxes 48 px apart: 'The business' (a 'Kind of business' dropdown, then 'Which business'), 'Lines A-C' (three questions labelled with form line letters), 'Employees (Worksheets 1-4)' (a county dropdown and an employee list where each employee is up to ten fields in a three-column grid, with two yes/no inside grid cells), and 'State help with the premiums (line 10)' (one amount). 'Add an employee' is an unstyled browser button and the result line under the list is plain 16 px black text in form-line language: 'Line 1: 1 employees; line 2: 1 full-time equivalents; line 3: $0 average wages; line 5: choose the county and complete each enrolled employee.'

| Section | Opens when | Questions | Remark |
|---|---|---|---|
| The credit | always | 1 | 'Did the business pay employee health insurance premiums in 2026?' - 'the business' before any business is named; a box with one yes/no and Clear. The title says nothing. |
| The business | gate Yes | 2 | 'Kind of business' (Business (Schedule C) / Farm (Schedule F)) then 'Which business'. With none entered: 'None entered yet - add it on Business income (Schedule C).' - the user learns only here that a business must exist first. |
| Lines A-C | gate Yes | 4 | Two knock-out questions hidden under a form-letter title: 'Were the premiums for coverage through a SHOP Marketplace (or does an exception apply)? (line A)' and 'Did a return for 2014 through 2024 claim this credit (line A Yes and a positive line 12)? (line C)'; between them 'Marketplace identifier (if any)' and 'EIN for employment taxes, if different (line B)'. |
| Employees (Worksheets 1-4) | gate Yes | 11 | 'County where the employees enroll for coverage (rating area)' + repeated employee rows of 5-10 fields; row 'Remove' is a grey pill with no confirmation; a live summary line in form-line wording. |
| State help with the premiums (line 10) | gate Yes | 1 | A whole box for one optional amount, 'State premium subsidies and credits (line 10)'. |

Counts: sections 5, questions default 1, questions all open 18, help icons 8, notes 2, words all open 270, height default px 856, height expanded px 2013, first question y px 366

## Findings

- **[High / relevance / effort M]** The screen is offered to every filer and every spouse, although the credit exists only for someone with a business that has employees. The app knows whether a Schedule C business or Schedule F farm is on the return (this very screen lists them in 'Which business').
  - Evidence: screens/deductions/small-employer-health-credit-taxpayer.default.png (sidebar item for a W-2-only test user); us-tax-ui/src/app/forms/form-own-business-credit.component.ts:298-304 loadActivityNames
  - Recommendation: Do not list the screen unless the person has a business or farm on file; reach it from the business screen ('Did you pay for your employees' health insurance?'). (S7)
- **[High / flow / effort M]** The knock-out questions come late and under a title that hides them: 'Lines A-C' holds 'Were the premiums for coverage through a SHOP Marketplace (or does an exception apply)? (line A)' - where the help says 'If No, the credit can't be claimed and Form 8941 isn't filed' - and 'Did a return for 2014 through 2024 claim this credit ...? (line C)'. A No (or a Yes to the second) still leaves the employee list open below.
  - Evidence: screens/deductions/small-employer-health-credit-taxpayer.expanded.png t0 (y 757-1040); us-tax-ui/src/app/data/own-business-credit-config.ts:123-133
  - Recommendation: Ask the three deciding facts first, one at a time: employees? SHOP coverage? credit already used in earlier years? Stop with a plain message as soon as one rules it out, and hide the rest. (S5 S6 S11)
- **[High / language / effort S]** Section titles and labels are form references: 'Lines A-C', 'Employees (Worksheets 1-4)', 'State help with the premiums (line 10)', '(line A)', '(line B)', '(line C)', 'County where the employees enroll for coverage (rating area)'. The second knock-out reads 'Did a return for 2014 through 2024 claim this credit (line A Yes and a positive line 12)? (line C)'.
  - Evidence: screens/deductions/small-employer-health-credit-taxpayer.expanded.png t0; us-tax-ui/src/app/data/own-business-credit-config.ts:122-135
  - Recommendation: Plain titles ('Is the business eligible?', 'Your employees', 'Help from your state') and plain questions; line letters in help. (S14 S20)
- **[Medium / layout / effort M]** An employee is up to ten fields in a three-column grid with no card around it: name, 'Hours of service in 2026', 'Wages subject to Medicare tax', then two yes/no radios sitting in grid cells ('Seasonal, 120 or fewer days?', 'Enrolled in the coverage you provided?'), then five more fields that appear in the remaining cells, then a small grey 'Remove' pill under the left column and a hairline. With several employees the rows run together.
  - Evidence: screens/deductions/small-employer-health-credit-taxpayer.expanded.png t1 (y 18-390); us-tax-ui/src/app/forms/form-own-business-credit.component.ts:92-125
  - Recommendation: One card per employee titled with the name ('Employee 1 - Maria Lopez'), collapsed to a summary line when done ('1,900 hours - $38,000 - enrolled, employee only, 12 months'); questions top to bottom; Remove in the card header with confirmation. (S12 S10)
- **[Medium / consistency / effort S]** 'Add an employee' renders as a raw browser button (grey, square, system font) - class btn-secondary has no style here - and 'Remove' uses the grey Clear-pill style and deletes the row at once with no confirmation, unlike every Remove on Standard or itemized deductions.
  - Evidence: screens/deductions/small-employer-health-credit-taxpayer.expanded.png t1 (y 371-404); us-tax-ui/src/app/forms/form-own-business-credit.component.ts:123, :126, :269-272
  - Recommendation: Use the shared Add / Remove buttons and the shared confirmation. (S12 S24)
- **[Medium / other / effort S]** The running result is useful but written in form-line language, with a grammar slip, as plain 16 px black text: 'Line 1: 1 employees; line 2: 1 full-time equivalents; line 3: $0 average wages; line 5: choose the county and complete each enrolled employee.'
  - Evidence: screens/deductions/small-employer-health-credit-taxpayer.expanded.png t1 (y 432-455); us-tax-ui/src/app/utils/form8941-worksheets.ts:84-94
  - Recommendation: Say what it means for the credit: '1 employee, counts as 1 full-time worker, average pay $0. Credit so far: not yet - choose the county and finish each enrolled employee.' Styled as the shared result line. (S13 S20)
- **[Medium / sections / effort S]** 'The credit' (one yes/no + Clear) and 'State help with the premiums (line 10)' (one optional amount + Clear) are each a full bordered box; 'The business' is two dropdowns that the app could fill.
  - Evidence: screens/deductions/small-employer-health-credit-taxpayer.expanded.png t0-t1
  - Recommendation: Fold the gate into the page top, the state subsidy into the end of the employees section, and show the business as a read-only line when there is only one. (S10 S5)
- **[Low / prefill / effort S]** 'Kind of business' and 'Which business' are always two manual dropdowns, even when the person has exactly one business; the business county could seed 'County where the employees enroll'.
  - Evidence: us-tax-ui/src/app/forms/form-own-business-credit.component.ts:62-75, :330-337
  - Recommendation: One business on file: show 'For: Lopez Landscaping (your business)' with a change link. Several: one dropdown listing all businesses and farms together. (S8 S26)
- **[Medium / language / effort S]** The subtitle packs five rules into three lines: 'A credit for a small employer that pays at least half of its employees' health insurance premiums for coverage bought through a Small Business Health Options Program (SHOP) Marketplace - for 2 consecutive years only. It shrinks above 10 full-time equivalent employees and $34,000 of average wages, and is zero at 25 or $69,000. The premium deduction goes down by the credit.'
  - Evidence: screens/deductions/small-employer-health-credit-taxpayer.default.png (y 262-320); us-tax-ui/src/app/data/own-business-credit-config.ts:115-117
  - Recommendation: One sentence of purpose; the limits become the eligibility questions and the result line. (S1 S21)
- **[Low / consistency / effort S]** Page title 'Small employer health insurance premiums credit (Form 8941) (E2E)' differs from the sidebar 'Small employer health insurance credit (Form 8941)' and ends in two brackets.
  - Evidence: screens/deductions/small-employer-health-credit-taxpayer.default.png (title, sidebar)
  - Recommendation: One plain name in both places; form number small and second; person's name on its own line. (S1)
- **[Medium / validation / effort S]** Saving the untouched screen answers 'Saved. Still to answer: whether there is a credit.' - a warning for a credit almost nobody has. With the gate Yes the list becomes labels lower-cased: 'were the premiums for coverage through a shop marketplace (or does an exception apply)'.
  - Evidence: us-tax-ui/src/app/forms/form-own-business-credit.component.ts:385-403, :432
  - Recommendation: No 'still to answer' for an unanswered optional gate; use short human names in the list, as links. (S23 S24)
- **[Low / accessibility / effort M]** From code: employee-row fields have no help icons and the two in-grid yes/no have their question as a plain label pointing at a div; help icon is a focusable <i> with click only; the employee name box is limited to 60 characters with no hint.
  - Evidence: us-tax-ui/src/app/forms/form-own-business-credit.component.ts:94-118
  - Recommendation: Named radio groups, real help buttons. (S25)

## Proposed form

1. **Is this for you?** - shown when: screen listed only when a business or farm is on the return
   - (read-only) For: Lopez Landscaping (your business) - change (dropdown only when there are several)
   - Did your business pay for health insurance for its employees in 2026? (Yes / No)
   - -> Did you buy the coverage through the SHOP marketplace? (No: 'This credit needs SHOP coverage, so there is nothing to enter.' stop)
   - -> Have you already claimed this credit in an earlier year (before 2025)? (Yes: 'The credit lasts two years in a row, so it has run out.' stop)
   - _Three quick answers decide everything; a stop hides the rest but keeps the answers._
2. **Your employees** - shown when: step 1 passed
   - County where the business is (pre-chosen from the business address when known)
   - Per employee card: Name (optional); Hours worked in 2026; Wages in 2026 (W-2 box 5); Seasonal worker, 120 days or fewer? ; Enrolled in the coverage you paid for? -> What you paid for them; Total cost of their coverage; Employee only or family; Months enrolled; (optional) different county
   - Add an employee
   - _Cards collapse to a summary line. Running line under the list: employees, full-time count, average pay, 'credit so far' in plain words; warns at 25 full-time workers or $69,000 average pay that no credit remains._
3. **Other details** - shown when: step 1 passed; closed 'Less common' block
   - Money your state paid or credited toward these premiums (optional)
   - Marketplace ID for the coverage (optional)
   - Employer ID number used for payroll taxes, if different (optional)
   - _All optional - never in the 'still needed' list._

## Label rewrites

| Current | Proposed | Why |
|---|---|---|
| The credit (section) / Did the business pay employee health insurance premiums in 2026? | Did your business pay for health insurance for its employees in 2026? | 'The business' before a business is chosen; add 'your'. |
| Lines A-C | Is the business eligible? | Form letters are not a topic. |
| Were the premiums for coverage through a SHOP Marketplace (or does an exception apply)? (line A) | Did you buy the coverage through the SHOP marketplace (the government's health insurance marketplace for small businesses)? | Explain SHOP; the exception goes in help. |
| Did a return for 2014 through 2024 claim this credit (line A Yes and a positive line 12)? (line C) | Have you already claimed this credit in an earlier year (before 2025)? | The credit is for two years in a row; the form-line clause is for preparers. |
| EIN for employment taxes, if different (line B) | Employer ID number (EIN) used for payroll taxes, if it is not the business's own (optional) | Say optional the standard way. |
| County where the employees enroll for coverage (rating area) | County where the business is (we use it to look up the average premium) | 'Rating area' is insurer language; say why it is asked. |
| Hours of service in 2026 | Hours worked in 2026 (include paid vacation and sick time) | Matches how payroll reports it. |
| Wages subject to Medicare tax | Wages in 2026 (Form W-2 box 5) | Tell the employer where the number is. |
| Seasonal, 120 or fewer days? | Seasonal worker who worked 120 days or fewer? | Full question. |
| Total premium (yours and theirs) | Total cost of their coverage for the year (your share plus theirs) | Clearer. |
| County, if not the business's (another SHOP plan) | Enrolled through a plan in a different county? Choose it (optional) | Rare; behind the question. |
| State premium subsidies and credits (line 10) | Money your state paid or credited toward these premiums (optional) | Line number to help. |

## Notes and help

| Current | Action | Proposed |
|---|---|---|
| A credit for a small employer that pays at least half of its employees' health insurance premiums for coverage bought through a Small Business Health Options Program (SHOP) Marketplace - for 2 consecutive years only. It shrinks above 10 full-time ... | shorten | A credit for small businesses that pay at least half of their employees' health insurance through the SHOP marketplace. |
| Line 1: 1 employees; line 2: 1 full-time equivalents; line 3: $0 average wages; line 5: choose the county and complete each enrolled employee. | shorten | 1 employee (counts as 1 full-time worker), average pay $0. Choose the county and finish each enrolled employee to see the credit. |
| None entered yet - add it on Business income (Schedule C). | keep | Keep, earlier: if no business is on file the screen should not be listed at all. |
| Help 'Employees' (about 190 words: who to list, who not to, hours, seasonal, wages, premiums, months, other marketplace) | shorten | Split into short help on each field: who counts as an employee (not you, your family or co-owners); hours; wages; premiums. |

## Hide when not relevant

| What | Hide when | The app already knows from |
|---|---|---|
| The whole screen (and its sidebar item) | the person has no Schedule C business and no Schedule F farm on the return | business-income-* / farm-income-* forms - already loaded here by loadActivityNames (us-tax-ui/src/app/forms/form-own-business-credit.component.ts:298) |
| The spouse copy | the spouse has no business or farm | same, with isSpouse |
| Employees, county and state-help sections | SHOP answer is No, or the credit was already claimed in two earlier years | this form's own answers (shopMarketplace, priorCreditClaimed) |
| 'Kind of business' + 'Which business' dropdowns | exactly one business or farm on file - show it as text | loadActivityNames result |
| Per-employee premium fields | 'Enrolled' is not Yes - done today | us-tax-ui/src/app/data/own-business-credit-config.ts:153-161 |

## Ask once

| Question | Also asked on | Should live on |
|---|---|---|
| Which business / kind of business | Business income (Schedule C), Farm income (Schedule F); the three sibling credit screens (Forms 6765, 8826, 8844) ask the same two dropdowns | The business screens; credit screens pick from the list |
| Employer EIN | Business income (Schedule C) asks the business EIN | Business income; shown here read-only |
| County of the business | Business address on Business income (not verified whether a county is stored) | Business income address |

## Fill in for the user

| Field | From | How shown |
|---|---|---|
| The business | business-income-* / farm-income-* names | Read-only line when there is one |
| County | business address ZIP (if stored) | Pre-chosen in the dropdown with 'from your business address' |
| Months enrolled | default 12 is NOT safe - leave empty | n/a |

## Input speed

- Typical user: A sole proprietor with 3 employees on a SHOP plan (very rare); and, far more often, a filer with no business who opens it by mistake.
- Today: Estimate. No-business filer: opens, reads a 3-line subtitle, answers No or leaves, may get 'Still to answer: whether there is a credit'. Employer: 1 gate click, 2 dropdowns for the business, 2 knock-out clicks, 1 county pick, then per employee about 4 typed fields + 2 clicks + 4 more fields if enrolled = about 30 fields and 12 clicks for 3 employees, 2.5 windows.
- After: Estimate. No-business filer: never sees it. Employer: 3 clicks to pass eligibility, business and county prefilled, same employee fields in cards (about 27 fields, 9 clicks).
- Biggest saving: Hiding the screen from everyone without a business; stopping early when SHOP or the two-year rule rules the credit out.

## Quick wins

- Rename 'Lines A-C' and 'Employees (Worksheets 1-4)'; drop '(line A/B/C/10)' from labels.
- Style 'Add an employee' and add a confirmation to row 'Remove'.
- Fix '1 employees' and restyle the result line.
- Make the page title match the sidebar and remove the double brackets.
- Stop reporting 'Still to answer: whether there is a credit' for an untouched screen.
- Say 'your business' / 'your spouse's business' in the gate.

## Bigger changes

- Hide the screen without a business or farm; reach it from the business screens.
- Eligibility first (SHOP, two-year rule) with early stop.
- Employee cards with collapsed summaries and a plain-language credit line.

## Questions for the owner

- May business-only credit screens disappear from the list when the return has no business or farm? Example: a W-2 employee would no longer see 'Small employer health insurance credit'.
- Should all own-business credits be reached from the Business income screen instead of the Deductions list?
- May the form stop (hide the employee list) when SHOP coverage is No? Today it stays open.

## Possible defects

- 'Add an employee' is an unstyled native button (class btn-secondary not defined for this component) - seen in the expanded capture.
- Row 'Remove' deletes an employee without confirmation (us-tax-ui/src/app/forms/form-own-business-credit.component.ts:269-272).
- Result line grammar: 'Line 1: 1 employees' (form8941-worksheets.ts:87).
- Title mismatch between page ('...insurance premiums credit (Form 8941)') and sidebar ('...insurance credit (Form 8941)').
- A No to the SHOP question (credit not allowed) leaves the Employees and State-help sections open and required by the 'still to answer' list (us-tax-ui/src/app/forms/form-own-business-credit.component.ts:390-402: only showIf hides fields).

## Suggestions for the standard

- Add a rule: forms that need a parent fact (a business, a rental, a dependent) are not listed until that fact exists; the parent screen links to them.
- S12 should forbid yes/no controls inside a multi-column field grid.
- A config-driven form must still use plain section titles - add 'no form part letters or worksheet numbers in titles' to S14.

## Tax wording to verify

- The SHOP requirement has exceptions (for example counties with no SHOP plans) named in the Form 8941 instructions - the plain question must keep 'or an exception applies' reachable through help.
- 'Already claimed in an earlier year' simplifies line C (a tax year beginning after 2013 and before 2025 with line A Yes and a positive line 12) - keep the exact test in help.
- 'Wages (Form W-2 box 5)' equals wages subject to Medicare tax for most employees but not all (for example certain exempt workers) - verify before using the box reference.
- Thresholds quoted (10 / 25 full-time equivalents, $34,000 / $69,000) are from the screen's own subtitle, not re-checked against the 2026 instructions.

## Not checked

- Nothing run live. Not seen: the business dropdown with businesses, a completed employee row, several rows, the result line with a credit, the 'no business' note.
- The 8941 worksheet logic (form8941-worksheets.ts) was read only for the result sentence.
- The intake spec yamls/8941-small-employer-health-credit-taxpayer.yaml was not read.

