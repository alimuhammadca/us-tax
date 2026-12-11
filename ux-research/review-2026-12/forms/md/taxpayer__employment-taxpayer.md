# Employment

- Tab: taxpayer | Section: Incomes | Form id: `employment-taxpayer`
- Component: `C:/us-tax/us-tax-ui/src/app/forms/form-employment-taxpayer.component.ts:81`
- Spouse copy: `employment-spouse` - Separate hand-copied file (form-employment-spouse.component.ts): 'Spouse wages' section title, 'your spouse / their' typed into every sentence, every control disabled by canEdit, the radios lose their element ids, and the section has no Clear button. Same layout defects as the family-head copy; expanded height 1,624 px vs 1,605. The dependent tab (employment-dependent) reuses the family-head file, so the child's screen still asks 'Did you receive any wages ...' (earlier finding IN-22).
- Purpose: Confirm the pay you got from jobs in 2026 and tell us about the few unusual kinds of pay that are not on a normal Form W-2.
- Who needs it: Anyone with a job - the most common income form (common). The questions below the first one apply to very few people (household workers without a W-2, people paid while in prison, chapter 11 debtors: rare to very rare).
- Proposed name: **Jobs (W-2)** - Check the W-2s you entered and tell us about any pay that is not on a W-2.
- Placement: stay - first item of Incomes. Absorb 'Missing or wrong W-2' entry point here; keep the separate Form 4852 screen as the place where the pay-stub figures are typed.

## Scores (1 poor - 5 good)

| Area | Score | Why |
|---|---|---|
| layout | 1 | Seen in employment-taxpayer.expanded.png: 0 px between a Yes/No row and the next question (8 of 11 gaps), 'Yes' / 'No' option text in pale grey that is nearly unreadable, a 943 px money box, and the Chapter 11 block outside the card with a label and the previous box sharing a line. |
| language | 2 | 'nonqualified deferred compensation plan or nongovernmental section 457 plan', 'debtor in a chapter 11 bankruptcy case', an error that says 'required to determine whether wages route through line 1a or 1b', the full form title repeated 14 times. |
| sections | 2 | One real section plus two sub-headings and one orphan section; four unrelated rare topics hang off the wages box. |
| flow | 2 | The common answer (confirm the W-2 wages) is never offered; the third thing on the page is the rarest money box; rare topics follow in no order of likelihood. |
| speed | 3 | Good: the gate is answered from the W-2. But two starred questions (missing W-2, household work) must still be clicked by every wage earner, plus incarceration and bankruptcy to feel finished. |
| relevance | 2 | Nothing after the gate is hidden: every employee sees deferred compensation, household work, incarceration and chapter 11. |
| consistency | 1 | Hand-built screen with its own spacing, label sizes (12.8 px in the box, 16 px black below it), a native date input and its own blue/amber boxes; differs from the list-driven screens and from its own second section. |

## Today

Title 'Employment income (E2E)' with a green pill 'Forms W-2 (Wage and Tax Statement) on file: 1' and a two-line intro. A box 'Your wages' asks whether you received wages; with a W-2 on file it is answered Yes for you with a green line saying why. Then, in the same box with no spacing between rows: missing W-2, a deferred-compensation amount box across the full width, household work (3 chained Yes/No), incarceration wages, and below the box an unstyled 'Chapter 11 bankruptcy' block in larger black text. The W-2 amounts themselves are not shown anywhere on the page.

| Section | Opens when | Questions | Remark |
|---|---|---|---|
| Your wages | always | 3 | Wages gate (auto-answered from W-2), missing W-2 (starred), and the deferred-compensation amount for every wage earner. |
| Household employee wages without a Form W-2 (Wage and Tax Statement) (sub-heading) | wages = Yes | 3 | Starred question for everyone; up to 3 chained Yes/No, then an employer list with 2 fields + up to 4 Yes/No per employer (list from code, not seen). |
| Incarceration wages (sub-heading) | wages = Yes | 2 | Asked of every wage earner; shows the W-2 box 1 amount in a green panel with 'Does this amount look correct?'. |
| Chapter 11 bankruptcy | wages = Yes | 5 | Outside the styled area: 16 px black labels, no card, native date box 993 px wide, a money box and the next label on one line. |

Counts: sections 2, questions default 6, questions all open 19, help icons 8, notes 5, words all open 420, height default px 935, height expanded px 1605, first question y px 375

## Findings

- **[High / defect / effort S]** The 'Chapter 11 bankruptcy' section renders outside the white card style: title and labels in 16 px black, no border, its Clear pill floating at the right, the date box 993 px wide, and 'Federal income tax withheld on those wages (the estate's share of Form W-2, box 2)' sitting on the same line as its own 181 px box at x = 997.
  - Evidence: employment-taxpayer.expanded.png y 1128-1400; metrics controls x=376/997; findings/visual_incomes.md VI-3
  - Recommendation: Move the block inside the form frame and behind the 'less common' list; one field per row at standard widths. (S1, S10, S15, S19)
- **[High / accessibility / effort S]** The words 'Yes' and 'No' beside each radio are pale grey on white and hard to read; the chosen option is shown only by a green ring.
  - Evidence: employment-taxpayer.expanded.png y 442, 490, 756, 804, 853, 959, 1095; findings/visual_incomes.md VI-4
  - Recommendation: Use the standard Yes/No control with full-contrast text. (S17, S22)
- **[Medium / layout / effort S]** No space between questions: the 'Yes No' row of one question touches the label of the next ('Are you missing one or more Forms W-2 ...' starts 0 px under the radios).
  - Evidence: employment-taxpayer.expanded.png y 442-462, 756-776, 804-824; visual_incomes.md VI-6
  - Recommendation: Apply the 20-24 px question gap and 32 px section gap. (S19)
- **[High / relevance / effort S]** Every wage earner is shown 'Pay from a nonqualified deferred compensation plan or nongovernmental section 457 plan included in Form W-2 (Wage and Tax Statement) box 1 when box 11 is blank (optional)' - a 943 px box with the hint 'It moves from Form 1040, line 1a to Schedule 1, line 8t'.
  - Evidence: screenshot y 588-682; component Q63 block
  - Recommendation: Move to 'Less common situations' as 'My W-2 pay includes a payout from a deferred pay plan and box 11 is empty'; drop the line numbers. (S6, S7, S14, S21)
- **[High / relevance / effort M]** 'Did you receive pay for household work (babysitter, nanny, caregiver/health aide, housekeeper, yard worker, etc.)? *' is required of every employee, and its error reads 'Please answer this question - required to determine whether wages route through line 1a or 1b.'
  - Evidence: screenshot y 708-760; template householdWork error
  - Recommendation: Make it one tick in the 'less common' list ('I was paid for work in someone's home and got no W-2'); never require a No from people it does not concern. (S6, S18, S23, S20)
- **[Medium / relevance / effort S]** 'Incarceration wages' and 'Chapter 11 bankruptcy' are asked of everyone with a job.
  - Evidence: screenshot y 905-1200
  - Recommendation: Both go into the closed 'less common' list. (S6, S7)
- **[High / prefill / effort M]** The page says 'Answered Yes based on 1 Form W-2 (Wage and Tax Statement) on file' but never shows which employer or how much; the only W-2 amount on the page appears in the incarceration panel ('From: Unnamed employer 1,000.00').
  - Evidence: screenshot y 407, 978-1040
  - Recommendation: Open with a statements block like Social Security benefits: one line per W-2 (employer, wages box 1, tax withheld box 2, link to open), a total, and 'Add another Form W-2'. (S5, S9, S13)
- **[Medium / speed / effort S]** 'Does this amount look correct?' Yes/No under the incarceration amount; No only tells the user to go and fix the W-2.
  - Evidence: screenshot y 1062-1100; template derived-amount-panel
  - Recommendation: Remove the question; show the amount with a 'change on the W-2' link. (S9, S26)
- **[Medium / language / effort M]** Three different 60-90 word notes appear when no W-2 is on file, depending on whether a Form 1099-NEC exists; each names two or three forms with their full titles ('Form 8919, Uncollected Social Security and Medicare Tax on Wages').
  - Evidence: template form4852-guidance / out-of-scope-warning blocks (from code, not seen)
  - Recommendation: One empty state: 'No Form W-2 yet.' with three buttons: Add a Form W-2 / My employer has not sent one / I was paid as a contractor. (S21, S5)
- **[Low / language / effort S]** 'Forms W-2 (Wage and Tax Statement)' is spelled out in full in the pill, the intro, the auto-answer line, two questions, a sub-heading, a hint and the incarceration question - 9 times in the first window.
  - Evidence: employment-taxpayer.expanded.png
  - Recommendation: Give the full name once (in the statements block); 'W-2' afterwards. (S14, S20)
- **[Medium / flow / effort S]** After 'missing W-2 = Yes' the blue box says 'Before continuing this form, add a Form 4852 (Substitute for Form W-2) for each missing W-2, then come back here. The wages you enter on Form 4852 will appear in the incarceration-wages section below if any of those wages were earned while incarcerated.'
  - Evidence: screenshot y 516-578
  - Recommendation: Offer the action as a button ('Enter the pay from my last pay stub'); drop the sentence about incarceration. (S21)
- **[Medium / sections / effort M]** Household work asks 'Did the person paying you control what you did and how you did it?', then 'Did every household employer give you a Form W-2 ...', then per employer 'Did this employer pay you as a contractor ...', 'Is this employer your spouse, your parent (you were under 21) or your child - or you were under 18 at any time in 2026 and a student?', 'Did this employer withhold federal income tax from your wages?' - a legal test spread over five questions.
  - Evidence: template household section (list from code, not seen)
  - Recommendation: Give household work its own small sub-flow opened from the 'less common' list; one employer card with plain questions; the family/student question split into two ticks. (S6, S11, S12)
- **[Low / validation / effort S]** Hint under the household W-2 question: 'For 2026, employers may not be required to issue a Form W-2 (Wage and Tax Statement) if wages were under $3000 (guidance only).' - no thousands separator and an unexplained '(guidance only)'.
  - Evidence: screenshot y 877
  - Recommendation: 'A household employer does not have to give you a W-2 if they paid you less than $3,000 in 2026.' (amount from reference data). (S20, S21)
- **[Low / consistency / effort S]** Native browser date box 'yyyy-mm-dd' for 'Date the chapter 11 case began'; money boxes show '0.00' with no $ sign while other screens use currency inputs.
  - Evidence: screenshot y 1250, 1313
  - Recommendation: Standard date (MM/DD/YYYY) and money fields. (S15, S16)
- **[High / other / effort S]** Dependent tab reuses this file with 'you' wording for the child's wages.
  - Evidence: findings/incomes.md IN-22; template labels are literal 'Did you ...'
  - Recommendation: Word by person: 'Did Maya receive ...'. (S20)

## Proposed form

1. **Your W-2s** - shown when: always
   - (when W-2s are on file - no question) list: employer, wages (box 1), federal tax withheld (box 2), 'open'; total line; 'Add another Form W-2'
   - (when none on file) Did you work as an employee in 2026? - Yes opens: Add a Form W-2 / My employer has not sent one / I was paid as a contractor (Form 1099-NEC)
   - _This is the whole form for most users: read, Save and continue. Total line: 'Wages so far: $52,000 - tax already paid: $6,100'._
2. **Anything unusual about your pay? (tick any that apply - closed list)** - shown when: wages exist
   - An employer has not sent me a W-2, or the W-2 is wrong
   - I was paid for work in someone's home and did not get a W-2
   - Some of my pay was for work while I was in prison or jail
   - My W-2 pay includes a payout from a deferred pay plan and box 11 is empty
   - I was in a chapter 11 bankruptcy case in 2026
   - _Each tick opens its block below; nothing is required when no tick is set. Ticks already implied by other data are pre-set (a Form 4852 on file; a saved amount)._
3. **Missing or wrong W-2** - shown when: tick 1
   - button: Enter pay from my last pay stub (opens the substitute W-2 form and returns here)
   - _Entries made there appear in the Step 1 list, marked 'from pay stub'._
4. **Work in someone's home without a W-2** - shown when: tick 2
   - Did the person who paid you decide what work you did and how you did it? (No = contractor pay: one line + button to Business income)
   - Per employer card: Who paid you? (name, optional)
   - How much did they pay you in 2026?
   - Did they give you a Form 1099 instead of a W-2?
   - If yes: how much of it was cash? (blank = all)
   - If yes: Who is this employer to you? (spouse / parent and I was under 21 / my child / none) and 'I was under 18 and a student'
   - If no: Did they take federal income tax out of your pay?
   - _Result line per card says where the pay goes in plain words ('Counted as wages. No extra tax.' / 'You owe your share of Social Security and Medicare tax on this - we added it.'). Total at the bottom._
5. **Pay while in prison or jail** - shown when: tick 3
   - Which of these were for that work? (tick list of the W-2s from Step 1; skipped when there is only one)
   - _Shows 'Counted: $1,000' - no 'does this look correct?'._
6. **Deferred pay plan payout** - shown when: tick 4
   - Payout from a deferred pay plan that is inside W-2 box 1 (only if box 11 is empty)
   - _Money field 160 px._
7. **Chapter 11 bankruptcy** - shown when: tick 5
   - Date the case began
   - Wages you earned after the case began
   - Federal income tax withheld from those wages
   - Explain how you split your income and tax withheld between you and the bankruptcy estate (sent with your return)
   - _Standard date and money fields, long text full column._

## Label rewrites

| Current | Proposed | Why |
|---|---|---|
| Employment income (E2E) | Pay from your job (Form W-2) | Plain title; person name goes in the frame. |
| Did you receive any wages (including household employee wages) during the tax year? * | Did you work as an employee in 2026? | Short; the household case is handled by its own tick. |
| Are you missing one or more Forms W-2 (Wage and Tax Statement) from your employers? * | An employer has not sent me a W-2, or the W-2 is wrong | A tick in the less-common list instead of a required Yes/No. |
| Pay from a nonqualified deferred compensation plan or nongovernmental section 457 plan included in Form W-2 (Wage and Tax Statement) box 1 when box 11 is blank (optional) | Payout from a deferred pay plan that is inside W-2 box 1 (only if box 11 is empty) | 33 words to 17; keeps the two conditions. |
| Did you receive pay for household work (babysitter, nanny, caregiver/health aide, housekeeper, yard worker, etc.)? * | I was paid for work in someone's home (babysitting, cleaning, caregiving, yard work) and did not get a W-2 | Combines the two facts that make the section relevant. |
| Did the person paying you control what you did and how you did it? | Did the person who paid you decide what work you did and how you did it? | Minor: 'control' reads oddly. |
| Household employers and wages not reported on a Form W-2 (Wage and Tax Statement) * | Who paid you, and how much? | A question, not a form caption. |
| Is this employer your spouse, your parent (you were under 21) or your child - or you were under 18 at any time in 2026 and a student? | Who is this employer to you? - My spouse / My parent, and I was under 21 / My child / None of these; and separately: 'I was under 18 during 2026 and a student' | Four conditions in one yes/no. |
| Was any of your Forms W-2 (Wage and Tax Statement) or Forms 4852 (Substitute for Form W-2) for wages earned while incarcerated? | Some of my pay was for work while I was in prison or jail | Plain; a tick. |
| Were you a debtor in a chapter 11 bankruptcy case during 2026? | I was in a chapter 11 bankruptcy case in 2026 | 'Debtor' is legal wording; a tick. |
| Wages on Form W-2 (Wage and Tax Statement) that belong to the bankruptcy estate (earned after the case began) | Wages you earned after the case began | Says what to enter. |
| How the income and withholding on Forms W-2 (Wage and Tax Statement) and Forms 1099 (information returns such as 1099-NEC) were allocated (for the attached statement) | Explain how you split your income and tax withheld between you and the bankruptcy estate (this is sent with your return) | Tells the user it is filed. |
| Please answer this question - required to determine whether wages route through line 1a or 1b. | Select Yes or No. | Removes routing talk. |

## Notes and help

| Current | Action | Proposed |
|---|---|---|
| Tell us about pay you received as an employee in 2026, including pay for household work like babysitting or housekeeping, and any wages you're missing a Form W-2 (Wage and Tax Statement) for. | shorten | Your pay from jobs in 2026. Most people only need to check the W-2s listed below. |
| Answered Yes based on 1 Form W-2 (Wage and Tax Statement) on file - change below if needed. | merge | Replaced by the statements block: 'You entered 1 Form W-2: Acme Corp - wages $52,000 - tax withheld $6,100'. |
| Before continuing this form, add a Form 4852 (Substitute for Form W-2) for each missing W-2, then come back here. The wages you enter on Form 4852 will appear in the incarceration-wages section below ... | shorten | Enter the pay from your last pay stub instead. [Enter pay without a W-2] |
| Only when the employer left box 11 blank - ask the employer for the amount. It moves from Form 1040, line 1a to Schedule 1, line 8t. | move to help | Help: 'Ask your employer for the amount. We report it as other income instead of wages.' |
| For 2026, employers may not be required to issue a Form W-2 (Wage and Tax Statement) if wages were under $3000 (guidance only). | shorten | A household employer does not have to give you a W-2 if they paid you less than $3,000. |
| Income earned after the case began is taxed to the estate and left off your return (self-employment tax excepted). Leave the estate's share of any Form 1099 (information return) income off those entries. | move to help | Note: 'Pay you earned after the case began is taxed to the bankruptcy estate, not to you.' Rest in help. |
| You have a Form 1099-NEC (Nonemployee Compensation) on file. Income on a 1099-NEC is contractor (self-employment) income - it is not wages from a Form W-2 ... | shorten | Your Form 1099-NEC is contractor pay, not wages. It goes on Business income. [Go to Business income] |

## Hide when not relevant

| What | Hide when | The app already knows from |
|---|---|---|
| Wages gate question | one or more Forms W-2 (or substitute W-2) are on file for this person | statement entries w-2 / form4852 matched by SSN (already used for the auto-answer) |
| Missing W-2, household work, incarceration, deferred pay, chapter 11 blocks | their tick in 'Anything unusual' is not set | this form |
| Incarceration source picker | only one W-2 / substitute on file (already coded) | statement count |
| Family / student question on a household employer | the employer did not pay as a contractor (already coded); also hide 'parent and under 21' and 'under 18 student' when the person's date of birth rules them out | Identification date of birth |
| 1099-NEC contractor notice | no Form 1099-NEC on file (already coded) | statement count |

## Ask once

| Question | Also asked on | Should live on |
|---|---|---|
| Missing W-2 / substitute W-2 | Applications > Missing or wrong W-2 or 1099-R (Form 4852) | the Form 4852 screen; Employment shows its entries in the W-2 list |
| Employer paid me as a contractor although I was an employee | Uncollected Social Security (Form 8919) screen | Uncollected Social Security; Employment links to it |
| Self-employed / contractor pay | Business income (Schedule C), Other incomes | Business income |
| Chapter 11 bankruptcy | not found elsewhere in this batch; check interest / dividend / business screens for estate questions | one household-level fact (Personal), read by income forms |

## Fill in for the user

| Field | From | How shown |
|---|---|---|
| Employer list with wages and tax withheld | Form W-2 statements (box 1, box 2, employer name) | read-only rows with 'open' links and a total |
| Tick 'employer has not sent a W-2' | a Form 4852 entry on file | pre-ticked, row marked 'from pay stub' |
| Deferred pay amount | W-2 box 11 when present (then the question is not needed at all) | not asked; help says box 11 was used |
| Under 18 / under 21 | date of birth on Identification | options that cannot apply are not offered |

## Input speed

- Typical user: One job, one Form W-2 already entered (the commonest filer).
- Today: 0 typed; 2 required clicks (missing W-2 = No, household work = No) plus usually 2 more (incarceration No, chapter 11 No) to leave nothing blank; reads about 250 words; 1.2 screens at 1440x900 (estimate).
- After: 0 typed, 0 clicks besides Save and continue; reads the W-2 line and the five-item list; fits one window (estimate).
- Biggest saving: Turning four always-asked Yes/No topics into one optional tick list, and showing the W-2 amounts so the screen confirms something.

## Quick wins

- Fix the Chapter 11 block (inside the card, standard labels and widths).
- Give Yes/No option text full contrast and add the standard gaps between questions.
- Remove 'Does this amount look correct?'.
- Replace the line 1a/1b error text with 'Select Yes or No.'.
- Format the $3,000 hint and drop '(guidance only)'.
- Word the dependent copy with the child's name.

## Bigger changes

- Open with a W-2 statements block (employer, wages, withholding, total) instead of a gate.
- Replace the four always-open rare topics with one 'Anything unusual about your pay?' tick list.
- Rebuild household work as an item-card sub-flow with a plain result line per employer.
- Retire the spouse file; one component for you / spouse / child.

## Questions for the owner

- May 'missing W-2' and 'household work' stop being required answers (blank = No) once they are ticks?
- Should strike pay and foreign-employer pay from 'Other earned income' join this tick list (earlier finding IN-4)?
- Should the W-2 list here allow adding a W-2 directly, or always send the user to Statements?

## Possible defects

- Chapter 11 section sits outside the styled form area (unstyled labels, field and next label on one line).
- 'Yes' / 'No' option labels render in very pale grey on this screen (contrast far below 4.5:1 by eye; not measured).
- Incarceration panel shows 'From: Unnamed employer' when the W-2 has no employer name - should fall back to 'Form W-2 #1' and prompt to complete the statement.
- '$3000' rendered without a thousands separator.
- Dependent copy asks the child's questions as 'you'.

## Suggestions for the standard

- Add a standard 'statements block' (list of the statements feeding this form with key amounts, total, open and add links) as the required opening of every statement-driven form.
- Add a standard 'Anything unusual? tick any that apply' pattern as the concrete form of S6's 'less common situations'.
- State that a required star may not be put on a question whose common answer is No.

## Tax wording to verify

- Household pay without a W-2 goes on a different Form 1040 line than W-2 wages; rewording must keep the two facts (household work AND no W-2) that route it.
- The 'control' question is the common-law employee test; 'decide what work you did and how' should be checked against Publication 926 wording.
- The family / student exception has exact age limits (parent's child under 21; under 18 and a student) - splitting it into options must keep each limit.
- Deferred pay: applies to nonqualified deferred compensation and nongovernmental section 457 plans only; 'deferred pay plan' needs the precise names in help.
- Chapter 11: only individual chapter 11 cases; wages after the case began belong to the estate.

## Not checked

- Household employer list rows, the no-W-2 empty states and the multi-W-2 incarceration picker were read from code; the capture had one W-2 and no employer rows.
- Help modal texts (data/employment-help.ts, about 2,200 words in the file) not read in full.
- Contrast of the Yes/No text not measured, judged from the screenshot.
- Keyboard order and behaviour not tested.

