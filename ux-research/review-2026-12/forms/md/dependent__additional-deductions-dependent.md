# Additional deductions (Schedule 1-A)

- Tab: dependent | Section: Deductions (dependent tab) | Form id: `additional-deductions-dependent`
- Component: `us-tax-ui/src/app/forms/form-additional-deductions.component.html:1 (dependent card 22-29; car loan 190-300); us-tax-ui/src/app/forms/form-additional-deductions.component.ts:188 (perPersonParts false for a dependent)`
- Purpose: For interest your dependent paid on a loan for a new car bought for personal use - it can be deducted on the dependent's own return.
- Who needs it: A dependent with their own return who took out a car loan in their own name after 2024 for a new U.S.-assembled vehicle - very rare (a minor cannot normally sign a loan; a few student dependents aged 18-23).
- Proposed name: **<name>'s car loan interest (only when it can apply)** - Interest on a loan in Sample's own name for a new car can be deducted on Sample's own return.
- Placement: move into the dependent's own-return flow as a conditional card ('Less common situations'); a whole Deductions section holding this one screen on every child's tab is not justified.

## Scores (1 poor - 5 good)

| Area | Score | Why |
|---|---|---|
| layout | 2 | The only question sits at about y=569, under a 3-line intro and a text-only card (fails the 500 px rule); six Yes/No stacked 62 px apart; one box drops 17 px beside a wrapped label. |
| language | 3 | Vehicle questions are plain and well explained; the intro describes things not asked; sidebar name 'Additional deductions (Schedule 1-A)' says nothing to a parent. |
| sections | 3 | Gate card + vehicle card is a sound shape; the extra text-only card and a gate in its own card are waste. |
| flow | 3 | Gate first, then the vehicle; six eligibility tests are asked after the amounts instead of before. |
| speed | 3 | 1 click for nearly everyone; a real case is 3 typed fields + 7 clicks, or less with a Form 1098-VLI. |
| relevance | 1 | A car-loan screen on every dependent's tab including small children, own return or not; Schedule C / E / F boxes for someone with no business screens. |
| consistency | 3 | Shared look; title 'Additional deductions (Sample)' while the sidebar adds '(Schedule 1-A)'. |

## Today

Reuses the family-head component form-additional-deductions in a cut-down mode: tips, overtime and the senior deduction are not asked, only car loan interest. The section-by-section analysis of the shared template is in the family-head file for the same component; this file concentrates on what differs for a dependent. The intro is the full form's ('New for 2026: deductions for qualified tips, qualified overtime pay, interest on a loan for a new car, and seniors 65 or older. Tell us about Sample's tips, overtime and car loan ...'). A text-only card 'On Sample's own return' then says only the car loan is entered here, which pushes the single gate question down to about y=569. After Yes a 'Vehicle 1' card of 794 px opens: VIN, interest, loan date, six Yes/No tests one per line, three boxes for interest already deducted on Schedules C, E and F, and a refinancing block.

| Section | Opens when | Questions | Remark |
|---|---|---|---|
| On Sample's own return | dependent tab | 0 | text-only card, 116 px |
| Car loan interest | always | 1 | gate |
| Vehicle 1 (repeats) | gate = Yes | 16 | 3 boxes, 6-7 Yes/No, 3 business-interest boxes, refinanced + 3 |

Counts: sections 3, questions default 1, questions all open 17, help icons 17, notes 3, words all open 290, height default px 856, height expanded px 1605, first question y px 569

## Findings

- **[High / relevance / effort S]** 'Additional deductions (Schedule 1-A)' is the only item under Deductions on every dependent's tab. On a dependent it asks one thing: a car loan taken out by the dependent. A child under 18 cannot normally take out a loan, and nothing uses the age, the own-return switch or the presence of a Form 1098-VLI (Vehicle Loan Interest Statement) with the dependent's SSN.
  - Evidence: us-tax-ui/src/app/shell/shell.component.ts:1186,1623; us-tax-ui/src/app/forms/form-additional-deductions.component.ts:188
  - Recommendation: List it only when the own return is on and the dependent is 18 or older, or when a Form 1098-VLI for the dependent is on file. (S7 S5)
- **[High / relevance / effort S]** This screen is for the dependent's OWN tax return, yet it is listed for every saved dependent - including one for whom no own return is being prepared. In the screenshots the sidebar's Tax Return section says 'Dependent is claimed on the parents' return' while this screen sits a few lines above it. 
  - Evidence: us-tax-ui/src/app/shell/shell.component.ts:1583-1634 (dependent lists depend only on dependentId); screenshots: sidebar of any dependent__*.expanded.png
  - Recommendation: Show it only after the user has said <name> needs their own return (the app already has that fact); otherwise leave it out of the sidebar and checklist. (S7 S5)
- **[High / language / effort S]** Intro not adapted to the cut-down mode: 'New for 2026: deductions for qualified tips, qualified overtime pay, interest on a loan for a new car, and seniors 65 or older. Tell us about Sample's tips, overtime and car loan; the senior deduction is figured from the date of birth. They go on Schedule 1-A (Additional Deductions).' The next card then says 'Only the car loan interest deduction is entered here.' A deduction for seniors is mentioned on a child's screen.
  - Evidence: dependent__additional-deductions-dependent.expanded.png y=270-291 and y=382-399
  - Recommendation: One line for the dependent mode; fold the 'tips and overtime come from the W-2' sentence into help. (S1 S21)
- **[Medium / layout / effort S]** The first and only default question is at about y=569 on screen: title, a two-line intro, a 116 px text-only card 'On Sample's own return', then the 'Car loan interest' card. The first window shows no control at 768 px high.
  - Evidence: metrics first control y 510.1 + 59; section 'On Sample's own return' fields 0, h 116
  - Recommendation: Remove the text-only card; question directly under a one-line intro. (S3 S10)
- **[Medium / relevance / effort S]** Each vehicle shows 'Interest deducted on Schedule C (business)', 'Interest deducted on Schedule E (rental, royalty, partnership, S corporation)' and 'Interest deducted on Schedule F (farm)'. A dependent's tab has no business, rental or farm screens.
  - Evidence: screenshot y=1205-1260; dependent sidebar lists (us-tax-ui/src/app/shell/shell.component.ts:1169-1188)
  - Recommendation: Leave these three boxes out on a dependent's tab. (S7)
- **[Medium / flow / effort M]** Six tests are asked as six stacked Yes/No lines after the amounts: 'Is it new - its original use starts with the buyer (not a used vehicle)?', 'Is it a car, minivan, van, SUV, pickup truck or motorcycle with a gross vehicle weight rating under 14,000 lbs?', 'Did its final assembly take place in the United States?', 'Was it bought for personal use ...?', 'Is the loan secured by a first lien on the vehicle?', 'Was the loan taken out by the buyer (in their name)?'. A No to any of them makes the amounts pointless; a warning then explains the vehicle is excluded.
  - Evidence: screenshot y=809-1150; us-tax-ui/src/app/forms/form-additional-deductions.component.html:228-237
  - Recommendation: Ask the tests first as one checklist ('All of these are true: ...') and reveal VIN / interest / date only when they pass; or take them from the Form 1098-VLI. (S11 S6 S26)
- **[Medium / language / effort S]** 'Was the loan taken out by the buyer (in their name)?' - on a dependent's screen the buyer should be the dependent: the deduction on Sample's return needs Sample to be the one who owes the loan. The label does not say so, and a parent who co-signed or took the loan for the child will answer Yes.
  - Evidence: screenshot y=1118; us-tax-ui/src/app/forms/form-additional-deductions.component.html rowYesNo labels
  - Recommendation: 'Is the loan in Sample's own name?' (S20)
- **[Low / layout / effort S]** The lemon-law sentence ('If a defective vehicle was replaced under a state lemon law, enter the replacement vehicle's VIN.') sits between two rows in label grey with no box; 'Interest deducted on Schedule E (rental, royalty, partnership, S corporation)' wraps and drops its box 17 px.
  - Evidence: screenshot y=1180, 1205-1257; findings/visual_personal.md VP-14
  - Recommendation: Move the lemon-law line to the VIN help; align the row. (S19 S21)
- **[Medium / prefill / effort M]** Good: 'A Form 1098-VLI (Vehicle Loan Interest Statement) with Sample's SSN fills a vehicle with the same VIN.' But this is said in a note, not shown as a result, and the gate is still asked when such a statement exists.
  - Evidence: us-tax-ui/src/app/forms/form-additional-deductions.component.html:26-27
  - Recommendation: When a Form 1098-VLI for the dependent is on file, open with the vehicle card filled and marked 'from Sample's Form 1098-VLI'; no gate. (S5 S9)
- **[Medium / flow / effort M]** Buttons are 'Reset' (left) and 'Save' (right) only. There is no Back / Next on a dependent's tab, the bar is not sticky, and after Save nothing says what is next for this child.
  - Evidence: screenshot bottom bar; us-tax-ui/src/app/shell/shell.component.ts:2757-2758 (the dependent tab's order is the single screen 'dependent')
  - Recommendation: Same sticky footer as every other input form: Back / Save / Save and continue, following the dependent tab's own short list. (S4 S24)

## Proposed form

1. **Gate** - shown when: own return is on AND Sample is 18 or older; skipped when a Form 1098-VLI for Sample is on file
   - Did Sample pay interest in 2026 on a loan in Sample's own name for a new car bought in 2025 or later? (Yes / No)
   - _Question in the first window, no text-only card._
2. **Is the car one that counts?** - shown when: gate = Yes
   - All of these are true (tick list, or Yes / No each): brand new when bought - a car, van, SUV, pickup or motorcycle under 14,000 lbs - final assembly in the United States - bought for personal use - the car is the security for the loan
   - _If any is No: one line 'This car does not qualify' and nothing more is asked._
3. **<Vehicle - VIN>** - shown when: tests pass; filled from Form 1098-VLI when there is one
   - Vehicle identification number (VIN) - 17 characters
   - Interest paid in 2026 (money)
   - Date the loan started (MM/DD/YYYY)
   - _Result line: 'Deduction: $1,140'._
4. **Less common** - shown when: closed line in the card
   - The loan was refinanced -> old balance, new loan amount, old loan date
   - Sample took over the loan because the borrower died
   - _The Schedule C / E / F boxes are not shown on a dependent's tab._

## Label rewrites

| Current | Proposed | Why |
|---|---|---|
| Additional deductions (Schedule 1-A) | Sample's car loan interest | What the dependent copy actually asks. |
| On Sample's own return (card) | (remove the card) | Text-only card. |
| Did Sample pay interest in 2026 on a loan taken out after December 31, 2024 to buy a new vehicle for personal use? | Did Sample pay interest in 2026 on a loan in Sample's own name for a new car bought in 2025 or later? | Adds 'own name'; simpler date. |
| Is it new - its original use starts with the buyer (not a used vehicle)? | Was the car brand new when Sample bought it? | Plain. |
| Is it a car, minivan, van, SUV, pickup truck or motorcycle with a gross vehicle weight rating under 14,000 lbs? | Is it a car, van, SUV, pickup or motorcycle (under 14,000 lbs)? | Shorter. |
| Is the loan secured by a first lien on the vehicle? | Is the car itself the security for the loan (a normal car loan)? | 'First lien' explained. |
| Was the loan taken out by the buyer (in their name)? | Is the loan in Sample's own name? | Names the person. |
| Date the loan was taken out | Date the loan started (MM/DD/YYYY) | Plain; date format. |

## Notes and help

| Current | Action | Proposed |
|---|---|---|
| New for 2026: deductions for qualified tips, qualified overtime pay, interest on a loan for a new car, and seniors 65 or older. Tell us about Sample's tips, overtime and car loan; the senior deduction is figured from the date of birth. They go on Schedule 1-A (Additional Deductions). | shorten | Interest on a loan for a new car that Sample bought for personal use can be deducted on Sample's own return. |
| Only the car loan interest deduction is entered here. Tips and overtime come from Sample's Forms W-2 (box 12 codes TP and TT). A Form 1098-VLI (Vehicle Loan Interest Statement) with Sample's SSN fills a vehicle with the same VIN. | move to help | Tips and overtime deductions come from Sample's W-2 automatically. |
| If a defective vehicle was replaced under a state lemon law, enter the replacement vehicle's VIN. | move to help |  |

## Hide when not relevant

| What | Hide when | The app already knows from |
|---|---|---|
| the whole screen | the app is not preparing this dependent's own return | MultiReturnService.returns() has no 'dependent_own' row for this dependent (form-dependent.component.ts:506 ownReturnOn; the sidebar already prints 'Dependent is claimed on the parents' return') |
| the whole screen and its sidebar item | dependent under 18 at year end and no Form 1098-VLI with the dependent's SSN | date of birth on the dependent's record; 1098-VLI statements |
| 'Interest deducted on Schedule C / E / F' boxes | dependent tab (no business, rental or farm screens) | person kind |
| the gate question | a Form 1098-VLI for the dependent is on file | statements matched by SSN (the note at us-tax-ui/src/app/forms/form-additional-deductions.component.html:26-27 says the match exists) |
| the text-only card 'On Sample's own return' | always | - |

## Ask once

| Question | Also asked on | Should live on |
|---|---|---|
| VIN, interest paid, loan date | Form 1098-VLI statement | the statement (already fills a vehicle with the same VIN) |

## Fill in for the user

| Field | From | How shown |
|---|---|---|
| Vehicle card | Form 1098-VLI with the dependent's SSN | filled card marked 'from Sample's Form 1098-VLI' |
| Age gate | date of birth | screen not listed under 18 |

## Input speed

- Typical user: Any dependent - nearly all answer No (estimate).
- Today: Open the only Deductions item, read an intro about tips, overtime and seniors, scroll at 768 px to find the question, 1 click No, Save.
- After: 0: not listed (estimate).
- Biggest saving: Not listing the screen for children and for dependents without an own return.

## Quick wins

- One-line dependent intro.
- Remove the text-only card so the question is in the first window.
- Hide the Schedule C / E / F boxes for a dependent.
- 'Is the loan in Sample's own name?'
- Sidebar name without '(Schedule 1-A)'.

## Bigger changes

- Hide by age / own return / statement.
- Eligibility tests before amounts.
- Statement-first vehicle card.

## Questions for the owner

- May the Deductions section disappear from a dependent's tab unless this screen applies?
- A dependent's qualified tips and overtime: is the W-2 (box 12 codes TP / TT) the only source, with no screen to correct it on a dependent's tab?

## Possible defects

- Intro mentions tips, overtime and a seniors deduction that the dependent copy does not ask (confirmed in the screenshot).
- 'Was the loan taken out by the buyer (in their name)?' does not tie the loan to the dependent - a parent's loan could be entered on the child's return.
- Listed when no own return is prepared.

## Suggestions for the standard

- Add a relevance rule for whole screens: a screen that feeds a return that is not being prepared is not listed (applies to all own-return screens on a dependent's tab).
- Cut-down modes of shared components need their own title and intro (see Income adjustments).
- A 'checklist gate' pattern for several pass / fail tests would shorten this and the clean-vehicle screens.

## Tax wording to verify

- 'Bought in 2025 or later' paraphrases 'loan taken out after December 31, 2024' - the test is the loan date, not the purchase date; keep the loan date in the question or help.
- 'The car itself is the security for the loan' must keep the first-lien requirement.
- 'Under 18 cannot take out a loan' is contract law by state, not a tax rule - hide by age only as a default and keep the screen reachable on request.

## Not checked

- Not opened in a browser; keyboard order, focus and error states are from code only.
- Second tile of the expanded capture (refinancing block bottom) was viewed only at its top.
- How a Form 1098-VLI fills a vehicle was not seen (no such statement on the test dependent).
- The family-head tips / overtime / senior parts are outside this file.

