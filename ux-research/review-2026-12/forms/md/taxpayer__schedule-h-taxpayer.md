# Household employees (Schedule H)

- Tab: taxpayer | Section: Incomes | Form id: `schedule-h-taxpayer`
- Component: `us-tax-ui/src/app/forms/form-household-employees.component.ts:52 (template 52-354; help data/household-employees-help.ts; rules utils/household-employees-screen.ts)`
- Spouse copy: `schedule-h-spouse` - Same component with 'your spouse' wording (screens/spouse/schedule-h-spouse.default.png looked at: same layout). Each spouse has a full copy with its own employer number, so a couple with one nanny can enter her on either tab or on both; the family-member list reads 'Your spouse's spouse (you)' on the spouse copy (line 119).
- Purpose: If you paid a nanny, housekeeper, caregiver or similar worker as your own employee, this works out the Social Security, Medicare and unemployment taxes you owe as their employer.
- Who needs it: Households that paid one household worker $3,000 or more in 2026, or $1,000 or more in a quarter to all of them. Rare.
- Proposed name: **Nanny and household help** - Taxes you owe as the employer of someone who works in your home (Schedule H).
- Placement: move out of Incomes to a taxes / other situations group; one per household rather than per spouse.

## Scores (1 poor - 5 good)

| Area | Score | Why |
|---|---|---|
| layout | 3 | Short, regular cards; full-width; two single-question cards add 500 px; bordered dropdowns beside borderless boxes. |
| language | 3 | Gate and employee questions are plain; the FUTA block is not ('Were all wages that are taxable for FUTA tax also taxable for the state's unemployment tax?'). |
| sections | 3 | Employee cards are right; three sections hold one question each. |
| flow | 3 | Employer number first, employees second; unemployment-tax questions are asked even when the employee notes already show nothing is owed. |
| speed | 3 | Light typing (name, wages); 6-8 Yes/No for one nanny, several of which the app could settle from the wages typed. |
| relevance | 3 | Follow-ups are conditional per employee (parent, under 18); EIN, withholding, disability and FUTA blocks show for everyone who answers Yes. |
| consistency | 3 | Shared look and per-item notes; the gate lacks the '*' sibling gates have; it is a tax screen in the Incomes list. |

## Today

A clear one-line gate ('Did you pay a household employee in 2026?', no required mark). Yes opens: Employer (EIN), one card per employee (name, cash wages, 'Family member?' dropdown preset to 'No', two Yes/No), Federal income tax withheld (one amount in its own card), State disability payments (one Yes/No in its own card) and Federal unemployment (FUTA) tax (up to four Yes/No and a state). Under each employee a blue note explains the result ('No social security or Medicare tax: cash wages under $3,000.' - from code; wages were empty in the capture). The all-Yes state with two employees is 2,394 px (3 screens). No total tax is shown.

| Section | Opens when | Questions | Remark |
|---|---|---|---|
| Household employees | always | 1 | Gate has no '*' although unanswered blocks compute; no threshold in the question. |
| Employer | gate = Yes | 1 | Asks the EIN before any employee - a household under the thresholds does not need one. |
| Employee N | gate = Yes | 5 | Good card; title stays 'Employee 1' until a name is typed; state question appears only in the multi-state case. |
| Federal income tax withheld | gate = Yes | 1 | Single amount in a card with Clear. |
| State disability payments | gate = Yes | 1 | Single rare Yes/No in a card; two amounts on Yes. |
| Federal unemployment (FUTA) tax | gate = Yes | 5 | '$1,000 in any quarter' then three state questions in tax wording. |
| State cards / Contributions paid late | FUTA answers lead to Section B / 'paid all by April 15' = No | 7 | From code, not seen. |

Counts: sections 7, questions default 1, questions all open 21, help icons 21, notes 1, words all open 320, height default px 856, height expanded px 2394, first question y px 346

## Findings

- **[Medium / layout / effort M]** The white page card is 1,057 px wide and the form inside it 993 px, with no maximum width; a Yes/No question's help icon sits at the far right edge, up to 940 px away from the question it explains.
  - Evidence: data/metrics (card.w 1057, formView.w 993, maxWidth none); tiles/forms/incomes_1/schedule-h-taxpayer.expanded.t1.png, t2.png
  - Recommendation: Put the content in one reading column of about 800 px and place the help icon directly after the label text. (S2, S14)
- **[Medium / consistency / effort M]** Text and amount boxes are pale grey fills with no border (298 px wide whatever goes in them), while dropdowns and the date button have a 1 px border and white fill - two kits on one screen. Yes/No is a pair of small radio buttons.
  - Evidence: data/metrics (control borderWidth 0px); tiles/forms/incomes_1/schedule-h-taxpayer.expanded.t1.png, t2.png
  - Recommendation: Use one box style (1 px border, white, 40 px) for text, amount, select and date; size money boxes to about 160 px; make Yes/No the two-button choice. (S15, S16, S17)
- **[Medium / layout / effort M]** Reset and Save sit at the very end of the page (not sticky); on the long state the user must scroll to the bottom to save, and nothing shows where they are. 'Reset' (wipes the whole screen) is the same size as Save and sits where 'Back' would be expected.
  - Evidence: tiles/forms/incomes_1/schedule-h-taxpayer.expanded.t1.png, t2.png; form-actions bar
  - Recommendation: Sticky footer with Back / Save / Save and continue; move 'Reset this screen' into a quiet overflow action with its confirmation. (S4, S24)
- **[Medium / other / effort S]** 'Household employees (Schedule H)' sits under Incomes, between 'Foreign income' and 'HSA (Form 8889)'. It is a tax the user owes as an employer, not income.
  - Evidence: tiles/forms/incomes_1/schedule-h-taxpayer.expanded.t1.png (sidebar)
  - Recommendation: Move to a taxes / other situations group; show it when 'paid a nanny or household worker' is chosen on Select tax scenarios or Child and dependent care lists an individual care provider. (S7, S1)
- **[High / flow / effort S]** 'Employer' (the EIN, placeholder '00-0000000 or Applied For') comes before the first employee. A household that paid a sitter $900 answers Yes, is asked for an employer number it does not have, and only later learns nothing is owed.
  - Evidence: tiles/forms/incomes_1/schedule-h-taxpayer.expanded.t1.png (y 538-625)
  - Recommendation: Employees first; show the result; ask for the EIN only when a tax or withholding is due. (S11, S6)
- **[Medium / language / effort S]** The gate 'Did you pay a household employee in 2026?' gives no threshold and no examples; the help is 185 words. Many people will answer Yes for an occasional babysitter or No for a nanny paid in cash.
  - Evidence: tiles/forms/incomes_1/schedule-h-taxpayer.expanded.t1.png (y 385); data/lang_longest_help.csv (185 words)
  - Recommendation: Name the people and the two tests in the question or a one-line note under it. (S5, S21)
- **[Medium / sections / effort S]** 'Federal income tax withheld' (one amount) and 'State disability payments' (one Yes/No) are full cards with Clear buttons, 216 px and 230 px tall.
  - Evidence: tiles/forms/incomes_1/schedule-h-taxpayer.expanded.t2.png (y 24-470)
  - Recommendation: Fold withholding into the employee step as a Yes/No ('Did you withhold federal income tax from their pay?'); state disability under less common. (S10, S6)
- **[Medium / language / effort S]** FUTA block: 'Did you pay total cash wages of $1,000 or more in any calendar quarter of 2025 or 2026 to all household employees (not counting a spouse, a child under 21 or a parent)?', 'Did you pay unemployment contributions to only one state?', 'Were all wages that are taxable for FUTA tax also taxable for the state's unemployment tax?'
  - Evidence: tiles/forms/incomes_1/schedule-h-taxpayer.expanded.t2.png (y 583-815)
  - Recommendation: Plain rewrites (see label_rewrites); skip the block when every employee is family (the notes already say 'Not counted for FUTA'). (S14, S20, S7)
- **[Medium / other / effort M]** No total: the per-employee notes say whether tax applies, but the amount owed (Social Security, Medicare, unemployment) is never shown before Compute.
  - Evidence: us-tax-ui/src/app/forms/form-household-employees.component.ts:148; utils/household-employees-screen.ts:62-78
  - Recommendation: Result line: 'Estimated household employment tax: $X' with the three parts. (S13)
- **[Low / consistency / effort S]** 'Family member?' is a dropdown preset to 'No' (options No / Your spouse / Your child under 21 / Your parent) - a pre-answered question, and a dropdown where sibling screens use radios.
  - Evidence: tiles/forms/incomes_1/schedule-h-taxpayer.expanded.t1.png (y 770-805)
  - Recommendation: 'Is this employee related to you?' with four visible choices, nothing preselected. (S17, S18)
- **[Medium / relevance / effort M]** Both spouses get a complete copy (own EIN, own employees). A couple with one nanny can enter her twice.
  - Evidence: us-tax-ui/src/app/forms/form-household-employees.component.ts (formId input; spouse copy in the shell)
  - Recommendation: One household form with 'Who is the employer?' when married; or show a warning when both copies have employees. (S8)
- **[Low / validation / effort S]** EIN error text exists at the field ('Enter the 9-digit EIN, or "Applied For".') - good; 'Applied For' must be typed as words in the EIN box.
  - Evidence: us-tax-ui/src/app/forms/form-household-employees.component.ts:83-92
  - Recommendation: A tick box 'I have applied and am waiting for the number' that reveals the date. (S23)
- **[Low / consistency / effort S]** The gate has no required mark, while Business income, Farm rental, Income adjustments and Other incomes gates end in ' *'.
  - Evidence: tiles/forms/incomes_1/schedule-h-taxpayer.expanded.t1.png (y 385)
  - Recommendation: One required marking rule for all gates. (S18)

## Proposed form

1. **Did you have a household employee?** - shown when: Always; shown in the list only on a trigger
   - In 2026, did you pay someone to work in or around your home as your own employee - a nanny, housekeeper, caregiver or gardener?
   - _One-line note: 'Only matters if you paid one person $3,000 or more, or $1,000 or more in a quarter in total.'_
2. **Each employee** - shown when: Gate = Yes
   - Employee's name
   - Total you paid this person in 2026
   - Is this employee related to you? (No / my spouse / my child under 21 / my parent)
   - Were they under 18 at any time in 2026? - Yes: was this their main job?
   - Did you hold back federal income tax from their pay? - Yes: amount
   - _Result line under each card, and a total: 'Estimated tax for all employees: $X'._
3. **Unemployment tax** - shown when: At least one employee who is not family
   - In any quarter of 2025 or 2026, did you pay $1,000 or more in total?
   - State where you paid state unemployment tax
   - Did you pay all of it by April 15, 2027?
   - Did your state charge unemployment tax on all of these wages?
   - Amount you paid to the state for 2026
   - _More than one state opens state cards._
4. **Your employer ID number** - shown when: Only when a tax or withholding is due
   - Your employer ID number (EIN)
   - I have applied and am waiting for it - date applied
5. **Other / less common situations** - shown when: Closed
   - A state disability plan paid your employee
   - State unemployment tax paid late
   - Employees in more than one state

## Label rewrites

| Current | Proposed | Why |
|---|---|---|
| Did you pay a household employee in 2026? | In 2026, did you pay someone to work in or around your home as your own employee - a nanny, housekeeper, caregiver or gardener? | Names the people; help covers agencies and contractors. |
| Your employer identification number (EIN) | Your employer ID number (EIN) - the number the IRS gave you as an employer, not your Social Security number | Prevents the common mistake. |
| Cash wages paid in 2026 | Total you paid this person in 2026 (cash, check or transfer) | 'Cash wages' sounds like banknotes only. |
| Family member? | Is this employee related to you? | Question form with visible choices. |
| Was household work this employee's principal occupation, not a student's job? | Was this their main job (not a student working on the side)? | Plain. |
| Federal income tax withheld from all household employees in 2026, if any | Federal income tax you held back from their pay in 2026 (optional) | 'Withheld' explained. |
| Did a state notify you that its disability plan paid a household employee and withheld the employee's social security and Medicare taxes? | Did a state disability plan pay one of your employees and tell you it withheld Social Security and Medicare taxes? | Shorter. |
| Did you pay total cash wages of $1,000 or more in any calendar quarter of 2025 or 2026 to all household employees (not counting a spouse, a child under 21 or a parent)? | In any three-month quarter of 2025 or 2026, did you pay your household employees $1,000 or more in total? (Don't count your spouse, your child under 21 or your parent.) | Two sentences. |
| Did you pay unemployment contributions to only one state? | Did you pay state unemployment tax to one state only? | 'Contributions' = tax. |
| Were all wages that are taxable for FUTA tax also taxable for the state's unemployment tax? | Did your state charge unemployment tax on all of these wages? | No acronym. |
| Federal unemployment (FUTA) tax | Unemployment tax | Section title. |

## Notes and help

| Current | Action | Proposed |
|---|---|---|
| If you paid a nanny, babysitter, housekeeper, caregiver, yard worker or other household employee in 2026, tell us about each one. We figure the social security, Medicare and federal unemployment (FUTA) taxes you owe as their employer on Schedule H (Household Employment Taxes). | shorten | Paid a nanny, housekeeper or caregiver as your own employee? Tell us what you paid each one and we work out the employer taxes. |
| No social security or Medicare tax: cash wages under $3,000. Counts for FUTA. | keep | No Social Security or Medicare tax - you paid under $3,000. Counts toward unemployment tax. |
| Help for the gate (185 words: right to control, agencies, self-employed workers) | shorten | Under 80 words: who counts (you decide what they do and how), who does not (agency staff, a contractor with their own business), one example. |

## Hide when not relevant

| What | Hide when | The app already knows from |
|---|---|---|
| The form in the sidebar | No household-worker scenario and no individual care provider on Child and dependent care | tax-scenarios-select; childcare-expenses providers |
| Employer ID number | No Social Security / Medicare / unemployment tax and no withholding results from the employees entered | employeeTaxes() result already worked out per employee |
| Unemployment tax block | Every employee is a spouse, child under 21 or parent | relationship on the employee cards |
| State disability card | Until opened under less common | none |
| Spouse copy | Household already entered its employees on the other tab | schedule-h other copy |

## Ask once

| Question | Also asked on | Should live on |
|---|---|---|
| Care provider's name and amount paid | Child and dependent care (care providers) | Offer to copy the provider as an employee |
| Household employees | Family head's and spouse's Schedule H copies | One household entry with 'Who is the employer?' |

## Fill in for the user

| Field | From | How shown |
|---|---|---|
| Employee name and amount | Child and dependent care provider rows | 'Is <name> your household employee? Yes copies name and amount' |
| Employer ID number, state, employees | Last year's Schedule H done here | Offer 'Same employees as 2025?' |
| State | Address form | Default state |

## Input speed

- Typical user: A family with one nanny paid $28,000, one state (estimate).
- Today: 1 gate, EIN, name, wages, 2 Yes/No on the card, skip 2 cards, 4 FUTA Yes/No, state, amount: about 5 typed fields, 9 clicks, 3 screens.
- After: About 5 typed fields, 7 clicks, 2 screens, with the tax shown (estimate).
- Biggest saving: For below-threshold households: stopping after the wages instead of asking for an employer number and four unemployment questions.

## Quick wins

- Put employee cards before the employer number.
- Add the threshold note under the gate.
- Reword the 11 labels.
- Mark the gate as required like its siblings.
- Replace 'Family member?' preset dropdown with a four-way choice.

## Bigger changes

- Running tax estimate.
- Conditional EIN and unemployment blocks.
- Household-level single copy.
- Link with Child and dependent care providers.

## Questions for the owner

- One Schedule H per household (with 'who is the employer') instead of a copy on each spouse tab?
- Where should tax-type screens live once they leave Incomes?

## Possible defects

- Family-member option reads 'Your spouse's spouse (you)' on the spouse copy (form-household-employees.component.ts:119 in the class section) - correct but awkward.
- A couple can enter the same employee on both tabs; no check seen in the component.

## Suggestions for the standard

- Rule: a form that works out a tax shows the estimated amount before Save.
- Rule: identifiers (EIN, account numbers) are asked last and only when the result needs them.

## Tax wording to verify

- The $3,000 (2026) and $1,000-per-quarter tests come from the Schedule H instructions; keep them in reference data.
- Hiding the EIN until tax is due must still collect it whenever Schedule H is filed (the form requires it).
- 'Is this employee related to you' must keep the exact excluded relations (spouse, child under 21, parent with the parent exception).
- Whether one spouse or each spouse files Schedule H follows who the employer is (the EIN holder); confirm before merging the copies.

## Not checked

- Per-employee result notes, parent exception question, Section B state cards, late contributions, Puerto Rico note - from code, not seen.
- yamls/schedule-h-household-employees-taxpayer.yaml not compared; help read for the gate only.

