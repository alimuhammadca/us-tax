# Tips

- Tab: taxpayer | Section: Incomes | Form id: `tips-taxpayer`
- Component: `C:/us-tax/us-tax-ui/src/app/forms/form-tip-income-taxpayer.component.ts:84`
- Spouse copy: `tips-spouse` - Separate component (form-tip-income-spouse.component.ts) with the same structure and spouse wording; expanded capture is 3,738 px vs 3,718 px (three empty employer cards in both). The dependent tab (tips-dependent) reuses the family-head file with who.* wording, so only the spouse file is a hand copy. No difference that changes the recommendations.
- Purpose: Tell us about tips that are not already counted in your W-2 pay - tips you did not report to your employer, and 'allocated tips' in box 8 of the W-2.
- Who needs it: People who work for tips (servers, bartenders, drivers, stylists) AND have tips their employer did not put in W-2 box 1. Occasional among tipped workers, rare overall; nobody without a tipped job needs it.
- Proposed name: **Tips not on your W-2** - For tips you did not report to your employer and for allocated tips (W-2 box 8).
- Placement: stay in Incomes directly under Employment, renamed 'Tips not on your W-2'; hide for people without wages. Could become a block opened from Employment's 'Anything unusual about your pay?' list instead of its own sidebar item.

## Scores (1 poor - 5 good)

| Area | Score | Why |
|---|---|---|
| layout | 2 | Gate is in the first window. In the card (tips-taxpayer.expanded.png) the second row of labels touches the boxes of the first row (0 px), boxes are 460 / 885 / 943 px wide for money amounts, borderless grey fills, and the railroad note is 16 px black text while everything around it is 12.8 px. |
| language | 3 | The intro and gate are plain. Inside the card: 'Substantiated unreported tips (if lower than allocated)', 'Medicare-only government tips (1.45%)', 'Non-cash tips - fair market value', 'RRTA compensation (W-2 box 14a)', 'Social security wage base'; placeholders are instructions ('Enter FMV of non-cash tips'). |
| sections | 3 | One card per employer is the right unit and a per-employer 'less common' panel exists; but sub-headings duplicate labels and the panel is a box inside a card. |
| flow | 2 | The statement picker comes last, after the user has been told 'No employers added yet' and has probably added an empty card by hand; two Add buttons at the end. |
| speed | 2 | Name, EIN, allocated tips (box 8), reported tips (box 7) and the wage figures are all on the W-2, but the user must find and press 'Bring into form' to get them, otherwise types them. Counts per card 31 help icons across three cards. |
| relevance | 3 | Good single gate; rare items are behind ticks. But the gate is asked of people with no job and no W-2, and the railroad Yes/No shows on every card. |
| consistency | 2 | Hand-built: 16 px blue browser radios, red text 'Remove' with no pill, own grey gate panel, two differently labelled Add buttons, a header pill counting all W-2s. |

## Today

The form opens well: title, a two-line intro and one Yes/No in a grey panel ('Did you receive tip income that was not fully reported to your employer in 2026?') at y = 322. Yes shows 'No employers added yet' with 'Add an employer'; each employer is a card with up to 16 fields in two columns: name, EIN, total tips, tips reported, allocated tips, tips under $20, a grey 'less common situations' panel with three tick-boxes and a railroad Yes/No, and a W-2 line at the foot. The W-2 that is on file is offered only at the very bottom, under all the cards, in 'Available Forms W-2 (Wage and Tax Statement) (1)' with 'Bring into form'. The capture shows three empty employer cards (3,718 px) while the one W-2 still waits in the picker.

| Section | Opens when | Questions | Remark |
|---|---|---|---|
| (no title) gate panel | always | 1 | Grey panel, 16 px question, no section title, no Clear - unlike every other section on the app. |
| Employer N (card per employer) | gate = Yes and Add an employer / Bring into form | 16 | Sub-headings 'Allocated tips (W-2 box 8)' (repeated as the field label right under it), 'Other tip details', 'Social security wage base (from Form W-2)'. A grey panel inside the card holds the less-common ticks. |
| Available Forms W-2 (Wage and Tax Statement) (N) | a W-2 with this person's SSN is not linked to a card | 0 | Placed after all cards and after 'Add another employer'; a second 'Add employer' button follows it. |

Counts: sections 3, questions default 1, questions all open 14, help icons 11, notes 4, words all open 330, height default px 856, height expanded px 3718, first question y px 322

## Findings

- **[High / flow / effort M]** The W-2 on file is offered at the bottom of the page ('Available Forms W-2 (Wage and Tax Statement) (1) ... Click Bring into form to add a pre-filled row') after three empty 'Employer' cards; the first thing shown after Yes is 'No employers added yet: Add an employer'.
  - Evidence: tips-taxpayer.expanded.png: Employer 1 at y 400, picker heading at y 3434; metrics buttons 'Bring into form' y 3501
  - Recommendation: After Yes, list this person's W-2 employers first ('Which job were the tips from?') with one click to start a card from each; 'Another employer' is the last option. (S5, S9, S11, S26)
- **[High / prefill / effort M]** A W-2 with allocated tips in box 8 already tells the app this form is needed, yet the gate is unanswered and the user has to know what 'not fully reported' means.
  - Evidence: template: picker shows 'Box 8 allocated' and 'Box 7 SS tips' per W-2 but the gate is not pre-answered
  - Recommendation: When a W-2 has box 8 > 0, open the form with that employer's card started and say why ('Your W-2 from Bella's shows $620 of allocated tips in box 8'). (S5, S9)
- **[Medium / layout / effort S]** In each employer card the labels 'Total cash and charge tips received *' and 'Tips reported to the employer *' sit directly under the name and EIN boxes with no gap; the sub-heading 'Allocated tips (W-2 box 8)' is followed by a field label with the same words.
  - Evidence: tips-taxpayer.expanded.png y 534-563 and y 643-663
  - Recommendation: Standard 20-24 px question gap; delete the duplicate sub-heading. (S19, S10)
- **[Medium / layout / effort S]** Money amounts sit in 460 px, 885 px and 943 px boxes (allocated tips and tips under $20 are full width; the ticked sub-amounts 885 px), all borderless grey.
  - Evidence: metrics distinct widths 460x12, 885x9, 943x6
  - Recommendation: Money fields 160 px, visible 1 px border, right-aligned with $. (S15, S16)
- **[Low / language / effort S]** Placeholders give instructions and vanish on typing: 'Employer legal name', 'Enter total cash/charge tips', 'Enter tips reported', 'Enter total under-$20 tips', 'Enter FMV of non-cash tips', 'Enter W-2 box 3'.
  - Evidence: screenshot y 534-796; template placeholders
  - Recommendation: Remove instruction placeholders; keep only a format example for the EIN. (S14, S16)
- **[Medium / language / effort S]** 'Do you have adequate records showing your actual unreported tips are less than the allocated amount?' then 'Substantiated unreported tips (if lower than allocated) *', a 60-word blue box ending 'the return will not compute until you either enter the substantiated total here ... or change the "adequate records" answer', a note about tip diaries and 'Describe your records (optional) ... not filed with your return'.
  - Evidence: template allocated-tips block (from code, not seen - no allocated amount in the capture)
  - Recommendation: Ask 'Did you keep a daily record of your tips that shows you got less than this?' Yes -> 'Tips you actually received and did not report'. One-line note about keeping the record; drop the description box. (S20, S21, S26)
- **[Medium / relevance / effort S]** Every card shows the railroad Yes/No 'These tips are from railroad (RRTA) work' below a tick 'This employer is a railroad employer covered by the Railroad Retirement Tax Act (RRTA, W-2 box 14a)' - two railroad questions, one of them outside the tick that should own it.
  - Evidence: tips-taxpayer.expanded.png y 1105-1300
  - Recommendation: One tick 'This is a railroad job'; show its amount and the consequence only when ticked. Pre-tick when the W-2 has box 14a railroad codes (already detected as rRTAAutoFillSourceLabel). (S6, S7, S8)
- **[Low / language / effort S]** Railroad note in 16 px black: 'These tips stay on Form 1040, line 1c but are not put on Form 4137 (Social Security and Medicare Tax on Unreported Tip Income). To get railroad retirement credit, report them to the employer.'
  - Evidence: tips-taxpayer.expanded.png y 1262-1300
  - Recommendation: 'We count these tips as income but do not add Social Security and Medicare tax. Tell your employer about them to get railroad retirement credit.' in the standard note style. (S20, S21)
- **[Medium / validation / effort S]** EIN is optional until an amount makes it required, then a paragraph appears: 'Form 4137 ... needs the EIN of every employer with unreported or allocated tips. You can save this form without it, but the return will not compute until the EIN is provided - the IRS rejects e-filed returns with blank EINs on Form 4137.'
  - Evidence: template EIN block; findings/incomes.md IN-12
  - Recommendation: Field message: 'Enter the employer's EIN (box b of the W-2).' Take it from the W-2 whenever the card is linked. (S18, S23, S9)
- **[Medium / speed / effort M]** 'Tips reported to the employer *' is typed by hand although W-2 box 7 (Social security tips) holds the tips the employer was told about for nearly every worker.
  - Evidence: template: box 7 is read for the wage base but not offered as the reported amount
  - Recommendation: Prefill from box 7 with the source named and editable (see caution: box 7 stops at the Social Security wage limit). (S9, S26)
- **[Medium / other / effort M]** No result line: after typing total and reported tips the user is not told what is added to income or that extra Social Security and Medicare tax will be charged.
  - Evidence: template has no computed total
  - Recommendation: Per card: 'Tips added to your income: $1,240. Social Security and Medicare tax on them: about $95.' (S13)
- **[Low / consistency / effort S]** Two Add buttons at the bottom: 'Add another employer' (inside the list) and 'Add employer' (after the picker), plus 'Add an employer' in the empty state - three labels for one action.
  - Evidence: metrics buttons y 3365 and 3561; template
  - Recommendation: One 'Add another employer' at the foot of the list. (S12)
- **[Low / consistency / effort S]** Each card has 'Clear' (pill) and 'Remove' (red text, no pill); the gate has no section frame; radios are 16 px blue browser radios.
  - Evidence: tips-taxpayer.expanded.png y 467, 389
  - Recommendation: Standard item card: Remove with confirmation only; standard Yes/No control. (S12, S17, S24)
- **[Medium / relevance / effort M]** The form is in the sidebar for everyone, including people with no W-2 and no job; the green pill 'Forms W-2 (Wage and Tax Statement) on file: 1' counts all W-2s.
  - Evidence: tips-taxpayer.default.png
  - Recommendation: Show Tips only when the person has wages (a W-2 on file or Employment = Yes) or ticked a tipped-work scenario; drop the pill. (S7)
- **[Medium / other / effort S]** Nothing connects this form to the 2026 deduction for tips (Additional deductions, Schedule 1-A), which a tipped worker will look for under a sidebar item called 'Tips'.
  - Evidence: sidebar label 'Tips'; deduction lives on additional-deductions-taxpayer
  - Recommendation: Add one line at the end: 'Looking for the tax break on tips? It is under Deductions.' with a link; consider renaming this item 'Tips not on your W-2'. (S1, S8)

## Proposed form

1. **(no box) opening question** - shown when: the person has wages; skipped and stated as a fact when a W-2 has box 8 > 0
   - In 2026, did you get tips that are not included in your W-2 pay?
   - _No = done. Under the question, one muted line: 'Tips you reported to your employer are already in your W-2.'_
2. **Which job were the tips from?** - shown when: step 1 = Yes
   - Tick the job(s): one line per W-2 on file (employer, box 8 amount if any) + 'An employer whose W-2 I have not entered'
   - _Each tick creates an employer card already filled with name, EIN, box 8, box 7 and box 3. W-2s with box 8 > 0 are pre-ticked._
3. **Employer card: '<Employer name>'** - shown when: per ticked job
   - All tips you got at this job in 2026 (cash and card)
   - Tips you told this employer about (prefilled from W-2 box 7)
   - Allocated tips (W-2, box 8) - shown read-only from the W-2; typed only for a hand-entered employer
   - (only when box 8 > 0) Did you keep a daily tip record that shows you got less than the box 8 amount?
   - (if Yes) Tips your record shows you got and did not report
   - Tips from months when you got less than $20 at this job (optional)
   - _Result line: 'Tips added to your income: $X. Extra Social Security and Medicare tax: about $Y.' Hand-entered employer also asks name, EIN, Social Security wages (box 3) and tips (box 7). Collapsed summary when not being edited._
4. **Less common for this job (closed, inside the card)** - shown when: user opens it, or a W-2 marker pre-ticks one
   - This is a railroad job -> Railroad pay (W-2, box 14)
   - This is a government job where only Medicare tax is taken from my pay -> Tips from that job
   - Some tips were given as things (tickets, goods) -> Their value
   - _Plain sub-group, no nested box._
5. **(link line)** - shown when: always at the end
   - _'Looking for the 2026 tax break on tips? See Deductions > Additional deductions.'_

## Label rewrites

| Current | Proposed | Why |
|---|---|---|
| Did you receive tip income that was not fully reported to your employer in 2026? | In 2026, did you get tips that are not included in your W-2 pay? (tips you did not tell your employer about, or 'allocated tips' in box 8) | Names the two real cases; 'not fully reported' is abstract. |
| Total cash and charge tips received * | All tips you got at this job in 2026 (cash and card) | Plain; says it is the full-year total. |
| Tips reported to the employer * | Tips you told this employer about | Active voice. |
| Allocated tips (W-2 box 8) | Allocated tips (W-2, box 8) | Keep - it matches the paper; remove the duplicate heading. |
| Do you have adequate records showing your actual unreported tips are less than the allocated amount? | Did you keep a daily tip record that shows you got less than the box 8 amount? | Says what 'adequate records' means. |
| Substantiated unreported tips (if lower than allocated) * | Tips your record shows you got and did not report | 'Substantiated' is jargon. |
| Tips not reported because under $20 in any month | Tips from months when you got less than $20 at this job | The rule is per month per employer. |
| I received tips from a government employer subject only to Medicare tax (1.45%) | This is a government job where only Medicare tax is taken from my pay | The user can check a pay stub for that. |
| Non-cash tips - fair market value | Value of tips given as things (tickets, goods) | Avoids 'fair market value' in the label; keep the term in help. |
| This employer is a railroad employer covered by the Railroad Retirement Tax Act (RRTA, W-2 box 14a) | This is a railroad job | One tick; law name in help. |
| Social security wage base (from Form W-2) | (remove heading) 'Social Security wages and tips come from your W-2 from <employer>.' | 'Wage base' is internal; the line needs no heading. |
| Employer legal name (placeholder) | (none) | 'Legal name' worries users; the W-2 name is what is wanted. |

## Notes and help

| Current | Action | Proposed |
|---|---|---|
| Tell us about tips you received in 2026 that aren't in box 1 of your Form W-2 (Wage and Tax Statement): cash and charge tips not reported to the employer, tips under $20 in a month, allocated tips, and tips received as items such as tickets. | shorten | Only for tips that are not already in your W-2 pay. Tips you reported to your employer are already counted. |
| Pre-filled from Form W-2 (Wage and Tax Statement): <employer>. Review and correct if needed. To change what came from the W-2, correct the W-2. | keep | From your W-2 from <employer>. To change these amounts, open the W-2. |
| Form 4137 (Social Security and Medicare Tax on Unreported Tip Income) needs the EIN of every employer with unreported or allocated tips. You can save this form without it, but the return will not compute until the EIN is provided ... | shorten | Enter the employer's EIN (box b of the W-2). |
| The answer says you have adequate records showing your actual unreported tips are less than the allocated amount in box 8 ... the return will not compute until you either enter the substantiated total here ... or change the "adequate records" answer ... | shorten | Enter the amount your record shows, or answer No to use the box 8 amount. |
| Records are not filed with your return, but the IRS expects a daily tip record kept each workday (a tip diary, or copies of bills and credit or debit card charge slips) and may disallow the lower amount without it. See IRS Pub. 531 (Reporting Tip Income). | shorten | Keep the record. The IRS can ask for it. |
| For your records - not filed with your return. Note the type of record, where it's stored, and how long it is kept. | cut |  |
| These Forms W-2 (Wage and Tax Statement) match your SSN but aren't linked to any employer row above. Click Bring into form to add a pre-filled row. | merge | Becomes the first question after Yes: 'Which job were the tips from?' with the W-2 employers as choices. |
| From W-2 box 14a code '<code>' - confirm this is RRTA compensation. Uncheck the box above to clear if it's not. | shorten | Your W-2 shows railroad pay (box 14). Untick if this is not a railroad job. |

## Hide when not relevant

| What | Hide when | The app already knows from |
|---|---|---|
| The whole form (sidebar entry) | the person has no wages (no W-2 on file and Employment not Yes) and no tipped-work scenario ticked | W-2 statements by SSN; employment form; Select tax scenarios |
| Opening question | a W-2 on file has box 8 > 0 (answer is known) | W-2 box 8 (already read for the picker) |
| Daily-record question and amount | allocated tips are blank or 0 (already coded) | this card / W-2 box 8 |
| Employer name, EIN, box 3, box 7 inputs | the card is linked to a W-2 | W-2 statement |
| Railroad amount and note | 'railroad job' not ticked | this card; W-2 box 14 codes |

## Ask once

| Question | Also asked on | Should live on |
|---|---|---|
| Employer name, EIN, allocated tips (box 8), Social Security wages (box 3) and tips (box 7) | Form W-2 statement | the W-2; read-only here |
| Tips received (for the 2026 tips deduction) | Additional deductions (Schedule 1-A) tips part | check whether the deduction screen re-asks tip amounts that this form or the W-2 already has; one owner per amount |
| Railroad employer | asked twice on this card (tick + Yes/No) | one tick on the card |

## Fill in for the user

| Field | From | How shown |
|---|---|---|
| Employer name, EIN | W-2 employer name and box b | card title and a muted line 'From your W-2 - open' |
| Allocated tips | W-2 box 8 | read-only amount with source |
| Tips you told this employer about | W-2 box 7 | prefilled, editable, 'from W-2 box 7' |
| Social Security wages and tips | W-2 boxes 3 and 7 | one sentence, no fields (already done when a W-2 matches) |
| Railroad job tick | W-2 box 14 railroad codes | pre-ticked with the reason |

## Input speed

- Typical user: A restaurant server with one W-2 that shows allocated tips in box 8 and no tip diary (estimate of the typical case).
- Today: Gate Yes; scroll past the empty state to find 'Bring into form' (or add a card and type name, EIN, box 8); type total tips and reported tips; answer the records question; about 6 clicks, 2-5 typed values, 1.5-2 screens (estimate).
- After: Form opens with the card filled from the W-2; type total tips (or accept box 7 + box 8), answer the record question; 2 clicks, 1 typed value, one screen (estimate).
- Biggest saving: Starting the card from the W-2 automatically and prefilling reported tips from box 7.

## Quick wins

- Move the W-2 picker above the employer cards and reword it as a question.
- Delete the duplicate 'Allocated tips (W-2 box 8)' sub-heading and the instruction placeholders.
- Merge the two railroad controls into one tick.
- One Add button label; Remove with confirmation; drop per-card Clear.
- Shorten the EIN and 'adequate records' messages; remove 'will not compute'.
- Add the link to the tips deduction.

## Bigger changes

- Auto-open with a prefilled card when a W-2 has box 8 > 0.
- Prefill 'tips you told this employer about' from box 7 and show a per-card result line.
- Hide the form for people without wages; consider folding it into Employment.

## Questions for the owner

- May 'Describe your records (optional)' be removed (it is not filed and not used)?
- May reported tips be prefilled from W-2 box 7?
- Should Tips stay a sidebar item or become a block inside Employment?
- Should the sidebar label change, given the 2026 tips deduction lives elsewhere?

## Possible defects

- With a W-2 on file and three hand-added cards, every card shows 'Social security wages (box 3) and tips (box 7) will be read from your Form W-2' although none of the cards is linked to that W-2 (hasMatchingW2() looks at the form, not the card) - misleading when the employers differ (from code + screenshot y 1370).
- The grey gate panel has no section title and no heading element; screen-reader users get no landmark for the first question.
- Two buttons carry different labels for the same addEmployer action at the page foot.

## Suggestions for the standard

- Rule for statement pickers: statements that can start a row are offered BEFORE the empty state and the Add button, never after the list.
- Rule: a sidebar name must not promise a benefit that lives on another form without a link to it.

## Tax wording to verify

- W-2 box 7 is capped by the Social Security wage limit, so for very high earners it can be less than tips reported; the prefill must stay editable.
- Allocated tips must be counted as income unless the worker has records showing a smaller amount; the reworded question must keep 'daily record'.
- Tips under $20 in a month at one employer are income but are not charged Social Security and Medicare tax; the label must keep 'per month, at this job'.
- Railroad tips are not put on Form 4137; do not word the railroad tick as only informational.
- 'Tips given as things' are valued at fair market value - keep the term in help.

## Not checked

- Allocated-tips follow-up questions and the W-2-linked card state were read from code (the capture had empty hand-added cards).
- Help texts in data/tips-help.ts not read in full.
- Whether Additional deductions re-asks tip amounts was not verified (outside this batch).
- Keyboard order not tested.

