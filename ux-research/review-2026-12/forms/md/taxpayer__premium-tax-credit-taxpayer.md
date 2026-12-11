# Premium tax credit (Form 8962)

- Tab: taxpayer | Section: Deductions | Form id: `premium-tax-credit-taxpayer`
- Component: `us-tax-ui/src/app/forms/form-premium-tax-credit.component.ts:55 (template); help in data/premium-tax-credit-help.ts`
- Spouse copy: `premium-tax-credit-spouse` - Seen (screens/spouse/premium-tax-credit-spouse.default.png): when the household is not on separate returns the copy is a pointer said twice - subtitle 'On a joint return there is one Form 8962 (Premium Tax Credit), on the Family Head's screen - nothing is entered here.' and a box 'Marketplace coverage for both of you goes on the Family Head's Premium tax credit screen.' The test household is not a joint return (other spouse copies show their own forms), so 'On a joint return' is asserted when it may not be true. On separate returns (from code) the spouse copy is the full form without 'Married in 2026'. 'Family Head' appears twice in user text.
- Purpose: If you bought health insurance through HealthCare.gov or a state marketplace, this settles the help you got with the monthly premiums: you may get more back, or have to repay part of it.
- Who needs it: Occasional: anyone in the household who had a Marketplace (ACA) plan in 2026 - they receive Form 1095-A and must file this even if they want no credit. Not needed by people insured through a job, Medicare or Medicaid.
- Proposed name: **Health insurance from the Marketplace** - If you had a HealthCare.gov or state marketplace plan, we use your Form 1095-A to work out whether you get more premium help or repay some.
- Placement: stay reachable from Deductions/credits but renamed 'Health insurance from the Marketplace'; better: open it from the Form 1095-A statement ('Next: settle your premium help'). Hide the spouse item on a joint return.

## Scores (1 poor - 5 good)

| Area | Score | Why |
|---|---|---|
| layout | 3 | Closed it fits a window with the question at y 346. Open: full-width boxes, a clipped dropdown ('The 48 states and DC (from t...'), 13 px native month tick boxes, an allocation card whose seven fields wrap over three rows. |
| language | 2 | 'tax family', 'Poverty table (line 4)', 'Benchmark (SLCSP) premium', 'QSEHRA', 'Allocation 1', '(Part IV)', '(Part V)', 'Modified AGI', 'the exception for victims of domestic abuse or spousal abandonment (Form 8962 line A)'. |
| sections | 3 | Sections map to real situations, and conditional ones (dependents, married, QSEHRA) are hidden - but titles carry part numbers, 'Tax family' holds two worked-out values dressed as questions, and rare situations are top-level boxes. |
| flow | 3 | Gate, then statements, then details - right. But worked-out values come before real questions, the shared-policy question is asked of everyone, and in the marriage part the second question shows without the first. |
| speed | 3 | The usual case is 2-3 clicks once the Form 1095-A is entered, because the statement does the work. Lost time: the gate is not pre-answered, one question has no effect, and there is no result to confirm. |
| relevance | 3 | Good conditional hiding (separate-return exception, QSEHRA only with W-2 code FF, marriage only when married, dependents only when present). Missing: gate from the 1095-A, removal of the dead question, rare parts behind 'less common'. |
| consistency | 3 | Shared look, row cards with Clear + Remove like Standard or itemized; but native tick boxes for months (other screens use other month pickers), placeholder-as-value for worked-out fields, and a spouse-copy rule that differs from Fuel tax credit. |

## Today

A short page for most: a 2-line subtitle and one box 'Marketplace coverage' asking 'Was anyone in your tax family enrolled in a health plan through the Marketplace in 2026?'. A Yes with no statement on file shows an amber sentence sending the user to add Form 1095-A, then three or more boxes: 'Tax family' (a size box showing a grey '1', a 'Poverty table (line 4)' dropdown whose text is cut off, and a yes/no about immigration status that says in its own label that it no longer changes anything), 'Months with no credit' (twelve small native tick boxes under a 30-word label), 'Policy shared with another return (Part IV)' (a yes/no, then 'Allocation 1' cards with a policy number, another person's SSN, two month dropdowns and three percent boxes), and for married people 'Married in 2026 (Part V)'. Nowhere does the page say what the credit or the repayment comes to.

| Section | Opens when | Questions | Remark |
|---|---|---|---|
| Marketplace coverage | always | 1 | Good plain gate (except 'tax family'). Not pre-answered when a Form 1095-A is on file. With statements it lists them as links ('The credit is figured from ...'); without, an amber warning. |
| Tax family | gate Yes | 4 | 'Tax family size (line 1)' and 'Poverty table (line 4)' are both worked out when left blank (a note says 'Left blank, the tax family size is 1 - you.') but are presented as inputs; plus the separate-return exception question (separate returns only) and the immigration question that 'no longer changes the credit'. |
| Dependents who must file a return (line 2b) | gate Yes and dependents exist (from code, not seen) | 2 | Repeated card 'Dependent n': pick the dependent, type 'Modified AGI'. The dependent may have their own tab and return in the app. |
| Months with no credit | gate Yes | 1 | 'Months when everyone on the plan could get other coverage (Medicare, Medicaid, CHIP) or had affordable job-based coverage (optional)' with 12 tick boxes; with a Form W-2 code FF also two QSEHRA amounts, a yes/no and 12 more tick boxes. |
| Policy shared with another return (Part IV) | gate Yes; cards after 'Did a policy cover someone on another tax return, or someone on this return through another family's policy?' Yes | 8 | 'Allocation n' card: 'Policy number (Form 1095-A line 2)', 'Other taxpayer's SSN', Start month, Stop month, 'Premium on this return', 'Benchmark (SLCSP) premium on this return', 'Advance payments on this return' (all %). The yes/no is required by the Save message for everyone. |
| Married in 2026 (Part V) | gate Yes and married (from code, not seen) | 5 | 'Did you marry in 2026?' appears only when statements exist; 'Were you both unmarried on January 1 and married on December 31, 2026, with advance payments before the wedding?' always; then month and two family sizes. |

Counts: sections 4, questions default 1, questions all open 13, help icons 11, notes 3, words all open 250, height default px 856, height expanded px 1615, first question y px 346

## Findings

- **[High / reveal / effort S]** The gate is asked from zero even when a Form 1095-A is on file - the one document that proves the answer. In the other direction, a Yes with no statement produces only an amber sentence: 'No Form 1095-A (Health Insurance Marketplace Statement) is entered. Enter each one you received under Form 1095-A - the credit can't be figured without it.'
  - Evidence: screens/deductions/premium-tax-credit-taxpayer.expanded.png t0 (y 384-470); us-tax-ui/src/app/forms/form-premium-tax-credit.component.ts:80-96 (statements list is loaded but does not set the gate)
  - Recommendation: With a Form 1095-A on file: no question - 'You entered a Form 1095-A from <insurer>, so we will settle your premium tax credit.' Without one: ask, and on Yes show a primary button 'Add my Form 1095-A' (the form cannot proceed without it). (S5 S9)
- **[High / other / effort M]** The page never shows the outcome. People with a Marketplace plan mainly want to know: do I get more, or must I pay some back? The note only says 'The credit is figured from <links>'.
  - Evidence: screens/deductions/premium-tax-credit-taxpayer.expanded.png t0-t1; us-tax-ui/src/app/forms/form-premium-tax-credit.component.ts:83-90
  - Recommendation: After a calculation show: 'Premium help you were due: $4,200. Paid to your insurer in advance: $3,900. You get $300 more.' (or '... you repay $650'), from the return's Form 8962. (S13)
- **[High / relevance / effort S]** A question is kept although its own label says it has no effect: 'Is anyone enrolled lawfully present in the United States and not eligible for Medicaid because of immigration status? (Since 2026 this no longer changes the credit.)' It asks about immigration status - a sensitive matter - for nothing.
  - Evidence: screens/deductions/premium-tax-credit-taxpayer.expanded.png t0 (y 722-770); us-tax-ui/src/app/forms/form-premium-tax-credit.component.ts:134-135; us-tax-ui/src/app/data/premium-tax-credit-help.ts:61-65
  - Recommendation: Remove it for 2026. (S7 S26)
- **[Medium / prefill / effort S]** 'Tax family size (line 1)' and 'Poverty table (line 4)' are worked out by the app (people on the return; state from the address) but shown as an empty-looking number box with a grey '1' and a dropdown whose placeholder is the answer, cut off: 'The 48 states and DC (from t...'. A grey placeholder reads as 'not filled'; the note 'Left blank, the tax family size is 1 - you.' has to explain it.
  - Evidence: screens/deductions/premium-tax-credit-taxpayer.expanded.png t0 (y 616-695); metrics truncatedSamples; us-tax-ui/src/app/forms/form-premium-tax-credit.component.ts:105-126
  - Recommendation: Show both as read-only facts with 'change': 'People on your return: 1 (you)' and 'Lived in: one of the 48 states or DC (from your address)'. The edit boxes appear only on 'change'. (S8 S9 S14)
- **[Medium / language / effort S]** 'Tax family' is used in the gate and as a section title without explanation; the dependents section is 'Dependents who must file a return (line 2b)' with a box 'Modified AGI'; allocation fields are 'Premium on this return', 'Benchmark (SLCSP) premium on this return', 'Advance payments on this return'; the QSEHRA block uses 'QSEHRA', 'SLCSP', 'permitted benefit', 'Pub. 974 Worksheet N'.
  - Evidence: us-tax-ui/src/app/forms/form-premium-tax-credit.component.ts:81, :102, :140-164, :188-209, :404-407
  - Recommendation: 'Anyone on your tax return' for tax family; 'income' with a help note for modified AGI; describe each percentage in words (see label_rewrites). (S14 S20)
- **[Medium / sections / effort M]** Rare situations are top-level boxes for every Marketplace user: 'Months with no credit' and 'Policy shared with another return (Part IV)'. The shared-policy yes/no is also demanded by the Save message ('Still to answer: whether a policy is shared with another return').
  - Evidence: screens/deductions/premium-tax-credit-taxpayer.expanded.png t0 (y 862-1140); us-tax-ui/src/app/forms/form-premium-tax-credit.component.ts:657
  - Recommendation: One closed 'Did any of these happen?' list at the end: someone on the plan is on another person's tax return (or the reverse); you had months with other coverage available; you married during the year; your employer gave you a QSEHRA. Unticked = No; nothing is 'still to answer'. (S6 S11)
- **[Medium / layout / effort M]** 'Months when everyone on the plan could get other coverage (Medicare, Medicaid, CHIP) or had affordable job-based coverage (optional)' is a 30-word label over twelve 13 px native tick boxes 'Jan ... Dec'. Other screens pick months with dropdowns or their own boxes.
  - Evidence: screens/deductions/premium-tax-credit-taxpayer.expanded.png t0 (y 925-960); us-tax-ui/src/app/forms/form-premium-tax-credit.component.ts:176-182, :353-360; findings/visual_deductions.md VD-22
  - Recommendation: Shared month picker with 'All year' / 'None' shortcuts and a start-end range for the usual case ('from July to December'). (S16 S17)
- **[Medium / prefill / effort M]** In an allocation the user types 'Policy number (Form 1095-A line 2)' although the Forms 1095-A are on file, and the months the policy ran are on the statement too. The three percentages are almost always the same number.
  - Evidence: screens/deductions/premium-tax-credit-taxpayer.expanded.png t0-t1 (Allocation 1); us-tax-ui/src/app/forms/form-premium-tax-credit.component.ts:233-268
  - Recommendation: Pick the policy from the statements on file; default the months to the policy's months; ask one share ('What share goes on your return?') with 'use different shares for premium, benchmark and advance payments' as an option. (S9 S26)
- **[Medium / prefill / effort L]** 'Dependents who must file a return': the user types each dependent's 'Modified AGI'. Dependents have their own tab in the app with income screens; when their return is worked out here the figure is known.
  - Evidence: us-tax-ui/src/app/forms/form-premium-tax-credit.component.ts:138-169 (from code, not seen)
  - Recommendation: Fill from the dependent's own return when it exists ('Mia's income: $6,400 - from her return'); ask only otherwise, and say when a dependent must file. (S8 S9)
- **[Medium / flow / effort M]** 'Married in 2026 (Part V)': the natural first question 'Did you marry in 2026?' is shown only when statements exist, while 'Were you both unmarried on January 1 and married on December 31, 2026, with advance payments before the wedding?' is always shown; 'In which month?' can appear after either. The marriage date is a household fact.
  - Evidence: us-tax-ui/src/app/forms/form-premium-tax-credit.component.ts:287-327 (from code, not seen)
  - Recommendation: Ask once, in order: married during 2026? -> month -> (worked out, not asked) whether the alternative calculation helps -> the two family sizes. Better: take the marriage date from Filing status. (S8 S11)
- **[Medium / consistency / effort S]** Spouse copy wording and rule: 'On a joint return there is one Form 8962 ..., on the Family Head's screen - nothing is entered here.' is shown whenever the return is not separate - also for a household that is not filing jointly; the box under it repeats the same message; 'Family Head' is internal wording.
  - Evidence: screens/spouse/premium-tax-credit-spouse.default.png; us-tax-ui/src/app/forms/form-premium-tax-credit.component.ts:64-71; us-tax-ui/src/app/data/premium-tax-credit-help.ts:31-33
  - Recommendation: One sentence with the person's name ('Marketplace coverage for both of you is entered on Ali's Health insurance marketplace screen.'), shown only when it is true; otherwise hide the spouse item. (S7 S20)
- **[Medium / language / effort S]** Separate-return exception: 'Do you meet the exception for victims of domestic abuse or spousal abandonment (Form 8962 line A)?' followed, on No, by 'On a separate return no credit is allowed without the exception; advance payments are still settled.' - a painful question asked in form language.
  - Evidence: us-tax-ui/src/app/forms/form-premium-tax-credit.component.ts:127-133 (from code, not seen)
  - Recommendation: Explain first why it is asked, in kind words: 'Married people filing separately usually can't get this credit. There is an exception if you live apart from your spouse because of domestic abuse or abandonment. Does that apply to you?' (S20 S21)
- **[Low / validation / effort S]** Save messages: untouched -> 'Saved. Still to answer: whether there was Marketplace coverage.'; Yes -> 'a Form 1095-A (under Statements); whether a policy is shared with another return; the allocation details'. No field-level marks; no links.
  - Evidence: us-tax-ui/src/app/forms/form-premium-tax-credit.component.ts:650-664, :689
  - Recommendation: Links to the fields; the Form 1095-A item as a button; no reminder for the untouched gate when no 1095-A exists and no coverage is indicated elsewhere. (S23 S24)
- **[Medium / other / effort S]** Placement and name: a health-coverage settlement that can increase tax sits in 'Deductions' as 'Premium tax credit (Form 8962)'. A person holding a Form 1095-A will not connect the two names.
  - Evidence: screens/deductions/premium-tax-credit-taxpayer.default.png (sidebar)
  - Recommendation: Name it after what the person has: 'Health insurance from the Marketplace (Form 1095-A)'. (S1 S14)

## Proposed form

1. **Your Marketplace coverage** - shown when: always
   - (a Form 1095-A is on file) read-only: 'You entered Form 1095-A from <insurer> (Jan-Dec).' + 'Add another Form 1095-A'
   - (none on file) Did you, your spouse or a dependent have health insurance from HealthCare.gov or a state marketplace in 2026? (Yes / No) -> Yes: button 'Add my Form 1095-A'
   - _No is the end of the form for most filers._
2. **Result** - shown when: coverage exists and the return has been calculated
   - (read-only) Premium help you were due: $x. Paid to your insurer in advance: $y. You get $z more / you repay $z.
   - _From the return's Form 8962; 'as of the last calculation'._
3. **What we are using** - shown when: coverage exists
   - (read-only) People on your tax return: 3 (you, your spouse, 1 dependent) - change
   - (read-only) Where you lived: one of the 48 states or DC (from your address) - change
   - (separate return only) Are you living apart from your spouse because of domestic abuse or abandonment? (Yes / No)
   - _The immigration-status question is removed._
4. **Did any of these happen in 2026?** - shown when: coverage exists; a closed tick list - unticked means No
   - [ ] Someone on my plan is on another person's tax return, or someone on my return was on another family's plan -> card per shared plan: pick the plan (from Forms 1095-A), other person's SSN, months (default: the plan's months), share on my return (%)
   - [ ] There were months when everyone on the plan could have had Medicare, Medicaid, CHIP or affordable job insurance -> month picker
   - [ ] I got married in 2026 (married filers; prefilled if Filing status knows) -> month; family sizes before the marriage
   - [ ] A dependent on my return has to file their own return -> per dependent: name (picked), income (filled from their return when done here)
   - (appears by itself when a Form W-2 shows code FF) My employer gave me a QSEHRA -> monthly price of the comparison plan, yearly allowance, months
   - _Sticky footer Back / Save / Save and continue._

## Label rewrites

| Current | Proposed | Why |
|---|---|---|
| Premium tax credit (Form 8962) | Health insurance from the Marketplace | People know HealthCare.gov and Form 1095-A, not the credit's name. |
| Was anyone in your tax family enrolled in a health plan through the Marketplace in 2026? | Did you, your spouse or a dependent have health insurance from HealthCare.gov or a state marketplace in 2026? | 'Tax family' unexplained. |
| Tax family size (line 1) | People on your tax return: 1 (you) - change | Worked out; show as a fact. |
| Poverty table (line 4) | Where you lived: one of the 48 states or DC / Alaska / Hawaii (from your address) - change | 'Poverty table' is a form term. |
| Is anyone enrolled lawfully present in the United States and not eligible for Medicaid because of immigration status? (Since 2026 this no longer changes the credit.) | (remove) | No effect by its own admission. |
| Dependents who must file a return (line 2b) / Modified AGI | Dependents with their own income - <name>'s income for 2026 | Line reference and jargon. |
| Months when everyone on the plan could get other coverage (Medicare, Medicaid, CHIP) or had affordable job-based coverage (optional) | Were there months when everyone on the plan could have had Medicare, Medicaid, CHIP or affordable insurance from a job? -> Which months? | Yes/no first, months second. |
| Policy shared with another return (Part IV) / Did a policy cover someone on another tax return, or someone on this return through another family's policy? | Was anyone on your plan on someone else's tax return - or was someone on your return covered by another family's plan? (for example a child claimed by the other parent) | Example makes it recognisable. |
| Allocation 1 | Shared plan 1 - <insurer, policy ...123> | 'Allocation' is the form's word. |
| Other taxpayer's SSN | Social Security number of the other person who files a return for someone on this plan | Who is 'other taxpayer'? |
| Premium on this return / Benchmark (SLCSP) premium on this return / Advance payments on this return | Share that goes on your return (%) - one box; option: different shares for the premium, the comparison plan and the advance payments | Three jargon boxes that usually hold the same number. |
| Were you both unmarried on January 1 and married on December 31, 2026, with advance payments before the wedding? | Did you get married in 2026? -> In which month? | The rest can be worked out from statements and the month. |
| Do you meet the exception for victims of domestic abuse or spousal abandonment (Form 8962 line A)? | Are you living apart from your spouse because of domestic abuse or abandonment? | Kinder and plainer; form line to help. |

## Notes and help

| Current | Action | Proposed |
|---|---|---|
| For health insurance bought through the Marketplace (HealthCare.gov or a state exchange) in 2026. Form 8962 (Premium Tax Credit) figures the credit from each Form 1095-A (Health Insurance Marketplace Statement) and settles any advance payments made to the insurer. | shorten | For health insurance bought through HealthCare.gov or a state marketplace. We use your Form 1095-A to work out whether you get more help or must repay some. |
| No Form 1095-A (Health Insurance Marketplace Statement) is entered. Enter each one you received under Form 1095-A - the credit can't be figured without it. | shorten | We need your Form 1095-A (the marketplace sends it by early February). [Add my Form 1095-A] |
| Left blank, the tax family size is 1 - you. | merge | Becomes the read-only line 'People on your tax return: 1 (you)'. |
| Add each dependent required to file a 2026 return, with their modified AGI. Leave this empty when none is. | shorten | Only for a dependent who earned enough to need their own tax return. Add their income. |
| On a separate return no credit is allowed without the exception; advance payments are still settled. | shorten | Then you can't get the credit this year, but we still settle the advance payments your insurer received. |
| On a joint return there is one Form 8962 (Premium Tax Credit), on the Family Head's screen - nothing is entered here. / Marketplace coverage for both of you goes on the Family Head's Premium tax credit screen. | merge | Marketplace coverage for both of you is entered once, on <name>'s screen. [Open it] |
| Help 'Lawfully present, not eligible for Medicaid' (about 110 words) | cut |  |

## Hide when not relevant

| What | Hide when | The app already knows from |
|---|---|---|
| The gate question | a Form 1095-A is on file (answer is Yes) - show the statement instead | 1095-a statements - already loaded as 'statements' (us-tax-ui/src/app/forms/form-premium-tax-credit.component.ts:412) |
| 'Is anyone enrolled lawfully present ...' question | tax year 2026 or later - always | the label itself; help text us-tax-ui/src/app/data/premium-tax-credit-help.ts:61-65 |
| 'Tax family size' and 'Poverty table' inputs | the worked-out value exists - show as read-only with 'change' | filing status + dependents list (figuredFamilySize, us-tax-ui/src/app/forms/form-premium-tax-credit.component.ts:505); address state (regionFromAddress, :500) |
| 'Months with no credit' and 'Policy shared with another return' boxes | until ticked in 'Did any of these happen?' | no fact needed |
| 'Married in 2026' part | not married - done today; also when Filing status already holds a marriage date outside 2026 | filing-status |
| QSEHRA block | no Form W-2 with box 12 code FF - done today | W-2 statements (us-tax-ui/src/app/forms/form-premium-tax-credit.component.ts:549) |
| Dependents section | no dependents - done today | dependents list |
| Spouse copy | joint return (one Form 8962) - hide the item or show one true sentence | filing-status / householdReturns |

## Ask once

| Question | Also asked on | Should live on |
|---|---|---|
| Did you marry in 2026 / in which month | Filing status (marital status at year end) | Filing status; reused here |
| Number of people on the return | Filing status + Dependents | Those screens (already worked out here) |
| State lived in (Alaska / Hawaii / other) | Address | Address (already worked out here) |
| Policy number, months of coverage | Form 1095-A statement | The statement; picked here |
| A dependent's income | the dependent's own tab / return | The dependent's return |

## Fill in for the user

| Field | From | How shown |
|---|---|---|
| Gate | Form 1095-A on file | Statement line instead of a question |
| People on the return; state table | filing status, dependents, address | Read-only facts with 'change' (today: grey placeholders) |
| Shared-plan policy and months | Form 1095-A lines 2 and the monthly rows | Dropdown of plans; months defaulted |
| Dependent income | dependent's computed return | Filled and tagged with its source |
| Marriage month | Filing status, if it records the date | Filled |
| Result (credit / repayment) | computed Form 8962 | Result band |

## Input speed

- Typical user: A single person or couple with one Marketplace plan all year and Form 1095-A already entered.
- Today: Estimate: 1 gate click, read the 'Tax family' box (2 grey values and the immigration question: 1 click), scan the month tick boxes, 1 click on the shared-policy question, Save - 3-4 clicks, nothing typed, 2 windows; no result shown.
- After: Estimate: nothing to answer - the statement line and the result are shown; Save and continue - 1 click, one window.
- Biggest saving: Letting the Form 1095-A answer the gate, and deleting the question that has no effect.

## Quick wins

- Remove the immigration-status question for 2026.
- Answer the gate from a Form 1095-A on file.
- Show family size and state table as read-only facts; fix the cut-off dropdown text.
- Turn the amber 'No Form 1095-A' sentence into a button.
- Replace 'Family Head' and fix the spouse-copy sentence so it is only shown when true.
- Drop '(Part IV)', '(Part V)', '(line 1)', '(line 4)', '(line 2b)' from titles and labels.

## Bigger changes

- Result band (more help / repayment) from the calculation.
- 'Did any of these happen?' list replacing three always-open rare boxes.
- Shared-plan card that picks the plan from statements and asks one share.
- Dependent income from the dependent's own return.

## Questions for the owner

- May the immigration-status question be removed for 2026? Its own label says 'Since 2026 this no longer changes the credit.'
- When a Form 1095-A is on file, may the app treat the coverage question as answered Yes without asking?
- For a shared plan, may the screen ask one percentage and copy it to all three (premium, comparison plan, advance payments) unless the user asks for different ones? Example: divorced parents agree on 50% - one number instead of three.
- Should the marriage date live on Filing status and be reused here?

## Possible defects

- A question with no effect is still asked and saved ('... (Since 2026 this no longer changes the credit.)', us-tax-ui/src/app/forms/form-premium-tax-credit.component.ts:134-135).
- Spouse copy says 'On a joint return ...' whenever the household is not on separate returns, including non-joint statuses (subtitle rule spouse && !mfs, us-tax-ui/src/app/data/premium-tax-credit-help.ts:31-33; seen for a household whose other spouse copies behave as non-joint).
- 'Poverty table' dropdown placeholder is truncated: 'The 48 states and DC (from t...' (metrics truncatedSamples).
- 'Did you marry in 2026?' is hidden without statements while the follow-on question still shows (us-tax-ui/src/app/forms/form-premium-tax-credit.component.ts:294-308).
- Worked-out values shown as grey placeholders look like empty required boxes ('1' in Tax family size).
- 'Still to answer: whether a policy is shared with another return' is raised for every Marketplace user (us-tax-ui/src/app/forms/form-premium-tax-credit.component.ts:657).

## Suggestions for the standard

- Add: a value the app works out is shown as a read-only fact with 'change', never as an input with the value as placeholder.
- Add: questions that cannot change the return are removed, not kept with a disclaimer.
- Add a shared month picker to the field kit (S15/S16 name no month control).
- Add: sensitive questions (abuse, immigration, disability) get a one-line reason before the question.

## Tax wording to verify

- 'Anyone on your tax return' must equal the Form 8962 tax family (the filer, spouse on a joint return, and dependents claimed) - enrolment by someone outside the tax family needs the shared-plan path.
- Form 8962 must be filed when advance payments were made even if the answer to 'do you want the credit' would be no - the gate must stay about coverage, not about wanting a credit.
- The alternative calculation for the year of marriage is optional and only helps in some cases; working it out instead of asking must follow the Form 8962 / Pub. 974 conditions (both unmarried on January 1, married on December 31, advance payments before the first full month of marriage).
- One allocation percentage is the common agreement, but the instructions allow different percentages only in specific situations - the 'different shares' option must reflect those rules.
- The 2026 rule that the under-100% immigration exception ended is taken from the app's help text, not re-checked.

## Not checked

- Nothing run live. Not seen: the statement list with Forms 1095-A, the dependents section, QSEHRA block, the separate-return exception, 'Married in 2026', the separate-return spouse copy.
- The expanded capture ticks all 12 months and shows no statements - it is a capture state, not a realistic one.
- Help texts read in part; yamls/8962-premium-tax-credit-taxpayer.yaml not read; the Form 1095-A statement screen itself is out of scope.

