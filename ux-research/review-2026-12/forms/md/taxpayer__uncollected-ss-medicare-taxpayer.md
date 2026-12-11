# Uncollected Social Security

- Tab: taxpayer | Section: Incomes | Form id: `uncollected-ss-medicare-taxpayer`
- Component: `us-tax-ui/src/app/forms/form-uncollected-ss-medicare-taxpayer.component.ts:77`
- Spouse copy: `uncollected-ss-medicare-spouse` - A separate file (1,263 lines) with the same template; differences are the title label, radio names and the missing 'Filing jointly? Each spouse files their own Form 8919 ...' note. The Family Head's file is also reused on the dependent tab (uncollected-ss-medicare-dependent) with the dependent's name. Should be one component.
- Purpose: If a company paid you as a freelancer (no tax taken out) when you were really its employee, tell us here: the pay is treated as wages and you pay only the employee's half of Social Security and Medicare tax instead of the full self-employment tax.
- Who needs it: Workers who believe they were wrongly treated as contractors AND have an IRS letter, have filed (or will file) Form SS-8, or got both a W-2 and a 1099 from the same firm - very rare.
- Proposed name: **Paid as a contractor, really an employee** - A company paid you with no tax taken out although you were its employee - pay the employee's share of Social Security and Medicare tax.
- Placement: move out of the general Incomes list: offer it from the Form 1099-NEC / Business income ('Were you really an employee?') and from 'Select tax scenarios'; if it stays, place next to Employment under its new name.

## Scores (1 poor - 5 good)

| Area | Score | Why |
|---|---|---|
| layout | 2 | The answer sits at 595 px under 200 px of conditions (S3: under 500); a grey box with the question as a heading, browser radios with sentence labels, two pills. |
| language | 2 | The gate idea is plain, but the name 'Uncollected Social Security' means nothing to a user, the test mentions 'reason codes on this screen' before any are visible, and form titles are nested in double brackets. |
| sections | 3 | Per-firm cards with sub-groups and a collapsed summary are close to the standard; the first sub-group is an IRS code picker. |
| flow | 3 | Gate first is right; inside a firm the reason code comes before the firm's name and amount, and a 'do you really have the letter?' re-check follows. |
| speed | 3 | Can fill a firm from a Form 1099-NEC / 1099-MISC and shows the resulting tax - good; the rare user still needs ~8 answers per firm. |
| relevance | 2 | Listed for every person, spouse and dependent; nothing ties it to having a Form 1099-NEC / 1099-MISC, which nearly every real case has. |
| consistency | 2 | Hand-built: screening-block, attribution-banner, preview-banner, accordion, browser radios; separate spouse file; the capture tool could not even open the gate because its radios are non-standard. |

## Today

Two grey pills under the title ('Forms W-2 (Wage and Tax Statement) on file: 1', 'Social security wages on Forms W-2: $1,000'), a three-line subtitle, then a grey box whose heading is the gate question in 17 px bold: 'Did you work for a firm in 2026 that treated you as an independent contractor when you were really an employee?' Under it, before the answer, are a three-bullet test and a paragraph of two cross-links with form titles in double brackets ('Business income (Schedule C (Profit or Loss From Business))'); the Yes/No radios come last, at about 595 px, worded as sentences. After Yes (from code, not seen) each firm is an accordion card with four sub-groups led by an IRS 'Reason code *' list (A, C, G, H), plus warnings about returns that 'won't compute', and a preview 'What this adds to the return' with the tax worked out.

| Section | Opens when | Questions | Remark |
|---|---|---|---|
| (gate box, no title) | always | 1 | question as heading, ~120 words before the radios, options 'Yes - at least one firm fits the description above.' / 'No - none of your work in 2026 fits.' |
| Firm N (repeats, accordion) | gate Yes | 8 | sub-groups: Why this firm is listed / Firm identification / Other firm details / Amount; from code, not seen |
| What this adds to the return | a firm has wages | 0 | computed preview with a 'How this is figured on Form 8919' disclosure; from code, not seen |

Counts: sections 1, questions default 1, questions all open 1, help icons 1, notes 1, words all open 240, height default px 856, height expanded px 856, first question y px 595

## Findings

- **[High / language / effort S]** The sidebar and page name 'Uncollected Social Security' does not say what the screen is for; the user's situation is 'my employer paid me as a contractor'.
  - Evidence: shell.component.ts:983; screens/incomes/uncollected-ss-medicare-taxpayer.default.png y=196
  - Recommendation: Rename to the situation (see proposed_name). (S1 S20)
- **[High / layout / effort S]** The gate's Yes/No is the last thing in the box (y=595-660), after a 17 px bold question, 'Choose Yes only if all of these are true ...' with three bullets, and a paragraph with two links. The radios read 'Yes - at least one firm fits the description above.' / 'No - none of your work in 2026 fits.'
  - Evidence: screens/incomes/uncollected-ss-medicare-taxpayer.default.png y=385-685; metrics firstY 594.6
  - Recommendation: Question, then Yes/No directly under it (standard control); the three conditions become a short 'Yes means' hint or follow-up questions after Yes. (S3 S17 S21)
- **[High / language / effort S]** Third bullet of the test: 'One of the reason codes on this screen applies (code G covers anyone who files Form SS-8 (Determination of Worker Status for Purposes of Federal Employment Taxes and Income Tax Withholding) by the date the return is filed).' - refers to codes the user has not seen and prints a 14-word form title.
  - Evidence: screens/incomes/uncollected-ss-medicare-taxpayer.default.png y=543-570
  - Recommendation: Replace with the three real situations in words: 'you have an IRS letter saying you were an employee', 'you have asked or will ask the IRS to decide (Form SS-8)', 'the firm gave you both a W-2 and a 1099'. (S20 S14)
- **[Medium / language / effort S]** Cross-links print nested titles: 'that goes on Business income (Schedule C (Profit or Loss From Business)).' and 'those go on Tips (Form 4137 (Social Security and Medicare Tax on Unreported Tip Income)).'
  - Evidence: screens/incomes/uncollected-ss-medicare-taxpayer.default.png y=595-640
  - Recommendation: 'That goes on Business income.' 'Those go on Tips.' (S20 S21)
- **[High / flow / effort M]** Inside a firm the first field is 'Reason code *' with options like 'C - Other IRS correspondence saying an employee (also a section 530 employee)', followed for A/C by 'Confirm: do you have the IRS determination letter ...?' with 'Yes - you have it and can produce it if asked.' The firm's name and the amount come after. (from code, not seen)
  - Evidence: us-tax-ui/src/app/forms/form-uncollected-ss-medicare-taxpayer.component.ts:808-811 and firm card template
  - Recommendation: Start with the firm (pick its Form 1099-NEC / 1099-MISC, which fills name, number and amount), then one plain question 'Which is true for this firm?' with the three situations; the app stores the code. Drop the separate confirm - the option text already says 'I have the letter'. (S11 S14 S26)
- **[High / validation / effort M]** Blocking warnings inside the card: 'You can save without it, but the return won't compute until it's filled in.' (missing firm number, with the instruction to 'type the word unknown') and 'This combination will block the return from computing. ... Do ONE of the following:' (code H without a 1099). (from code, not seen)
  - Evidence: us-tax-ui/src/app/forms/form-uncollected-ss-medicare-taxpayer.component.ts firm card info-notes
  - Recommendation: Make impossible combinations unselectable (offer 'the firm gave me both a W-2 and a 1099' only when the 1099 question is Yes); a tick box 'I could not get the firm's number' instead of typing 'unknown'. (S23 S26)
- **[High / relevance / effort M]** Listed on every person tab including dependents; yet a real case almost always has a Form 1099-NEC or 1099-MISC from the firm on file.
  - Evidence: shell.component.ts:544-553, 983-984, 1175
  - Recommendation: Offer from the statement: on a Form 1099-NEC (and in Business income) ask 'Were you really this firm's employee?' and route here; keep the sidebar item only when chosen in 'Select tax scenarios' or data exists. (S5 S7)
- **[Low / other / effort S]** Header pills 'Forms W-2 (Wage and Tax Statement) on file: 1' and 'Social security wages on Forms W-2: $1,000' appear before the user has said the screen applies.
  - Evidence: screens/incomes/uncollected-ss-medicare-taxpayer.default.png y=261
  - Recommendation: Remove from the header; the wage-limit fact belongs in the result ('You already paid Social Security tax on $1,000 of wages'). (S9 S21)
- **[Low / speed / effort S]** Good: 'Fill from a Form 1099-NEC or 1099-MISC' fills the firm row; firms collapse to a summary line ('- $4,200 - Code G') when there are more than two; a live preview shows 'Added to your wages' and 'Your share of social security and Medicare tax, owed with the return'. (from code, not seen)
  - Evidence: us-tax-ui/src/app/forms/form-uncollected-ss-medicare-taxpayer.component.ts firm card / preview-banner
  - Recommendation: Keep all three; the preview is the model for S13. Word the summary without 'Code G'. (S9 S12 S13)
- **[Medium / consistency / effort M]** Is the same pay also entered as self-employment income? The gate text says contractor work 'goes on Business income', but a Form 1099-NEC used here could also be claimed on Business income - the screen does not say whether it is removed there.
  - Evidence: us-tax-ui/src/app/forms/form-uncollected-ss-medicare-taxpayer.component.ts sourceStatementEntryId (not traced into compute)
  - Recommendation: State it on the firm card: 'We take this Form 1099-NEC out of your business income.' - and make that true. (S8)
- **[Medium / accessibility / effort S]** Gate radios are 16 px browser inputs inside long labels; the capture script could not operate them (expanded state equals default), which suggests non-standard markup for assistive tools too.
  - Evidence: screens/incomes/uncollected-ss-medicare-taxpayer.default.png; data/metrics uncollected-ss-medicare-taxpayer.expanded.json (H 856, same as default)
  - Recommendation: Shared Yes/No control with a proper group label. (S17 S25)

## Proposed form

1. **Start** - shown when: always (form listed only when relevant)
   - In 2026, did a company pay you as a contractor (no tax taken out) when you were really its employee?  Yes / No
   - _Hint, two lines: Yes only if you have an IRS letter, have asked or will ask the IRS to decide, or got both a W-2 and a 1099. When opened from a Form 1099-NEC the firm is already started and the gate is Yes._
2. **The firm (card per firm)** - shown when: Yes
   - Pick the firm's Form 1099-NEC / 1099-MISC (fills name, tax number, amount) - or enter by hand: firm name; did a person or a company hire you?; tax number (or 'I could not get it'); what it paid you with no tax taken out
   - _Card title 'Firm 1 - <name>'; collapsed summary '<name> - $4,200'._
3. **Why you were an employee** - shown when: firm entered
   - Which is true for this firm? - The IRS sent me a letter deciding I was an employee - I have another IRS letter saying so - I have asked, or will ask before I file, the IRS to decide (Form SS-8) - The firm gave me both a W-2 and a 1099 for the same job
   - (letter options) Date on the IRS letter
   - (SS-8 option) reminder to send Form SS-8 by the filing date
   - _Only valid options are offered; no code letters._
4. **What this changes** - shown when: a firm has an amount
   - (read-only) Added to your wages: $X - Your share of Social Security and Medicare tax: $Y - We removed this 1099 from your business income (if applicable)
   - 'How this is worked out' disclosure
5. **Add another firm** - shown when: after the first
   - Add a firm

## Label rewrites

| Current | Proposed | Why |
|---|---|---|
| Uncollected Social Security | Paid as a contractor but really an employee | Sidebar and page name. |
| Did you work for a firm in 2026 that treated you as an independent contractor when you were really an employee? | In 2026, did a company pay you as a contractor (no tax taken out) when you were really its employee? |  |
| Yes - at least one firm fits the description above. / No - none of your work in 2026 fits. | Yes / No | Standard control. |
| Reason code | Which is true for this firm? | Codes belong to the program. |
| A - Filed Form SS-8 and got an IRS determination letter: an employee | The IRS sent me a letter deciding I was this firm's employee |  |
| C - Other IRS correspondence saying an employee (also a section 530 employee) | I have another IRS letter saying I was an employee |  |
| G - Filed Form SS-8 (by the date the return is filed), no reply yet | I have asked, or will ask before I file, the IRS to decide (Form SS-8) - no answer yet |  |
| H - Got a Form W-2 and a Form 1099-MISC or 1099-NEC from this firm | The firm gave me both a W-2 and a 1099 for the same job |  |
| Is this firm a person (an individual) rather than a business? | Did a person hire you, rather than a company? |  |
| Firm's federal identification number | The firm's tax number (EIN - on the 1099 it sent) |  |
| Wages this firm paid you with no social security or Medicare tax withheld (not on a Form W-2) | What the firm paid you in 2026 with no tax taken out (do not include pay on a W-2) |  |
| Date of the IRS determination or correspondence | Date on the IRS letter |  |
| What this adds to the return | What this changes |  |

## Notes and help

| Current | Action | Proposed |
|---|---|---|
| Tell us if a firm paid you in 2026 as an independent contractor when you were really its employee, and didn't withhold your share of social security and Medicare tax. That pay is added to your wages, and your share of those taxes is figured on the return so the wages count toward your social security record. | shorten | If a company paid you as a contractor when you were really its employee, we treat the pay as wages and work out your half of Social Security and Medicare tax. |
| Choose Yes only if all of these are true for at least one firm you worked for in 2026: The pay wasn't for work as an independent contractor ... The firm didn't withhold your share ... One of the reason codes on this screen applies ... | shorten | Yes only if you have an IRS letter, have asked (or will ask) the IRS to decide, or got both a W-2 and a 1099 from the firm. |
| This is not for work you did as an independent contractor: that goes on Business income (Schedule C (Profit or Loss From Business)). Nor is it for tips you didn't report to an employer: those go on Tips (Form 4137 ...). | shorten | Genuine freelance work goes on Business income. Unreported tips go on Tips. |
| Code G: you must file Form SS-8 (Determination of Worker Status for Purposes of Federal Employment Taxes and Income Tax Withholding) on or before the date the return is filed. File it on its own; it isn't attached to the return. The IRS may contact you or the firm ... | shorten | You must send Form SS-8 to the IRS by the day you file this return (separately - it is not part of the return). The IRS may contact you or the firm and may not agree. |
| Enter the firm's federal identification number (its EIN, or its SSN if the firm is a person). If you can't get it, type the word unknown. You can save without it, but the return won't compute until it's filled in. | shorten | Enter the firm's tax number, or tick 'I could not get it'. |
| Filing jointly? Each spouse files their own Form 8919. If your spouse also worked for a firm that treated them as an independent contractor, enter it on your spouse's Uncollected Social Security. | keep | If this also happened to your spouse, enter it on your spouse's tab. |

## Hide when not relevant

| What | Hide when | The app already knows from |
|---|---|---|
| Whole form in the sidebar (head, spouse, dependent) | no Form 1099-NEC / 1099-MISC for that person, no saved data, and not chosen in 'Select tax scenarios' | Statements + tax-scenarios-select |
| Dependent-tab copy | dependent has no Form 1099-NEC / 1099-MISC | Statements for the dependent |
| Option 'both a W-2 and a 1099' | no Form W-2 and no 1099 from that firm on file / answered No to the 1099 question | Statements (W-2 employer vs 1099 payer) |
| IRS letter date | option is SS-8 or W-2 + 1099 | reason chosen (already done) |
| Header pills | always | - |
| 'Filing jointly?' note | not married filing jointly | Filing status (isMfj already used) |

## Ask once

| Question | Also asked on | Should live on |
|---|---|---|
| Firm name, tax number, amount paid | Form 1099-NEC / 1099-MISC statement ('Fill from a Form 1099-NEC or 1099-MISC' exists) | Statement; shown here read-only |
| Is this pay self-employment income? | Business income (Schedule C) - the same Form 1099-NEC can be picked there | One of the two, with the other told; this form when the user says 'really an employee' |
| Social Security wages already paid | Forms W-2, Tips (Form 4137) | Statements / Tips (already read) |
| Did you get a Form 1099-MISC or 1099-NEC from this firm? | Statements | Derived from the picked statement |

## Fill in for the user

| Field | From | How shown |
|---|---|---|
| Firm name, tax number, amount | Form 1099-NEC box 1 / 1099-MISC (already offered) | Read-only with 'from your Form 1099-NEC - change' |
| Person or company | the payer's number type on the 1099 | Preselected |
| Wages counted toward the Social Security limit | Forms W-2 boxes 3 and 7, unreported tips (already done) | Inside the result, not a header pill |
| Gate | opened from a statement or from Business income | Yes, with the firm started |

## Input speed

- Typical user: A worker with one Form 1099-NEC who has filed Form SS-8
- Today: Estimate: read ~120 words, gate click, reason code pick, person/business radio, statement pick (fills name, number, amount), 1099 radio = ~6 clicks, 0-3 typed fields, 2 windows
- After: Estimate: gate (or arrive from the statement), statement pick, one 'which is true' click = 3 clicks, 0 typed fields, 1 window
- Biggest saving: Statement first and one plain 'which is true' question instead of code, confirmation and 1099 questions.

## Quick wins

- Rename sidebar and page.
- Put Yes/No directly under the gate question with the standard control.
- Remove the nested form titles in the cross-links and the 'reason codes on this screen' bullet.
- Remove the header pills.
- Word reason options without code letters in the UI.

## Bigger changes

- Statement-first firm card with one 'which is true' question.
- Unselectable invalid combinations instead of 'won't compute' warnings.
- Entry from the Form 1099-NEC / Business income; hide for people with no 1099.
- One component for head, spouse and dependent.

## Questions for the owner

- When a Form 1099-NEC is used here, is it removed from Business income automatically? The screen should say so either way.
- May 'type the word unknown' become a tick box?
- Should dependents see this form at all unless they have a 1099?

## Possible defects

- The expanded capture equals the default (the gate radios could not be operated by the capture script) - worth checking the radios' accessibility markup.
- Separate spouse file lacks the 'Filing jointly?' note and can drift.
- Possible double counting of one Form 1099-NEC on this form and on Business income (not traced in compute).

## Suggestions for the standard

- A rule that a gate's Yes/No sits directly under the question; conditions go in a two-line hint or in follow-ups.
- A rule that IRS code letters are never the option text; the app maps plain statements to codes.
- A rule for 'cannot be obtained' values: a tick box, never a magic word typed into the field.

## Tax wording to verify

- Form 8919 may be used only with reason code A, C, G or H; the plain options must map one-to-one and none may be dropped.
- Code G requires Form SS-8 to be filed on or before the date the return is filed - keep the deadline.
- Code H requires both a W-2 and a 1099 from the same firm for the same year, where the 1099 amount should have been wages.
- 'Employee's half' wording: 6.2% Social Security up to the wage limit plus 1.45% Medicare (Additional Medicare Tax is separate) - do not promise a fixed 7.65%.
- Do not suggest this form as a way to avoid self-employment tax without one of the four situations.

## Not checked

- Everything after the gate (firm cards, warnings, accordion, preview): from code, not seen - the capture did not open the gate.
- Whether compute removes the 1099 from Schedule C.
- Help texts not read; the 1,350-line TypeScript read only for the template and option lists.
- Spouse and dependent copies: default state only.
- words_all_open is an estimate (captured characters / 6) for the gate state.

