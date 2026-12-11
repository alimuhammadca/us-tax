# Lump-sum distributions

- Tab: taxpayer | Section: Incomes | Form id: `lump-sum-distribution-taxpayer`
- Component: `us-tax-ui/src/app/forms/form-lump-sum-distribution.component.ts:110`
- Spouse copy: `lump-sum-distribution-spouse` - Same component with person='spouse'; wording switches to 'your spouse'. No structural difference (default screenshot only).
- Purpose: If you received a whole retirement-plan balance in one year, and the person whose plan it was was born before January 2, 1936, you can choose an older, often cheaper way of taxing it.
- Who needs it: Only people born before January 2, 1936 (age 90+ in 2026) or the beneficiaries of such a person's plan - very rare, and shrinking every year.
- Proposed name: **Lump sum from a retirement plan (born before 1936)** - A whole plan balance paid in one year, when the plan belonged to someone born before January 2, 1936.
- Placement: move under Pension withdrawals as a follow-up on a qualifying Form 1099-R (or keep a sidebar item only when the hide rule lets it show) - reason: it is an alternative way to tax one pension statement, for a tiny group.

## Scores (1 poor - 5 good)

| Area | Score | Why |
|---|---|---|
| layout | 3 | Shared cards and radios; 460 px money boxes, a full-width red 'Remove this participant's distribution' button beside a name box, tab pills used nowhere else, a 761-character bullet list inside the card. |
| language | 2 | The subtitle explains the idea well; the gate, section titles and choices are the form's own names ('Form 4972', 'Part I', 'Part II: tax the capital gain part (box 3) at 20%?', 'QDRO', 'net unrealized appreciation'). |
| sections | 3 | Four steps in the form's order, reasonable; the 'participant' selector comes before the user knows what a participant is. |
| flow | 2 | Asks whether the user wants the form before establishing whether they can use it; the one fact that rules out almost everyone (born before 1936) is question 3/4 of the third section. |
| speed | 3 | Reads the Form 1099-R boxes (good) so only ~10 Yes/No answers are needed; but eligibility answers the app could give are asked. |
| relevance | 1 | Shown to every household although the date of birth on file rules out nearly everyone except beneficiaries; a 1990-born user gets the full form with only an amber line. |
| consistency | 3 | Shared pattern mostly; unique tab pills, line-numbered questions, guidance and blockers both in amber. |

## Today

The gate asks for a form by number: 'Do you want to use Form 4972 (Tax on Lump-Sum Distributions) for a lump-sum distribution from a retirement plan?' in a section titled 'Form 4972'. After Yes four boxes open: 'Each participant's distribution' (pill tabs 'First distribution | Participant 2 | Add another participant's distribution'), 'The Form 1099-R', 'Who can use Form 4972 (Part I)' with eight Yes/No questions numbered like the form's lines (1, 2, 3, 4, 5a, 5b ...) and a six-bullet list of exclusions, and 'How the tax is figured' ('Part II: tax the capital gain part (box 3) at 20%?'). The screen reads the date of birth and says in amber 'Your date of birth on Identification is 1990-01-01, not before January 2, 1936, so line 4 can't be Yes for you.' - but still shows everything.

| Section | Opens when | Questions | Remark |
|---|---|---|---|
| Form 4972 | always (gate inside) | 1 | section title is the form number; a hint appears when a Form 1099-R has code A |
| Each participant's distribution | gate Yes | 2 | tab pills + participant's name; unique pattern in the app |
| The Form 1099-R | gate Yes | 3 | picker of the person's Forms 1099-R; with none: 'No Form 1099-R (Distributions From Pensions, Annuities, Retirement or Profit-Sharing Plans, IRAs, Insurance Contracts, etc.) from a plan other than an IRA is entered with your SSN.' |
| Who can use Form 4972 (Part I) | gate Yes | 8 | questions keep the form's line numbers; for several, 'Yes' is the disqualifying answer and for others 'No' is |
| How the tax is figured | gate Yes | 2 | 'Part II' / 'Part III' choices; then 'Paid because the participant died' and 'Net unrealized appreciation' when they apply |

Counts: sections 5, questions default 1, questions all open 16, help icons 15, notes 5, words all open 565, height default px 856, height expanded px 2352, first question y px 366

## Findings

- **[High / relevance / effort M]** The whole form is offered to a person born in 1990; the screen itself knows it: 'Your date of birth on Identification is 1990-01-01, not before January 2, 1936, so line 4 can't be Yes for you.'
  - Evidence: screens/incomes/lump-sum-distribution-taxpayer.expanded.png y=1505 (tile .01 y=209); us-tax-ui/src/app/forms/form-lump-sum-distribution.component.ts dobTooLate
  - Recommendation: Open with the fact: 'This applies only if the plan belonged to someone born before January 2, 1936.' If the user was born later, ask only 'Did you receive the whole balance of a plan as the beneficiary of someone born before 1936?' - No ends the form. Hide the sidebar item unless age qualifies, a Form 1099-R has code A, or the user asks for it. (S5 S7)
- **[High / language / effort S]** Gate asks for a form by number: 'Do you want to use Form 4972 (Tax on Lump-Sum Distributions) for a lump-sum distribution from a retirement plan? *' under the heading 'Form 4972'.
  - Evidence: screens/incomes/lump-sum-distribution-taxpayer.expanded.png y=372-435
  - Recommendation: Ask the situation, not the form: 'Did you receive the whole balance of a retirement plan in 2026?' and let the app say whether the special tax can be used and what it saves. (S14 S20)
- **[High / flow / effort M]** Eligibility questions carry the form's numbering and mixed polarity: '2. Did you roll over any part of the distribution?' (Yes disqualifies), '4. Were you the plan participant who received this distribution, born before January 2, 1936, and a participant in the plan for at least 5 years ...?' (three facts in one), '5a. Did you use Form 4972 after 1986 for an earlier distribution from your own plan?' (Yes disqualifies), then unnumbered 'Is this distribution one of the kinds that can't use Form 4972 (listed below)?' with the list 150 px further down.
  - Evidence: screens/incomes/lump-sum-distribution-taxpayer.expanded.png y=1195-1690 (tile .01 y=0-690)
  - Recommendation: Drop the numbers; one fact per question; put the exclusions list directly under its question as tick boxes ('None of these'); say at once 'This can't use the special tax because ...' when an answer rules it out. (S11 S14 S23)
- **[Medium / prefill / effort S]** '4. ... born before January 2, 1936' and '3. ... beneficiary of a plan participant who was born before January 2, 1936' are asked although the user's date of birth is on Identification, and the rollover answer is on the Form 1099-R (code G) and on Pension withdrawals.
  - Evidence: us-tax-ui/src/app/forms/form-lump-sum-distribution.component.ts:65-81; dob check
  - Recommendation: Answer question 4's birth part from Identification; ask only the 5-year membership. Show the rollover fact from the statement. (S5 S8 S9)
- **[High / language / effort L]** 'Part II: tax the capital gain part (box 3) at 20%?' and 'Part III: use the 10-year tax option for the ordinary income part?' are presented as bare choices; the user has no way to know which is better. Warnings then explain: 'With neither part, Form 4972 figures nothing'.
  - Evidence: screens/incomes/lump-sum-distribution-taxpayer.expanded.png y=2040-2180 (tile .01 y=838-945)
  - Recommendation: Offer 'Let us pick the cheaper way' as the default and show the tax each way (the Combat pay screen already compares both ways); keep manual choice under 'Choose myself'. (S13 S18 S26)
- **[Medium / sections / effort M]** 'Each participant's distribution' uses tab-like pills 'First distribution | Participant 2 | Add another participant's distribution', a 'Participant's name' box and a wide red 'Remove this participant's distribution' button; the word 'participant' is never explained on screen. No other form uses tabs for repeated items.
  - Evidence: screens/incomes/lump-sum-distribution-taxpayer.expanded.png y=540-720
  - Recommendation: Standard repeated-item cards ('Lump sum 1 - from Dad's plan'), collapsed, Add at the bottom, Remove pill with confirmation; show the second card only on request. (S12 S24)
- **[Medium / language / effort S]** Empty state spells the form title in full: 'No Form 1099-R (Distributions From Pensions, Annuities, Retirement or Profit-Sharing Plans, IRAs, Insurance Contracts, etc.) from a plan other than an IRA is entered with your SSN. Enter it on Form 1099-R first.' - and the three money boxes below stay open with no statement to refer to.
  - Evidence: screens/incomes/lump-sum-distribution-taxpayer.expanded.png y=856-1050
  - Recommendation: 'Add your Form 1099-R first - this form reads its boxes.' with one button; hide the boxes until a statement is chosen. (S20 S21 S6)
- **[Medium / language / effort S]** A 761-character bullet list 'Distributions that can't use Form 4972 (Instructions for Form 4972): from a tax-sheltered annuity (section 403(b) plan) or an IRA ... to a 5% owner, subject to the section 72(m)(5)(A) penalty ...' sits at the foot of the card.
  - Evidence: screens/incomes/lump-sum-distribution-taxpayer.expanded.png y=1850-1990 (tile .01 y=549-690)
  - Recommendation: Turn into the tick list of the exclusions question, in plain words, with the rarer ones behind 'more'. (S21 S20)
- **[Low / layout / effort S]** Money boxes are 460 px (two-column grid) while sibling screens use 298 px; the percentage box shows '100%' as a placeholder that looks like a value.
  - Evidence: screens/incomes/lump-sum-distribution-taxpayer.expanded.png y=930-1050; metrics controlWidths 460 x4
  - Recommendation: Money 160 px, percent 96 px; a real default or an empty box. (S15 S18)
- **[Medium / validation / effort S]** Disqualifying answers are listed in an amber box 'Form 4972 can't be used, so the distribution stays on Form 1040 lines 5a and 5b:' (from code, not seen); the date-of-birth conflict is an amber line; neither stops the rest of the form from showing.
  - Evidence: us-tax-ui/src/app/forms/form-lump-sum-distribution.component.ts disqualifiers()
  - Recommendation: When ruled out, collapse the rest and say plainly: 'The special tax can't be used. Your lump sum is taxed with your other pension income - nothing more to do here.' (S23 S6)
- **[Medium / other / effort M]** Sidebar label 'Lump-sum distributions' sits apart from 'Pension withdrawals'; both read the same Forms 1099-R; the Pension form links here from its 'Less common situations'.
  - Evidence: shell.component.ts:1042
  - Recommendation: Reach it from the Pensions form (a row action on a Form 1099-R with code A or for a qualifying age) rather than as a sidebar item for all. (S7)

## Proposed form

1. **Does this apply?** - shown when: always
   - (user born before 01/02/1936) Did you receive the whole balance of a retirement plan in 2026?
   - (user born later) Did you receive, as a beneficiary, the whole balance of a plan that belonged to someone born before January 2, 1936?
   - _The birth fact is stated, not asked. No = one line 'Nothing to do here' and the form ends. A Form 1099-R with code A pre-suggests Yes with the payer's name._
2. **Which payout** - shown when: Yes
   - Which Form 1099-R shows it? (list with payer and amount; 'Add a Form 1099-R' when none)
   - Other Forms 1099-R for the same plan in 2026 (tick)
   - (beneficiary) Whose plan was it? (name)
   - _Boxes 1, 2a, 3, 6 shown read-only._
3. **Can it use the special tax?** - shown when: a statement is chosen
   - Was this everything the person had in all of that employer's plans of the same kind?
   - Did you move any of it into an IRA or another plan? (pre-answered from the statement code)
   - (own plan) Were you in the plan at least 5 years before 2026?
   - (beneficiary / court-order payee) Was the person in the plan at least 5 years? - not needed for a beneficiary after death
   - Has this special tax been used before for this person's plan (after 1986)?
   - Is it one of these? (tick list of excluded kinds, 'None of these')
   - _A disqualifying answer stops here with a plain result._
4. **How to tax it** - shown when: eligible
   - Let us choose the cheaper way (default) - shows tax each way after compute
   - or choose: 20% on the pre-1974 part (box 3) / 10-year method on the rest
5. **Less common (closed)** - shown when: eligible and user opens, or the statement shows the box
   - Annuity value included (box 8)
   - Your share if several people were paid (box 9a %)
   - After-tax contributions not yet recovered (only if boxes 2a and 5 are blank)
   - Paid because the person died: died before August 21, 1996? -> death benefit exclusion; federal estate tax on the lump sum
   - Employer shares: pay tax now on their growth (box 6)?
6. **Another person's lump sum** - shown when: after one is complete
   - Add another lump sum (for example the other parent's plan)
   - _Standard repeated cards, not tabs._

## Label rewrites

| Current | Proposed | Why |
|---|---|---|
| Do you want to use Form 4972 (Tax on Lump-Sum Distributions) for a lump-sum distribution from a retirement plan? | Did you receive the whole balance of a retirement plan in 2026 - your own, or as the beneficiary of someone born before January 2, 1936? | Asks the situation, not the form. |
| Form 4972 | Special tax on a lump sum | Section title. |
| Each participant's distribution | Whose plan was it? | 'Participant' is unexplained. |
| Form 1099-R the lump sum was paid on | Which Form 1099-R shows this lump sum? |  |
| 1. Was this a distribution of a plan participant's entire balance from all of an employer's qualified plans of one kind (pension, profit-sharing or stock bonus)? | Was this everything the person had in all of that employer's plans of the same kind (pension, profit-sharing or stock bonus)? |  |
| 2. Did you roll over any part of the distribution? | Did you move any of it into an IRA or another plan? |  |
| 4. Were you the plan participant who received this distribution, born before January 2, 1936, and a participant in the plan for at least 5 years before the year of the distribution? | Were you in this plan for at least 5 years before 2026? (shown only when it was your own plan and your date of birth qualifies) | Birth date comes from Identification. |
| 5a. Did you use Form 4972 after 1986 for an earlier distribution from your own plan? | Have you ever used this special tax before (any year after 1986) for your own plan? |  |
| Were you paid this as a spouse or former spouse of the participant, as an alternate payee under a qualified domestic relations order (QDRO)? | Was it paid to you as the spouse or former spouse under a court order dividing the plan (a QDRO)? |  |
| Part II: tax the capital gain part (box 3) at 20%? | Tax the part earned before 1974 (Form 1099-R box 3) at a flat 20%? | Says what box 3 is. |
| Part III: use the 10-year tax option for the ordinary income part? | Tax the rest as if it were received over 10 years (using 1986 rates)? |  |
| Current actuarial value of an annuity (box 8a) - if any | Value of an annuity that was part of the payout (Form 1099-R box 8) - if any |  |
| Include the net unrealized appreciation (box 6) in income for 2026? | Pay tax now on the growth in employer shares you received (Form 1099-R box 6)? | Plain words for 'net unrealized appreciation'. |

## Notes and help

| Current | Action | Proposed |
|---|---|---|
| If you got a whole retirement-plan balance in one year and the plan participant was born before January 2, 1936, the tax on it can be figured separately on Form 4972 (Tax on Lump-Sum Distributions), which may cost less than taxing it with the rest of the income. Choose the Form ... | shorten | For a whole plan balance paid in one year, when the person whose plan it was was born before January 2, 1936. The tax can be worked out separately, which may cost less. |
| One Form 4972 for each plan participant whose lump sum you received - for example as the beneficiary of both parents. The questions below are for the one chosen here. | shorten | Received lump sums from more than one person's plan (for example both parents)? Add each one. |
| No Form 1099-R (Distributions From Pensions, Annuities, Retirement or Profit-Sharing Plans, IRAs, Insurance Contracts, etc.) from a plan other than an IRA is entered with your SSN. Enter it on Form 1099-R first. | shorten | Add your Form 1099-R first - this form reads its boxes. |
| Distributions that can't use Form 4972 (Instructions for Form 4972): from a tax-sheltered annuity (section 403(b) plan) or an IRA; from a plan where an earlier distribution to the participant ... was rolled over tax free ... | merge | Becomes the tick list under 'Is it one of these?' in plain words. |
| Your date of birth on Identification is 1990-01-01, not before January 2, 1936, so line 4 can't be Yes for you. | shorten | You were born after January 1, 1936, so this works only for a plan you inherited. (date as MM/DD/YYYY) |

## Hide when not relevant

| What | Hide when | The app already knows from |
|---|---|---|
| Whole form in the sidebar | person born on or after January 2, 1936 AND no Form 1099-R with code A AND not chosen in 'Select tax scenarios' | Identification date of birth (already read: dobTooLate); Form 1099-R box 7 codes (codeARows already built) |
| Own-plan eligibility questions (4, 5a) | person born on or after January 2, 1936 | Identification date of birth |
| Rollover question | the chosen Form 1099-R has no rollover code and Pension withdrawals says no rollover | Form 1099-R box 7; pension form hadPensionRollover |
| Money boxes of 'The Form 1099-R' | no statement chosen | selectedStatementId |
| Everything after eligibility | a disqualifying answer exists | disqualifiers() already computed |
| Net unrealized appreciation | box 6 is empty | already done |
| Death questions | not paid as a beneficiary | answer to 'whose plan' |

## Ask once

| Question | Also asked on | Should live on |
|---|---|---|
| Did you roll over any part of the distribution | Pension withdrawals ('Rollovers'); Form 1099-R code G | Form 1099-R / Pension form; shown here read-only |
| Born before January 2, 1936 | Identification (date of birth) | Identification |
| After-tax contributions not yet recovered | Pension withdrawals (cost basis) | Pension form; this form reads it |
| Lump-sum special treatment mention | Pension withdrawals 'Less common situations' info line and 'Special notes' | This form, reached from the Pension form |

## Fill in for the user

| Field | From | How shown |
|---|---|---|
| Lump-sum amounts (boxes 1, 2a, 3, 6, 8, 9a) | the chosen Form 1099-R (boxes 1, 2a, 3, 6 already shown) | Read-only line with link; ask only what the statement lacks |
| Gate suggestion | Form 1099-R box 7 code A (already detected as a hint) | 'Your Form 1099-R from <payer> is marked as possibly eligible' |
| Birth-date test | Identification | Stated as a fact |
| Which method | both methods computed | Tax each way, cheaper one preselected |

## Input speed

- Typical user: A 62-year-old who inherited a parent's whole pension balance (parent born 1933), one Form 1099-R with code A
- Today: Estimate: gate + statement pick + 8 eligibility radios + 2 method radios + possibly 2 death questions = ~13 clicks, reading ~550 words including a legal bullet list, 2.5 windows
- After: Estimate: 1 confirm + statement pick + 5 radios, method chosen for them, 1.5 windows
- Biggest saving: Not showing the form at all to the 99% it cannot apply to, and choosing the cheaper method for those it does.

## Quick wins

- Reword the gate and the section title away from 'Form 4972'.
- Remove line numbers from the questions; split question 4.
- Hide the three money boxes until a Form 1099-R is chosen.
- Short empty-state text.
- Date of birth in MM/DD/YYYY in the message.

## Bigger changes

- Hide the form by date of birth / statement code.
- Stop-and-explain on the first disqualifying answer.
- 'Choose the cheaper way for me' with both results.
- Replace the tab pills with standard repeated cards.

## Questions for the owner

- May the sidebar item be hidden for people born after January 1, 1936 who have no code A Form 1099-R (they could still be beneficiaries - reachable via 'Select tax scenarios' or the Pension form)?
- May the app pick Part II / Part III for the user when both are allowed?

## Possible defects

- Money boxes of 'The Form 1099-R' stay visible when no Form 1099-R exists (screens/incomes/lump-sum-distribution-taxpayer.expanded.png y=900-1050).
- The date-of-birth conflict does not block Yes on question 4 - only an amber line; check whether compute rejects it.
- Question 5b is shown although question 3 could be No - 'If this was paid as a beneficiary:' is left to the reader (possibly intended).

## Suggestions for the standard

- A rule for 'choice between methods' questions: default to 'choose the better one for me' and show both results.
- A rule that questions never carry form line numbers as prefixes.
- A rule for eligibility checklists: stop at the first failing answer and say why.

## Tax wording to verify

- A beneficiary can use the form when the participant was born before January 2, 1936 regardless of the beneficiary's age; the 5-year participation rule does not apply to a payout after death - keep both in the logic.
- 'Part earned before 1974' for box 3 must match the Form 1099-R instructions (capital gain part of pre-1974 participation).
- The 10-year option uses 1986 single-filer rates - keep that in help, not as a promise of 'cheaper'.
- The exclusions tick list must keep every item in the Form 4972 instructions.
- An alternate payee under a QDRO is treated like the participant - wording must not lose that.

## Not checked

- Statement picker with data, other-Forms-1099-R tick list, disqualifier box, death and net-unrealized-appreciation sections, code A hint: from code, not seen (test account has no Form 1099-R).
- Help texts not read.
- Spouse copy: default state only.
- words_all_open is an estimate (captured characters / 6).

