# Retirement savings credit (Form 8880)

- Tab: taxpayer | Section: Deductions | Form id: `savings-credit-taxpayer`
- Component: `us-tax-ui/src/app/forms/form-savings-credit.component.ts:47`
- Spouse copy: `savings-credit-spouse` - Same component with 'your spouse' wording and spouse-prefixed fields; the two 'Did you and your spouse file a joint return for <year>?' questions appear only on the Family Head copy of a joint return. On the spouse copy the list heading still reads 'Counted for you:'. With no date of birth on file the first line reads 'No date of birth is entered for your spouse - add it on Identification.' and all six inputs stay open.
- Purpose: If your income is modest and you put money into a retirement account (or an ABLE account), you can get a credit worth 10% to 50% of what you put in.
- Who needs it: Occasional: adults with adjusted gross income up to about $40,250 single / $60,375 head of household / $80,500 joint (figures from the form's help) who contributed to an IRA, a workplace plan or an ABLE account, are not full-time students and are not someone's dependent. For anyone above the income limit the form is irrelevant - and the app knows the income.
- Proposed name: **Retirement savings credit** - A credit of 10% to 50% of what you put into retirement savings, for modest incomes.
- Placement: stay in Deductions (credits); show only when income is under the limit, or under 'credits we checked for you' with the verdict. Consider showing its result next to Income adjustments' IRA entry.

## Scores (1 poor - 5 good)

| Area | Score | Why |
|---|---|---|
| layout | 3 | Compact (1,061 px), first control inside the first window, clear statement list; but full-width cards, pale grey fact lines, borderless boxes and a 48 px gap between three small cards. |
| language | 3 | Mostly plain ('Counted for you', 'Were you a full-time student during part of 5 or more months of 2026?'); weaker spots: 'Distributions', 'Other plan contributions not on a Form W-2', 'In 2027, before the return is filed', 'box 12 code G'. |
| sections | 3 | Three sensible groups in the right hierarchy; titles 'Who can take the credit' and 'Distributions' do not say what the user must do. |
| flow | 3 | Eligibility, then contributions, then withdrawals is the right order; but the income test - the rule that excludes most people - is missing from the top. |
| speed | 4 | Most users type nothing: contributions come from W-2 and IRA entries. The remaining cost is reading three sections to learn that. |
| relevance | 2 | No gate and no income check: every filer sees six inputs; when the app itself says the credit cannot be taken, the inputs stay. |
| consistency | 3 | Shared look; shares the read-only 'fact line with link' pattern with Earned income credit and Elderly credit; no opening question where siblings have one; 'Counted for you' on the spouse copy. |

## Today

The page has no opening question. It shows three boxed sections at once (1,061 px): 'Who can take the credit' (two pale read-only lines - age from Identification, dependent status from Standard or itemized deductions - and one yes/no about being a full-time student, first control at y=405), 'Contributions for 2026' (a 'Counted for you:' list of W-2 retirement amounts and the IRA figure with links, then two amount boxes) and 'Distributions' (statement rows when present, then three amount boxes for 2024, 2025 and early 2027; on a joint return two more yes/no). When the person cannot take the credit, an amber line says so ('You can't take the credit, so your contributions don't count.') but all five amount boxes remain open. Income is never checked on the page.

| Section | Opens when | Questions | Remark |
|---|---|---|---|
| Who can take the credit | always | 1 | Good reuse of known facts as read-only lines with links; the one question left is the student test. Lines are pale grey. |
| Contributions for 2026 | always | 2 | 'Counted for you:' list (W-2 box 12 lines, IRA from Income adjustments, Form 5498-QA) - the best statement reuse in the batch. One extra yes/no per W-2 with box 12 code G. |
| Distributions | always | 5 | Three amounts for other years; statement rows may ask 'Is this military retirement pay?' / 'Did you inherit this IRA from your spouse?'; two joint-filing yes/no on a joint return. |

Counts: sections 3, questions default 6, questions all open 8, help icons 9, notes 5, words all open 150, height default px 1061, height expanded px 1086, first question y px 405

## Findings

- **[High / relevance / effort M]** The credit depends on income, and the app has the income, but the screen never says whether the person is under the limit. A filer with $150,000 of wages sees the same three sections and six inputs as someone who qualifies.
  - Evidence: savings-credit-taxpayer.default.png; component has no income check (limits appear only in help: data/savings-credit-help.ts:45); findings/deductions.md DE-8, DE-9
  - Recommendation: Start with a verdict from the return: 'Your income is over the limit for this credit ($40,250 for a single filer) - nothing to do here' and hide every input; or 'Your income is under the limit - here is what counts'. Hide the sidebar item in the first case. (S5, S7, S13)
- **[High / reveal / effort S]** When the person cannot take the credit the page says so in amber - 'You can't take the credit, so your contributions don't count.' - and then keeps 'Contributions for 2026' and 'Distributions' fully open with five amount boxes.
  - Evidence: savings-credit-taxpayer.expanded.png (student = Yes; boxes still shown below the amber line); component :72 (cantTake) with no *ngIf on the later sections
  - Recommendation: On any knock-out (under 18, a dependent, full-time student, income over the limit) replace the rest of the page with the reason and a link to change the fact. (S6, S7)
- **[High / other / effort M]** No result. The page lists what is counted ('IRA contributions on Income adjustments: $0.00') but not the total counted, the rate (10%, 20% or 50%) or the credit. With $0 counted and nothing to add, the user cannot tell that the answer is simply 'no credit'.
  - Evidence: savings-credit-taxpayer.default.png (y~655-690); template :80-119
  - Recommendation: Add 'Contributions counted: $X (up to $2,000 each). Credit rate at your income: 20%. Estimated credit: $Y.' When nothing is counted: 'You have no retirement contributions on file. Add any that are missing below.' (S13)
- **[Medium / language / effort S]** 'Distributions' / 'Your own distributions only.' / 'Distributions in 2024' / 'Distributions in 2025' / 'In 2027, before the return is filed' - the user is not told that these are withdrawals from retirement accounts, why earlier years matter (they reduce the credit), or that 2026 withdrawals are already taken from Forms 1099-R.
  - Evidence: savings-credit-taxpayer.default.png (y~887-1000); component :122-147
  - Recommendation: Title 'Money you took out of retirement accounts' with one line 'Withdrawals since 2024 reduce this credit. 2026 withdrawals on your Forms 1099-R are already counted.' Ask 'Did you take money out of a retirement account in 2024, 2025 or early 2027?' before showing the three boxes. (S14, S20, S6)
- **[Medium / prefill / effort M]** 'Distributions in 2024' and 'Distributions in 2025' are typed although returns for those years done here, or the uploaded 2025 return, show retirement distributions; 'Did you and your spouse file a joint return for 2024?' and '... for 2025?' are also asked from zero.
  - Evidence: component :143-151
  - Recommendation: Fill from prior-year returns when present and show the source; ask the joint-filing questions only when a prior-year amount is entered and that year's status is unknown. (S8, S9, S26)
- **[Medium / language / effort S]** 'Other plan contributions not on a Form W-2' is vague, and 'ABLE account contributions (to your own account)' assumes the user knows what an ABLE account is; W-2 rows are described as 'box 12 code G' with the follow-up 'Is this 457(b) plan from a state or local government?'.
  - Evidence: component :85-89, :117-118; findings/deductions.md item 33
  - Recommendation: Put both boxes behind 'Did you put money into any other retirement or ABLE account that is not listed above?'; name examples (a 401(k) from self-employment, voluntary after-tax contributions to a workplace plan). (S6, S14, S20)
- **[Medium / accessibility / effort S]** The two fact lines that decide eligibility are the palest text on the page: 'Born 1990-01-01: you meet the age test (from Identification ->)' and 'Not claimed as a dependent (from Standard or itemized deductions ->)', as are 'Counted for you:' and 'Your own distributions only.' The date of birth shows as 1990-01-01.
  - Evidence: savings-credit-taxpayer.expanded.png (y~385-415, y~655, y~920); section-instructions colour (visual_deductions.md)
  - Recommendation: Body-text colour for facts; a check mark and plain sentence ('You are 18 or older', 'Nobody claims you as a dependent') with a small 'change' link; dates as MM/DD/YYYY or not shown at all. (S22, S15, S8)
- **[Low / layout / effort S]** Three small cards are separated by 48 px and each has a Clear pill; the amount boxes are 298 px borderless fills with '0.00' placeholders; the first card's Clear clears one radio.
  - Evidence: metrics savings-credit-taxpayer.default.json: sectionGaps [47.9, 48], controlWidths 298 x5
  - Recommendation: Standard column, 32 px between sections, 160 px bordered money boxes with $, no Clear on a one-question section. (S2, S10, S15, S16, S19)
- **[Medium / defect / effort S]** The last box is labelled 'In 2027, before the return is filed'. Form 8880 counts distributions up to the due date of the return including extensions, not the day it is filed; and the box cannot be known to be final when the user fills the form before filing.
  - Evidence: component :146 (field Distributions2026ThroughDueDate)
  - Recommendation: Label 'Withdrawals in 2027 so far (count any you expect before your filing deadline)'. Confirm wording against the 2026 Form 8880, line 4. (S14)
- **[Low / defect / effort S]** There is no place to enter a 2026 withdrawal that is not on a statement, while 2024, 2025 and 2027 have boxes; a user without the Form 1099-R on file has no visible route except adding the statement.
  - Evidence: component :129-147 (2026 rows come only from statements)
  - Recommendation: Under the 2026 statement rows add 'Missing a 2026 withdrawal? Add its Form 1099-R' as a link. (S9, S23)
- **[Low / language / effort S]** Spouse copy says 'Counted for you:' above the spouse's own amounts; the amber line uses 'themselves' ('Enter how much of it your spouse contributed themselves').
  - Evidence: metrics savings-credit-spouse.default.json notes; component :80, :457
  - Recommendation: 'Already counted for your spouse:'; reword to avoid the pronoun. (S20)
- **[Low / consistency / effort M]** This is the only credit form in the batch with no opening question, yet it is also the one where a stated verdict would work best; Reset / Save are static below the last card.
  - Evidence: sibling forms open with one yes/no (clean vehicle, mortgage interest, general business)
  - Recommendation: Open with the verdict line (not a question) and use the standard sticky footer. (S4, S5)

## Proposed form

1. **Do you qualify? (verdict, built from known facts)** - shown when: Always
   - Read-only checks: 'Your income is under the limit for this credit' / 'You are 18 or older' / 'Nobody claims you as a dependent' - each with 'change'
   - Were you a full-time student in any part of 5 or more months of 2026? (only if the three checks pass)
   - _Any failed check ends the page with the reason. Income check uses the computed return; before the first compute say 'We will check your income when the return is worked out'._
2. **What you put in for 2026** - shown when: Step 1 passes
   - Read-only list: each W-2 retirement amount, IRA contributions, with links
   - (per W-2 with a 457(b) amount) Is your employer a state or local government?
   - Did you put money into any other retirement or ABLE account not listed above? - if Yes: ABLE account amount (your own account); other plan contributions
   - Running line: 'Contributions counted: $X of a possible $2,000'
   - _Most users type nothing here._
3. **Money you took out** - shown when: Step 1 passes and step 2 counts more than $0
   - Read-only: 2026 withdrawals from your Forms 1099-R, with the two per-row questions when needed (military retirement pay? inherited from your spouse?)
   - Did you take money out of a retirement account in 2024, 2025 or early 2027? - if Yes: amount for each year (pre-filled from earlier returns when known)
   - (joint return, only when an earlier-year amount is entered) Did you file jointly with your spouse for that year?
   - _Hidden when nothing is counted in step 2 - withdrawals only reduce contributions._
4. **Result** - shown when: Steps 1-3 complete
   - 'Counted: $X. Rate at your income: 20%. Estimated credit: $Y.'
   - _S13. On a joint return show both spouses' counted amounts side by side._

## Label rewrites

| Current | Proposed | Why |
|---|---|---|
| Who can take the credit | Do you qualify? | Says what the section answers. |
| Born 1990-01-01: you meet the age test (from Identification) | You are 18 or older. (from your date of birth - change) | Plain fact, no raw date. |
| Not claimed as a dependent (from Standard or itemized deductions) | Nobody claims you as a dependent. (change) | Plain. |
| Were you a full-time student during part of 5 or more months of 2026? | Were you a full-time student in any part of 5 or more months of 2026? | Close to the IRS wording, slightly easier to parse. |
| You can't take the credit, so your contributions don't count. | You cannot take this credit because you were a full-time student in 2026. Nothing more is needed here. | Gives the reason and ends the task. |
| Counted for you: | Already counted from your statements and other screens: | Says where the figures come from. |
| IRA contributions on Income adjustments: $0.00 | IRA contributions for 2026: $0 (from Income adjustments - add or change) | Reads as a fact with an action. |
| ABLE account contributions (to your own account) | Money you put into your own ABLE account (a savings account for a person with a disability) | Explains ABLE. |
| Other plan contributions not on a Form W-2 | Other retirement plan contributions not listed above (for example a 401(k) from self-employment) | Concrete. |
| Distributions | Money you took out of retirement accounts | Plain. |
| Distributions in 2024 / Distributions in 2025 | Taken out in 2024 / Taken out in 2025 | Plain; pre-fill when known. |
| In 2027, before the return is filed | Taken out in 2027 so far (include any you expect before your filing deadline) | Matches the due-date rule. |
| Is this 457(b) plan from a state or local government? | Is your employer a state or local government (school district, city, county, state agency)? | The user knows their employer, not the plan type. |
| Is this military retirement pay (not the Thrift Savings Plan)? | Is this payment military retirement pay? (Thrift Savings Plan withdrawals: answer No) | Clearer exception. |

## Notes and help

| Current | Action | Proposed |
|---|---|---|
| Money you put into a retirement plan or an ABLE account for 2026 can earn a credit of 10%, 20% or 50% of up to $2,000 (Form 8880) when the adjusted gross income is low enough. What is on your statements and other screens is counted for you. | shorten | A credit of 10% to 50% of up to $2,000 you put into retirement savings - for incomes up to $40,250 (single), $60,375 (head of household) or $80,500 (joint). |
| Your own distributions only - your spouse's are added for you. | keep | Enter only your own withdrawals; your spouse's are entered on your spouse's screen. |
| A Form 5498-QA shows $X of ABLE contributions. Enter how much of it you contributed yourself. | keep | Your Form 5498-QA shows $X paid into the ABLE account by everyone. How much of that did you pay in yourself? |
| No date of birth is entered for your spouse - add it on Identification. | keep | We need your spouse's date of birth to check this credit. [Add it] |
| <W-2>: box 12 code G $X - not a government plan, not counted | shorten | <Employer>: $X in a 457(b) plan - not counted because the employer is not a government |

## Hide when not relevant

| What | Hide when | The app already knows from |
|---|---|---|
| Whole form (sidebar item) or all inputs | Adjusted gross income on the computed return is over the limit for the filing status ($40,250 / $60,375 / $80,500 per the form's help) | computed return line 11 (TaxReturnService) + filing-status; limits should come from ReferenceDataService |
| All inputs | Person is under 18 at year end, or is claimed as a dependent, or answers Yes to the student question | Identification date of birth; Standard or itemized deductions dependent answer (both already read by this component: tooYoung, claimedAsDependent, cantTake) |
| 'Money you took out' section | No contributions are counted | W-2 box 12 / IRA / ABLE amounts already listed |
| ABLE and 'other plan' boxes | Until the user says there are contributions not listed (show at once if a Form 5498-QA is on file) | 5498-QA statement (already read) |
| Joint-return questions for 2024 and 2025 | No earlier-year withdrawal entered, or that year's filing status is known | prior-year returns / last-year upload |
| Spouse copy | Not married / spouse fails the checks (show the reason line only) | filing-status; spouse date of birth |

## Ask once

| Question | Also asked on | Should live on |
|---|---|---|
| Can someone claim you as a dependent? | Standard or itemized deductions (read here, not re-asked - good) | Standard or itemized deductions / Filing status |
| Full-time student in 5 months of the year | Dependents (student status for a child), Education credits (half-time student), Earned income credit facts - similar but not identical tests | Ask once per adult in Personal ('Were you a full-time student in 2026? Which months?') and reuse |
| IRA contributions for 2026 | Income adjustments (read here - good) | Income adjustments |
| Did you file a joint return for 2025? | Prior-year minimum tax credit asks the 2025 filing status; last-year return upload | One 'last year' fact set |
| Is this military retirement pay / inherited IRA? | Pension and IRA income screens (Form 1099-R details) - not re-checked | The Form 1099-R entry |

## Fill in for the user

| Field | From | How shown |
|---|---|---|
| Workplace plan contributions | Form W-2 box 12 (codes D, E, G, AA, BB and so on) | Already listed with links - keep |
| IRA contributions | Income adjustments | Already listed - keep |
| Income verdict and credit rate | Computed return AGI + filing status | Stated sentence; no input |
| Withdrawals in 2024 and 2025; joint filing in those years | Earlier returns done here / uploaded 2025 return | 'From your 2025 return - change' |
| 2026 withdrawals | Forms 1099-R (already listed) | Keep; add a total |

## Input speed

- Typical user: A single wage earner at $36,000 with $1,500 in a 401(k) shown on the W-2 and no withdrawals (estimate).
- Today: Estimate: 1 click (student: No), 0 typed; but about 150 words and 5 empty boxes to read and decide to skip, and no confirmation of a credit. A $150,000 earner does the same reading for nothing.
- After: Estimate: 1 click, 0 typed, half a screen, and a stated credit. Over-income filers: 0 clicks (form not listed, or one sentence).
- Biggest saving: Using the income the app already has to remove the form for everyone above the limit.

## Quick wins

- Hide 'Contributions' and 'Distributions' when the page already says the credit cannot be taken.
- Darken the two eligibility fact lines and 'Counted for you:'.
- Rename 'Distributions' and its three boxes in plain words; fix the 2027 label to the filing-deadline rule.
- Add 'Contributions counted: $X' under the list.
- 'Counted for your spouse' on the spouse copy.
- Put the income limits in the purpose line.

## Bigger changes

- Income verdict from the computed return; hide the item above the limit.
- Result line with rate and estimated credit.
- Gate the earlier-year withdrawal boxes behind one yes/no and pre-fill from earlier returns.
- Ask student status once per adult in Personal.

## Questions for the owner

- May the form be hidden (or reduced to one sentence) when the computed income is over the limit? Before the first compute the income is not known - show the form then?
- Should the income limits live in reference data so the page can state them (today they are only in help text)?
- Is 'In 2027, before the return is filed' intended, given Form 8880 says through the due date including extensions?
- Should the estimated credit be shown on input screens at all, or only after Compute?

## Possible defects

- Inputs stay open when 'cantTake' is true (student, under age, dependent).
- No income check on the page; a filer over the limit is never told.
- Label 'In 2027, before the return is filed' differs from the form's 'before the due date (including extensions)'.
- No visible route to add a 2026 withdrawal that has no statement on file.
- Internal field names are one or two years behind their labels (Distributions2023 holds 2024, Distributions2024 holds 2025, Distributions2026ThroughDueDate holds 2027; filedJointly2023 asks about 2024) - not user-visible, but a risk for wrong-year wiring; worth a check.
- Spouse copy: 'Counted for you:' and 'themselves'.

## Suggestions for the standard

- Add the 'verdict from known facts' pattern as a named standard block: a list of checks with source and 'change', followed either by the form or by the reason it does not apply.
- Add a rule that when a knock-out is known, inputs below it are hidden, not merely warned about.
- Add a rule that income-limited credits show the limit for the user's filing status in the purpose line.

## Tax wording to verify

- Student test: 'a full-time student during any part of 5 calendar months' of the year (months need not be consecutive) - keep 'any part' and 'calendar months'.
- Age test: born before January 2 of (tax year - 17); 'You are 18 or older' must be computed on that date rule.
- Distribution look-back: from the two prior years through the due date (including extensions) of this year's return; some distributions do not count (rollovers, military retirement, inherited IRAs from a non-spouse and others) - keep the full list in help and verify it against the 2026 Form 8880.
- On a joint return each spouse's contributions are reduced by both spouses' distributions when they filed jointly in the distribution year - the reason for the two joint-filing questions; do not drop them without replacing the fact.
- Verify for 2026: the $2,000 per-person contribution cap, the income limits ($40,250 / $60,375 / $80,500 are taken from the app's help text, not re-derived here), and whether ABLE contributions by the designated beneficiary still count for 2026.
- Governmental 457(b) counts; a non-governmental 457(b) does not - the employer-type rewrite must keep that exact split.

## Not checked

- States with W-2 box 12 amounts, Forms 1099-R and Form 5498-QA were not in the captures - from code, not seen.
- The joint-return questions were not seen (capture is a single filer).
- 2026 limits were not verified against IRS text; they are quoted from the app's help.
- yamls/savings-credit-taxpayer.yaml not compared field by field.
- Not run live; word count is an estimate (rendered characters / 6).

