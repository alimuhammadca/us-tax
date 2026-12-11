# HSA (Form 8889)

- Tab: taxpayer | Section: Incomes | Form id: `hsa-taxpayer`
- Component: `C:/us-tax/us-tax-ui/src/app/forms/form-hsa.component.ts:123`
- Spouse copy: `hsa-spouse` - Same component with person='spouse' (one file, wording switched by who.*): 'Was your spouse an eligible individual ...'. Only the default state was captured for the spouse (856 px); it matches the family-head default. No separate recommendations.
- Purpose: Tell us what went into and came out of your health savings account (HSA) so we can work out your deduction and whether any withdrawal is taxed.
- Who needs it: People with a high-deductible health plan and an HSA - occasional to common among employees with that plan. Anyone with W-2 box 12 code W, a Form 1099-SA or a Form 5498-SA needs it; nobody else does.
- Proposed name: **Health savings account (HSA)** - For people with an HSA: what went in, what came out, and what it paid for.
- Placement: move to Deductions (or a 'Health' group): the main result is a deduction, not income; earlier finding lists it among non-income items under Incomes. Keep one item per person.

## Scores (1 poor - 5 good)

| Area | Score | Why |
|---|---|---|
| layout | 3 | Clean list-driven cards with one grid (298 px boxes at three left edges), gate in the first window. But 48 px gaps and full-width cards make 2,387 px for 31 controls; two-line labels push boxes out of line in a row (y 727 vs 710 in hsa-taxpayer.expanded.png); boxes are borderless grey. |
| language | 3 | Short labels, but many lean on tax terms: 'high-deductible health plan (HDHP) coverage', 'eligible individual', 'the last-month rule', 'excess', 'funding'; label suffixes '- optional', '- only to correct the Form W-2 amount', '- needed only for an excess' do the work of gating. |
| sections | 3 | Four clear cards with noun titles; 'Earlier years' mixes three unrelated rare topics; the gate card holds a single question. |
| flow | 2 | Withdrawals (common: most HSA owners spend from it) comes last, after 'Earlier years' (rare). Eligibility comes after the amounts it limits. |
| speed | 3 | Statements are listed and linked and the year-end value is filled from Form 5498-SA - good. The typical user still passes 31 controls to answer about 4; the month chart needs 12 selections with no 'same for all months'. |
| relevance | 2 | After Yes every card and question is open: Archer MSA, IRA transfer, earlier-year tests and the age-65 exception show to a 30-year-old with only payroll contributions. |
| consistency | 4 | Uses the shared list-driven kit (cards, 20 px green radios, Clear, shared action bar). Deviations: UPPERCASE sub-heading 'COVERAGE ON THE FIRST DAY OF EACH MONTH', bordered selects beside borderless money boxes. |

## Today

Title 'HSA (E2E)', a two-line intro, then a card 'Health savings account' with one starred Yes/No at y = 346 and a note about Schedule 1 line 13 and Income adjustments. Yes opens four cards in this order: 'Contributions' (coverage choice + 5 to 7 money boxes in three columns), 'Eligibility' (2-3 Yes/No and, when coverage changed, a chart of 12 drop-downs all starting at 'Not eligible'), 'Earlier years' (up to 6 questions about the last-month rule and IRA transfers) and 'Withdrawals' (3 money boxes and a Yes/No). Statements on file are listed with links at the top of the matching card (from code; the capture had none). Expanded height 2,387 px, 20 help icons.

| Section | Opens when | Questions | Remark |
|---|---|---|---|
| Health savings account | always | 1 | One Yes/No in a card with a Clear button; the note under it talks about Schedule 1 line 13. |
| Contributions | gate = Yes | 8 | Coverage type, own contributions, 'Employer contributions - only to correct the Form W-2 amount', 'Archer MSA contributions - optional', 'Transferred from an IRA - optional', excess paid back (2), 'Value of the HSAs on December 31, 2026 - needed only for an excess'. |
| Eligibility | gate = Yes | 4 | 'Were you an eligible individual on the first day of every month of 2026?', coverage change, last-month rule, share of family limit; 12-select month chart when needed. |
| Earlier years | gate = Yes | 6 | Rare topics (old excess, last-month rule for 2025, IRA-to-HSA transfer test) placed before Withdrawals and open for everyone. |
| Withdrawals | gate = Yes | 5 | Open even when no Form 1099-SA exists and nothing was taken out. |

Counts: sections 5, questions default 1, questions all open 31, help icons 20, notes 4, words all open 390, height default px 856, height expanded px 2387, first question y px 346

## Findings

- **[High / flow / effort M]** Card order is Contributions, Eligibility, Earlier years, Withdrawals. 'Earlier years' asks 'Did you use the last-month rule for 2025?' and 'Did you stop being eligible in 2026 within 12 months after an IRA-to-HSA transfer, other than by death or disability?' before the user reaches the withdrawals they actually have a form for.
  - Evidence: hsa-taxpayer.expanded.png tile 1 y 75-620 (Earlier years) then y 668 (Withdrawals)
  - Recommendation: Order: coverage, money in, money out, then one closed 'Less common situations' block holding the earlier-year and transfer questions. (S6, S11)
- **[High / relevance / effort M]** 'Withdrawals' is open for someone with no Form 1099-SA; 'Contributions' shows 'Archer MSA contributions - optional' and 'Transferred from an IRA - optional' to everyone.
  - Evidence: hsa-taxpayer.expanded.png tile 0 y 668-850; tile 1 y 668-900
  - Recommendation: Open 'Money taken out' only when a Form 1099-SA is on file or the user says they took money out; move Archer MSA and IRA transfer to 'Less common'. (S6, S7)
- **[Medium / language / effort S]** 'Were you an eligible individual on the first day of every month of 2026?' - 'eligible individual' is a defined term (covered by a qualifying plan, no other cover, not on Medicare, not someone's dependent) that the label does not explain.
  - Evidence: hsa-taxpayer.expanded.png y 990
  - Recommendation: 'Were you covered by your high-deductible health plan for all of 2026?' with a one-line note: 'and had no other health cover and were not on Medicare'. (S14, S20, S21)
- **[Medium / speed / effort M]** The month chart is 12 drop-downs, each starting at 'Not eligible'; a user whose coverage changed in July must open 12 lists.
  - Evidence: hsa-taxpayer.expanded.png y 1156-1368
  - Recommendation: Ask 'Which month did it change?' and 'From what to what?' and fill the chart; or add 'Copy to the months after'. Keep the chart for irregular cases. (S26, S25)
- **[Medium / language / effort M]** Under the chart: 'The limit is the larger of the December 1 coverage's full-year limit and this chart's total (Instructions for Form 8889, line 3, rule 4).'
  - Evidence: hsa-taxpayer.expanded.png y 1388
  - Recommendation: Replace with a result line: 'Your limit for 2026: $X' and move the rule to help. (S13, S21)
- **[Medium / other / effort M]** No result is shown anywhere: the user types contributions and withdrawals and never sees the limit, the deduction, or whether a withdrawal is taxed. The only feedback is the note 'Money used for medical costs isn't taxed; the rest is income plus a 20% additional tax, with the exceptions above.'
  - Evidence: hsa-taxpayer.expanded.png tile 1 y 888
  - Recommendation: Add 'Your 2026 limit', 'Deduction so far' and 'Taxed withdrawals' lines that update as amounts change. (S13)
- **[High / language / effort M]** Gate note: 'The deduction figured here goes on Schedule 1 (Additional Income and Adjustments to Income) line 13 and replaces an HSA amount typed on Income adjustments.' The same amount can be typed on two screens.
  - Evidence: hsa-taxpayer.expanded.png y 443; findings/incomes.md IN-5 item 3
  - Recommendation: Remove the HSA amount from Income adjustments (show it there read-only, 'from HSA - change'); then delete this note. (S8, S21)
- **[Low / language / effort S]** Intro: 'We figure the deduction, the taxable part of any withdrawals and any extra tax, and fill in Form 8889 (Health Savings Accounts (HSAs)).' - 'figure', doubled brackets.
  - Evidence: hsa-taxpayer.expanded.png y 270-292
  - Recommendation: 'Tell us what went into and came out of your HSA in 2026. We work out the rest.' (S1, S20)
- **[Medium / relevance / effort S]** 'Was all the money not used for medical costs paid out after the account owner turned 65, became disabled or died?' is asked even when all withdrawals were for medical costs, and regardless of the owner's age, which Identification holds.
  - Evidence: hsa-taxpayer.expanded.png tile 1 y 828
  - Recommendation: Ask only when 'paid for medical costs' is less than the amount taken out; pre-answer from date of birth when the person was 65 all year. (S5, S7, S8)
- **[Medium / validation / effort S]** 'Total paid out - only if a Form 1099-SA is missing or wrong' and 'Employer contributions - only to correct the Form W-2 amount' are override boxes sitting in the normal grid; nothing shows the statement amount they would replace beside them.
  - Evidence: tile 0 y 675-730; tile 1 y 730-800
  - Recommendation: Show the statement amount as read-only text with a 'change' link that reveals the override box. (S9)
- **[Low / layout / effort S]** In a three-box row, two-line labels ('Contributions for 2026 not made through an employer') push their boxes 17 px lower than the neighbour with a one-line label; the row looks ragged.
  - Evidence: hsa-taxpayer.expanded.png y 706-748 (boxes at y 727, 727, 710)
  - Recommendation: One question per row in the reading column, money box 160 px; or bottom-align boxes in a row. (S2, S15, S19)
- **[Low / sections / effort S]** The gate lives in its own card titled 'Health savings account' with a Clear button; five Clear buttons on the page.
  - Evidence: hsa-taxpayer.expanded.png y 322-497
  - Recommendation: Gate without a box; no per-section Clear on a form this size (one 'Start over' in the footer). (S10)
- **[Medium / prefill / effort S]** When statements exist and the gate is blank the form says '<Your Form ...> is entered - answer Yes.' instead of answering.
  - Evidence: template: *ngIf hasHsaActivity === null && rows.length > 0
  - Recommendation: Answer it and say why ('You entered a Form 1099-SA, so this form is open'). (S5)
- **[Low / accessibility / effort S]** Month selects carry visible labels, but the money boxes are grey fills with no border; placeholders '0.00' look like entered values.
  - Evidence: hsa-taxpayer.expanded.png y 727, 808
  - Recommendation: Standard bordered field, empty placeholder, $ prefix. (S16, S22)

## Proposed form

1. **(no box) opening** - shown when: always; when a W-2 code W amount, Form 1099-SA or Form 5498-SA is on file the question is replaced by the list of those statements
   - Did you have a health savings account (HSA) with money going in or out in 2026?
   - _Statements block: 'W-2 Acme - employer put in $2,400', 'Form 1099-SA - $1,150 taken out', each with 'open'._
2. **Your health plan** - shown when: step 1 = Yes / statements exist
   - Who did your health plan cover? (Only me / Me and my family)
   - Were you covered by this plan for all of 2026?
   - (if No) Were you covered on December 1, 2026?
   - (if not all year, or the answer below is Yes) Which months were you covered, and how? (start month / end month helper, chart for irregular cases)
   - (if all year) Did the plan change between 'only me' and 'family' during 2026?
   - (family + spouse also has an HSA) Your share of the family limit, if not half
   - _Result line: 'Your limit for 2026: $X (includes $1,000 extra because you are 55 or older)' - age from Identification._
3. **Money put in** - shown when: step 1 = Yes
   - Put in through your employer - shown from W-2 box 12 code W, 'change' to correct
   - Money you put in yourself (not through your paycheck)
   - _Result line: 'Deduction: $X'. If total exceeds the limit, the two excess questions and the December 31 balance appear here with one sentence explaining why._
4. **Money taken out** - shown when: a Form 1099-SA is on file, or the user answers Yes to 'Did you take money out of the HSA in 2026?'
   - Taken out in 2026 - shown from Form 1099-SA, 'change' to correct
   - How much of that paid for medical costs?
   - (only if less than the amount taken out) Was the rest taken out after you turned 65 or became disabled?
   - (if No) Part taken out after turning 65 or becoming disabled, if any
   - Moved into another HSA within 60 days (optional)
   - _Result line: 'Taxed: $0'._
5. **Less common situations (closed; tick any that apply)** - shown when: step 1 = Yes
   - I moved money from an IRA into the HSA in 2026 -> amount
   - I also have an Archer MSA that got contributions -> amount
   - I still have extra contributions from earlier years in the HSA -> amount
   - I used the December rule (last-month rule) for 2025 -> Did you stop being covered in 2026? -> amount to add back
   - I moved IRA money into the HSA last year and stopped being covered within 12 months -> amount if not already here
   - _Pre-tick from last year's return data when the carryforward bridge has it._

## Label rewrites

| Current | Proposed | Why |
|---|---|---|
| HSA (E2E) / sidebar 'HSA (Form 8889)' | Health savings account (HSA) | Spell it out once; form number second and smaller. |
| Did anyone put money into your HSA for 2026, or did it pay anything out in 2026? * | Did you have a health savings account (HSA) with money going in or out in 2026? | 'Did it pay anything out' is odd; one plain question. |
| Your high-deductible health plan (HDHP) coverage in 2026 | Who did your health plan cover? - Only me / Me and my family | 'Self-only' is insurance wording. |
| Contributions for 2026 not made through an employer | Money you put in yourself (not through your paycheck) | Plain. |
| Employer contributions - only to correct the Form W-2 amount | Put in through your employer: $2,400 (W-2 box 12, code W) - change | Show the amount; the box appears only on 'change'. |
| Were you an eligible individual on the first day of every month of 2026? | Were you covered by this plan for all of 2026? | See finding; conditions in a note. |
| Were you eligible on December 1, 2026 (the last-month rule)? | Were you covered on December 1, 2026? | The rule name goes in help and in the consequence note. |
| Share of the family limit, if not half - optional | You and your spouse share one family limit. Your share, if not half | Says why it is asked. |
| Value of the HSAs on December 31, 2026 - needed only for an excess | HSA balance on December 31, 2026 | Shown only when contributions go over the limit. |
| Was any excess contribution paid back, with its earnings, by the due date of the 2026 return (with extensions)? | You put in more than your limit. Did you take the extra out (with what it earned) before your tax deadline? | Shown only when over the limit; says why. |
| Total paid out - only if a Form 1099-SA is missing or wrong | Taken out in 2026: $1,150 (Form 1099-SA) - change | Statement value shown, override on request. |
| Paid for medical costs | How much of that paid for medical costs? | Ties it to the amount above. |
| Was all the money not used for medical costs paid out after the account owner turned 65, became disabled or died? | Was the rest taken out after you turned 65 or became disabled? | Shorter; death case applies to inherited accounts - keep in help. |
| Income from the last-month rule | Amount to add back to income (extra you put in last year under the December rule) | Says what the number is. |

## Notes and help

| Current | Action | Proposed |
|---|---|---|
| Tell us about money put into or taken out of your health savings account (HSA) - the tax-free account that goes with a high-deductible health plan. We figure the deduction, the taxable part of any withdrawals and any extra tax, and fill in Form 8889 (Health Savings Accounts (HSAs)). | shorten | Tell us what went into and came out of your HSA in 2026. We work out your deduction and any tax. |
| The deduction figured here goes on Schedule 1 (Additional Income and Adjustments to Income) line 13 and replaces an HSA amount typed on Income adjustments. | cut | (remove once Income adjustments no longer asks for it) |
| Your <statement> is entered - answer Yes. | merge | Auto-answer and show: 'Open because you entered a Form 1099-SA.' |
| The limit is the larger of the December 1 coverage's full-year limit and this chart's total (Instructions for Form 8889, line 3, rule 4). | move to help | On screen: 'Your limit for 2026: $X.' |
| With the last-month rule, you must stay eligible through December 31, 2027, or the extra contribution becomes income plus a 10% tax. | keep | You can use the full-year limit, but you must stay covered through December 31, 2027. If not, the extra becomes income plus a 10% tax. |
| Money used for medical costs isn't taxed; the rest is income plus a 20% additional tax, with the exceptions above. | shorten | Result line: 'Taxed: $0' or 'Taxed: $300, plus $60 extra tax'. |
| Filled in from your Form 5498-SA box 5. Change it if that's wrong. | keep | From your Form 5498-SA, box 5 - change |

## Hide when not relevant

| What | Hide when | The app already knows from |
|---|---|---|
| The whole form (sidebar entry) | no W-2 box 12 code W, no Form 1099-SA, no Form 5498-SA, and no HSA scenario ticked | statements (utils/hsa-screen.ts already collects them); Select tax scenarios |
| Money taken out | no Form 1099-SA and 'took money out' not Yes | Form 1099-SA statements |
| Excess questions and December 31 balance | contributions do not exceed the limit and no earlier-year excess | amounts on this form + limit from reference data |
| Age 65 / disabled exception | all withdrawals paid for medical costs; pre-answered when age 65+ all year | this form; Identification date of birth |
| Share of the family limit | coverage is 'only me', or no spouse HSA form with family coverage | this form; hsa-spouse; filing status |
| Earlier-year questions, IRA transfer, Archer MSA | their tick under 'Less common' is not set | this form; prior-year return import |
| Month chart | covered all year with no change, or December rule used (already coded) | this form |

## Ask once

| Question | Also asked on | Should live on |
|---|---|---|
| HSA deduction amount | Income adjustments ('replaces an HSA amount typed on Income adjustments') | this form; Income adjustments shows it read-only |
| Archer MSA contributions | Archer MSA / LTC (Form 8853) | the Archer MSA form; read here |
| IRA-to-HSA transfer | IRA income ('HSA funding' question, earlier finding) | IRA income (it has the Form 1099-R); read here |
| Age 65 / disabled | Identification (date of birth); Schedule R / standard deduction screens for disability | Identification |
| Employer contributions, total withdrawals, year-end value | Form W-2 (box 12 code W), Form 1099-SA, Form 5498-SA | the statements |

## Fill in for the user

| Field | From | How shown |
|---|---|---|
| Put in through your employer | W-2 box 12 code W | read-only amount with source and 'change' |
| Taken out in 2026 | Form 1099-SA box 1 | read-only amount with source and 'change' |
| HSA balance on December 31 | Form 5498-SA box 5 (already done) | filled with 'from Form 5498-SA - change' |
| Extra $1,000 for age 55+ | Identification date of birth | inside the limit line |
| Earlier-year excess, last-month rule used last year | prior-year return / carryforward bridges | pre-ticked in 'Less common' with the amount |
| Gate | any HSA statement on file | 'Open because you entered ...' |

## Input speed

- Typical user: Employee with family or single plan all year, employer payroll contributions (W-2 code W) and one Form 1099-SA spent on medical bills (estimate of the typical case).
- Today: Gate Yes (told to answer it), coverage type, eligible all year Yes, coverage changed No, type medical costs, exception Yes/No; scrolls about 3 screens past 31 controls and reads 'Earlier years' to learn it does not apply; about 6 clicks, 1 typed value (estimate).
- After: Coverage type, covered all year Yes, type medical costs; 2 clicks, 1 typed value, about 1 screen (estimate).
- Biggest saving: Closing 'Earlier years', Archer MSA and IRA transfer behind 'Less common' and opening 'Money taken out' only when there was a withdrawal.

## Quick wins

- Auto-answer the gate when an HSA statement is on file.
- Reorder cards: plan, money in, money out, earlier years last.
- Reword 'eligible individual' and 'HDHP' labels; remove 'figure' from the intro.
- Show the age-65 question only when some withdrawal was not for medical costs.
- Sentence-case the month-chart heading.

## Bigger changes

- Add live result lines (limit, deduction, taxed withdrawals).
- Show statement amounts read-only with 'change' instead of permanent override boxes.
- Month helper ('changed in <month> from <A> to <B>') in front of the 12-select chart.
- Remove the duplicate HSA amount from Income adjustments.
- Group rare items in a closed 'Less common situations' tick list.

## Questions for the owner

- Can the HSA line on Income adjustments be removed (field deletion needs sign-off)?
- Should HSA move from Incomes to Deductions in the sidebar?
- May the app show the limit and deduction before Compute (needs the limit rules in the UI or a light server call)?

## Possible defects

- With statements on file and the gate blank the form tells the user to 'answer Yes' rather than answering - sections stay hidden until they do.
- 'Part paid out after turning 65, disability or death' shows whenever the exception answer is not Yes, including when it is still blank (showIf uses !== true) - from code.

## Suggestions for the standard

- Add a rule: a label must not carry its own gating in a suffix ('- optional', '- only if ...', '- needed only for ...'); hide the field or mark '(optional)' the one standard way.
- Add a pattern for month-by-month charts (start/end helper + copy-across).

## Tax wording to verify

- 'Covered by this plan' is narrower than 'eligible individual': the person must also have no other disqualifying cover, not be enrolled in Medicare and not be someone's dependent. The note or help must list these.
- The December (last-month) rule carries a testing period through the end of the next year; keep that warning visible when it is used.
- The 20% extra tax exceptions are age 65, disability and death (of the account owner); dropping 'died' from the label is only safe if inherited accounts are handled elsewhere.
- Employer contributions include amounts the employee put in through a cafeteria plan (W-2 code W); 'put in through your employer' must not make users re-enter payroll amounts as their own.
- The family limit split between spouses is by agreement; default is half each.

## Not checked

- Statement lists inside the cards (Form 1099-SA, W-2 code W, Form 5498-SA) were read from code; the capture had no HSA statements.
- Help texts in data/hsa-help.ts not read in full.
- Part-year path with the chart for a No answer (capture answered Yes everywhere).
- Keyboard order through the 12 selects not tested.

