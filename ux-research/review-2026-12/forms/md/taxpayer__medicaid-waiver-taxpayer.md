# Medicaid waiver payments

- Tab: taxpayer | Section: Incomes | Form id: `medicaid-waiver-taxpayer`
- Component: `C:/us-tax/us-tax-ui/src/app/forms/form-medicaid-waiver-taxpayer.component.ts:105`
- Spouse copy: `medicaid-waiver-spouse` - Separate hand-copied file (form-medicaid-waiver-spouse.component.ts) with 'your spouse' typed into every sentence instead of the who.* words the family-head file uses; every control also carries [disabled]="!canEdit" and the whole form gets a 'disabled' class, a state the family-head copy does not have. Rendered default and expanded states look the same as the family-head copy (977 px expanded). The dependent tab reuses the family-head file with the child's name (medicaid-waiver-dependent). Two files to keep in step: any rewrite must be done twice or the spouse file should be retired in favour of the shared one.
- Purpose: Tell us about money a state Medicaid program paid you for looking after a disabled or elderly person at home, so we can leave out the part that is not taxed.
- Who needs it: Only paid home caregivers under a state Medicaid waiver (often a parent or relative caring for a family member). Rare - a few returns in a hundred at most; most filers should never see it.
- Proposed name: **Paid to care for someone at home (Medicaid)** - For caregivers paid by a state Medicaid program. Payments for someone who lives with you are not taxed.
- Placement: stay in Incomes but hide unless triggered (scenario tick or a W-2 with box 12 code II); retire the separate spouse file in favour of the shared component.

## Scores (1 poor - 5 good)

| Area | Score | Why |
|---|---|---|
| layout | 2 | First question is at y = 423 only because two intros (3 lines + 2 lines) and a section header sit above it; content runs the full 1,057 px card (943 px question rows); 13 px browser radios with 'Yes' and 'No' about 4 px apart (seen in medicaid-waiver-taxpayer.expanded.png). |
| language | 2 | 'Screening', 'Self-employment check', 'Earned-income election', 'Source type', 'Qualified amount under Notice 2014-7', 'sole proprietor', 'the return will not compute'. Good plain sentences exist but are buried in 14 long notes. |
| sections | 2 | Seven boxes, four named after program logic; payer cards are sections nested inside a section; the same fact (lived in your home) lives in two sections. |
| flow | 3 | The gate comes first and the choice about credits comes last, which is right; but the rare home-care business question is second and the limit is explained before the question that decides whether it matters. |
| speed | 2 | A typical caregiver with one W-2 showing box 12 code II must click 'Bring into form', then move the amount from 'Taxable' to 'Qualified', fill 'Qualified amount included in W-2 box 1' (0), pick a source type and answer the home question twice. The W-2 already holds the payer, EIN and the code II amount. |
| relevance | 3 | One gate hides everything, which is good. After Yes nothing is hidden: the cap, the spouse totals and the credit choice show to all. |
| consistency | 2 | Hand-built screen: own radios, own yellow/blue hint boxes, own picker, own running-total bar, PrimeNG outlined Add buttons, 'Clear' on single-question sections; differs from the list-driven screens in almost every control. |

## Today

The page opens with a title, a green pill 'Forms W-2 (Wage and Tax Statement) on file: 1', a three-line intro, then a boxed section called 'Screening' with a second intro and one Yes/No. Yes opens 'Self-employment check' (another three-line intro naming three forms and Schedule C). Answering Yes there shows a yellow box sending the user to Business income; answering No opens (from code, not seen - the capture answered Yes) an 'Available statements' picker, a payer list with 10 fields per row, 'About the program', 'Federal per-person cap' and 'Earned-income election'. The full form is about 1,540 words (earlier count, from code) for what is usually one payer and one amount.

| Section | Opens when | Questions | Remark |
|---|---|---|---|
| Screening | always | 1 | Title describes our logic, not the user's situation; holds one Yes/No in a box with a Clear button (S10). |
| Self-employment check | Did you receive Medicaid waiver payments in 2026? = Yes | 1 | A rare exception asked of everyone, before any amount. Yes ends the form with a yellow paragraph of Schedule C instructions. |
| Available statements (N) | home-care business not Yes, and a Form W-2 / 1099-MISC / 1099-NEC is on file | 0 | From code, not seen. Lists every W-2 and 1099 with 'Bring into form'; nothing tells which one is the Medicaid one, although box 12 code II on the W-2 would. |
| Medicaid waiver payments | home-care business not Yes | 10 | From code, not seen. One nested card per payer + person cared for, 10 fields each (person, lived in home, payer name, EIN, source type, qualified, box 12 code II, qualified in box 1, taxable not in box 1, note to self). Card inside a card. |
| About the program | home-care business not Yes | 2 | Asks again whether the person lived in the home (already asked per row). |
| Federal per-person cap | home-care business not Yes | 5 | Explains the 10 / 5 limit before asking 'Did you care for more than one person?'; up to 4 number boxes. |
| Earned-income election | home-care business not Yes | 1 | Optional choice shown to everyone, even people who cannot get the earned income credit or the additional child tax credit. |

Counts: sections 7, questions default 1, questions all open 20, help icons 16, notes 14, words all open 1540, height default px 856, height expanded px 977, first question y px 423

## Findings

- **[Medium / language / effort S]** Section titles 'Screening', 'Self-employment check', 'About the program', 'Federal per-person cap', 'Earned-income election' name our routing steps. A caregiver does not know they are being screened or what an election is.
  - Evidence: medicaid-waiver-taxpayer.expanded.png (y 305, 535); form-medicaid-waiver-taxpayer.component.ts:131, 164, 478, 530, 628
  - Recommendation: Drop the box around the gate; rename the rest: 'How you were paid', 'Who you cared for and what you were paid', 'More than one person', 'Counting these payments for credits'. (S10, S14, S20)
- **[Low / layout / effort S]** Two stacked intros before the first question: the page intro (307 characters) and the section intro (168 characters) say the same thing ('payments from a state Medicaid program for in-home care of someone with a disability').
  - Evidence: data/metrics/medicaid-waiver-taxpayer.default.json notes[0], notes[1]; screenshot y 262-430
  - Recommendation: Keep one sentence under the title; move the 'not taxable / can count for credits' promise to the place where it is acted on. (S1, S3, S21)
- **[Medium / flow / effort M]** Second question for everyone is 'Do you run a home-care business as a sole proprietor that receives these payments?' with a three-line note naming Form W-2, Form 1099-MISC, Form 1099-NEC and Schedule C. Almost every caregiver is an employee or is paid by the program.
  - Evidence: screenshot y 600-745; component lines 162-207
  - Recommendation: Ask 'How were you paid?' with three plain choices (an agency or the state paid me as a worker / I got a Form 1099 / I run my own home-care business). Only the third leads to Business income. If Business income already has a business, show the choice; otherwise put it under 'Less common'. (S6, S11, S20)
- **[Medium / language / effort S]** The yellow box after Yes is a 70-word paragraph: 'enter the full payments on line 1 and the nontaxable (Notice 2014-7) part as an expense in Part V, Other Expenses, written as "Notice 2014-7". If you were an employee paid on a Form W-2 by an agency, or have no separate home-care business, change this answer to No and continue.' It gives form-filling instructions for another screen.
  - Evidence: medicaid-waiver-taxpayer.expanded.png y 765-895
  - Recommendation: Two short lines: 'Payments to your own business go on Business income, not here.' + button 'Go to Business income'. Put the 'how to enter it there' text on the Business income screen (or prefill it there). (S21)
- **[High / prefill / effort M]** The app holds the caregiver's W-2 (payer, EIN, box 1, box 12 code II) yet shows a generic picker of every W-2 / 1099 on file with 'Bring into form', defaults the brought amount to 'Taxable payments not in W-2 box 1' and then tells the user to move it: 'Amounts brought in from the picker default to "Taxable payments not in W-2 box 1". If Notice 2014-7 applies ... move that amount'.
  - Evidence: component lines 210-262 (from code, not seen)
  - Recommendation: When a W-2 has box 12 code II, start a row from it automatically and say so ('From your Form W-2 from Acme Home Care: $18,400 Medicaid waiver payments, box 12 code II'). List other statements only on request ('Paid on a different form?'). (S5, S9, S26)
- **[High / speed / effort M]** Each payer row asks the user to split money into 'Qualified Medicaid waiver payments' and 'Taxable payments not in W-2 box 1', and separately 'Did this person live in your home with you?'. The home answer is what decides qualified vs taxable, so the user answers the same thing in words and in dollars.
  - Evidence: component lines 283-437
  - Recommendation: Per row ask: who, lived with you (Yes/No), amount paid, and - only for a W-2 payer - 'How much of this is already inside box 1 of that W-2?'. Work out qualified / taxable from the home answer and show the result line. (S8, S13, S26)
- **[High / other / effort M]** 'Did the person cared for live in your home under the plan of care?' in 'About the program' repeats the per-row 'Did this person live in your home with you?'. A long amber warning then explains what happens when the two disagree.
  - Evidence: component lines 485-527; findings/incomes.md IN-5 item 4
  - Recommendation: Keep the per-row question only; derive the form-level answer. Keep 'still not taxed for another reason' as a tick inside 'Less common' on the row answered No. (S8)
- **[Medium / flow / effort M]** 'Federal per-person cap' prints the rule ('capped at payments for up to 10 care recipients under age 19 plus up to 5 care recipients age 19 or older ...') and a second hint repeating it, before and after 'Did you care for more than one person in 2026?'.
  - Evidence: component lines 533-566
  - Recommendation: Count the people from the rows (one row per person). Ask the two age counts only when more than one person is listed; state the limit only when a count goes over it. (S7, S11, S21)
- **[Medium / relevance / effort L]** 'Earned-income election' is shown to every caregiver. It matters only if the return could get the earned income credit or the additional child tax credit.
  - Evidence: component lines 626-660
  - Recommendation: Show it only when there is a nontaxable amount and the return has a child or income low enough for those credits; otherwise say nothing. Better: after Compute show the refund both ways and let the user pick. (S7, S13)
- **[Medium / validation / effort S]** Five blue/amber boxes end with 'You can save this form without it, but the return will not compute until ...' and one says 'The return will be blocked when computed'. 'Compute' is our word and the threat sits mid-row.
  - Evidence: component lines 361-367, 403-423, 505-516, 652-658; findings/incomes.md IN-12
  - Recommendation: One sentence at the field saying what to enter ('Enter how much of this is inside box 1. Enter 0 if none.'); list what is still missing after Save in the standard 'still needed' list. (S23, S24, S20)
- **[Medium / layout / effort S]** Yes/No are 13 px browser radios with 'Yes' and 'No' about 4 px apart and 12 px text; on the list-driven screens they are 20 px green rings 24 px apart.
  - Evidence: medicaid-waiver-taxpayer.expanded.png y 490, 742; findings/visual_incomes.md VI-5
  - Recommendation: Use the one Yes/No control of the standard. (S17, S25)
- **[Medium / sections / effort M]** Payer cards are <section class="section"> inside the 'Medicaid waiver payments' section, each with its own Clear and Remove, with H5 sub-headings 'If this payer gave you a Form W-2 (Wage and Tax Statement)' and 'Other taxable amounts from this payer' inside - four levels.
  - Evidence: component lines 270-460 (from code, not seen)
  - Recommendation: One item card per person cared for ('Person 1 - my son, paid by Acme Home Care'), collapsed to a summary line when done; no inner Clear; Remove with confirmation. (S10, S12)
- **[Low / other / effort S]** 'Note to self (optional)' with placeholder 'Just for your records - we save it but don't use it on your return' and hint 'Free-text scratchpad.' sits beside a money field in every row.
  - Evidence: component lines 440-449
  - Recommendation: Remove from the row (owner sign-off needed to delete a field), or offer one notes area per form in the page frame for all forms. (S26)
- **[Low / consistency / effort S]** Header pill 'Forms W-2 (Wage and Tax Statement) on file: 1' counts all W-2s, not the Medicaid ones, and is green whether or not any of them is relevant.
  - Evidence: screenshot y 197, x 1060-1368; component lines 110-114
  - Recommendation: Replace with a sentence in the statements block only when a W-2 or 1099 actually looks like a waiver payer (box 12 code II). (S9)
- **[Medium / accessibility / effort S]** Help icons are <i role="button" tabindex="0"> with a click handler only (no Enter/Space key handler seen in the template); row-level help icon for 'Did this person live in your home' has no aria-label; radio groups have no fieldset/legend so the question is not announced with Yes/No.
  - Evidence: component lines 139-141, 292-293, 143-152
  - Recommendation: Use a real button for help; wrap each Yes/No in a group with the question as its name. (S25)
- **[Low / validation / effort S]** 'Payer EIN (optional)' and 'Source type *' are asked even when the row was started from a statement that already has both. The star on 'Qualified amount included in W-2 box 1' appears and disappears with the source type.
  - Evidence: component lines 316-345, 384-386
  - Recommendation: Do not ask what the statement supplies; mark required one way. (S9, S18)

## Proposed form

1. **(no box) opening question** - shown when: always; skipped and stated as a fact when a Form W-2 on file has box 12 code II ('Your Form W-2 from Acme Home Care shows $18,400 of Medicaid waiver payments')
   - In 2026, did a state Medicaid program pay you to care for someone at home?
   - _No = form finished, one line 'Nothing to enter here'._
2. **Who you cared for and what you were paid** - shown when: step 1 = Yes
   - Who did you care for? (first name is enough)
   - Did you and this person live in the same home?
   - Who paid you? (pick a Form W-2 / Form 1099 already on file, or type a name)
   - Which form did they send you? (only when typed by hand)
   - Amount paid for this person's care in 2026 (prefilled from box 12 code II or the 1099 box)
   - How much of this is already inside box 1 of that Form W-2? (only for a W-2 payer; default 0 when box 12 code II is present)
   - _One item card per person, collapsed summary 'Sam - lived with you - Acme Home Care - $18,400 not taxed'. Result line under the list: 'Not taxed: $18,400. Taxed as wages: $0'. 'Add another person' at the bottom._
3. **Counting these payments for credits** - shown when: there is an untaxed amount AND the return could get the earned income credit or additional child tax credit (a qualifying child on file or earned income under the credit limits)
   - Count these untaxed payments as earned income when working out your credits?
   - _Not pre-selected. After Compute, show the difference in refund next to the choice._
4. **Less common situations (closed)** - shown when: step 1 = Yes; closed by default
   - I was paid through my own home-care business (link to Business income; hides step 2)
   - A person did not live with me but the payments are still not taxed for another reason, and I have records
   - How many of the people were under 19 / 19 or older? (only when 2 or more people are listed)
   - With your spouse: how many people under 19 / 19 or older were cared for in your home in total? (only when the spouse also has entries)
   - _The 10 / 5 limit text appears only when a count exceeds it._

## Label rewrites

| Current | Proposed | Why |
|---|---|---|
| Did you receive Medicaid waiver payments in 2026? * | In 2026, did a state Medicaid program pay you to care for someone at home? | Says what the payment is; many caregivers know the program by a state name, not 'waiver'. |
| Do you run a home-care business as a sole proprietor that receives these payments? | How were you paid? - As a worker for an agency or the state / On a Form 1099 / Through my own home-care business | 'Sole proprietor' is jargon; a choice is easier than a yes/no about an exception. |
| Person cared for | Who did you care for? (first name is enough) | Tells the user how little is needed. |
| Did this person live in your home with you? | Did you and this person live in the same home? | The rule also covers living in the cared-for person's home when the caregiver has no other home; 'your home' makes those users answer No. |
| Payer name * | Who paid you? | Plain; the hint 'The agency or employer that paid you' becomes unnecessary. |
| Source type * | Which form did they send you? - Form W-2 / Form 1099-MISC / Form 1099-NEC / No form | 'Source type' is a database word; 'Other' should read 'No form'. |
| Qualified Medicaid waiver payments (placeholder: Qualified amount under Notice 2014-7) | Amount paid for this person's care in 2026 | With the home question answered, the app can tell whether it is taxed; 'qualified' and the notice number mean nothing to the user. |
| W-2 box 12 code II (leave blank if the Form W-2 doesn't show this code) | Form W-2, box 12, code II | Short label that matches the paper; prefilled from the W-2 when on file. |
| Qualified amount included in W-2 box 1 | How much of this is already inside box 1 of that Form W-2? (enter 0 if none) | The question the user can check on the paper. |
| Taxable payments not in W-2 box 1 | (no separate field - worked out when the person did not live with you) | Duplicate of the home question in dollars. |
| Number of qualified individuals under age 19 you cared for | How many of them were under 19? | Plain; 'qualified individuals' is statute wording. |
| Count your qualified (nontaxable) Medicaid waiver payments as earned income for the earned income credit and the additional child tax credit? | Count these untaxed payments as earned income when working out your credits? | One line; the two credit names go in the result line under it. |
| The payments are still nontaxable for another reason (for example, a state program treated like a Medicaid waiver). Records supporting this are kept. | These payments are still not taxed for another reason, and I have records that show it | First person, active voice. |

## Notes and help

| Current | Action | Proposed |
|---|---|---|
| Tell us about payments you received in 2026 from a state Medicaid waiver program for caring for someone with a disability. Payments for care of someone who lives in your home are not taxable, and you can choose to count them as earned income ... | shorten | Payments from a state Medicaid program for caring for someone who lives with you are not taxed. Tell us what you were paid. |
| Medicaid waiver payments come from a state Medicaid program for in-home care of someone with a disability. If you didn't receive any, answer No and this screen is done. | cut |  |
| Most caregivers are paid as employees on a Form W-2 (Wage and Tax Statement), or by a program that reports the payments on a Form 1099-MISC (Miscellaneous Information) or a Form 1099-NEC (Nonemployee Compensation). If you run a separate home-care business ... | move to help | Help for 'How were you paid?': most caregivers get a Form W-2 or a Form 1099 from the agency or the state. Choose 'my own business' only if you run a home-care business with its own clients and expenses. |
| Add one row for each payer and person cared for: the agency, program or employer that paid you (as shown on the Form W-2 ..., Form 1099-MISC ... or Form 1099-NEC ...), or the state program if there was no form. Split what each payer paid between qualified ... and taxable. | shorten | Add each person you cared for. |
| Amounts brought in from the picker default to "Taxable payments not in W-2 box 1". If Notice 2014-7 applies to a payment ... move that amount to "Qualified Medicaid waiver payments" in the same row. | cut |  |
| Enter at least one amount below for this payer - qualified, taxable, or the W-2 box 12 code II amount. | cut | (becomes the missing-amount message on Save) |
| Skip these two fields if you didn't get a Form W-2 from this payer. They let us reconcile what the Form W-2 shows with the qualified amount above. | cut | (show the two W-2 fields only when the payer sent a Form W-2) |
| Notice 2014-7's exclusion is capped at payments for up to 10 care recipients under age 19 plus up to 5 care recipients age 19 or older. Most caregivers care for one person and are well under the cap ... | move to help | Shown only when a count goes over: 'Only payments for up to 10 people under 19 and 5 people 19 or older are untaxed. The rest will be taxed as wages.' |
| Optional. Qualified (nontaxable) Medicaid waiver payments are left out of income, so they don't count as earned income for the earned income credit or the additional child tax credit. You can choose to count all of them ... | shorten | Counting them can make the earned income credit or the child tax credit refund larger. Your tax on the payments does not change. It is all of them or none. |
| This field is required when the source is a Form W-2, so we don't count the same money twice on the return. Enter how much of the qualified amount is in box 1 of the Form W-2. Enter 0 if none of it is ... | shorten | Enter how much of this is inside box 1 of the Form W-2. Enter 0 if none (the usual case when box 12 shows code II). |
| This payer and qualified amount match another row. Verify each row is a distinct Medicaid waiver payment ... a repeated qualified amount inflates the earned-income basis used for the Earned Income Credit and Additional Child Tax Credit. | shorten | This looks the same as another entry. Remove it if you entered the same payment twice. |

## Hide when not relevant

| What | Hide when | The app already knows from |
|---|---|---|
| The whole form (sidebar entry) | the 'tax scenarios' checklist has no caregiver tick and no Form W-2 on file has box 12 code II | Select tax scenarios; W-2 statement box 12 codes |
| Home-care business question | no business on Business income and the user did not pick it under 'Less common' | business-income-taxpayer saved rows |
| W-2 box 12 code II and 'inside box 1' fields | the payer did not send a Form W-2 | the row's form choice / linked statement |
| Counts of people under 19 / 19 or older | one person listed | number of rows on this form |
| Home totals for both spouses | spouse has no Medicaid waiver entries or not filing jointly (already coded as askHomeTotals) | medicaid-waiver-spouse + filing status |
| Counting payments for credits | no untaxed amount, or the return cannot get either credit | rows on this form; dependents list; filing status; income from statements |

## Ask once

| Question | Also asked on | Should live on |
|---|---|---|
| Did the person cared for live in your home? | same form twice: per payer row and under 'About the program' | the row (per person cared for) |
| Do you run a home-care business? | Business income (Schedule C) opens with whether you have a business | Business income; this form reads it |
| Payer name / EIN / box 12 code II amount | Form W-2 statement (employer name, box b, box 12) | the statement; shown read-only here |

## Fill in for the user

| Field | From | How shown |
|---|---|---|
| Who paid you, EIN, form type | Form W-2 / Form 1099-MISC / Form 1099-NEC on file | 'From your Form W-2 from <employer> - change' at the top of the item card |
| Amount paid | W-2 box 12 code II; 1099-MISC / 1099-NEC amount | filled, with the source named under the box |
| Already inside box 1 | 0 when box 12 code II is present (per the Form W-2 instructions the employer leaves it out of box 1) | prefilled 0 with 'change' - needs owner sign-off as a default |
| Number of people cared for | count of rows | not shown unless 2 or more |

## Input speed

- Typical user: A parent paid by an agency to care for an adult child at home; one Form W-2 with box 12 code II (estimate of the typical case).
- Today: About 9 clicks and 4 typed values: gate Yes, business No, 'Bring into form', retype the amount into 'Qualified', clear it from 'Taxable', type 0 in 'included in box 1', person name, home Yes (row), home Yes (again), more than one person No, election Yes/No; 3-4 screens of scrolling (estimate, from code).
- After: 3 clicks and 1 typed value: confirm the W-2 line, type the person's first name, 'same home' Yes, credits Yes/No; one screen (estimate).
- Biggest saving: Start the row from the W-2 box 12 code II amount and derive taxed / not taxed from the one home question.

## Quick wins

- Rename the five section titles and remove the box and Clear button around the single gate question.
- Delete the duplicate section intro and the 'picker default' note.
- Replace 'the return will not compute' in five messages with a plain instruction.
- Swap the browser radios for the standard Yes/No control.
- Rename 'Source type' to 'Which form did they send you?' and 'Other' to 'No form'.

## Bigger changes

- Rebuild the row as 'one person cared for' with amount + home question, deriving qualified/taxable; remove the form-level home question.
- Auto-start rows from a Form W-2 with box 12 code II and drop the generic statement picker.
- Move home-care business, the people counts and the 'another reason' tick into a closed 'Less common situations' block.
- Show the credit choice only when a credit is possible, with the refund difference after Compute.
- Merge the spouse file into the shared component (as the dependent tab already does).

## Questions for the owner

- May the app default 'already inside box 1' to 0 when box 12 shows code II, or must the user always type it?
- May the 'Note to self' field be removed from the payer row?
- Should the app recommend the credit choice (compute both ways) or only ask?
- Is a per-payer row still needed when one person is cared for and two agencies pay, or is one row per person with several payers better?

## Possible defects

- The header pill counts every Form W-2 on file, so it shows green 'on file: 1' for a user with an ordinary job and no waiver payments.
- Help icons are focusable (tabindex 0) but the template binds only (click); if no key handler exists elsewhere they cannot be opened from the keyboard (from code, not tested).
- Spouse file hard-codes [class.statement-picker-item-warn] on recipientLabel !== 'Spouse' while its text says 'Recipient: ...' - check that a spouse's own W-2 is not flagged (from code, not tested).

## Suggestions for the standard

- Add a rule for 'this belongs on another form' hand-offs: one line + one button, never a paragraph of instructions for the other screen.
- Add a rule that a choice between two tax treatments (an election) shows its money effect after Compute.
- Add a rule that statement pickers list only statements with a matching marker (a box code), not every statement of that type.

## Tax wording to verify

- The untaxed treatment needs the caregiver and the cared-for person to live in the same home under the plan of care (Notice 2014-7); 'lived in the same home' must not be loosened further than the IRS questions and answers (Q2, Q4) allow.
- The choice to count the payments as earned income is all or none; the wording must not suggest a partial amount.
- Deriving 'taxable' from a No on the home question assumes all payments for that person are taxable; a person who moved in or out mid-year needs a split - keep a way to enter two amounts.
- Payments already inside W-2 box 1 that are taxable are ordinary wages and must not be added again on line 1d.

## Not checked

- Everything after 'home-care business = No' (statement picker, payer rows, About the program, cap, election) was read from code; the capture answered Yes and stopped at the Schedule C box.
- Keyboard behaviour and focus order were not tested (no browser).
- The dependent-tab copy (medicaid-waiver-dependent) was not reviewed beyond noting it reuses this file.
- Help modal texts (data/medicaid-waiver-help.ts, about 2,000 words in the file) were skimmed by title only.

