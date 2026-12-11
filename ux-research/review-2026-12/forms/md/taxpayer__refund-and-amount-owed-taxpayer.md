# Refund and amount owed

- Tab: taxpayer | Section: Applications | Form id: `refund-and-amount-owed-taxpayer`
- Component: `C:/us-tax/us-tax-ui/src/app/forms/form-refund-and-amount-owed.component.ts:89`
- Spouse copy: `refund-and-amount-owed-spouse` - Same component. Joint return: one sentence ('On a joint return there is one refund or amount owed, answered on <name>'s Refund and amount owed'). Separate returns: the spouse's own copy. Spouse image is the same size as the family head's (not opened).
- Purpose: Says where your refund should go (your bank account), or - when you owe - gives the app what it needs to work out a late-payment penalty.
- Who needs it: Everyone with a refund needs the bank part: common (most filers). The penalty part matters only to people who owe a large balance: occasional. Three sub-topics (waiver, annualized income, farming or fishing) are rare.
- Proposed name: **Your refund or payment** - Where your refund goes - or, if you owe, how and when to pay.
- Placement: stay as the centre of a 'Payments and refund' group at the end of the flow, renamed 'Your refund or payment'; split off the 2025 itemized-deduction questions (to the state-refund entry / Last year's return).

## Scores (1 poor - 5 good)

| Area | Score | Why |
|---|---|---|
| layout | 2 | First question at y=506 and it is the hardest one; seven boxes 48 px apart over 2,249 px; three field skins and a native tick box. |
| language | 1 | 'Schedule 3-A', 'line 38', 'Form 2210 Part II', 'box C, Schedule AI', 'annualized income installment method', 'Section 965 tax', 'line 35b-35d'. |
| sections | 2 | Three unrelated topics on one page (refund destination, last year's itemized deductions, penalty); titles are form addresses. |
| flow | 1 | The bank account cannot be entered before a compute shows a refund; the common case is hidden and the rare ones are open; nothing on paying a balance. |
| speed | 2 | Last year's figures are filled from last year's return (good), but ten boxes stay open; account numbers are typed blind. |
| relevance | 1 | A $38 balance brings five penalty boxes; the Schedule 3-A question is asked of people without those credits. |
| consistency | 2 | Shared frame, but pre-selected radios, a native tick box, a button used as a gate, first-person wording ('my penalty'). |

## Today

As captured, the return owes $38. The page is 2,249 px: a grey result sentence ('On the last computed return: you owe $38.00 (line 37), due April 15, 2027.'), then 'Refunded credits (Schedule 3-A)' with a 41-word Yes/No, '2025 deductions refunded in 2026' ('Did you itemize deductions on your 2025 return?'), 'Underpayment penalty (line 38)' (a small tick box 'Let the IRS figure my penalty'), '2025 figures for the underpayment penalty (Form 2210)' with ten fields, three of them already answered, 'Penalty waiver and annualized income (Form 2210 Part II)' with four Yes/No, and 'Farming or fishing income (Form 2210-F)' with a button. Nothing says how or when to pay. From code, not seen: the bank-account boxes ('Direct deposit (lines 35b-35d)', 'Split refund (Form 8888)', 'Applied to 2027 estimated tax (line 36)') exist only when the last computed return shows a refund.

| Section | Opens when | Questions | Remark |
|---|---|---|---|
| Refund or amount owed | always | 0 | One sentence in small grey text - the result of the whole return. |
| Refunded credits (Schedule 3-A) | always | 1 | 41-word question about four credits, asked whether or not any is claimed. |
| Applied to 2027 estimated tax (line 36) | computed refund (from code, not seen) | 2 | Yes/No + amount. |
| Direct deposit (lines 35b-35d) | computed refund, and split not chosen (from code, not seen) | 4 | Yes/No; routing number, account type select, account number - both numbers masked, entered once. |
| Split refund (Form 8888) | computed refund, and one-account deposit not chosen (from code, not seen) | 13 | Yes/No; 3 account cards of amount + routing + type + number. |
| 2025 deductions refunded in 2026 | a state-refund flag or taxable refund exists, or already answered | 5 | 'Did you itemize deductions on your 2025 return?' + 4 Schedule A amounts from last year. |
| Underpayment penalty (line 38) | computed amount owed | 1 | Native tick box 'Let the IRS figure my penalty'. |
| 2025 figures for the underpayment penalty (Form 2210) | computed amount owed | 11 | Filing status, AGI, a 3-way radio, five amounts by line number, two Yes/No about Schedules 2 and 3, 'Section 965 tax'. |
| Penalty waiver and annualized income (Form 2210 Part II) | computed amount owed and IRS not figuring | 4 | Four Yes/No with 'box A', 'box B', 'box C, Schedule AI'; Yes on the third opens 4 + 3 + 3 period amounts. |
| Farming or fishing income (Form 2210-F) | computed amount owed | 1 | A button 'I had income from farming or fishing' opens 3 amounts and a Yes/No. |

Counts: sections 7, questions default 18, questions all open 24, help icons 25, notes 6, words all open 390, height default px 2249, height expanded px 2248, first question y px 506

## Findings

- **[High / relevance / effort M]** With $38 owed the user gets five boxes about the underpayment penalty - 'Underpayment penalty (line 38)', '2025 figures for the underpayment penalty (Form 2210)' (ten fields), 'Penalty waiver and annualized income (Form 2210 Part II)' (four Yes/No), 'Farming or fishing income (Form 2210-F)' - about 1,400 of the page's 2,249 px. The result line shows no penalty.
  - Evidence: screens/applications/refund-and-amount-owed-taxpayer.default.png tiles t0, t1; component :187 (*ngIf amountOwed != null)
  - Recommendation: Show penalty inputs only when the calculation says a penalty is possible; otherwise one line ('No late-payment penalty applies'). (S6,S7)
- **[High / flow / effort M]** The bank-account boxes sit inside 'overpaid != null': before the first compute, or while the draft shows a balance due, a user looking for 'where do I enter my bank account' finds none. One-account deposit and split refund are two boxes that hide each other.
  - Evidence: component :123, :138, :149 (from code; the capture owes $38 so none was rendered); findings/personal.md PE-24
  - Recommendation: Always offer 'How do you want your refund, if you get one?' - one account by default, 'split it' as a link inside the same box. (S5,S6,S11)
- **[High / other / effort M]** Missing: when the return owes, the only text is 'you owe $38.00 (line 37), due April 15, 2027.' Nothing about how to pay (bank payment, card, check), what happens if the user cannot pay in full, or that paying is separate from filing.
  - Evidence: screens/applications/refund-and-amount-owed-taxpayer.default.png (y 382); findings/filing_flow_and_missing.md A4
  - Recommendation: An 'owe' path: amount, due date, ways to pay with IRS links, 'I can't pay it all' help. Listed under Missing in the batch notes. (S13,S24)
- **[High / language / effort S]** First question on the page (41 words): 'If you claim the earned income credit, additional child tax credit, American opportunity credit or adoption credit, do you want the part of them that is refunded paid to you?' under the title 'Refunded credits (Schedule 3-A)'. For almost everyone the only sensible answer is Yes; No shows 'Then that part is taken back off your payments (Form 1040 line 32b). The credits still reduce your tax.'
  - Evidence: screens/applications/refund-and-amount-owed-taxpayer.default.png (y 495-575); component :111-121
  - Recommendation: Ask only when one of the four credits is on the return; put it under 'Less common' as 'Do you want to give up the refundable part of your credits? (unusual)' with the reason in help. (S6,S7,S11,S14)
- **[High / sections / effort M]** '2025 deductions refunded in 2026' asks 'Did you itemize deductions on your 2025 return?' and four Schedule A amounts from last year. It decides whether a state tax refund is taxable income - an income question - yet it sits on the refund screen under a title that sounds like this year's refund.
  - Evidence: screens/applications/refund-and-amount-owed-taxpayer.expanded.png tile t0 (y 668-965); component :169-184, :502-507
  - Recommendation: Move beside the state-refund entry (Form 1099-G / Other incomes) or onto 'Last year's return'; title 'Was last year's state tax refund taxable?'. (S8,S11)
- **[High / language / effort S]** Titles and labels carry form addresses: 'Direct deposit (lines 35b-35d)', 'Applied to 2027 estimated tax (line 36)', 'Split refund (Form 8888)', 'Underpayment penalty (line 38)', 'Penalty waiver and annualized income (Form 2210 Part II)', 'Do you ask the IRS to waive the whole penalty (box A)?', 'Do you use the annualized income installment method (box C, Schedule AI)?', 'Was a Schedule 3 (Additional Credits and Payments) filed with the 2025 return?', '2025 tax (Form 2210 line 8): $0.00', 'Section 965 tax included in last year's tax'.
  - Evidence: screens/applications/refund-and-amount-owed-taxpayer.default.png tiles t0, t1; component :125, :139, :151, :189, :241-250
  - Recommendation: Plain titles ('Your bank account', 'Keep some for next year', 'Late-payment penalty'); form and line numbers in help. (S14,S20)
- **[Medium / consistency / effort S]** Answers arrive pre-selected: 'Did you file a 2025 tax return covering all 12 months of 2025?' = Yes; 'Was a Schedule 3 ... filed with the 2025 return?' = No; 'Was a Schedule 2 ... filed ...?' = No; 'Total tax (line 24)' shows 0.00 as a typed value while its neighbours show a 0.00 placeholder. No note in the capture says where they came from.
  - Evidence: screens/applications/refund-and-amount-owed-taxpayer.default.png tiles t0 (y 1163, y 1288), t1 (y 141, y 203)
  - Recommendation: No pre-selected Yes/No unless the source is named beside it ('from your 2025 return - change'). (S9,S17,S18)
- **[Medium / speed / effort M]** Ten boxes of last year's figures (filing status, AGI, total tax, four credits, two schedule questions, section 965 tax) stay open on this screen. From code they are filled from last year's return or the uploaded 2025 Form 1040 when one exists ('Filled in from your uploaded 2025 Form 1040 ... - check the figures.').
  - Evidence: component :202-216, :546-551
  - Recommendation: When filled: one read-only line ('2025 tax $4,210, from your 2025 return - change'). When not: ask for last year's return once, on 'Last year's return', not here. (S8,S9,S26)
- **[Medium / layout / effort M]** First question at y=506 (below the 500 px line); the result sentence above it is 13.6 px grey text in a bordered box. Seven boxes are 48 px apart; question gaps on this screen measure 28 to 65 px (visual review).
  - Evidence: data/metrics/refund-and-amount-owed-taxpayer.default.json (controls min y 506.1); findings/visual_shell.md VS-38, VS-40
  - Recommendation: Result as a headline number; bank question first; 24 px between questions, 32 px between sections. (S3,S13,S19)
- **[Medium / consistency / effort S]** 'Let the IRS figure my penalty' is a small native tick box (about 13 px, left edge 61 against 57 for everything else) with first-person wording; other choices on the page are Yes/No radios in second person; 'I had income from farming or fishing' is a button used as a gate.
  - Evidence: screens/applications/refund-and-amount-owed-taxpayer.default.png tile t0 (y 915), t1 (y 843); metrics controlLeftEdges 61 x1
  - Recommendation: One choice control; second person; make 'let the IRS work it out' the default path and tuck the manual route behind 'Work it out now'. (S17,S20)
- **[High / validation / effort M]** Routing and account numbers turn into password boxes after the first character and are entered once; the routing error reads 'Enter the 9-digit routing number (the first two digits 01-12 or 21-32).'; nothing shows where the numbers are on a check. Account type is a pick list for two options.
  - Evidence: component :337-369, :572-575 (from code, not seen); findings/personal.md:144-147
  - Recommendation: Digits visible while typing; account number typed twice; a small picture of a check; Checking / Savings as two buttons; error 'That routing number isn't valid - check the 9 digits at the bottom left of your check'. (S15,S17,S23)
- **[Medium / validation / effort M]** Saving reports 'Saved. Still to answer: ...' in the banner at the top of a 2,249 px page while the Save button is at the bottom.
  - Evidence: component :736-742; findings/personal.md:357
  - Recommendation: Sticky footer with the message beside Save and a jump to the first missing answer. (S4,S23,S24)
- **[Medium / other / effort S]** Paper cheque: 'Do you want the refund deposited to one account?' = No and no split leaves a paper cheque by implication; the page never says so, and the filing review notes the IRS is ending paper refund cheques for most individuals.
  - Evidence: component :141; findings/filing_flow_and_missing.md:187
  - Recommendation: Name the choices: 'One bank account (fastest)', 'Split between accounts', 'I have no bank account' with what the IRS offers then. (S14,S21)

## Proposed form

1. **Result** - shown when: always
   - Headline: 'Your refund: $1,284' / 'You owe $38 - due April 15, 2027' / 'Not worked out yet - you can still enter your bank account'
   - _Large text, no box. Updates after each compute._
2. **How do you want your refund?** - shown when: always (no balance due known)
   - One bank account (fastest) / Split between accounts / I have no bank account
   - Routing number (9 digits, bottom left of a check)
   - Account number - typed twice
   - Checking / Savings
   - _Bank fields in the first window. Split opens rows 2 and 3 with amounts and a 'must add up to $X' line._
3. **Keep some for next year?** - shown when: a refund, collapsed link
   - Keep some of the refund as a payment toward your 2027 tax? -> amount
4. **How to pay** - shown when: the return owes
   - Read-only: amount, due date, ways to pay (bank payment through the IRS, card, check with a voucher), 'I can't pay it all'
   - _No inputs today; later the place for scheduling a bank payment when e-filing exists._
5. **Late-payment penalty** - shown when: the calculation says a penalty is possible
   - Let the IRS work out any penalty and bill you (recommended) / Work it out now
   - (Work it out now) Last year's tax - one read-only line from your 2025 return, or the 2025 figures if none is on file
   - _Hidden entirely when no penalty can apply._
6. **Less common** - shown when: collapsed; inside step 5 where it concerns the penalty
   - Asking the IRS to cancel all or part of the penalty? -> amount
   - Did most of your income come late in the year? -> income by period (and itemized deductions / self-employment earnings by period only when the return has them)
   - Did most of your income come from farming or fishing? (pre-answered from Schedule F)
   - Will you file and pay everything by January 31, 2027?
   - Give up the refundable part of your credits? (only when such a credit is claimed)
   - A joint return this year but not last year (or the reverse) -> each spouse's 2025 figures
   - _The withholding-by-date choice from Estimated tax payments joins this step._
7. **(moved away)** - shown when: -
   - 'Did you itemize on your 2025 return?' and the four Schedule A amounts move to the state-refund entry / Last year's return

## Label rewrites

| Current | Proposed | Why |
|---|---|---|
| Refund and amount owed | Your refund or payment | Second person; 'amount owed' is form language. |
| On the last computed return: you owe $38.00 (line 37), due April 15, 2027. | You owe $38 - due April 15, 2027 | Headline; no line number. |
| If you claim the earned income credit, additional child tax credit, American opportunity credit or adoption credit, do you want the part of them that is refunded paid to you? | Some of your credits can be paid to you as a refund. Do you want that money? (almost everyone: Yes) | Shorter; only shown when such a credit is claimed. |
| Do you want the refund deposited to one account? | How do you want your refund? One bank account / Split between accounts / I have no bank account | One question instead of two boxes. |
| Routing number | Routing number (9 digits, bottom left of a check) | Says where to find it. |
| Do you want part or all of the overpayment applied to your 2027 estimated tax? | Keep some of the refund as a payment toward your 2027 tax? | 'Overpayment' and 'applied' are form words. |
| Let the IRS figure my penalty | Let the IRS work out any late-payment penalty and bill you (recommended) | Second person; 'figure' is on the banned list. |
| 2025 figures for the underpayment penalty (Form 2210) | Last year's tax (used to check for a late-payment penalty) | Says why it is asked. |
| Did you file a 2025 tax return covering all 12 months of 2025? | Did you file a normal full-year tax return for 2025? | Plain. |
| Do you ask the IRS to waive the whole penalty (box A)? | Are you asking the IRS to cancel the penalty? (for example after a disaster or retirement) | Gives the reasons that qualify; box letter in help. |
| Do you use the annualized income installment method (box C, Schedule AI)? | Did most of your income come late in the year? (we can then count it by period) | Describes the situation, not the method. |
| Did you itemize deductions on your 2025 return? | On your 2025 return, did you list your deductions one by one (itemize) instead of taking the standard deduction? | Explains 'itemize'. |
| 2025 deductions refunded in 2026 | Was last year's state tax refund taxable? | Says what the answers are for. |
| I had income from farming or fishing | Did most of your income come from farming or fishing? Yes / No | Yes/No like everything else; pre-answered when a farm form exists. |

## Notes and help

| Current | Action | Proposed |
|---|---|---|
| What happens to a refund - deposited to your account, split among accounts, or kept for your 2027 estimated tax - and the 2025 figures the underpayment penalty needs when you owe. | shorten | Where your refund goes - or, if you owe, how to pay. |
| Then that part is taken back off your payments (Form 1040 line 32b). The credits still reduce your tax. | shorten | You will not receive that part as a refund. Your tax is still reduced. |
| Line 38 is left blank and Form 2210 (Underpayment of Estimated Tax by Individuals, Estates, and Trusts) is not filed. If you owe a penalty, the IRS figures it and sends you a bill. Last year's tax below is then not needed for the penalty. | shorten | The IRS will work out any penalty and send you a bill. Nothing more to enter. |
| From the 2025 Form 1040 (or 1040-SR / 1040-NR). Leave a line blank if it was empty. | keep | Copy these from your 2025 Form 1040. Leave a box blank if that line was empty. |
| Estimated tax paid for 2026 is entered on Estimated tax payments. | keep |  |
| The amount can't be refunded later. | keep | Once kept for 2027 it can't be paid out to you later. |
| With Form 8379 (Injured spouse) the refund can't be split - it goes to one account. | keep |  |

## Hide when not relevant

| What | Hide when | The app already knows from |
|---|---|---|
| All penalty boxes | The computed return has no underpayment penalty and none is possible | computed return (amountOwed.estimatedTaxPenalty; the calculation already knows the Form 2210 tests) |
| Refundable-credits question | None of the four credits is on the computed return | computed return (EIC, additional child tax credit, American opportunity credit, adoption credit lines) |
| Farming or fishing box | No Schedule F / farm rental and no fishing income | already partly applied (showFarm :508-511) |
| Itemized deductions per period; self-employment earnings per period | The return does not itemize / has no self-employment | computed Schedule A, Schedule SE |
| Section 965 tax box | No section 965 entries | Other tax items |
| Split refund | Injured spouse claim | form-8379 (already applied) |

## Ask once

| Question | Also asked on | Should live on |
|---|---|---|
| 2025 filing status, AGI, total tax, credits | Last year 1040 (upload fills them) | Last year's return; one read-only line here |
| Did you itemize in 2025 + 2025 Schedule A amounts | Last year 1040; the state-refund entry on Other incomes / Form 1099-G | Last year's return or the state-refund entry |
| Farming or fishing income | Farm income (Schedule F), Farm rental | Those forms; derived here |
| Section 965 tax | Other payments / credits, Other tax items | Other tax items |

## Fill in for the user

| Field | From | How shown |
|---|---|---|
| Last year's figures | Last year's return in the app or uploaded 2025 Form 1040 | One read-only line with 'change' (today: ten open boxes, filled) |
| Bank account | Last year's return in the app, when there is one | 'Use the same account as last year (ending 6789)?' - not available today as far as I saw |
| Refund amount for the split check | Computed return | 'Must add up to $X' (exists as a note) |
| Farming or fishing | Schedule F on the return | Pre-answered fact |

## Input speed

- Typical user: Wage earner with a $1,200 refund who wants it in a checking account
- Today: Estimate (from code): must compute first; then find the screen under Applications, pass the 41-word credits question, 1 Yes, type routing (9) and account number blind, pick account type from a list, scroll to Save - about 5 clicks, 2 typed fields, 2 screens.
- After: Estimate: bank boxes in the first window at any time: 1 click (or none - default), 2 typed fields (account twice), 1 click Checking, Save.
- Biggest saving: Bank account reachable at any time and first on the page; penalty machinery hidden unless it applies.

## Quick wins

- Show the bank boxes whether or not a refund has been computed.
- Hide the penalty boxes when no penalty applies.
- Ask the refundable-credits question only when such a credit is claimed, and last.
- Strip form and line numbers from titles.
- Result line as a headline.
- No pre-selected answers without a named source.

## Bigger changes

- Refund path / owe path as two clear journeys with a 'how to pay' panel.
- Last year's figures as one read-only line fed from Last year's return.
- Move the itemized-deductions recovery questions to where the state refund is entered.
- Account number typed twice with a check picture.

## Questions for the owner

- May bank details be entered before the return is computed (today they appear only with a computed refund)?
- May 'Let the IRS work out the penalty' be the default path, with the Form 2210 inputs behind 'Work it out now'?
- May the 2025 itemized-deduction questions move to the state-refund entry or Last year's return?
- Should the app say how to pay a balance now (links to the IRS), before online filing exists?

## Possible defects

- Pre-selected radios ('full-year return' Yes; Schedule 2 and 3 No) and a typed 0.00 in 'Total tax (line 24)' with no source note in the capture - a user may not notice they need checking.
- The penalty boxes are shown for a $38 balance; the IRS generally charges no underpayment penalty when the balance is under $1,000 (to verify against the Form 2210 instructions and the calculation).
- A user who answers No to 'deposited to one account' and No to the split gets no statement of what happens to the refund.

## Suggestions for the standard

- A result-headline pattern for screens that report a computed amount.
- A rule for sensitive numbers typed without a paper to compare (bank account): visible while typing, entered twice.
- S17 should say what to do with answers the app derives: show as a fact with its source, never as a silently pre-selected radio.

## Tax wording to verify

- The refundable-credits choice (Schedule 3-A, new for 2026) must keep its exact legal effect; my 'give up the refundable part' wording needs checking against the 2026 instructions.
- 'Keep some for 2027' = overpayment applied to next year's estimated tax (line 36) and is irrevocable - keep the warning.
- Underpayment-penalty exceptions (under $1,000 owed; 90% of this year's or 100% / 110% of last year's tax) decide when the penalty boxes may be hidden - the rule must come from the calculation, not the screen.
- 'Let the IRS work it out' is offered by the Form 2210 instructions only when no box in Part II applies - a user who needs a waiver or the annualized method must still be routed to those questions.
- Routing number rule (first two digits 01-12 or 21-32) is from the Form 1040 instructions - keep the check even if the message is simplified.
- Statements about paper refund cheques must follow current IRS guidance (see filing_flow_and_missing.md sources).

## Not checked

- The refund path (apply to next year, direct deposit, split refund) was not rendered in the capture (the return owes $38) - from code only.
- Box E (joint one year, not the other) and the spouse worksheet - from code only, not analysed in depth.
- The prior-year tax worksheet component's own file was not read; its fields are from the screenshot.
- Help texts (data/refund-and-amount-owed-help.ts) not read beyond the subtitle.
- Whether the calculation would in fact charge a penalty at $38.
- words_all_open is an estimate.

