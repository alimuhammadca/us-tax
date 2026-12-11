# Other payments / credits

- Tab: taxpayer | Section: Applications | Form id: `31-other-payments`
- Component: `C:/us-tax/us-tax-ui/src/app/forms/form-other-payments.component.ts:44`
- Spouse copy: `31-other-payments-spouse` - Same component. On a joint return a note says 'On a joint return these are added to <name>'s. Enter only your spouse's own.' Spouse page is the same height (1,567 px image; not opened).
- Purpose: A catch-all for a few unusual payments and refundable credits that no other screen collects.
- Who needs it: Almost nobody: people who paid with a Form 2350 extension (waiting to qualify for the foreign-income exclusion), owners of foreign companies still paying the 2017 'section 965' tax in installments, and two IRS write-in cases. Very rare. Listed for everyone.
- Proposed name: **(no item of its own) - 'Unusual payments' inside the refund / payment step** - Rare payments the app can't find anywhere else. Most people skip this.
- Placement: split: Form 2350 payment -> extension screen; section 965 installment -> Other tax items (foreign companies); write-ins -> 'less common' in the refund / payment step; the three status boxes -> removed. Nothing left needs a sidebar item.

## Scores (1 poor - 5 good)

| Area | Score | Why |
|---|---|---|
| layout | 2 | 1,425 px for two money boxes; six full-width boxes 48 px apart; a card inside a box. |
| language | 1 | Every title is a tax-form address: 'Section 1341', 'Net 965 tax', 'line 13z', 'Elective payment', 'Write-in'. |
| sections | 2 | Sections mirror Schedule 3 lines, not anything the user knows; half are status lines. |
| flow | 2 | Ordered by line number; an extension payment is split between this screen and Extension of time. |
| speed | 3 | Little to type; the cost is reading six boxes to learn none applies. |
| relevance | 1 | Nothing here applies to an ordinary filer, yet it is listed for all and three boxes only report other screens. |
| consistency | 3 | Shared frame; Remove is a grey pill here and a red pill on sibling screens. |

## Today

A 54-word intro that names five technical items, then six boxes over 1,425 px. Three boxes have no input and say 'None on the last computed return. It is figured on <another screen>.' (fuel tax credit, section 1341 credit, elective payment). Two boxes hold one money box each ('Amount paid with Form 2350', 'Net 965 tax liability still to be paid in later years'). The last, 'Other refundable credits (line 13z)', has an 'Add a write-in' button that opens a card inside the box with a pick list of two options and an amount. 653 px separate the two money boxes.

| Section | Opens when | Questions | Remark |
|---|---|---|---|
| Extension payment with Form 2350 (line 10) | always | 1 | One amount; a note sends Form 4868 payments to Extension of time. |
| Credit for federal tax on fuels (line 12) | always | 0 | Read-only sentence + link to Fuel tax credit. |
| Section 1341 credit for a repayment (line 13b) | always | 0 | Read-only sentence + two links. |
| Elective payment from a business credit (line 13c) | always | 0 | Read-only sentence + three links to energy-credit screens. |
| Net 965 tax paid in installments (line 13d) | always | 1 | One amount; a note sends section 965(i) tax to Other tax items. |
| Other refundable credits (line 13z) | always | 2 | Repeatable 'Write-in N' card: select ('960(c) - excess limitation account ...' / 'Form 8689 - U.S. tax allocable to the U.S. Virgin Islands') + amount. |

Counts: sections 6, questions default 2, questions all open 4, help icons 6, notes 6, words all open 215, height default px 1425, height expanded px 1559, first question y px 360

## Findings

- **[High / relevance / effort S]** Every filer gets this screen. All six boxes are for very rare cases, and three of them have no input: 'None on the last computed return. It is figured on Fuel tax credit.', 'None on the last computed return. Enter a repayment on Standard or itemized deductions (Social Security: Social Security benefits).', 'None on the last computed return. It is figured on Form 3800 from Clean hydrogen production credit, Carbon oxide sequestration credit and Advanced manufacturing production credit.'
  - Evidence: screens/applications/31-other-payments.default.png tile t0 (y 556-970); metrics counts.controls 2
  - Recommendation: Remove the three status boxes (their screens own the topic). List what remains only on demand. (S7,S10)
- **[High / language / effort S]** Box titles: 'Extension payment with Form 2350 (line 10)', 'Credit for federal tax on fuels (line 12)', 'Section 1341 credit for a repayment (line 13b)', 'Elective payment from a business credit (line 13c)', 'Net 965 tax paid in installments (line 13d)', 'Other refundable credits (line 13z)'; field 'Write-in'; card 'Write-in 1'; button 'Add a write-in'.
  - Evidence: screens/applications/31-other-payments.expanded.png tile t0
  - Recommendation: Titles as situations ('You paid with a Form 2350 extension request', 'You are paying the 2017 foreign-earnings tax in installments'), numbers in help. (S14,S20)
- **[Medium / language / effort S]** Intro (54 words): 'Payments and refundable credits that no other screen asks about: an extension payment made with Form 2350, the fuel tax credit, a business credit taken as a payment, a 965 tax paid in installments, and a few IRS write-ins. They reduce what you owe or add to the refund. Leave a line blank if it doesn't apply.'
  - Evidence: data/other-payments-help.ts:43-47
  - Recommendation: 'A few unusual payments. Most people have none - you can skip this.' (S1,S20,S21)
- **[Medium / flow / effort S]** Extension payments are split: Form 4868 on 'Extension of time', Form 2350 here, each pointing at the other ('A Form 4868 payment goes on Extension of time').
  - Evidence: component :64-65
  - Recommendation: One extension screen that asks which form was used. (S8,S11)
- **[Medium / layout / effort S]** Two money boxes on a 1,425 px page; the first window shows one of them; 653 px lie between the two (metrics controlVGaps 653). Each box is 993 px wide for a 298 px field or one sentence.
  - Evidence: screens/applications/31-other-payments.default.png; data/metrics/31-other-payments.default.json
  - Recommendation: With the status boxes gone the page fits one window: one short list of 'Did any of these happen?' ticks that open a field. (S2,S3,S6)
- **[Medium / sections / effort S]** A write-in is a bordered card ('Write-in 1' with 'Clear' and 'Remove') inside the bordered box 'Other refundable credits (line 13z)', which has its own 'Clear' - three Clear / Remove pills within 60 px. 'Remove' is grey here; on Foreign assets and Form 4852 it is red.
  - Evidence: screens/applications/31-other-payments.expanded.png tile t0 (y 1250-1400); component :103-125
  - Recommendation: A plain row (what, amount, remove) without a nested card; one Remove style. (S10,S12)
- **[Low / language / effort S]** The write-in pick list offers '960(c) - excess limitation account (section 960(c)(5))' and 'Form 8689 - U.S. tax allocable to the U.S. Virgin Islands' under the label 'Write-in'.
  - Evidence: data/other-payments-help.ts:35-38
  - Recommendation: Label 'Which one?'; options in plain words first ('Tax paid to the U.S. Virgin Islands (Form 8689)'). (S14,S20)
- **[Medium / other / effort M]** A useful idea is hidden here: the three status lines show amounts worked out elsewhere ('Figured on the last computed return: $X'). Nowhere does the app show one list of everything counted as paid (tax taken out of pay, estimated payments, extension payment, refundable credits).
  - Evidence: component :227-241
  - Recommendation: A read-only 'What counts as paid so far' summary in the refund / payment step, each line linking to its screen. (S13)
- **[Low / language / effort S]** The sidebar label 'Other payments / credits' uses a slash and names two things; the form id is '31-other-payments' (a line-number prefix from an older form layout; not user-visible).
  - Evidence: shell.component.ts:1147
  - Recommendation: If kept: 'Unusual payments'. (S14)

## Proposed form

1. **Any of these?** - shown when: reached from 'less common' in the payments step
   - Tick any that apply: I paid with a Form 2350 extension request / I am paying the 2017 foreign-earnings (section 965) tax in installments / I paid tax to the U.S. Virgin Islands (Form 8689) / I have a section 960(c) credit
   - _Nothing ticked = nothing shown._
2. **Amounts** - shown when: an item is ticked
   - One amount box per ticked item
   - _The Form 2350 amount would sit better on the extension screen._
3. **What counts as paid so far (read-only)** - shown when: always, in the refund / payment step
   - Tax taken out of pay and pensions $X; estimated payments $X; extension payment $X; fuel credit, repayment credit, credits paid as a refund $X - each with a link
   - _Replaces today's three status boxes with something every filer can use._

## Label rewrites

| Current | Proposed | Why |
|---|---|---|
| Other payments / credits | Unusual payments | One idea; signals rarity. |
| Extension payment with Form 2350 (line 10) | Paid with a Form 2350 extension request | Situation first. |
| Amount paid with Form 2350 | How much did you pay with it? | Question. |
| Net 965 tax paid in installments (line 13d) | 2017 foreign-earnings tax (section 965) still being paid in installments | Says what it is. |
| Net 965 tax liability still to be paid in later years | Amount still to pay in later years | Shorter. |
| Other refundable credits (line 13z) | Other rare credits | Plain. |
| Write-in | Which one? | Plain. |
| Add a write-in | Add one | Plain. |
| Section 1341 credit for a repayment (line 13b) | (remove - owned by Standard or itemized deductions) | Status only. |
| Elective payment from a business credit (line 13c) | (remove - owned by the energy credit screens) | Status only. |

## Notes and help

| Current | Action | Proposed |
|---|---|---|
| Payments and refundable credits that no other screen asks about: an extension payment made with Form 2350, the fuel tax credit, a business credit taken as a payment, a 965 tax paid in installments, and a few IRS write-ins. They reduce what you owe or add to the refund. Leave a line blank if it doesn't apply. | shorten | A few unusual payments. Most people have none. |
| None on the last computed return. It is figured on Fuel tax credit. | cut |  |
| None on the last computed return. Enter a repayment on Standard or itemized deductions (Social Security: Social Security benefits). | cut |  |
| None on the last computed return. It is figured on Form 3800 from Clean hydrogen production credit, Carbon oxide sequestration credit and Advanced manufacturing production credit. | cut |  |
| A section 965(i) tax that became due this year is a tax, entered on Other tax items. | move to help |  |
| On a joint return your spouse's own amounts, entered on their copy, are added to these. | keep |  |

## Hide when not relevant

| What | Hide when | The app already knows from |
|---|---|---|
| Whole screen (sidebar item) | Always, unless one of its amounts is already saved | this form's saved values |
| Fuel, section 1341 and elective-payment boxes | Always (owned by other screens) | fuel-tax-credit-*, standard-deductions-*, clean-hydrogen / carbon-oxide / advanced-manufacturing credit screens; computed Schedule 3 |
| Section 965 item | No foreign-company (section 965 / 962) entries anywhere | 16-tax-taxpayer (Other tax items) |
| Virgin Islands / 960(c) items | No territory or foreign-tax-credit entries | possession-residence-exclusion-*, foreign-tax-credit-* |

## Ask once

| Question | Also asked on | Should live on |
|---|---|---|
| Extension payment | Extension of time (Form 4868 payment) | Extension screen for both forms |
| Section 965 amounts | Other tax items (965(i) tax), Refund and amount owed ('Section 965 tax included in last year's tax') | One foreign-company place (Other tax items) |

## Fill in for the user

| Field | From | How shown |
|---|---|---|
| Fuel credit, repayment credit, elective payment | Computed return | In the read-only 'counts as paid' summary |
| Net 965 liability | Last year's value in the app, when there is one | Filled with 'from last year - change' (not available today as far as I saw) |

## Input speed

- Typical user: Ordinary filer (none of this applies)
- Today: Estimate: open, read six box titles (about 215 words), scroll 1.6 screens, leave - 0 typed.
- After: 0 - not listed.
- Biggest saving: Removing a screen that only says 'none' to nearly everyone.

## Quick wins

- Remove the three read-only boxes.
- Shorten the intro to one line.
- Plain titles.
- Un-nest the write-in card; one Remove style.

## Bigger changes

- Dissolve the screen as described under placement.
- Add a 'what counts as paid so far' summary to the refund / payment step.

## Questions for the owner

- May this screen be dissolved (Form 2350 to the extension screen, section 965 to Other tax items, write-ins to 'less common')?
- Is a read-only 'what counts as paid so far' list wanted in the refund / payment step?

## Possible defects

- 'Remove' on a write-in uses the grey Clear style (class section-clear, component :109) while sibling screens use a red Remove pill.

## Suggestions for the standard

- A rule against catch-all screens organised by form line: each rare item belongs to the topic screen it relates to, or to one 'less common' list.
- A rule: a box that only reports another screen's result is not allowed on an input screen (use a summary page).

## Tax wording to verify

- '2017 foreign-earnings tax' is my plain name for the section 965 transition tax - keep 'section 965' visible beside it.
- Form 2350 and Form 4868 payments go on the same Schedule 3 line but are different extensions - keep both names if merged.
- Line 13z write-ins are limited to the IRS list; do not offer free text.

## Not checked

- Help texts (data/other-payments-help.ts) not read beyond the subtitle and the write-in list.
- Whether a saved amount exists is what should keep the screen listed - logic not checked.
- Spouse screenshot not opened.
- words_all_open is an estimate.

