# Income adjustments

- Tab: taxpayer | Section: Incomes | Form id: `income-adjustments-taxpayer`
- Component: `us-tax-ui/src/app/forms/form-income-adjustments.component.ts:250 (template 250-482; sections 114-218; help data/income-adjustments-help.ts)`
- Spouse copy: `income-adjustments-spouse` - Same component with 'your spouse' wording (screens/spouse/income-adjustments-spouse.default.png looked at: same layout). The same component also serves the dependent tab with only the IRA question.
- Purpose: Things that lower your income before tax is worked out - IRA savings, student loan interest, a teacher's classroom costs and a few others - which you can take even without itemizing.
- Who needs it: Anyone who put money in a traditional IRA, paid student loan interest, is a teacher, or pays alimony under an old divorce. Common (IRA and student loan); the other eight blocks are occasional to very rare.
- Proposed name: **IRA, student loan and other deductions** - IRA savings, student loan interest, teachers' classroom costs and a few less common ones (Schedule 1).
- Placement: move to Deductions - every item is a deduction; rename; take HSA and Archer MSA off it.

## Scores (1 poor - 5 good)

| Area | Score | Why |
|---|---|---|
| layout | 3 | Calm cards and good first window; but eleven near-empty cards with 48 px gaps make 4.5 screens for what is usually two numbers; one Yes/No is glued to the next row. |
| language | 3 | Section titles are plain; several labels only work with their title ('Penalty not on an entered statement'), ask for a tax result ('Traditional IRA contributions to deduct') or are 20+ words. |
| sections | 2 | Six cards hold a single amount with a Clear button (against S10); IRA is split into two cards that overlap. |
| flow | 2 | Schedule 1 line order puts reservists and military moves before IRA and student loans. |
| speed | 3 | Typing is light (one or two amounts) and follow-ups are conditional, but the user must scan eleven cards to find theirs. |
| relevance | 2 | Military moving, reservist expenses, Archer MSA and IRA excess are open to all; HSA and Archer MSA are owned by other screens; filing-status and W-2 facts are used well. |
| consistency | 3 | Shared look and bar; standard departures as elsewhere; a miles box formatted as money. |

## Today

A 46-word gate lists seven kinds of adjustment in one sentence. Yes opens eleven cards at once in Schedule 1 line order - Educator expenses, Reservists/performing artists/fee-basis officials, HSA, Moving expenses (Armed Forces), Early withdrawal penalty, Alimony paid, IRA deduction, IRA contributions over the limit, Student loan interest, Archer MSA, Less common adjustments - each with its own Clear button, six of them holding a single amount. The all-open state is 3,630 px (4.5 screens). Follow-ups appear only after an amount is typed, which is good.

| Section | Opens when | Questions | Remark |
|---|---|---|---|
| Income adjustments | always | 1 | Gate plus a note that sends self-employed people to three other screens. |
| Educator expenses | gate = Yes | 2 | Second label is 3 lines long; eligibility question appears after an amount. |
| Reservists, performing artists and fee-basis officials | gate = Yes | 1 | Rare; opens 8 amounts, vehicle cards and a split-by-activity block once a type is chosen. |
| Health savings account (HSA) | gate = Yes | 1 | Duplicate of the HSA screen; the note says so. |
| Moving expenses (Armed Forces or intelligence community) | gate = Yes | 5 | Shown to everyone; only service members can use it. |
| Early withdrawal penalty | gate = Yes | 1 | 'Penalty not on an entered statement' - makes sense only with the title. |
| Alimony paid | gate = Yes | 1 | SSN, agreement date and a rule question appear after an amount. |
| IRA deduction | gate = Yes | 1 | 'Traditional IRA contributions to deduct' - asks for the result, not the fact. |
| IRA contributions over the limit | gate = Yes | 6 | Asks the IRA contributions again; open for everyone. |
| Student loan interest | gate = Yes; hidden with a sentence when married filing separately | 1 |  |
| Archer MSA | gate = Yes | 1 | Duplicate of the Archer MSA screen. |
| Less common adjustments | its own Yes/No | 11 | The right idea; the Yes/No touches the first row of amounts (0 px gap). |

Counts: sections 12, questions default 1, questions all open 33, help icons 33, notes 7, words all open 650, height default px 856, height expanded px 3630, first question y px 383

## Findings

- **[Medium / layout / effort M]** The white page card is 1,057 px wide and the form inside it 993 px, with no maximum width; a Yes/No question's help icon sits at the far right edge, up to 940 px away from the question it explains.
  - Evidence: data/metrics (card.w 1057, formView.w 993, maxWidth none); tiles/forms/incomes_1/income-adjustments-taxpayer.expanded.t1-t3.png
  - Recommendation: Put the content in one reading column of about 800 px and place the help icon directly after the label text. (S2, S14)
- **[Medium / consistency / effort M]** Text and amount boxes are pale grey fills with no border (298 px wide whatever goes in them), while dropdowns and the date button have a 1 px border and white fill - two kits on one screen. Yes/No is a pair of small radio buttons.
  - Evidence: data/metrics (control borderWidth 0px); tiles/forms/incomes_1/income-adjustments-taxpayer.expanded.t1-t3.png
  - Recommendation: Use one box style (1 px border, white, 40 px) for text, amount, select and date; size money boxes to about 160 px; make Yes/No the two-button choice. (S15, S16, S17)
- **[Medium / layout / effort M]** Reset and Save sit at the very end of the page (not sticky); on the long state the user must scroll to the bottom to save, and nothing shows where they are. 'Reset' (wipes the whole screen) is the same size as Save and sits where 'Back' would be expected.
  - Evidence: tiles/forms/incomes_1/income-adjustments-taxpayer.expanded.t1-t3.png; form-actions bar
  - Recommendation: Sticky footer with Back / Save / Save and continue; move 'Reset this screen' into a quiet overflow action with its confirmation. (S4, S24)
- **[High / sections / effort M]** After Yes, eleven cards open; six hold one amount each with a 'Clear' pill (HSA, Early withdrawal penalty, Alimony paid, IRA deduction, Student loan interest, Archer MSA).
  - Evidence: tiles/forms/incomes_1/income-adjustments-taxpayer.expanded.t1-t3.png; data/metrics (sections 12, questions 33)
  - Recommendation: Replace the Yes/No gate with a short tick list ('Which of these apply to you?'); open only the ticked blocks, as plain sub-groups in one card. (S5, S6, S10)
- **[High / flow / effort S]** Order is Educator, Reservists/performing artists, HSA, Military moving, Penalty, Alimony, IRA, IRA excess, Student loan, Archer MSA. The two most common items (IRA, student loan interest) are 7th and 9th, about 2,000 px down.
  - Evidence: tiles/forms/incomes_1/income-adjustments-taxpayer.expanded.t2.png
  - Recommendation: Common first: IRA, student loan interest, educator, HSA; the rest under 'Less common'. (S11)
- **[High / relevance / effort M]** 'IRA contributions over the limit' asks 'Put into traditional IRAs for 2026' and 'Put into Roth IRAs for 2026', while the card above asks 'Traditional IRA contributions to deduct'. The same money is typed twice and the user is asked to know the deductible part.
  - Evidence: tiles/forms/incomes_1/income-adjustments-taxpayer.expanded.t2.png (y 684-1110); us-tax-ui/src/app/forms/form-income-adjustments.component.ts:176-199
  - Recommendation: One IRA block: 'How much did you put into a traditional IRA / a Roth IRA for 2026?' and the workplace-plan question; the app works out the deductible part and any excess, and shows it. Excess-from-earlier-years fields behind a less-common link. (S8, S26, S13)
- **[Medium / relevance / effort S]** 'Moving expenses (Armed Forces or intelligence community)' shows five amounts to every user; 'Reservists, performing artists and fee-basis officials' shows to every user.
  - Evidence: tiles/forms/incomes_1/income-adjustments-taxpayer.expanded.t1.png (y 818-1046, 1356)
  - Recommendation: Move both under less common; open military moving automatically only when a military fact exists (combat pay or a military W-2). (S7)
- **[High / relevance / effort S]** HSA and Archer MSA amounts can be typed here and on their own screens; the notes explain which wins: 'When HSA is filled in, its Form 8889 (Health Savings Accounts (HSAs)) figure is used instead of this amount.'
  - Evidence: tiles/forms/incomes_1/income-adjustments-taxpayer.expanded.t1.png (y 1160-1255), t3.png (y 72)
  - Recommendation: Remove both boxes here; show a read-only line with a link ('HSA deduction: $X from HSA - change'). (S8)
- **[Medium / language / effort M]** Gate: 'Did you have any of these in 2026: IRA contributions, student loan interest, educator expenses, HSA contributions outside payroll, alimony paid, an early withdrawal penalty, or another adjustment? *' - 31 words, ends in 'another adjustment', which no one can judge.
  - Evidence: tiles/forms/incomes_1/income-adjustments-taxpayer.default.t1.png
  - Recommendation: Tick list with one line each and 'None of these'. (S5, S14)
- **[Medium / language / effort M]** 'Penalty not on an entered statement', 'Interest not on an entered Form 1098-E (Student Loan Interest Statement)', 'Amounts that reduce these expenses - optional', 'Total saved earlier - enter the lines above instead and clear this' - labels that depend on the card title or on knowing what the app already holds.
  - Evidence: us-tax-ui/src/app/forms/form-income-adjustments.component.ts:117, 166, 201, 148
  - Recommendation: Show what the statements already give as read-only lines, then ask 'Anything else not on a form?'. (S9, S14)
- **[Medium / defect / effort S]** 'Miles driven after June 30, 2026' is a money box (placeholder '0.00', two decimals) while 'Miles driven ... before July 1, 2026' beside it is a whole-number box ('0').
  - Evidence: tiles/forms/incomes_1/income-adjustments-taxpayer.expanded.t2.png (y 151 vs 71); us-tax-ui/src/app/forms/form-income-adjustments.component.ts:451 (format keyed on key.endsWith('Miles'); the key is movingVehicleMilesAfterJune30)
  - Recommendation: Format both as whole miles. (S15)
- **[Low / layout / effort S]** In 'Less common adjustments' the Yes/No row sits directly on top of the first amount row (radio at y 343, next label at y 362); elsewhere the gap is about 30 px.
  - Evidence: tiles/forms/incomes_1/income-adjustments-taxpayer.expanded.t3.png
  - Recommendation: Standard 20-24 px gap after a Yes/No. (S19)
- **[Medium / language / effort S]** Notes carry rules and amounts in running text: 'Since 2018 other employees can't deduct unreimbursed job expenses. Meals are deducted at 50% (80% under the Department of Transportation hours-of-service limits); we apply the limit.'; 'Only $350 of your expenses can be deducted on Schedule 1 (each spouse's limit is $350, even on a joint return); if the return itemizes deductions, the rest goes on Schedule A line 17k.'
  - Evidence: us-tax-ui/src/app/forms/form-income-adjustments.component.ts:319, 354-356
  - Recommendation: Two-line notes that only say what happens to the number typed ('We count $350; the rest is used if you itemize'). (S21)
- **[Low / prefill / effort S]** Good: the workplace-plan answer is filled from Form W-2 box 13 ('We answered Yes because ... has box 13 "Retirement plan" checked. Change it if that's wrong.'), statements are listed per block, student loan interest is hidden for married filing separately with a sentence.
  - Evidence: us-tax-ui/src/app/forms/form-income-adjustments.component.ts:342, 361-362 (from code, not seen)
  - Recommendation: Keep; extend the pattern to the early-withdrawal penalty (Form 1099-INT box 2) and Form 1098-E. (S5, S9)
- **[Medium / other / effort S]** The screen is called 'Income adjustments' and lives under Incomes, but everything on it is a deduction; the gate note sends self-employed users to three more screens.
  - Evidence: tiles/forms/incomes_1/income-adjustments-taxpayer.default.t1.png
  - Recommendation: Rename and move to Deductions ('Deductions you can take without itemizing'). (S1, S20)
- **[Low / accessibility / effort S]** Help icons: click handler only (code reading); alimony SSN has a show/hide button (good).
  - Evidence: us-tax-ui/src/app/forms/form-income-adjustments.component.ts:444-448
  - Recommendation: Real buttons for help. (S25)

## Proposed form

1. **What applies to you** - shown when: Always
   - Which of these apply to you for 2026? Put money into an IRA / Paid student loan interest / Teacher or school staff who bought classroom supplies / Paid alimony under an agreement from before 2019 / None of these
   - _Items the app already knows are shown as facts above the list: 'Student loan interest $1,240 from your Form 1098-E', 'Early withdrawal penalty $35 from your Form 1099-INT', 'HSA deduction $2,000 from HSA - change'._
2. **IRA** - shown when: IRA ticked
   - How much did you put into a traditional IRA for 2026?
   - How much did you put into a Roth IRA for 2026?
   - Are you covered by a retirement plan at work? (prefilled from Form W-2 box 13)
   - Result line: 'You can deduct $X' or 'You put in $Y more than the limit'
   - If over the limit: Did you take the extra back out before your filing deadline? amounts taken out; earnings
   - _'Excess from earlier years' behind a link._
3. **Student loan interest** - shown when: Ticked; never when married filing separately
   - Interest on your Forms 1098-E (read-only)
   - Student loan interest you paid that is not on a form
   - _Result: 'We count $X (limit $2,500)'._
4. **Teachers and school staff** - shown when: Ticked
   - Classroom supplies and courses you paid for in 2026
   - Did you work at least 900 hours in a school year as a teacher, counselor, principal or aide (pre-school to grade 12)?
   - Other school-related costs (optional - used only if you itemize)
5. **Alimony you paid** - shown when: Ticked
   - Alimony you paid in 2026
   - Recipient's Social Security number
   - Date of the original divorce or separation agreement
   - Was the agreement changed after 2018 to say alimony is no longer deductible?
   - _If the date is after 2018 say at once that nothing is deducted._
6. **Other / less common situations** - shown when: Closed
   - Military move under orders (5 amounts, 3 Yes/No)
   - Reservist, performing artist or fee-paid government official job costs
   - Bank penalty not on a statement
   - Jury pay handed to your employer
   - Attorney fees for a discrimination claim or IRS whistleblower award
   - Other rare items (reforestation, Trade Act repayment, chaplain 403(b), 501(c)(18)(D) plan, estate or trust excess deductions, Olympic prize money, rented personal property)
   - _Each a one-line Yes/No that opens its fields._

## Label rewrites

| Current | Proposed | Why |
|---|---|---|
| Did you have any of these in 2026: IRA contributions, student loan interest, educator expenses, HSA contributions outside payroll, alimony paid, an early withdrawal penalty, or another adjustment? * | Which of these apply to you for 2026? (tick list) Put money into an IRA / Paid student loan interest / Teacher or school staff who bought classroom supplies / Paid alimony under a divorce or separation agreement from before 2019 / None of these | A list is answerable; a 31-word sentence is not. |
| Traditional IRA contributions to deduct | How much did you put into a traditional IRA for 2026? | Ask the fact; the app works out the deduction. |
| Put into traditional IRAs for 2026 | (merged with the question above) | Same fact asked twice. |
| Penalty not on an entered statement | Penalty a bank charged you for taking savings out early (only if it is not on a Form 1099-INT you entered) | Stands on its own. |
| Interest not on an entered Form 1098-E (Student Loan Interest Statement) | Student loan interest you paid that is not on a Form 1098-E you entered | Plain order. |
| Your other educator expenses that count only if the return itemizes deductions (for example a coach's equipment) - optional | Other school-related costs beyond classroom supplies (optional - used only if you itemize) | Shorter. |
| Are you an early childhood or kindergarten through grade 12 teacher, instructor, counselor, principal or aide who worked at least 900 hours in a school year? | Did you work at least 900 hours in a school year as a teacher, counselor, principal or aide (pre-school to grade 12)? | Test first. |
| Was the agreement changed after 2018 in a way that expressly says the new tax rules apply? | Was the agreement changed after 2018 to say alimony is no longer deductible? | Says the effect. |
| Was any excess taken back out, with its earnings, by the due date of the 2026 return (October 15, 2027 with an extension)? | Did you take the extra amount back out, with what it earned, before your filing deadline? | Shorter; date in help. |
| Total saved earlier - enter the lines above instead and clear this | (remove - migrate the old total) | Program housekeeping shown to the user. |
| Contributions to a 501(c)(18)(D) pension plan | Contributions to a pension plan funded only by employees (section 501(c)(18)(D)) | Describes it. |
| Expenses of renting personal property | Costs of renting out personal property (such as equipment) when it is not a business | Clearer. |

## Notes and help

| Current | Action | Proposed |
|---|---|---|
| Tell us about amounts that lower your income before the tax is figured - IRA contributions, student loan interest, educator expenses, alimony paid under an older agreement and a few others. They go on Schedule 1 (Additional Income and Adjustments to Income) Part II and are allowed whether or not the return itemizes deductions. | shorten | Deductions you can take even if you don't itemize: IRA savings, student loan interest, teachers' classroom costs and a few others. |
| Half of self-employment tax, self-employed retirement plans and self-employed health insurance are figured from Business income, Farm income and Self-employed health insurance and retirement plans. | shorten | Self-employed? Those deductions are handled on your business screens. |
| When HSA is filled in, its Form 8889 (Health Savings Accounts (HSAs)) figure is used instead of this amount. Payroll contributions (Form W-2 box 12 code W) are already left out of wages - don't enter them. | cut | (replace the box with a read-only line and link to HSA) |
| Since 2018 other employees can't deduct unreimbursed job expenses. Meals are deducted at 50% (80% under the Department of Transportation hours-of-service limits); we apply the limit. | move to help | Only reservists, performing artists and fee-paid government officials can deduct job costs here. |
| Only $350 of your expenses can be deducted on Schedule 1 (each spouse's limit is $350, even on a joint return); if the return itemizes deductions, the rest goes on Schedule A line 17k. | shorten | We count $350 here. Anything above that is used only if you itemize. |

## Hide when not relevant

| What | Hide when | The app already knows from |
|---|---|---|
| HSA box | Always (owned by HSA screen) | hsa-taxpayer form |
| Archer MSA box | Always (owned by Archer MSA / LTC screen) | msa-ltc-taxpayer form |
| Student loan interest | Married filing separately (already applied) or can be claimed as a dependent | Filing status; identification |
| Foreign housing deduction box | Foreign income form filled in | foreign-earned-income form (note already says it is figured there) |
| Early withdrawal penalty box | Unless the user opens it; statements supply it | Form 1099-INT box 2 / 1099-OID box 3 |
| Military moving block | No military fact | Combat pay form / military W-2 / scenario |
| IRA 'over the limit' follow-ups | Contributions at or under the limit for the person's age | Date of birth (Identification) + contribution typed |

## Ask once

| Question | Also asked on | Should live on |
|---|---|---|
| HSA contributions for 2026 not made through an employer | HSA (Form 8889) | HSA |
| Archer MSA contributions for 2026 | Archer MSA / LTC (Form 8853) | Archer MSA / LTC |
| Traditional IRA contributions | This form twice ('to deduct' and 'Put into traditional IRAs'); IRA income (basis / Form 8606 - not checked) | One IRA contribution question here |
| Foreign housing deduction | Foreign income | Foreign income |
| Jury duty pay | Other incomes ('Jury duty pay (line 8h)') | Ask the pay on Other incomes and add 'Did you hand it to your employer?' there |
| Alimony agreement date / changed after 2018 | Other incomes (alimony received - a different person, same two questions) | Keep both, same wording on both |

## Fill in for the user

| Field | From | How shown |
|---|---|---|
| Covered by a retirement plan at work | Form W-2 box 13 (already done) | Stated as a fact with 'change' |
| Student loan interest | Form 1098-E | Read-only line |
| Early withdrawal penalty | Form 1099-INT box 2, 1099-OID box 3 | Read-only line |
| IRA contributions | Form 5498 when entered | Suggested amount |
| Earlier-year IRA excess | Last year's Form 5329 when computed here | Filled, marked 'from your 2025 return' |

## Input speed

- Typical user: An employee who put $3,000 in a traditional IRA and paid student loan interest shown on a Form 1098-E (estimate).
- Today: 1 gate click, scroll about 2,000 px past six cards to 'IRA deduction', type 1 amount, answer 1 Yes/No (often prefilled), maybe type the same amount again under 'over the limit'; 4.5 screens in view.
- After: 2 ticks, 1 amount, 1 confirmation; one screen (estimate).
- Biggest saving: Opening only the ticked blocks and never typing an IRA amount twice.

## Quick wins

- Reorder cards: IRA, student loan, educator first.
- Fix the miles box format.
- Fix the 0 px gap under the 'Less common adjustments' Yes/No.
- Remove the HSA and Archer MSA boxes in favour of read-only lines.
- Move military moving and reservist blocks under less common.

## Bigger changes

- Tick-list opener instead of one Yes/No.
- Single IRA block with a result line.
- Rename and move to Deductions.
- Statement amounts as read-only lines.

## Questions for the owner

- May the HSA and Archer MSA boxes be removed here (their own screens own the numbers)?
- Should the IRA deduction be worked out from the contribution, so the user never types 'contributions to deduct'?
- Move the screen to Deductions?

## Possible defects

- 'Miles driven after June 30, 2026' renders as a money amount (0.00) - form-income-adjustments.component.ts:451.
- 'Less common adjustments' Yes/No has no gap before the first amount row (t3.png y 343-362).
- Limits in note text are typed in the template ('$350', '$8,750 family coverage, plus $1,000', '$2,500') rather than taken from reference data (lines 354-356) - a maintenance risk, not verified against the 2026 figures.

## Suggestions for the standard

- Add the tick-list opener as the allowed alternative to S5 for bundle forms ('Which of these apply?' with 'None of these').
- Add a rule: never ask for a tax result ('amount to deduct') when the app can work it out from a fact.

## Tax wording to verify

- The IRA deduction depends on age, compensation, workplace coverage and income; if the app works it out, the result line must say it is an estimate until Compute.
- A nondeductible traditional IRA contribution is a choice (Form 8606); a single 'how much did you put in' question needs a way to deduct less than allowed.
- 'Changed after 2018 to say alimony is no longer deductible' paraphrases 'expressly provides that the TCJA rules apply'; check wording against the Schedule 1 line 19 instructions.
- Educator limit ($350) and HSA / student-loan limits on screen were not verified for 2026.

## Not checked

- Follow-up states after amounts are typed (alimony SSN/date, IRA coverage, educator eligibility, moving Yes/No, vehicle cards, split by activity) - from code, not seen: the capture had no amounts.
- Statement rows per block - from code, not seen.
- Dependent variant (income-adjustments-dependent) belongs to another batch.
- yamls/10-income-adjustments-taxpayer.yaml not compared field by field.

