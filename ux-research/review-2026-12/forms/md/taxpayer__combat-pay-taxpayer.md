# Combat pay

- Tab: taxpayer | Section: Incomes | Form id: `combat-pay-taxpayer`
- Component: `us-tax-ui/src/app/forms/form-combat-pay-taxpayer.component.ts:32`
- Spouse copy: `combat-pay-spouse` - A separate file (546 lines) with the same template structure; about 10 template lines differ (title label, 'your spouse' wording, form ids). The card sits 9 px lower. Each spouse chooses separately, which matches the IRS rule; one screen showing both choices would serve better.
- Purpose: If you were paid tax-free combat pay in the military, choose whether to count it as earnings for the earned income credit - it can make that credit bigger or smaller.
- Who needs it: Service members with nontaxable combat pay (Form W-2 box 12, code Q) who might get the earned income credit - very rare. Everyone else has nothing to do here.
- Proposed name: **Combat pay (shown only with W-2 code Q)** - Choose whether tax-free combat pay counts as earnings for your credits.
- Placement: move out of Incomes: it is a credit choice. Best as a step inside Earned income credit (and listed only with W-2 code Q); merge the two spouse screens into one on a joint return.

## Scores (1 poor - 5 good)

| Area | Score | Why |
|---|---|---|
| layout | 3 | Small and tidy; but Clear / Reset / Save are shown on a screen with no input, the empty-state text is 16 px (larger than body text elsewhere), and the card stretches full width. |
| language | 3 | Plain and honest about the trade-off; still 'election', 'Form W-2 (Wage and Tax Statement)', 'box 12 with code Q', 'Form 1040 (U.S. Individual Income Tax Return), line 1i'. |
| sections | 3 | One card; inside it (with data) four H4 titles of the same weight as the card title - headings used as steps. |
| flow | 4 | With data the order is right: what we found, what each choice does, choose. |
| speed | 4 | Best in the batch: the amount is read from the W-2 and the return is figured both ways so the user only confirms. |
| relevance | 1 | Listed for every household and both spouses although it applies only when a W-2 has code Q - the app knows. |
| consistency | 3 | Own classes (help-note, derived-field, mismatch-chip, details.definitions); a separate spouse file; title 'Combat pay election' differs from the sidebar 'Combat pay'. |

## Today

For anyone without combat pay on a W-2 the screen is a dead end: title 'Combat pay election', a two-line subtitle, a grey bar 'What do "combat pay" and "earned income" mean?', and one box 'Nontaxable combat pay' with a Clear button and the text 'No nontaxable combat pay was found on your Forms W-2 (Wage and Tax Statement). If you received nontaxable combat pay in 2026, check that it is entered in box 12 with code Q on the Form W-2, then come back to this screen.' - then Reset and Save with nothing to reset or save. With combat pay (from code, not seen) the box shows an 'IRS caution', the amount found, a both-ways comparison of the credits, and one Yes/No: 'Count your nontaxable combat pay as earned income for the earned income credit?' with a 'Heads up' line if the pick differs from the comparison.

| Section | Opens when | Questions | Remark |
|---|---|---|---|
| Nontaxable combat pay | always; content depends on W-2 box 12 code Q | 1 | empty-state paragraph for most users; with combat pay: caution, amount found, comparison panel, the choice (four H4 headings inside one card) |

Counts: sections 1, questions default 0, questions all open 0, help icons 0, notes 1, words all open 93, height default px 856, height expanded px 856, first question y px 0

## Findings

- **[High / relevance / effort S]** The screen is in every user's Incomes list (and the spouse's) but shows only 'No nontaxable combat pay was found on your Forms W-2 (Wage and Tax Statement). ...' unless a W-2 has box 12 code Q.
  - Evidence: screens/incomes/combat-pay-taxpayer.default.png y=445-470; us-tax-ui/src/app/forms/form-combat-pay-taxpayer.component.ts hasCombatPay()
  - Recommendation: List the screen only when a Form W-2 for that person has code Q. For others, nothing - the W-2 screen can carry a one-line pointer when code Q is typed. (S5 S7)
- **[Medium / layout / effort S]** Reset and Save, and a 'Clear' pill in the card, are shown although the page has no input.
  - Evidence: screens/incomes/combat-pay-taxpayer.default.png y=407, 578
  - Recommendation: No action buttons on an empty state; a single 'Back' or nothing. (S4 S10 S24)
- **[Medium / speed / effort M]** Good pattern worth copying: 'We figure the whole return both ways, once with Yes and once with No. Use the larger combined credit total as a guide for the choice below.' and 'Heads up: the comparison above recommended Yes (+$1,240), but you picked No.' (from code, not seen)
  - Evidence: us-tax-ui/src/app/forms/form-combat-pay-taxpayer.component.ts:88-131
  - Recommendation: Go one step further: preselect the better answer ('We chose Yes because it adds $1,240 to your credit - change'). Reuse for other either/or choices (lump-sum methods, standard vs itemized). (S13 S18 S26)
- **[Low / language / effort S]** Title 'Combat pay election (E2E)' vs sidebar 'Combat pay'; the help line reads 'Yes counts all of it for the earned income credit only, and puts the amount on Form 1040 (U.S. Individual Income Tax Return), line 1i.'
  - Evidence: screens/incomes/combat-pay-taxpayer.default.png y=196; us-tax-ui/src/app/forms/form-combat-pay-taxpayer.component.ts:103
  - Recommendation: Same name in both places; drop the form title in brackets and the line number from the on-screen text. (S1 S20)
- **[Low / sections / effort S]** With combat pay the single card holds four H4 section titles ('What we found on your Forms W-2', 'See how each choice affects the credits', 'The choice') at the card-title size. (from code, not seen)
  - Evidence: us-tax-ui/src/app/forms/form-combat-pay-taxpayer.component.ts:72-95
  - Recommendation: Plain small sub-headings; the choice visually strongest. (S10)
- **[Low / layout / effort S]** Grey disclosure bar 'What do "combat pay" and "earned income" mean?' sits above the card for everyone, including users with no combat pay.
  - Evidence: screens/incomes/combat-pay-taxpayer.default.png y=339
  - Recommendation: Move the two definitions into the help of the question; show only when there is a question. (S21)
- **[Medium / consistency / effort M]** The Child and dependent care form asks for a second, separate amount: 'Your nontaxable combat pay to count for the credit only (Form W-2 box 12 code Q)' - a different election about the same pay, on a different screen, typed by hand.
  - Evidence: us-tax-ui/src/app/forms/form-combat-pay-taxpayer.component.ts vs form-childcare-expenses.component.html (combatPayCreditOnlyTaxpayer)
  - Recommendation: Hold both choices on this screen as two Yes/No lines ('for the earned income credit', 'for the child and dependent care credit'), each with its effect shown. (S8)
- **[Medium / validation / effort M]** The IRS allows the election only for all of a person's combat pay; the label says 'Yes counts all of it' - good. A joint return lets each spouse choose separately; the two screens do not show each other's choice or the combined effect (comparison runs per screen).
  - Evidence: us-tax-ui/src/app/forms/form-combat-pay-taxpayer.component.ts eic-comparison-panel formId
  - Recommendation: On a joint return show both spouses' choices together with the four combinations compared. (S13)

## Proposed form

1. **From your W-2** - shown when: a Form W-2 for this person has box 12 code Q (otherwise the screen is not listed)
   - (read-only) Tax-free combat pay: $X - from <employer> W-2, box 12 code Q - change on the W-2
2. **What each choice does** - shown when: step 1
   - (read-only table) Count it: earned income credit $A, total refund $B / Do not count it: earned income credit $C, total refund $D
   - _Figured automatically; 'Run again' after other changes._
3. **Your choice** - shown when: step 2
   - Count your tax-free combat pay as earnings for the earned income credit? (Yes / No) - preselected to the better result with the reason shown
   - (when Form 2441 is on the return) Count it for the child and dependent care credit too? (Yes / No)
   - _Joint return: the spouse's line appears on the same page when the spouse also has code Q._
4. **Save** - shown when: step 3
   - Save and continue
   - _No Reset/Clear on a one-question page._

## Label rewrites

| Current | Proposed | Why |
|---|---|---|
| Combat pay election | Combat pay and the earned income credit | Matches what is being decided; no 'election'. |
| Count your nontaxable combat pay as earned income for the earned income credit? | Count your tax-free combat pay as earnings when working out your earned income credit? |  |
| Nontaxable combat pay | Tax-free combat pay on your W-2 |  |
| What we found on your Forms W-2 | From your W-2 |  |
| See how each choice affects the credits | What each choice does to your credits |  |
| The choice | Your choice |  |

## Notes and help

| Current | Action | Proposed |
|---|---|---|
| Nontaxable combat pay isn't taxed. Tell us whether to count your 2026 nontaxable combat pay as earned income for the earned income credit, which can make that credit larger or smaller. The pay stays nontaxable either way. | keep | Combat pay is tax-free. You can choose to count it as earnings for the earned income credit, which can raise or lower that credit. It stays tax-free either way. |
| No nontaxable combat pay was found on your Forms W-2 (Wage and Tax Statement). If you received nontaxable combat pay in 2026, check that it is entered in box 12 with code Q on the Form W-2, then come back to this screen. | shorten | (screen hidden) - if shown: 'No combat pay on your W-2 (box 12, code Q), so there is nothing to choose.' |
| IRS caution: counting nontaxable combat pay may increase or decrease the earned income credit, so figure the credit with and without it before choosing. The comparison below does that. The additional child tax credit doesn't change: it always counts all nontaxable combat pay. | shorten | Counting it can raise or lower the credit - we work it out both ways below. (Child tax credit detail to help.) |
| Yes counts all of it for the earned income credit only, and puts the amount on Form 1040 (U.S. Individual Income Tax Return), line 1i. It doesn't make the pay taxable and doesn't change wages or adjusted gross income. | shorten | Yes counts all of it, for this credit only. It does not make the pay taxable. |
| Heads up: the comparison above recommended Yes (+$...), but you picked No. You can keep this choice if you have a reason, or change it. | keep |  |

## Hide when not relevant

| What | Hide when | The app already knows from |
|---|---|---|
| Whole screen (sidebar item), each spouse separately | no Form W-2 with box 12 code Q for that person | Statements: Form W-2 box 12 (hasCombatPay() already reads it) |
| The earned-income-credit question | the return cannot get the earned income credit either way (for example investment income over the limit, or married filing separately without the exception) | compute result of the comparison panel |
| Dependent-care line | no Form 2441 on the return | childcare-expenses form |
| Definitions bar | empty state | - |

## Ask once

| Question | Also asked on | Should live on |
|---|---|---|
| Combat pay amount | Form W-2 box 12 code Q (statement); Child and dependent care ('nontaxable combat pay to count for the credit only' typed by hand) | Form W-2; both elections on this screen |
| Earned income credit eligibility facts | Earned income credit form | Earned income credit form; this screen only shows the effect |

## Fill in for the user

| Field | From | How shown |
|---|---|---|
| Combat pay amount | Form W-2 box 12 code Q (already done) | Read-only with source and link |
| The choice | both-ways comparison (already computed) | Preselected better option with the dollar difference |
| Spouse's choice | spouse's W-2 code Q | Same page on a joint return |

## Input speed

- Typical user: A service member with code Q on the W-2 and two children
- Today: Estimate: wait for the comparison, 1 radio click, Save - 2 clicks, 1 window; a non-military user: a dead-end page to read
- After: Estimate: 1 click (Save) when the preselected choice is kept; non-military users never see the page
- Biggest saving: Hiding the screen for everyone without code Q.

## Quick wins

- List the screen only when a W-2 has code Q.
- Remove Clear / Reset / Save from the empty state.
- Same title in sidebar and page.
- Drop '(U.S. Individual Income Tax Return), line 1i' from on-screen text.

## Bigger changes

- Preselect the better choice.
- Both spouses and the dependent-care election on one page.
- Fold into Earned income credit.
- One component for both spouses.

## Questions for the owner

- May the app preselect the better answer (the user can still change it)?
- Should the dependent-care 'credit only' combat pay amount move here as a Yes/No instead of a typed amount on the care form?

## Possible defects

- Empty-state screen offers Save and Reset with nothing to save.
- Two near-identical component files (taxpayer / spouse) - risk of drift (10 template lines already differ).
- The care form's separately typed combat pay amount can disagree with the W-2 amount shown here (not verified in compute).

## Suggestions for the standard

- A rule for empty states: when a form has nothing to ask, it is not listed; if reached, it shows one sentence and no action bar.
- Adopt the both-ways comparison as a standard pattern for either/or tax choices.

## Tax wording to verify

- The election is all-or-nothing per person ('all of it') and each spouse may choose separately - keep.
- Counting combat pay does not make it taxable and does not change adjusted gross income - keep that reassurance.
- The additional child tax credit always counts combat pay - keep in help so users do not think the choice affects it.
- 'Tax-free combat pay' must mean the nontaxable combat pay shown in W-2 box 12 code Q, not all military pay.

## Not checked

- Everything shown with combat pay (caution, amount, comparison panel, choice, mismatch line): from code, not seen - the capture could not open it (no W-2 with code Q).
- eic-comparison-panel component not read.
- Help texts not read.
- Spouse file compared by diff of the template only.
- words_all_open is an estimate (captured characters / 6) for the empty state.

