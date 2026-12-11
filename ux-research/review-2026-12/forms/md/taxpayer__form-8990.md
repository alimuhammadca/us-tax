# Business interest limit (Form 8990)

- Tab: taxpayer | Section: Deductions | Form id: `form-8990`
- Component: `C:/us-tax/us-tax-ui/src/app/forms/form-form-8990.component.ts:80`
- Spouse copy: `form-8990-spouse` - Same component with person='spouse': title 'Business interest limit (spouse)', gate 'Is your spouse limited - ...' (seen: screens/spouse/form-8990-spouse.default.png). From code: the figured values ('Figured: $...', 'From last year: $...') are loaded only on the Family Head copy (ngOnInit, person === 'taxpayer'), so the spouse copy always shows the generic 'Figured if left blank'. Form id has no '-taxpayer' suffix unlike its siblings.
- Purpose: For a large business (or a partner in one): work out how much of the interest the business paid on its loans can be deducted this year and how much has to wait for a later year.
- Who needs it: A sole proprietor whose business averages more than $32 million a year in sales, a tax shelter, or a partner whose Schedule K-1 reports 'excess business interest expense'. Very rare; the K-1 case is the only one an ordinary filer is likely to meet.
- Proposed name: **Limit on business loan interest** - Only for a very large business, or when a partnership's Schedule K-1 shows excess business interest expense (Form 8990).
- Placement: stay as its own form but move under a 'Business' group shown only when relevant; reason: it limits a business deduction and is unrelated to personal deductions and credits.

## Scores (1 poor - 5 good)

| Area | Score | Why |
|---|---|---|
| layout | 2 | Unstyled native buttons in the rows; result notes in 16 px black text larger than the labels; 12 equal boxes in a 3-column grid with labels wrapping to two lines so rows misalign; no reading column. |
| language | 1 | The gate is not a question a non-expert can answer; every label is a form line name ('Loss or deduction items from pass-throughs (line 13)'); the row note uses 'section 163(j) excess items' and 'free its excess business interest expense'. |
| sections | 2 | Section titles are the form's parts; the first section after the gate is the rarest input for a sole proprietor and the only one a partner needs; a card holds one box. |
| flow | 2 | Follows form line order, not what the user has; figured lines and must-type lines are mixed. |
| speed | 2 | For the partner case 6 values per partnership are typed from a K-1; for the proprietor 8-10 boxes are figured (good) but the user cannot tell which of the remaining ones matter. |
| relevance | 2 | Shown to every filer on both tabs; gate wording hides the one case (K-1 excess business interest expense) that brings ordinary people here. |
| consistency | 2 | Shared frame, but private row markup (bi-item), unstyled Remove/Add buttons, no row Clear, no Remove confirmation, labels without help icons in rows, form id without the -taxpayer suffix. |

## Today

The screen opens with a paragraph that starts 'Most businesses are not limited' and a card 'The limit' with one Yes/No: 'Are you limited - average yearly gross receipts over $32 million for the 3 prior years, or a tax shelter?'. Yes opens four more cards: 'Partnerships and S corporations (Schedules A and B)' with row lists, 'Business interest expense' (4-5 boxes), 'Adjusted taxable income' (12-14 boxes) and 'Business interest income' (1-2 boxes), every box labelled with its form line ('Tentative taxable income (line 7)'). Ten boxes show the placeholder 'Figured if left blank'. A single result sentence closes the page: 'Adjusted taxable income $0; limit $0. Deductible this year (line 34): $0; carried to next year (line 35): $0.' In the screenshot the row buttons 'Remove', 'Add a partnership' and 'Add an S corporation' are plain unstyled browser buttons.

| Section | Opens when | Questions | Remark |
|---|---|---|---|
| The limit | always | 1 | Card + Clear around one Yes/No; the question is a statement with a dash, not a question. |
| Partnerships and S corporations (Schedules A and B) | Gate Yes | 10 | Two row lists in one card; rows typed by hand (name, EIN, 4 or 2 amounts); buttons unstyled. |
| Business interest expense | Gate Yes | 4 | Lines 1, 2, 3, 5 (line 4 hidden when rows exist). |
| Adjusted taxable income | Gate Yes | 12 | Twelve form lines in a 3-column grid, additions and reductions mixed with no divider; 8 of them 'Figured if left blank'. |
| Business interest income | Gate Yes | 1 | A card for one box. |

Counts: sections 5, questions default 1, questions all open 28, help icons 20, notes 5, words all open 380, height default px 856, height expanded px 2412, first question y px 366

## Findings

- **[Medium / defect / effort S]** In the partnership and S corporation rows the buttons 'Remove', 'Add a partnership' and 'Add an S corporation' render as default grey browser buttons (square, black border, system font), unlike the pill 'Clear' two lines above and the styled 'Add a ...' buttons on sibling screens.
  - Evidence: tiles/forms/deductions_4/form-8990.expanded.1.png (y 668, 942, 1000, 1198); component styles :199-211 define no .section-remove / .toolbar-button / .add-actions (siblings define them locally, e.g. form-advanced-manufacturing-credit.component.ts:260-264)
  - Recommendation: Use the shared row pattern and button styles; this is the visible symptom of each screen carrying its own copy of the button CSS. (S1, S12, S16)
- **[High / language / effort S]** Gate: 'Are you limited - average yearly gross receipts over $32 million for the 3 prior years, or a tax shelter?'. 'Are you limited' has no object; two tests are packed after a dash; 'tax shelter' is unexplained on screen.
  - Evidence: component :305-307; screens/deductions/form-8990.default.png
  - Recommendation: Ask two plain questions, most likely first: (1) 'Does a Schedule K-1 from a partnership show excess business interest expense (box 13, code K)?' (2) 'Did your own business take in more than $32 million a year on average over the last 3 years?' Put 'tax shelter' under less common. (S5, S14, S20)
- **[High / relevance / effort M]** The gate and the subtitle say only a business over $32 million or a tax shelter is limited. The screen's own help adds a third case: you are not limited 'if you are a small business taxpayer and have no excess business interest expense from a partnership'. A small-business partner whose K-1 reports excess business interest expense will truthfully answer No and never see the partnership rows.
  - Evidence: data/business-interest-help.ts hasBusinessInterestExpense text; businessInterestSubtitle; component gateQuestion :305
  - Recommendation: Make the K-1 case its own entry question (or answer it from the K-1 on file) so those rows open without claiming to be a $32 million business. (S5, S7)
- **[High / relevance / effort M]** 'Business interest limit (Form 8990)' is in every filer's Deductions list on both tabs. The subtitle itself begins 'Most businesses are not limited'.
  - Evidence: shell.component.ts:1060-1062
  - Recommendation: Hide unless the person has a business (Schedule C / F) or a partnership / S corporation K-1 on file, or last year's return carried business interest forward. (S7)
- **[High / prefill / effort M]** Ten boxes show 'Figured if left blank' (lines 1, 7, 8, 9, 10, 11, 12, 13, 18, 20) and line 3 shows 'From last year: $...' when imported. Before the first compute the placeholder gives no number, and typed-vs-figured is only distinguishable by placeholder text in an empty box. The same grid mixes them with boxes that must be typed ('Other additions (line 14)', 'Other reductions (line 22)').
  - Evidence: component makePlaceholders :366-374; expanded.2.png (8 of 12 boxes in 'Adjusted taxable income' read 'Figured if left blank')
  - Recommendation: Show figured lines as read-only result rows ('Taxable income before interest: $84,200 - from your return - change') and keep only the few truly manual boxes as inputs. (S8, S9, S26)
- **[Medium / sections / effort S]** 'Adjusted taxable income' lists additions (lines 8-16) and reductions (lines 18-22) in one 3-column grid with no divider: 'Other additions (line 14)' is followed in the same row by 'Income or gain not from a business (line 18)'. The user cannot see which numbers add and which subtract.
  - Evidence: SECTIONS :30-45; expanded.2.png y 360-760
  - Recommendation: Two sub-groups with plain headings - 'Added back' and 'Taken off' - one column each, with a running 'Adjusted taxable income: $...' line. (S10, S13)
- **[Medium / speed / effort M]** Partnership rows are typed by hand: 'Name of partnership', 'EIN', 'Excess business interest expense this year (column c)', 'Last year's carryforward for this partnership (column d)', 'Excess taxable income (column f)', 'Excess business interest income (column g)' - although the Schedules K-1 are already entered under Statements.
  - Evidence: component :123-141; expanded.1.png
  - Recommendation: List the partnerships and S corporations from the Schedules K-1 on file (name and EIN filled) and ask only the amounts; add the K-1 box and code to each label. (S8, S9, S26)
- **[Medium / language / effort S]** Row labels use form column letters and no help icon: 'Excess business interest expense this year (column c)', 'Excess taxable income (column f)'. The intro note reads 'From each Schedule K-1 that reports section 163(j) excess items. Only that partnership's own excess taxable income and excess business interest income free its excess business interest expense.'
  - Evidence: component :222-231, :111; expanded.1.png y 590-610
  - Recommendation: Label by where the number is on the K-1 ('Schedule K-1 box 13, code K'); replace the note with 'Copy these from each Schedule K-1. We work out how much of the interest you can use this year.' (S14, S20, S21)
- **[Medium / validation / effort S]** 'Remove' on a partnership or S corporation row deletes it at once; there is no row Clear. The section 'Clear' asks for confirmation and removes all rows.
  - Evidence: component removeRow :253-256 (no confirmDataLoss)
  - Recommendation: Confirm (or offer undo) on row removal, as the standard row pattern does. (S12, S24)
- **[Medium / layout / effort S]** Result lines use a larger, darker style than the questions: 'Treated as paid this year (column h): $0; carried to next year (column i): $0.' and 'Lines 4, 15, 16 and 26 are figured from these rows (Schedules A and B).' are 16 px black; labels are 12.8 px grey. The final result is a 13.6 px grey sentence outside any card.
  - Evidence: metrics form-8990.expanded.json notes: auto-answer-note rgb(0,0,0) 16 px x2; pointer-note 13.6 px; expanded.1.png y 905, 1236; expanded.2.png y 1030
  - Recommendation: One result style: a tinted result block with two clear figures - 'You can deduct this year: $...' and 'Carried to next year: $...'. (S13, S19)
- **[Low / other / effort S]** 'Lines 4, 15, 16 and 26 are figured from these rows' - when a row exists those four boxes disappear from the sections below without a trace, and any amount typed in them earlier is cleared on save.
  - Evidence: component :182 (*ngIf !(hasRows && scheduleLine)), normalize :416
  - Recommendation: Show them as read-only 'from the rows above' values rather than removing them silently. (S9)
- **[Low / consistency / effort S]** One label says 'Capitalizable business interest (Form 8990 line 2)' while all others say '(line N)'. Sidebar 'Business interest limit (Form 8990)', page title 'Business interest limit (E2E)', first section 'The limit'.
  - Evidence: SECTIONS :26; expanded.2.png
  - Recommendation: Drop line numbers from labels (muted reference after the label if kept); one naming. (S14)
- **[Low / prefill / effort S]** The carryforward from earlier years is shown here as a note ('Last year's return carried $... of business interest to this year (line 3)') and as a placeholder; the same amount is also on the prior-year carryovers screen (from code: form-prior-year-carryovers.component.ts mentions the 163(j) carryforward).
  - Evidence: component importedNote :309-314; grep hit in form-prior-year-carryovers.component.ts
  - Recommendation: One owner for the carried-over amount; show it here read-only with a 'change' link. (S8)

## Proposed form

1. **Does this apply to you?** - shown when: The return has a business or a K-1 (otherwise the form is not listed)
   - Does a Schedule K-1 from a partnership show excess business interest expense?
   - Did your business take in more than $32 million a year on average in 2023-2025?
   - _Both No = done ('Nothing to enter - your business interest is fully deductible'). When last year's return carried interest forward, say so and open the form without asking._
2. **Amounts from your Schedules K-1** - shown when: K-1 question Yes
   - Per partnership (listed from the K-1s on file): excess business interest expense; interest not used in earlier years; excess taxable income; excess business interest income
   - Per S corporation: excess taxable income; excess business interest income
   - _Titled item rows 'Partnership - <name from K-1>'; each shows 'You can use $... this year; $... waits'._
3. **Business interest you paid** - shown when: Either gate Yes
   - Interest your business paid in 2026 (from Schedule C / F - shown, with change)
   - Carried over from earlier years (from last year's return - shown, with change)
   - _Read-only rows with source named._
4. **Income the limit is based on** - shown when: $32 million gate Yes
   - Review list of figured amounts: taxable income before the limit; added back (non-business deductions, interest, net operating loss, business income deduction, depreciation, pass-through losses); taken off (non-business income, pass-through income)
   - Anything else to add back?
   - Anything else to take off?
   - Business interest income in 2026
   - _Figured rows are text with 'change'; running 'Adjusted income: $...'._
5. **Less common** - shown when: Closed disclosure
   - Tax shelter?
   - Interest on loans for vehicles held for sale (floor plan financing)
   - Business interest added to the cost of property built
6. **Result** - shown when: Always once open
   - _'You can deduct this year: $...  Carried to next year: $...' in a result block; sticky footer Back / Save / Save and continue._

## Label rewrites

| Current | Proposed | Why |
|---|---|---|
| Are you limited - average yearly gross receipts over $32 million for the 3 prior years, or a tax shelter? | Did your business take in more than $32 million a year on average in 2023-2025? | A real question with one test; the K-1 case and tax shelter become their own questions. |
| (missing) | Does a Schedule K-1 from a partnership show excess business interest expense (box 13, code K)? | The case ordinary filers actually have; today folded into help. Box and code to be verified against the K-1 instructions. |
| Partnerships and S corporations (Schedules A and B) | Amounts from your Schedules K-1 | Names the paper the user holds, not the form's schedules. |
| Excess business interest expense this year (column c) | Excess business interest expense (K-1 box 13, code K) | Tells the user where to copy from. |
| Last year's carryforward for this partnership (column d) | Interest from this partnership you could not use in earlier years | Plain; filled from last year's return when available. |
| Tentative taxable income (line 7) | Taxable income before the interest limit (we work this out) | 'Tentative' is jargon; it is figured. |
| Losses or deductions not from a business (line 8) | Deductions that are not from the business (we work this out) | Marks it as figured. |
| Capitalizable business interest (Form 8990 line 2) | Business interest added to the cost of property you built instead of deducted | Explains the term; consistent with the others. |
| Floor plan financing interest (line 5) | Interest on loans for vehicles you hold for sale (floor plan financing) | Only a dealer knows the term. |
| Other additions (line 14) / Other reductions (line 22) | Anything else to add back / Anything else to take off | Plain, paired. |
| Adjusted taxable income $0; limit $0. Deductible this year (line 34): $0; carried to next year (line 35): $0. | You can deduct this year: $0. Carried to next year: $0. (Limit: 30% of adjusted income $0 = $0, plus business interest income.) | Answer first, working second. |
| Treated as paid this year (column h): $0; carried to next year (column i): $0. | From this partnership you can use $0 this year; $0 waits for a later year. | No column letters. |

## Notes and help

| Current | Action | Proposed |
|---|---|---|
| Most businesses are not limited: only a business with average yearly gross receipts over $32 million (or a tax shelter) caps the business interest you can deduct for 2026. If you are limited, the amounts here fill in Form 8990 (Limitation on Business Interest Expense Under Section 163(j)), and ... | shorten | Most people can skip this. It matters only for a very large business, or when a partnership's Schedule K-1 shows excess business interest expense. |
| From each Schedule K-1 that reports section 163(j) excess items. Only that partnership's own excess taxable income and excess business interest income free its excess business interest expense. | shorten | Copy these from each Schedule K-1. We work out how much of the interest you can use this year. |
| Lines 4, 15, 16 and 26 are figured from these rows (Schedules A and B). | cut | (Show the four values read-only where they belong instead of a note.) |
| Help 'Additions (lines 8-16)': about 170 words listing each line and what it is figured from. | shorten | One short help per row, e.g. 'Depreciation: we take it from your Schedule C and Schedule F. Type a number only if it is missing.' |
| Help 'Who is limited' (three paragraphs) | keep | Keep, but lead with the three plain cases as a list: very large business; tax shelter; partner with excess business interest expense on a K-1. |

## Hide when not relevant

| What | Hide when | The app already knows from |
|---|---|---|
| The whole screen (both tabs) | No business income, no partnership / S corporation K-1 on file and no carried-forward business interest | business-income-*, farm-income-* forms; K-1 statement entries; computation().form8990.importedPriorYearCarryforward |
| 'Amounts from your Schedules K-1' | No Schedule K-1 (Form 1065 or 1120-S) on file | StatementDataService.listEntries for the K-1 forms |
| Adjusted income review | Only the K-1 case applies (small business partner) | the two gate answers (tax rule to be confirmed - see cautions) |
| Floor plan financing, capitalized interest, tax shelter | Inside 'Less common' until opened | n/a |
| Spouse copy | No spouse, or spouse has no business and no K-1 | filing-status; spouse business forms and statements |

## Ask once

| Question | Also asked on | Should live on |
|---|---|---|
| Partnership / S corporation name and EIN | Schedule K-1 (Form 1065) and Schedule K-1 (Form 1120-S) statements | The K-1 statement; shown here read-only |
| Business interest carried forward from earlier years | Prior-year carryovers screen (from code) and auto-import from last year's return | Last year's return / the carryovers screen; shown here with 'change' |
| Depreciation, net operating loss, qualified business income deduction, business interest paid | Business income (Schedule C), Farm income, the return itself | Those screens; here read-only (already figured when blank) |

## Fill in for the user

| Field | From | How shown |
|---|---|---|
| Lines 1, 7, 8, 9, 10, 11, 12, 13, 18, 20 | The computed return (already figured when left blank) | As read-only rows with the amount and its source, not as empty boxes with a placeholder |
| Carryforward (line 3) | Last year's return done here | 'From last year: $...' as a filled, read-only value with 'change' |
| Partnership and S corporation rows | Schedules K-1 on file (name, EIN) | Rows pre-listed; amounts typed (no dedicated 163(j) field was found on the K-1 screens by text search) |

## Input speed

- Typical user: A partner whose K-1 shows excess business interest expense (rare); second, a large sole proprietor (very rare)
- Today: Estimate, partner: must answer Yes to a question that is not true for them, then type 6 fields per partnership and scroll past 17 boxes that do not concern them (3 windows). Proprietor: 1 click, 2-5 typed fields, reads 22 labels to find which ones are needed.
- After: Estimate, partner: 1 click, 2-4 typed amounts per partnership, half a window. Proprietor: 1 click, review list, 0-3 typed fields.
- Biggest saving: Turning the ten figured boxes into a review list and listing partnerships from the K-1s on file.

## Quick wins

- Style the Remove / Add buttons like the rest of the app.
- Split the gate into plain questions and add the K-1 case.
- Divide 'Adjusted taxable income' into 'Added back' and 'Taken off'.
- Confirm before removing a row.
- Put the result in a result block with the answer first.

## Bigger changes

- Hide the form unless a business, a K-1 or a carryforward exists.
- Figured lines as read-only rows with source and 'change'.
- Rows pre-listed from Schedules K-1.
- Load the figured values on the spouse copy too.

## Questions for the owner

- Should the K-1 excess business interest expense be read from the Schedule K-1 screens (needs a field there) instead of typed here?
- For a joint return the Family Head copy shows the household's figured values and the spouse copy shows none - should there be one form per return instead of two?

## Possible defects

- Remove / Add a partnership / Add an S corporation are unstyled native buttons (component has no local styles for .section-remove / .toolbar-button; seen in form-8990.expanded.1.png).
- Gate and subtitle omit the partner-with-excess-business-interest-expense case that the help text itself names; such a filer answering No truthfully cannot enter the K-1 rows.
- Spouse copy never shows figured values or the imported carryforward (ngOnInit loads them only for person === 'taxpayer').
- Row Remove has no confirmation.
- Help source cites 'Instructions for Form 8990 (Rev. December 2025)' while labels use the Rev. December 2026 draft line numbers - the two will disagree for a user holding either paper.

## Suggestions for the standard

- A pattern for 'figured, but you may override' values: read-only row with amount, source and a 'change' link - never an empty box with a placeholder.
- Shared button styles must live in the shared stylesheet; a form without local CSS should still get styled row buttons.
- One result-block style for outcome sentences.

## Tax wording to verify

- The $32 million test is the average of the three prior tax years and has aggregation rules; '2023-2025' is right only for a calendar-year 2026 filer.
- Whether a small-business partner with excess business interest expense needs only Schedule A and not the adjusted taxable income lines must be confirmed against the Instructions for Form 8990 before hiding that section.
- The K-1 box and code for excess business interest expense (box 13 code K) is from memory - verify against the 2026 Schedule K-1 instructions.
- 'Tax shelter' has a statutory meaning (section 448(d)(3)); keep the term and explain it in help.

## Not checked

- Help popups read from source (first 8 of 12 items), not seen rendered.
- Whether the K-1 statement screens hold the 163(j) items (text search found none).
- Compute behaviour when the gate is No but K-1 rows would be needed.
- Word count is an estimate (rendered characters / 6).
- Keyboard behaviour; intake YAML (8990-business-interest-limitation.yaml) not compared line by line.

