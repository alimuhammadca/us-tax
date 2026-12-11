# Investment interest (Form 4952)

- Tab: taxpayer | Section: Deductions | Form id: `investment-interest-expense-deduction`
- Component: `us-tax-ui/src/app/forms/form-interest-expense.component.ts:55 (template 55-182, field lists 275-300; help in data/investment-interest-help.ts)`
- Spouse copy: `investment-interest-expense-deduction-spouse` - Same component with 'your spouse' wording ('Did your spouse pay interest on money borrowed for investments in 2026...', 'Your spouse's statements show...'). On a joint return the two copies are merged into the one Form 4952, so a couple with a joint brokerage margin loan must decide on which tab to type it - and can type it on both.
- Purpose: If you borrowed money to invest (for example a margin loan from your broker) and paid interest on it, tell us the interest and your investment income so we can work out how much you can deduct.
- Who needs it: Investors who paid margin or other investment-loan interest and who itemize deductions, or who carry unused investment interest from last year - occasional to rare for ordinary filers.
- Proposed name: **Interest on money borrowed to invest** - Margin-loan or other investment-loan interest you paid - deductible up to what your investments earned.
- Placement: stay in Deductions but list it under the itemized-deductions group (it is part of Schedule A) and only suggest it when the user has brokerage statements or a carryover; on a joint return merge the two copies into one.

## Scores (1 poor - 5 good)

| Area | Score | Why |
|---|---|---|
| layout | 3 | Tidy three-column grid, but full-width boxes (S2), 298 px money boxes (S15), labels of one and two lines side by side push the boxes out of line ('Investment interest paid or accrued in 2026' vs the two-line 'Disallowed investment interest from 2025 (Form 4952 line 7)'), pale grey section notes, oversized 'None entered yet' notes, no sticky Save. |
| language | 2 | Field labels are the IRS line captions: 'Gross income from property held for investment', 'Net capital gain part of that gain', 'Disallowed investment interest from 2025 (Form 4952 line 7)', 'Is any of it for a trade or business that isn't a passive activity?', 'an activity you aren't at risk in'. The election is phrased as a wish. The section title 'Where the deduction goes' describes plumbing. |
| sections | 3 | Four sections follow the paper form and are a fair grouping, but the title of the gate card repeats the page title, and common and rare items carry equal weight. |
| flow | 3 | Follows the paper order (interest, income, election, split), which suits someone copying from last year's Form 4952 but not a first-time user: the result is never shown, and the election is asked before the user can know whether it helps. |
| speed | 3 | A typical margin-loan investor types one number (the interest); everything else can stay blank because statements fill it. The screen does not make that clear, so users will fill five income boxes by hand. |
| relevance | 2 | Three rare 'where it goes' questions and the AMT box are shown to everyone; the royalties and business questions show even when the person has no royalty property or business (the pick list then says 'None entered yet'). Nothing reacts to the user taking the standard deduction. |
| consistency | 3 | Shared frame, Clear buttons and save-partial like its siblings. Differences: information in placeholders, 'section-instructions' paler than notes elsewhere, pointer-note unstyled, plain-text screen names where sibling forms use links ('add it on Rental & royalty income'). |

## Today

A three-line intro explains the limit and ends 'It counts only if you itemize.' One boxed question opens the form: 'Did you pay interest on money borrowed for investments in 2026, or have investment interest carried over from 2025?' (first question y=366). Yes opens four more full-width boxes at once - 'Interest' (3 amounts), 'Investment income' (5 amounts), 'Qualified dividends and capital gain' (an election asked as 'Do you want to include...?') and 'Where the deduction goes' (three yes/no about royalties, a non-passive business and at-risk activities). All open it is 2,145 px (2.7 screens) with 19 controls and 19 help icons. Section notes are in very pale grey; two 'None entered yet' notes are in oversized body text; three boxes use the placeholder to carry real information ('Same as carried over', 'Figured from Schedule D').

| Section | Opens when | Questions | Remark |
|---|---|---|---|
| Investment interest | always | 1 | One yes/no in a card with Clear (S10). A double question (paid this year OR carried over). |
| Interest | gate = Yes | 3 | Third box is the alternative-minimum-tax carryover that 'most people leave blank' (help) but everyone sees. |
| Investment income | gate = Yes | 5 | Form 4952 lines 4a, 4b, 4d, 4e, 5 under IRS wording; blanks are filled from statements at compute, said only in a long grey paragraph and in placeholders. |
| Qualified dividends and capital gain | gate = Yes | 2 | A tax election with a real cost, asked with no figures to decide by. |
| Where the deduction goes | gate = Yes | 8 | Three rare splits, always shown; each opens an amount and (two of them) a pick list of properties or businesses. |

Counts: sections 5, questions default 1, questions all open 19, help icons 19, notes 6, words all open 329, height default px 856, height expanded px 2145, first question y px 366

## Findings

- **[High / speed / effort M]** The 'Investment income' section shows five empty boxes. The fact that blanks are filled from the user's Forms 1099-INT and 1099-DIV is told only in a 90-word grey paragraph ('If you leave the first two boxes blank, these amounts are used, with the changes from the Dividend income screen (dividends with no statement added; another person's share and dividends that aren't qualified taken out, as on Form 1040 lines 3a and 3b)...') and in placeholders like 'From your statements: 1,234.00'.
  - Evidence: form-interest-expense.component.ts:92-102, 357-361; expanded.t1.png y=866-1020
  - Recommendation: Show the statement-derived income as read-only lines with their source ('Interest and dividends from your statements: $1,234 - change') and ask only for what statements cannot know (other investment income, investment expenses). (S9, S26, S21)
- **[High / language / effort L]** The election is asked as 'Do you want to include qualified dividends or net capital gain in investment income?' followed by 'Amount to include'. Saying Yes moves that income from the low capital-gain rates to ordinary rates; the screen gives no figure to decide with.
  - Evidence: form-interest-expense.component.ts:109-118; expanded.t1.png y=1100-1280
  - Recommendation: Ask it only when interest exceeds investment income (otherwise it cannot help). Show the trade-off in numbers ('$800 of your interest cannot be deducted this year. You may deduct it now by having $800 of your dividends taxed at your normal rate instead of the lower rate. Otherwise it carries to next year.') with a suggested amount. (S6, S13, S20)
- **[Medium / relevance / effort S]** 'Where the deduction goes' always shows three yes/no questions: 'Is any of the deductible interest for royalties?', 'Is any of it for a trade or business that isn't a passive activity?', 'Is any of it for an activity you aren't at risk in?'. For the usual margin-loan investor all three are No. With no royalty property or business entered, a Yes shows 'None entered yet - add it on Rental & royalty income, or enter the part there yourself.'
  - Evidence: form-interest-expense.component.ts:119-142; expanded.t2.png y=117-835
  - Recommendation: Put the three under one closed 'Less common: the loan was for royalties or a business' disclosure. Offer the royalties question only when a royalty property exists and the business one only when a business or farm exists. (S6, S7)
- **[Medium / relevance / effort S]** 'Disallowed for the alternative minimum tax from 2025' is the third box of the first section. Its own help starts 'Most people leave this blank.'
  - Evidence: form-interest-expense.component.ts:279; help amtDisallowedInvestmentInterestFrom2024
  - Recommendation: Move it into the less-common disclosure. (S6, S11)
- **[Medium / language / effort S]** Labels are IRS captions: 'Investment interest paid or accrued in 2026', 'Disallowed investment interest from 2025 (Form 4952 line 7)', 'Gross income from property held for investment', 'Qualified dividends included above', 'Net gain from selling investment property', 'Net capital gain part of that gain', 'Investment expenses'.
  - Evidence: form-interest-expense.component.ts:275-287; expanded.t1.png
  - Recommendation: Plain questions with the IRS caption in muted text after them - see label rewrites. (S14, S20)
- **[Medium / prefill / effort M]** The gate asks '...or have investment interest carried over from 2025?' and the box 'Disallowed investment interest from 2025 (Form 4952 line 7)' is empty, although help says last year's line 7 'is brought in for you when this box is blank' if the 2025 return was done here. The user cannot see whether that happened or what amount.
  - Evidence: help disallowedInvestmentInterestExpenseFrom2024Line2; no display of the imported amount in the template
  - Recommendation: Show the carried amount as a fact ('Carried over from your 2025 return: $420 - change'); when it exists, skip the gate and open the form. (S5, S9)
- **[Medium / other / effort M]** No result. After Save the user sees 'Saved' or 'Saved. Still to answer: the gross investment income'. How much is deductible this year and how much carries to 2027 appears only on the Form 4952 preview after computing.
  - Evidence: form-interest-expense.component.ts:410-411
  - Recommendation: A result line: 'Deductible this year: $x - Carried to next year: $y', marked as an estimate until the return is computed. Add 'This only lowers your tax if you itemize - you are currently taking the standard deduction' when that is so. (S13, S24)
- **[Medium / relevance / effort S]** The intro ends 'It counts only if you itemize.' but nothing on the page reacts to the user's choice on Standard or itemized deductions.
  - Evidence: data/investment-interest-help.ts investmentInterestSubtitle; no read of standard-deductions in ngOnInit (:301-321)
  - Recommendation: Read the choice and say which case applies. Keep the form usable for standard-deduction filers, because the unused interest still carries forward. (S5, S8)
- **[Medium / accessibility / effort S]** Section notes ('Investment interest on a Schedule K-1 you entered is added for you; leave it out here.') are pale grey on white and look disabled; real information sits in placeholders ('Same as carried over', 'Figured from Schedule D', 'From your statements: ...') which vanish on typing and are not read as values.
  - Evidence: expanded.t1.png y=590, 837, 671, 999
  - Recommendation: Notes at normal text contrast; move placeholder information to a line under the field. (S22, S21)
- **[Low / defect / effort S]** 'None entered yet - add it on Rental & royalty income, or enter the part there yourself.' renders in body-size dark text, larger than every label, and the screen name is plain text, not a link.
  - Evidence: expanded.t2.png y=345-410 and 583-645; styles :166-173 define no pointer-note; template :139-140
  - Recommendation: Shared note style and a real link that saves first, as on sibling forms. (S19, S8)
- **[Low / layout / effort S]** In the 'Interest' row a one-line label sits beside two two-line labels, so the first box is 17 px higher than its neighbours; same in 'Investment income'.
  - Evidence: expanded.t1.png y=619-690 and 866-940
  - Recommendation: One question per line in a single reading column (these are few fields), or bottom-align boxes in a row. (S2, S19)
- **[Medium / consistency / effort L]** On a joint return there is one Form 4952 but two input screens (family head and spouse) that are added together; a joint margin account can be entered on either or both.
  - Evidence: component comment :44-49 ('merged on a joint return')
  - Recommendation: One household screen on a joint return; separate copies only for separate returns. (S8)

## Proposed form

1. **Opening question (no card)** - shown when: No carryover is known from a 2025 return prepared here and no Schedule K-1 investment interest is on file; otherwise skipped with a line stating what is known.
   - Did you pay interest in 2026 on money you borrowed to invest - for example a margin loan from your broker? (Yes / No)
   - If No: Do you have investment interest left over from an earlier year that you could not deduct? (Yes / No) - asked only when no 2025 return is on file here
   - _If the user takes the standard deduction: one line - 'This will not lower your 2026 tax unless you itemize, but unused interest is saved for next year.'_
2. **Interest** - shown when: step 1 = Yes (either question) or known carryover
   - Interest you paid in 2026 on money borrowed to invest
   - Investment interest you could not deduct last year (shown as a fact with 'change' when carried from the 2025 return here; otherwise an input with 'your 2025 Form 4952, line 7')
   - _K-1 note only when a K-1 exists._
3. **What your investments earned** - shown when: after step 2
   - Interest and dividends from your statements: $x (read-only, 'change' opens the two boxes)
   - Any other investment income not on a statement? (amount, optional)
   - Profit from selling investments in 2026 (from Capital gain/loss when present, read-only with 'change')
   - Costs of earning that income that you can still deduct (optional, most people 0)
   - _Without statements on file the two boxes are plain inputs._
4. **Result** - shown when: interest and income known
   - _'Deductible this year: $x. Carried to next year: $y.'_
5. **Deduct more this year? (the election)** - shown when: carried-to-next-year amount is more than 0 and the user has qualified dividends or long-term gains
   - Do you want to deduct more interest this year by having some of your dividends or long-term gains taxed at your normal rate? (Yes / No)
   - How much? (suggested: the smaller of the leftover interest and the dividends/gains)
   - _Show the consequence in dollars when the return has been computed; otherwise a plain sentence. Default unanswered._
6. **Less common situations (closed disclosure)** - shown when: always available after step 2; individual items by rule
   - Was part of the loan used for royalties? - how much / which royalty property (only when a royalty property exists)
   - Was part of the loan used for a business you actively run? - how much / which business or farm (only when one exists)
   - Was part of the loan used for an activity where you cannot lose your own money? - how much
   - Carryover as figured for the alternative minimum tax (only if your 2025 return had a second Form 4952)

## Label rewrites

| Current | Proposed | Why |
|---|---|---|
| Did you pay interest on money borrowed for investments in 2026, or have investment interest carried over from 2025? | Did you pay interest in 2026 on money you borrowed to invest - for example a margin loan from your broker? | One fact; the carryover half is known from last year's return or asked separately. |
| Investment interest paid or accrued in 2026 | Interest you paid in 2026 on money borrowed to invest | Plain; 'accrued' goes to help. |
| Disallowed investment interest from 2025 (Form 4952 line 7) | Investment interest you could not deduct last year (your 2025 Form 4952, line 7) | Says what it is, then where to find it. |
| Disallowed for the alternative minimum tax from 2025 | Same carryover, as figured for the alternative minimum tax (leave blank unless your 2025 return had a second Form 4952) | Tells most people to skip it. |
| Gross income from property held for investment | Interest, dividends and other income from your investments (before expenses) | Plain words for line 4a. |
| Qualified dividends included above | Of that, dividends taxed at the lower rate (Form 1099-DIV box 1b) | Tells where the number is. |
| Net gain from selling investment property | Profit from selling investments in 2026 (after losses) | Plain. |
| Net capital gain part of that gain | Of that profit, the long-term part (we work this out if you leave it blank) | States the default that today hides in a placeholder. |
| Investment expenses | Costs of earning that income that you can still deduct (most people: 0) | Most such costs are no longer deductible; avoids wrong entries. Check wording against the instructions. |
| Do you want to include qualified dividends or net capital gain in investment income? | Do you want to deduct more interest this year by having some of your dividends or long-term gains taxed at your normal rate? | States the trade. |
| Amount to include | How much of your dividends and gains to tax at the normal rate | Says what the number does. |
| Is any of it for a trade or business that isn't a passive activity? | Was part of the loan used for a business you actively run? | Plain; the legal phrase goes to help. |
| Is any of it for an activity you aren't at risk in? | Was part of the loan used for an activity where you cannot lose your own money (see help)? | 'At risk' needs a hint. |
| Where the deduction goes | Loan used for royalties or a business (less common) | Describes the situation, not the routing. |

## Notes and help

| Current | Action | Proposed |
|---|---|---|
| Interest on money borrowed to buy or hold investments (a margin loan, for example) can be deducted only up to the net income the investments produce; the rest carries forward to later years. If you paid investment interest in 2026, or have some carried over from an earlier year, this screen figures the deduction. It counts only if you itemize. | shorten | Interest on money you borrowed to invest can be deducted, up to what your investments earned. Anything left over is saved for next year. |
| Investment interest on a Schedule K-1 you entered is added for you; leave it out here. | keep | Do not include interest shown on a Schedule K-1 - we add that for you. (Show only when a K-1 is on file.) |
| Investment income and expenses on a Schedule K-1 you entered are added for you. | merge | Merge with the note above; show only when a K-1 is on file. |
| Your statements show $x of taxable interest (Forms 1099-INT boxes 1 and 3) and $y of ordinary dividends, $z of them qualified (Forms 1099-DIV boxes 1a and 1b). If you leave the first two boxes blank, these amounts are used, with the changes from the Dividend income screen (dividends with no statement added; another person's... | shorten | From your statements: interest $x, dividends $y ($z at the lower rate). We use these unless you change them. Change them only if some of this income was earned by a business. |
| The deduction goes on Schedule A (Itemized Deductions) line 9, except the parts below. | move to help |  |
| None entered yet - add it on Rental & royalty income, or enter the part there yourself. | shorten | No royalty property entered yet - add it on Rental and royalty income (link). |
| Help 'Investment interest' (about 170 words incl. Temporary Regulations section 1.163-8T) | shorten | Answer Yes if you paid interest on a loan used to buy or keep investments - most often a broker's margin loan (the interest is on your year-end brokerage statement). Home mortgage, car and credit-card interest do not count. Example: $900 margin interest, $1,500 dividends - all $900 is deductible if you itemize. |

## Hide when not relevant

| What | Hide when | The app already knows from |
|---|---|---|
| Opening question | a carryover came in from the 2025 return prepared here, or a Schedule K-1 shows investment interest | prior-year carryforward bridge (help says line 7 'is brought in'); Schedule K-1 statements (1065 box 13 code H, 1120-S box 12 code H) |
| The two K-1 notes | no Schedule K-1 on file | Statements: schedule K-1 entries |
| Royalties question | no royalty property entered | Rental & royalty income (loadActivityNames rental list, already read) |
| Business question | no business or farm entered | Business income / Farm income (loadActivityNames, already read) |
| The election section | interest does not exceed net investment income, or there are no qualified dividends or long-term gains | this form's amounts plus Forms 1099-DIV and Capital gain/loss; exact only after compute |
| AMT carryover box | by default (inside less common) | n/a - only users who filed a second Form 4952 know they need it |
| Spouse copy | joint return (use one household screen) | Filing status |

## Ask once

| Question | Also asked on | Should live on |
|---|---|---|
| Interest and ordinary dividends, qualified dividends | Forms 1099-INT / 1099-DIV statements; Interest income; Dividend income | The statements and the Interest / Dividend income screens; shown read-only here |
| Net gain from selling investment property / net capital gain | Capital gain/loss (Schedule D) | Capital gain/loss; read-only here with 'change' for the rare case that some gain is not investment property |
| Carryover from 2025 | Prior-year carryovers screen in Get started (verify whether Form 4952 line 7 is listed there) | One place - the prior-year screen or the bridge - displayed here |
| Whether the user itemizes | Standard or itemized deductions | Standard or itemized deductions |

## Fill in for the user

| Field | From | How shown |
|---|---|---|
| Gross investment income and qualified dividends | Forms 1099-INT boxes 1 and 3, 1099-DIV boxes 1a and 1b (already used at compute when blank) | Read-only lines naming the source, with 'change' |
| Net gain / net capital gain | Capital gain/loss and Schedule D (already 'Figured from Schedule D' for one box) | Read-only line |
| Carryover from 2025 | 2025 return's Form 4952 line 7 when prepared here | 'Carried over from your 2025 return: $x - change' |
| Investment interest paid | Not on a standard IRS statement (margin interest is on the broker's year-end summary); no prefill possible | Help says where to find it |

## Input speed

- Typical user: An investor with a broker margin loan, Forms 1099-DIV and 1099-INT on file, no carryover, itemizing
- Today: Estimate: 1 gate click, 1 amount typed, then up to 5 income boxes the user may feel obliged to fill (0-5 typed), 4 yes/no clicks (election + three splits) - about 5 clicks, 1-6 typed fields, 2.7 screens
- After: Estimate: 1 gate click, 1 amount typed, read the result - 1 click, 1 typed field, under 1 screen
- Biggest saving: Showing statement-derived income as facts and folding the three split questions and the AMT box into a closed 'less common' block.

## Quick wins

- Rewrite the labels in plain words; drop '(Form 4952 line 7)' to muted text.
- Move the AMT box and the three split questions into a closed 'less common' block.
- Hide the K-1 notes when there is no K-1; give section notes normal contrast.
- Style the 'None entered yet' note and make the screen name a link.
- Replace placeholder information with a line under the field.

## Bigger changes

- Statement-derived income shown as read-only facts with 'change'.
- A result line (deductible now / carried forward), and the election offered only when it can help, with numbers.
- Carryover shown from the prior-year return; gate skipped when the app already knows.
- One household screen on a joint return.

## Questions for the owner

- The election (tax some dividends at the normal rate to deduct more interest now): should the app suggest an amount, or only explain? Example: $800 interest left over; electing $800 gives an $800 deduction now but taxes $800 of dividends at 22% instead of 15%.
- May the gain and dividend boxes become read-only lines fed by the statements and Capital gain/loss, editable only through 'change'?

## Possible defects

- pointer-note is unstyled in this component: 'None entered yet...' renders larger than labels (seen, expanded.t2.png).
- The 'None entered yet' note names screens in plain text with no link, and says 'or enter the part there yourself' - unclear what the user should do (seen).
- Internal key names still carry 2024 ('disallowedInvestmentInterestExpenseFrom2024Line2', 'amtDisallowedInvestmentInterestFrom2024') while labels say 2025 - names only.
- The gate card's Clear clears only the gate answer (clear(sc0, [gate])) while the other answers stay in memory until Save normalises them - from code, behaviour not verified.

## Suggestions for the standard

- Placeholders never carry information the user needs; defaults are stated in a line under the field.
- A rule for elections: only offered when they can change the result, always with the consequence stated.
- A statement-derived total must name its source and be read-only until 'change' (S9) - add the wording pattern 'From your statements: $x - change'.

## Tax wording to verify

- Line 4a is gross income from property held for investment and includes qualified dividends before line 4b removes them; a plain label must not suggest entering dividends net of qualified ones.
- Line 4d / 4e: 'net gain' and 'net capital gain' from investment property are not always the Schedule D totals (business or personal-use property gains are excluded); keep a 'change' path.
- 'Investment expenses' (line 5): most miscellaneous investment expenses are not deductible in 2026; my 'most people: 0' hint must be checked against the 2026 Form 4952 instructions before use.
- The election on line 4g is the taxpayer's choice and must be made by the due date; the app may suggest but not decide. An amount on line 4g also changes which tax worksheet is used.
- A standard-deduction filer may still want Form 4952 to establish the carryforward; do not hide the form for them.
- 'An activity where you cannot lose your own money' is a loose paraphrase of the at-risk rules; keep the IRS term in help.

## Not checked

- The statement paragraph with real amounts (the capture account had no Forms 1099-INT / 1099-DIV): from code, not seen.
- Whether the Prior-year carryovers screen also asks for Form 4952 line 7 (grep found no mention; not verified further).
- Help popups not opened; help text read in part.
- yamls/4952-investment-interest-expense-deduction.yaml not compared.
- Word count is an estimate from 1,841 measured characters.

