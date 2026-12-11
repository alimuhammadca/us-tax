# Earned income credit

- Tab: taxpayer | Section: Deductions | Form id: `earned-income-credit-taxpayer`
- Component: `us-tax-ui/src/app/forms/form-earned-income-credit.component.ts:58 (template 58-285; help in data/earned-income-credit-help.ts; child rules in utils/eic-child.ts)`
- Spouse copy: `earned-income-credit-spouse` - Same component. On a joint return it shows one sentence only ('On a joint return the credit is figured once, for both of you, on <name>'s Earned income credit') and no Reset. Off a joint return it is the spouse's own full copy with 'your spouse' wording ('Could your spouse be a qualifying child of another person for 2026?'). Seen in the capture as the full copy (the test household was not joint), titled 'Earned income credit (spouse)' with 'No date of birth is entered - add it on Identification'.
- Purpose: A credit, often paid as a refund, for people who work and earn a low or moderate income. We work it out from the rest of your return; this page only asks the few things we cannot know and shows which children count.
- Who needs it: Workers with low or moderate earned income, with or without children - common. Irrelevant to anyone whose income is over the limit or who has more than the allowed investment income.
- Proposed name: **Earned income credit** - We work this credit out for you - check the children and answer what is left.
- Placement: stay as its own item but move out of the alphabetical Deductions list into a 'Credits for families and workers' group next to the child credits; do not list the spouse copy on a joint return.

## Scores (1 poor - 5 good)

| Area | Score | Why |
|---|---|---|
| layout | 2 | Four full-width boxes for two questions (S2, S10); the status lines that decide the credit are the faintest text; inside the child card the 'Relationship to you' dropdown touches the next question with no gap, and in the last section the 'Why was it reduced or denied?' dropdown touches 'Since then...' (0 px where 20-24 is expected, S19); a card inside a card for a typed child; help icons at the far right edge of yes/no rows. |
| language | 3 | The intro is honest and plain, and questions use 'you'. But 'qualifying child of another person', 'Age test met', 'for a year after 1996', 'permanently and totally disabled', 'Is the only reason the child is not your dependent that the other parent of the child claims the child (divorced or separated parents)?' and 'not counted - <reason>' are rule-book phrases. |
| sections | 3 | Sections map to the IRS steps rather than to what the user must do: two of the four hold no question, and one holds a rare question everybody must answer. |
| flow | 3 | Reasonable, but the first thing asked is the least likely situation (being someone else's qualifying child), and the one thing users want - will I get it - is never stated. |
| speed | 4 | Very good: most filers answer 2 yes/no and are done, because children, age, home and dependency are read from other screens. |
| relevance | 3 | The form is shown in full to people whose income is far above the limit, and 'Credit reduced or denied before' is a required answer for all. On the other hand joint, separate and married-head-of-household cases are handled. |
| consistency | 3 | Shared frame and save-partial. Differences: child SSN uses a different input directive than Education credits; the denied-before block has different wording and options from the Education credits one; status notes use 'section-instructions' (pale) where Education uses 'auto-answer-note'; bullet list 'statement-rows' for dependents. |

## Today

There is no opening question (the credit is worked out automatically - a good decision). The page opens at 1,190 px with four full-width boxes: 'Who can take the credit' (one yes/no: 'Could you be a qualifying child of another person for 2026?', first question at y=396), 'Qualifying children' (a bullet list from Dependents and a button 'Add a child not on Dependents'), 'Without a qualifying child' (three pale grey status sentences with links) and 'Credit reduced or denied before' (one yes/no). A typed child opens a card inside the card with 6 boxes and 5-6 yes/no questions. Nothing on the page says whether the user is likely to get the credit, or how much; the most important facts ('Age test met...', 'isn't answered yet') are in the palest text on the page.

| Section | Opens when | Questions | Remark |
|---|---|---|---|
| Who can take the credit | always (the question is hidden on a joint return) | 1 | One pale note 'The return's income, statements and other screens decide most of the rules.' and one yes/no in legal wording. Yes shows 'Then you can't take the credit.' but everything below stays. |
| Qualifying children | always | 12 | List from Dependents with 'counted' / 'not counted - reason'. A typed child card: first name, last name, SSN, year of birth, relationship, months, then 5-6 yes/no. Ends with a small verdict line. |
| Without a qualifying child | no child is counted | 0 | Three status sentences drawn from Identification, Standard or itemized deductions and Address - nothing to answer here. No Clear button (correct), but it still looks like a section to fill. |
| Separated spouses | married filing separately | 0 | One sentence pointing to Filing status. From code, not seen. |
| Credit reduced or denied before | always | 4 | 'Did the IRS reduce or deny your earned income credit for a year after 1996?' then reason, year (only for two reasons) and 'Since then, was Form 8862 filed and the credit allowed?' |

Counts: sections 4, questions default 2, questions all open 15, help icons 17, notes 9, words all open 330, height default px 1190, height expanded px 1915, first question y px 396

## Findings

- **[High / other / effort M]** The page never says whether the user gets the credit. The intro says 'It is figured for you from the return' and the sections list rules, but there is no result or estimate (the code comment says the live estimate was removed because it left out most of the calculation).
  - Evidence: form-earned-income-credit.component.ts:44-50; default.t1.png
  - Recommendation: After the return has been computed, put a result line at the top: 'Your earned income credit: $2,150' or 'No credit: your income ($84,000) is over the limit for 2 children ($x)'. Before computing: 'We will work this out when you compute your return.' (S13, S24)
- **[High / relevance / effort M]** A filer with $150,000 of wages sees the same four boxes and gets 'Saved. Still to answer: the qualifying child of another person question; whether the credit was reduced or denied before'.
  - Evidence: missingAnswers :313-327 (no income test); shell lists the form for everyone (:1129)
  - Recommendation: When the computed return shows income or investment income over the limit, replace the page with one sentence and ask nothing; do not list unanswered questions for a credit that cannot apply. (S7, S5)
- **[High / accessibility / effort S]** The facts that decide the credit are in the palest text on the page: 'Age test met: you were at least 25 and under 65 at the end of 2026 (from Identification).', 'Whether someone can claim you as a dependent isn't answered yet (on Standard or itemized deductions).', 'Whether your main home was in the United States for more than half of 2026 comes from Address.' An unanswered prerequisite looks the same as a satisfied one.
  - Evidence: default.t1.png y=833-910; class section-instructions
  - Recommendation: Show them as a short checklist with a status mark and normal text: 'Age 25-64: yes (born 1988)', 'Nobody can claim you: not answered - answer it', 'Home in the US over half the year: yes'. (S22, S8, S13)
- **[High / language / effort S]** 'Could you be a qualifying child of another person for 2026?' is the first question and uses a defined tax term. Most adults cannot tell what it asks.
  - Evidence: form-earned-income-credit.component.ts:86-88; default.t1.png y=434
  - Recommendation: Ask it only when it can be true (filer under 24, or any age and disabled, and not married filing jointly), in plain words: 'In 2026, did you live with a parent or other relative for more than half the year, and were you under 19, or under 24 and a full-time student, or disabled?' (S7, S20, S11)
- **[Medium / relevance / effort M]** 'Did the IRS reduce or deny your earned income credit for a year after 1996?' must be answered by everyone and has its own box. The same facts are asked on Education credits, and Form 8862 has its own screen.
  - Evidence: form-earned-income-credit.component.ts:203-231; expanded.t2.png y=315-600
  - Recommendation: Move to a closed 'Less common situations' block, default treated as No only if the owner accepts that (see open questions); otherwise one shared 'Has the IRS ever reduced or denied one of these credits?' question owned by Credits after disallowance. (S6, S8)
- **[Medium / validation / effort S]** Answering Yes to the first question shows 'Then you can't take the credit.' in small amber text, and the children, age and denied-before sections all remain, still asking for answers.
  - Evidence: expanded.t1.png y=496; template :89
  - Recommendation: State the outcome as the page result and collapse the rest. (S13, S7)
- **[Medium / layout / effort S]** In the typed-child card the second row of boxes ends at y=890 and the next question 'Was the child permanently and totally disabled at any time in 2026?' starts at y=900 - the dropdown touches the question. Same in the last section: the 'Why was it reduced or denied?' dropdown ends at y=492 and 'Since then, was Form 8862 filed...' starts at y=500.
  - Evidence: expanded.t1.png y=851-905; expanded.t2.png y=455-505; metrics fieldGaps 14 x4, 18 x1
  - Recommendation: Standard 20-24 px between questions. (S19)
- **[Medium / flow / effort S]** A typed child is asked all of: disabled, Social Security card 'Not valid for employment', joint return, married - regardless of age. For a 6-year-old, 'Was the child married at the end of 2026?' and 'Did the child file a joint return for 2026 (other than only to claim a refund)?' are absurd.
  - Evidence: form-earned-income-credit.component.ts:150-166; expanded.t1.png y=900-1190
  - Recommendation: Use the year of birth: under 16 skip married and joint-return (verify the threshold with the owner); under 19 skip disabled and student, since age alone qualifies. (S7, S11)
- **[Medium / sections / effort M]** The dependents list is a bullet: '<Name> ->: counted' or 'not counted - <reason>', with 'No dependents are entered.' as the empty state, followed by 'Add a child not on Dependents'. A parent whose child is missing is not told that the usual fix is to add the child on Dependents.
  - Evidence: form-earned-income-credit.component.ts:102-108, 169-172; default.t1.png y=621-700
  - Recommendation: Show each child as a row with a clear status and the reason in plain words plus the fix ('Sam - does not count: lived with you 4 months. Change on Dependents'). Empty state: 'No children entered. Add a child' (to Dependents) with a secondary 'a child who lives with you but is not your dependent'. (S12, S8)
- **[Medium / consistency / effort L]** A child not on Dependents is typed again here: first name, last name, SSN, year of birth, relationship, months lived with you - the same facts the Dependents screen holds, with a different SSN input and 'Year of birth' instead of a date.
  - Evidence: form-earned-income-credit.component.ts:118-149
  - Recommendation: Add such a child as a person on the Dependents screen marked 'not claimed as a dependent' so every credit reads one record. (S8, S12)
- **[Low / language / effort S]** 'for a year after 1996' and the reason list ('A child was found not to be my qualifying child', 'Reckless or intentional disregard of the rules', 'Fraud') - first person 'my' in one option, and severe words with no explanation of what follows (a 2- or 10-year ban).
  - Evidence: form-earned-income-credit.component.ts:28-34, 209
  - Recommendation: 'Has the IRS ever reduced or denied your earned income credit?'; options in the second person; state the consequence next to the choice. (S20, S21)
- **[Low / other / effort S]** The form sits in 'Deductions' although it is a credit that needs almost no input, and is 13th in an alphabetical list among industrial credits.
  - Evidence: shell.component.ts:1129; findings/deductions.md
  - Recommendation: Group under 'Credits for families and workers', near the top. (S1)

## Proposed form

1. **Result (top of page, no card)** - shown when: always
   - _After compute: 'Your earned income credit: $x' or 'No credit, because <one plain reason>'. Before compute: 'We work this out when you compute your return.' If income or investment income is over the limit, the page ends here._
2. **Children who count for this credit** - shown when: the credit is not already ruled out
   - (per child from Dependents) status row: 'Sam, 7 - counts' / 'Alex, 20 - does not count: not a student. Change on Dependents'
   - Add a child (opens Dependents) / Add a child who lives with you but is not your dependent
   - _A child added here is stored as a household person: name, date of birth, SSN, relationship, months lived with you; then by age only the questions that can matter (student 19-23, disability 19+, married / joint return for older children, other parent's claim, 'Not valid for employment' card)._
3. **Because no child counts, these must be true** - shown when: no child counts and the return is not barred (married filing separately / married head of household)
   - Checklist, read-only with links: Age 25 to 64 / Nobody can claim you as a dependent / Home in the United States more than half of 2026
   - _An unanswered item is an action link, not grey text. Barred cases get one sentence instead._
4. **One check** - shown when: not filing jointly and the filer is under 24 or marked disabled
   - In 2026, did you live with a parent or other relative for more than half the year while you were under 19, a full-time student under 24, or disabled?
   - _Yes ends the page with the result line._
5. **Less common situations (closed disclosure)** - shown when: the credit is otherwise possible
   - Has the IRS ever reduced or denied your earned income credit? - Reason / Year of the final IRS decision (only for the two ban reasons) / Has the IRS allowed it again since?
   - _Shared with Education credits and Credits after disallowance._

## Label rewrites

| Current | Proposed | Why |
|---|---|---|
| Could you be a qualifying child of another person for 2026? | In 2026, did you live with a parent or other relative for more than half the year while you were under 19, a full-time student under 24, or disabled? | Spells out the test instead of naming it. |
| Who can take the credit | A few checks | The section holds one check; the title promised an explanation. |
| Qualifying children | Children who count for this credit | 'Qualifying' is the tax term. |
| Without a qualifying child | Because no child counts, these must be true | Says why the lines are shown. |
| Age test met: you were at least 25 and under 65 at the end of 2026 (from Identification). | Age 25 to 64 at the end of 2026: yes (from your date of birth - change) | Checklist form; standard source pattern. |
| Whether someone can claim you as a dependent isn't answered yet (on Standard or itemized deductions). | Nobody can claim you as a dependent: not answered yet - answer it | Makes the missing answer an action. |
| Add a child not on Dependents | Add a child who lives with you but is not your dependent | Says who that would be. |
| Months lived with you in the United States | How many months of 2026 did the child live with you in the United States? (count the whole year for a baby born in 2026) | A question; covers the commonest doubt. |
| Was the child permanently and totally disabled at any time in 2026? | Was the child unable to work or care for themselves because of a lasting disability at any time in 2026? | Plain; IRS term in help. |
| Does the child's Social Security card say "Not valid for employment"? | (keep) | Already concrete: the user can look at the card. |
| Is the only reason the child is not your dependent that the other parent of the child claims the child (divorced or separated parents)? | Does the child's other parent claim the child as a dependent under a divorce or separation agreement? | Shorter, one idea. |
| Did the IRS reduce or deny your earned income credit for a year after 1996? | Has the IRS ever reduced or denied your earned income credit? | Nobody files this for 1996 or before; the date only confuses. |
| Since then, was Form 8862 filed and the credit allowed? | Since then, has the IRS allowed the credit again (after you sent Form 8862)? | Active voice; the form number second. |
| A child was found not to be my qualifying child | The IRS decided a child did not count | Second-person screen, plain words. |

## Notes and help

| Current | Action | Proposed |
|---|---|---|
| The earned income credit is a refundable credit for people who work and have a low or moderate income. It is figured for you from the return - your earned income, adjusted gross income and qualifying children. Answer the few questions the return can't answer, and check the children listed. | shorten | A credit, often paid as a refund, for people who work and have a low or moderate income. We work it out for you - just check the children listed and answer what is asked. |
| The return's income, statements and other screens decide most of the rules. | cut |  |
| From Dependents: | keep | Children from your Dependents list: |
| Then you can't take the credit. | merge | Page result: 'No earned income credit: you count as someone else's qualifying child.' |
| Not counted: no social security number. | shorten | Does not count yet - enter the child's Social Security number. |
| Form 8862 is filled in on Credits after disallowance. | shorten | You need one more short form - go to Credits after disallowance. |
| On a joint return the credit is figured once, for both of you, on <name>'s Earned income credit. | keep | On a joint return this credit is worked out once for both of you - see <name>'s Earned income credit. |

## Hide when not relevant

| What | Hide when | The app already knows from |
|---|---|---|
| All questions (show the result sentence only) | computed adjusted gross income or earned income is over the limit for the number of children, or investment income is over its limit | computed return (TaxReturnService) and reference data limits |
| 'Could you be a qualifying child of another person' | joint return (already), or filer aged 24 or more and not disabled | Filing status; Identification date of birth; disability from Standard or itemized deductions / Schedule R answers (verify) |
| 'Without a qualifying child' block | a child counts (already) | Dependents |
| Student question for a typed child | child under 19 or over 23, or disabled (already) | year of birth on the row |
| Disabled question for a typed child | child under 19 at year end | year of birth on the row |
| Married / joint-return questions for a typed child | young child (threshold to agree, e.g. under 16) | year of birth on the row |
| Spouse copy | joint return (today it shows one sentence; better not listed at all) | Filing status |
| 'Credit reduced or denied before' | inside a closed disclosure unless already answered Yes or Form 8862 screen has data | this form; form8862 |

## Ask once

| Question | Also asked on | Should live on |
|---|---|---|
| IRS reduced or denied the credit before / reason / year / allowed since | Education credits ('Has the IRS ever denied or reduced your American opportunity credit?'), Credits after disallowance (form8862), Child Tax Credit settings | Credits after disallowance - one question with a tick per credit |
| Child's name, SSN, birth year, relationship, months lived with you, student, disabled, married | Dependents; Child and dependent care; Child Tax Credit settings | Dependents (including children who are not claimed as dependents) |
| Main home in the United States more than half the year | Address (owner already decided: asked there only) | Address |
| Someone can claim you as a dependent | Standard or itemized deductions; Education credits follow-up | Standard or itemized deductions (or Filing status) |

## Fill in for the user

| Field | From | How shown |
|---|---|---|
| Children and their status | Dependents (already) | Status rows with plain reasons and a link |
| Age test | Identification date of birth (already) | Checklist line with the birth year |
| Earned income, adjusted gross income, investment income | Computed return | Result line with the limit that applied |
| Denied-before answers | Last year's answers when the 2025 return was prepared here | Pre-answered, 'same as last year - change' |

## Input speed

- Typical user: A single parent with one child on Dependents and wages of $28,000
- Today: Estimate: 2 yes/no clicks, read 4 boxes, Save - 3 clicks, 0 typed, 1.5 screens
- After: Estimate: read the result and the child row; 0-1 clicks, 0 typed, half a screen
- Biggest saving: Not time but certainty: a result line, and no required answers for rare situations.

## Quick wins

- Give the three status sentences normal contrast and a checklist form.
- Fix the missing gaps under the two dropdowns.
- Drop 'for a year after 1996'; second-person reason options.
- Collapse the page when the first question is Yes.
- Reword 'Add a child not on Dependents' and the empty state.

## Bigger changes

- A result line fed by the computed return, with the reason when there is no credit.
- Ask nothing when income is over the limit.
- Children not claimed as dependents stored on Dependents, not retyped here.
- One shared 'credit denied before' owner.
- Age-aware child questions.

## Questions for the owner

- May 'Has the IRS ever reduced or denied your earned income credit?' sit in a closed 'less common' block and count as No when untouched? Today everyone must answer it. Example: a first-time filer would no longer see it.
- May the page show the computed credit (or the reason for none) once the return has been computed? The earlier live estimate was removed for being incomplete; this would show the real computed figure instead.
- For a typed child, below what age may the married / joint-return questions be skipped?

## Possible defects

- No vertical gap between the 'Relationship to you' row and the next question in the child card, and between 'Why was it reduced or denied?' and the following question (seen in expanded.t1.png and expanded.t2.png).
- With 'Could you be a qualifying child...' = Yes the 'Still to answer' list still asks for the denied-before answer (from code :313-320).
- The dependents bullet reads '<Name> ->: counted' - an arrow icon followed by a colon (template :105-106; not seen, the capture had no dependents).
- The spouse capture shows the full spouse copy although a spouse exists - correct only if the test return is not joint; could not confirm the filing status of the capture account.

## Suggestions for the standard

- A 'facts we used' checklist pattern (label, value, source, change link, status) for forms that mostly read other screens.
- A rule that forms worked out automatically open with their result, not with their rules.
- A rule that a rare disqualifying question is asked only when the app cannot rule it out from age or filing status.

## Tax wording to verify

- 'Qualifying child of another person' has four tests (relationship, age, residency, joint return); my plain version covers the common case and must be checked against the Form 1040 instructions, EIC step 1.
- Skipping the disabled question for a child under 19 is safe only because age alone meets the age test; the child must still be younger than the filer (or spouse) unless disabled - keep that check.
- Treating an untouched 'denied before' as No changes a required answer into a default; the Form 8862 requirement makes a wrong default costly.
- Income limits and the investment income limit for 2026 must come from reference data; I did not verify the 2026 figures.
- 'Does the child's other parent claim the child...' paraphrases the rule for divorced or separated parents (a signed release, Form 8332); keep the exact conditions in help.

## Not checked

- The dependents list with real children, the married-filing-separately 'Separated spouses' section, the dual-status line and the joint-return spouse sentence: from code, not seen.
- Help popups not opened; data/earned-income-credit-help.ts not read in full.
- yamls/27a-earned-income-credit-*.yaml not compared.
- Whether the computed return exposes the reason for a zero credit.
- Word count is an estimate from 1,847 measured characters.

