# Dependent

- Tab: dependent | Section: Personal (dependent tab) | Form id: `dependent`
- Component: `us-tax-ui/src/app/forms/form-dependent.component.ts:66 (template 66-437; reveal rules 506-604)`
- Purpose: Tells the app who the dependent is and how they lived with you, so it can work out whether you can claim them and which credit they bring.
- Who needs it: Everyone who has added a dependent - common. The lower part (Trump account, own return, 2025 figures) is for few: occasional to rare.
- Proposed name: **About <name>** - Who Sample is and how Sample lived with you - we work out whether you can claim Sample and which credit you get.
- Placement: stay under Personal on the dependent's tab, renamed 'About <name>'; split out 'Trump account' and '<name>'s own tax return' into their own screens - three unrelated jobs share one page today.

## Scores (1 poor - 5 good)

| Area | Score | Why |
|---|---|---|
| layout | 2 | Full-width card, uniform 298 px boxes, far-right help icons, 2.8 windows tall; one gap of 24 px among 48 px gaps. |
| language | 2 | The name is used well ('Was Sample ...'), but section titles are IRS test names and several labels carry form numbers; two citizenship questions are nearly identical. |
| sections | 2 | 8-11 cards, three with a single Yes/No, and three unrelated jobs on one page (the dependent's facts, a Trump account, starting a second tax return). |
| flow | 2 | Deciding facts are not first, the result is near the bottom, and the page ends in a button that creates another return. |
| speed | 2 | A returning user who only needs to confirm sees all 18 questions again; no collapsed summary. |
| relevance | 2 | Some age gating exists (student 19-23, Trump under 18, the Form 8332 questions) but marriage, blindness, SSN card and the second citizenship question show for everyone. |
| consistency | 3 | Shared styles and date control; differs from sibling Personal forms in buttons and in holding a non-form action panel. |

## Today

The dependent's main record (form-dependent; not a family-head copy). As rendered for 'Sample', a daughter: 8 cards and 18 questions in 2,234 px with everything visible at once - identity, three citizenship / SSN-card questions, where she lived, 'Qualifying child', 'Another person who can claim Sample', 'Marriage', a control-less 'Credit' card, 'Trump account (Form 4547)' and 'Sample's own tax return' with the only button inside a section ('Prepare Sample's own return'). With every gate answered Yes the page is 2,438 px and shows the same blocking sentence three times. Buttons are Reset and Save; there is no Back / Next.

| Section | Opens when | Questions | Remark |
|---|---|---|---|
| Name, number and relationship | always | 9 | identity + 3 citizenship / SSN-card questions |
| Where Sample lived | always; Form 8332 questions appear from months + relationship | 3 | third grid column empty |
| Qualifying child | always; student only at 19-23, own support by relationship | 3 | IRS test name as title |
| Qualifying relative | only when the child test fails | 3 | good gating; from code, not seen |
| Another person who can claim Sample | always; 3 follow-ups after Yes | 4 |  |
| Marriage | always; follow-up after Yes | 2 | shown at any age |
| Which return claims Sample | married filing separately only | 1 | from code, not seen |
| Credit | always | 0 | result sentence, no control |
| Trump account (Form 4547) | under 18; up to 14 more fields after Yes | 1 | election, already open, pilot $1,000, who elects, address |
| Sample's own tax return | saved and not married | 0 | a button, not a question |
| 2025 figures for Sample's underpayment penalty (Form 2210) | own return is on | 2 | from code, not seen |

Counts: sections 8, questions default 18, questions all open 22, help icons 22, notes 3, words all open 370, height default px 2234, height expanded px 2438, first question y px 400

## Findings

- **[High / reveal / effort L]** A new dependent opens with 18 questions in 6 boxes, 1,960 px (2.4 windows) before anything is typed. A parent adding a 6-year-old meets 'Was this dependent married at the end of 2026?', 'Did this dependent provide over half of their own support for 2026?', 'Is this dependent blind?', 'Was this dependent a full-time student during some part of 5 months of 2026?' and 'Does this dependent's Social Security card say "Not valid for employment"?'.
  - Evidence: screens/dependent/draft__dependent.default.png; data/metrics/draft__dependent.default.json (questions 18, mainScrollHeight 1960)
  - Recommendation: Open with the identity card only; reveal 'living with you' and citizenship next; show student / disabled / marriage only for the ages where they can change the result; put rare cases in one closed 'Less common situations' block. (S5 S6 S7 S11)
- **[High / relevance / effort M]** The student question is shown on the blank form (age unknown) and disappears once a date of birth under 19 is typed; marriage, blindness, the 'Not valid for employment' card and the 'qualified alien' question never go away, whatever the age.
  - Evidence: us-tax-ui/src/app/forms/form-dependent.component.ts:533-539 (showStudent, showOwnSupport); the Marriage section :258-271 has no condition
  - Recommendation: Ask date of birth first, then decide what to show. Until the date of birth is known show nothing below the identity card. (S7 S11)
- **[High / language / effort M]** Two questions 62 px apart read almost the same: 'Was <name> a U.S. citizen, U.S. national or U.S. resident alien in 2026?' (three options) and 'Is <name> a U.S. citizen, U.S. national or qualified alien?' (Yes/No). A non-expert cannot tell why both are asked or what a 'qualified alien' is.
  - Evidence: dependent__dependent.expanded.png y=515-606; us-tax-ui/src/app/forms/form-dependent.component.ts:131-135 (the second is for the dependent's own return)
  - Recommendation: One citizenship question with plain options; ask the 'qualified alien' follow-up only when the app prepares this dependent's own return and the first answer does not already settle it. (S7 S8 S20)
- **[High / sections / effort M]** Eight to eleven cards in a row ('Name, number and relationship', 'Where X lived', 'Qualifying child', 'Qualifying relative', 'Another person who can claim X', 'Marriage', 'Which return claims X', 'Credit', 'Trump account (Form 4547)', 'X's own tax return', '2025 figures for X's underpayment penalty (Form 2210)'). Three hold a single Yes/No with its own Clear pill; 'Qualifying child' / 'Qualifying relative' are IRS test names, not things a parent knows about.
  - Evidence: dependent__dependent.default.png; metrics sections: Marriage 1 field 138 px, Another person 1 field 138 px, Trump account 1 field 138 px
  - Recommendation: Three cards for the common path (Who / Living with you / Citizenship), a result line, then one 'Less common situations' disclosure. Rename test-named sections to what they ask. (S10 S6)
- **[Medium / layout / effort M]** The form runs full width: card 1,057 px, three 298 px columns, single Yes/No questions on a 943 px line with the help icon at the far right edge (up to 900 px from a short label such as 'Is Sample blind?'). The SSN box (298 px) and the 'Months' box (298 px for a number 0-12) are as wide as a name.
  - Evidence: metrics card.w 1057, controlWidths 298 x6 / 258 x2; screenshot
  - Recommendation: Cap the reading column at 760-860 px; size boxes by content (SSN 160, date 160, months 96); put the help icon right after the label. (S2 S15)
- **[Low / layout / effort S]** First box starts at about y=400 on screen (title 197, rule, two-line intro, section title 352) - inside the first window, but only the identity card fits and nothing tells the user how long the form is.
  - Evidence: screenshot; metrics first control y 340.5 + about 59 px shell offset
  - Recommendation: Keep the first card above the fold and show a short section list or 'Step 1 of 3' so the length is visible. (S3 S4)
- **[High / other / effort M]** The outcome is hard to read. The 'Credit' card has no control and shows one sentence listing what is missing, joined by semicolons ('still to answer: the name; the social security number; the relationship; the date of birth; whether this dependent was a U.S. citizen, national or resident alien; the months this dependent lived with you; whether this dependent provided over half of their own support'). It sits about 1,700 px down the page, after Marriage.
  - Evidence: draft__dependent.default.png tile 2; us-tax-ui/src/app/forms/form-dependent.component.ts:598-604 creditLine
  - Recommendation: Show the result as one boxed line directly under the facts that decide it, in plain words ('Sample is your dependent - child tax credit'), with missing items as a short list of links that jump to the field. (S13 S23 S24)
- **[Medium / validation / effort S]** A blocking message is the smallest text on the page and is repeated: under Marriage (red 12.8 px) 'A married person who files a joint return ... can't be claimed as a dependent. This application doesn't support this case.', again in the Credit card in dark text, and a third line 'This application doesn't prepare a return for a married dependent.' floating between the last card and the buttons.
  - Evidence: dependent__dependent.expanded.png tile 2 y=497, 665, 964
  - Recommendation: One message, once, in a boxed style with an icon next to the answer that causes it; say what the user can do ('Remove this dependent' / 'Change the answer'). (S23)
- **[Medium / language / effort S]** Labels lean on tax terms and form numbers: 'qualifying child of another person', 'multiple support agreement (Form 2120)', 'release the claim to X to you (Form 8332, or the pages of a 1985-2008 decree or agreement)', 'gross income', 'adjusted gross income, if known', 'Make the Trump account election for X (Form 4547)?'.
  - Evidence: us-tax-ui/src/app/forms/form-dependent.component.ts:153,159,207,222,236,289
  - Recommendation: Plain question first, form number in muted text after it or in help (see label rewrites). (S14 S20)
- **[Medium / consistency / effort S]** Date boxes show 'YYYY-MM-DD'; the SSN placeholder is '###-##-####' here and '123-45-6789' on Own children; required is marked with ' *' on first name, last name, SSN and relationship while date of birth - needed for every rule - has none.
  - Evidence: us-tax-ui/src/app/forms/form-dependent.component.ts:81,91,100,117; form-dependent-own-children.component.ts:89
  - Recommendation: Dates as MM/DD/YYYY; one SSN placeholder; mark required one way and include date of birth. (S15 S18)
- **[Medium / accessibility / effort S]** Help icons are <i> elements with role=button and tabindex=0 but react to click only (no key handler in the template), so a keyboard user can focus them and nothing happens. 18-22 of them sit in the tab order between the fields.
  - Evidence: us-tax-ui/src/app/forms/form-dependent.component.ts:82 '(click)="openHelp(...)"' with no (keydown); metrics help.iconCount 18-22
  - Recommendation: Make help a real button or add key handling; cut the number of icons. (S25)
- **[Medium / flow / effort M]** The buttons are 'Reset' and 'Save' only - no Back/Next and nothing after Save that says where to go (the family-head Personal forms have Prev / Save / Next). The bar is at the bottom of a 2,000+ px page, not sticky.
  - Evidence: screenshot tile 2 (Reset x=376, Save x=1259); shell.component.ts:2757-2758 setPersonalOrder(['dependent'])
  - Recommendation: Sticky footer: Back / Save / Save and continue; after the first save offer 'Add another dependent' and a short 'next for <name>' list. (S4 S24)
- **[Medium / other / effort M]** Facts asked here are asked again on other screens of the dependent's tab: joint return (Child's int. & dividends > Eligibility 'Does X file a joint return for 2026?'), who the child lived with (Child's int. > 'Did X live with you for most of 2026 (you are the custodial parent)?').
  - Evidence: form-child-interest-dividends.component.ts:118,127
  - Recommendation: This form owns the dependent's facts; other forms show them read-only with 'from About <name> - change'. (S8)
- **[High / sections / effort M]** Three different jobs share this page: the dependent's facts, 'Trump account (Form 4547)' (up to 14 more fields including a full address), and 'Sample's own tax return' (a button that creates a second return) plus '2025 figures for Sample's underpayment penalty (Form 2210)'.
  - Evidence: us-tax-ui/src/app/forms/form-dependent.component.ts:282-378; us-tax-ui/src/app/components/dependent-own-toggle-panel.component.ts:33-52
  - Recommendation: Split: keep this form to the dependent's facts; give 'Trump account' and 'X's own tax return' their own screens on the dependent's tab, linked from a short 'Next for X' list. (S10 S6)
- **[High / relevance / effort M]** The decision 'does X need their own return?' is offered as a button with one example in pale text ('for example with wages or unearned income over the filing limit'), although the app can see X's statements. Meanwhile every own-return screen (Employment, Tips, Capital gain/loss, Kiddie income, Additional deductions, Estimated tax payments, Own children) is already in the sidebar whether or not the button was pressed - the sidebar's Tax Return section says 'Dependent is claimed on the parents' return' right under eight income screens.
  - Evidence: dependent__kiddie-income-dependent.expanded.png sidebar; us-tax-ui/src/app/shell/shell.component.ts:1583-1634 (the lists depend only on dependentId)
  - Recommendation: One question on its own screen: 'Does X need to file a tax return?', with the filing limits worked out from X's statements; show the own-return screens only after Yes. (S5 S7)
- **[Medium / language / effort M]** Trump account: section title and question both carry the form number ('Trump account (Form 4547)', 'Make the Trump account election for Sample (Form 4547)?'), follow-ups say 'Form 4547 line 7', 'Form 4547 Part I', 'Form 4547 lines 5a-5i'; nothing visible says what a Trump account is. The address block has a free-text 'State' ('e.g. MA') and a free-text 'Foreign country name' where the Address form uses pick lists.
  - Evidence: us-tax-ui/src/app/forms/form-dependent.component.ts:285,289,298,306,321,333-349
  - Recommendation: One plain sentence of purpose, plain questions, the address defaulting to 'same as your home address' and reusing the Address form's controls. (S14 S16 S20 S21)
- **[Low / validation / effort S]** With 'Not valid for employment' = Yes and the Trump election = Yes a red sentence says 'Sample's Social Security card says "Not valid for employment": a Trump account needs a valid SSN (valid for employment), so no Form 4547 is prepared.' - the question was offered although the app already knew it could not apply.
  - Evidence: dependent__dependent.expanded.png tile 2 y=889
  - Recommendation: Do not ask; show one muted line under 'Less common situations' saying why a Trump account cannot be opened. (S7)
- **[Low / layout / effort S]** 'Sample's own tax return' is the only section that holds a button (215x31) rather than a question, sits 24 px after the previous card where all other gaps are 48 px, and its note is pale grey.
  - Evidence: findings/visual_personal.md 'Dependent (saved)'; metrics sections y=1956
  - Recommendation: Move to its own screen; if kept, use the standard section spacing and a normal Yes/No. (S10 S19 S22)
- **[Medium / speed / effort M]** A saved dependent reopens fully expanded: all cards, all answered radios. There is no summary ('Sample, daughter, born 2017, lived with you 12 months - child tax credit') and no way to see at a glance that nothing is missing.
  - Evidence: dependent__dependent.default.png
  - Recommendation: Open a saved dependent as a summary card with the result line and 'Edit'; expand only what is incomplete. (S12 S13)

## Proposed form

1. **Who is this person?** - shown when: always
   - First name
   - Middle initial (optional)
   - Last name
   - How is <name> related to you? (pick list)
   - Date of birth (MM/DD/YYYY)
   - Social Security number (or ITIN / ATIN) - masked, with show/hide
   - _One card, 3 short rows in a 760-860 px column. As soon as the first name is typed every later label uses it. Age is shown beside the date of birth ('age 9 at the end of 2026') because age drives everything below._
2. **Living with you in 2026** - shown when: after step 1 has a relationship and a date of birth
   - Did <name> live with you all of 2026? (Yes / No) - time away at school, on vacation or in hospital still counts
   - If No: How many months did <name> live with you? (0-12)
   - Was your home in the United States for more than half of 2026? (Yes / No)
   - If lived with you under 7 months and <name> is your child: Did the other parent sign Form 8332 to let you claim <name>? (Yes / No)
   - If lived with you 7+ months and <name> is your child: Did you sign Form 8332 to let the other parent claim <name>? (Yes / No)
   - _A child born in 2026 gets the 'born this year counts as all year' sentence automatically. '<name> died in 2026' is a small link under this card that opens the date-of-death box - not a permanent field._
3. **Citizenship** - shown when: always, after step 2
   - In 2026, <name> was: a U.S. citizen or U.S. national / a U.S. resident alien / a resident of Canada or Mexico / none of these
   - _One question instead of two near-identical ones. The 'qualified alien' Yes/No and the 'Not valid for employment' card question appear only when they can matter (see hide rules)._
4. **A few more facts about <name>** - shown when: only the lines that apply to this age and relationship
   - Age 19-23 only: Was <name> a full-time student in at least 5 months of 2026?
   - Age 19 or older only: Was <name> permanently and totally disabled in 2026?
   - Did <name> pay for more than half of their own living costs in 2026? (for a young child with no income statements: shown as 'We assumed No - change')
   - _For a typical child under 17 this step shows one line or nothing._
5. **Result** - shown when: as soon as steps 1-3 are complete; updates live
   - (no question) '<name> is your dependent and gives you the child tax credit.' / '... the credit for other dependents.' / '<name> can't be claimed because ...' / 'Still needed: date of birth, relationship'
   - _One boxed result line with an icon, shown once (S13). Replaces today's 'Credit' card and the three repeated red sentences._
6. **If <name> is not your qualifying child (relative test)** - shown when: only when step 5 says the child test fails
   - Did you pay for more than half of <name>'s living costs in 2026?
   - If No: Do you claim <name> under a written agreement with others who also support them (Form 2120)?
   - <name>'s total income in 2026 (money)
7. **Less common situations** - shown when: one closed disclosure at the end; each line opens its own follow-ups
   - Could someone else also claim <name> as their child (not your spouse on a joint return)? -> Is that person <name>'s parent? -> Does that parent claim <name> for 2026? -> That person's 2026 adjusted gross income, if you know it
   - Age 16+ only: Was <name> married at the end of 2026? -> Does <name> file a joint return for more than a refund of tax paid?
   - <name> died in 2026 -> date of death
   - Married filing separately only: Which return claims <name>? (yours / your spouse's)
   - Own-return only: Is <name> blind? / Is <name> a U.S. citizen, national or qualified alien? / Does <name>'s Social Security card say 'Not valid for employment'?
   - _Open by default only when a saved answer inside is Yes._
8. **Next for <name> (separate screens, not this form)** - shown when: after the first save
   - Link card: 'Open a Trump account for <name>' (only under 18) -> its own screen
   - Link card: 'Does <name> need their own tax return?' -> its own screen with the Prepare / Stop choice and the 2025 figures
   - Link card: 'Report <name>'s interest and dividends on your return' (only under 19, or under 24 and a student)
   - _After Save the tab for <name> appears and the footer offers 'Save and add another dependent'._

## Label rewrites

| Current | Proposed | Why |
|---|---|---|
| Dependent (new) / Dependent (Sample) | Add a dependent / About Sample | The title should say what the page does; brackets are a program habit. |
| Name, number and relationship | Who is this person? | Section titles as plain questions. |
| Was X a U.S. citizen, U.S. national or U.S. resident alien in 2026? + Is X a U.S. citizen, U.S. national or qualified alien? | In 2026, X was: a U.S. citizen or national / a U.S. resident alien / a resident of Canada or Mexico / none of these | One question, no repeated wording. |
| Months X lived with you in 2026 | Did X live with you all of 2026? (Yes / No; months only if No) | Most children: one click instead of typing 12. |
| Did X live with you in the United States for more than half of 2026? | Was your home in the United States for more than half of 2026? | Shorter; the 'lived with you' part is already answered. |
| Did X provide over half of their own support for 2026? | Did X pay for more than half of their own living costs in 2026? | 'Support' is a tax word. |
| Was X a full-time student during some part of 5 months of 2026? | Was X a full-time student in at least 5 months of 2026? | Easier to parse; same rule. |
| Is X also the qualifying child of another person (other than your spouse on a joint return)? | Could someone else also claim X as their child? (not your spouse if you file together) | 'Qualifying child' is the name of a test. |
| Did the other parent release the claim to X to you (Form 8332, or the pages of a 1985-2008 decree or agreement)? | Did X's other parent sign a form letting you claim X? (Form 8332, or a 1985-2008 divorce decree) | Plain first, form second. |
| Do you claim X under a multiple support agreement (Form 2120)? | Do you claim X under a written agreement with others who also support X? (Form 2120) | Explains the term. |
| X's gross income for 2026 | X's total income in 2026, before any deductions | 'Gross income' needs explaining. |
| That person's 2026 adjusted gross income, if known | That person's 2026 income (adjusted gross income, Form 1040 line 11a), if you know it | Says where the number is. |
| Does X file a joint return for 2026, other than only to get back tax withheld or estimated tax paid? | Does X file a joint tax return with a spouse for 2026 - for any reason other than getting a refund of tax already paid? | Long negative clause rewritten. |
| Credit | What X means for your return | A noun with no control looks like a lost question. |
| Make the Trump account election for X (Form 4547)? | Open a Trump account for X? (Form 4547) | 'Make the election' is IRS wording. |

## Notes and help

| Current | Action | Proposed |
|---|---|---|
| Who this dependent is and how this dependent lived with you in 2026. The answers decide whether this dependent is your dependent and which credit this dependent gives you - the child tax credit or the credit for other dependents. | shorten | Tell us about the person you support. We work out whether you can claim them and which credit you get. |
| Worked out from the answers above once they are complete - still to answer: the name; the social security number; the relationship; ... | merge | Result line: 'Still needed to work this out:' + a short linked list; hidden on an untouched form. |
| A married person who files a joint return (other than only to get back tax withheld or estimated tax paid) can't be claimed as a dependent. This application doesn't support this case. | shorten | X files a joint return, so X can't be claimed as your dependent. Remove X, or change the answer if X files only to get a refund. |
| This application doesn't prepare a return for a married dependent. | move to help | Show only on the 'X's own tax return' screen, in the information box style. |
| Help 'Child tax credit or credit for other dependents': 'Row (7) of the Dependents section. The child tax credit is for a qualifying child under 17 ... The amounts are figured on Schedule 8812 from these answers.' | shorten | Under 17 with a Social Security number that allows work: child tax credit. Any other dependent who is a U.S. citizen, national or resident: credit for other dependents. Example: a 17-year-old son gives the credit for other dependents. |
| <name> was born in 2026. If your home was <name>'s home for more than half the time <name> was alive in 2026, that counts as living with you all year - you can enter 12, and answer Yes to living with you in the United States ... | shorten | Born in 2026: if X lived with you for most of the time since birth, answer Yes - it counts as all year. |
| Sample is claimed on your return. If Sample must also file a return (for example with wages or unearned income over the filing limit), the app can prepare it. | shorten | Sample may need a return of their own if they earned wages or had investment income above the filing limit. We can prepare it alongside yours. |
| Sample's home address (Form 4547 lines 5a-5i). For a foreign address, enter the city, then the country, province and postal code. | cut | (default 'Same as your home address'; show the address fields only on 'No') |

## Hide when not relevant

| What | Hide when | The app already knows from |
|---|---|---|
| 'Was <name> a full-time student...' | age under 19 or 24+, or disabled = Yes (already done: showStudent) | date of birth on this form (form-dependent.component.ts:533) |
| 'Was <name> permanently and totally disabled...' | age under 19 (the answer cannot change the child test) | date of birth on this form |
| 'Is <name> blind?' | the app is not preparing <name>'s own return | MultiReturnService.returns() has no dependent_own row for this id (form-dependent.component.ts:506 ownReturnOn) |
| 'Is <name> a U.S. citizen, U.S. national or qualified alien?' | no own return; or the citizenship answer already settles it | ownReturnOn + the citizenship answer above it (the code already treats it as needed only when ownReturnOn, :813) |
| 'Does <name>'s Social Security card say Not valid for employment?' | the number typed is an ITIN/ATIN, or citizenship = U.S. citizen or national | the SSN box and citizenship answer on this form |
| Marriage section | age under 16 at year end (kept reachable under 'Less common situations') | date of birth on this form |
| 'Another person who can claim' follow-ups | first answer is not Yes (already done) | this form |
| 'Which return claims <name>' | not married filing separately (already done: showClaimedByMfs) | Filing status form |
| Trump account section | age 18+ (already done) - and move it off this form | date of birth |
| 'Credit' box missing-answers list | the form is new and nothing is typed | form state |
| 'Delete selected' in the tab bar | the dependent has never been saved (draft) | selectedPerson.dependentId is undefined (shell.component.ts:1440) |

## Ask once

| Question | Also asked on | Should live on |
|---|---|---|
| Does X file a joint return for 2026? | child-interest-dividends (Eligibility) | Dependent form; Child's interest shows it read-only |
| Did X live with you for most of 2026 / months lived with you | child-interest-dividends ('Which parent can elect') | Dependent form (7 or more months answers it) |
| Was X a full-time student? | kiddie-income-dependent and child-interest-dividends already read it from this record (good) | Dependent form |
| Citizenship - asked twice on this same form in two wordings | this form (:131 and :134) | one question |

## Fill in for the user

| Field | From | How shown |
|---|---|---|
| Last name | the family head's last name on Identification | pre-filled when the relationship is son / daughter, editable, marked 'same as yours - change' |
| The dependents themselves | last year's return (prior-year 1040 upload / last year's data in the app) | 'Bring in last year's dependents: Sample (daughter, born 2017)' with a tick each |
| Months lived with you | date of birth in 2026 | 'Born in 2026 - counts as all year' shown, 12 filled |
| Trump account address | Address form | 'Same as your home address' default with 'change' |
| 2025 figures for X's own return | X's 2025 return if it was prepared here | shown as 'from X's 2025 return' |

## Input speed

- Typical user: A parent returning to check or finish a 9-year-old's record (estimate).
- Today: 0-13 answers depending on what is missing; 2.8 windows of scrolling to see everything including the Credit line; the same again for each child.
- After: Summary card + result line in the first window; 0 clicks when complete, or a jump link to the 1-2 missing answers (estimate).
- Biggest saving: Summary-first reopening and age-based hiding; moving Trump account and own return off the page removes about 600 px.

## Quick wins

- Rename sections to plain questions; drop 'Qualifying child' / 'Qualifying relative' as titles.
- Show the blocking joint-return message once, boxed.
- Hide Marriage under 16 and the Trump question when the app already knows it cannot apply.
- Hide 'blind' and 'qualified alien' unless the own return is on.
- Help icon after the label; make it keyboard-operable.
- Same 48 px gap before 'own tax return'.

## Bigger changes

- Reveal by age and relationship with a live result line (proposed structure).
- Split Trump account and own return into their own screens.
- Summary-first view for a saved dependent.
- Sticky Back / Save / Save and continue footer on the dependent tab.

## Questions for the owner

- May 'Trump account' and 'X's own tax return' become separate screens on the dependent's tab?
- Should the own-return screens stay hidden until the user says X needs a return (today they are always listed)?
- Is one merged citizenship question acceptable if it still feeds both the dependent test and the own-return 'qualified alien' line?

## Possible defects

- Own-return input screens are listed in the sidebar for a dependent whose own return is not being prepared (shell.component.ts:1583-1634 checks only dependentId); answers typed there have no return to go to until the button on this form is pressed.
- The Trump election question is asked even when the form's own answers already make it impossible (SSN card 'Not valid for employment').
- Help icons: focusable but click-only (from code, not tested live).

## Suggestions for the standard

- A rule for person-adding flows: while a person is being added there is a visible tab or breadcrumb for them and a Cancel action; destructive tab-bar actions are disabled until the person exists.
- The 'result line' pattern (S13) needs a defined look: boxed, icon, one sentence, optional 'still needed' links - this form, Standard/itemized and several credits need the same thing.
- Age-driven relevance deserves its own S-rule: once a date of birth is known, questions that cannot apply at that age are never shown.
- Wording rule for dependent tabs: 'you' is always the signed-in parent; the dependent is always called by first name.

## Tax wording to verify

- Merging the two citizenship questions: 'U.S. resident alien' (dependent test) and 'qualified alien' (the own-return question) are different legal categories - the merged options must still let the calculation answer both; check the IRS wording before merging.
- Hiding 'permanently and totally disabled' for a child under 19 is safe for the dependent test, but check that nothing else reads it (credit for the elderly or disabled, earned income credit, dependent care) before hiding.
- 'Paid for more than half of their own living costs' must keep the IRS meaning of 'support' (food, housing, clothing, education, medical...); keep the full list in help.
- Assuming 'No' for own support for a young child is a default, not a fact: it must be shown and changeable (S18), or simply asked.
- Marriage hidden under 16: marriage under 16 is possible in rare cases - keep it reachable in 'Less common situations' rather than removing it.
- 'Did X live with you all of 2026?' must keep the temporary-absence and born/died-in-year rules of the residency test in help.

## Not checked

- 'Qualifying relative', 'Which return claims', the Form 8332 questions, the Trump follow-ups, the own-return panel when enabled and the 2025 figures worksheet were read in code but not seen in a screenshot.
- The prior-year worksheet component (prior-year-tax-worksheet) was not read.
- Help texts sampled only.
- 1366 / 1920 widths not viewed for the saved state.

