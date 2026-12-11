# Education credits (Form 8863)

- Tab: taxpayer | Section: Deductions | Form id: `education-credits-taxpayer`
- Component: `us-tax-ui/src/app/forms/form-education-credits.component.ts:100 (template 100-471; help in data/education-credits-help.ts; helpers in utils/education-credits-screen.ts)`
- Spouse copy: `education-credits-spouse` - Same component. On a joint return it is a 'supplement': section title 'Your spouse's students', gate 'Did your spouse pay for students in 2026 that aren't on <name>'s Education credits screen?', then only student cards; the Forms 1098-T, who-can-claim, no-1098-T, refundable-part and denied-before sections stay on the family head's copy. On a married-filing-separately return it shows only one amber line. When the spouse files her own head-of-household return it shows the full set. The split forces a couple to decide which screen a child 'belongs' to - a question the IRS form never asks.
- Purpose: Tell us who went to college (or took courses) in 2026 and what you paid, so we can work out the tuition tax credit - up to $2,500 per student.
- Who needs it: Anyone who paid college or course tuition in 2026 for themselves, a spouse or a dependent child - common (the 14th of 33 items in Deductions today). Not for married-filing-separately returns, or people claimed as a dependent by someone else.
- Proposed name: **College and course tuition** - Who studied in 2026 and what you paid - worth up to $2,500 per student.
- Placement: stay, but move into a 'Family and education' group near the top of Deductions and Credits; rename without the form number - it is one of the few credits ordinary filers use.

## Scores (1 poor - 5 good)

| Area | Score | Why |
|---|---|---|
| layout | 2 | Full-width 993 px boxes (S2); three equal 298 px columns regardless of content (ZIP, EIN and a school name are all 298 px, S15); the help icon of each yes/no sits 900 px to the right of its question at x=1336; text inputs are borderless grey while selects are white with a border, so typed boxes look disabled (S16); 'School 3' has its Remove pill dropped on its own line under the heading; Save is not sticky on a 5-screen page (S4). |
| language | 3 | Questions are mostly short and in the second person, and help is written from the IRS instructions. But the gate asks about a decision ('Are you claiming...') instead of a fact, 'Credit', 'Why', 'The refundable part', 'box 7 checked', 'Employer identification number (EIN)' for a school and 'Qualified education expenses' need tax knowledge, and the intro quotes a form number. |
| sections | 3 | The student card is the right unit, but a one-question card opens the page, a second one-question card ('Forms 1098-T') follows, and each student card mixes person, money, school address and eligibility with only thin h5 headings. |
| flow | 2 | The user must choose the credit type before the questions that decide which credit is allowed; the address (the least valuable typing) comes before the eligibility questions; a statement-confirmation card comes before any student exists. |
| speed | 2 | A parent with one student and a Form 1098-T on file still picks a person, picks a credit, types 2 amounts, checks 6 school boxes and answers about 8 yes/no - the amounts and school are all on the statement. Without a matching statement the school block is 7 boxes typed by hand. |
| relevance | 3 | Good work already: married-filing-separately, dependent filers, ITIN holders, age-based refund questions and add-backs are all worked out from other screens. Still shown when not needed: 'Credit denied before' for lifetime-learning-only claims, the Form 1098-T questions when the statement is on file, the prior-year box 7 question for everyone, the foreign-income note. |
| consistency | 3 | Uses the shared page frame, section-clear, save-partial bar and the 'Still to answer' message like its siblings. Differs in: private 3-column row class (ec-row), private note classes with three grey/amber styles, the same help topic ('institution') behind 9 icons per school, two different ways to add a school (a yes/no for the second, a button for the third). |

## Today

The page opens with a two-line intro that already quotes dollar limits and 'figured on Form 8863', then one boxed question 'Are you claiming an education credit for college or other higher education paid in 2026?' (first question at y=346, fine). Answering Yes opens a 'Forms 1098-T' box that says 'on file: 0' and asks the user to confirm every Form 1098-T is entered, then one large 'Student 1' card: who, credit type, two amounts, then school name, EIN, 'outside the United States?', 4-5 address boxes and two Form 1098-T yes/no questions per school, a second-school yes/no, and (for the American opportunity credit) four more yes/no questions. With two students and three schools the captured page is 4,226 px (5.2 screens) with 66 controls and 67 help icons. A 'Credit denied before' box closes the page; Reset and a pale Save sit at the very bottom, not sticky.

| Section | Opens when | Questions | Remark |
|---|---|---|---|
| Education credits (married filing separately variant) | filing status is Married filing separately (from Filing status) | 0 | One amber sentence with a link to Filing status. Good relevance rule; from code, not seen. |
| Education credits | always | 1 | A card holding a single yes/no with a Clear button (S10). After Yes it also carries a one-line note about foreign / US-territory income that concerns almost nobody. |
| Forms 1098-T | gate = Yes | 1 | Shows 'Forms 1098-T (Tuition Statement) on file: 0' then asks 'Have you entered every Form 1098-T the students got for 2026?'. A whole card for a confirmation; Yes is accepted with 0 on file. |
| Who can claim the credit | Standard deduction says someone can claim you, or you have an ITIN (from Identification) | 2 | Correctly hidden for most people; reuses the Standard deduction answer with a link (good, S8). From code, not seen. |
| Student N (repeated) | gate = Yes; one card is added automatically | 30 | Up to about 30 controls per student with two schools (17 with one US school and the American opportunity credit). Titles become 'Student - First Last' once a person is picked. Sub-headings 'School', 'Second school', 'School 3', 'American opportunity credit'. |
| Students without a Form 1098-T | a student answered No to Form 1098-T at every school | 1 | One yes/no about 'the IRS exceptions', which are only explained in help. From code, not seen. |
| The refundable part | a student has the American opportunity credit, the return is not joint and the filer is under 24 (date of birth from Identification) | 2 | Well hidden for most; the title means nothing to a non-expert. From code, not seen. |
| Credit denied before | gate = Yes (always, even when only the lifetime learning credit is claimed) | 4 | Asks about the American opportunity credit only; same facts are asked again on Earned income credit and Credits after disallowance. |

Counts: sections 5, questions default 1, questions all open 66, help icons 67, notes 5, words all open 577, height default px 856, height expanded px 4226, first question y px 346

## Findings

- **[High / speed / effort M]** The school block is typed by hand per student: 'Name', 'Employer identification number (EIN)', 'Is the school outside the United States?', 'Street address', 'City', 'State', 'ZIP code' - although the same seven facts are on the Form 1098-T the user is told to enter first. It is filled in only when the statement's student SSN or name matches the picked person, and then every box is still shown.
  - Evidence: form-education-credits.component.ts:236-282, fillFrom1098T :784-798; education-credits-taxpayer.expanded.t1.png y=970-1250
  - Recommendation: Let the user pick the school from the Forms 1098-T on file ('Which school? - <school from statement> / A school not listed'). Show the picked school as one read-only summary line with 'change'; show the seven boxes only for 'A school not listed'. (S9, S26, S8)
- **[High / flow / effort M]** The user must choose 'Credit' (American opportunity credit / Lifetime learning credit) from a dropdown before the four questions that decide whether the first is allowed; if an answer bars it, an amber line appears with a button 'Use the lifetime learning credit'. A non-expert cannot make this choice; the help itself says 'When a student qualifies for both, the American opportunity credit is always the larger'.
  - Evidence: form-education-credits.component.ts:216-224, 339-349; help creditTypeRequested
  - Recommendation: Ask the four plain eligibility questions first, then state the result ('<Name> qualifies for the American opportunity credit - up to $2,500') with a small 'use the other credit instead' link. Keep the dropdown only as that override. (S11, S26, S13)
- **[High / layout / effort M]** A captured page of 4,226 px (5.2 screens) for two students; Student 1 alone is 1,730 px. All cards stay fully open; nothing collapses to a summary, and Save is at the very bottom (position static).
  - Evidence: metrics education-credits-taxpayer.expanded.json: mainScrollHeight 4226, section 'Student 1' h=1730, actionsBar position static
  - Recommendation: Collapse a finished student to one line ('Maya Lee - American opportunity credit - $4,000 paid - State University') with Edit; keep only the student being edited open. Sticky Save bar. (S12, S4)
- **[High / language / effort S]** The gate asks for a decision: 'Are you claiming an education credit for college or other higher education paid in 2026?'. A user does not know yet whether they are 'claiming' anything.
  - Evidence: form-education-credits.component.ts:586; education-credits-taxpayer.default.t1.png
  - Recommendation: Ask the fact: 'Did you pay college or course tuition in 2026 - for yourself, your spouse or a child you support?'. When a Form 1098-T is on file, skip the question and say 'We found a tuition statement from <school>'. (S5, S20)
- **[Medium / relevance / effort M]** 'Forms 1098-T (Tuition Statement) on file: 0' followed by 'Have you entered every Form 1098-T the students got for 2026?' - a whole card for a confirmation, shown before any student exists, and a Yes is accepted while the count is 0.
  - Evidence: form-education-credits.component.ts:142-152; expanded.t1.png y=533-695
  - Recommendation: Replace the card with a statement list at the top of the form ('Tuition statements we have: <school> for <student> - Add another'). Ask nothing; warn only when a student has no statement. (S5, S9, S10)
- **[Medium / relevance / effort M]** Two yes/no questions per school that the app can mostly answer: 'Did the student get a 2026 Form 1098-T from this school?' (shown even when the school came from that statement) and 'Did the student get a 2025 Form 1098-T from this school with box 7 checked?'.
  - Evidence: form-education-credits.component.ts:280-281, 332-333; expanded.t2.png
  - Recommendation: Answer the first from the statement on file and show it as a fact. Reword the second in plain words and offer the prior-year answer from last year's return when it was prepared here. (S5, S8, S20)
- **[Medium / relevance / effort S]** 'Credit denied before' ('Has the IRS ever denied or reduced your American opportunity credit?') is shown to everyone who answers Yes to the gate, including someone claiming only the lifetime learning credit, to which the rule does not apply.
  - Evidence: form-education-credits.component.ts:391-422; help aotcPreviouslyDenied ('The lifetime learning credit isn't affected')
  - Recommendation: Show it only when at least one student gets the American opportunity credit, and put it inside 'Less common situations', closed by default. (S6, S7)
- **[Medium / speed / effort M]** The statement amounts are echoed as a grey sentence under the amount boxes ('Form 1098-T from the school: box 1 $x, box 5 $y') but the two amount boxes start empty.
  - Evidence: form-education-credits.component.ts:225-234
  - Recommendation: Show the statement amounts beside the boxes as a starting value the user confirms or changes ('Your statement shows $9,500 billed. How much did you actually pay in 2026?'). Do not silently copy - see tax cautions. (S9, S26)
- **[Medium / layout / effort S]** Each yes/no question spans the whole 943 px box with its help icon at the far right edge (x=1336), while the radios are at the far left - the eye has to travel the full width, and at a glance the icons look like a separate column.
  - Evidence: expanded.t2.png; controls w=943 in metrics
  - Recommendation: Put the help icon directly after the question text; cap the reading column at about 800 px. (S2, S14)
- **[Medium / layout / effort M]** Every text box is 298 px: a ZIP code, an EIN, a year ('YYYY'), a school name and a street address all get the same width, in three equal columns. Text inputs are grey with no border; dropdowns are white with a border.
  - Evidence: metrics distinct.controlWidths 298 x45; controlHeights 41 x35 and 39 x10; expanded.t1.png
  - Recommendation: Width by content (ZIP 96, EIN 160, year 96, name and street full column); one input look for text, number and select. (S15, S16)
- **[Low / defect / effort S]** 'School 3': the red 'Remove' pill sits on its own line under the heading, left-aligned, instead of at the right of the heading like 'Student 1 - Clear / Remove'.
  - Evidence: expanded.t2.png y=669-698; .school-head has no style in the component (styles :472-492)
  - Recommendation: Use the same header row as the student card for every repeated item. (S12)
- **[Medium / sections / effort S]** Two different ways to add a school: a yes/no 'Did the student attend a second school in 2026?' for school 2, then a button 'Add another school' for school 3 onward, plus the note 'Form 8863 has room for two schools; the IRS asks for an additional page 2, completed only through line 22, for the others.'
  - Evidence: form-education-credits.component.ts:283-337
  - Recommendation: One 'Add another school' link for every extra school; drop the yes/no; move the page-2 sentence to help (it does not change what the user enters). (S12, S21)
- **[Medium / accessibility / effort S]** 67 help icons on the captured page; 9 per school open the same popup ('The school (line 22)'), including on 'City', 'State' and 'ZIP code'. Each is a keyboard stop, so tabbing through one school costs 9 extra stops. The radio group's label points at a div id, not an input.
  - Evidence: metrics help.iconCount 67; template :241-277 all use help 'institution'; :435-438
  - Recommendation: One help icon per sub-group heading ('School'); none on self-explaining fields. Make the yes/no a real fieldset with a legend. (S21, S25, S17)
- **[Low / language / effort S]** The intro reads: '...The American opportunity credit (up to $2,500 a student) or the lifetime learning credit (up to $2,000 a return) is figured on Form 8863 (Education Credits).' - two credit names and a form number before the first question.
  - Evidence: data/education-credits-help.ts educationCreditsSubtitle; default.t1.png y=262-300
  - Recommendation: One sentence: 'If you paid college or course tuition in 2026, you may get up to $2,500 back per student. Have the tuition statement (Form 1098-T) from the school ready.' (S1, S20, S21)
- **[Medium / validation / effort M]** Many amber one-line verdicts can appear inside a student card ('No education credit is allowed for this student...', 'The tax-free assistance is more than the expenses...', 'No credit is allowed for a student without a Form 1098-T.') in the same small amber text as hints; nothing at the top of the card says the student is out, and the rest of the card stays open.
  - Evidence: form-education-credits.component.ts:162-170, 205-214, 228-230, 345-348, 365, 388
  - Recommendation: When a student cannot get any credit, show one clear result line at the top of the card and collapse the remaining questions; when only the credit type changes, state the result in the result line. (S13, S23)
- **[Medium / other / effort M]** Nothing on the screen says what the user gets. After all the typing there is no 'Estimated credit' line; the only feedback is 'Saved' or 'Saved. Still to answer: for student 1: who the student is, the credit, the expenses, the school's name and address...'.
  - Evidence: form-education-credits.component.ts:984-985
  - Recommendation: Add a result line per student and a total ('Estimated credit: $2,500, of which up to $1,000 can be refunded'), labelled as an estimate until the return is computed. (S13, S24)
- **[Medium / consistency / effort L]** On a joint return the couple's students are split over two screens (family head's and spouse's) and the spouse must answer 'Did your spouse pay for students in 2026 that aren't on <name>'s Education credits screen?'. A joint return has one Form 8863; who paid does not matter.
  - Evidence: form-education-credits.component.ts:561-587; deductions.md finding on spouse supplements
  - Recommendation: One household list of students on a joint return, reachable from either tab; keep a separate copy only when the spouse files her own return. (S8, S7)
- **[Low / language / effort S]** Remove confirmation says 'Remove this student? This will delete the data in this section and cannot be undone.' and the missing-answers message uses internal shorthand ('the Form 1098-T questions for the school').
  - Evidence: form-education-credits.component.ts:831, 874
  - Recommendation: Name the person ('Remove Maya Lee from Education credits?') and offer Undo instead of 'cannot be undone'. (S24)

## Proposed form

1. **Did you pay tuition? (no card - the opening question)** - shown when: No Form 1098-T is on file and the return is not married filing separately. With a statement on file the question is skipped and the form opens on step 2 with a line 'We found a tuition statement from <school> for <student>'.
   - Did you pay college or course tuition in 2026 - for yourself, your spouse or a child you support? (Yes / No)
   - _Married filing separately: one sentence and a link to Filing status, as today. Claimed as a dependent by someone else (from Standard or itemized deductions): 'Will that person claim you for 2026?' asked here; Yes ends the form._
2. **Students** - shown when: step 1 = Yes or a statement is on file
   - Who was the student? (pick from you / your spouse / each dependent by name; SSN shown masked, read-only)
   - Which school? (pick from tuition statements on file, or 'A school not listed')
   - How much tuition and required fees did you pay for <name> in 2026? (statement amount shown as a hint)
   - Scholarships, grants or employer help received for <name> in 2026 (statement box 5 shown as a hint)
   - _One card per student, titled with the name; finished cards collapse to a summary line with Edit / Remove. A student is suggested automatically for each Form 1098-T on file. 'Add another student' at the bottom. One household list on a joint return._
3. **About <name>'s studies (sub-group inside the student card)** - shown when: after the amounts are entered
   - In 2026, was <name> studying at least half time toward a degree or certificate, for at least one term? (prefilled Yes when statement box 8 is ticked)
   - Before 2026 began, had <name> already finished 4 years of college?
   - Has this credit already been claimed for <name> in 4 earlier tax years?
   - Has <name> ever been convicted of a felony for possessing or selling drugs?
   - _After the fourth answer show the result: '<Name> qualifies for the American opportunity credit (up to $2,500)' or 'for the lifetime learning credit (up to $2,000 for the whole return)', with a 'use the other credit' link. The dropdown 'Credit' disappears from the main path._
4. **School details (sub-group, only when needed)** - shown when: the school is 'A school not listed', or the statement lacks the tax ID
   - School name
   - School's tax ID number (EIN) - required only for the larger credit
   - Is the school outside the United States?
   - Street address, City, State, ZIP code (or Country, Province, Postal code)
   - Did last year's (2025) tuition statement from this school have box 7 ticked?
   - _'Add another school' link for a second or third school. For a school with no statement: 'Is that because the school did not have to send one, or you asked after January 31 and have not received it?' asked right here, per student, instead of a separate section._
5. **Result** - shown when: at least one complete student
   - _Running line: 'Estimated credit: $2,500 (up to $1,000 of it can be refunded)'. Income-limit warning here if income is known to be over the limit._
6. **Less common situations (closed disclosure)** - shown when: a student gets the American opportunity credit
   - If you were under 24 at the end of 2026 and not filing jointly: Was your earned income less than half of your support? / Were you a full-time student ...? / Was at least one of your parents alive at the end of 2026? (opened automatically from the date of birth)
   - Has the IRS ever reduced or denied this credit for you? - Reason the IRS gave / Year of the IRS final decision / Has the IRS allowed the credit since then?
   - Your ITIN: was it issued by the due date of your return? (only for an ITIN holder on a joint return)
   - _The under-24 block opens by itself when it applies; the denied-before answers are shared with Earned income credit and Credits after disallowance._

## Label rewrites

| Current | Proposed | Why |
|---|---|---|
| Are you claiming an education credit for college or other higher education paid in 2026? | Did you pay college or course tuition in 2026 - for yourself, your spouse or a child you support? | A fact the user knows, not a tax decision. |
| Have you entered every Form 1098-T the students got for 2026? | (remove - show the list of tuition statements on file with 'Add another') | The app can show what it has; a confirmation adds a click and no information. |
| Credit | Which credit (we suggest one after the questions below) | A bare noun with two unfamiliar choices. |
| Qualified education expenses paid in 2026 | Tuition and required fees you paid in 2026 (do not count room, board or travel) | 'Qualified' needs the help popup to decode. |
| Tax-free scholarships, grants and other assistance | Scholarships, grants or employer help received for this student in 2026 (not loans) | 'Tax-free' is a judgement the user cannot make; help can cover the taxable-scholarship choice. |
| Employer identification number (EIN) | School's tax ID number (EIN) - on Form 1098-T, top left | A school is not the student's employer; says where to find it. |
| Did the student get a 2025 Form 1098-T from this school with box 7 checked? | Did last year's (2025) tuition statement from this school have box 7 ticked? (Box 7 means it included tuition for a term starting January-March 2026.) | 'Box 7 checked' is meaningless without the form in hand. |
| Did the student attend a second school in 2026? | (replace with a link: Add another school) | One way to add repeated items. |
| Has the American opportunity credit been claimed for this student for 4 years before 2026? | Has this credit already been claimed for <name> in 4 earlier tax years (by you or anyone else)? | Clarifies 'by anyone' and reads naturally. |
| Had the student completed the first 4 years of college before 2026? | Before 2026 began, had <name> already finished 4 years of college? | Use the name; simpler tense. |
| Was the student enrolled at least half time in a degree or credential program for an academic period in 2026? | In 2026, was <name> studying at least half time toward a degree or certificate, for at least one term? | Shorter; 'term' for 'academic period'. |
| The refundable part | Can part of this credit be paid to you as a refund? | Section title that says what it decides. |
| Why | Reason the IRS gave | A one-word label next to a dropdown containing 'Fraud'. |
| For each student without a 2026 Form 1098-T, does one of the IRS exceptions apply? | <Name> has no tuition statement. Is that because the school did not have to send one, or because you asked for it after January 31 and still have not received it? | Puts the two exceptions in the question instead of in help. |
| Credit denied before | If the IRS reduced or denied this credit in an earlier year | Reads as a condition, belongs under 'Less common situations'. |

## Notes and help

| Current | Action | Proposed |
|---|---|---|
| If you paid for college or other higher education in 2026 for yourself, your spouse or a dependent, enter each student here. The American opportunity credit (up to $2,500 a student) or the lifetime learning credit (up to $2,000 a return) is figured on Form 8863 (Education Credits). | shorten | If you paid college or course tuition in 2026, you may get up to $2,500 back per student. Have the school's tuition statement (Form 1098-T) ready. |
| Income excluded on Foreign income or Income earned in a US territory is added to your income for the credit's income limit. | move to help | Show only when one of those two screens has an excluded amount: 'We add the $x you excluded as foreign income when checking the income limit.' |
| Forms 1098-T (Tuition Statement) on file: 0 | merge | Tuition statements we have: none yet - Add a Form 1098-T. (A list of school and student names when there are some.) |
| Form 8863 has room for two schools; the IRS asks for an additional page 2, completed only through line 22, for the others. | cut |  |
| Filled in from the Form 1098-T. Check it. | keep | From the tuition statement on file - change. |
| Form 8862 (Information To Claim Certain Credits After Disallowance) is filled in on Credits after disallowance. | shorten | You will need one more short form - go to Credits after disallowance. |
| You were 21 at the end of 2026 (from your date of birth on Identification), so the refundable part of the American opportunity credit depends on these answers. | shorten | Because you were under 24 at the end of 2026, two more answers decide whether part of the credit can be refunded. |
| Help 'Qualified education expenses' (about 150 words, three paragraphs) | shorten | Count tuition and fees the school required, paid in 2026. For the larger credit also count required books and supplies, wherever bought. Do not count room, board, insurance, health fees or travel. Example: $9,000 tuition + $400 books = $9,400. |
| Help 'The school (line 22)' used on 9 fields per school | merge | One help on the 'School' heading: 'Use the school's name, address and tax ID exactly as printed on Form 1098-T. No statement? The school's bursar office can give you the tax ID.' |

## Hide when not relevant

| What | Hide when | The app already knows from |
|---|---|---|
| Whole form (show one sentence) | filing status is Married filing separately | Filing status (already done, :111-117) |
| Opening yes/no | a Form 1098-T is on file for this return | Statements: 1098-t entries (already loaded, :717-722) |
| 'Did the student get a 2026 Form 1098-T from this school?' | the school was picked from a Form 1098-T on file | 1098-t statement matched by student SSN / name (match1098T :770) |
| School name / EIN / address boxes | the school comes from a statement that carries them | 1098-t filerName, filerEIN, filer address |
| 'Credit denied before' | no student has the American opportunity credit | creditTypeRequested on the student rows |
| Foreign / US-territory income note | neither Foreign income nor Income earned in a US territory has an excluded amount | personal forms foreign-earned-income-*, possession-residence-exclusion-* |
| The four American opportunity questions | the student is clearly not eligible already (statement box 9 'graduate student' ticked - verify the field exists) or the user chose the lifetime learning credit | 1098-t statement; creditTypeRequested |
| 'The refundable part' | joint return, or filer aged 24 or more (already done) | Filing status, Identification date of birth |
| 'Who can claim the credit' | nobody can claim the filer and the filer has an SSN (already done) | Standard or itemized deductions (someoneCanClaimYou), Identification SSN |
| Spouse copy of the form | joint return (use one household list) | Filing status |

## Ask once

| Question | Also asked on | Should live on |
|---|---|---|
| Has the IRS ever denied or reduced your American opportunity credit? / Why / Year of the IRS final decision / allowed since Form 8862 | Earned income credit ('Did the IRS reduce or deny your earned income credit...'), Credits after disallowance (form8862), Child Tax Credit settings | Credits after disallowance (one screen, one row per credit); the credit screens show the answer with a link |
| School name, EIN and address | Form 1098-T statement | Form 1098-T statement |
| Will that person claim you as a dependent on their 2026 return? | Standard or itemized deductions asks 'someone can claim you' | Standard or itemized deductions (ask the follow-up there once; several credits need it) |
| Was <name> a full-time student in 2026? | Dependents / Earned income credit child rows ('student under 24') | Dependents |

## Fill in for the user

| Field | From | How shown |
|---|---|---|
| Student (person, name, SSN) | Form 1098-T student SSN matched to Identification / Dependents | A suggested student card per statement: 'Maya Lee - from the tuition statement' |
| School name, EIN, address | Form 1098-T filer block (already copied into blanks) | One read-only line with 'change' |
| Tuition paid | Form 1098-T box 1 | Hint under the box: 'Statement shows $9,500' with a 'use this' button; never silently |
| Scholarships and grants | Form 1098-T box 5 | Same hint pattern |
| At least half time | Form 1098-T box 8 | Pre-answered Yes with 'from the tuition statement' |
| Prior-year box 7 answer; years the credit was already claimed | Last year's return when prepared in TaxBeans (not available from the uploaded prior-year Form 1040 - verify) | Pre-answered with 'from your 2025 return' |

## Input speed

- Typical user: A parent with one child at one US college and a Form 1098-T already entered
- Today: Estimate: 1 gate click, 1 confirmation click, 2 dropdown picks, 2 amounts typed, 6 prefilled school boxes to check, 8 yes/no clicks (2 school, 1 second school, 4 eligibility, 1 denied-before) - about 14 clicks, 2 typed fields, 2.5 screens scrolled
- After: Estimate: confirm the suggested student and school (1-2 clicks), 2 amounts confirmed or typed, 3-4 yes/no - about 6 clicks, 2 typed fields, 1 screen
- Biggest saving: School picked from the statement instead of 7 boxes and 2 statement questions; the credit type chosen by the app.

## Quick wins

- Reword the gate to the fact question; shorten the intro to one sentence.
- Hide 'Credit denied before' unless a student has the American opportunity credit.
- Hide the foreign-income note unless an exclusion exists.
- One help icon per school block instead of nine; put yes/no help icons next to the question text.
- Fix the 'School 3' Remove pill position.
- Replace 'Did the student attend a second school' with the 'Add another school' button.

## Bigger changes

- School picker fed by Forms 1098-T on file; school boxes only for an unlisted school.
- Eligibility questions first, credit type decided by the app with an override.
- Collapsible student cards with a summary line, a result line and a sticky Save bar.
- One household student list on a joint return instead of the spouse 'supplement' screen.
- One owner for 'credit denied before' answers across Education, Earned income credit and Credits after disallowance.

## Questions for the owner

- May the app choose the credit type for the user (American opportunity when allowed, otherwise lifetime learning) with an override? Example: Maya is a second-year student - the app would pick the $2,500 credit without asking.
- May the amounts start from the Form 1098-T boxes as a visible suggestion? The IRS says box 1 can differ from what was really paid, so the user must still confirm.
- On a joint return, can the spouse's 'supplement' screen be dropped in favour of one list of students?

## Possible defects

- 'School 3' header: Remove button renders under the heading, not in a header row (.school-head has no CSS in this component).
- 'Have you entered every Form 1098-T...' accepts Yes while 'on file: 0' with no warning (from code :147-151).
- The yes/no label's 'for' points at the radiogroup div id, so clicking the question text does nothing and the group has no accessible name link (:435-438).
- Code comment at :796 says 'Box 7 is not copied: the line 22 question is about the 2024 form, and this is the 2025 one' - years are stale for tax year 2026 (comment only).
- Field key 'studentCompletedFirstFourYearsBefore2025Line25' carries a year in its name while the label uses 2026 (name only; behaviour not checked).

## Suggestions for the standard

- A rule for 'pick from statements on file' (school, lender, employer): chooser first, typed boxes only for 'not listed'.
- A rule for decisions the app can make (which credit, which method): the app proposes, the user may override - never a bare dropdown.
- A rule for verdict lines: when a card's subject is ruled out, one result line at the top of the card and the rest collapses.
- Help icons: at most one per sub-group; never on City / State / ZIP.

## Tax wording to verify

- Form 1098-T box 1 is not the amount to enter: the IRS uses amounts actually paid in 2026 less tax-free assistance. Any prefill must be a suggestion the user confirms.
- Auto-choosing the credit: the taxpayer may prefer the lifetime learning credit in rare cases (for example to save one of the 4 American opportunity years). Keep an override.
- 'Tax-free' scholarships: a student may choose to treat a scholarship as taxable to increase the credit. The plain label must not rule that out - keep it in help.
- The no-Form-1098-T exceptions are narrower than my one-line rewrite: the IRS also requires that the filer otherwise qualifies and can show enrollment and payment. Keep the full text in help.
- The SSN rule for 2026 ('valid for employment') is taken from the app's own help text; I did not check it against the IRS 2026 instructions.
- 'Convicted of a felony for possessing or selling drugs' must keep 'federal or state felony ... controlled substance ... before the end of 2026' in help.

## Not checked

- Married-filing-separately, dependent-filer, ITIN, no-1098-T and refundable-part sections: from code, not seen (the capture account had none of those facts).
- A student card with a person picked and the American opportunity questions open: from code, not seen (the capture left 'Who' and 'Credit' unselected).
- The 1098-T prefill in action; the help popup rendering; keyboard order live.
- The intake spec yamls/8863-education-credits-*.yaml was not compared line by line.
- Word count is an estimate from the measured 3,233 characters.

