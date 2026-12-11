# Income adjustments

- Tab: dependent | Section: Incomes (dependent tab) | Form id: `income-adjustments-dependent`
- Component: `us-tax-ui/src/app/forms/form-income-adjustments.component.ts:252 (template 252-430; dependent branches 269, 282, 414-427; Trump rule 670-675)`
- Purpose: Two unrelated things for a child's own return: money the child put into a traditional IRA (which lowers their income), and tax on putting too much into the child's Trump account.
- Who needs it: A dependent with their own return who has earnings and a traditional IRA - rare; or a child whose Trump account got more than $5,000 in the year - very rare.
- Proposed name: **<name>'s IRA savings (only when it can apply)** - Money put into a traditional IRA for Sample can lower the income on Sample's own return.
- Placement: split: the IRA question becomes a card on the dependent's own-return flow (or stays as a small conditional screen); the Trump excess moves to a single 'Trump account' screen - today one screen mixes two unrelated topics under a title that fits neither.

## Scores (1 poor - 5 good)

| Area | Score | Why |
|---|---|---|
| layout | 3 | Fits one window; tidy 3-column row; full width; three two-line money labels; a card for a single box. |
| language | 2 | Intro lists things not asked; 'Trump account (Form 5329 Parts X and XI)'; '(line 57)', '(line 59)' in labels; a 60-word note. |
| sections | 2 | Three cards for five fields; the first card is titled like the page; the Trump card belongs to another topic. |
| flow | 3 | Gate then amount is right; the Trump card has no gate at all. |
| speed | 4 | 1 click for most; 1 number for the few with an IRA. |
| relevance | 2 | Shown without an own return; Trump excess boxes shown to every child under 18 whether or not a Trump account exists; IRA asked of a child with no earnings. |
| consistency | 3 | Shared look and controls; dependent copy titled by name while the gate note is styled like a label. |

## Today

Reuses the family-head component form-income-adjustments in a cut-down mode: only the IRA question is asked. The section-by-section analysis of the shared template is in the family-head file for the same component; this file concentrates on what differs for a dependent. The intro was not cut down and still promises 'IRA contributions, student loan interest, educator expenses, alimony paid under an older agreement and a few others'. The first card repeats the page title ('Income adjustments') and asks 'Did Sample put money into a traditional IRA for 2026? *', with a note that student loan interest cannot be deducted by a dependent. Yes opens a card 'IRA deduction' with one money box. A third card, 'Trump account (Form 5329 Parts X and XI)', is always open for a child under 18, with a 60-word note and three money boxes whose labels carry line numbers.

| Section | Opens when | Questions | Remark |
|---|---|---|---|
| Income adjustments | always | 1 | IRA gate; card title repeats the page title |
| IRA deduction | IRA = Yes | 1 | one money box |
| Trump account (Form 5329 Parts X and XI) | dependent under 18, or date of birth unknown | 3 | no gate; an extra tax, not an adjustment |

Counts: sections 3, questions default 4, questions all open 5, help icons 5, notes 3, words all open 220, height default px 856, height expanded px 1054, first question y px 425

## Findings

- **[High / relevance / effort S]** This screen is for the dependent's OWN tax return, yet it is listed for every saved dependent - including one for whom no own return is being prepared. In the screenshots the sidebar's Tax Return section says 'Dependent is claimed on the parents' return' while this screen sits a few lines above it. 
  - Evidence: us-tax-ui/src/app/shell/shell.component.ts:1583-1634 (dependent lists depend only on dependentId); screenshots: sidebar of any dependent__*.expanded.png
  - Recommendation: Show it only after the user has said <name> needs their own return (the app already has that fact); otherwise leave it out of the sidebar and checklist. (S7 S5)
- **[High / language / effort S]** The intro was written for the full family-head form and is shown unchanged: 'Tell us about amounts that lower Sample's income before the tax is figured - IRA contributions, student loan interest, educator expenses, alimony paid under an older agreement and a few others. They go on Schedule 1 (Additional Income and Adjustments to Income) Part II and are allowed whether or not the return itemizes deductions.' Directly below, the note says only the IRA deduction is asked and student loan interest is not allowed for a dependent.
  - Evidence: dependent__income-adjustments-dependent.expanded.png y=270-311 vs y=463-481; us-tax-ui/src/app/data/income-adjustments-help.ts:40-44; us-tax-ui/src/app/forms/form-income-adjustments.component.ts:282-283
  - Recommendation: A dependent-specific intro of one line; drop the list of things that are not asked. (S1 S21)
- **[High / relevance / effort S]** The 'Trump account (Form 5329 Parts X and XI)' card with three money boxes is open for every child under 18 - and for any dependent whose date of birth is missing. The Dependent form already asks whether a Trump account is being opened and 'Does Sample already have a Trump account?', so the app knows when there is none.
  - Evidence: us-tax-ui/src/app/forms/form-income-adjustments.component.ts:414, 670-675 (trumpApplies = no date of birth, or under 18); form-dependent.component.ts:289-294
  - Recommendation: Show only when a Trump account exists or is being opened, behind one question: 'Was more than $5,000 put into Sample's Trump account in 2026?' (S5 S7 S8)
- **[Medium / sections / effort M]** A tax on excess contributions (Form 5329) is filed under 'Income adjustments', and the Trump account itself is set up on the Dependent form. Three screens touch the same account (Dependent: open it; here: excess; Statements: Form 1099-R box 7d earnings).
  - Evidence: us-tax-ui/src/app/forms/form-income-adjustments.component.ts:413-427; form-dependent.component.ts:282-352
  - Recommendation: One 'Trump account' screen on the dependent's tab holding the election, the address and the rare excess question. (S10 S11)
- **[Medium / language / effort S]** Trump card wording: title with 'Form 5329 Parts X and XI'; labels 'Excess put in for 2026 (over $5,000, not counting exempt contributions) (line 57)', 'Excess taken out, not counting earnings (line 59)'; note: 'Only if a Trump account was set up for Sample and more than $5,000 was put in for 2026 (not counting rollover, general and pilot program contributions). The excess left in the account is taxed at 6% on Sample's own return (Form 5329 (Additional Taxes on Qualified Plans (Including IRAs) and Other Tax-Favored Accounts)). Earnings on an excess taken out are taken from Sample's Form 1099-R box 7d under Statements.'
  - Evidence: screenshot y=797-940; us-tax-ui/src/app/forms/form-income-adjustments.component.ts:416-421,532-534
  - Recommendation: Plain title and labels; the note in two lines; form and line numbers to help. (S14 S20 S21)
- **[Medium / relevance / effort M]** 'Did Sample put money into a traditional IRA for 2026?' is asked of every dependent. A traditional IRA contribution needs earned income; the app can see whether the dependent has any W-2 or other pay, and a Form 5498 statement would show a contribution.
  - Evidence: dependent sidebar lists Form 5498 under Statements; us-tax-ui/src/app/forms/form-income-adjustments.component.ts:269
  - Recommendation: Ask only when the dependent has pay on file; state the fact when a Form 5498 for the dependent shows a contribution. (S5 S7 S9)
- **[Low / sections / effort S]** The first card is titled 'Income adjustments' on a page titled 'Income adjustments (Sample)'; 'IRA deduction' is a whole card with a Clear pill for one money box.
  - Evidence: screenshot y=197, 372, 598
  - Recommendation: Gate and amount in one card titled by the question; no card for a single field. (S10)
- **[Medium / layout / effort M]** Content runs the full 1,057 px card: three 298 px money boxes; the IRA box alone in a 943 px row.
  - Evidence: data/metrics (card.w 1057) + screenshot
  - Recommendation: Reading column of 760-860 px; boxes sized by content (money 160 px); help icon directly after the label. (S2 S15)
- **[Medium / flow / effort M]** Buttons are 'Reset' (left) and 'Save' (right) only. There is no Back / Next on a dependent's tab, the bar is not sticky, and after Save nothing says what is next for this child.
  - Evidence: screenshot bottom bar; us-tax-ui/src/app/shell/shell.component.ts:2757-2758 (the dependent tab's order is the single screen 'dependent')
  - Recommendation: Same sticky footer as every other input form: Back / Save / Save and continue, following the dependent tab's own short list. (S4 S24)

## Proposed form

1. **IRA** - shown when: Sample's own return is on AND Sample has pay on file (or a Form 5498 for Sample exists)
   - Did Sample (or someone for Sample) put money into a traditional IRA for 2026? (Yes / No) - stated as a fact when a Form 5498 shows it
   - If Yes: How much was put in for 2026? (money)
   - _One card. Result line: 'Deductible: $1,200 (limit: Sample's pay of $3,240)'._
2. **(moved) Trump account - too much put in** - shown when: on the Trump account screen, only when an account exists or is being opened
   - Was more than $5,000 put into Sample's Trump account in 2026? (Yes / No)
   - If Yes: amount over $5,000 / how much was taken back out / what the account was worth on December 31, 2026
   - _Not on this screen._

## Label rewrites

| Current | Proposed | Why |
|---|---|---|
| Income adjustments | Sample's IRA savings | Says what is actually asked. |
| Did Sample put money into a traditional IRA for 2026? * | Did Sample (or someone for Sample) put money into a traditional IRA for 2026? | Parents often contribute for a child. |
| Traditional IRA contributions to deduct | How much was put in for 2026 | Plain; the app works out what is deductible. |
| Trump account (Form 5329 Parts X and XI) | Too much put into Sample's Trump account? | Plain; form number to help. |
| Excess put in for 2026 (over $5,000, not counting exempt contributions) (line 57) | Amount over $5,000 put in for 2026 | Shorter; exceptions in help. |
| Excess taken out, not counting earnings (line 59) | How much of that was taken back out | Plain. |
| Value of the Trump account on December 31, 2026 | What the account was worth on December 31, 2026 | Plain. |

## Notes and help

| Current | Action | Proposed |
|---|---|---|
| Tell us about amounts that lower Sample's income before the tax is figured - IRA contributions, student loan interest, educator expenses, alimony paid under an older agreement and a few others. They go on Schedule 1 ... Part II and are allowed whether or not the return itemizes deductions. | shorten | Money put into a traditional IRA for Sample can lower the income on Sample's own return. |
| On Sample's own return only the IRA deduction (Schedule 1, line 20) is asked here. Student loan interest can't be deducted by someone who can be claimed as a dependent. | move to help |  |
| Only if a Trump account was set up for Sample and more than $5,000 was put in for 2026 (not counting rollover, general and pilot program contributions). The excess left in the account is taxed at 6% ... | shorten | Only if more than $5,000 went into Sample's Trump account in 2026. The extra amount still in the account is taxed at 6%. |

## Hide when not relevant

| What | Hide when | The app already knows from |
|---|---|---|
| the whole screen | the app is not preparing this dependent's own return | MultiReturnService.returns() has no 'dependent_own' row for this dependent (form-dependent.component.ts:506 ownReturnOn; the sidebar already prints 'Dependent is claimed on the parents' return') |
| the IRA question | the dependent has no pay on file (no W-2, no household pay) and no Form 5498 | the dependent's statements and Employment answers |
| the Trump card | no Trump account: election not Yes and 'already has a Trump account' not Yes on the Dependent form | dependent record trumpAccount.election / alreadyOpen (form-dependent.component.ts:42-44) |
| the Trump card | date of birth unknown (today it shows in that case) | dependent record |
| the sidebar item | both of the above hidden | as above |

## Ask once

| Question | Also asked on | Should live on |
|---|---|---|
| Whether Sample has a Trump account | dependent (Trump account section) | the Trump account screen |
| IRA contribution amount | Form 5498 statement (IRA Contribution Information) under Statements | the statement when entered; typed only otherwise |

## Fill in for the user

| Field | From | How shown |
|---|---|---|
| IRA contribution | the dependent's Form 5498 | read-only with 'change' |
| Deduction limit | the dependent's pay (W-2 + household pay) | result line |

## Input speed

- Typical user: A parent of a 17-year-old with a summer job and no IRA (estimate).
- Today: Open, read a 3-line intro about things that are not asked, 1 click No, pass three Trump boxes, Save.
- After: 0: the screen is not listed; with a Form 5498 on file, 0 clicks and a result line (estimate).
- Biggest saving: Not listing the screen when neither part can apply.

## Quick wins

- Dependent-specific one-line intro.
- Hide the Trump card when the Dependent form shows no Trump account.
- Do not show the Trump card when the date of birth is missing.
- Merge the gate and the single IRA box into one card.
- Plain Trump labels without line numbers.

## Bigger changes

- One 'Trump account' screen for election, address and excess.
- Gate the IRA question on the dependent's pay / Form 5498.

## Questions for the owner

- May the Trump excess questions move next to the Trump account election (one screen)?
- Should the IRA question be hidden for a dependent with no pay on file, or only pre-answered?

## Possible defects

- Intro text promises student loan interest, educator expenses and alimony that the dependent copy never asks (confirmed in the screenshot).
- Trump card appears when the date of birth is unknown (trumpApplies true without a date, :675).
- Listed when no own return is prepared.

## Suggestions for the standard

- Add a relevance rule for whole screens: a screen that feeds a return that is not being prepared is not listed (applies to all own-return screens on a dependent's tab).
- When a shared component runs in a cut-down mode, its title, intro and first card title must come from the mode, not from the full form (S1).

## Tax wording to verify

- A traditional IRA deduction is limited to taxable compensation and can be reduced when the person is covered by a workplace plan - 'How much was put in' is right only if the app applies both limits; keep 'to deduct' if the user must enter the deductible part.
- Roth IRA contributions are not deductible - the question must keep 'traditional'.
- Trump account limits ($5,000, exempt contribution types, 6% tax) are quoted from the screen text, not checked against IRS instructions for Form 5329.

## Not checked

- Not opened in a browser; keyboard order, focus and error states are from code only.
- The IRA card's extra fields in the shared template (workplace-plan coverage, if any) were not traced for the dependent mode beyond the one box seen.
- Help texts not read.
- Whether the calculation limits the IRA deduction by the dependent's pay.

