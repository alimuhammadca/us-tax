# Interest income

- Tab: taxpayer | Section: Incomes | Form id: `interest-income-taxpayer`
- Component: `us-tax-ui/src/app/forms/form-interest-income-taxpayer.component.ts:158 (template 158-1062, hand-built; 289 lines of local styles; help data/interest-income-help.ts)`
- Spouse copy: `interest-income-spouse` - A separate component (form-interest-income-spouse.component.ts, template 91-792): 8 sections against 9 - no 'Savings bond interest used for education' (Form 8815) section and no summary bar at the top in the capture; about 43 questions against 56. Screenshots screens/spouse/interest-income-spouse.default.png and .expanded.png looked at: same look; with 'business interest' = Yes the spouse page shows nothing but the routing warning (the family head's still shows Foreign accounts).
- Purpose: Interest you earned from bank accounts, bonds and loans - mostly read from the Forms 1099-INT you already entered - plus the yearly question about foreign bank accounts.
- Who needs it: Almost everyone with a savings account or bonds. Very common; nearly all of them only have Forms 1099-INT and need to type nothing.
- Proposed name: **Interest** - Interest from banks, bonds and loans - mostly read from your Forms 1099-INT.
- Placement: stay in Incomes as 'Interest'; move the foreign-accounts question to a household-level screen; merge the two spouse components into one.

## Scores (1 poor - 5 good)

| Area | Score | Why |
|---|---|---|
| layout | 2 | First window is mostly explanation; Yes/No rows are glued to the next question; native 13 px radios; a full-width blue summary bar and an amber warning box unique to this form. (Seen only for the gate, business-path and foreign-accounts states.) |
| language | 3 | Plain openings ('Interest from banks, bonds, savings bonds ...'); deep inside, 'acquisition premium on an original issue discount bond', 'bond market discount', and a 90-word warning citing 'IRC section 171'. |
| sections | 2 | Nine sections, three of them rare (seller-financed, savings bonds for education, adjustments) at the same level as the common ones; statement bookkeeping has two sections. |
| flow | 2 | A rare routing question precedes the gate and can hide the form; a family-loan block precedes 'bank interest with no form'. |
| speed | 2 | A user with two Forms 1099-INT types nothing but must answer about 6-8 Yes/No (routing, gate, 'entered every statement', one 'look correct?' per box, adjustments, savings bonds) - estimate from code. |
| relevance | 2 | Gate auto-answers from statements and MFS hides Form 8815 (good); but rare sections are open to all and the foreign-account question lives on an income form. |
| consistency | 1 | Hand-built: native radios, own note and summary styles, tick boxes for a Yes/No fact, different spouse component; the list-driven siblings look different. |

## Today

The page opens with a three-line explanation in larger type than the questions, then a rare routing question first ('Are you reporting interest earned in a business or self-employment activity?') and only then the real gate ('Did you have any interest income in 2026? *'), both with small native radio buttons that sit 20 px apart from each other. Answering Yes to the first question hides everything else except Foreign accounts. In the normal path (from code, not seen - the capture took the business path) Yes opens eight more sections: Interest statements, Amounts from your statements (with 'Does this amount look correct?' under every box total), Interest not on a statement (about 14 fields), Interest adjustments (own Yes/No, 12 fields), Seller-financed mortgage interest, Savings bond interest used for education (own Yes/No, about 14 fields), Foreign accounts and trusts. A summary bar shows estimated taxable and tax-exempt interest and 'PROGRESS 1 of 1 sections'.

| Section | Opens when | Questions | Remark |
|---|---|---|---|
| Interest income | always | 2 | Routing question before the gate; intro text 16 px, questions 12.8 px. |
| Interest statements | gate = Yes | 1 | Counts per form type, three 'Add a Form' links, 'Have you entered every interest statement you received? *' (from code). |
| Amounts from your statements | statements on file | 8 | One 'Does this amount look correct?' Yes/No per box total (from code). |
| Interest not on a statement | gate = Yes | 14 | Starts with a loan-to-a-person block (5 fields), then two near-identical 'no Form 1099' amounts, then bond-premium and OID special cases (from code). |
| Interest adjustments | 'Do any of these less common adjustments apply to you?' | 13 | Good gate; inside, 12 bond-premium and accrued-interest amounts (from code). |
| Seller-financed mortgage interest | gate = Yes; rows after a button | 4 | Buyer name, SSN, address, interest - all starred (from code). |
| Savings bond interest used for education | own Yes/No; hidden when married filing separately | 14 | Form 8815 in three sub-headed steps (from code). |
| Foreign accounts and trusts | interest question answered (Yes or No) | 4 | Seen: two tick boxes, a nested Yes/No and a country box in a grey inset. |

Counts: sections 9, questions default 2, questions all open 56, help icons 55, notes 28, words all open 1528, height default px 856, height expanded px 1350, first question y px 430

## Findings

- **[Medium / layout / effort M]** The white page card is 1,057 px wide and the form inside it 993 px, with no maximum width; a Yes/No question's help icon sits at the far right edge, up to 940 px away from the question it explains.
  - Evidence: data/metrics (card.w 1057, formView.w 993, maxWidth none); tiles/forms/incomes_1/interest-income-taxpayer.default.t1.png, expanded.t1.png
  - Recommendation: Put the content in one reading column of about 800 px and place the help icon directly after the label text. (S2, S14)
- **[Medium / consistency / effort M]** Text and amount boxes are pale grey fills with no border ( - here native browser radios about 13 px, smaller and a different colour from the green radios on the eight sibling forms wide whatever goes in them), while dropdowns and the date button have a 1 px border and white fill - two kits on one screen. Yes/No is a pair of small radio buttons.
  - Evidence: data/metrics (control borderWidth 0px); tiles/forms/incomes_1/interest-income-taxpayer.default.t1.png, expanded.t1.png
  - Recommendation: Use one box style (1 px border, white, 40 px) for text, amount, select and date; size money boxes to about 160 px; make Yes/No the two-button choice. (S15, S16, S17)
- **[Medium / layout / effort M]** Reset and Save sit at the very end of the page (not sticky); on the long state the user must scroll to the bottom to save, and nothing shows where they are. 'Reset' (wipes the whole screen) is the same size as Save and sits where 'Back' would be expected.
  - Evidence: tiles/forms/incomes_1/interest-income-taxpayer.default.t1.png, expanded.t1.png; form-actions bar
  - Recommendation: Sticky footer with Back / Save / Save and continue; move 'Reset this screen' into a quiet overflow action with its confirmation. (S4, S24)
- **[High / defect / effort S]** 'Are you reporting interest earned in a business or self-employment activity?' = Yes hides the main question and every interest section (statements, not-on-a-statement, adjustments, seller-financed, savings bonds). A person with one business account and three personal accounts cannot enter the personal interest. In that state the bar still shows 'ESTIMATED TAXABLE INTEREST $0.00' and 'PROGRESS 1 of 1 sections'.
  - Evidence: tiles/forms/incomes_1/interest-income-taxpayer.expanded.t1.png; us-tax-ui/src/app/forms/form-interest-income-taxpayer.component.ts:199-242 (sections wrapped in hasBusinessRelatedInterest !== true)
  - Recommendation: Remove the question. Business interest is entered on Business income; a one-line note under 'not on a statement' can say so. (S5, S8, S11)
- **[Medium / flow / effort S]** The first answerable control is the rare routing question at y 430; the real gate is second, and a 3-line explanation in 16 px type precedes both.
  - Evidence: tiles/forms/incomes_1/interest-income-taxpayer.default.t1.png (y 385-550)
  - Recommendation: Open with what is on file, or the gate; explanation to help. (S3, S5, S21)
- **[High / relevance / effort S]** Statement bookkeeping: 'Have you entered every interest statement you received? *' and, under every box total, 'Does this amount look correct?' Yes/No - a No only says 'Open the statement above and correct box N there.'
  - Evidence: us-tax-ui/src/app/forms/form-interest-income-taxpayer.component.ts:264, 309-316 (from code, not seen)
  - Recommendation: Drop both; show the statement list with amounts and an 'Add a statement' button. (S5, S8, S26)
- **[High / flow / effort M]** 'Interest not on a statement' begins with 'Interest-free or low-interest loan you made to a person (amount owed)' and four follow-ups, before 'Taxable interest with no Form 1099 at all'; it also has 'Other taxable interest not on a statement' - two boxes for one idea - and then bond-premium, Treasury inflation and OID box 2 special cases.
  - Evidence: us-tax-ui/src/app/forms/form-interest-income-taxpayer.component.ts:337-486 (from code, not seen)
  - Recommendation: One repeatable row first ('Who paid it' + amount + taxable / tax-exempt); the family-loan and bond special cases under less common. (S11, S6, S12)
- **[Medium / sections / effort M]** Rare topics are full sections for everyone: 'Seller-financed mortgage interest' (always open with an empty state 'No seller-financed mortgages yet:'), 'Savings bond interest used for education' (Form 8815), 'Interest adjustments'.
  - Evidence: us-tax-ui/src/app/forms/form-interest-income-taxpayer.component.ts:492, 716, 808 (from code, not seen)
  - Recommendation: One closed 'Other / less common situations' list with these three as one-line Yes/No entries. (S6, S7)
- **[Medium / relevance / effort M]** 'Foreign accounts and trusts' (Schedule B Part III) is on the Interest screen of each spouse, appears as soon as the interest gate is answered, and uses tick boxes ('Check all that apply') where the form needs a Yes or a No.
  - Evidence: tiles/forms/incomes_1/interest-income-taxpayer.expanded.t1.png (y 822-1240)
  - Recommendation: Ask once per household on its own short screen (or with Foreign assets); two explicit Yes/No questions; show the answer read-only here. (S8, S17)
- **[Medium / layout / effort S]** Yes/No rows touch the next question: radios at y 500, next label at y 521; in the nested foreign-account block a grey inset with a left rule holds a Yes/No, a blue information box and a text box.
  - Evidence: tiles/forms/incomes_1/interest-income-taxpayer.default.t1.png (y 500-521); expanded.t1.png (y 970-1195)
  - Recommendation: Standard 20-24 px question gap; no nested panel - plain follow-ups. (S19, S10)
- **[Medium / consistency / effort S]** Only this form has a top summary bar (estimated taxable / tax-exempt interest, progress). The idea is good, but 'PROGRESS 1 of 1 sections' is shown while two sections are on screen, and it reads 'Final amounts are figured when you click "Compute return".'
  - Evidence: tiles/forms/incomes_1/interest-income-taxpayer.expanded.t1.png (y 321-415)
  - Recommendation: Keep the totals as the standard running-result line (bottom of the statements list); drop the progress count or make it true. (S13, S20)
- **[Medium / language / effort S]** Warning of about 90 words: 'Worth a second look: the bond premium is more than the interest. The premium of $X is more than the $Y of interest those taxable bonds paid. That is allowed: taxable interest on Form 1040 line 2b drops to $0 and the other $Z is an itemized deduction on Schedule A (Itemized Deductions) line 17f (IRC section 171). But it is more often a typing error ...'; and compute threats in field notes: '... the return won't compute until then.'
  - Evidence: us-tax-ui/src/app/forms/form-interest-income-taxpayer.component.ts:638-648, 473 (from code, not seen)
  - Recommendation: Two lines: 'Your bond premium ($X) is more than the interest ($Y). Please check box 11 of the Form 1099-INT.' Detail in help. (S21, S23)
- **[Low / prefill / effort S]** Good: 'Answered Yes because interest statements with your SSN are entered.', box totals with per-statement rows and links, the note 'Leave blank to use the qualified expenses ... as entered on the Education credits screen' (from code).
  - Evidence: us-tax-ui/src/app/forms/form-interest-income-taxpayer.component.ts:233-234, 295-305, 905
  - Recommendation: Keep; show as facts rather than as a pre-ticked radio. (S5, S9)
- **[Medium / consistency / effort L]** Family head and spouse are two hand-built components of 2,096 and about 1,700 lines with 289 lines of local styles each; the spouse lacks the Form 8815 section.
  - Evidence: us-tax-ui/src/app/forms/form-interest-income-taxpayer.component.ts; form-interest-income-spouse.component.ts
  - Recommendation: Rebuild as one list-driven component like the sibling forms. (S1)
- **[Low / accessibility / effort S]** Radio groups use native inputs with visible labels (good for keyboards) but the group question is not tied to them; error text 'Please answer this question.' appears only after touch or submit.
  - Evidence: us-tax-ui/src/app/forms/form-interest-income-taxpayer.component.ts:236-237
  - Recommendation: Fieldset / legend; keep the inline error. (S23, S25)

## Proposed form

1. **What we already have** - shown when: Always
   - Statement list, read-only: 'First Bank - Form 1099-INT - $212.40', ...; totals 'Taxable interest $412.40 / Tax-exempt $0.00'
   - Missing a form? Add a statement
   - _No gate when statements exist. With none: 'Did you earn any interest in 2026 - from a bank, credit union, bonds or a loan you made?'_
2. **Interest with no form** - shown when: After step 1
   - Did you earn any other interest in 2026 that is not on a form? - Yes: rows of 'Who paid it', 'Amount', 'Taxable / tax-exempt'
   - _Note: 'Interest on a business account goes on Business income.'_
3. **Other / less common situations** - shown when: Closed list of one-line Yes/No; each opens its own fields
   - You bought a bond part-way through an interest period, or for more than its face value (bond premium and accrued interest)
   - Interest in your name belongs to someone else
   - You sold property and the buyer pays you on a mortgage you hold (buyer's name, SSN, address, interest)
   - You cashed U.S. savings bonds for college costs (the three Form 8815 steps) - never when married filing separately
   - You lent someone money at little or no interest
   - Savings bond interest you already reported in earlier years; interest on a frozen deposit
   - Special bond cases (original issue discount, Treasury inflation-protected securities, market discount choice)
   - _Statement-triggered items open themselves (for example a Form 1099-OID on file opens the OID questions)._
4. **Foreign accounts** - shown when: Read-only here; owned by a household-level question
   - 'Foreign accounts: No - from Foreign accounts (change)'
   - _On the owning screen: account outside the U.S.? worth over $10,000 in total? which countries? foreign trust?_

## Label rewrites

| Current | Proposed | Why |
|---|---|---|
| Are you reporting interest earned in a business or self-employment activity? | (remove; note: 'Interest on a business account goes on Business income') | Rare, and a Yes hides the form. |
| Did you have any interest income in 2026? * | Did you earn any interest in 2026 - from a bank, credit union, bonds or a loan you made? | Examples in the question. |
| Have you entered every interest statement you received? * | (remove - show 'On file: 2 Forms 1099-INT' and 'Add a statement') | Bookkeeping. |
| Does this amount look correct? | (remove - each statement row links to the statement) | A No has no effect but an instruction. |
| Taxable interest with no Form 1099 at all | Interest with no form (for example under $10 from a bank) | Merge with 'Other taxable interest not on a statement'. |
| Interest-free or low-interest loan you made to a person (amount owed) | Did you lend someone more than $10,000 at little or no interest? - amount still owed | Yes/No first; threshold to confirm. |
| Accrued interest you paid the seller when buying a bond between interest dates | Interest you paid the seller when you bought a bond part-way through an interest period | Plain. |
| Interest in your name that belongs to someone else | Interest reported in your name that really belongs to someone else (for example a joint account with a non-spouse) | Example. |
| Have you chosen to report bond market discount as interest each year, instead of when the bond is sold? | Do you report the discount on bonds you bought cheaply a little each year, rather than when you sell? (Most people: No) | Plain. |
| Are you leaving out savings bond interest used for education? | Did you cash U.S. savings bonds in 2026 and use the money for college costs? | Asks the fact. |
| At some time in 2026, you had a financial interest in, or signature authority over, a financial account in a foreign country | At any time in 2026, did you have a bank or investment account outside the United States, or the power to sign for one? Yes / No | Explicit Yes/No. |
| Are you required to file FinCEN Form 114 (Report of Foreign Bank and Financial Accounts, the FBAR) for 2026? | Were those foreign accounts worth more than $10,000 in total at any time in 2026? (Then a separate report, the FBAR, is required.) | Asks the fact behind the duty; see cautions. |

## Notes and help

| Current | Action | Proposed |
|---|---|---|
| Interest from banks, bonds, savings bonds and similar investments is usually reported on Form 1099-INT (Interest Income) or Form 1099-OID (Original Issue Discount). Exempt-interest dividends from a mutual fund are in box 12 of Form 1099-DIV (Dividends and Distributions). | move to help | (top of page instead: 'From your statements: $412 taxable interest, $0 tax-exempt (2 Forms 1099-INT)') |
| Enter every Form 1099-INT, Form 1099-OID and Form 1099-DIV you received under Statements. Their box amounts are read from there, so there is no need to type them again here. | shorten | We read the amounts from the forms you entered. Missing one? Add a statement. |
| These totals are added from your statements. Check each one; if an amount is wrong, open the statement and correct the box there. | shorten | From your statements. To change an amount, open the statement. |
| Only for interest that isn't on any statement entered under Statements: for example interest on a loan you made to a person, under $10 from a bank (too little for a Form 1099-INT), or from a foreign account with no U.S. statement. | shorten | Interest with no form - for example under $10 from a bank, a loan you made, or a foreign account. |
| Worth a second look: the bond premium is more than the interest. The premium of ... (IRC section 171) ... | shorten | Your bond premium is more than the interest those bonds paid. Please check box 11 of the Form 1099-INT. |
| The FBAR is filed separately. File it electronically with FinCEN (the BSA E-Filing System), not with the tax return. It is due April 15, with an automatic extension to October 15. | keep | The FBAR is a separate report. File it online with FinCEN, not with this return. Due April 15 (automatic extension to October 15). |

## Hide when not relevant

| What | Hide when | The app already knows from |
|---|---|---|
| Business-interest routing question | Always | Business income owns it |
| Interest gate | A Form 1099-INT / 1099-OID / 1099-DIV box 12 is on file (already auto-answered) | Statements |
| 'Entered every statement?' and 'look correct?' questions | Always | Statements on file |
| OID box 2, Treasury inflation and private-activity premium fields | No Form 1099-OID / no such amounts on file (already conditional) | Statements |
| Savings bonds for education | Married filing separately (already applied); also when no savings bond interest (Form 1099-INT box 3) exists | Filing status; Statements |
| Seller-financed, adjustments, family loan | Until opened under less common | none |
| Foreign accounts block on the spouse copy | Household answer already given | Household-level foreign accounts answer |

## Ask once

| Question | Also asked on | Should live on |
|---|---|---|
| Foreign account / FBAR / foreign trust (Schedule B Part III) | Interest income of the spouse; Dividend income and Foreign assets (Form 8938) - not checked in this batch | One household-level screen |
| Interest earned in a business | Business income ('Other income') | Business income |
| Qualified education expenses and tax-free benefits (Form 8815) | Education credits (the note already reuses them when left blank) | Education credits |
| Bond premium already netted by the payer | Form 1099-INT boxes 11-13 on the statement | Statement |

## Fill in for the user

| Field | From | How shown |
|---|---|---|
| Gate | Statements with this person's SSN (already done) | A sentence, or no gate at all |
| Box totals | Forms 1099-INT / 1099-OID / 1099-DIV (already done) | Read-only list with links |
| Bond premium carried forward | Last year's return when done here | Filled, marked 'from your 2025 return' |
| Form 8815 expenses | Education credits screen / Form 1098-T (already done when blank) | Shown as numbers, not as a hint |
| Seller-financed buyers | Last year's entries | Offered by name |

## Input speed

- Typical user: Someone with two bank Forms 1099-INT already entered and nothing else (estimate).
- Today: 0 typed fields, about 6-8 clicks (routing No, 'entered every statement' Yes, 1-2 'look correct' Yes, adjustments No, savings bonds No), about 4 screens of sections to pass - estimate from code, not seen.
- After: 0 typed fields, 1 click ('anything else?' No), 1 screen (estimate).
- Biggest saving: Removing five confirmation and routing questions that the statements already answer.

## Quick wins

- Delete the business-interest question (or at least stop it hiding the form).
- Delete 'entered every statement?' and the per-box 'look correct?' questions.
- Move the intro paragraph to help.
- Fix the Yes/No spacing and use the shared radio style.
- Make 'PROGRESS' true or remove it; replace 'figured' wording.
- Cut the bond-premium warning to two lines.

## Bigger changes

- Rebuild on the shared list-driven pattern; one component for both spouses.
- Summary-first page with a single 'interest with no form' row list.
- Less-common list for seller-financed, savings bonds, adjustments, family loans.
- Household-level foreign accounts question.

## Questions for the owner

- May the 'entered every interest statement' confirmation be dropped (is it a compute blocker)?
- Where should the foreign-accounts (Schedule B Part III) question live - one household screen?
- Is a top summary bar (estimated totals) wanted on every income form, or only a running-result line?

## Possible defects

- Business-interest = Yes hides the gate and all interest sections while the summary bar still shows '$0.00' and 'PROGRESS 1 of 1 sections' (expanded.t1.png).
- Two near-duplicate inputs: 'Taxable interest with no Form 1099 at all' and 'Other taxable interest not on a statement' (lines 393, 411).
- Spouse copy has no Form 8815 section - intended (one per return) or drift? Not verified.
- Template comment text 'SELLER_FINANCED_LOAN_MISSING_REQUIRED_FIELDS_TAXPAYER blocks at compute ...' was picked up near lines 714-715 - inside an HTML comment, so not shown to users (checked in source only).

## Suggestions for the standard

- Rule for statement-fed income forms (interest, dividends, pensions, Social Security): summary of statements first, 'anything not on a form?' second, less common last; no confirmation questions.
- Rule: household-level compliance questions (foreign accounts, digital assets) are asked once, outside per-person income forms.
- Rule: a routing question may never hide inputs the user might still need.

## Tax wording to verify

- Schedule B lines 7a, 7b and 8 need explicit Yes/No answers; if the question moves, both spouses' facts must still feed one Schedule B.
- 'Worth more than $10,000 in total' restates the FBAR threshold (aggregate maximum value over $10,000 at any time); the legal question on Schedule B is whether FinCEN Form 114 is required - keep that wording in help.
- The loan threshold ($10,000 / $100,000 rules for below-market gift loans) must follow section 7872 as implemented; the plain question is a sketch.
- Dropping the 'entered every statement' confirmation changes a completeness control; decide what replaces it.
- The savings-bond question must still lead to all Form 8815 conditions (bonds issued after 1989, owner 24 or older, income limit).

## Not checked

- All normal-path sections (Interest statements, Amounts from your statements, Interest not on a statement, Interest adjustments, Seller-financed, Savings bonds for education) - from code, not seen: the 'expanded' capture answered Yes to the business-interest question, which hides them.
- Height and control counts of the true all-open state (captured 1,350 px is the business path); 56 questions / 55 help icons / 28 notes / 1,528 words are template counts from data/incomes_screens.csv.
- yamls/2ab-interest-income-taxpayer.yaml not compared; help texts not read.
- TypeScript logic after line 1062 read only by search.

