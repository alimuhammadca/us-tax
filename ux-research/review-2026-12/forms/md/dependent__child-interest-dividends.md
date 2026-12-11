# Child's int. & dividends

- Tab: dependent | Section: Incomes (dependent tab) | Form id: `child-interest-dividends`
- Component: `us-tax-ui/src/app/forms/form-child-interest-dividends.component.ts:61 (template 61-179; field lists 219-236)`
- Purpose: Lets you put your child's bank interest and dividends on your own tax return, so the child does not have to file a return of their own.
- Who needs it: Parents of a child under 19 (or under 24 and a full-time student) whose only income is interest and dividends between about $1,350 and $13,500 - occasional. Not for adult dependents or children with wages.
- Proposed name: **Child's interest and dividends** - If Sample's only income is interest and dividends, you can report it on your return so Sample doesn't have to file.
- Placement: stay on the dependent's tab but under a parent-facing heading (it changes the parents' return, not the child's); hide when the child's age rules it out or when the child's own return is being prepared.

## Scores (1 poor - 5 good)

| Area | Score | Why |
|---|---|---|
| layout | 3 | One-question first window, regular 3-column rows; full width, 13 identical 298 px money boxes, far-right help icons. |
| language | 2 | 'Do you elect ...', 'Form 8814 election', 'nominee', 'PTEP part of the Schedule K-1 ordinary dividends', line numbers in labels; the sidebar abbreviates 'int.'. |
| sections | 3 | Five cards with reasonable titles, but the rare 'Less common amounts' is open by default and 'Eligibility' comes after the amounts. |
| flow | 2 | The user is asked to decide before being told whether the child qualifies or whether it is worth it; the eligibility questions come after the amounts. |
| speed | 3 | Good: amounts come from statements and typing is only an override. Lost again by questions the app can already answer. |
| relevance | 2 | Age and student status are read from the dependent's record but only produce a warning; joint return, custody and estimated payments are asked although other screens hold them. |
| consistency | 3 | Shared look; warnings are orange text with no box or icon, unlike the blue / amber panels on sibling screens. |

## Today

A dependent-only screen (form-child-interest-dividends; no family-head copy) that feeds the parents' return, not the child's. It opens with a two-line intro naming Form 8814, a card titled 'Form 8814 election' and one question, 'Do you elect to report Sample's interest and dividends on your return for 2026?'. On Yes four more cards open: six money boxes in two rows (statement totals appear as grey placeholders such as '120.00 (statements)'), 'Eligibility' (2 Yes/No), 'Which parent can elect' (2 Yes/No, hidden on a joint return) and 'Less common amounts' (7 money boxes, always open). Warnings are orange unboxed lines. 'you' here correctly means the parent.

| Section | Opens when | Questions | Remark |
|---|---|---|---|
| Form 8814 election | always | 1 | orange warnings above the question |
| Sample's interest and dividends | elects = Yes | 6 | statement list or 'No Form 1099-INT ... is entered' + 6 override boxes |
| Eligibility | elects = Yes | 2 | joint return; estimated payments |
| Which parent can elect | elects = Yes and not filing jointly | 2 | second label is 38 words |
| Less common amounts | elects = Yes | 7 | nominee x4, Alaska dividend, PTEP x2 - always open |

Counts: sections 5, questions default 1, questions all open 18, help icons 19, notes 4, words all open 290, height default px 856, height expanded px 1785, first question y px 430

## Findings

- **[High / flow / effort M]** The first and only opening question is 'Do you elect to report Sample's interest and dividends on your return for 2026?' in a card titled 'Form 8814 election'. An ordinary parent does not know what electing means, whether the child qualifies, or which choice costs less tax - and the screen gives no hint until after Yes.
  - Evidence: dependent__child-interest-dividends.default.png; us-tax-ui/src/app/forms/form-child-interest-dividends.component.ts:75-80
  - Recommendation: Lead with what the app knows: 'Sample had $X of interest and dividends in 2026. You can put it on your return so Sample doesn't need to file. Do you want to?' and say when it is not allowed or not needed (under the filing amount). (S5 S9 S13 S20)
- **[High / relevance / effort S]** The app reads the child's age and student status from the dependent's record, but when the child is too old it only prints an orange sentence ('Sample is 25 at the end of 2026: the election is only for a child under 19, or under 24 as a full-time student.') and still asks the question and shows the sidebar item.
  - Evidence: us-tax-ui/src/app/forms/form-child-interest-dividends.component.ts:77 (ageWarning), 318-322
  - Recommendation: Hide the screen (and its sidebar item) when age rules it out; one muted line on the dependent's summary instead. (S7)
- **[Medium / relevance / effort M]** Three answers are asked although the app holds them: 'Does Sample file a joint return for 2026?' (Dependent > Marriage asks 'Was Sample married ...' and '... file a joint return'), 'Did Sample live with you for most of 2026 (you are the custodial parent)?' (Dependent > months lived with you), and 'Were any estimated tax payments made for Sample for 2026 ...?' (the dependent's own Estimated tax payments screen).
  - Evidence: us-tax-ui/src/app/forms/form-child-interest-dividends.component.ts:118-119,127; form-dependent.component.ts:263-267,141; estimated-tax-payments-dependent
  - Recommendation: Show them as facts with a 'change' link to the owning screen; for a child who was never married skip the joint-return question entirely. (S8 S7)
- **[High / language / effort S]** Jargon in visible text: 'Form 8814 election', 'Do you elect', 'Which parent can elect', 'Interest received as a nominee', 'PTEP part of the Schedule K-1 ordinary dividends', 'Of it, private activity bond interest', and line numbers in every money label ('Taxable interest (line 1a)'). The sidebar label is 'Child's int. & dividends' while the page title is 'Child's interest and dividends (Sample)'.
  - Evidence: us-tax-ui/src/app/forms/form-child-interest-dividends.component.ts:66,74,223-235; us-tax-ui/src/app/shell/shell.component.ts:1180
  - Recommendation: Plain names (see rewrites); line numbers to muted text; one name in sidebar and title. (S14 S20)
- **[Medium / language / effort M]** One label is a 38-word conditional: 'Only if you file separately from your spouse, or you and Sample's other parent never married and lived together all year: does the other parent have the higher taxable income?'
  - Evidence: us-tax-ui/src/app/forms/form-child-interest-dividends.component.ts:128; screenshot y=1238-1255
  - Recommendation: Ask it only in the situations it names (filing status and the lived-apart answer are on Filing status); then the label is 'Does Sample's other parent have a higher taxable income than you?'. (S7 S8 S14)
- **[Medium / validation / effort S]** Warnings are plain orange 13.6 px sentences with no icon, box or link: 'Sample's dependent record has no SSN, so Sample's statements can't be matched. Add it on the dependent's record.' sits between the card title and the question.
  - Evidence: dependent__child-interest-dividends.expanded.png y=384; us-tax-ui/src/app/forms/form-child-interest-dividends.component.ts:76,189 (.field-warning #b45309)
  - Recommendation: One warning box style with an icon and a link that opens the dependent's record at the SSN box. (S23 S22)
- **[Medium / prefill / effort M]** Statement amounts are shown well: a linked list of the child's statements and, in each box, a placeholder like '120.00 (statements)'; the note says 'Type an amount only to replace the statements for that line.' But a placeholder is grey and looks empty, and the six boxes are shown even when every statement is entered.
  - Evidence: us-tax-ui/src/app/forms/form-child-interest-dividends.component.ts:89-109, placeholderFor :271-274
  - Recommendation: Show the statement totals as read-only values with 'from Sample's statements - change' and open an override box only on 'change'. (S9 S26)
- **[Medium / reveal / effort S]** 'Less common amounts' (nominee interest and dividends x4, Alaska Permanent Fund dividends, two 'PTEP' boxes) is open by default for everyone who answers Yes - 348 px, 7 boxes that almost nobody fills.
  - Evidence: dependent__child-interest-dividends.expanded.png tile 2; metrics section 'Less common amounts' 7 fields
  - Recommendation: Closed 'Less common situations' disclosure; open only when a saved value is inside. (S6)
- **[Medium / other / effort S]** When the gross amount is $13,500 or more the screen warns ('the election is only for a child with gross income under $13,500') but nothing tells the user what to do next; when the answer is No a link to 'Kiddie income' appears with the slang name.
  - Evidence: us-tax-ui/src/app/forms/form-child-interest-dividends.component.ts:79-80,111-112
  - Recommendation: Say the consequence and the next step in plain words ('Sample must file their own return - set it up'), linking to the own-return screen. (S24)
- **[Medium / layout / effort M]** Content runs the full 1,057 px card: 13 money boxes all 298 px in three columns; single Yes/No lines 943 px long with the help icon at the right edge.
  - Evidence: data/metrics (card.w 1057) + screenshot
  - Recommendation: Reading column of 760-860 px; boxes sized by content (money 160 px); help icon directly after the label. (S2 S15)
- **[Medium / flow / effort M]** Buttons are 'Reset' (left) and 'Save' (right) only. There is no Back / Next on a dependent's tab, the bar is not sticky, and after Save nothing says what is next for this child.
  - Evidence: screenshot bottom bar; us-tax-ui/src/app/shell/shell.component.ts:2757-2758 (the dependent tab's order is the single screen 'dependent')
  - Recommendation: Same sticky footer as every other input form: Back / Save / Save and continue, following the dependent tab's own short list. (S4 S24)

## Proposed form

1. **What we found** - shown when: always (screen exists only for a child under 19, or under 24 and a full-time student)
   - (no question) 'Sample's 2026 statements: interest $420, dividends $1,150 (2 statements - view)' or 'No statements for Sample yet - add one / type amounts'
   - (no question) one of: 'Under $1,350: nothing to report, you are done' / '$1,350-$13,500: you can report it on your return' / '$13,500 or more: Sample must file their own return - set it up'
   - _S9 and S13: the app says what it knows before asking._
2. **Your choice** - shown when: amounts are within the allowed range
   - Do you want to put Sample's interest and dividends on your own return? (Yes / No) - with one line on the trade-off
   - _No -> link to '<name>'s own tax return'._
3. **Amounts** - shown when: Yes
   - Read-only totals per line from statements, each with 'change' (opens a money box): interest, tax-exempt interest, ordinary dividends, qualified dividends, capital gain distributions
   - _Typed amounts only when there is no statement._
4. **Checks we could not answer ourselves** - shown when: Yes; only the lines the app cannot answer
   - Not on a joint return and parents live apart only: Did Sample live with you for more nights than with the other parent?
   - Married filing separately / never-married parents living together only: Does Sample's other parent have a higher taxable income than you?
   - Only if nothing is saved on Sample's Estimated tax payments: Did anyone pay 2026 estimated tax in Sample's name?
   - _Joint-return question comes from the Dependent form (read-only)._
5. **Less common situations** - shown when: closed disclosure
   - Interest or dividends on Sample's statements that belong to someone else (4 amounts)
   - Alaska Permanent Fund dividends (Form 1099-MISC box 3)
   - Schedule K-1 dividends already taxed (PTEP) - 2 amounts
   - _Open by default only when a value is saved._

## Label rewrites

| Current | Proposed | Why |
|---|---|---|
| Child's int. & dividends | Sample's interest and dividends on your return | No abbreviation; says what it does. |
| Form 8814 election | Report Sample's interest and dividends on your return? | Plain section title. |
| Do you elect to report Sample's interest and dividends on your return for 2026? | Do you want to put Sample's 2026 interest and dividends on your own tax return? (Form 8814) | 'Elect' is IRS wording. |
| Taxable interest (line 1a) | Interest (taxable) - Form 1099-INT box 1 | Tie to the paper the parent holds; line number to help. |
| Of it, private activity bond interest | Part of the tax-exempt interest from private activity bonds (Form 1099-INT box 9) | Says where it is. |
| Of them, qualified dividends (line 2b) | Qualified dividends (Form 1099-DIV box 1b) | Box reference instead of line. |
| Eligibility | Two checks | Program word. |
| Which parent can elect | Which parent reports it | Plain. |
| Did Sample live with you for most of 2026 (you are the custodial parent)? | Did Sample live with you for more nights in 2026 than with the other parent? | Explains 'custodial'. |
| Were any estimated tax payments made for Sample for 2026, including a 2025 refund applied to them? | Did anyone pay 2026 estimated tax in Sample's name (or apply Sample's 2025 refund to 2026)? | Shorter. |
| Interest received as a nominee | Interest on Sample's statement that belongs to someone else | 'Nominee' explained. |
| PTEP part of the Schedule K-1 ordinary dividends | Dividends on a Schedule K-1 that were already taxed (PTEP) | Still rare, but readable. |

## Notes and help

| Current | Action | Proposed |
|---|---|---|
| You can choose to report Sample's interest and dividends on your own return instead of Sample filing a return - Form 8814 (Parents' Election To Report Child's Interest and Dividends). We take the amounts from Sample's statements. | shorten | If Sample's only income is interest and dividends, you can put it on your return so Sample doesn't have to file. We use Sample's statements. |
| No Form 1099-INT, 1099-DIV, 1099-OID or Schedule K-1 with Sample's SSN is entered. Add them under Statements, or type the amounts below. | keep | No statements for Sample yet. Add Sample's Form 1099-INT or 1099-DIV, or type the amounts here. |
| Type an amount only to replace the statements for that line. | merge | (becomes the 'change' link on each read-only statement total) |
| Sample's dependent record has no SSN, so Sample's statements can't be matched. Add it on the dependent's record. | keep | We can't find Sample's statements because Sample has no Social Security number yet. Add it (link). |
| Then Sample may need to file Sample's own return; the kiddie tax questions are on Kiddie income. | shorten | Then Sample may need their own tax return. Set it up (link). |

## Hide when not relevant

| What | Hide when | The app already knows from |
|---|---|---|
| the whole screen and its sidebar item | child is 24 or older, or 19-23 and not a full-time student on the dependent's record | date of birth + isFullTimeStudent on the dependent's record (already read at us-tax-ui/src/app/forms/form-child-interest-dividends.component.ts:318-322) |
| the whole screen | the app is preparing this dependent's own return (the two are alternatives) - show a one-line note instead | MultiReturnService.returns() dependent_own row |
| 'Does Sample file a joint return for 2026?' | the Dependent form says not married (or under 16) | Dependent form: marriedAtYearEnd / filesJointReturn |
| 'Did Sample live with you for most of 2026?' | months lived with you is 7 or more on the Dependent form | Dependent form: monthsLivedWithTaxpayer |
| '... does the other parent have the higher taxable income?' | filing jointly (done), or single / head of household with no 'lived together all year' situation | Filing status form |
| 'Were any estimated tax payments made for Sample' | Sample's Estimated tax payments screen has amounts (answer is Yes)  | estimated-tax-payments-dependent saved data |
| 'Less common amounts' | no saved value inside | this form |

## Ask once

| Question | Also asked on | Should live on |
|---|---|---|
| Does Sample file a joint return for 2026? | dependent (Marriage) | dependent |
| Did Sample live with you for most of 2026? | dependent (months lived with you) | dependent |
| Estimated tax payments made for Sample | estimated-tax-payments-dependent | estimated-tax-payments-dependent (or drop that screen for a child with no own return) |
| Full-time student | dependent | dependent (already read from there - good) |

## Fill in for the user

| Field | From | How shown |
|---|---|---|
| All six amounts | the child's Forms 1099-INT, 1099-DIV, 1099-OID and Schedules K-1 matched by SSN (already done, shown as placeholders) | read-only totals with the statement named and a 'change' link |
| Joint return / custody / estimated payments | Dependent form, Filing status, Estimated tax payments | read-only facts with 'change' |

## Input speed

- Typical user: A parent whose 10-year-old has one Form 1099-INT and one 1099-DIV already entered (estimate).
- Today: 1 click Yes + 2 to 4 Yes/No clicks + scrolling 2 windows past 13 empty-looking money boxes; 0 typing when statements are in.
- After: 1 click (Yes) and Save; everything else shown as known facts (estimate).
- Biggest saving: Dropping the three questions other screens already answer and collapsing 'Less common amounts'.

## Quick wins

- Full name in the sidebar ('Child's interest and dividends').
- Rename the first card and question without 'election / elect'.
- Collapse 'Less common amounts'.
- Box the orange warnings and link the SSN one to the dependent's record.
- Hide the screen when the age warning would fire.

## Bigger changes

- 'What we found' summary first, with the three ranges and the recommended next step.
- Statement totals as read-only values with 'change'.
- Read joint return, custody and estimated payments from their owning screens.

## Questions for the owner

- Should the screen show a comparison (tax if reported on your return vs Sample filing) to help the choice? The app has both calculations.
- When the child's own return is switched on, should this screen disappear or stay with a note?

## Possible defects

- Age over the limit only warns; the election can still be saved Yes (calculation-side handling not checked).
- The unanswered rest of the form is hidden while 'elects' is No, but 'Less common amounts' values typed earlier may stay saved (normalisation on save not checked).

## Suggestions for the standard

- S9 should say that a statement-derived amount is a visible read-only value, not a placeholder inside an empty-looking box.
- A rule for 'either / or' screens (this one vs the child's own return): show only the one that is in play and a one-line pointer to the other.

## Tax wording to verify

- 'Under $1,350 nothing to report' and the $13,500 limit must be taken from the 2026 Form 8814 instructions (the code uses 13,500; the lower filing amount was not checked).
- 'Lived with you for more nights than with the other parent' paraphrases the custodial-parent rule - keep the IRS definition in help.
- Form 8814 can cost more tax than the child filing (no lower rates on the first amounts in some cases, effect on the parents' AGI-based limits); any 'recommended' wording needs the calculation behind it.

## Not checked

- Not opened in a browser; keyboard order, focus and error states are from code only.
- The state with statements on file (the linked list) was read in code, not seen - the test dependent had no SSN.
- Help texts (data/child-interest-dividends-help.ts) were not read in full.
- How the calculation treats a saved Yes for an over-age child.

