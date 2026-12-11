# Batch incomes_4 - notes (10 Incomes forms, family-head tab) - 2026-12-11

Files: `forms/json/taxpayer__<form_id>.json` for rental-income-taxpayer, pension-annuity-income-taxpayer,
childcare-expenses, business-property-sales-taxpayer, business-casualties-taxpayer, like-kind-exchanges-taxpayer,
lump-sum-distribution-taxpayer, other-earned-income, combat-pay-taxpayer, uncollected-ss-medicare-taxpayer.
Tiles looked at: `tiles/forms/incomes_4/`. Analysis only; nothing under us-tax-ui / us-tax-be / yamls was changed.

## Scores (1 poor - 5 good; sum of 7)

| Form | Lay | Lang | Sect | Flow | Speed | Relev | Consist | Sum |
|---|---|---|---|---|---|---|---|---|
| Pension withdrawals | 2 | 3 | 2 | 2 | 2 | 2 | 2 | 15 |
| Child and dependent care | 1 | 3 | 2 | 3 | 2 | 3 | 1 | 15 |
| Other earned income | 2 | 3 | 2 | 2 | 3 | 1 | 2 | 15 |
| Lump-sum distributions | 3 | 2 | 3 | 2 | 3 | 1 | 3 | 17 |
| Uncollected Social Security | 2 | 2 | 3 | 3 | 3 | 2 | 2 | 17 |
| Rental & royalty income | 3 | 2 | 3 | 2 | 2 | 2 | 4 | 18 |
| Like-kind exchanges | 3 | 2 | 3 | 2 | 2 | 3 | 4 | 19 |
| Business property sales | 3 | 2 | 3 | 3 | 3 | 2 | 4 | 20 |
| Combat pay | 3 | 3 | 3 | 4 | 4 | 1 | 3 | 21 |
| Business casualties and thefts | 3 | 3 | 3 | 3 | 3 | 3 | 4 | 22 |

## Cross-form patterns

1. **The app asks what its statements already say.** Pension asks "Did you receive a pension statement ...?",
   "Did any of your pension statements leave the taxable amount blank?", rollover amounts and early withdrawal, all of
   which are on the Form 1099-R (box 2b, box 7 codes, box 5). Lump-sum asks "born before January 2, 1936" with the date of
   birth on file. Child care asks the disability question for a dependent it has just labelled "Under 13". The
   statement-reading forms (Other earned income, Combat pay, Uncollected "Fill from a Form 1099-NEC") prove the data
   is reachable. Rule wanted: a form states what it read and asks only the remainder (S5, S8, S9).
2. **Seven of the ten should not be in most people's sidebar at all.** Each has a trigger the app holds:
   Combat pay = W-2 box 12 code Q; Lump-sum = date of birth before 1936 or Form 1099-R code A; Other earned income =
   Form 1099-R code 3 / 8 / P; Uncollected = a Form 1099-NEC / 1099-MISC; Business property sales, casualties and
   like-kind = a business, farm, rental or depreciable asset on the return; Child care = a dependent, a spouse, or W-2
   box 10. Today all ten are listed for everybody and for the spouse; three also say "nothing found" on arrival.
3. **Empty-state pages with a full action bar.** Combat pay (no question at all) and Other earned income (two
   "No Form 1099-R looks like ..." boxes) still show Clear, Reset and Save. Header pills in red for a zero count
   ("Forms 1099-R on file: 0", "Dependent care benefits in Form W-2 box 10: 0") read as errors.
4. **Rare material has the same weight as the common path inside repeated cards.** Rental (passive / at-risk /
   AMT carryover per property, REMIC for all), Business property sales (condemnation, opportunity fund on every sale),
   Like-kind (section 1245 / 125x boxes, a federal-official option that swaps the whole card). S6 allows one
   "less common" disclosure at the end of a form; these need one **per item card**.
5. **No result line on the four transaction forms.** Rental (rent minus expenses), Business property sales (gain),
   Business casualties (loss), Like-kind (gain taxed / put off / new basis) show nothing back. Uncollected and Combat
   pay do show results and are the models.
6. **Tax-code vocabulary in option lists.** "Building or other real property (section 1250)", "Equipment ... (section
   1245)", "the section 469(c)(7)(A) election", "Reason code A / C / G / H", "Exception number (01-24, or 99 ...)",
   "Part II / Part III". The same two section-numbered lists are copied on three forms.
7. **One fact asked on two forms.** Disability pension before retirement age (Pension + Other earned income);
   retired public-safety-officer premium exclusion (Pension + Other earned income); "actively run business / 500-hour
   safe harbor" (Rental + Business casualties + Like-kind); sale of a rental (Rental + Depreciable assets + Business
   property sales, with the related-buyer question twice); combat pay (Combat pay + a typed amount on Child care);
   foreign wages (Other earned income + Foreign income); rollover (Pension + Lump-sum).
8. **Two generations of screens.** List-driven forms (Rental, the three business-property forms, Lump-sum) share the
   look. Hand-built ones (Pension, Child care, Other earned income, Uncollected, Combat pay) each have their own
   banners, radios (browser 13/16 px), Remove styles (red text, green with a bin) and note colours. Child care renders
   with no form styling at all.
9. **Separate drifted spouse files** for Pension (2,824 lines), Combat pay and Uncollected; wording already differs
   (Pension spouse: "this year", "taxpayer + spouse combined total").
10. **Guidance, warnings and blockers share one colour** (amber on Business casualties and Lump-sum; red banners on
    Pension appear at the first click, before the user could answer).
11. **Dates** show "YYYY-MM-DD" (shared control) or the browser's "yyyy-mm-dd" (Pension); the standard says MM/DD/YYYY.
    The lump-sum message prints the date of birth as "1990-01-01".

## Merge / split / move

- **Other earned income -> dissolve.** Disability pension and returned contributions become follow-ups on the Form
  1099-R / Pensions; strike pay, foreign-employer wages and the higher plan limits become an "Other pay" block on
  Employment.
- **Lump-sum distributions -> under Pensions**, as an action on a qualifying Form 1099-R; hidden otherwise.
- **Combat pay -> inside Earned income credit** (both spouses and the dependent-care election on one page); listed only
  with W-2 code Q.
- **Child and dependent care -> Deductions / credits** (or a Family group); one copy per return - the spouse-tab copy is
  meant only for a separate return.
- **Uncollected Social Security -> rename** ("Paid as a contractor, really an employee") and enter from the Form
  1099-NEC / Business income.
- **Business property sales + Business casualties + Like-kind exchanges -> one entry** "Sold, swapped or lost business
  property", shown only when the return has a business, farm, rental or asset; Installment sales as a follow-up of a
  sale. Section 1043 (federal divestiture) becomes its own rare card.
- **Rental & royalty income:** REMIC to a closed "less common" block (or Other incomes); Farm rental as a property type.
- **Pension:** one component for both spouses; 16 cards regrouped into 5 sections.

## Suggestions for the standard

- S6+: a per-item "Less common for this <item>" disclosure inside repeated cards.
- A statement-list block pattern (what is on file, source named, add link) that replaces "did you receive a
  statement?" questions; and: a statement-driven section is not rendered when no matching statement exists.
- Empty state: a form with nothing to ask is not listed; if reached, one sentence and no action bar. No header pills.
- Result line for a transaction item (gain / loss / amount counted) and a page total (extends S13).
- Either/or tax choices: figure both ways, preselect the better one, show the difference (Combat pay already does most).
- Option lists: at most 5-6 common options + "Other kinds"; never statute numbers or IRS code letters as option text.
- Address block rule (street / apt / city / state list / ZIP on two lines).
- Field hint position (under the control) so fields in a row line up.
- Note styles: guidance (neutral), warning (amber), blocker (red, with a next step); nothing blocking is shown before
  the user has had a chance to answer.
- A sub-group heading is not rendered when it has no visible question.
- The required mark never wraps apart from its label.
- "Cannot be obtained" values are a tick box, never a magic word typed into the field ("unknown", "Tax-Exempt", "LAFCP").
- A gate's Yes/No sits directly under the question; conditions go in a two-line hint.
- Forms are named for the user's situation, not a return line or form number.
- "Pick from your household" pattern for forms needing a person already on the return.

## Possible defects noticed (details in each JSON)

- Child care: person-card title is blank - the name expression yields a single space, so "Person N" never shows; the
  screen renders with none of the shared form styles; spouse copy asks about "a disabled spouse".
- Pension: radio row "Monthly / Quarterly / Twice a year / Once a year" overlaps the next column's label; "Was you a
  public-safety employee"; "began before mid-1986" vs "before November 19, 1996" for the same method.
- Business casualties: empty sub-heading "GAIN ON THE REIMBURSEMENT" on every property; gate lacks the year.
- Rental: depreciation note prints `described "as this property is"` when the address is blank.
- Like-kind: the required star wraps alone; a footnote says an intermediary's default is "not figured here" while the
  method list offers that case.
- Lump-sum: Form 1099-R money boxes stay open with no Form 1099-R; the date-of-birth conflict only warns.
- Other earned income / Pension: the public-safety-officer exclusion and the disability-pension answer can be entered
  on both forms (possible double count or contradiction - compute not traced).
- Uncollected: the capture could not operate the gate radios (expanded = default) - check their markup.

## What I did not check

- No live app, no keyboard or focus testing, no builds. Everything "after the gate" on Uncollected Social Security and
  Combat pay, the royalty path of Rental, the normal like-kind groups (the capture ticked the section 1043 option), the
  Pension RMD / per-pension cards, the Child care "Less common situations" block, and all statement-filled states
  (test account has one W-2 and no Form 1099-R, 1099-MISC, dependents or assets) are **from code, not seen**.
- Help-modal texts were sampled only for Rental; the other help data files were not read.
- Compute behaviour behind the suspected double entries was not traced.
- `words_all_open` in every JSON is an estimate (captured text characters / 6); other counts come from
  `data/metrics/*.json`. Speed figures are estimates.
- Intake YAMLs were checked for section lists only (they describe the same content under older, form-line names).
- Spouse copies: default screenshots only, plus a template diff for the three separate spouse files.
