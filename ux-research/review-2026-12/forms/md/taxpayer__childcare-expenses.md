# Child and dependent care

- Tab: taxpayer | Section: Incomes | Form id: `childcare-expenses`
- Component: `us-tax-ui/src/app/forms/form-childcare-expenses.component.html:1`
- Spouse copy: `childcare-expenses-spouse` - Same component with person='spouse'; the code comment says it is 'used only on the MFS spouse leg' (the head's form is the joint Form 2441), yet it is listed on the spouse tab regardless. Wording becomes 'Did your spouse pay for the care of a child under 13, a disabled spouse, or a disabled dependent ...' - 'a disabled spouse' now points back at the user. Same layout defects.
- Purpose: Tell us what you paid for daycare, a nanny, after-school care or care of a disabled family member so you could work - it can give a tax credit and keeps employer childcare benefits tax-free.
- Who needs it: Working parents of children under 13 and people paying for care of a disabled spouse or dependent - common among families (occasional overall). Also anyone whose Form W-2 box 10 shows dependent care benefits, even with no care paid.
- Proposed name: **Child and dependent care** - What you paid for care so you could work - for the credit, and for employer care benefits.
- Placement: move to Deductions (it is a credit, with an income side-effect) - or a 'Family' group beside Child Tax Credit settings; keep one copy per return (hide the spouse-tab copy unless filing separately).

## Scores (1 poor - 5 good)

| Area | Score | Why |
|---|---|---|
| layout | 1 | No cards, no gaps (section gaps measured 0-12 px), name/SSN/address boxes 993 px wide, money boxes 181 px, the SSN show/hide eye floating mid-row, Clear/Remove with no title beside them. |
| language | 3 | The gate and most questions are plain; but 'Screening', 'Provider's identification number (SSN or ITIN for a person, EIN for a business)', 'type Tax-Exempt ... LAFCP', and the 'Values from the 2025 return' block are not. |
| sections | 2 | Logical parts exist (people, providers, employer benefits, less common) but none is visually a section, person cards have no title, and section-level Clear sits beside row-level Clear. |
| flow | 3 | People before providers before employer benefits is sensible; the custodial-parent tick box and disability question are asked for every child even when the age answers them. |
| speed | 2 | Dependents can be picked (good), but a manual person costs 3 identity fields the app has, providers need a free-text address, and totals of people vs providers are never compared. |
| relevance | 3 | Gated by one clear question and W-2 box 10 is read; but the disability question shows for children known to be under 13 and the form is offered to households with no dependents and no spouse. |
| consistency | 1 | The single worst outlier in the batch: none of the shared styles apply (visual finding VI-2), browser radios, green PrimeNG buttons, red text 'Remove', duplicate Add buttons. |

## Today

The page renders without the shared form look: no section boxes, black 16 px labels, tiny browser radios, and every text box stretched to the full 993 px. It opens with two pills ('Forms W-2 (Wage and Tax Statement) on file: 1' in green, 'Dependent care benefits in Form W-2 box 10: 0' in alarm red) and a section titled 'Screening'. After Yes come 'People you paid care for' (a card per person whose title is blank until a name is typed), 'Care providers' (a card per provider), 'Employer-provided benefits' and a 'Less common situations' link that opens up to 25 more fields about last year's return. Cards run into each other with no gaps; Clear and Remove float above each untitled person. With three people and three providers the page is 3,942 px.

| Section | Opens when | Questions | Remark |
|---|---|---|---|
| Screening | always | 1 | the title is a program word |
| Filing separately | gate Yes and married filing separately | 1 | 45-word AND-question; from code, not seen |
| People you paid care for | gate Yes | 7 | per person: first name, last name, SSN, amount, disability Yes/No, custodial-parent tick box (+ date of birth); dependent picker when dependents exist |
| Care providers | gate Yes | 7 | per provider: person/business, name, ID number, one-line address, amount, household employee?, ineligible relative? |
| Employer-provided benefits | gate Yes, or gate No with W-2 box 10 > 0 | 2 | Yes opens 8-10 more fields (grace period, forfeited, plan maximum, own-business plan ...) |
| Less common situations | link at the bottom | 25 | student/disabled months, last year's care paid this year with 7-13 'Values from the 2025 return' boxes, extra earned income; not opened in the capture |

Counts: sections 5, questions default 1, questions all open 45, help icons 45, notes 14, words all open 825, height default px 856, height expanded px 3942, first question y px 382

## Findings

- **[High / layout / effort M]** The whole screen renders unstyled: section titles 'Screening', 'People you paid care for', 'Care providers' are bare 16 px black headings with no box; fields touch each other; 'Yes ( ) No' browser radios 13 px; the next person's 'Clear / Remove' sits directly under the previous person's date box.
  - Evidence: screens/incomes/childcare-expenses.expanded.png (tiles childcare-expenses.expanded.00-02); data/metrics sectionGaps [-0.1, 12.1, 11.9, 4]
  - Recommendation: Rebuild on the shared form-view pattern (card per section, item cards, shared radios) before any finer change. (S1 S10 S16 S17 S19)
- **[High / layout / effort S]** First name, Last name, Social security number, Provider name, Provider address and the identification number are each a 993 px wide box on its own row; money boxes are 181 px.
  - Evidence: screens/incomes/childcare-expenses.expanded.png y=540-700; metrics controlWidths 993 x18
  - Recommendation: Name row: first (320) + last (320); SSN 160; address block; money 160. (S2 S15)
- **[High / sections / effort S]** A person card has no title until a name is typed - the template builds it from first + last name, which gives a single space instead of 'Person 1' - so the screen shows 'Clear  Remove' floating over 'First name *'.
  - Evidence: screens/incomes/childcare-expenses.expanded.png y=505, 945, 1385; us-tax-ui/src/app/forms/form-childcare-expenses.component.html h4 section-title of persons
  - Recommendation: Title 'Person 1' / the name; fix the fallback. (S12)
- **[Medium / language / effort S]** The first heading the user reads is 'Screening'.
  - Evidence: screens/incomes/childcare-expenses.default.png y=374
  - Recommendation: No title; the question is the section (or 'Did you pay for care?'). (S14 S20)
- **[Medium / other / effort S]** Header pill 'Dependent care benefits in Form W-2 box 10: 0' is red although zero is the normal case; the other pill reads 'Forms W-2 (Wage and Tax Statement) on file: 1'.
  - Evidence: screens/incomes/childcare-expenses.default.png y=262
  - Recommendation: Drop the pills; say in the employer-benefits section 'Your W-2 from Acme shows $5,000 of dependent care benefits' only when there are any. (S9 S20)
- **[High / relevance / effort S]** 'Is this person over age 12 AND unable to care for themselves due to a physical or mental disability?' with the hint 'For a child under 13, answer No - the child qualifies automatically by age.' is asked for every person, including dependents the picker has just labelled 'Under 13 (age 6)'.
  - Evidence: screens/incomes/childcare-expenses.expanded.png y=790-850; us-tax-ui/src/app/forms/form-childcare-expenses.component.html qualifyingOver12AndDisabled; ts ageBadge :814
  - Recommendation: For a picked dependent under 13: no question, show 'Age 6 - qualifies'. Ask only when 13 or older or age unknown, worded positively. (S5 S7 S8)
- **[High / speed / effort M]** Manual people need first name, last name and SSN typed; the dependent picker exists only as an extra list above ('These dependents are on the return. Pick one to add it ...'). The spouse (a 'disabled spouse' can qualify) cannot be picked.
  - Evidence: us-tax-ui/src/app/forms/form-childcare-expenses.component.html dependent picker; availableDependents()
  - Recommendation: Start from the household: tick boxes for each dependent (and the spouse) with age shown, then one amount per ticked person. 'Someone else' adds a manual row. (S8 S26)
- **[Medium / language / effort S]** Provider number: 'Provider's identification number (SSN or ITIN for a person, EIN for a business) *' with hint 'For a tax-exempt organization type Tax-Exempt; for a foreign provider abroad without a U.S. number, LAFCP.' The user is asked to type magic words into a number field.
  - Evidence: screens/incomes/childcare-expenses.expanded.png y=1840-1905
  - Recommendation: Add two tick boxes under the number: 'A church, school or other tax-exempt organization' and 'A provider abroad with no U.S. number'; the app writes the words. (S14 S20 S26)
- **[Low / layout / effort S]** Provider address is one free-text box with placeholder "Provider's street, city, state, ZIP".
  - Evidence: screens/incomes/childcare-expenses.expanded.png y=1925-1975
  - Recommendation: Use the standard address block (Form 2441 prints the address in one cell, so join on output). (S15)
- **[High / validation / effort M]** Nothing compares the money: total paid for people vs total paid to providers, or the $3,000 / $6,000 limit; the hint under an ineligible relative says only 'Amounts paid to this provider don't qualify and are left out of the care expenses.'
  - Evidence: us-tax-ui/src/app/forms/form-childcare-expenses.component.html (no totals)
  - Recommendation: Running line under each list: 'Paid for 2 people: $9,400 - paid to providers: $9,400' with a warning when they differ; show the counted amount ('up to $6,000 counts'). (S13)
- **[Medium / consistency / effort S]** Two sets of Add buttons: 'Add another person' / 'Add another provider' inside the lists and 'Add person' 'Add provider' again above Reset/Save; 'More than three people' and 'More than three care providers' are green links that open a Yes/No ('Are there more than three qualifying people to report?') the app can count itself.
  - Evidence: screens/incomes/childcare-expenses.expanded.png y=3150-3830 (tile .02 y=938-1280)
  - Recommendation: One Add at the foot of each list; delete the 'more than three' questions - count the rows. (S12 S26)
- **[Medium / relevance / effort S]** 'This is your child who lived with you more than half of 2026, and the other parent claims the child as a dependent' is a tick box on every person; ticking it asks 'Child's date of birth' again.
  - Evidence: screens/incomes/childcare-expenses.expanded.png y=866-920
  - Recommendation: Show only for a manually added child (a picked dependent is claimed here); take the date of birth from the row. (S7 S8)
- **[Medium / language / effort M]** Less common block: 'Values from the 2025 return - Copy these from the 2025 return. We figure Worksheet A in the Form 2441 (Child and Dependent Care Expenses) instructions with them; until they are all there, line 9b is 0.' with boxes '2025 Form 2441, line 3', '2025 Form 2441, line 6', '2025 dependent care benefits excluded or deducted (2025 Form 2441 lines 24 + 25)' ... (from code, not seen)
  - Evidence: us-tax-ui/src/app/forms/form-childcare-expenses.component.html creditComputation prior2024* fields
  - Recommendation: Keep behind 'I paid a 2025 care bill in 2026'; fill from last year's return when it was done here or uploaded (Last year 1040). (S6 S9 S21)
- **[Medium / flow / effort M]** 'Employer-provided benefits' comes last and its money questions (grace period, forfeited, plan maximum, own business plan) are shown to everyone with benefits; 'Total care expenses (only if different from the sum above)' invites a second total.
  - Evidence: us-tax-ui/src/app/forms/form-childcare-expenses.component.html Employer-provided benefits section
  - Recommendation: Keep after people/providers; open only 'Did you forfeit any of it?' by default, the rest under 'Less common'. Remove the override total or explain when it differs. (S6 S11)
- **[Medium / accessibility / effort S]** Browser radios 13 px with small labels; the SSN eye button sits ~580 px from its field's label; hints are italic grey; Remove is red text without a button shape.
  - Evidence: screens/incomes/childcare-expenses.expanded.png
  - Recommendation: Shared controls; eye inside the field; Remove as the standard pill with confirmation. (S16 S17 S22 S24)
- **[Medium / other / effort S]** Sidebar puts a credit form under Incomes.
  - Evidence: shell.component.ts:987
  - Recommendation: Move to Deductions and credits (or a 'Family' group) - see placement.
- **[Low / prefill / effort S]** Good: Form W-2 box 10 amounts are listed per employer with a link, and the employer-benefits question is set to Yes from them ('The question about employer dependent care benefits below is set to Yes.'); the form stays reachable after No when box 10 has an amount.
  - Evidence: us-tax-ui/src/app/forms/form-childcare-expenses.component.html w2-attribution-panel
  - Recommendation: Keep; make it the model for other screens. (S5 S9)

## Proposed form

1. **Start** - shown when: always
   - Did you pay someone to look after your child (under 13), or a spouse or dependent who cannot care for themselves, so you could work or look for work in 2026?
   - _If W-2 box 10 has an amount, say so first: 'Your W-2 from Acme shows $5,000 of dependent care benefits, so we need this form.' If No and no box 10: done._
2. **Who was cared for** - shown when: Yes
   - Tick each person: <dependent name, age> ... (and spouse, if on the return) / Someone else
   - For each ticked person: What you paid for <name>'s care in 2026
   - (13 or older / age unknown) Is <name> unable to care for themselves?
   - (someone else) first name, last name, SSN, date of birth; 'lives with me more than half the year but the other parent claims them'
   - _Running line: 'Paid for 2 people: $9,400 (up to $6,000 counts)'._
3. **Who you paid** - shown when: Yes
   - Per provider card ('Provider 1 - Little Stars Daycare'): person or business?; name; taxpayer number (+ tick boxes: tax-exempt organization / abroad with no U.S. number); address block; what you paid in 2026
   - Did this person work in your home as your employee?
   - Is the provider your spouse, the child's parent, your dependent or your child under 19?
   - _Running line compares with step 2._
4. **Help from your employer** - shown when: W-2 box 10 > 0, or user answers Yes to 'Did your employer help pay for care?'
   - (read-only) W-2 box 10 per employer
   - Did you lose or carry over any of the account money? -> amount
   - Less common (closed): already taxed in box 1; 2025 money spent in early 2026; plan's own lower limit; plan run by your own business; employer notice that the plan failed its testing
5. **Married filing separately** - shown when: filing status is married filing separately
   - Did the person cared for live in your home more than half of 2026, and did you pay more than half the cost of the home? (the living-apart fact is shown from Filing status)
6. **Less common situations (closed)** - shown when: user opens
   - Were you (or your spouse) a full-time student or unable to care for yourself for part of 2026? -> months, earnings in those months
   - Did you pay a 2025 care bill in 2026? -> amount -> numbers from the 2025 return (prefilled if on file)
   - Earned income not on a W-2 (for example some disability pay)
   - Combat pay to count for this credit only (only when W-2 box 12 code Q exists)

## Label rewrites

| Current | Proposed | Why |
|---|---|---|
| Screening | (no heading) | Program word. |
| Did you pay for the care of a child under 13, a disabled spouse, or a disabled dependent in 2026 so that you could work or look for work? | Did you pay someone to look after your child (under 13), or a spouse or dependent who cannot care for themselves, so that you could work or look for work in 2026? | 'Disabled' test is 'cannot care for themselves'; active voice. |
| Is this person over age 12 AND unable to care for themselves due to a physical or mental disability? | Is this person unable to care for themselves because of a physical or mental condition? | Asked only for age 13+. |
| Amount you paid for this person's care in 2026 | What you paid for <name>'s care in 2026 |  |
| Provider's identification number (SSN or ITIN for a person, EIN for a business) | Their taxpayer number (a person's Social Security number, or a business's EIN) |  |
| Amount paid to provider | What you paid this provider in 2026 |  |
| Was this provider your household employee (for example, a nanny paid directly)? | Did this person work in your home as your employee (for example a nanny you pay directly)? |  |
| Is this provider your spouse, the parent of the child, someone you can claim as a dependent, or your child under 19? | Is this provider your spouse, the child's parent, your dependent, or your own child under 19? | Shorter. |
| This is your child who lived with you more than half of 2026, and the other parent claims the child as a dependent | The child lived with me more than half of 2026, but the other parent claims them as a dependent |  |
| Did you receive dependent care benefits from an employer in 2026 (a dependent care flexible spending account, or amounts the employer paid for care)? | Did your employer help pay for care in 2026 (a dependent care FSA, or care the employer paid for)? |  |
| Benefits forfeited or rolled to next plan year (use-it-or-lose-it) | Money left in the account that you lost or carried into 2027 |  |
| Unused 2025 benefits used in 2026 (grace period) | 2025 account money you spent in early 2026 |  |
| Dependent care benefits already included in Form W-2 box 1 wages (already taxed) | Benefits your employer already taxed (included in W-2 box 1) - usually blank |  |
| More than three care providers | (remove) | The app counts the rows. |

## Notes and help

| Current | Action | Proposed |
|---|---|---|
| Tell us about care you paid for in 2026 for a child under 13, or a spouse or dependent who can't care for themselves, so that you could work or look for work. It can give a credit, and lets employer dependent care benefits stay out of income. | keep |  |
| For a child under 13, answer No - the child qualifies automatically by age. | cut | (question hidden for under-13s) |
| For a tax-exempt organization type Tax-Exempt; for a foreign provider abroad without a U.S. number, LAFCP. | cut | (two tick boxes instead) |
| Enter everyone here. Form 2441 (Child and Dependent Care Expenses) shows the three with the highest expenses, and we make the statement for the others. | shorten | Add everyone - we handle the extra page. |
| A household employer may need to file Schedule H (Household Employment Taxes): Household employees (Schedule H). | keep | You may owe household employment taxes - see Household employees. |
| Copy these from the 2025 return. We figure Worksheet A in the Form 2441 (Child and Dependent Care Expenses) instructions with them; until they are all there, line 9b is 0. With one joint 2025 return, enter its values ... | shorten | We need a few numbers from your 2025 return to work out the extra credit. |
| Most users do not need any of the questions below. Expand only if any of these apply. | keep | Most people can skip this. |

## Hide when not relevant

| What | Hide when | The app already knows from |
|---|---|---|
| Whole form in the sidebar | no dependents, no spouse on the return and no Form W-2 box 10 amount | Dependents list, Filing status, Forms W-2 (all already read by this component) |
| Spouse-tab copy | return is not married filing separately | Filing status (component comment: spouse copy is for the MFS leg only) |
| Disability question per person | picked dependent is under 13 at the time of care | dependent date of birth (ageAtYearEnd already computed) |
| Custodial-parent tick box and second date of birth | person was picked from the dependents list | dependents on the return |
| 'More than three ...' questions | always | row count |
| Spouse student/disabled questions, spouse prior-year boxes | not married filing jointly | Filing status (isMfj already used) |
| Combat pay for the credit | no Form W-2 box 12 code Q | Forms W-2 |
| Own-business plan questions | no Schedule C / F / partnership K-1 on the return | business-income, farm-income, K-1 statements (ownBusinessOptions already built) |

## Ask once

| Question | Also asked on | Should live on |
|---|---|---|
| Dependent's name, SSN, date of birth | Dependent form (dependent tab) | Dependent form; this form picks from it |
| Lived apart for the last six months of the year / filing separately | Filing status (the note already links to it) | Filing status |
| Household employee | Household employees (Schedule H) | Schedule H form; link from the provider row and offer to copy the provider there |
| Combat pay election | Combat pay (earned income credit election) - a separate 'credit only' amount is asked here | Combat pay screen should hold both choices |
| Student / disabled status | Education credits, Earned income credit, Standard deduction (blind/disabled) - not checked in detail | Identification, if confirmed |

## Fill in for the user

| Field | From | How shown |
|---|---|---|
| People cared for | Dependents on the return (and spouse) | Tick list with ages |
| Employer benefits | Form W-2 box 10 (already done) | Read-only per employer with link |
| Providers | last year's Form 2441 providers when prepared here | 'Add last year's providers' button, as Rental does for properties |
| 2025 return numbers for the prior-year credit | last year's return here, or the uploaded Last year 1040 | Read-only with 'change' |
| Earned income | Forms W-2 / business forms | not asked |

## Input speed

- Typical user: Two working parents, two children under 13, one daycare, a $5,000 dependent care FSA on a W-2
- Today: Estimate: gate + 2 picker clicks + 2 amounts + 2 disability radios + provider (1 radio, name, EIN, address, amount, 2 radios) + employer question = about 10 clicks and 6 typed fields over ~2.5 windows; 14 typed fields if the children are not picked
- After: Estimate: 3 clicks (gate, two ticks) + 2 amounts + provider 4 fields and 3 clicks, about 1.5 windows
- Biggest saving: Starting from the household list and dropping questions the ages already answer.

## Quick wins

- Apply the shared form styles (cards, radios, widths).
- Fix the blank person-card title.
- Remove the red zero pill and the 'Screening' heading.
- Remove the duplicate Add buttons and the two 'More than three' questions.
- Hide the disability question for picked dependents under 13.

## Bigger changes

- Household tick list instead of typed people.
- Running totals and people-vs-providers check.
- Prior-year credit numbers from last year's return.
- Move out of Incomes; single copy per return.

## Questions for the owner

- Should the spouse-tab copy be hidden on joint returns (the code says it is only for the separate-return leg)?
- May the two special provider words (Tax-Exempt / LAFCP) become tick boxes?
- Should a provider marked as a household employee be offered to Schedule H automatically?

## Possible defects

- Person card title is blank: `(first || '') + ' ' + (last || '') || 'Person N'` yields ' ' (truthy), so the 'Person N' fallback never shows (us-tax-ui/src/app/forms/form-childcare-expenses.component.html persons h4; seen in screens/incomes/childcare-expenses.expanded.png).
- Component styles do not apply at all (no cards, browser radios) - see visual finding VI-2; likely a missing .form-view wrapper or class mismatch.
- Spouse copy asks 'Did your spouse pay for the care of ... a disabled spouse' - the wrong person.
- Red pill for a zero amount reads as an error.

## Suggestions for the standard

- A 'pick from your household' pattern for any form that needs a person already on the return (dependents, spouse).
- A rule for special-value tick boxes instead of typed code words.
- State that header pills about statements are not used; statement facts go in the section they affect (S9).

## Tax wording to verify

- 'Under 13' is measured when the care was given, not at year end - a child who turned 13 in 2026 qualifies for part of the year; the hide rule for the disability question must not drop that child.
- 'Unable to care for themselves' must keep the Form 2441 sense (physically or mentally not able to care for oneself) and, for a non-child, living with the filer more than half the year.
- Expense limits and the employer-benefit exclusion ($7,500 / $3,750 shown in the 2026 template) should come from reference data.
- The provider relatives question must keep all four classes from the Form 2441 instructions.

## Not checked

- 'Less common situations', the filing-separately section, the dependent picker and the W-2 benefits panel: from code, not seen (capture did not open them; test account has no dependents or box 10).
- Help texts in data/childcare-expenses-help.ts not read beyond the subtitle.
- Component scss (251 lines) not analysed line by line - the rendered result was judged from the screenshot.
- words_all_open is an estimate.

