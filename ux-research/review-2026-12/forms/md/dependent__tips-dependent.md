# Tips

- Tab: dependent | Section: Incomes (dependent tab) | Form id: `tips-dependent`
- Component: `us-tax-ui/src/app/forms/form-tip-income-taxpayer.component.ts:84 (template 84-500; W-2 counter 942-946)`
- Purpose: For tips your child received that are not already in box 1 of their W-2 - so the tips are taxed and Social Security tax on them is paid.
- Who needs it: A dependent with their own return who worked for tips (waiting tables, delivery) and did not report all of them to the employer - rare.
- Proposed name: **<name>'s tips** - Only for tips that are not already in box 1 of Sample's W-2.
- Placement: merge into the dependent's job-pay screen as a 'Less common situations' line (it applies to few dependents) - or keep as a screen listed only when the own return is on and a W-2 hints at tips.

## Scores (1 poor - 5 good)

| Area | Score | Why |
|---|---|---|
| layout | 2 | Gate in the first window; employer card 1,000 px with four indents, boxes 460 / 885 / 943 px wide, sentence placeholders, a heading repeated as its own label. |
| language | 3 | Most labels use the child's name through the who-helper; three tick boxes still say 'I received ...'; W-2 box numbers help; 'RRTA', 'FMV', 'substantiated' remain. |
| sections | 2 | Sub-headings inside a card inside a grey panel; rare items share the card with the two common amounts. |
| flow | 3 | Gate first, then common amounts, then rare ones - right order; but the wage-base block and government / railroad items interrupt every employer. |
| speed | 3 | A non-tipped child: 1 click. A tipped one: 4 typed fields per employer if the W-2 is linked. |
| relevance | 2 | Listed without an own return; railroad and government-employer items for a teenager; counter shows the household's W-2s. |
| consistency | 2 | Native blue radios and 'Remove' as a plain red link differ from every other dependent screen; chip count disagrees with Employment. |

## Today

Reuses the family-head component form-tip-income-taxpayer. The section-by-section analysis of the shared template is in the family-head file for the same component; this file concentrates on what differs for a dependent. It opens well: one question, 'Did Sample receive tip income that was not fully reported to Sample's employer in 2026?', worded with the child's name, inside the first window. A green chip says 'Forms W-2 (Wage and Tax Statement) on file: 1' although this child has no W-2 - it counts the household's. After Yes each employer is a card about 1,000 px tall with 12 boxes: name, EIN, two required money boxes, 'Allocated tips (W-2 box 8)', 'Other tip details', a grey panel of three 'I received ...' tick boxes and a wage-base pair. Radios here are the browser's small blue ones, not the green rings used on sibling screens.

| Section | Opens when | Questions | Remark |
|---|---|---|---|
| (gate) | always | 1 | good plain gate with the name |
| Employer 1 (repeats) | gate = Yes | 12 | name, EIN, total tips, reported tips, allocated tips, under-$20 tips, 3 tick boxes with amounts, RRTA question, SS wages / tips |
| Available Forms W-2 | W-2s matching the SSN and not yet linked | 0 | 'Bring into form' list - from code, not seen |

Counts: sections 3, questions default 1, questions all open 37, help icons 37, notes 3, words all open 590, height default px 856, height expanded px 3667, first question y px 381

## Findings

- **[High / defect / effort S]** The chip 'Forms W-2 (Wage and Tax Statement) on file: 1' is green on the screen of a child who has no W-2: it counts every W-2 in the household, not the child's. Employment (same child) says 0. A parent reads that the child has a W-2.
  - Evidence: dependent__tips-dependent.expanded.png x=1060-1368 y=197; us-tax-ui/src/app/forms/form-tip-income-taxpayer.component.ts:942-946 (w2Count = entriesForForm('w-2')().length, no SSN filter) - the family head's single W-2 is the one counted (findings/visual_personal.md VP-10)
  - Recommendation: Count only W-2s whose employee SSN is this dependent's, as the employer rows already do ('These Forms W-2 match Sample's SSN'). (S9)
- **[High / relevance / effort S]** This screen is for the dependent's OWN tax return, yet it is listed for every saved dependent - including one for whom no own return is being prepared. In the screenshots the sidebar's Tax Return section says 'Dependent is claimed on the parents' return' while this screen sits a few lines above it. 
  - Evidence: us-tax-ui/src/app/shell/shell.component.ts:1583-1634 (dependent lists depend only on dependentId); screenshots: sidebar of any dependent__*.expanded.png
  - Recommendation: Show it only after the user has said <name> needs their own return (the app already has that fact); otherwise leave it out of the sidebar and checklist. (S7 S5)
- **[Medium / language / effort S]** Inside a screen that otherwise says 'Sample', the three tick boxes speak as the child: 'I received tips from a government employer subject only to Medicare tax (1.45%)', 'I received non-cash tips (property, tickets, merchandise, etc.)'. The hint under the records box says 'For your records'.
  - Evidence: dependent__tips-dependent.expanded.png y=890, 997; us-tax-ui/src/app/forms/form-tip-income-taxpayer.component.ts:320,339,292
  - Recommendation: 'Sample got tips from a government employer ...' / 'Sample got tips that were not money ...'. (S20)
- **[Medium / relevance / effort S]** For a dependent the rare items are in every employer card: 'This employer is a railroad employer covered by the Railroad Retirement Tax Act (RRTA, W-2 box 14a)', 'These tips are from railroad (RRTA) work', government employer 'subject only to Medicare tax', and a 'Social Security wage base' pair to type when no W-2 is linked.
  - Evidence: us-tax-ui/src/app/forms/form-tip-income-taxpayer.component.ts:314-400,406-455
  - Recommendation: Keep total tips / reported tips / allocated tips; everything else in one closed 'Less common' line per employer. (S6 S7)
- **[Medium / layout / effort S]** Employer card: money placeholders are sentences ('Enter total cash/charge tips', 'Enter tips reported', 'Enter W-2 box 3'); the sub-heading 'Allocated tips (W-2 box 8)' is followed by a label with the same words; left edges at 401, 418, 442 and 456 px; a 16 px black note with an inline icon is larger than the questions.
  - Evidence: dependent__tips-dependent.expanded.png y=596-1300; findings/visual_personal.md 'Tips (dependent)'
  - Recommendation: '0.00' placeholders, no duplicate heading, one indent level, notes smaller than questions. (S10 S15 S16 S19 S21)
- **[Medium / consistency / effort S]** Yes / No here are small native radios with 16 px labels; Dependent, Own children, Capital gain/loss and seven other dependent screens use the 20 px green ring. 'Remove' is a bare red word; elsewhere it is a red-outlined pill.
  - Evidence: screenshot y=390 (radios), y=467 (Remove); metrics distinct radio styles; findings/visual_personal.md VP-6
  - Recommendation: One Yes / No control and one Remove style. (S17 S12)
- **[Medium / prefill / effort M]** Good: a W-2 matching the child's SSN pre-fills an employer row ('Pre-filled from Form W-2 ...') and the wage base is then read-only. But the capture opened three empty employers, each a full 1,000 px card - an empty card is as tall as a filled one, and there is no collapsed summary.
  - Evidence: us-tax-ui/src/app/forms/form-tip-income-taxpayer.component.ts:150-153,406-423; metrics sections Employer 1-3 each 1001 px
  - Recommendation: Collapsed summary per employer ('Acme Diner - tips $2,100, reported $1,800'); only the one being edited is open. (S12 S13)
- **[Low / validation / effort S]** The EIN turns required only when the row needs Form 4137, with a 60-word warning ('... You can save this form without it, but the return will not compute until the EIN is provided - the IRS rejects e-filed returns with b...').
  - Evidence: us-tax-ui/src/app/forms/form-tip-income-taxpayer.component.ts:173-183
  - Recommendation: Short message at the box ('Needed for Form 4137 - it is box b of the W-2'); take it from the linked W-2 when there is one. (S23 S26)
- **[Medium / layout / effort M]** Content runs the full 1,057 px card: two 460 px columns for money and 885-943 px boxes for single amounts.
  - Evidence: data/metrics (card.w 1057) + screenshot
  - Recommendation: Reading column of 760-860 px; boxes sized by content (money 160 px); help icon directly after the label. (S2 S15)
- **[Medium / flow / effort M]** Buttons are 'Reset' (left) and 'Save' (right) only. There is no Back / Next on a dependent's tab, the bar is not sticky, and after Save nothing says what is next for this child.
  - Evidence: screenshot bottom bar; us-tax-ui/src/app/shell/shell.component.ts:2757-2758 (the dependent tab's order is the single screen 'dependent')
  - Recommendation: Same sticky footer as every other input form: Back / Save / Save and continue, following the dependent tab's own short list. (S4 S24)

## Proposed form

1. **Gate** - shown when: always (screen exists only when the own return is on; better: a line under 'Less common situations' of Sample's job pay)
   - Did Sample get tips in 2026 that Sample did not report to the employer? (Yes / No)
   - _If a W-2 of Sample shows allocated tips (box 8) the app says so and opens step 2 itself._
2. **<Employer name>** - shown when: gate = Yes; one card per employer, pre-filled from Sample's W-2 when there is one
   - Employer (picked from Sample's W-2s, or typed name + EIN)
   - All tips Sample got at this job (money)
   - Tips Sample reported to the employer (money)
   - Allocated tips, W-2 box 8 (from the W-2; typed only without one)
   - If box 8 has an amount: Can Sample show from records that the real unreported tips were less? -> amount
   - _Running line: 'Unreported tips for this job: $300'._
3. **Less common for this job** - shown when: closed line inside the card
   - Tips in months with under $20 of tips (money)
   - Some tips were not money -> value
   - Government employer with Medicare tax only -> amount
   - Railroad employer -> compensation, tips from railroad work
   - Social Security wages and tips (boxes 3 and 7) when the W-2 is not entered
4. **Add another employer** - shown when: bottom
   - Add another employer (button)
   - _Collapsed summaries for the others._

## Label rewrites

| Current | Proposed | Why |
|---|---|---|
| Tip income (Sample) | Sample's tips | Shorter title. |
| Did Sample receive tip income that was not fully reported to Sample's employer in 2026? | Did Sample get tips in 2026 that Sample did not report to the employer? | Shorter; same meaning. |
| Total cash and charge tips received * | All tips Sample got at this job in 2026 (cash and card) | Plain. |
| Tips reported to the employer * | Tips Sample reported to the employer (W-2 box 7 usually shows them) | Says where to look - check wording. |
| I received tips from a government employer subject only to Medicare tax (1.45%) | This employer is a government body that takes only Medicare tax from Sample's pay | Third person; plain. |
| I received non-cash tips (property, tickets, merchandise, etc.) | Some tips were not money (tickets, goods) | Third person. |
| Non-cash tips — fair market value | What those tips were worth | 'FMV' removed. |
| Substantiated unreported tips (if lower than allocated) * | Tips Sample can show from records, if less than box 8 | Plain. |
| Social Security wage base (enter if no W-2 on file for this employer) | From Sample's W-2 for this job (only if the W-2 isn't entered) | Plain heading. |
| Forms W-2 (Wage and Tax Statement) on file: 1 | Sample's W-2s entered: 0 | Correct count, neutral. |

## Notes and help

| Current | Action | Proposed |
|---|---|---|
| Tell us about tips Sample received in 2026 that aren't in box 1 of Sample's Form W-2 (Wage and Tax Statement): cash and charge tips not reported to the employer, tips under $20 in a month, allocated tips, and tips received as items such as tickets. | shorten | Only for tips that are not already in box 1 of Sample's W-2. |
| These tips stay on Form 1040, line 1c but are not put on Form 4137 (Social Security and Medicare Tax on Unreported Tip Income). To get railroad retirement credit, report them to the employer. | move to help |  |
| Records are not filed with Sample's return, but the IRS expects a daily tip record kept each workday (a tip diary, or copies of bills and credit or debit card charge slips) and may disallow the lower amount without it. See IRS Pub. 531 (Reporting Tip Income). | shorten | Keep a daily tip record - the IRS can ask for it. |

## Hide when not relevant

| What | Hide when | The app already knows from |
|---|---|---|
| the whole screen | the app is not preparing this dependent's own return | MultiReturnService.returns() has no 'dependent_own' row for this dependent (form-dependent.component.ts:506 ownReturnOn; the sidebar already prints 'Dependent is claimed on the parents' return') |
| railroad and government-employer items | no W-2 of this dependent shows box 14 RRTA / Medicare-only wages - keep under 'Less common' | the dependent's W-2s (employee SSN match) |
| 'Social Security wage base' boxes | a W-2 for this employer is linked (already done) | us-tax-ui/src/app/forms/form-tip-income-taxpayer.component.ts:406-455 |
| EIN box | the row is filled from a W-2 (EIN known) | W-2 box b |

## Ask once

| Question | Also asked on | Should live on |
|---|---|---|
| Employer name and EIN | W-2 statement | W-2 (pick it, don't retype) |
| Unreported tips feed the Social Security wage limit | uncollected-ss-medicare-dependent reads them (already automatic) | this screen |

## Fill in for the user

| Field | From | How shown |
|---|---|---|
| Employer, EIN, allocated tips, boxes 3 and 7 | the dependent's W-2 (already done by 'Bring into form') | pre-filled card marked 'from Sample's W-2 - change on the W-2' |
| Gate answer | W-2 box 8 > 0 | 'Sample's W-2 shows allocated tips of $X' and the card opens |

## Input speed

- Typical user: A parent of a 17-year-old who waited tables, W-2 entered, $300 of cash tips not reported (estimate). Most dependents: answer No.
- Today: No: 1 click. Yes: 1 click + bring in the W-2 + 2 money amounts + scroll a 1,000 px card with 9 irrelevant boxes.
- After: No: 0-1 click. Yes: 2 money amounts in a card that fits one window (estimate).
- Biggest saving: Shorter employer card; correct W-2 count so the parent is not sent looking for a W-2 that is not the child's.

## Quick wins

- Count only the dependent's W-2s in the chip.
- Third-person tick-box labels.
- '0.00' placeholders; remove the duplicated 'Allocated tips (W-2 box 8)' heading.
- Same Yes / No control and Remove pill as sibling screens.

## Bigger changes

- Collapsed employer summaries.
- Rare items behind one line per employer.
- Fold into the job-pay screen for dependents.

## Questions for the owner

- For dependents, may Tips, Uncollected Social Security and Medicaid waiver become lines inside the job-pay screen instead of three sidebar items?

## Possible defects

- W-2 counter shows the household's W-2 count on a dependent's screen (code-confirmed: no SSN filter in bindW2Count).
- Listed when no own return is prepared.

## Suggestions for the standard

- Dependent tabs need a written wording rule: 'you' always means the signed-in parent; the dependent is always named. Shared components must take every pronoun from the who-helper - a lint for literal 'you / your / I' in shared templates would catch the misses.
- Statement counters must use the person scope of the screen; state it in S9.
- S12 should require a collapsed state for repeated cards taller than one window.

## Tax wording to verify

- 'Tips Sample reported to the employer (W-2 box 7 usually shows them)': box 7 is Social Security tips and can differ from tips reported (wage-base cap) - verify before adding the hint.
- Allocated tips must be included in income unless records show less (Form 4137 instructions) - keep that rule visible when shortening.

## Not checked

- Not opened in a browser; keyboard order, focus and error states are from code only.
- The pre-filled-from-W-2 state and the 'Available Forms W-2' list were read in code, not seen (the test child had no W-2).
- Tiles 2-3 of the expanded screenshot (employers 2 and 3) are repeats and were not examined in detail.
- Help texts for the dependent not read.

