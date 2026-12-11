# Estimated tax payments

- Tab: taxpayer | Section: Applications | Form id: `estimated-tax-payments-taxpayer`
- Component: `C:/us-tax/us-tax-ui/src/app/forms/form-estimated-tax-payments.component.ts:60`
- Spouse copy: `estimated-tax-payments-spouse` - Same component; no 'Former spouse' box (:179 hides it); on a joint return a note says the amounts are combined. Spouse page is 1,438 px against 1,486 (image size; screenshot not opened). A dependent copy also exists (estimated-tax-payments-dependent, another batch).
- Purpose: Records tax you already sent the IRS yourself during the year, so it is counted as paid.
- Who needs it: People with income that has no tax taken out - self-employed, landlords, investors, many retirees - and anyone who applied last year's refund to this year. Occasional (estimate: about 1 filer in 8). The last two boxes are rare to very rare.
- Proposed name: **Tax you already paid (estimated payments)** - Tax you sent the IRS yourself during 2026. Skip this if all your tax was taken out of your pay.
- Placement: move to a 'Payments and refund' group (with Extension, Refund/amount owed) - it is tax already paid, not an 'application'.

## Scores (1 poor - 5 good)

| Area | Score | Why |
|---|---|---|
| layout | 2 | Four related amounts in a single 298 px column with 645 px empty beside them; the same four periods are laid out 3+1 across in the last box; dates jump in at the right after typing. |
| language | 3 | Mostly plain; weak spots are the period labels, 'Other payments', the SSN label and the withholding questions. |
| sections | 3 | Main box is right; two one-topic boxes for very rare cases have the same weight as the main one. |
| flow | 3 | Common first, rare last - good; but the page opens straight into four empty boxes with no way to say 'none'. |
| speed | 3 | 'Use $X for all four periods' and the prefilled 2025 refund help; dates only when late is sensible. |
| relevance | 2 | 'Former spouse' and 'When tax was withheld' are shown to everyone; the screen itself is listed for everyone. |
| consistency | 3 | Shared frame; private Remove pill and link-style Add differ from Foreign assets and Form 4852 buttons. |

## Today

A 44-word intro, then four boxes. 'Payments for 2026': four money boxes stacked in one 298 px column ('Paid for January 1 - March 31' ...), a sub-heading 'Other payments' with an 'Add another payment' link, and a note about the January payment. '2025 refund applied to 2026': two money boxes. 'Former spouse': one SSN box with a 20-word conditional label. 'When tax was withheld': a Yes/No that opens a three-way choice and four more money boxes. A 'date paid' box appears to the right of an amount only after an amount is typed (from code). Reset / Save are at the bottom, 1,486 px down.

| Section | Opens when | Questions | Remark |
|---|---|---|---|
| Payments for 2026 | always | 4 | 4 amounts (+4 dates after typing, + repeatable date/amount rows). 'Use $X for all four periods' link appears after the first amount. 'Total paid' appears once above 0. |
| 2025 refund applied to 2026 | always | 2 | Second box 'From a corrected 2025 return (Form 1040-X)' wraps mid-number; a date box appears when it is above 0. |
| Paid jointly with your spouse | married filing separately only (from code, not seen) | 7 | Yes/No, 4 amounts, applied refund, 'Your agreed share (%)'. |
| Former spouse | always on the family-head tab | 1 | One SSN box; shown to never-married filers too. |
| When tax was withheld | always | 6 | Yes/No, then a 3-option radio and 4 amounts. A Form 2210 option. |

Counts: sections 4, questions default 8, questions all open 16, help icons 14, notes 2, words all open 200, height default px 1486, height expanded px 1764, first question y px 340

## Findings

- **[Medium / layout / effort M]** The four payments are four rows of one 298 px box each (75 px per row); 645 px to the right is empty until an amount is typed, when 'Date paid, if after April 15, 2026' appears there (from code). In the last box the same four periods are three across and one below.
  - Evidence: screens/applications/estimated-tax-payments-taxpayer.expanded.png tiles t0, t1; metrics controlWidths 298 x11; findings/visual_shell.md VS-38
  - Recommendation: One small table: Payment | Due | Amount | Date paid (if late) - four rows, always visible, same layout wherever four periods are shown. (S2,S15,S19)
- **[Medium / language / effort S]** Labels name the earning period: 'Paid for January 1 - March 31', 'Paid for April 1 - May 31', 'Paid for June 1 - August 31', 'Paid for September 1 - December 31'. A user copying from a bank record or IRS account sees payment dates (April 15, June 15, September 15, January 15), not periods.
  - Evidence: component :75; data/estimated-tax-payments-help.ts:43-47
  - Recommendation: '1st payment - due April 15, 2026', '2nd payment - due June 15, 2026' and so on; the period goes in help. (S11,S14)
- **[Medium / relevance / effort S]** 'Former spouse' is a whole box, with a Clear button, for one field: 'If you paid 2026 estimated tax jointly with a spouse you divorced in 2026: their SSN'. It is shown to every family head, married or never married.
  - Evidence: screens/applications/estimated-tax-payments-taxpayer.expanded.png tile t0 (y about 1168-1310); component :179-199
  - Recommendation: Move to 'Less common' at the end as a Yes/No ('Did you pay any of this together with a spouse you divorced in 2026?') that opens the SSN box. (S6,S7,S10)
- **[Medium / relevance / effort M]** 'When tax was withheld' ('Was most of your 2026 tax withholding taken out early in the year?') is an option that only matters when an underpayment penalty is being worked out. It is shown to everyone, including people with a refund.
  - Evidence: component :201-225; metrics gates
  - Recommendation: Show only when the last computed return has an underpayment penalty and the person has withholding; otherwise leave it out. Place it with the penalty questions, not with payments. (S7,S6)
- **[Medium / language / effort S]** 'Count which withholding on the dates it was withheld?' with options 'Wages (Forms W-2)', 'Other withholding (Forms 1099-R, other Forms 1099, Forms W-2G)', 'Both'. The question cannot be understood without knowing Form 2210.
  - Evidence: screens/applications/estimated-tax-payments-taxpayer.expanded.png tile t1; component :209-217
  - Recommendation: 'Which tax taken out of your income should we count by the date it was taken?' - Pay (wages) / Pensions and other / Both; say why ('this can lower a late-payment penalty'). (S14,S20)
- **[Low / language / effort S]** Sub-heading 'Other payments' (extra estimated payments) has the same words as the sidebar screen 'Other payments / credits', which is something else.
  - Evidence: component :86; shell.component.ts:1147
  - Recommendation: 'More than four payments?' with the Add link. (S20)
- **[Low / layout / effort S]** 'From a corrected 2025 return (Form 1040-X)' breaks as '(Form 1040-' / 'X)' in its 298 px column, so this row is 17 px taller than the row above.
  - Evidence: screens/applications/estimated-tax-payments-taxpayer.expanded.png tile t0 (y about 1027-1045)
  - Recommendation: Shorter label ('From a corrected 2025 return') with the form number in help. (S14)
- **[Medium / relevance / effort M]** The sidebar lists this screen for everyone and it opens with four empty money boxes. The opening question was removed on purpose (component comment, V461), so a person who paid nothing has nothing to click to say so.
  - Evidence: component header comment :48-50
  - Recommendation: Keep no question on the page, but list the screen only when the user ticked 'I paid estimated tax' on Select tax scenarios, last year's return shows a refund applied (line 36) or estimated payments, or there is self-employment / rental / K-1 income; otherwise keep it under a 'less common' list. (S5,S7)
- **[Low / prefill / effort S]** Good: 'From the 2025 return (its line 36)' is filled from last year's return or upload with 'Filled in from your 2025 return (line 36). Check it against the IRS online account.'; Schedule K-1 (Form 1041) credits are listed as 'Added ... - don't enter it again'.
  - Evidence: component :104-109, :122-123 (from code; not visible in the capture)
  - Recommendation: Keep; show the filled amount as read-only with 'change', per the standard. (S9)
- **[Medium / consistency / effort M]** Date placeholder is 'YYYY-MM-DD'; money is left-aligned with placeholder '0.00' and no $; the repeat row has a red 'Remove' pill at the far right of the box, about 300 px from its two fields, while 'Add another payment' is a green underlined link (Foreign assets and Form 4852 use bordered buttons).
  - Evidence: screens/applications/estimated-tax-payments-taxpayer.expanded.png tile t0 (y about 700-790)
  - Recommendation: Shared date and money fields; one Add / Remove pattern. (S12,S15)
- **[Low / language / effort S]** Note under the payments: 'The payment due January 15, 2027 isn't needed if the 2026 return is filed by February 1, 2027 and the whole balance is paid with it.' It does not change what is typed and reads as advice about the future while the user records the past.
  - Evidence: component :101-102
  - Recommendation: Move to the help of the 4th payment. (S21)
- **[Medium / validation / effort S]** The former spouse's SSN box turns into a password box after the first character and is entered once.
  - Evidence: component :194-195; findings/personal.md:144-147
  - Recommendation: Show the digits while typing, mask on leaving, show/hide toggle. (S15)
- **[Low / speed / effort S]** There is no feedback on what the payments do: only 'Total paid: $X'; no hint whether a penalty is in play, although the intro says 'the dates they were paid decide whether there is a penalty'.
  - Evidence: component :103
  - Recommendation: Result line: 'Counted as paid: $6,000 (4 payments) + $500 refund applied = $6,500'. (S13)

## Proposed form

1. **Your 2026 payments** - shown when: always
   - 1st payment (due April 15, 2026): amount; date paid only if late
   - 2nd payment (due June 15, 2026): amount; date
   - 3rd payment (due September 15, 2026): amount; date
   - 4th payment (due January 15, 2027): amount; date
   - Add another payment (date, amount)
   - _One four-row table in the reading column; 'Same amount each time' fills rows 2-4; running total under the table._
2. **2025 refund kept for 2026** - shown when: always; pre-filled when last year's return is known
   - 2025 refund you chose to keep for 2026 (amount)
   - _Read-only with 'change' when filled from last year's return._
3. **Paid together with your spouse** - shown when: married and filing separate returns
   - Did you and your spouse pay any 2026 estimated tax together? Yes / No
   - (Yes) the four joint amounts, the joint refund kept, your share (%)
4. **Less common** - shown when: collapsed link at the end
   - Credit from a corrected 2025 return (amount; date of the payment if after April 15, 2026)
   - Did you pay any of this together with a spouse you divorced in 2026? Yes / No -> former spouse's Social Security number
   - _Never open by default._
5. **Result** - shown when: any amount entered
   - Counted as paid: $X
   - _The withholding-by-date choice moves to the penalty step of 'Your refund or payment'._

## Label rewrites

| Current | Proposed | Why |
|---|---|---|
| Paid for January 1 - March 31 | 1st payment (due April 15, 2026) | Matches what the user's record shows. |
| Date paid, if after April 15, 2026 | Date paid - only if you paid late | Shorter; due date is already in the row. |
| Other payments | More than four payments? | Avoids the clash with 'Other payments / credits'. |
| From the 2025 return (its line 36) | 2025 refund you chose to keep for 2026 | Plain; line number in help. |
| From a corrected 2025 return (Form 1040-X) | From a corrected 2025 return | Stops the wrap. |
| Date of the 2025 tax payment it came from, if after April 15, 2026 | When did you make the 2025 payment that created this credit? (only if after April 15, 2026) | Question form. |
| If you paid 2026 estimated tax jointly with a spouse you divorced in 2026: their SSN | Your former spouse's Social Security number | The condition becomes a Yes/No before it. |
| Was most of your 2026 tax withholding taken out early in the year? | Was most of the tax taken out of your pay or pension in the first months of 2026? | 'Withholding' explained. |
| Count which withholding on the dates it was withheld? | Which should we count by the date it was taken? | Plain. |
| Your agreed share (%) | Your share of the joint payments (%) | Says share of what. |
| 2025 joint return refund applied | 2025 joint refund kept for 2026 | Plain. |

## Notes and help

| Current | Action | Proposed |
|---|---|---|
| Payments you sent the IRS during the year for 2026 tax, and any 2025 refund applied to 2026. They count as tax already paid, and the dates they were paid decide whether there is a penalty for paying too little too late. | shorten | Tax you sent the IRS yourself for 2026 (usually four payments). It counts as already paid. |
| The payment due January 15, 2027 isn't needed if the 2026 return is filed by February 1, 2027 and the whole balance is paid with it. | move to help |  |
| Filled in from your 2025 return (line 36). Check it against the IRS online account. | keep | From your 2025 return. Check it against your IRS online account. |
| Added for you as paid January 15, 2027 - don't enter it again: Schedule K-1 (Form 1041), <estate>, box 13 code A (credit for estimated taxes): $X | shorten | Already counted: $X paid for you by <estate> (from its Schedule K-1). Don't enter it again. |

## Hide when not relevant

| What | Hide when | The app already knows from |
|---|---|---|
| Whole screen (sidebar item) | No sign of estimated payments: no scenario tick, no line 36 / line 26 on last year's return, no business, rental or K-1 income | Select tax scenarios; prior-year-1040 / prior return; statements and income forms |
| Former spouse | Until the user says they divorced in 2026 and paid jointly | Filing status (marital status; the component already loads marriedForYear) |
| When tax was withheld | No underpayment penalty on the computed return, or no withholding | computed return (amount owed / penalty), statements |
| Paid jointly with your spouse | Not married filing separately | Filing status (already applied: showJoint) |

## Ask once

| Question | Also asked on | Should live on |
|---|---|---|
| 2025 refund applied to 2026 (last year's line 36) | Last year 1040 upload / prior-year return | Last year's return; shown here read-only |
| Former spouse's SSN | Filing status may hold a former or separated spouse's details (not verified) | Here, but only on demand |

## Fill in for the user

| Field | From | How shown |
|---|---|---|
| 2025 refund applied | Last year's return or uploaded 2025 Form 1040 | Filled; source named; 'change' |
| Estate / trust payments | Schedule K-1 (Form 1041) box 13 code A | Listed as already counted |
| Rows 2-4 | Row 1 amount | 'Same amount each time' button |

## Input speed

- Typical user: Self-employed person who paid four equal payments on time
- Today: Estimate: 1 amount typed, 1 click on 'Use $X for all four periods', scroll about 1.5 screens to Save, 1 click.
- After: Estimate: 1 amount, 1 click, Save in the sticky bar - no scrolling.
- Biggest saving: The roughly 7 in 8 filers with no payments (estimate) never meet the screen; late payers get all dates in one table.

## Quick wins

- Relabel the four payments by number and due date.
- Rename the 'Other payments' sub-heading.
- Shorten the 1040-X label.
- Move the January note to help.
- Put 'Former spouse' behind a Yes/No in 'less common'.

## Bigger changes

- Four-row payments table with always-visible date column.
- Move the withholding-by-date choice to the penalty step.
- List the screen only when relevant.

## Questions for the owner

- The opening 'did you make payments?' question was removed (V461). Is it acceptable to list the screen only for filers likely to have payments, with a way to reach it from 'less common'?
- May 'When tax was withheld' move to the penalty part of the refund / amount owed screen?

## Possible defects

- Label wrap 'Form 1040-' / 'X)' (seen).
- The date-paid box exists only while the amount is above 0 - clearing an amount hides a typed date (from code :80; whether the date is cleared on save was not checked).

## Suggestions for the standard

- A rule for 'four periods of the year' inputs: always one four-row table.
- A rule that a sub-heading must not reuse another screen's name.

## Tax wording to verify

- The four Form 1040-ES due dates must come from tax-year.ts (weekend / holiday shifts).
- '2025 refund kept for 2026' must mean the overpayment credited on last year's line 36, not any refund received.
- The period labels on the withholding boxes follow Form 2210 (through April 15, June 15, September 15) and differ from the payment periods - keep them exact.

## Not checked

- The married-filing-separately 'Paid jointly' box was not captured (from code).
- Whether 'Total paid' includes the applied refund.
- Help texts not opened.
- words_all_open is an estimate.
- The 'about 1 in 8' share of filers is my estimate, not app data.

