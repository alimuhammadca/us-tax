# Uncollected Social Security

- Tab: dependent | Section: Incomes (dependent tab) | Form id: `uncollected-ss-medicare-dependent`
- Component: `us-tax-ui/src/app/forms/form-uncollected-ss-medicare-taxpayer.component.ts:78 (template 78-420; W-2 totals 1264-1296)`
- Purpose: For pay from a firm that treated your dependent as a contractor when they were really an employee, so the Social Security and Medicare tax the firm should have taken is paid with the return.
- Who needs it: A dependent with their own return who was wrongly paid as a contractor and has an IRS letter or files Form SS-8 - very rare.
- Proposed name: **(not listed for a dependent; reached from the job-pay screen)** - Only if a firm took no Social Security or Medicare tax from Sample's pay and Sample was really its employee.
- Placement: merge with the dependent's job-pay screen (a follow-up of 'paid as a contractor'), out of the dependent's sidebar - it applies to almost no dependents.

## Scores (1 poor - 5 good)

| Area | Score | Why |
|---|---|---|
| layout | 2 | About 250 words before the first control at y=654 (fails the 500 px rule); own panel look; chips under the title instead of beside it. |
| language | 2 | Uses the name, but 'them' and 'Sample' alternate; 'reason codes', 'Form SS-8 (Determination of Worker Status for Purposes of Federal Employment Taxes and Income Tax Withholding)', '(Schedule C (Profit or Loss From Business))'. |
| sections | 3 | A single gate, then firm cards with a live result preview (from code) - a sound shape. |
| flow | 3 | Gate first is right, but the user must read three conditions and two exclusions before answering. |
| speed | 4 | 1 click for nearly everyone. |
| relevance | 1 | Listed on every dependent's tab; shows another person's wages; points to a Business income screen that does not exist for a dependent. |
| consistency | 2 | Only dependent screen with this tinted panel, heading-question, and radio options that are sentences; no section title, no Clear. |

## Today

Reuses the family-head component form-uncollected-ss-medicare-taxpayer. The section-by-section analysis of the shared template is in the family-head file for the same component; this file concentrates on what differs for a dependent. Wording uses the child's name, with 'them' mixed in ('Tell us if a firm paid them in 2026 ... when Sample was really its employee'). Under the title sit two chips, 'Forms W-2 (Wage and Tax Statement) on file: 1' and 'Social security wages on Forms W-2: $1,000' - both the family head's figures, shown for a child with no W-2. One tinted panel holds the question as a 16.8 px bold two-line heading, a three-bullet list, a paragraph with nested brackets and two radios with sentence-long options; the first control is at about y=654, below the 500 px line. The capture did not open the firm rows (default and expanded are identical).

| Section | Opens when | Questions | Remark |
|---|---|---|---|
| (gate panel) | always | 1 | heading-as-question, 3 bullets, 1 paragraph, 2 long radio options |
| Firm rows | gate = Yes | 7 | reason code, IRS date + confirm, person-or-business, fill from 1099, name, ID number, got a 1099?, wages - from code, not seen |
| What this adds to the return | a firm has wages | 0 | live preview - from code, not seen |

Counts: sections 1, questions default 1, questions all open 1, help icons 1, notes 1, words all open 250, height default px 856, height expanded px 856, first question y px 654

## Findings

- **[High / defect / effort S]** Two chips under the title state, for a child with no W-2: 'Forms W-2 (Wage and Tax Statement) on file: 1' and 'Social security wages on Forms W-2: $1,000'. The W-2 and the $1,000 are the family head's. Cause (from code): when the dependent's SSN is blank every W-2 passes the SSN filter, and the total is also written into the form's saved data as wages already counted toward the Social Security limit.
  - Evidence: dependent__uncollected-ss-medicare-dependent.default.png y=260; us-tax-ui/src/app/forms/form-uncollected-ss-medicare-taxpayer.component.ts:1281 (skip only when both SSNs are present and differ), :1293-1295 (w2Count, w2SsTotal, model.imports.totalSSWagesTipsRRTAAnd4137); :960-962 (taxpayerSsn = dependent's SSN or null)
  - Recommendation: On a dependent's tab count nothing when the dependent's SSN is unknown (as Employment does) and say 'Add Sample's Social Security number to match W-2s'. (S9)
- **[High / relevance / effort S]** 'Uncollected Social Security' is a permanent Incomes item for every dependent. It concerns a worker misclassified as a contractor who holds an IRS determination or files Form SS-8.
  - Evidence: us-tax-ui/src/app/shell/shell.component.ts:1175
  - Recommendation: Not listed for a dependent; opened from the job-pay screen when a household-work row says 'paid as a contractor', or from 'Less common situations'. (S7 S6)
- **[High / relevance / effort S]** This screen is for the dependent's OWN tax return, yet it is listed for every saved dependent - including one for whom no own return is being prepared. In the screenshots the sidebar's Tax Return section says 'Dependent is claimed on the parents' return' while this screen sits a few lines above it. 
  - Evidence: us-tax-ui/src/app/shell/shell.component.ts:1583-1634 (dependent lists depend only on dependentId); screenshots: sidebar of any dependent__*.expanded.png
  - Recommendation: Show it only after the user has said <name> needs their own return (the app already has that fact); otherwise leave it out of the sidebar and checklist. (S7 S5)
- **[Medium / layout / effort S]** The gate is a tinted panel whose heading is the question itself ('Did Sample work for a firm in 2026 that treated them as an independent contractor when Sample was really an employee?', 16.8 px bold, two lines), followed by 'Choose Yes only if all of these are true ...', three bullets, a paragraph of exclusions, and only then the radios at y=662.
  - Evidence: screenshot y=383-688; metrics first control y 594.6 + 59; heading style h4.screening-question 16.8px
  - Recommendation: Question as a normal label with the radios directly under it; the three conditions as a short 'Yes means' note or in help. (S3 S10 S14 S21)
- **[Medium / language / effort S]** Pronouns alternate: 'Tell us if a firm paid them in 2026 as an independent contractor when Sample was really its employee, and didn't withhold Sample's share'; 'the firm treated them as one, but under IRS rules Sample was an employee'. Nested brackets: 'Business income (Schedule C (Profit or Loss From Business))', '(Form 4137 (Social Security and Medicare Tax on Unreported Tip Income))'. Radio options are sentences: 'Yes — at least one firm fits the description above.' / 'No — none of Sample's work in 2026 fits.' Buttons 'Change my answer'.
  - Evidence: screenshot y=312-662; us-tax-ui/src/app/forms/form-uncollected-ss-medicare-taxpayer.component.ts:103-139
  - Recommendation: Name or 'Sample' consistently; plain Yes / No; form titles once, in help. (S17 S20 S21)
- **[Medium / defect / effort S]** The exclusion paragraph says contractor work 'goes on Business income (Schedule C (Profit or Loss From Business))' - bold text with no link, because a dependent's tab has no Business income screen; 'Tips' is linked.
  - Evidence: screenshot y=594-634; us-tax-ui/src/app/forms/form-uncollected-ss-medicare-taxpayer.component.ts:911 (linkTo null except tips)
  - Recommendation: Remove or reword the Business income pointer on a dependent's tab. (S24)
- **[Low / consistency / effort S]** This is the only screen in the batch with no section title and no Clear; chips sit under the title (elsewhere to the right of it); the panel uses its own tint, border and radius.
  - Evidence: findings/visual_personal.md 'Uncollected Social Security (dependent)'
  - Recommendation: Standard page frame and section card. (S1 S10)
- **[Medium / flow / effort M]** Buttons are 'Reset' (left) and 'Save' (right) only. There is no Back / Next on a dependent's tab, the bar is not sticky, and after Save nothing says what is next for this child.
  - Evidence: screenshot bottom bar; us-tax-ui/src/app/shell/shell.component.ts:2757-2758 (the dependent tab's order is the single screen 'dependent')
  - Recommendation: Same sticky footer as every other input form: Back / Save / Save and continue, following the dependent tab's own short list. (S4 S24)

## Proposed form

1. **Gate** - shown when: only when opened from the job-pay screen ('paid as a contractor' row or 'Less common situations'), or when Sample has a Form 1099-NEC / 1099-MISC entered
   - In 2026, was Sample paid as a contractor for work where Sample was really an employee? (Yes / No) + a two-line 'Yes means' note
   - _Question and radios in the first window._
2. **<Firm name>** - shown when: gate = Yes; one card per firm
   - Pick Sample's Form 1099-NEC / 1099-MISC from this firm, or type the firm's name and tax ID
   - What the firm paid Sample (money) - filled from the 1099
   - Why Sample counts as an employee: IRS letter saying so / other IRS letter / Sample filed or will file Form SS-8 / got both a W-2 and a 1099 from this firm
   - IRS letter only: date of the letter
   - _Running line: 'Added to Sample's wages: $X - Sample's Social Security and Medicare tax: $Y' (the preview that exists today)._
3. **Add another firm** - shown when: bottom
   - Add another firm (button)
   - _Collapsed summaries._

## Label rewrites

| Current | Proposed | Why |
|---|---|---|
| Uncollected Social Security | Paid as a contractor but really an employee | The sidebar label does not say what the screen is about. |
| Did Sample work for a firm in 2026 that treated them as an independent contractor when Sample was really an employee? | In 2026, was Sample paid as a contractor (no W-2, no tax taken out) for work where Sample was really an employee? | One pronoun; plain. |
| Yes — at least one firm fits the description above. / No — none of Sample's work in 2026 fits. | Yes / No | One Yes / No control everywhere. |
| Reason code * | Why Sample counts as an employee (pick one) | 'Reason code' is form wording; options then carry the letter in muted text. |
| Firm's federal identification number * | The firm's tax ID number (EIN - on the Form 1099 it sent) | Says where it is. |
| Wages this firm paid Sample with no social security or Medicare tax withheld (not on a Form W-2) * | What this firm paid Sample in 2026 (not on a W-2) | Shorter. |
| Change my answer | Change the answer | Not first person on a child's screen. |
| Social security wages on Forms W-2: $1,000 | (only when the W-2s are Sample's) Sample's W-2 wages counted for Social Security: $X | Correct person, plain. |

## Notes and help

| Current | Action | Proposed |
|---|---|---|
| Tell us if a firm paid them in 2026 as an independent contractor when Sample was really its employee, and didn't withhold Sample's share of social security and Medicare tax. That pay is added to Sample's wages, and Sample's share of those taxes is figured on the return so the wages count toward Sample's social security record. | shorten | Only if a firm paid Sample as a contractor when Sample was really its employee. We add the pay to Sample's wages and work out Sample's share of Social Security and Medicare tax. |
| Choose Yes only if all of these are true for at least one firm Sample worked for in 2026: (3 bullets) ... This is not for work Sample did as an independent contractor ... Nor is it for tips ... | move to help | Yes means: the firm treated Sample as a contractor, took out no Social Security or Medicare tax, and Sample has an IRS letter saying Sample was an employee or will file Form SS-8. |
| Code G: Sample must file Form SS-8 (Determination of Worker Status ...) on or before the date the return is filed. File it on its own; it isn't attached to the return. The IRS may contact Sample or the firm ... | shorten | Sample must send Form SS-8 to the IRS by the day the return is filed. It is sent separately. |

## Hide when not relevant

| What | Hide when | The app already knows from |
|---|---|---|
| the whole screen | the app is not preparing this dependent's own return | MultiReturnService.returns() has no 'dependent_own' row for this dependent (form-dependent.component.ts:506 ownReturnOn; the sidebar already prints 'Dependent is claimed on the parents' return') |
| the sidebar item | the person is a dependent with no Form 1099-NEC / 1099-MISC of their own | statements matched by the dependent's SSN (loadFirmStatements already does this, us-tax-ui/src/app/forms/form-uncollected-ss-medicare-taxpayer.component.ts:1233) |
| both chips | the dependent's SSN is unknown, or no W-2 carries it | dependent record SSN + W-2 employee SSN |
| 'Business income (Schedule C)' pointer | dependent tab | us-tax-ui/src/app/forms/form-uncollected-ss-medicare-taxpayer.component.ts:911 |
| 'Is this firm a person rather than a business?' | the row was filled from a 1099 whose payer TIN format already tells | the statement's payer TIN |

## Ask once

| Question | Also asked on | Should live on |
|---|---|---|
| Firm name, ID and amount | Form 1099-NEC / 1099-MISC statement | statement ('Fill from a Form 1099-NEC or 1099-MISC' exists - make it the first field) |
| Household work paid as a contractor | employment-dependent (household employer rows route here) | employment row, carried over instead of retyped |

## Fill in for the user

| Field | From | How shown |
|---|---|---|
| Firm name, tax ID, wages | the dependent's 1099-NEC / 1099-MISC (already offered as a pick list) | first field of the firm card |
| Wages already counted toward the Social Security limit | the dependent's own W-2s and unreported tips | read-only line - only the dependent's |

## Input speed

- Typical user: Any dependent - nearly all answer No (estimate).
- Today: Read about 250 words, 1 click, Save; and a chip that says the child has a W-2 with $1,000.
- After: 0: not shown (estimate).
- Biggest saving: Not listing the screen for dependents; question above the fold for those who do need it.

## Quick wins

- Do not count W-2s when the dependent's SSN is unknown; hide both chips then.
- One pronoun for the child.
- Question as a label with plain Yes / No directly under it.
- Remove the Business income pointer on a dependent's tab.
- Rename the sidebar item.

## Bigger changes

- Unlist for dependents; open from the job-pay screen.
- Firm card that starts from the 1099 statement.

## Questions for the owner

- May this screen leave the dependent's sidebar?
- Should the family head's W-2 wages ever be saved into a dependent's Form 8919 data (it happens today when the dependent has no SSN)?

## Possible defects

- With no SSN on the dependent's record, every household W-2 is counted as the dependent's: the chips show the family head's W-2 and $1,000, and the total is stored in the form's imports (line 8 wage base of Form 8919) - code-confirmed at :1281-1295; whether the calculation re-reads W-2s itself was not checked.
- 'Business income (Schedule C)' pointer with no such screen on a dependent's tab.
- Listed when no own return is prepared.

## Suggestions for the standard

- Add a relevance rule for whole screens: a screen that feeds a return that is not being prepared is not listed (applies to all own-return screens on a dependent's tab).
- Dependent tabs need a written wording rule: 'you' always means the signed-in parent; the dependent is always named. Shared components must take every pronoun from the who-helper - a lint for literal 'you / your / I' in shared templates would catch the misses.
- S14 should forbid a question rendered as a heading; S17 should forbid sentence-long Yes / No options.

## Tax wording to verify

- The reason codes (A, C, G, H) are fixed by Form 8919; plain option texts must map one-to-one and keep the letter visible.
- 'Will file Form SS-8 by the day the return is filed' is the code G condition - do not soften it.
- 'Paid as a contractor ... really an employee' must not invite genuine contractors: keep the IRS-letter / SS-8 condition in the visible 'Yes means' note.

## Not checked

- Not opened in a browser; keyboard order, focus and error states are from code only.
- Firm rows, reason-code follow-ups and the result preview were read in code only (the capture never answered the gate Yes).
- Whether the calculation uses the saved import or recomputes the W-2 total.
- Help texts for the dependent not read.

