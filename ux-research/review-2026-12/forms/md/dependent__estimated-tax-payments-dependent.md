# Estimated tax payments

- Tab: dependent | Section: Applications (dependent tab) | Form id: `estimated-tax-payments-dependent`
- Component: `us-tax-ui/src/app/forms/form-estimated-tax-payments.component.ts:62 (template 62-222; dependent load 423-429)`
- Purpose: For tax payments sent to the IRS during 2026 in your dependent's name, so they count as tax already paid on the dependent's own return.
- Who needs it: A dependent with their own return and enough investment income that quarterly payments were made - rare. The 'When tax was withheld' part is very rare.
- Proposed name: **<name>'s tax payments (only with an own return)** - Quarterly payments sent to the IRS in Sample's name. Most children have none.
- Placement: merge into a single '<name>'s own tax return' area with the 2025 figures from the Dependent form; drop the one-item 'Applications' section from a dependent's tab.

## Scores (1 poor - 5 good)

| Area | Score | Why |
|---|---|---|
| layout | 2 | First box in the first window; four boxes stacked with two thirds of the row empty, then the same kind of data three per row; a sub-heading with a lone help icon at the far right. |
| language | 3 | Short labels with the child's name; but 'Paid for January 1 - March 31' reads as a payment date range, '(its line 36)', 'corrected 2025 return (Form 1040-X)', 'Count which withholding on the dates it was withheld?'. |
| sections | 3 | Three clear cards; the third is a penalty refinement that belongs with the penalty figures on the Dependent form. |
| flow | 2 | No gate: a parent whose child never paid estimated tax meets seven boxes and must work out that leaving all blank is the answer. |
| speed | 3 | Blank-and-save works (0 answers) but is not obvious; a real case is 4 amounts. |
| relevance | 1 | An estimated-tax screen for every child, own return or not; withholding-timing questions for a dependent; the related 2025 figures are on a different screen. |
| consistency | 3 | Shared look and date control; 'Add another payment' is a green text link where sibling screens use an outlined button; 'Remove' pill floats at the right with no card. |

## Today

Reuses the family-head component form-estimated-tax-payments with the dependent's id. The section-by-section analysis of the shared template is in the family-head file for the same component; this file concentrates on what differs for a dependent. Wording uses the child's name; the joint-payment and former-spouse cards are correctly absent. There is no opening question: three cards and seven boxes are open at once, 1,296 px. 'Payments for 2026' stacks four money boxes one per row ('Paid for January 1 - March 31' ...) with 645 px empty beside them, then 'Other payments' rows and a green text link 'Add another payment'. '2025 refund applied to 2026' has two boxes; 'When tax was withheld' asks 'Was most of Sample's 2026 tax withholding taken out early in the year?' and, on Yes, a three-option choice and four more money boxes laid three per row. It is the only item under 'Applications' on the dependent's tab.

| Section | Opens when | Questions | Remark |
|---|---|---|---|
| Payments for 2026 | always | 4 | 4 period boxes; date box appears beside a typed amount; 'Other payments' rows |
| 2025 refund applied to 2026 | always | 2 | '(its line 36)'; 'Form 1040-X' |
| When tax was withheld | always; follow-ups after Yes | 1 | 3-option choice + 4 money boxes |

Counts: sections 3, questions default 7, questions all open 15, help icons 13, notes 2, words all open 185, height default px 1296, height expanded px 1573, first question y px 400

## Findings

- **[High / relevance / effort S]** 'Estimated tax payments' is a permanent item (the only one under 'Applications') on every dependent's tab. Children almost never make estimated payments, and the screen opens with seven empty boxes and no question.
  - Evidence: dependent__estimated-tax-payments-dependent.default.png; us-tax-ui/src/app/shell/shell.component.ts:1188,1634
  - Recommendation: For a dependent start with one question - 'Did anyone send the IRS estimated tax payments in Sample's name for 2026?' - and list the screen only when the own return is on. (S5 S7)
- **[High / relevance / effort S]** This screen is for the dependent's OWN tax return, yet it is listed for every saved dependent - including one for whom no own return is being prepared. In the screenshots the sidebar's Tax Return section says 'Dependent is claimed on the parents' return' while this screen sits a few lines above it. Child's int. & dividends, which is for the parents' return, separately asks 'Were any estimated tax payments made for Sample for 2026 ...?'.
  - Evidence: us-tax-ui/src/app/shell/shell.component.ts:1583-1634 (dependent lists depend only on dependentId); screenshots: sidebar of any dependent__*.expanded.png
  - Recommendation: Show it only after the user has said <name> needs their own return (the app already has that fact); otherwise leave it out of the sidebar and checklist. (S7 S5)
- **[Medium / flow / effort S]** The opening question was removed for the family head by an owner decision (saved 'as worked out from the amounts'). That suits an adult who came here on purpose; on a dependent's tab the same blank grid gives no way to say 'none' and no sign that blank is fine.
  - Evidence: us-tax-ui/src/app/forms/form-estimated-tax-payments.component.ts:52 (comment: 'the opening "did you make any payments?" question removed')
  - Recommendation: Keep the family-head behaviour; add the one-line gate for dependents only, or a visible 'No payments were made' state. (S5 S24)
- **[Medium / layout / effort S]** Four money boxes are stacked one per row at 298 px with 645 px empty to their right (448 px of height for four numbers); further down four 'Withheld ...' boxes sit three per row plus one. 'Other payments' is a sub-heading with a help icon 900 px to its right and a 'Remove' pill floating at x=1271.
  - Evidence: screenshot y=384-665, 689-745, 1355; findings/visual_personal.md 'Estimated tax payments (dependent)'
  - Recommendation: Four period amounts in one row of four 160 px boxes with the date under each; same layout for the withheld amounts. (S2 S15 S19)
- **[Medium / language / effort S]** 'Paid for January 1 - March 31', 'Paid for April 1 - May 31', 'Paid for June 1 - August 31', 'Paid for September 1 - December 31' look like the dates the payment was made; they are the income periods, and the payments are due April 15, June 15, September 15 and January 15. A parent holding four payment confirmations dated by due date has to translate.
  - Evidence: us-tax-ui/src/app/forms/form-estimated-tax-payments.component.ts:81 (periods[i].months), :87 ('Date paid, if after {{ periods[i].due }}')
  - Recommendation: Label by what the parent has: '1st payment (due April 15, 2026)' ... '4th payment (due January 15, 2027)'. (S11 S14)
- **[Medium / sections / effort M]** The numbers for one job - the underpayment penalty on Sample's own return - are split over two screens: '2025 figures for Sample's underpayment penalty (Form 2210)' is on the Dependent form (Personal), while payments and 'When tax was withheld' are here (Applications).
  - Evidence: form-dependent.component.ts:360-378; us-tax-ui/src/app/forms/form-estimated-tax-payments.component.ts:193-220
  - Recommendation: One '<name>'s own tax return' area holding payments, last year's figures and the withholding-timing choice. (S10 S11)
- **[Medium / relevance / effort M]** 'When tax was withheld' ('Was most of Sample's 2026 tax withholding taken out early in the year?', then 'Count which withholding on the dates it was withheld?' with 'Wages (Forms W-2)' / 'Other withholding (Forms 1099-R, other Forms 1099, Forms W-2G)' / 'Both') is always open. It matters only when a penalty would be due, which the app can tell.
  - Evidence: screenshot y=1199-1390; us-tax-ui/src/app/forms/form-estimated-tax-payments.component.ts:195-217
  - Recommendation: Show only when the calculation finds an underpayment penalty on Sample's return, inside 'Less common situations'. (S6 S7)
- **[Low / prefill / effort M]** The family head's copy fills last year's refund applied ('Filled in from your 2025 return (line 36)') and lists Schedule K-1 (Form 1041) box 13 code A credits; the dependent's copy returns before both, so a child who is a trust beneficiary or whose 2025 return was prepared here gets neither.
  - Evidence: us-tax-ui/src/app/forms/form-estimated-tax-payments.component.ts:423-429 (early return for a dependent)
  - Recommendation: Same help for the dependent from the dependent's own 2025 return and own Schedules K-1. (S9 S26)
- **[Low / consistency / effort S]** 'Add another payment' is a green underlined text link; on Own children, Capital gain/loss and Additional deductions the add action is an outlined button ('Add a child', 'Add a sale'). The first 'Other payments' row is open by default with a Remove pill.
  - Evidence: screenshot y=781, 711
  - Recommendation: One add-row control; no empty repeated row until the user adds one. (S12)
- **[Medium / flow / effort M]** Buttons are 'Reset' (left) and 'Save' (right) only. There is no Back / Next on a dependent's tab, the bar is not sticky, and after Save nothing says what is next for this child.
  - Evidence: screenshot bottom bar; us-tax-ui/src/app/shell/shell.component.ts:2757-2758 (the dependent tab's order is the single screen 'dependent')
  - Recommendation: Same sticky footer as every other input form: Back / Save / Save and continue, following the dependent tab's own short list. (S4 S24)

## Proposed form

1. **Gate** - shown when: Sample's own return is on
   - Did anyone send the IRS estimated tax payments in Sample's name for 2026, or leave part of Sample's 2025 refund with the IRS? (Yes / No)
   - _No: saved as none; nothing else shown. Pre-answered Yes when amounts are already saved._
2. **Payments** - shown when: gate = Yes
   - 1st payment, due April 15, 2026 (money) - date paid if later
   - 2nd payment, due June 15, 2026
   - 3rd payment, due September 15, 2026
   - 4th payment, due January 15, 2027
   - (button) Add a payment made on another date -> date + amount
   - _One row of four 160 px boxes; 'Use $X for all four' shortcut (exists today). Running line: 'Total paid: $1,200'._
3. **2025 refund left with the IRS** - shown when: gate = Yes
   - Amount from Sample's 2025 return, Form 1040 line 36 (filled from Sample's 2025 return when the app has it)
   - _The corrected-return amount moves to 'Less common'._
4. **Less common situations** - shown when: closed disclosure
   - A corrected 2025 return (Form 1040-X) left a refund with the IRS -> amount, date
   - Only when Sample's return shows an underpayment penalty: Was most of the tax taken from Sample's pay early in the year? -> which withholding -> four amounts
   - Sample's 2025 figures for the penalty (moved here from the Dependent form)

## Label rewrites

| Current | Proposed | Why |
|---|---|---|
| Estimated tax payments (Sample) | Tax payments made for Sample during 2026 | Plain title. |
| Paid for January 1 - March 31 | 1st payment (due April 15, 2026) | Matches the payment record the parent holds. |
| Paid for September 1 - December 31 | 4th payment (due January 15, 2027) | Same. |
| Other payments | Payments made on other dates | Plain. |
| 2025 refund applied to 2026 | Part of Sample's 2025 refund left with the IRS for 2026 | Explains 'applied'. |
| From the 2025 return (its line 36) | Amount from Sample's 2025 return (Form 1040 line 36) | Whose return; line reference muted. |
| From a corrected 2025 return (Form 1040-X) | Amount from a corrected 2025 return, if Sample filed one (Form 1040-X) | Marks it as an exception. |
| Was most of Sample's 2026 tax withholding taken out early in the year? | Was most of the tax taken from Sample's pay in the first months of 2026? (only matters if there is a penalty) | Says when it matters. |
| Count which withholding on the dates it was withheld? | Which tax taken out should we count by its real dates? | Still awkward; needs help text. |

## Notes and help

| Current | Action | Proposed |
|---|---|---|
| Payments Sample sent the IRS during the year for 2026 tax, and any 2025 refund applied to 2026. They count as tax already paid, and the dates they were paid decide whether there is a penalty for paying too little too late. | shorten | Only if tax was paid to the IRS in Sample's name during 2026 (quarterly 'estimated' payments). Most children have none. |
| The payment due January 15, 2027 isn't needed if the 2026 return is filed by February 1, 2027 and the whole balance is paid with it. | move to help |  |

## Hide when not relevant

| What | Hide when | The app already knows from |
|---|---|---|
| the whole screen | the app is not preparing this dependent's own return | MultiReturnService.returns() has no 'dependent_own' row for this dependent (form-dependent.component.ts:506 ownReturnOn; the sidebar already prints 'Dependent is claimed on the parents' return') |
| the 'Applications' sidebar section on a dependent's tab | this screen is hidden (it is the section's only item) | us-tax-ui/src/app/shell/shell.component.ts:1188 |
| all boxes | gate = No | this form |
| 'When tax was withheld' | Sample's computed return shows no underpayment penalty | the dependent's computed return (Form 2210 result) |
| 'From a corrected 2025 return' | unless opened from 'Less common' | this form |

## Ask once

| Question | Also asked on | Should live on |
|---|---|---|
| Were any estimated tax payments made for Sample for 2026? | child-interest-dividends (Eligibility) - for the parents' Form 8814 | this screen's gate / amounts; Child's interest reads the answer |
| 2025 figures for the underpayment penalty | dependent (2025 figures section) | one own-return area |

## Fill in for the user

| Field | From | How shown |
|---|---|---|
| 2025 refund applied | the dependent's own 2025 return when prepared here (the family head's copy does this; the dependent's does not) | filled, marked 'from Sample's 2025 return' |
| Estimated-tax credit from a trust | the dependent's Schedule K-1 (Form 1041) box 13 code A | listed as 'added automatically', as on the family-head copy |

## Input speed

- Typical user: A parent of a child with an own return and no estimated payments (estimate) - the usual case.
- Today: Open, scan 7 boxes over 1.6 windows, decide blank is right, Save (no confirmation that 'none' was understood).
- After: 1 click 'No' and Save - or 0, when the screen is not listed (estimate).
- Biggest saving: A one-click 'none' and not listing the screen without an own return.

## Quick wins

- One-line gate for dependents.
- Label payments by due date.
- Four period boxes in one row.
- 'Add a payment' as the standard button; no empty row by default.
- Move 'When tax was withheld' into a closed 'Less common situations'.

## Bigger changes

- One own-return area for payments, last year's figures and penalty refinements.
- Prefill from the dependent's own 2025 return and K-1.
- Show withholding-timing only when a penalty exists.

## Questions for the owner

- The opening question was removed for the family head (V461). May a dependent's copy have a one-line gate again?
- May the dependent's 'Applications' section be removed when its only screen does not apply?

## Possible defects

- Listed when no own return is prepared.
- The dependent's copy shows neither the prior-year refund prefill nor the Schedule K-1 (Form 1041) box 13 code A credit (early return at :423-429) - whether the calculation still adds the K-1 credit for a dependent was not checked; if it does, the screen hides something that is counted.

## Suggestions for the standard

- Add a relevance rule for whole screens: a screen that feeds a return that is not being prepared is not listed (applies to all own-return screens on a dependent's tab).
- S5 could add: when blank means 'none', the form must offer an explicit 'none' answer or state.
- Sidebar rule: a section with a single item is not shown as a section.

## Tax wording to verify

- Due dates shift when the 15th falls on a weekend or holiday (the code takes them from tax-year.ts) - labels must use those computed dates.
- Labelling by due date must not change which Form 2210 period an amount is saved to; a payment made late belongs to the period it was paid in.
- 'Tax taken from Sample's pay' covers W-2 withholding only; the choice also covers Forms 1099-R / W-2G - keep the three options.

## Not checked

- Not opened in a browser; keyboard order, focus and error states are from code only.
- Second tile of both captures (bottom of 'When tax was withheld') viewed only at its top.
- Help texts (data/estimated-tax-payments-help.ts) not read.
- 1366 px wrapping of the three-option choice.

