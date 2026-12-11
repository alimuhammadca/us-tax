# Home office (Form 8829)

- Tab: taxpayer | Section: Deductions | Form id: `home-office-actual-taxpayer`
- Component: `us-tax-ui/src/app/forms/form-home-office-actual.component.ts:87`
- Spouse copy: `home-office-actual-spouse` - Same component and same fields; wording switches to 'your spouse' and the business list is the spouse's Schedule C businesses. The purpose sentence has a grammar slip on the spouse copy: 'If your spouse used part of the home for a business in 2026 and figure the actual expenses' (should be 'figures'). The help popups still say 'you/your' on the spouse copy (from code: data/home-office-help.ts has no spouse wording).
- Purpose: If you run your own business from part of your home, this is where you enter the size of the work space and the home's running costs so the business share can be deducted.
- Who needs it: Only a self-employed person (a Schedule C business) who works from home AND chose to deduct real costs instead of the flat rate per square foot. Occasional among the self-employed; does not apply to employees, farmers or partners - so rare across all filers.
- Proposed name: **Home office costs** - For your own business run from home, when you deduct the real costs of the work space.
- Placement: move to Incomes, as a step of Business income (Schedule C) - it only exists for a business, and the method choice is already made there; keep a link from Deductions only when a business exists.

## Scores (1 poor - 5 good)

| Area | Score | Why |
|---|---|---|
| layout | 2 | Full-width card (993 px of content, no max width), 3-column grid of borderless grey boxes, and the only label-beside-box table in the section with 6 px row gaps; first question is inside the first window, which saves it from a 1. |
| language | 2 | Gate needs the user to know 'Schedule C', 'actual expenses' and 'simplified method'; 15 labels carry line numbers; 'Smaller of the home's adjusted basis or value', 'Gain from the business use of the home, less other losses' are form text, not plain questions. |
| sections | 2 | Single yes/no in its own card; carryover asked in two places; three sub-groups plus conditional rows inside one 1,105 px card with weak sub-titles (13.6 px). |
| flow | 3 | Area first and expenses next is right, but carryover comes before the office, the rare 'gain' box sits in the first rows, and the Schedule A question is after the table it explains. |
| speed | 2 | A typical user has 6-8 real numbers but meets 30 open boxes per office and must read each; nothing is taken from the mortgage interest, taxes or insurance already entered elsewhere. |
| relevance | 3 | The gate is pre-answered from Business income (good) and conditional questions exist for 1993 / production property / casualty; but the sidebar item shows for people with no business, and a Yes with no business opens the whole form. |
| consistency | 3 | Uses the shared look, Clear/Remove with confirmation and the shared date control; but has the section's only side-label table, a disabled box as the most visible box on the page, and line numbers in labels. |

## Today

The page opens short: a title 'Home office (E2E)', a two-line purpose paragraph that already says 'figure the actual expenses' and 'Form 8829', and one boxed yes/no at y=346. Answering Yes opens a return-level card 'Carried over from last year' (2 amounts) and then one card per home office, 1,105 px tall each: 8 general boxes in a 3-column grid, a 9-row expense table with two columns of boxes (Direct / Indirect), one yes/no about Schedule A, two depreciation amounts and a second pair of 'carried over' boxes. With one office the page is about 2,070 px; the captured page with two offices is 3,171 px. With no Schedule C business on file the Yes answer still opens everything and shows an amber line 'No Schedule C business is entered for you yet - add it on Business income first.' All boxes are grey fills without a border; Reset and Save sit at the very bottom.

| Section | Opens when | Questions | Remark |
|---|---|---|---|
| Business use of the home | always | 1 | A card holding one yes/no and a Clear button (S10). Contains the pointer to Business income for the simplified method and the 'no business' warning. |
| Carried over from last year | gate = Yes | 2 | Return-level carryover (lines 25 and 31). Shown before the office itself, and asked again inside every office card. |
| Home office 1 (title becomes 'Home office - <business>') | gate = Yes (first card added automatically) | 38 | 30 boxes always visible + up to 8 conditional (daycare hours, 1993 contract, production property, disaster question + 4 casualty amounts). Three h5 sub-titles inside: Expenses, Depreciation of the home, Carried over from last year for this office. |
| Home office 2 ... | 'Add a home office' | 38 | Identical card; second offices are very rare (a second home used for the same or another business). |

Counts: sections 3, questions default 1, questions all open 41, help icons 16, notes 3, words all open 300, height default px 856, height expanded px 3171, first question y px 346

## Findings

- **[High / relevance / effort S]** The sidebar offers 'Home office (Form 8829)' to every filer, including a wage earner with no business. Answering Yes without a business opens all 30+ boxes under an amber line 'No Schedule C business is entered for you yet - add it on Business income first.' (plain text, no link).
  - Evidence: home-office-actual-taxpayer.expanded.png (y~471); form-home-office-actual.component.ts:109-111; ngOnInit reads business-income (line 383)
  - Recommendation: Hide the sidebar item unless the person has a Schedule C business. If someone reaches it anyway, show only one line with a link to Business income and no input boxes. (S7, S5)
- **[Medium / reveal / effort M]** The same choice is asked twice: Business income asks each business for its home-office method, and this form then asks 'Did you use part of the home for a Schedule C business in 2026, with the actual expenses (not the simplified method)?'. The app already pre-answers it ('We answered Yes because Business income says ... Check it.').
  - Evidence: form-home-office-actual.component.ts:103-108, :397-402
  - Recommendation: Drop the gate question. Open the form straight on one office card per business that chose actual expenses, with a read-only line 'From Business income: <business> uses actual home office costs - change'. (S5, S8)
- **[High / sections / effort M]** Carryover is asked twice: section 'Carried over from last year' ('Operating expenses not deducted last year (line 25)', 'Depreciation and casualty losses not deducted last year (line 31)') and again in each card under 'Carried over from last year for this office'. A user cannot tell which pair to fill, or whether filling both doubles the amount.
  - Evidence: home-office-actual-taxpayer.expanded.p01/p02 tiles; component :115-124 and :210-214
  - Recommendation: Keep only the per-office pair (one office is the normal case), behind a yes/no 'Was part of last year's home office deduction not allowed and carried to this year?'. Pre-fill from last year's return when it was done here and show the source. (S8, S6, S9)
- **[Medium / layout / effort M]** The expense table puts labels at the left (345 px) and two boxes at the right, rows 6 px apart, with headers in 12 px grey ('Direct - the office only', 'Indirect - the whole home'). It is the only label-beside-box layout in Deductions. 18 boxes look identical and 17 of them usually stay empty or only the right column is used.
  - Evidence: home-office-actual-taxpayer.expanded.p01/p02 tiles; component styles :272-275; findings/visual_deductions.md VD-23
  - Recommendation: Keep a table (it is the right shape for two columns) but make it a standard, documented pattern: 16 px row gap, bordered 160 px money boxes, column headers in label weight, and show the 'office only' column only after 'Did you pay any of these just for the office (for example painting the office)?' = Yes. (S15, S16, S19, S6)
- **[Medium / defect / effort S]** The greyed, disabled box 'Indirect only' (mortgage interest, direct column) is the most visible box on the page because every enabled box is a faint borderless fill; users will read the enabled boxes as disabled.
  - Evidence: home-office-actual-taxpayer.expanded.p01 tile (row 'Deductible mortgage interest and mortgage insurance premiums (line 10)'); component :183-185
  - Recommendation: Give enabled boxes a 1 px border and white fill; replace the disabled box with an empty cell or a dash. (S16, S22)
- **[High / language / effort M]** Labels are form lines, not questions: 'Deductible mortgage interest and mortgage insurance premiums (line 10)' next to 'Excess mortgage interest and mortgage insurance premiums (line 16)' - an ordinary user cannot know which row their mortgage interest belongs on; 'Smaller of the home's adjusted basis or value'; 'Gain from the business use of the home, less other losses'; 'Share of the business income earned at home' with placeholder 'Blank: all of it'.
  - Evidence: component :52-62, :164-165, :206
  - Recommendation: One row 'Mortgage interest (whole home)' - the app decides deductible vs excess (the help already says 'this is done for you' for the standard deduction). Rewrite the others as in label_rewrites and move the rare ones to a 'Less common' group. (S14, S20, S26)
- **[High / prefill / effort L]** Mortgage interest and real estate taxes are typed again here although they are on Form 1098 / Standard or itemized deductions; then the form asks 'Are the full mortgage interest and real estate taxes also entered on Standard or itemized deductions?' so the app can undo the double count.
  - Evidence: component :202; help 'mortgageTaxesAlsoOnScheduleA'
  - Recommendation: Read the whole-home mortgage interest and real estate tax from the deductions screen / Form 1098 and show them as 'from your Form 1098 - change'. Then the Schedule A question is not needed: the app splits business and personal parts itself. (S8, S9, S26)
- **[Medium / flow / effort M]** Order inside the card: Business, area, total area, daycare days, start date, stop date, share of income, gain - then expenses. Rare items (daycare, stop date, share of income earned at home, gain on sale) sit in the first two rows before the costs everyone has.
  - Evidence: home-office-actual-taxpayer.expanded.p01 tile; component :134-166
  - Recommendation: Order: which business, office size and home size (show the worked-out percentage), when you started, the home's costs, then depreciation; move daycare, stopped-in-2026, income earned elsewhere, gain on sale, casualty into 'Less common situations'. (S11, S6)
- **[Medium / other / effort M]** No feedback: the user types 150 and 1,500 sq ft and never sees '10% of the home is used for business', nor the deduction worked out or the amount carried to next year.
  - Evidence: No total or result line anywhere in the template (:87-222)
  - Recommendation: Show a running line under the two areas ('Business share: 10%') and a result line at the foot of the card ('Home office deduction so far: $1,240 - limited by business income'). (S13)
- **[Medium / validation / effort S]** Nothing stops or warns when the office area is larger than the home's total area, or when the stop date is before the start date; only missing business / areas are listed after Save ('Saved. Still to answer: the areas of home office 1.').
  - Evidence: component missingAnswers() :458-469; no cross-field checks (from code, not seen live)
  - Recommendation: Check at the field: office area must not exceed the home's area; stop date must be in 2026 and after the start date. (S23)
- **[Medium / consistency / effort M]** Dates show 'YYYY-MM-DD' placeholders; money boxes have no $ and are left-aligned at 287-298 px wide; area boxes are the same 298 px for a 3-4 digit number; Yes/No are small radios; Reset / Save bar is static at the bottom of a 2,000-3,000 px page.
  - Evidence: metrics home-office-actual-taxpayer.expanded.json: control widths 287 x36, 298 x22; actionsBar position static
  - Recommendation: Apply the standard kit: MM/DD/YYYY dates, 160 px right-aligned $ boxes, 96-160 px number boxes with 'sq ft' unit, segmented Yes/No, sticky footer with Back / Save / Save and continue. (S4, S15, S16, S17)
- **[Medium / accessibility / effort S]** The first column of the expense table is labelled for the indirect box only (label 'for' points at the indirect key); the direct box of each row has no label of its own, so a screen reader announces an unnamed box 9 times per office. One help icon ('expenses') serves 18 boxes; 'carryover' help is attached to 4 boxes.
  - Evidence: component :182-187, :121-122, :212-213
  - Recommendation: Give each box an accessible name built from row + column ('Utilities - whole home'); one help per table is fine if it sits at the table heading. (S25)
- **[Low / language / effort S]** Page title is 'Home office (E2E)' - the person's name in brackets after the title; the purpose paragraph uses 'figure the actual expenses' and 'limited by the business income; what can't be deducted carries to next year' before the user knows whether the form applies.
  - Evidence: home-office-actual-taxpayer.default.png; data/home-office-help.ts homeOfficeSubtitle
  - Recommendation: Title 'Home office costs', name on its own line, purpose: 'For your own business run from home, when you deduct the real costs of the work space.' (S1, S20, S21)
- **[Low / other / effort M]** Help popups are long: the help file is about 1,650 words for 13 topics (well over 80 words each) and quotes line numbers and publications ('Pub. 946, chapter 4, Sale or Other Disposition Before the Recovery Period Ends').
  - Evidence: us-tax-ui/src/app/data/home-office-help.ts (1,657 words)
  - Recommendation: Cut each popup to: what it is, where to find it, an example; keep the citations in a 'Source' line only. (S21)

## Proposed form

1. **Opening line (no question)** - shown when: Always. The sidebar item exists only when the person has a Schedule C business.
   - Read-only: 'From Business income: <business> deducts real home office costs. Change'
   - If no business chose real costs: 'Your business uses the flat rate per square foot (or no home office). Change this on Business income.' and nothing else
   - _Replaces the gate card. One office card is opened per business that chose actual costs._
2. **The work space** - shown when: A business with actual home office costs exists
   - Which business uses this space? (shown only with 2+ businesses; otherwise named in the card title)
   - Size of the work space (sq ft)
   - Size of the whole home (sq ft)
   - Result line: 'Business share of the home: 10%'
   - When did you start using this space for the business? (optional if before 2025)
   - _Number boxes 96-160 px with unit; error if work space is larger than the home._
3. **What the home cost in 2026** - shown when: After step 2
   - Rent
   - Mortgage interest and mortgage insurance (shown as 'from your Form 1098 / deductions screen - change' when known)
   - Real estate taxes (same source line)
   - Home insurance
   - Utilities
   - Repairs and maintenance for the whole home
   - Other whole-home costs
   - Did you pay for anything just for the work space, such as painting or repairing it? (Yes opens a second column 'Paid only for the office')
   - _One column of whole-home amounts by default; the second column only on Yes. Order follows what renters / owners have: rent first for renters (hide mortgage rows if the user says they rent)._
4. **If you own the home** - shown when: The user entered mortgage interest or real estate tax, or answers 'Do you own this home?' Yes
   - What the home cost you plus improvements, or its value when you started working there - whichever is less
   - How much of that is the land?
   - _Explain in one line that this lets part of the home's cost be deducted each year._
5. **From last year** - shown when: Last year's return here carried an amount (then shown pre-filled, read-only with 'change'), or the user answers Yes to 'Was part of last year's home office deduction not allowed and carried to this year?'
   - Running costs not allowed last year (last year's Form 8829, line 43)
   - Depreciation not allowed last year (line 44)
   - _Asked once per office; the return-level pair is removed._
6. **Less common situations (closed by default)** - shown when: User opens it
   - Is the space used for a daycare, not only for the business? - days used, hours a day
   - Did you stop using the space for the business during 2026? - date
   - Did you also earn this business's income somewhere other than home? - share earned at home
   - Was the home damaged in a disaster, fire or theft in 2026? - loss amounts (office only / whole home), disaster declared?, the home's cost, value before / after, insurance paid
   - Profit from selling the part of the home used for business
   - Home first used for business between May 13 and December 31, 1993: built or contracted before May 13, 1993? (appears only for those dates)
   - Space used for manufacturing and newly built after January 19, 2025: take the 100% first-year deduction? (appears only for start dates after July 4, 2025)
   - _Each item is a yes/no that reveals its own fields._
7. **Result** - shown when: Areas and at least one cost entered
   - Read-only: 'Home office deduction so far: $X. Limit from business income is applied when the return is worked out; anything over carries to 2027.'
   - _S13._
8. **Add another home office** - shown when: Link at the end: 'I used a second home for business in 2026'
   - Same card again
   - _A text link, not a prominent button; collapsed summary line for finished offices._

## Label rewrites

| Current | Proposed | Why |
|---|---|---|
| Did you use part of the home for a Schedule C business in 2026, with the actual expenses (not the simplified method)? | (remove - taken from Business income) or, if kept: Do you want to deduct the real costs of your home work space, instead of the flat rate per square foot? | The answer is already on Business income; the wording needs three tax terms. |
| Area used for the business (line 1) | Size of the work space (sq ft) | Plain words; line number goes to help. |
| Total area of the home (line 2) | Size of the whole home (sq ft) | Same. |
| Date first used for the business | When did you start using this space for the business? | A question; help already explains it may be left blank for long-standing offices. |
| Date stopped using it for the business, if in 2026 | Did you stop using it for the business during 2026? - then: Date you stopped | Yes/no before the date; most people answer No. |
| Share of the business income earned at home (placeholder 'Blank: all of it') | Did you also earn this business's income somewhere other than home? - then: About what share was earned at home? (%) | Hides a rare box behind a yes/no and removes the instruction-as-placeholder. |
| Gain from the business use of the home, less other losses | Profit from selling the part of the home used for business (rare) | Unreadable as written; belongs in 'Less common'. Keep the full IRS meaning in help. |
| Deductible mortgage interest and mortgage insurance premiums (line 10) / Excess mortgage interest and mortgage insurance premiums (line 16) | Mortgage interest and mortgage insurance (whole home) | The app can split deductible and excess itself. |
| Direct - the office only / Indirect - the whole home | Paid only for the office / Paid for the whole home | Drops 'direct / indirect'. |
| Smaller of the home's adjusted basis or value | What the home cost you plus improvements, or what it was worth when you started working there - whichever is less | States the rule in everyday words. |
| Value of the land included in it | How much of that is the land? | Shorter; land is explained in help. |
| Operating expenses (line 25) / Depreciation and casualty losses (line 31) | Running costs not allowed last year / Depreciation not allowed last year (from last year's Form 8829, lines 43 and 44) | Tells the user where on last year's paper to look; today the label gives this year's line number, which they do not have. |
| Are the full mortgage interest and real estate taxes also entered on Standard or itemized deductions? | (remove once the amounts are read from the deductions screen) | Asks the user to help the app avoid its own double count. |
| No Schedule C business is entered for you yet - add it on Business income first. | You have not added a business yet. Add your business first, then come back here. [Go to Business income] | Needs a link and should replace the form, not sit under it. |

## Notes and help

| Current | Action | Proposed |
|---|---|---|
| If you used part of the home for a business in 2026 and figure the actual expenses, enter each home office here. Its share of the home's costs is deducted on Form 8829 (Expenses for Business Use of Your Home), limited by the business income; what can't be deducted carries to next year. | shorten | For your own business run from home. Enter the size of the work space and what the home cost to run; we work out the business share. |
| The simplified method (a rate per square foot) is chosen on Business income (Schedule C). | keep | Prefer the flat rate per square foot? Choose it on Business income. |
| We answered Yes because Business income says a business uses actual expenses for a home office. Check it. | merge | From Business income: <business name> deducts real home office costs. Change |
| Help 'Stopped using it for the business': ... the full-year 2.564% times the months used, counting the month you stopped as half a month, divided by 12 (Pub. 946, chapter 4 ...). Example: stopped June 15 - 2.564% x 5.5 / 12 = 1.175% ... | shorten | If you moved or closed the business in 2026, enter the date. Costs and depreciation then count only up to that date. |
| Help 'Qualified production property': You can elect a 100% depreciation allowance for the business part of your home if it is qualified production property: it is used as an integral part of a qualified production activity ... | shorten | Only for a space used for manufacturing or producing goods and newly built after January 19, 2025. Most home offices are not - answer No unless you are sure. |
| Help 'Direct and indirect expenses' (about 130 words, two paragraphs, lines 10, 16, 17) | shorten | Whole-home costs (utilities, insurance, rent): enter the full yearly amount; we apply the business share. Office-only costs (painting the office): enter them separately; they count in full. |

## Hide when not relevant

| What | Hide when | The app already knows from |
|---|---|---|
| Whole form (sidebar item) | The person has no Schedule C business on Business income | business-income-taxpayer / -spouse (taxpayerBusinesses); the form already loads it via loadActivityNames |
| All input cards | No business has homeOfficeMethod = 'form8829' (it uses the simplified method or none) | business-income form, field homeOfficeMethod (read at component :397) |
| Business picker | The person has exactly one business | names.schedule_c length (component already auto-fills it) |
| 'Paid only for the office' column | User has not said they had office-only costs | new yes/no on this form |
| Mortgage interest, real estate taxes, depreciation group | The user rents the home (enters rent, says they do not own) | new yes/no; or no Form 1098 and no mortgage interest on the deductions screen |
| Daycare, stop date, income share, gain, casualty | Always until opened under 'Less common situations' | user choice |
| 'Are the full mortgage interest and real estate taxes also entered on Standard or itemized deductions?' | Always, once amounts are read from the deductions screen | standard-deductions-taxpayer |

## Ask once

| Question | Also asked on | Should live on |
|---|---|---|
| Does the business use actual home office expenses or the simplified method? | Business income (Schedule C) - homeOfficeMethod per business | Business income |
| Home mortgage interest and real estate taxes for the year | Standard or itemized deductions; Form 1098 statement | Form 1098 / Standard or itemized deductions (this form reads them) |
| Home office carryover from last year | Twice on this form (screen level and per office) | The office card; pre-filled from last year's return |
| Casualty loss facts for the home (cost, value before/after, reimbursement) | Standard or itemized deductions - casualty section (from findings/deductions.md, not re-checked) | One casualty entry reused by both |

## Fill in for the user

| Field | From | How shown |
|---|---|---|
| Whether the form applies / which business | Business income (homeOfficeMethod, business names) | Read-only line with 'change' link; card title 'Home office - <business>' |
| Mortgage interest, real estate taxes | Form 1098 box 1 / box 10 or Standard or itemized deductions | Filled with 'from your Form 1098 - change' |
| Carryover (operating, depreciation) | Last year's return done here (help says 'they are brought in for you'); or the uploaded last-year return | Filled, read-only, 'from your 2025 return - change' |
| Sizes, start date, home cost and land value | Last year's home office entry (these rarely change) | Copied forward with 'same as last year - check' |

## Input speed

- Typical user: A freelancer who owns their home, one business, one office, no carryover (estimate).
- Today: Estimate: 1 click on the gate (or pre-answered), 2 areas, 1 date, 6-7 expense amounts, 1 yes/no, 2 depreciation amounts = about 12 typed values and 3 clicks, but found among 30 open boxes on a 2,070 px page (2.5 screens of scrolling), with mortgage interest and taxes typed for the second time.
- After: Estimate: 2 areas, 1 date, 4 amounts (insurance, utilities, repairs, other), 2 depreciation amounts = about 9 typed values, 0-1 clicks, about 1.2 screens; mortgage interest and taxes arrive filled.
- Biggest saving: Reading mortgage interest and real estate tax from where they are already entered, and hiding the 'office only' column and the rare rows - the visible boxes drop from 30 to about 12.

## Quick wins

- Make the 'no business' message a link and hide the cards while it shows.
- Remove the screen-level 'Carried over from last year' card (keep the per-office pair).
- Replace the disabled 'Indirect only' box with an empty cell.
- Fix the spouse purpose sentence ('figure' -> 'figures').
- Move line numbers out of the 15 labels into help.
- Show 'Business share: N%' under the two area boxes.
- Warn when the work space is larger than the home.

## Bigger changes

- Drop the gate; open from Business income with one card per business using actual costs.
- Read mortgage interest / real estate tax from Form 1098 and the deductions screen; remove the Schedule A question.
- Single-column expense list with the office-only column on demand; 'Less common situations' disclosure for daycare, stop date, income share, gain, casualty.
- Move the form under Business income in the navigation.

## Questions for the owner

- May the gate be removed and the form opened purely from the method chosen on Business income? (Today both exist and the gate can contradict Business income.)
- Should mortgage interest in the 'office only' column stay blocked? The paper Form 8829 line 10 has both columns; the app disables the direct one ('Indirect only').
- If the return-level carryover boxes go, do saved values in priorYearHomeOfficeOperatingCarryover / DepreciationCarryover need to move to the first office?
- Is a second home office common enough to keep 'Add a home office' as a button, or can it become a small link?

## Possible defects

- Spouse copy: 'If your spouse used part of the home ... and figure the actual expenses' - verb does not agree (data/home-office-help.ts homeOfficeSubtitle).
- Gate Yes with no Schedule C business opens all inputs; the calculation has nothing to attach them to (component :109-124).
- Both carryover pairs can be filled at once (screen level and per office); the form gives no hint whether they add up or one wins (from code, not tested).
- Expense table: the direct-column boxes have no label element (only the indirect box is referenced by the row label) - component :182-187.
- No check that the business area is not larger than the home's area, or that the stop date follows the start date (from code).
- 'No Schedule C business is entered ... add it on Business income first' is plain text while the line above it links to the same screen.

## Suggestions for the standard

- Add a rule for two-column amount tables (rows x 'office / whole home', 'you / spouse'): when allowed, header style, row gap, accessible names.
- Add a rule for the 'this form depends on another form that is empty' state: one line + link, no inputs.
- Add a rule for carry-forward amounts: always pre-filled from last year's return with source shown; label names last year's line, not this year's.

## Tax wording to verify

- The space must be used regularly and exclusively for the business (storage and daycare are exceptions); a plain rewrite of the opening must not drop 'regularly and exclusively' from the help.
- Form 8829 is only for a Schedule C business; partners and farmers use the Pub. 587 worksheet, employees cannot deduct - keep this in the 'who needs it' line.
- 'Smaller of adjusted basis or fair market value at the time first used for business' - the plain rewrite must keep both the 'whichever is less' and the 'when you started' timing.
- Merging 'deductible' and 'excess' mortgage interest into one row is safe only if the calculation really performs the split for itemizers with limits (loan over the limit) - confirm before removing the second row.
- Line 8 (gain from business use of the home less other losses) can be negative; keep that in help if the label is simplified.

## Not checked

- Not run live; all behaviour after typing (daycare hours, 1993 and production-property questions, casualty rows) is from code, not seen.
- The intake YAML (yamls/home-office-actual-taxpayer.yaml) was not compared field by field.
- Help popups were read in source, not seen rendered; keyboard order and focus were not tested.
- 1366 and 1920 widths not seen (only the 1440x900 capture).
- Word count is an estimate (rendered characters / 6 for one office).

