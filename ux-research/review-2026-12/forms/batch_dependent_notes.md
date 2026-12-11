# Batch `dependent` - cross-form notes (13 input forms on a dependent's tab)

Analysis only. Files: `forms/json/dependent__*.json` (13). Screenshots viewed as 1440x1400 tiles under
`tiles/forms/dependent/`; counts from `data/metrics/dependent__*.json` and `draft__dependent.*.json`.
"Screen y" values = metrics y + about 59 px of shell (checked against the screenshots).

## Which forms reuse a family-head component

| Form on the dependent tab | Component | Kind |
|---|---|---|
| Add dependent (draft), Dependent | `form-dependent` | dependent-only |
| Own children | `form-dependent-own-children` | dependent-only |
| Child's int. & dividends | `form-child-interest-dividends` | dependent-only (feeds the PARENTS' return) |
| Kiddie income | `form-kiddie-income-taxpayer` | family-head component, dependent mode adds a card |
| Employment | `form-employment-taxpayer` | family-head component |
| Tips | `form-tip-income-taxpayer` | family-head component |
| Medicaid waiver payments | `form-medicaid-waiver-taxpayer` | family-head component |
| Uncollected Social Security | `form-uncollected-ss-medicare-taxpayer` | family-head component |
| Capital gain/loss | `form-capital-gain-loss-taxpayer` | family-head component |
| Income adjustments | `form-income-adjustments` | family-head component, cut-down mode (IRA only) |
| Additional deductions | `form-additional-deductions` | family-head component, cut-down mode (car loan only) |
| Estimated tax payments | `form-estimated-tax-payments` | family-head component |

For the nine shared components the full template analysis belongs to the family-head file; the dependent files
concentrate on what differs for a dependent.

## Cross-form patterns (most important first)

1. **Own-return screens are listed when no own return is being prepared.** Ten of the 13 screens exist only for the
   dependent's OWN tax return (Own children, Employment, Tips, Medicaid waiver, Uncollected Social Security, Capital
   gain/loss, Kiddie income, Income adjustments, Additional deductions, Estimated tax payments). The sidebar lists all
   of them for every saved dependent (`shell.component.ts:1583-1634` checks only `dependentId`). In every screenshot
   the Tax Return section says "Dependent is claimed on the parents' return" directly under eight income screens. The
   app already holds the fact (`ownReturnOn`, `form-dependent.component.ts:506`). One hide rule removes ten screens
   for the typical family.
2. **Age is known and barely used.** The date of birth is on the dependent's record. It gates the student question,
   the Trump sections and Kiddie's support card - but a 4-year-old still gets Own children, Medicaid waiver payments
   (pay as a carer), car loan interest, Chapter 11 bankruptcy, prison wages, deferred compensation, marriage and
   blindness. Kiddie income and Child's interest read the age and only print a note when the child is too old.
3. **Counters show household data (trust defect).** Same child, no W-2: Employment says "Forms W-2 ... on file: 0"
   (red); Tips and Medicaid waiver say 1 (green) because they count every W-2 in the household
   (`form-tip-income-taxpayer.component.ts:942-946`, `form-medicaid-waiver-taxpayer.component.ts:1318-1322`);
   Uncollected Social Security says 1 and "Social security wages on Forms W-2: $1,000" because with a blank
   dependent SSN every W-2 passes the filter, and the total is also written into the form's saved imports
   (`form-uncollected-ss-medicare-taxpayer.component.ts:1281-1295`). Employment's rule (the dependent's SSN only,
   none when unknown) is the right one.
4. **"You" means two different people on one tab.** Employment addresses the child as "you" in every question ("Your
   wages", "Did you receive any wages ...", "Were you a debtor in a chapter 11 bankruptcy case ..."), Tips has "I
   received ..." tick boxes, Medicaid waiver slips into "paid you", "Note to self", "you can choose"; Capital
   gain/loss asks "Has Sample entered it under Statements?" (the parent types). On Child's interest, Kiddie income
   and Dependent "you" correctly means the parent. Eight of the nine shared components already have a who-helper;
   the misses are literal strings.
5. **Dead ends: pointers to screens a dependent does not have.** "Business income (Schedule C)" (Employment,
   Medicaid waiver, Uncollected Social Security), "Form 4852 (Substitute for Form W-2)" (Employment: "Before
   continuing this form, add a Form 4852 ..."), "Installment sales / Business property sales" (Capital gain/loss),
   Schedule C / E / F interest boxes (Additional deductions), "If Sample has a business or farm" and "Only if Sample
   itemizes" (Kiddie income). The code knows (link targets return null and the name prints as bold text).
6. **Cut-down modes keep the full form's intro.** Income adjustments still promises "student loan interest,
   educator expenses, alimony"; Additional deductions still says "tips, overtime ... and seniors 65 or older" on a
   child's screen - then a note or a text-only card says only one thing is asked.
7. **The same facts asked on two screens.** Joint return (Dependent > Marriage and Child's interest > Eligibility);
   lived with you (Dependent months and Child's interest "custodial parent"); estimated payments (Child's interest
   and Estimated tax payments); citizenship twice on the Dependent form itself; Trump account on three screens
   (Dependent, Income adjustments, Statements 1099-R).
8. **Statement questions instead of statement facts.** Capital gain/loss asks nine "Did Sample get a Form ...? /
   Has Sample entered it ...?" rows; Employment's gate is auto-answered from a W-2 but still shown as a question.
   Child's interest is the good example (lists the child's statements, typed amounts only override) - though it
   shows the totals as grey placeholders.
9. **No Back / Next and no sticky footer on the dependent tab.** All 13 show "Reset" (left) and "Save" (right)
   only; the tab's order is the single screen `dependent` (`shell.component.ts:2757-2758`).
10. **Look differs screen to screen inside one tab.** Yes/No: green 20 px rings (10 screens), pale-label rings
    (Employment), native blue radios (Tips), native unspaced radios (Medicaid waiver), sentence-long options
    (Uncollected). Messages: red text, orange text, blue panels, an amber panel. Money boxes 181 / 298 / 460 / 943 px.
    Add-row: outlined button (4 screens) vs green text link (Estimated tax payments). SSN: masked on Dependent, plain
    on Own children; placeholders "###-##-####" vs "123-45-6789". Dates "YYYY-MM-DD" everywhere, plus one
    browser-native date box (Employment, Chapter 11).
11. **Help icons**: one per question at the far right edge, click-only `<i role=button tabindex=0>` (no key
    handler) - 90 on Capital gain/loss, 37 on Tips, 22 on Dependent.

## Merge / split / move

- **Split `dependent`** into: "About <name>" (facts + result line), "Trump account" (election, address, and the
  excess-contribution boxes now on Income adjustments), and "<name>'s own tax return" (the Prepare/Stop choice, the
  2025 figures now on Dependent, estimated payments, withholding timing).
- **Group the own-return screens** behind that choice: nothing listed until the user says <name> needs a return;
  then a short list - Job pay (Employment, with Tips / Uncollected Social Security / Medicaid waiver as "Less common
  situations" lines rather than three sidebar items), Investment sales (Capital gain/loss), Tax on investment
  income (Kiddie, a conditional card), IRA savings, Car loan interest, Tax payments, <name>'s children.
- **Child's int. & dividends** is the one screen that changes the parents' return: keep it on the child's tab under
  a parent-facing heading, hide it when age rules it out, and treat it and the child's own return as alternatives
  (cross-link with Capital gain/loss for fund payouts).
- **Drop one-item sidebar sections** on a dependent's tab ("Deductions" = Additional deductions only;
  "Applications" = Estimated tax payments only).
- **Add dependent** needs a visible tab + Cancel while adding, and entry points from the scenario picker and the
  checklist; "Delete selected" is live on the unsaved draft.

## Suggestions for the standard

- Whole-screen relevance: a screen that feeds a return that is not being prepared is not listed.
- Age-driven relevance: once a date of birth is known, questions that cannot apply at that age are never shown.
- Wording on dependent tabs: "you" = the signed-in parent, always; the dependent is always named; shared
  templates take every pronoun from the who-helper.
- Statement counters: one component, counts only this person's statements, neutral when zero (extend S9).
- S9: a statement-derived amount is a visible read-only value with a source and "change" - not a placeholder;
  when statements for the person are on file the form lists them and never asks "did you get a Form ...?".
- Cut-down modes of shared components carry their own title, intro and first card title (S1).
- Either/or screens (Form 8814 vs the child's own return): show the one in play and a one-line pointer.
- Result line (S13) needs a defined look; S14 should forbid a question rendered as a heading; S17 should forbid
  sentence-long Yes/No options; S12 should define the collapsed summary line; a "checklist gate" pattern for
  several pass/fail tests; "blank means none" needs an explicit none state (S5); a sidebar section with one item
  is not shown as a section; three message box styles (blocking / warning / tip).
- Person-adding flows: visible tab or breadcrumb + Cancel; destructive tab-bar actions disabled until the person
  exists.

## Possible defects worth a code check (not fixed - analysis only)

1. Uncollected Social Security (dependent, no SSN on record): family head's W-2 count and $1,000 Social Security
   wages shown and saved into the dependent's Form 8919 imports.
2. Tips and Medicaid waiver (dependent): W-2 chip counts household W-2s.
3. Employment (dependent): whole screen worded to "you"; notes instruct adding Form 4852 / Business income, which a
   dependent's tab lacks.
4. Own-return screens listed and saveable with no own return.
5. Income adjustments (dependent): Trump excess card shows when the date of birth is unknown; intro lists things
   not asked.
6. Additional deductions (dependent): "Was the loan taken out by the buyer (in their name)?" does not tie the loan
   to the dependent.
7. Estimated tax payments (dependent): no prior-year refund prefill and no Schedule K-1 (Form 1041) box 13 code A
   listing (early return) - check whether the calculation still counts the K-1 credit.
8. Medicaid waiver "Available statements": recipient label can only be You / Spouse / Unknown.
9. Draft dependent: "Delete selected" enabled with nothing saved.
10. Help icons focusable but not keyboard-operable (all 13).

## Scores (sum of 7, max 35; lowest first)

| Form | L | Lang | Sec | Flow | Speed | Rel | Cons | Sum |
|---|---|---|---|---|---|---|---|---|
| employment-dependent | 2 | 1 | 2 | 2 | 2 | 1 | 2 | 12 |
| dependent (new, unsaved) | 2 | 2 | 2 | 2 | 2 | 1 | 3 | 14 |
| dependent | 2 | 2 | 2 | 2 | 2 | 2 | 3 | 15 |
| capital-gain-loss-dependent | 2 | 2 | 3 | 2 | 2 | 1 | 3 | 15 |
| kiddie-income-dependent | 3 | 2 | 2 | 1 | 3 | 1 | 3 | 15 |
| tips-dependent | 2 | 3 | 2 | 3 | 3 | 2 | 2 | 17 |
| medicaid-waiver-dependent | 3 | 2 | 2 | 3 | 4 | 1 | 2 | 17 |
| uncollected-ss-medicare-dependent | 2 | 2 | 3 | 3 | 4 | 1 | 2 | 17 |
| estimated-tax-payments-dependent | 2 | 3 | 3 | 2 | 3 | 1 | 3 | 17 |
| child-interest-dividends | 3 | 2 | 3 | 2 | 3 | 2 | 3 | 18 |
| additional-deductions-dependent | 2 | 3 | 3 | 3 | 3 | 1 | 3 | 18 |
| income-adjustments-dependent | 3 | 2 | 2 | 3 | 4 | 2 | 3 | 19 |
| own-children-dependent | 3 | 3 | 4 | 3 | 3 | 1 | 3 | 20 |

Relevance is the weakest dimension across the batch (nine forms score 1).

## What I did not check

- Nothing was opened in a browser: keyboard order, focus, error states and Save feedback are from code.
- Captures that never opened the deeper states: Uncollected Social Security (gate not answered Yes - firm rows from
  code), Medicaid waiver (capture answered "self-employed = Yes", which hides the payer / cap / election cards),
  Tips with a W-2 pre-fill, Child's interest with statements on file (test child had no SSN), Dependent's
  qualifying-relative / MFS / Form 8332 / Trump follow-ups / own-return-enabled states.
- Capital gain/loss: tiles 1, 2, 4, 5 of 6 viewed; tiles 3 and 6 not.
- 1366 and 1920 widths: metrics only for the draft; not checked for the other 12.
- Help texts (`data/*-help.ts`) were sampled, not read in full; word counts in `today.counts.words_all_open` are
  estimates (rendered characters / 6).
- Calculation side: whether answers saved on own-return screens are ignored when no own return exists; whether the
  saved Form 8919 import is used or recomputed; IRA deduction limits for a dependent; Form 8814 over-age handling.
- 2026 dollar figures quoted in proposed wording ($1,350 / $13,500 for Form 8814, $2,700, $1,500, $5,000) come from
  the screens' own text or the 2025 form and need checking against the 2026 IRS instructions.
- yamls: `identification-dependent.yaml`, `child-interest-dividends.yaml` and `8615-kiddie-income-taxpayer.yaml`
  were skimmed only (they mirror the screens' labels).
