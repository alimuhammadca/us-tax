# Disabled access credit (Form 8826)

- Tab: taxpayer | Section: Deductions | Form id: `disabled-access-credit-taxpayer`
- Component: `us-tax-ui/src/app/forms/form-own-business-credit.component.ts:37 (one config-driven component for four credits); questions in us-tax-ui/src/app/data/own-business-credit-config.ts:65-84`
- Spouse copy: `disabled-access-credit-spouse` - Same component and the same config text: the gate still says 'Did the business pay...' (no 'your spouse's business'), only the title suffix and the business list change. Seen: title 'Disabled access credit (Form 8826) (spouse)'. A Schedule K-1 pass-through question, when the config has one, is asked on the family head's copy only (from code; this credit's config has none).
- Purpose: If your small business spent money in 2026 to make it usable by people with disabilities - a ramp, an interpreter, adapted equipment - you can get back half of it as a credit, up to $5,000.
- Who needs it: Owners of a small Schedule C business or farm (receipts up to $1 million or at most 30 full-time employees) that paid for accessibility - rare.
- Proposed name: **Making your business accessible (credit)** - Half of what your small business paid for accessibility, up to $5,000.
- Placement: merge into a 'Business credits' area shown only to business owners, alongside the other own-business credits (Forms 6765, 8844, 8941) and Form 8881, each opened from a short chooser; not a top-level Deductions item.

## Scores (1 poor - 5 good)

| Area | Score | Why |
|---|---|---|
| layout | 2 | Four full-width cards holding five controls: about 1,200 px for what fits in 400. Every field is 460 px in the left half with the right half empty; 48 px between cards and 20-24 px card padding make the content look sparse; Save below the fold. |
| language | 3 | The gate is plain. But 'Eligible access expenditures paid', 'The expenditures (line 1)', 'Gross receipts', 'Kind of business' with schedule letters, and a title with the form number are not. |
| sections | 2 | A section per one or two fields breaks S10 three times. 'An eligible small business' hides an either/or test. |
| flow | 3 | Business, eligibility, amount is logical, but the amount - the one thing the user came to enter - is last, and eligibility can usually be answered from data the app has. |
| speed | 3 | Only 3 typed values and 3 picks, but two of them (business, gross receipts) are known to the app. |
| relevance | 2 | Listed for every filer and spouse; the component already knows whether any business exists. |
| consistency | 2 | Shares one component with three other credits (good internally) but that component differs from the rest of Deductions: title keeps '(Form 8826)', 2-column grid, 'btn-secondary' Add and grey 'Remove' without confirmation in row lists (not used by this credit), help popups titled with the field label, no help on the business fields, spouse wording not adapted. |

## Today

The title carries the form number twice over: 'Disabled access credit (Form 8826) (E2E)'. A three-line intro gives the whole formula ('50% of what was spent above $250, counting up to $10,250, so at most $5,000') and a deduction rule. One boxed question follows: 'Did the business pay to make it accessible to people with disabilities in 2026?' (first question y=366). Yes opens three more full-width boxes, each with one or two 460 px fields in the left half: 'The business' ('Kind of business', then 'Which business'), 'An eligible small business' ('Gross receipts for 2025', 'Full-time employees in 2025') and 'The expenditures (line 1)' ('Eligible access expenditures paid'). Four boxes and four Clear buttons for five inputs; 1,219 px. No result is shown.

| Section | Opens when | Questions | Remark |
|---|---|---|---|
| The credit | always | 1 | One yes/no in a card with Clear (S10). |
| The business | gate = Yes | 2 | 'Kind of business' then 'Which business'; neither has a help icon. |
| An eligible small business | gate = Yes | 2 | Two optional boxes that are alternatives ('Answer either' is only in help); the title reads as a statement, not a test. |
| The expenditures (line 1) | gate = Yes | 1 | The only number that drives the credit, last on the page, in its own box. |

Counts: sections 4, questions default 1, questions all open 5, help icons 4, notes 1, words all open 125, height default px 856, height expanded px 1219, first question y px 366

## Findings

- **[High / sections / effort S]** Four cards ('The credit', 'The business', 'An eligible small business', 'The expenditures (line 1)') each with its own 'Clear' for a total of five inputs; the page is 1,219 px tall.
  - Evidence: disabled-access-credit-taxpayer.expanded.t1.png; metrics sections y=283, 469, 668, 947
  - Recommendation: One section, five questions in a single reading column, no per-question cards. Fits in one window. (S10, S2, S3)
- **[High / relevance / effort M]** The form appears in every filer's and spouse's list; with no business entered, 'Which business' says 'None entered yet - add it on Business income (Schedule C)'.
  - Evidence: shell.component.ts:1109-1110; template 'noBusiness' note
  - Recommendation: List it only for people with a business or farm; reach it from a 'Business credits' chooser. (S7)
- **[Medium / prefill / effort M]** 'Gross receipts for 2025' and 'Kind of business' / 'Which business' are typed or picked by hand. The app has last year's business receipts when the 2025 return was prepared here (or from the uploaded prior-year return), and the list of this year's businesses.
  - Evidence: config :72-76; template business section
  - Recommendation: Preselect the only business; show last year's receipts as a fact with 'change' when known. (S5, S8, S26)
- **[High / language / effort S]** The either/or eligibility test is invisible: two boxes 'Gross receipts for 2025' and 'Full-time employees in 2025' under the title 'An eligible small business'; 'Answer either' appears only inside the help popup.
  - Evidence: config :72-76; expanded.t1.png y=757-920
  - Recommendation: Ask as questions with the thresholds: 'Did the business take in $1 million or less in 2025?' - only if No: 'Did it have 30 or fewer full-time employees in 2025?'. If both are No, say the credit is not available. (S6, S11, S14)
- **[Medium / other / effort S]** No result. The intro gives the formula in words ('50% of what was spent above $250, counting up to $10,250, so at most $5,000') and leaves the arithmetic to the reader.
  - Evidence: config :66-69; no result line in the template
  - Recommendation: Result line under the amount: 'Credit: $1,875 (half of $4,000 minus the first $250)', and 'Your business expenses are reduced by the same $1,875'. (S13)
- **[Medium / validation / effort S]** Nothing tells a business that is too large (over $1 million and over 30 employees) or that spent $250 or less that the credit is zero.
  - Evidence: config has no showIf / warning for this credit (from code)
  - Recommendation: State the reason next to the answer and hide the amount box when the business is not eligible. (S7, S23)
- **[Low / consistency / effort S]** Title 'Disabled access credit (Form 8826) (E2E)' keeps the form number, unlike 'Education credits (E2E)' or 'Credit for tax credit bonds (E2E)'; the spouse copy asks 'Did the business pay...' without saying whose business; the business fields have no help icons while every other field does.
  - Evidence: expanded.t1.png y=196; _spouse_sheet2.png; template business section
  - Recommendation: Standard title pattern; 'your business' / 'your spouse's business' in the gate. (S1, S20)
- **[Medium / prefill / effort M]** Help for the amount says 'Enter these costs as an other expense of the business too; the credit is taken back off them.' - the same money on two screens.
  - Evidence: config :80
  - Recommendation: Enter once; carry to the business expenses (or show the linked amount). (S8, S26)
- **[Low / language / effort S]** Intro (three lines) explains the formula and the deduction rule before the user has said whether they spent anything.
  - Evidence: expanded.t1.png y=262-320
  - Recommendation: One sentence of purpose; the formula appears as the result. (S1, S21)

## Proposed form

1. **Opening question (no card)** - shown when: the person has a business or farm; otherwise the form is not listed
   - In 2026, did your business pay for anything to make it usable by people with disabilities - a ramp, wider doors, an interpreter, adapted equipment? (Yes / No)
2. **About the business (one plain section, single column)** - shown when: step 1 = Yes
   - Which business? (preselected and shown as a fact when there is one)
   - Did the business take in $1 million or less in 2025? (pre-answered from last year's return when known)
   - Only if No: Did it have 30 or fewer full-time employees in 2025?
   - _Both No: 'This credit is only for smaller businesses - nothing more to enter.'_
3. **What you paid** - shown when: the business is small enough
   - How much did the business pay for accessibility in 2026?
   - _Result line: 'Credit: $x (half of the amount over $250, up to $5,000). Your business expenses are reduced by the same $x.' Amount of $250 or less: 'The first $250 does not count, so there is no credit.'_

## Label rewrites

| Current | Proposed | Why |
|---|---|---|
| Disabled access credit (Form 8826) (E2E) | Credit for making your business accessible  (Form 8826, small) - <name> | Plain title; form number second and smaller. |
| Did the business pay to make it accessible to people with disabilities in 2026? | In 2026, did your business pay for anything to make it usable by people with disabilities - a ramp, wider doors, an interpreter, adapted equipment? | 'Your'; examples in the question. |
| Kind of business / Which business | Which business? (list of your businesses and farms) | One pick; no schedule letters. |
| Gross receipts for 2025 | Did the business take in $1 million or less in 2025 (total sales before expenses)? | The test, not the raw number. |
| Full-time employees in 2025 | Did the business have 30 or fewer full-time employees in 2025? | Same; asked only if the first is No. |
| Eligible access expenditures paid | How much did the business pay for accessibility in 2026? (not for a new building) | Plain; carries the main exclusion. |
| The expenditures (line 1) | (no section title - part of one short form) | Removes a one-field card. |
| An eligible small business | Is the business small enough? | If a sub-heading is kept, it should say what is being checked. |

## Notes and help

| Current | Action | Proposed |
|---|---|---|
| A credit for a small business that spends money to make it accessible to people with disabilities - removing barriers, interpreters, readers, adapted equipment. It is 50% of what was spent above $250, counting up to $10,250, so at most $5,000. The amount of the credit can't also be deducted, so the business's other expenses go... | shorten | A small business that pays to become accessible to people with disabilities gets half the cost back as a credit - up to $5,000 a year. |
| Help: An eligible small business had gross receipts of $1,000,000 or less for the preceding tax year, OR no more than 30 full-time employees. Answer either. | merge | Becomes the two questions themselves. Help keeps: 'Full-time means at least 30 hours a week for 20 or more weeks of the year.' |
| Help: The total for the year (line 1). Enter these costs as an other expense of the business too; the credit is taken back off them. | shorten | Count what you paid in 2026 to remove barriers or provide aids: ramps, door widening, interpreters, readers, adapted equipment. Not new construction. Example: a $4,000 ramp gives a $1,875 credit. |
| None entered yet - add it on Business income (Schedule C). | keep | You have not entered a business yet - add it on Business income. |

## Hide when not relevant

| What | Hide when | The app already knows from |
|---|---|---|
| Whole form and spouse copy (sidebar) | the person has no business or farm | business-income-* / farm-income-* (activity names already loaded by the component) |
| 'Kind of business' and 'Which business' | exactly one business or farm exists (show it as a fact) | same |
| Employee question | receipts were $1 million or less | first eligibility answer |
| Amount box | the business fails both size tests | the two eligibility answers |
| Receipts question | last year's gross receipts for that business are known | 2025 return prepared here (Schedule C line 1) - verify availability |

## Ask once

| Question | Also asked on | Should live on |
|---|---|---|
| Kind of business / Which business | Small employer retirement plan credits, Small employer health insurance credit, Empowerment zone employment credit, Credit for increasing research activities, Home office, Depreciable assets | A single 'business credits' entry that picks the business once, or preselection everywhere |
| Number of employees last year | Small employer retirement plan credits ('Employees paid $5,000 or more in 2025'), Small employer health insurance credit | A shared 'Your employees' block on Business income (definitions differ per credit) |
| Accessibility costs | Business income other expenses (help says to enter them there too) | This form, carried to the business expenses |

## Fill in for the user

| Field | From | How shown |
|---|---|---|
| Which business | Business income / Farm income names | 'For: <business> - change' |
| Receipts of $1 million or less in 2025 | 2025 return prepared here, or the uploaded prior-year return if it holds Schedule C totals (verify) | 'Your 2025 sales were $182,000 - small enough' |
| Credit amount | The entered cost | Result line |

## Input speed

- Typical user: A shop owner with one business who paid $4,000 for a ramp
- Today: Estimate: 1 gate click, 2 dropdown picks, 2 typed eligibility numbers (or one), 1 typed amount, scroll 1.5 screens to Save - 3 clicks, 2-3 typed fields
- After: Estimate: 1 gate click, 1 yes/no, 1 typed amount, result visible, no scrolling - 2 clicks, 1 typed field
- Biggest saving: One compact section with the business preselected and eligibility as a yes/no.

## Quick wins

- Collapse the four cards into one section.
- Title without the form number; 'your business' in the gate.
- Eligibility as yes/no questions with the thresholds in the question.
- Add a result line.
- Help icons (or none needed) consistently; preselect the only business.

## Bigger changes

- List only for business owners; a business-credits chooser.
- Prefill last year's receipts.
- Carry the cost to the business expense screen automatically.
- Apply the same restructuring to the other three credits served by this component.

## Questions for the owner

- May eligibility be asked as yes/no ('$1 million or less?', '30 or fewer employees?') instead of the exact figures? The form itself needs only the cost; the figures are an eligibility test. Example: the owner clicks Yes instead of typing 182,000.
- Should the four own-business credits and Form 8881 become one 'Business credits' screen with a tick list?

## Possible defects

- Spouse copy gate reads 'Did the business pay...' with no indication it is the spouse's business (config text is shared; seen in _spouse_sheet2.png).
- Title pattern differs from all sibling forms: '(Form 8826)' stays in the page title (seen).
- A business failing both size tests gets no message (from code; compute behaviour not checked).
- Row lists in this shared component remove without confirmation (noted in findings/deductions.md; not used by this credit).

## Suggestions for the standard

- A minimum content rule for a section card: at least three questions, otherwise it is a sub-group or nothing.
- A rule for either/or eligibility tests: ask the first, ask the second only if needed.
- Thresholds belong in the question as a yes/no when the exact number is not printed on the form.

## Tax wording to verify

- The size test is gross receipts of $1,000,000 or less (reduced by returns and allowances) OR 30 or fewer full-time employees in the preceding year, and the business must elect the credit by filing the form; a yes/no must keep 'preceding tax year' and the full-time definition in help.
- Eligible costs must be reasonable and necessary to comply with the Americans with Disabilities Act and exclude new construction (facilities first placed in service after November 5, 1990, per the form instructions - verify); my examples must not widen that.
- Members of a controlled group and partners / S corporation shareholders share one $10,250 limit - not covered by the screen as far as I read.
- Form 8826 revision cited in the config is September 2017; whether a newer revision applies for 2026 was not checked.

## Not checked

- 'Which business' with a business entered, and any K-1 pass-through section: from code, not seen.
- Help popups not opened (help text read from the config).
- yamls/8826-disabled-access-credit-taxpayer.yaml not compared (a spouse yaml does not exist in the folder).
- The other three credits served by the same component are in another batch.
- Word count is an estimate from 698 measured characters.

