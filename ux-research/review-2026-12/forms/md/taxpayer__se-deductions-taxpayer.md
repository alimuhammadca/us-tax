# Self-employed health insurance and retirement plans

- Tab: taxpayer | Section: Deductions | Form id: `se-deductions-taxpayer`
- Component: `C:/us-tax/us-tax-ui/src/app/forms/form-se-deductions.component.ts:80`
- Spouse copy: `se-deductions-spouse` - Same component; wording switches to 'your spouse' (gate, S corporation question, 'Long-term care premiums for your spouse', months label 'their employer or their spouse's employer'); the long-term care row label names the Family Head as the other person; links go to the spouse's Business income / Farm income. Spouse screenshot (default state) not opened; from code.
- Purpose: If you work for yourself: enter the health insurance you paid and what you put into a self-employed retirement plan, so both can lower your taxable income.
- Who needs it: Self-employed people (sole proprietors, farmers, partners, and owners of more than 2% of an S corporation) who paid their own health insurance or contributed to a SEP, SIMPLE or solo 401(k). Occasional - common among the self-employed, irrelevant to employees.
- Proposed name: **Self-employed: health insurance and retirement** - If you work for yourself, enter the health insurance you paid and what you put into your own retirement plan.
- Placement: stay in Deductions for now but link it from Business income and Farm income ('Next: your health insurance and retirement plan'); if a Business group is created, move it there; reason: it only makes sense after business income is entered.

## Scores (1 poor - 5 good)

| Area | Score | Why |
|---|---|---|
| layout | 3 | Tidy three-column grid and compact month grids, but the long-term care row has a Remove pill floating in the third column, selects and inputs differ in style, and there is no reading column. |
| language | 3 | Best sidebar name in the section and mostly plain labels, but the month labels are long and hard ('Months the employer of a dependent, or of a child under 27 at the end of 2026, offered a subsidized health plan'), and the last note is a puzzle. |
| sections | 3 | Three clear topic cards, but two unrelated deductions share one gate and one page, and the months card is a rule-check detached from the premiums it limits. |
| flow | 2 | Rare question first (S corporation); the 36 tick boxes are asked before anyone has said an employer plan existed; retirement last although it is the larger deduction for many. |
| speed | 3 | The common case is 1-3 amounts, but the user must read past the S corporation question, a list, and three month grids to be sure nothing else is needed. |
| relevance | 2 | Shown to every filer whether or not any self-employment income exists; the app knows this (the note links to Business income). |
| consistency | 3 | Shared frame, controls and confirmation on Clear; long-term care rows have no title, no row Clear and (from earlier finding) differ from the item-card pattern; link return label says 'Self-employed deductions' in one place and the full name in others. |

## Today

The screen opens with a two-line paragraph and a card 'Self-employed deductions' with one Yes/No that combines two topics: 'Did you pay health insurance through a business, or contribute to a self-employed retirement plan, for 2026?'. Yes opens three cards. 'Health insurance' starts with an S corporation question, then premium boxes (medical, Medicare, long-term care for you), a list of other people's long-term care premiums, and a Marketplace question. 'Months with an employer plan' shows three grids of twelve month tick boxes (36 boxes) with long labels. 'Retirement plans' has three amount boxes. Nothing on the screen shows the resulting deduction or the limit; the page is 1,879 px tall.

| Section | Opens when | Questions | Remark |
|---|---|---|---|
| Self-employed deductions | always | 1 | Card + Clear around one double-barrelled Yes/No; after Yes a note with links to Business income and Farm income. |
| Health insurance | Gate Yes | 11 | Opens with the S corporation question (rare) before the premium amount (common). |
| Months with an employer plan | Gate Yes | 3 | Three 12-month tick grids always open (36 tick boxes), 383 px. |
| Retirement plans | Gate Yes | 3 | Three amounts; shown even when the user came for health insurance only. |

Counts: sections 4, questions default 1, questions all open 18, help icons 15, notes 3, words all open 335, height default px 856, height expanded px 1879, first question y px 346

## Findings

- **[High / relevance / effort M]** The form is listed for every filer and asks 'Did you pay health insurance through a business, or contribute to a self-employed retirement plan, for 2026?' even when the return has no self-employment income. After Yes it says 'The limits come from the business income entered on Business income (Schedule C) and Farm income (Schedule F), or a partnership's Schedule K-1' - without saying whether any such income is there.
  - Evidence: shell.component.ts:1063-1064; component :97-101; tiles/forms/deductions_4/se-deductions-taxpayer.expanded.1.png y 446-463
  - Recommendation: Hide the form unless the person has business, farm, partnership or S corporation income; otherwise open with what the app knows: 'Your business profit so far: $41,200 (Business income)'. With no profit, say 'There is no business income yet, so nothing here can be deducted'. (S5, S7, S8)
- **[High / reveal / effort S]** 'Months with an employer plan' shows three grids of Jan-Dec tick boxes to everyone: 'Months you could have joined a subsidized health plan of your employer or your spouse's employer', 'Months the employer of a dependent, or of a child under 27 at the end of 2026, offered a subsidized health plan', 'Months any of those employers offered a subsidized plan with long-term care insurance'. Most self-employed people had no such offer.
  - Evidence: component :163-172; expanded.2.png y 0-230; metrics: 36 p-checkbox, section 383 px
  - Recommendation: Ask one yes/no first: 'In any month of 2026, could you have joined a health plan paid partly by an employer - yours, your spouse's, or a family member's?'. Only Yes opens the months; add 'All year' as one click. Ask the long-term care grid only when a long-term care premium was entered. (S6, S7)
- **[Medium / flow / effort S]** The first question in 'Health insurance' is 'Were the premiums paid by an S corporation in which you own more than 2%, and included in the Form W-2 wages from it?' - a rare case - before 'Medical, dental and vision premiums for the year'.
  - Evidence: component :109-124; expanded.1.png y 612-730
  - Recommendation: Premium amounts first. Ask the S corporation question only when the person has a Form W-2 and an S corporation K-1 on file, or put it under 'Less common'. (S7, S11)
- **[Medium / sections / effort S]** One gate covers two different deductions (health insurance; retirement plan contributions). A person with only a SEP contribution answers a question that begins 'Did you pay health insurance ...' and then sees 14 health questions before the box they need.
  - Evidence: gateQuestion :313-317; section order health, months, retirement
  - Recommendation: Replace the gate with two ticks: 'I paid for my own health insurance' / 'I put money into a self-employed retirement plan (SEP, SIMPLE, solo 401(k))'. Each opens its own section. (S5, S6)
- **[Medium / other / effort M]** No result anywhere. The subtitle says 'the deductible amounts are figured, limited by the business earnings' but the screen never shows the deduction, the limit, or that a contribution is over the limit. The retirement help says the return uses a $70,000 limit ('the 2025 figure, until the IRS publishes the 2026 one').
  - Evidence: seDeductionsSubtitle; data/se-deductions-help.ts retirement item; expanded.2.png (Retirement plans card has three boxes and nothing else)
  - Recommendation: Show 'Deduction so far: health insurance $..., retirement $...' and a plain line when a limit bites ('Only $8,300 of the $10,000 can be deducted because your business profit is $8,300'). (S13)
- **[Medium / language / effort S]** Closing note of the months card: 'Premiums for the months ticked are not deductible here. Enter the whole year's premiums above: we take the months not ticked (Medicare and long-term care premiums by their months, at an equal amount a month).' The bracket is unreadable, and it sits 600 px below the box it talks about.
  - Evidence: component :178-179; expanded.2.png y 240-270
  - Recommendation: Next to the premium box: 'Enter the full year. We leave out the months you could have had an employer's plan.' (S21)
- **[Medium / defect / effort S]** For a filer with no spouse the label reads 'Long-term care premiums paid for spouse or a dependent' (the word 'spouse' is the fallback name), and the 'Covered person' select offers 'spouse'. The Marketplace follow-up reads 'Share of the Marketplace premium for this business, if both of you are self-employed' with the placeholder 'Blank: half' - also shown with no spouse.
  - Evidence: component :134 (otherSpouseName), :374, :155-159; owner-names.service.ts:78 (fallback 'spouse'); expanded.1.png y 847 and y 1066-1118 (captured on a return with no spouse - the 'Add spouse' button is visible)
  - Recommendation: No spouse: label 'Long-term care premiums you paid for a dependent' and no spouse option; hide the share box unless both spouses have self-employment income. With a spouse use 'your spouse' / the name. (S7, S20)
- **[Medium / prefill / effort M]** 'Was the plan bought through the Health Insurance Marketplace (Form 1095-A)?' is asked although a Form 1095-A statement, when uploaded, answers it; 'Medicare premiums (Part B, Part D, Medigap)' is typed although Form SSA-1099 shows the Part B and D premiums deducted from benefits.
  - Evidence: component :150-151, :127; statements exist for Form 1095-A and SSA-1099 (CLAUDE.md lists both)
  - Recommendation: Answer the Marketplace question from a Form 1095-A on file ('We see a Form 1095-A - change'); offer the Medicare premium amounts from Form SSA-1099. (S5, S9, S26)
- **[Low / consistency / effort S]** Long-term care rows: 'Covered person' select, 'Premiums paid' box and a red 'Remove' pill in the third grid column, vertically centred on the input; no row title, no confirmation seen in the template for this row's Remove. The heading above them is a label with a help icon but no input.
  - Evidence: component :133-147; expanded.1.png y 847-962
  - Recommendation: Standard repeated-row pattern with a titled row ('Long-term care - <name>') and Remove in the standard place. (S12)
- **[Low / layout / effort S]** Three amounts in a row have labels of different length, so 'Medical, dental and vision premiums for the year' wraps and pushes its box 17 px lower than its neighbours; same in 'Retirement plans' ('Other qualified plan (solo 401(k), defined benefit)').
  - Evidence: expanded.1.png y 674-745; expanded.2.png y 413-485
  - Recommendation: One question per line in a reading column, money boxes 160 px. (S2, S15)
- **[Low / language / effort S]** Page title, first card and link label disagree: title 'Self-employed health insurance and retirement plans (E2E)', card 'Self-employed deductions', return label on the Statements link 'Self-employed deductions'. The S corporation path says 'Enter the S corporation's Form W-2 under Statements first.'
  - Evidence: component :85, :92, :121
  - Recommendation: One name; the W-2 hint should offer the action ('Add the Form W-2') rather than send the user away. (S1, S20)

## Proposed form

1. **What applies** - shown when: The person has business, farm, partnership or S corporation income (otherwise the form is not listed)
   - Which of these did you do for 2026? Paid for your own health insurance / Put money into a self-employed retirement plan
   - _Shows 'Your business profit so far: $...' with a link. Neither ticked = done._
2. **Health insurance you paid** - shown when: Health ticked
   - Health, dental and vision insurance you paid in 2026
   - Medicare premiums you paid (offered from Form SSA-1099)
   - Long-term care insurance for you
   - Did you pay long-term care insurance for someone else in the family? -> who, amount (rows)
   - _Money boxes one per line; long-term care limit by age applied silently, with the counted amount shown._
3. **Employer plans** - shown when: Health ticked
   - In any month of 2026 could you have joined a health plan paid partly by an employer - yours, your spouse's or a family member's?
   - Yes -> Which months? (All year / pick months)
   - Yes and months are some but not all -> Did you pay the same amount every month? -> premiums for the other months
   - _One month grid by default; the dependent-employer and long-term care grids only when they can differ (a dependent exists; a long-term care premium was entered)._
4. **Retirement plan** - shown when: Retirement ticked
   - Paid into your SEP-IRA
   - Paid into your SIMPLE IRA
   - Solo 401(k) or other plan for your business
   - _Result line per plan when a limit applies._
5. **Less common** - shown when: Closed disclosure (opened automatically when the app knows it applies)
   - Did an S corporation you own more than 2% of pay the premiums and add them to your Form W-2 pay? -> which Form W-2
   - Marketplace plan? (answered from Form 1095-A when on file) -> share for this business when both spouses are self-employed
   - Part paid under the public safety officer exclusion (only when that election exists on Pension withdrawals)
6. **Result** - shown when: Any amount entered
   - _'Deduction so far: health insurance $..., retirement $...' in the sticky footer with Back / Save / Save and continue._

## Label rewrites

| Current | Proposed | Why |
|---|---|---|
| Did you pay health insurance through a business, or contribute to a self-employed retirement plan, for 2026? | Which of these did you do for 2026? [ ] Paid for your own health insurance  [ ] Put money into a self-employed retirement plan (SEP, SIMPLE, solo 401(k)) | Two topics in one yes/no; ticks open only what applies. |
| Were the premiums paid by an S corporation in which you own more than 2%, and included in the Form W-2 wages from it? | Did an S corporation you own more than 2% of pay the premiums and add them to your Form W-2 pay? | Shorter; 'your pay' instead of 'wages from it'. |
| Medical, dental and vision premiums for the year | Health, dental and vision insurance you paid in 2026 | Says who paid and which year. |
| Medicare premiums (Part B, Part D, Medigap) | Medicare premiums you paid (Part B, Part D, Medigap) | Consistent verb; can be offered from Form SSA-1099. |
| Long-term care premiums paid for spouse or a dependent | Long-term care insurance you paid for your spouse or a dependent (no spouse: '... for a dependent') | Bare 'spouse' leak; adapt to the household. |
| Covered person | Who is insured? | Plain question. |
| Was the plan bought through the Health Insurance Marketplace (Form 1095-A)? | Did you buy the plan through HealthCare.gov or a state Marketplace? (You get Form 1095-A.) | Names what people know. |
| Share of the Marketplace premium for this business, if both of you are self-employed | You are both self-employed: what share of the Marketplace premium belongs to your business? (blank = half) | Condition first; explains the default in words, not as a placeholder. |
| Months you could have joined a subsidized health plan of your employer or your spouse's employer | In which months could you have joined a health plan paid partly by an employer (yours or your spouse's)? | 'Subsidized' explained. |
| Months the employer of a dependent, or of a child under 27 at the end of 2026, offered a subsidized health plan | In which months could you have joined a plan from the employer of your dependent or of your child under 27? | Subject first; shorter. |
| Was the medical premium the same every month? | Did you pay the same amount every month? | Plain. |
| Other qualified plan (solo 401(k), defined benefit) | Solo 401(k) or other plan for your business | 'Qualified plan' is jargon. |
| SEP-IRA contribution | Paid into your SEP-IRA for 2026 | Makes clear it is for the tax year, including amounts paid by the filing deadline (wording to verify). |

## Notes and help

| Current | Action | Proposed |
|---|---|---|
| If you had self-employment income in 2026, the health insurance you paid through the business and the contributions to a self-employed retirement plan reduce your income. Enter what was paid; the deductible amounts are figured, limited by the business earnings. | shorten | If you work for yourself, your own health insurance and retirement plan payments can lower your taxable income. Enter what you paid; we work out how much counts. |
| The limits come from the business income entered on Business income (Schedule C) and Farm income (Schedule F), or a partnership's Schedule K-1. | merge | Your business profit so far: $41,200 (from Business income - change). The deduction cannot be more than this. |
| Premiums for the months ticked are not deductible here. Enter the whole year's premiums above: we take the months not ticked (Medicare and long-term care premiums by their months, at an equal amount a month). | shorten | Enter the full year's premiums. We leave out the months you ticked. |
| Enter the S corporation's Form W-2 under Statements first. | keep | We need the Form W-2 from the S corporation. Add it now (link), then come back here. |
| Help 'Self-employed retirement plans': ... the annual additions limit (the return uses $70,000, the 2025 figure, until the IRS publishes the 2026 one) ... | shorten | Enter what you paid into each plan for 2026. We limit the deduction to what the rules allow for your profit. Example: with $50,000 profit a SEP deduction is at most about $9,300. |

## Hide when not relevant

| What | Hide when | The app already knows from |
|---|---|---|
| The whole form (each tab) | That person has no business income, no farm income, no partnership K-1 with self-employment earnings and no more-than-2% S corporation W-2 | business-income-<person>, farm-income-<person> forms (the form already links to them); K-1 and W-2 statement entries (ownW2s already loaded) |
| S corporation question | No Form W-2 on file for this person | ownW2s (already loaded in ngOnInit) |
| Spouse option and 'both of you' share box | No spouse / spouse has no self-employment | filing-status; spouse business forms |
| Month grids | 'Could you have joined an employer plan?' is No | new yes/no on this form |
| Dependent-employer month grid | No dependents and no child under 27 on the return | dependents list |
| Long-term care employer-plan grid | No long-term care premium entered | seLongTermCarePremiums / rows on this form |
| Public safety officer box | No such election (already done via psoElection) | pension form electsPsoPremiumExclusion |

## Ask once

| Question | Also asked on | Should live on |
|---|---|---|
| Marketplace plan (Form 1095-A) | Premium tax credit (Form 8962) gate; Form 1095-A statement | The Form 1095-A statement on file |
| Health insurance premiums paid | Standard or itemized deductions - medical expenses (not checked whether the app carries the non-deductible remainder there) | This form for the self-employed part; the medical section should show what was already used here |
| Medicare premiums | Form SSA-1099 statement (premiums deducted from benefits) | The statement; offered here as a suggestion |

## Fill in for the user

| Field | From | How shown |
|---|---|---|
| Business profit (context line) | Business income / Farm income / K-1 on file | 'Your business profit so far: $...' read-only with link |
| Marketplace plan | Form 1095-A statement on file | 'We see a Form 1095-A - change' |
| Medicare premiums | Form SSA-1099 | Suggested amount with source named, editable |
| The S corporation's Form W-2 | The only Form W-2 on file when there is exactly one | Pre-selected |

## Input speed

- Typical user: A sole proprietor who paid their own health insurance all year and made one SEP-IRA contribution, with no employer plan available
- Today: Estimate: 1 gate click, 1 S corporation click, 2 typed amounts, 1 Marketplace click, reading 3 month-grid labels (about 45 words) to decide to skip them, about 2.3 windows of scrolling.
- After: Estimate: 2 ticks, 2 typed amounts, 1 'No' on the employer plan question, about 1 window.
- Biggest saving: One yes/no in place of three 12-month grids, and not showing the form to people who are not self-employed.

## Quick wins

- Put the premium amounts before the S corporation question.
- Add 'Could you have joined an employer's health plan in any month?' before the month grids.
- Fix the 'spouse' fallback in the long-term care label and options when there is no spouse.
- Rewrite the months note and move it next to the premium box.
- Use one name for the form in title, first card and link labels.

## Bigger changes

- Hide the form without self-employment income; show the profit it is limited by.
- Two ticks instead of one combined gate.
- Result line with the deduction and any limit.
- Answer the Marketplace question from Form 1095-A; offer Medicare premiums from Form SSA-1099.

## Questions for the owner

- Should this form become the last step of Business income / Farm income rather than a separate Deductions item?
- May the three month grids be reduced to one by default (the other two opened only when a dependent's employer or long-term care is involved)?

## Possible defects

- With no spouse on the return the label reads 'Long-term care premiums paid for spouse or a dependent' and 'spouse' is offered as a covered person; 'if both of you are self-employed' share box is shown (seen in se-deductions-taxpayer.expanded.1.png on a return with no spouse).
- Retirement help says the return uses the 2025 annual additions limit ($70,000) 'until the IRS publishes the 2026 one' - check whether the 2026 figure is now published and used.
- Link return label 'Self-employed deductions' differs from the form's name used on the other two links.
- The section heading 'Long-term care premiums paid for ...' is a <label> without a 'for' target (label not tied to a control).

## Suggestions for the standard

- A month-picker rule: ask 'any month?' first, offer 'All year', then the grid.
- A rule for forms limited by another form's amount: show that amount and its source at the top.
- A rule for combined gates: when a form holds two independent topics use ticks, not one yes/no.

## Tax wording to verify

- 'Could have joined' must keep the IRS meaning (eligible to participate in a subsidized employer plan, even if not enrolled); do not reduce it to 'had'.
- Retirement contributions for 2026 may be made up to the filing deadline; the proposed label wording must not imply calendar-year payment only.
- The example of a SEP limit in the proposed help (about 18.6% of net profit) is an approximation and must be recomputed before use.
- The S corporation path requires the premiums to be in box 1 of the Form W-2; keep 'added to your Form W-2 pay'.

## Not checked

- Spouse copy screenshot not opened.
- Help popups (11 items) read only in part; not seen rendered.
- Whether medical expenses on Standard or itemized deductions already exclude premiums used here.
- The 'premiums for the months not ticked' follow-up was read from code (it appears only with some months ticked; the capture ticked all 12).
- Word count is an estimate (rendered characters / 6); keyboard behaviour not tested; intake YAML not compared line by line.

