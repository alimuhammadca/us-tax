# Medicaid waiver payments

- Tab: dependent | Section: Incomes (dependent tab) | Form id: `medicaid-waiver-dependent`
- Component: `us-tax-ui/src/app/forms/form-medicaid-waiver-taxpayer.component.ts:105 (template 105-670; W-2 counter 1318-1322)`
- Purpose: For money a state Medicaid program paid your dependent for caring at home for someone with a disability - that pay is usually not taxed.
- Who needs it: A dependent with their own return who is a paid home carer under a Medicaid waiver program - very rare (an adult dependent caring for a relative).
- Proposed name: **(not listed for a dependent; a line under the job-pay screen's 'Less common situations')** - Only if a state Medicaid program paid Sample to care for someone with a disability at home.
- Placement: merge with the dependent's job-pay screen as a 'Less common situations' line (move out of the sidebar for dependents) - a carer-pay screen on every child's tab is noise.

## Scores (1 poor - 5 good)

| Area | Score | Why |
|---|---|---|
| layout | 3 | One question per card and it fits a window; first control at about y=482, close to the 500 px limit; full-width amber panel is the heaviest object. |
| language | 2 | Named correctly, but 'Screening', 'Self-employment check', 'sole proprietor', 'Notice 2014-7', 'Part V, Other Expenses' and 'you can choose' / 'paid you' / 'Note to self' slips. |
| sections | 2 | Cards titled with program words; six cards for one topic when fully open (from code). |
| flow | 3 | Gate first and the routing question second is right; the rest (cap, election) is asked of everyone who says Yes. |
| speed | 4 | 1 click for nearly every dependent. |
| relevance | 1 | A carer-pay screen on every dependent's tab, own return or not, child or adult; counter shows the household's W-2s; sends the user to a screen that does not exist. |
| consistency | 2 | Native unspaced radios, amber panel style and chip differ from sibling dependent screens. |

## Today

Reuses the family-head component form-medicaid-waiver-taxpayer. The section-by-section analysis of the shared template is in the family-head file for the same component; this file concentrates on what differs for a dependent. Title and questions use the child's name. It opens with a card titled 'Screening', a two-line note and 'Did Sample receive Medicaid waiver payments in 2026? *'; the first control is at about y=482. A green chip says 'Forms W-2 (Wage and Tax Statement) on file: 1' although the child has none. After Yes comes 'Self-employment check'; answering Yes there shows a heavy amber panel that sends the user to 'Business income (Schedule C)' - a screen a dependent's tab does not have. With No, four more cards follow (payers, 'About the program', 'Federal per-person cap', 'Earned-income election'). Radios are the browser's small ones with no spacing ('Yes' and 'No' almost touch).

| Section | Opens when | Questions | Remark |
|---|---|---|---|
| Screening | always | 1 | gate |
| Self-employment check | gate = Yes | 1 | Yes ends the screen with an amber panel |
| Available statements | matching statements exist | 0 | from code, not seen |
| Medicaid waiver payments (payer rows) | not self-employed | 9 | per payer: person cared for, lived in home, payer name, EIN, source type, qualified, box 12 II, included in box 1, other taxable, note - from code |
| About the program | not self-employed | 2 | from code |
| Federal per-person cap | not self-employed | 3 | from code |
| Earned-income election | not self-employed | 1 | from code |

Counts: sections 2, questions default 1, questions all open 2, help icons 2, notes 3, words all open 260, height default px 856, height expanded px 977, first question y px 482

## Findings

- **[High / relevance / effort S]** 'Medicaid waiver payments' is a permanent item in the Incomes list of every dependent - a 4-year-old included. It is about being paid as a home carer. Nothing on the dependent's record (age, own return, a W-2 with box 12 code II, a 1099) is used to decide whether to show it.
  - Evidence: us-tax-ui/src/app/shell/shell.component.ts:1174; screenshot sidebar
  - Recommendation: For a dependent, do not list it; reach it from one line in 'Less common situations' of the job-pay screen, or show it when a statement of the dependent hints at it (W-2 box 12 code II). (S7 S6)
- **[High / relevance / effort S]** This screen is for the dependent's OWN tax return, yet it is listed for every saved dependent - including one for whom no own return is being prepared. In the screenshots the sidebar's Tax Return section says 'Dependent is claimed on the parents' return' while this screen sits a few lines above it. 
  - Evidence: us-tax-ui/src/app/shell/shell.component.ts:1583-1634 (dependent lists depend only on dependentId); screenshots: sidebar of any dependent__*.expanded.png
  - Recommendation: Show it only after the user has said <name> needs their own return (the app already has that fact); otherwise leave it out of the sidebar and checklist. (S7 S5)
- **[High / defect / effort S]** The chip 'Forms W-2 (Wage and Tax Statement) on file: 1' counts the household's W-2s; this child has none (Employment says 0).
  - Evidence: dependent__medicaid-waiver-dependent.expanded.png x=1060-1368 y=197; us-tax-ui/src/app/forms/form-medicaid-waiver-taxpayer.component.ts:1318-1322 (entriesForForm('w-2')().length); the comment at :1139 says the auto-fill is skipped for a dependent
  - Recommendation: Count only the dependent's own W-2s; neutral style for zero. (S9)
- **[High / defect / effort M]** After 'Does Sample run a home-care business as a sole proprietor that receives these payments?' = Yes, the amber panel says 'Payments from Sample's own home-care business go on Schedule C (Profit or Loss From Business), not here. Add the business on Business income (Schedule C): enter the full payments on line 1 and the nontaxable (Notice 2014-7) part as an expense in Part V, Other Expenses, written as "Notice 2014-7".' A dependent's tab has no Business income screen (the name is bold text, no link).
  - Evidence: dependent__medicaid-waiver-dependent.expanded.png y=766-895; us-tax-ui/src/app/forms/form-medicaid-waiver-taxpayer.component.ts:195-201, :2000 (link target null for a dependent)
  - Recommendation: On a dependent's tab say what is possible ('This app can't yet enter a business for a dependent') or provide the screen. (S23 S24)
- **[Medium / language / effort S]** Card titles are program words: 'Screening', 'Self-employment check'. Slips to the wrong person: intro '... and you can choose to count them as earned income', hint 'The agency or employer that paid you.', 'Note to self (optional)', 'If you're not sure, leave this as No.', 'You answered No, but ...', 'You turned on the earned-income election'.
  - Evidence: us-tax-ui/src/app/forms/form-medicaid-waiver-taxpayer.component.ts:134,169,309,437-442,483,622,647; subtitle in screenshot y=291
  - Recommendation: Titles that say what is asked; 'Sample' for the carer, 'you' only for the parent typing. (S14 S20)
- **[Medium / accessibility / effort S]** Yes / No are bare native radios 12 px apart with the labels touching ('Yes ( ) No'), smaller than the 20 px rings on sibling screens.
  - Evidence: dependent__medicaid-waiver-dependent.expanded.png y=491, 742
  - Recommendation: Shared Yes / No control. (S17 S25)
- **[Low / layout / effort S]** The gate card holds a two-line note that repeats the intro ('Medicaid waiver payments come from a state Medicaid program for in-home care of someone with a disability. If Sample didn't receive any, answer No and this screen is done.') before the question, pushing the first control to about y=482.
  - Evidence: screenshot y=409-492; metrics first control y 423 + 59
  - Recommendation: Intro once; question directly under the title. (S3 S21)
- **[Medium / flow / effort M]** Buttons are 'Reset' (left) and 'Save' (right) only. There is no Back / Next on a dependent's tab, the bar is not sticky, and after Save nothing says what is next for this child.
  - Evidence: screenshot bottom bar; us-tax-ui/src/app/shell/shell.component.ts:2757-2758 (the dependent tab's order is the single screen 'dependent')
  - Recommendation: Same sticky footer as every other input form: Back / Save / Save and continue, following the dependent tab's own short list. (S4 S24)

## Proposed form

1. **Gate** - shown when: only when opened from 'Less common situations', or when one of Sample's statements shows W-2 box 12 code II
   - In 2026, was Sample paid by a state Medicaid program to care at home for someone with a disability? (Yes / No)
   - _With a code II W-2 the app states the fact instead of asking._
2. **How Sample was paid** - shown when: gate = Yes
   - Does Sample run their own home-care business that gets these payments? (Yes / No)
   - _Yes on a dependent's tab: plain message, no dead-end instruction._
3. **Each payer** - shown when: not a business
   - Pick the statement (Sample's W-2 / 1099-MISC / 1099-NEC) or type the payer's name
   - Did the person Sample cared for live in the same home as Sample? (Yes / No)
   - Amount for this care (money) - the app sorts it into not taxed / taxed from the answer above
   - W-2 only: how much of it is already in box 1 (money)
   - _Running totals: 'Not taxed: $X - Taxed: $Y'._
4. **Credits** - shown when: a not-taxed amount exists AND Sample's own return could get an earned income credit
   - Count these untaxed payments as Sample's earnings when working out credits? (Yes / No)
5. **Less common situations** - shown when: closed
   - Sample cared for more than one person -> how many under 19, how many 19 or older
   - The payments are untaxed for another reason

## Label rewrites

| Current | Proposed | Why |
|---|---|---|
| Screening | Did Sample get these payments? | Program word. |
| Did Sample receive Medicaid waiver payments in 2026? * | In 2026, was Sample paid by a state Medicaid program to care at home for someone with a disability? | Explains the term inside the question. |
| Self-employment check | How Sample was paid | Plain. |
| Does Sample run a home-care business as a sole proprietor that receives these payments? | Does Sample run their own home-care business that gets these payments? (Most carers don't - they are paid as employees or by the program.) | Plain; default direction given. |
| Did this person live in Sample's home with Sample? | Did the person Sample cared for live in the same home as Sample? | Clearer. |
| Qualified Medicaid waiver payments | Payments for care of someone living in Sample's home (not taxed) | Says what 'qualified' means. |
| Taxable payments not in W-2 box 1 | Payments for care of someone living elsewhere, not already in W-2 box 1 (taxed) | Plain. |
| Count Sample's qualified (nontaxable) Medicaid waiver payments as earned income for the earned income credit and the additional child tax credit? | Count these untaxed payments as Sample's earnings when working out credits? (It can raise the earned income credit; it never raises the tax.) | Says why one would. |
| Note to self (optional) | Your note (optional, not sent to the IRS) | No 'self' on a child's screen. |

## Notes and help

| Current | Action | Proposed |
|---|---|---|
| Tell us about payments Sample received in 2026 from a state Medicaid waiver program for caring for someone with a disability. Payments for care of someone who lives in Sample's home are not taxable, and you can choose to count them as earned income for the earned income credit and the additional child tax credit. | shorten | Only if a state Medicaid program paid Sample to care for someone with a disability. Pay for care of someone living in Sample's home is not taxed. |
| Medicaid waiver payments come from a state Medicaid program for in-home care of someone with a disability. If Sample didn't receive any, answer No and this screen is done. | cut |  |
| Payments from Sample's own home-care business go on Schedule C (Profit or Loss From Business), not here. Add the business on Business income (Schedule C): enter the full payments on line 1 and the nontaxable (Notice 2014-7) part as an expense in Part V ... | shorten | A home-care business is reported as business income, which this app can't yet enter for a dependent. If Sample was paid as an employee or by the program, answer No. |

## Hide when not relevant

| What | Hide when | The app already knows from |
|---|---|---|
| the whole screen | the app is not preparing this dependent's own return | MultiReturnService.returns() has no 'dependent_own' row for this dependent (form-dependent.component.ts:506 ownReturnOn; the sidebar already prints 'Dependent is claimed on the parents' return') |
| the sidebar item | the person is a dependent and no statement of theirs hints at it (W-2 box 12 code II) | dependent's W-2s matched by SSN; person kind |
| the whole screen | the dependent is under about 14 at year end | date of birth on the dependent's record |
| 'Federal per-person cap' card | Sample cared for one person (ask only inside 'Less common') | this form |
| 'Earned-income election' | no not-taxed amount entered (the code already warns about this combination) | this form |
| Schedule C instruction | dependent tab (no Business income screen) | us-tax-ui/src/app/forms/form-medicaid-waiver-taxpayer.component.ts:2000 |

## Ask once

| Question | Also asked on | Should live on |
|---|---|---|
| Payer name / EIN / amounts | W-2, 1099-MISC, 1099-NEC statements | statements (pick, don't retype - the 'Available statements' list filtered by the dependent's SSN exists; only the automatic W-2 fill is skipped for a dependent, form-medicaid-waiver-taxpayer.component.ts:1139) |

## Fill in for the user

| Field | From | How shown |
|---|---|---|
| Payer rows | the dependent's own W-2 / 1099-MISC / 1099-NEC matched by SSN | 'Bring in' list (exists today, filtered by the dependent's SSN) |
| Gate | W-2 box 12 code II on the dependent's W-2 | fact line |

## Input speed

- Typical user: Any dependent - nearly all answer No (estimate).
- Today: Open the screen, read 6 lines, 1 click, Save. The cost is the screen being listed at all, with a chip that claims a W-2.
- After: 0: not shown (estimate).
- Biggest saving: Removing the screen from the default list for dependents.

## Quick wins

- Count only the dependent's W-2s in the chip.
- Rename 'Screening' and 'Self-employment check'.
- Remove 'you' / 'self' slips.
- Shared Yes / No control.
- Replace the Schedule C instruction on a dependent's tab.

## Bigger changes

- Unlist for dependents; open from the job-pay screen.
- One amount per payer sorted by the 'same home' answer instead of separate qualified / taxable boxes.

## Questions for the owner

- May this screen be removed from a dependent's sidebar and reached only on request?
- What should a dependent with a home-care business be told - is a dependent's Schedule C planned?

## Possible defects

- W-2 counter shows the household's count on a dependent's screen (code-confirmed).
- Amber panel instructs the user to use 'Business income (Schedule C)', which does not exist on a dependent's tab.
- Listed when no own return is prepared.
- In the 'Available statements' list the recipient label can only be 'You', 'Spouse' or 'Unknown' (recipientLabelFor, :1593-1598) - a dependent's own statement would read 'Recipient: Unknown' (from code, not seen).

## Suggestions for the standard

- Add a relevance rule for whole screens: a screen that feeds a return that is not being prepared is not listed (applies to all own-return screens on a dependent's tab).
- Dependent tabs need a written wording rule: 'you' always means the signed-in parent; the dependent is always named. Shared components must take every pronoun from the who-helper - a lint for literal 'you / your / I' in shared templates would catch the misses.
- Message boxes: define three styles (blocking / warning / tip) - this amber panel, Employment's blue panels and Child's interest's orange text are three looks for the same job.

## Tax wording to verify

- Notice 2014-7 excludes payments when the carer and the person cared for live in the same home under the plan of care; 'the same home as Sample' must keep the 'carer's home' meaning (IRS Q&A 2 and 4, cited in the template).
- Sorting one amount into taxed / not taxed from a single Yes/No only works when a payer's payments are all for one person - keep a split option.
- The earned-income choice applies to all qualified payments (all or none) - the rewrite must not suggest a partial choice.

## Not checked

- Not opened in a browser; keyboard order, focus and error states are from code only.
- Everything after 'Self-employment check' was read in code only - the capture answered Yes there, which hides the rest.
- The joint-home totals and spouse logic do not apply to a dependent and were skipped.
- Help texts for the dependent not read.

