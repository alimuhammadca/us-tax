# Small employer retirement plan credits (Form 8881)

- Tab: taxpayer | Section: Deductions | Form id: `small-employer-plan-credit-taxpayer`
- Component: `us-tax-ui/src/app/forms/form-small-employer-plan-credit.component.ts:100 (template 100-247, field lists 289-312; help in data/small-employer-plan-credit-help.ts)`
- Spouse copy: `small-employer-plan-credit-spouse` - Same component; the gate reads 'Did your spouse's business start or keep a retirement plan...', the intro says 'the business your spouse ran', and the business list comes from the spouse's Business income / Farm income. Nothing else differs. Shown on the spouse tab even when the spouse has no business.
- Purpose: If your own business started or runs a retirement plan (like a 401(k) or SIMPLE IRA) for its employees, tell us about it so we can work out the tax credits for the setup costs and for what the business paid into the plan.
- Who needs it: Only a self-employed person or farmer (Schedule C / Schedule F) who has employees and a retirement plan for them in its first 5 years - very rare among ordinary filers.
- Proposed name: **Retirement plan for your employees (credit)** - For business owners with employees: credits for setting up a plan and paying into it.
- Placement: move to a 'Business credits' group shown only to people with a business or farm (or reach it from Business income); merge candidates: the four own-business credit screens share the same 'which business / how many employees' opening.

## Scores (1 poor - 5 good)

| Area | Score | Why |
|---|---|---|
| layout | 2 | One 460 px column inside 993 px boxes leaves the right half of every box empty (S2 would make this a feature, but the boxes are still full width); counts of employees get 460 px boxes (S15); notes render at about 16 px, larger than the 12.8 px questions above them; an employee card is a card inside a card (S10); Save not sticky on a 3.3-screen page. |
| language | 2 | Section titles are form coordinates ('Part I, section 2'); labels end in '(line A)', '(line 3)'; '2026 is which year of the startup costs credit' is a statement, not a question; 'highly compensated', 'nonelective contributions', 'deferrals', 'eligible automatic contribution arrangement', 'defined benefit plan' are plan-administrator words; the intro explains Form 3800 routing. |
| sections | 3 | The four credits are a sensible split, but each is a separate card that opens with a yes/no, so after the gate the user meets five cards of which four are single questions. |
| flow | 3 | Business first, then each credit - reasonable. But the decisive facts (how many employees, which plan year) are asked late and separately in each card as three 'which year' dropdowns, and a Yes to 'defined benefit plan' does not stop the contribution questions. |
| speed | 3 | Short for someone with one or two employees. For 15 employees the contributions card needs 15 separate cards (30 answers) with no names on them. |
| relevance | 2 | Shown to every filer and spouse, including people with no business. The form already reads the list of businesses and farms, so it knows when there is none. |
| consistency | 2 | 2-column private grid (sp-row) where most Deductions forms use 3; note classes (pointer-note, auto-answer-note) are not styled here so they fall back to body text; h6 'card-title' for a repeated row where Education uses a section card; 'Yes'/'No' pre-selected to No for the per-employee wage question (from code) unlike every other yes/no. |

## Today

A three-line intro names four credits, 'Form 3800' and a deduction rule before anything is asked. One boxed question follows: 'Did your business start or keep a retirement plan for its employees that qualifies for these credits in 2026?' (first question at y=366). Yes opens five more full-width boxes at once: 'The business with the plan' and four credit boxes titled with form parts - 'Startup costs (Part I, section 1)', 'Employer contributions (Part I, section 2)', 'Automatic enrollment (Part II)', 'Military spouse employees (Part III)' - each starting with its own yes/no. All open, the page is 2,687 px (3.3 screens), with 18 controls each 460 px wide in the left half of a 993 px box. Two notes in the contributions box and the credit summary are in larger body text than the questions.

| Section | Opens when | Questions | Remark |
|---|---|---|---|
| The credits | always | 1 | A card with one yes/no and a Clear button (S10). The question asks the user to judge whether the plan 'qualifies'. |
| The business with the plan | gate = Yes | 3 | 'Kind of business' (Business (Schedule C) / Farm (Schedule F)), then 'Which business' appears, then 'Employees paid $5,000 or more in 2025'. |
| Startup costs (Part I, section 1) | gate = Yes; own yes/no 'Did the business pay costs in 2026 to set up or run the plan?' | 5 | Labels carry '(line A)', '(line 1)', '(line 3)'. |
| Employer contributions (Part I, section 2) | gate = Yes; own yes/no 'Did the business contribute to the employees' plan accounts in 2026?' | 5 | Holds a card per employee ('Employee 1': contribution + 'wages over $110,000?'), an 'Add an employee' button and a line 6b / 6c note. |
| Automatic enrollment (Part II) | gate = Yes; own yes/no | 2 | The question includes '(an eligible automatic contribution arrangement)'. |
| Military spouse employees (Part III) | gate = Yes; own yes/no | 3 | Count and contributions. |

Counts: sections 6, questions default 1, questions all open 18, help icons 17, notes 4, words all open 406, height default px 856, height expanded px 2687, first question y px 366

## Findings

- **[High / relevance / effort M]** The form is listed for every person on every return. A wage earner sees 'Small employer retirement plan credits (Form 8881)' next to 'Standard or itemized deductions'.
  - Evidence: shell.component.ts:1104-1105; component loads business names via loadActivityNames (:366-369)
  - Recommendation: List it only when the person has a Schedule C business or a farm entered; otherwise keep it out of the sidebar and reachable from a 'Business credits' chooser inside Business income. (S7, S5)
- **[High / language / effort S]** Gate: 'Did your business start or keep a retirement plan for its employees that qualifies for these credits in 2026?' - the user is asked to decide whether the plan qualifies, which is the thing the form is supposed to work out.
  - Evidence: form-small-employer-plan-credit.component.ts:333; default screenshot
  - Recommendation: Ask the fact: 'Does your business have a retirement plan for its employees (401(k), SIMPLE IRA, SEP or pension) that started in 2022 or later?' (S5, S20)
- **[Medium / sections / effort M]** After Yes, four cards each open with one yes/no: 'Did the business pay costs in 2026 to set up or run the plan?', 'Did the business contribute to the employees' plan accounts in 2026?', 'Does the plan automatically enroll employees...?', 'Are military spouse employees taking part in the plan...?'. Four boxes, four Clear buttons, 800 px of page before any detail.
  - Evidence: expanded.t1/t2.png; metrics sections y=745, 1272, 1917, 2178
  - Recommendation: One question with four tick boxes: 'Which of these happened in 2026?'. Only the ticked ones open a section. (S6, S10)
- **[Medium / language / effort S]** Section titles and labels are form coordinates: 'Startup costs (Part I, section 1)', 'Employees paid $5,000 or more in the year before the first credit year (line A)', 'Qualified startup costs (line 1)', 'Employees eligible for the plan who are not highly compensated (line 3)', 'Military spouse employees in the plan (line 12)'.
  - Evidence: form-small-employer-plan-credit.component.ts:289-312; expanded.t1.png
  - Recommendation: Drop part and line references from titles and labels (keep them in help); use plain titles: 'Costs of setting up the plan', 'What the business paid into employees' accounts'. (S14, S20)
- **[Medium / speed / effort M]** Three separate 'which year' dropdowns: '2026 is which year of the startup costs credit', '2026 is which year of the plan', '2026 is which year of the automatic enrollment' - each makes the user count years (1st, 2nd, 3rd... 'year or later').
  - Evidence: form-small-employer-plan-credit.component.ts:294, 302, 306
  - Recommendation: Ask once, in 'The business with the plan': 'What year did the plan start?' (and 'What year was automatic enrollment added?' only if that box is ticked) and work out the year number. (S26, S8)
- **[High / validation / effort S]** Answering Yes to 'Is the plan a defined benefit plan (a pension)?' removes the contributions credit (help: 'The employer contributions credit isn't allowed for one'), but the year dropdown, the employee cards and 'Add an employee' stay open and nothing says the credit is lost. The same silence applies when employees exceed 100 or the plan year is 'later': the credit summary simply shows $0.
  - Evidence: expanded.t2.png y=205-630 (Yes selected, employee card still shown); planCredits :69-91 returns 0 with no message
  - Recommendation: Say why right at the answer ('A pension plan does not get this credit - nothing more to enter here') and hide the rest of that section. Same for more than 100 employees and a plan past its credit years. (S7, S13, S23)
- **[Medium / layout / effort S]** The notes 'Add each employee the business contributed for in 2026 - matching and nonelective contributions, not the employee's own deferrals.' and 'Line 6b $0 (employees who got $1,000 or less); line 6c $0 (the others, each up to the limit for the plan year); employees paid over $110,000 are left out.' are in larger, darker type than the questions.
  - Evidence: expanded.t2.png y=337-370 and 600-630; styles :249-262 define no pointer-note / auto-answer-note
  - Recommendation: Use the shared note style; replace the line 6b / 6c sentence with a plain running total. (S19, S21, S13)
- **[Medium / speed / effort M]** One card per employee ('Employee 1') with a money box and 'Were this employee's 2026 wages over $110,000?'. No name, no summary; a 15-employee business gets 15 stacked cards of about 140 px each.
  - Evidence: form-small-employer-plan-credit.component.ts:164-198; expanded.t2.png y=395-535
  - Recommendation: A compact table: optional name or initials, contribution, 'paid over $110,000' tick box - one line per employee, Tab adds the next line, total underneath. (S12, S13, S25)
- **[Medium / flow / effort S]** 'Kind of business' (Business (Schedule C) / Farm (Schedule F)) must be picked before 'Which business' appears, even when the person has exactly one business.
  - Evidence: form-small-employer-plan-credit.component.ts:128-146
  - Recommendation: One list of the person's businesses and farms by name; preselect it when there is only one and show it as a fact. (S5, S8, S26)
- **[Low / other / effort S]** The result line reads 'Credits (Form 8881, before any Schedule K-1 credit): startup costs and contributions (line 8) $0; automatic enrollment (line 11) $0; military spouses (line 15) $0.' - useful, but in form-line language and placed after the last card, off screen while typing.
  - Evidence: form-small-employer-plan-credit.component.ts:205-207
  - Recommendation: Show a result line inside each section ('Credit for setup costs: $1,500') and a total in the sticky bar. Add the sentence that the business deduction drops by the same amount. (S13, S4)
- **[Low / language / effort S]** The intro is three lines: '...The credits go to Form 3800 and reduce your tax; the amounts they cover can't also be deducted, so the business's deductions for them go down by the credit.'
  - Evidence: data/small-employer-plan-credit-help.ts smallEmployerPlanSubtitle; expanded.t1.png y=262-320
  - Recommendation: One sentence of purpose; move the deduction rule to the result line where it matters. (S1, S21)
- **[Low / consistency / effort S]** The per-employee yes/no starts on No (the row is created with wagesOver105k: false) while every other yes/no starts unanswered; it also has no help icon, and its saved field name says 105k while the label says $110,000.
  - Evidence: form-small-employer-plan-credit.component.ts:38, 180-192 (from code; the capture shows Yes because the capture script clicked it)
  - Recommendation: Use a tick box 'Paid more than $110,000' (unticked by default is honest for a tick box) and take the amount from reference data. (S17, S18)
- **[Medium / prefill / effort M]** Help for 'Qualified startup costs (line 1)' tells the user to 'enter these costs as an Other expense on the business screen' - the same money typed on two screens, with the user responsible for keeping them equal.
  - Evidence: data/small-employer-plan-credit-help.ts qualifiedStartupCosts
  - Recommendation: Ask on one screen and carry it to the other, or show the business-screen amount here read-only with a link. (S8, S26)

## Proposed form

1. **Opening question (no card)** - shown when: The person has a business or farm entered. With none, the form is not listed.
   - Does your business have a retirement plan for its employees that started in 2022 or later? (Yes / No)
   - _One line under it: 'Got this credit only through a partnership or S corporation? Enter the Schedule K-1 instead.'_
2. **The plan** - shown when: step 1 = Yes
   - Which business has the plan? (preselected when only one)
   - What year did the plan start?
   - How many employees did the business pay $5,000 or more in 2025?
   - Which of these happened in 2026? (tick all that apply) - The business paid costs to set up or run the plan / The business paid into employees' accounts / New employees are signed up automatically / An employee married to a service member is in the plan
   - _If employees > 100 or the plan is past its 5th year: one plain line saying no credit is available, and nothing else opens._
3. **Costs of setting up the plan** - shown when: first box ticked and plan year 1-3
   - How many employees were paid $5,000 or more in the year before the plan started? (prefilled with the step 2 number when the plan started in 2026)
   - What the business paid in 2026 to set up and run the plan
   - How many employees can join the plan (not counting owners and highly paid staff)?
   - _Result line: 'Credit for setup costs: $x'._
4. **What the business paid into employees' accounts** - shown when: second box ticked and plan year 1-5
   - Is it a traditional pension that promises a fixed monthly benefit? (Yes ends this section with one line of explanation)
   - Employee table: name or initials (optional) / paid in by the business / paid more than $110,000 (tick)
   - _Running total under the table. Add a row with a link or by tabbing past the last row._
5. **Automatic sign-up** - shown when: third box ticked
   - What year was automatic sign-up added to the plan?
   - _Result line: 'Credit: $500' or why not._
6. **Employees married to a service member** - shown when: fourth box ticked
   - How many such employees joined the plan in the last 3 years?
   - What the business paid into their accounts in 2026 (optional)
   - _Result line._
7. **Result** - shown when: any section complete
   - _Total estimated credit and the note that the business deduction is reduced by the setup-cost and contribution credits._

## Label rewrites

| Current | Proposed | Why |
|---|---|---|
| Did your business start or keep a retirement plan for its employees that qualifies for these credits in 2026? | Does your business have a retirement plan for its employees that started in 2022 or later? | A fact; the form decides what qualifies. |
| Kind of business / Which business | Which business has the plan? (list of your businesses and farms) | One pick instead of two; no schedule letters. |
| Employees paid $5,000 or more in 2025 | How many employees did the business pay $5,000 or more in 2025? | A question; the user knows what number is wanted. |
| 2026 is which year of the startup costs credit | What year did the plan start? | A fact the owner knows; the app counts the years. |
| Employees paid $5,000 or more in the year before the first credit year (line A) | How many employees were paid $5,000 or more in the year before the plan started? | No line letter; 'first credit year' is jargon. |
| Qualified startup costs (line 1) | What the business paid in 2026 to set up and run the plan, and to explain it to employees | Says what counts. |
| Employees eligible for the plan who are not highly compensated (line 3) | How many employees can join the plan? Leave out owners and anyone paid over the 'highly paid' limit (see help) | 'Highly compensated' needs a pointer. |
| Is the plan a defined benefit plan (a pension)? | Is it a traditional pension that promises a fixed monthly benefit? | Plain description first. |
| Does the plan automatically enroll employees (an eligible automatic contribution arrangement)? | Are new employees signed up for the plan automatically unless they opt out? | Describes the feature; the legal name goes to help. |
| Are military spouse employees taking part in the plan, in their first 3 years in it? | Is any employee who is married to a member of the armed forces in the plan, and joined it in the last 3 years? | Clearer who and when. |
| Employer contribution for this employee | What the business paid into this employee's account in 2026 (not money taken from their pay) | Carries the note into the label so the note can go. |
| Startup costs (Part I, section 1) | Costs of setting up the plan | No form coordinates in titles. |
| Employer contributions (Part I, section 2) | What the business paid into employees' accounts | Same. |

## Notes and help

| Current | Action | Proposed |
|---|---|---|
| Credits for a small business that starts or keeps a retirement plan for its employees: the plan's startup costs, the employer's contributions, an automatic enrollment feature, and military spouse employees in the plan. Answer for the business you ran in 2026. The credits go to Form 3800 and reduce your tax; the amounts they cover can't... | shorten | If your business started a retirement plan for its employees in the last few years, you may get tax credits for the setup costs and for what the business paid in. |
| Add each employee the business contributed for in 2026 - matching and nonelective contributions, not the employee's own deferrals. | merge | Fold into the column heading: 'Paid in by the business (not taken from the employee's pay)'. |
| Line 6b $0 (employees who got $1,000 or less); line 6c $0 (the others, each up to the limit for the plan year); employees paid over $110,000 are left out. | shorten | Counted so far: $0 for 0 employees. (Up to $1,000 per employee counts; employees paid over $110,000 are left out.) |
| Credits (Form 8881, before any Schedule K-1 credit): startup costs and contributions (line 8) $0; automatic enrollment (line 11) $0; military spouses (line 15) $0. | shorten | Estimated credits: setup costs and contributions $0 - automatic sign-up $0 - military spouses $0. Your business deduction goes down by the first amount. |
| None entered yet - add it on Business income (Schedule C). | keep | You have not entered a business yet - add it on Business income. |
| Help 'The small employer retirement plan credits' (about 130 words, Parts I-III and K-1 codes AE, AF, AG) | shorten | Three credits for a business with 100 or fewer employees: setup costs (first 3 years), what the business pays in (first 5 years), $500 a year for automatic sign-up, and $200 or more per military-spouse employee. Got these only from a partnership or S corporation? Skip this - enter the Schedule K-1 instead. |

## Hide when not relevant

| What | Hide when | The app already knows from |
|---|---|---|
| Whole form (sidebar item) | the person has no Schedule C business and no farm | business-income-* / farm-income-* personal forms (loadActivityNames, already read by this component) |
| Spouse copy | the spouse has no business or farm | business-income-spouse / farm-income-spouse |
| 'Kind of business' | always (replace by one list); 'Which business' too when there is exactly one | same activity list |
| All four credit sections | employees paid $5,000 or more last year is over 100 | employeesLastYear on this form |
| Setup-costs section | plan year is 4 or later | plan start year (asked once) |
| Contribution rows | the plan is a pension (defined benefit) or plan year is 6 or later | definedBenefitPlan, plan start year |
| Whole form | the business reports no wages paid (no employees) | Business income wages expense line (verify the field exists before using it as a rule) |

## Ask once

| Question | Also asked on | Should live on |
|---|---|---|
| Plan year (asked three times as 'which year') | this form, three sections | one 'What year did the plan start?' in the plan section |
| Qualified startup costs / employer contributions | Business income expenses (help tells the user to enter them there too); Self-employed health insurance and retirement plans (owner's own contributions - related, not the same) | This form for the credit amounts, carried to the business expenses automatically |
| Number of employees | Small employer health insurance credit (Form 8941), Disabled access credit ('Full-time employees in 2025') | A 'Your employees' block on Business income, read by all business credits (definitions differ - see cautions) |

## Fill in for the user

| Field | From | How shown |
|---|---|---|
| Which business | Business income / Farm income names | Preselected when there is one: 'For: Lakeside Bakery - change' |
| Employees in the year before the plan started | 'Employees paid $5,000 or more in 2025' when the plan started in 2026 | Prefilled, editable |
| Year numbers for each credit | Plan start year | Stated: 'This is the plan's 2nd year - the credit is 100%' |
| Plan start year next season | This year's answers | Carried forward to the 2027 return |

## Input speed

- Typical user: A sole proprietor with 3 employees whose SIMPLE IRA started in 2025, paying setup fees and matching contributions
- Today: Estimate: 1 gate, 2 dropdowns for the business, 1 count, 4 section yes/no, 2 year dropdowns, 3 numbers for setup costs, 1 pension yes/no, 3 employee cards (3 amounts, 3 radio clicks, 2 'Add' clicks) - about 16 clicks, 7 typed fields, 3 screens scrolled
- After: Estimate: 1 gate, business preselected, 1 year typed, 1 count, 2 ticks, 3 numbers, 1 yes/no, 3 table rows - about 5 clicks, 8 typed fields, 1.5 screens
- Biggest saving: One plan-start year instead of three year dropdowns; four section gates replaced by one tick list; an employee table instead of cards.

## Quick wins

- Reword the gate as a fact; cut the intro to one sentence.
- Remove '(Part ...)' and '(line ...)' from titles and labels.
- Style the two notes and the credit summary with the shared note style.
- Say why the credit is $0 (pension plan, over 100 employees, year past the limit) next to the answer.
- Preselect the business when there is only one.

## Bigger changes

- List the form only for people with a business or farm.
- One tick list for the four credits instead of four gated cards.
- One plan-start year; year numbers computed.
- Employee table with running total.
- Shared 'business credits' opening (which business, employees) across Forms 8881, 8941, 8826 and the others.

## Questions for the owner

- May the form ask 'What year did the plan start?' and work out the credit year? The IRS lets an employer elect the year before the plan became effective as the first credit year, so one extra question would be needed for that case.
- Should business-only credits like this one leave the main Deductions list and live under Business income for people who have a business?

## Possible defects

- pointer-note and auto-answer-note have no style in this component, so three notes render at body size (seen in expanded.t2.png for two; the credit summary line from code).
- Defined benefit plan = Yes leaves the plan-year dropdown and employee cards open with no message (seen in expanded.t2.png).
- The per-employee wage question is pre-answered No (EMPLOYEE() sets wagesOver105k: false) - from code.
- Help source constant says 'Instructions for Form 8881 (Rev. December 2026)' while the header comment cites Rev. December 2025 - one of them is wrong (data/small-employer-plan-credit-help.ts:11-12).
- The 'missing answers' message is built by lower-casing labels, giving phrases like 'which year of the startup costs credit' and 'employees paid $5,000 or more in the year before the first credit year (line a)' (:447-448, from code).

## Suggestions for the standard

- A rule for 'pick several of N sub-topics': one tick list, not N cards each with a yes/no.
- A rule for long repeated simple rows (employees, receipts): table rows, not cards, when a row has 3 or fewer fields.
- A rule that a computed $0 must always say why.
- A rule for forms that only apply to business owners: listed only when a business exists.

## Tax wording to verify

- 'Started in 2022 or later' in my gate is a simplification of the credit windows (3 years for setup costs, 5 for contributions, 3 for automatic enrollment and military spouses, each counted from its own start); the exact wording must be checked against the Form 8881 instructions.
- First credit year can be elected as the year before the plan became effective - a plain 'what year did the plan start' loses that election unless a follow-up is kept.
- 'Highly compensated employee' has a legal definition (ownership and pay tests); the label must point to help rather than paraphrase it.
- Employee counts differ by credit ($5,000 of pay here; full-time equivalents on Form 8941; full-time employees on Form 8826) - a shared employee block must keep the separate definitions.
- The $110,000 wage limit is quoted from the screen; I did not check it against the IRS text for 2026.

## Not checked

- The bottom third of the expanded page (credit summary and action bar) was read from code and metrics, not viewed.
- Help popups not opened; full help text read only in part.
- yamls/8881-small-employer-plan-credit-*.yaml not compared.
- Behaviour with a business entered (the capture account had none, so 'Which business' was not seen).
- Word count is an estimate from 2,272 measured characters.

