# Injured spouse (Form 8379)

- Tab: taxpayer | Section: Applications | Form id: `form-8379`
- Component: `C:/us-tax/us-tax-ui/src/app/forms/form-form-8379.component.ts:59`
- Purpose: On a joint return, lets the spouse who does not owe an old debt keep their share of the refund when the IRS takes the refund to pay the other spouse's debt.
- Who needs it: Married couples filing together where one spouse owes past-due child support, student loans, taxes or similar. Rare. Today it is listed for every filer, single people included.
- Proposed name: **Protect your share of a joint refund** - For couples filing together when only one of you owes a past-due debt the IRS can collect from your refund.
- Placement: stay near the refund (it is about the refund) but only for joint returns, reached from a question in the refund step ('Does one of you owe a past-due debt?'), not as a permanent sidebar item under Applications.

## Scores (1 poor - 5 good)

| Area | Score | Why |
|---|---|---|
| layout | 3 | The captured state is a tidy but pointless page; the full layout was not seen. |
| language | 2 | 'Injured spouse' is not understood by most people; the gate question is 43 words; nine labels carry line numbers. |
| sections | 3 | Four topic boxes in a sensible order (from code). |
| flow | 3 | Gate first, then who, then the test that can rule the claim out - good; but two hand-writing instructions sit at the end of an input screen. |
| speed | 3 | Seven of nine shares are worked out when left blank (good); the user still meets nine boxes. |
| relevance | 1 | Listed for single filers as a dead end with Save, Reset and Clear. |
| consistency | 3 | Shared frame; address as two free-text boxes unlike the Address screen. |

## Today

As captured (a filer with no spouse): the title reads 'Injured spouse (E2E and spouse)', a 51-word intro, and one box 'Injured spouse claim' holding an amber sentence - 'Form 8379 (Injured Spouse Allocation) is only for a joint return. Your filing status is not answered yet on Filing status.' - with Clear, Reset and Save although there is no field. From code, not seen: on a joint return a 43-word question opens 'who is the injured spouse', 'legally obligated?', then three more boxes - 'Community property' (Yes/No + nine state ticks), 'Refund' (two Yes/No + an address) and 'Splitting the joint return' (nine money boxes named by Form 8379 line).

| Section | Opens when | Questions | Remark |
|---|---|---|---|
| Injured spouse claim | always; questions only on a joint return | 3 | Gate question (43 words), who is the injured spouse, 'legally obligated ... too?'. Seen only as a dead-end message. |
| Community property | claim goes on (from code, not seen) | 2 | Yes/No, pre-answered from the address state, then 9 state tick boxes. |
| Refund | claim goes on (from code, not seen) | 4 | 'issued in both your names?', 'mailed to an address other than the one on your return?' + 2 address boxes. |
| Splitting the joint return | claim goes on (from code, not seen) | 9 | Nine amounts 'Wages on Forms W-2 (line 13a)' ... 'Estimated tax and other payments (line 20)'; placeholders say 'Figured: $X' or 'Figured if left blank'. |

Counts: sections 1, questions default 0, questions all open 18, help icons 0, notes 2, words all open 75, height default px 856, height expanded px 856, first question y px 0

## Findings

- **[High / relevance / effort S]** A filer with no spouse sees a sidebar item 'Injured spouse (Form 8379)', a title 'Injured spouse (E2E and spouse)' and one amber sentence: 'Form 8379 (Injured Spouse Allocation) is only for a joint return. Your filing status is not answered yet on Filing status.' Clear, Reset and Save are all active.
  - Evidence: screens/applications/form-8379.default.png (same as .expanded.png, 856 px)
  - Recommendation: List the screen only for a joint return. Never show Save / Reset / Clear without a field. (S7,S10)
- **[High / language / effort S]** The name 'Injured spouse' reads as a spouse who was hurt. The intro explains it well but only after the user has opened the screen: 'If the IRS kept, or will keep, your joint refund for 2026 to pay a past-due debt that only one of you owes, the other spouse can ask for their share of the refund back.'
  - Evidence: shell.component.ts:1150; data/injured-spouse-help.ts:34-36
  - Recommendation: Sidebar and title: 'Protect your share of a joint refund' with '(injured spouse, Form 8379)' small after it. (S1,S14,S20)
- **[High / language / effort S]** Gate question, 43 words: 'Did (or will) the IRS use your joint refund for 2026 to pay a past-due debt owed by only one of you - federal tax, state income tax, state unemployment compensation, child or spousal support, or a federal debt such as a student loan?' It is ranked 35th hardest label in the language review (grade 18.5).
  - Evidence: component :286-289; findings/language.md:110
  - Recommendation: 'Does one of you (not both) owe a past-due debt that the IRS can take your refund for?' with the list of debts as a short bulleted hint. (S14,S20,S21)
- **[Medium / language / effort M]** Nine money labels end in Form 8379 line numbers ('Wages on Forms W-2 (line 13a)', 'All other income (line 13b)', 'Refundable credits, not the earned income credit (line 17)' ...). The instruction is 'Enter <name>'s share of each figure on the joint return.'
  - Evidence: utils/injured-spouse-screen.ts:8-18; component :160-165 (from code, not seen)
  - Recommendation: A three-column table: what | on your joint return | <name>'s share - plain row names, line numbers in help. (S14,S15)
- **[Medium / prefill / effort M]** Seven of nine shares are worked out when left blank, but this is said only in the placeholder ('Figured: $1,200' / 'Figured if left blank'), which vanishes on typing and has low contrast; the joint amount shows as a small note under the box ('Joint return $X; <other> $Y').
  - Evidence: component :171-172, :340-352 (from code, not seen)
  - Recommendation: Show the worked-out share as the value, marked 'worked out from your W-2s - change'; show the joint amount in its own column. (S9,S13,S22)
- **[Medium / flow / effort S]** The last box ends with two instructions for paper: 'Line 13b - the other income by type ... write these next to line 13b or attach them' and 'Before you file, write "Injured Spouse" in the upper left corner of page 1 of Form 1040 ... - the form has no box for it.' They are filing steps, shown on an input screen, long before filing.
  - Evidence: component :176-184 (from code, not seen)
  - Recommendation: Move to the filing checklist / print step ('Before you mail: 2 things to write by hand'). (S21,S24)
- **[Low / consistency / effort S]** The refund address is two free-text boxes, 'Number and street' and 'City, state and ZIP code' (placeholder 'e.g. Dayton, OH 45402'); the Address screen has separate city, state pick list and ZIP boxes.
  - Evidence: component :134-150 (from code, not seen)
  - Recommendation: Reuse the address group from the Address screen. (S15)
- **[Low / relevance / effort S]** 'Did <name> live in a community property state at any time in 2026?' is pre-answered from the address ('We answered Yes from your address in Texas. Check it ...') - good. Filing status asks married-separate filers a similar question about a community property state.
  - Evidence: component :402; findings/personal.md:229
  - Recommendation: Keep the pre-answer; show it as a fact with 'change' rather than a pre-selected radio plus a note. (S8,S9,S17)
- **[Low / language / effort S]** 'Is <name> legally obligated to pay this past-due amount too?' followed, on Yes, by 'Then <name> is not an injured spouse, and Form 8379 isn't filed. If the debt is a federal tax you both owe, see innocent spouse relief in the help.'
  - Evidence: component :92-96 (from code, not seen)
  - Recommendation: 'Does <name> also owe this debt by law?' Result as a clear panel: 'You can't use this form because you both owe the debt', with the innocent-spouse pointer as a link. (S13,S14)
- **[Low / defect / effort S]** The title joins the two names: with no spouse on the return it shows 'Injured spouse (E2E and spouse)'.
  - Evidence: screens/applications/form-8379.default.png (y 196); component :263-265
  - Recommendation: Hidden when not joint; otherwise both real names. (S1)

## Proposed form

1. **Does this apply?** - shown when: joint return only
   - Does one of you (not both) owe a past-due debt that the IRS can take your refund for? Yes / No  (hint: past-due federal or state tax, child or spousal support, student loans or other federal debt, state unemployment repayments)
   - _No ends the screen._
2. **Who** - shown when: step 1 = Yes
   - Who does NOT owe the debt? <name A> / <name B>
   - Does <that person> also owe this debt by law? Yes / No
   - _Yes on the second: result panel 'You can't use this form' and stop._
3. **Where you lived** - shown when: claim goes on
   - In 2026, did <name> live in one of the nine community property states? - shown as a fact from Address with 'change'; ticks for the states if Yes
4. **<name>'s share** - shown when: claim goes on
   - Table of nine rows: what / joint return amount / <name>'s share (worked out, editable): pay from jobs, other income, adjustments, deductions, credits (2 rows the user must enter), other taxes, tax taken out of pay, payments
   - _Only the two credit rows start empty; a warning when a share is more than the joint amount (exists today)._
5. **The refund** - shown when: claim goes on
   - Should the refund be paid in both your names? Yes / No
   - Send the refund to a different address? Yes / No -> address group
6. **Result** - shown when: claim goes on
   - We will add Form 8379 to your return. <name>'s share of the refund is about $X.
   - _Hand-written steps appear in the filing checklist, not here._

## Label rewrites

| Current | Proposed | Why |
|---|---|---|
| Injured spouse (Form 8379) | Protect your share of a joint refund | Says what it does; the IRS term follows in small text. |
| Did (or will) the IRS use your joint refund for 2026 to pay a past-due debt owed by only one of you - federal tax, state income tax, state unemployment compensation, child or spousal support, or a federal debt such as a student loan? | Does one of you (not both) owe a past-due debt that the IRS can take your refund for? | 14 words; the debt list becomes a hint. |
| Who is the injured spouse - the one who doesn't owe the debt? | Who does NOT owe the debt? | Asks the fact, not the term. |
| Is <name> legally obligated to pay this past-due amount too? | Does <name> also owe this debt by law? | Plain. |
| Did <name> live in a community property state at any time in 2026? | In 2026, did <name> live in Arizona, California, Idaho, Louisiana, Nevada, New Mexico, Texas, Washington or Wisconsin? | Names the states; no legal term needed. |
| Do you want the injured spouse refund issued in both your names? | Should the refund be paid in both your names? | Plain. |
| Should the refund be mailed to an address other than the one on your return? | Send the refund to a different address? | Shorter. |
| Wages on Forms W-2 (line 13a) | Pay from jobs (W-2 wages) | Plain; line in help. |
| Standard deduction or itemized deductions (line 15) | Deductions | Plain. |
| Refundable credits, not the earned income credit (line 17) | Credits that can be paid as a refund (not the earned income credit) | Plain. |
| Splitting the joint return | <name>'s share of each amount | Says whose share. |

## Notes and help

| Current | Action | Proposed |
|---|---|---|
| If the IRS kept, or will keep, your joint refund for 2026 to pay a past-due debt that only one of you owes, the other spouse can ask for their share of the refund back. Your answers fill in Form 8379 (Injured Spouse Allocation), which goes with your joint return. | shorten | If the IRS takes your joint refund to pay a debt only one of you owes, the other can get their share back. |
| Form 8379 (Injured Spouse Allocation) is only for a joint return. Your filing status is not answered yet on Filing status. | cut | (screen not listed unless the return is joint) |
| Enter <name>'s share of each figure on the joint return. The joint amounts are from your last computed return. / Compute the return to see the joint amounts here. | shorten | We split most amounts for you. Change a share only if it is wrong. |
| Before you file, write "Injured Spouse" in the upper left corner of page 1 of Form 1040 (Instructions for Form 8379) - the form has no box for it. | move to help | Move to the filing / print checklist. |
| Line 13b - the other income by type, as the instructions ask ("Identify the type and amount"); write these next to line 13b or attach them: ... | move to help | Move to the filing / print checklist. |

## Hide when not relevant

| What | Hide when | The app already knows from |
|---|---|---|
| Whole screen (sidebar item) | Filing status is not married filing jointly | filing-status (component already reads it: 'joint') |
| Boxes 2-4 | No claim, or the injured spouse also owes the debt | this form (claimGoesOn - already applied) |
| Split refund on the refund screen | A claim is made | refund-and-amount-owed already does this (injuredSpouse note) |

## Ask once

| Question | Also asked on | Should live on |
|---|---|---|
| Community property state | Filing status (married filing separately block), Address (state) | Address / Filing status; fact here |
| Refund mailing address | Address | Address, with an override here |

## Fill in for the user

| Field | From | How shown |
|---|---|---|
| Community property state | Address (state) | Fact with 'change' (exists as a pre-selected answer plus note) |
| Seven of nine shares | Computed return, split by whose W-2 / income it is | Value marked 'worked out - change' (today a placeholder) |
| Joint amounts | Computed return | Own column |

## Input speed

- Typical user: Couple filing together; one has past-due student loans
- Today: Estimate (from code): 4 Yes/No, 1 pick of person, up to 9 state ticks, 2-9 amounts, Save - about 10 clicks and 2+ typed amounts; plus finding the screen under a name they do not know.
- After: Estimate: 5 clicks, 2 typed amounts.
- Biggest saving: For everyone else: the item disappears. For claimants: a name that can be found.

## Quick wins

- Hide unless the return is joint.
- Rename.
- Shorten the gate question.
- Move the two hand-writing notes to the filing checklist.
- Fix the '(E2E and spouse)' title.

## Bigger changes

- Share table with joint amount and worked-out share as values.
- Entry point from the refund step.

## Questions for the owner

- May the screen be reached only from a question in the refund step on joint returns?
- Where should 'things to write by hand before mailing' live once a filing checklist exists?

## Possible defects

- Title shows '(E2E and spouse)' when there is no spouse.
- Save / Reset / Clear are active on a page with no field (non-joint return).

## Suggestions for the standard

- A table pattern for 'split an amount between two people' (joint / share / remainder).
- A place for filing-time reminders, so input screens do not carry them.

## Tax wording to verify

- 'Injured spouse' must stay visible somewhere (IRS term; different from 'innocent spouse').
- The list of debts in the hint must match the Instructions for Form 8379 (past-due federal tax, state income tax, state unemployment compensation debts, child or spousal support, federal nontax debt such as a student loan).
- 'Also owe this debt by law' must keep the meaning of 'legally obligated to pay' (Part I line 4).
- Community property rules change how the refund is split - keep the question even though it can be pre-answered.

## Not checked

- Everything past the dead-end message is from code - the test return is not joint, so no layout, spacing or wrap findings for the real form.
- Help texts (data/injured-spouse-help.ts) not read beyond the subtitle.
- questions_all_open (18) and words are from-code estimates; first_question_y_px is 0 because no question was rendered.

