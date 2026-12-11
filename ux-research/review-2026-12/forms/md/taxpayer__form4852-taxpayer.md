# Missing or wrong W-2 or 1099-R (Form 4852)

- Tab: taxpayer | Section: Applications | Form id: `form4852-taxpayer`
- Component: `C:/us-tax/us-tax-ui/src/app/forms/form-form4852.component.ts:90`
- Spouse copy: `form4852-spouse` - Same component and keys, wording 'your spouse'. Spouse screenshot not opened.
- Purpose: Lets you file with your own best figures when an employer or pension payer never sent your W-2 or 1099-R, or sent a wrong one and would not fix it.
- Who needs it: People whose employer or payer went out of business, cannot be reached or refuses to correct a form. Rare (well under 1 filer in 100, my estimate). Today it is listed for everyone.
- Proposed name: **(under Statements) My W-2 or 1099-R is missing or wrong** - Use your own figures when an employer or payer did not send the form, or sent a wrong one and would not correct it.
- Placement: move to Statements (as an option when adding a W-2 or 1099-R) - it is a substitute statement, not an application.

## Scores (1 poor - 5 good)

| Area | Score | Why |
|---|---|---|
| layout | 3 | Calm page; but three box looks in one card (white 81 px text areas, grey 41 px TIN box, radios) and a TIN label that wraps. |
| language | 2 | The page title is plain and good; inside, 'Form 4852 1', 'Add a Form 4852', '(line 4)', '(7a; W-2 box 1)', 'TIN', 'Taxable amount not determined? (8c - then line 8b stays blank)'. |
| sections | 3 | One card per missing form is right; the opening box is advice, not a section. |
| flow | 2 | Sits far from where W-2s are entered; amounts follow Form 4852's line letters, not the pay stub the user copies from. |
| speed | 2 | The user retypes a whole W-2 in a second layout; employer name, address and ZIP are one free-text box. |
| relevance | 2 | Listed for everyone; no input until the user asks, which is the right default once reached. |
| consistency | 2 | Text areas use a different skin from every other field; advice text at about 2.6:1. |

## Today

The default page has no field: an intro, then a box 'Before you use Form 4852' with three pale-grey paragraphs (ask the employer first; the IRS phone number; 'Lines 1-3 ... come from Identification and Address'), a list 'Your statements on file' with a bare link 'Form W-2', and a button 'Add a Form 4852'. Adding one opens a card titled 'Form 4852 1' with 'Which form does it replace? (line 4)', a 3-row box for the employer's name and address, a TIN box, and two 3-row text boxes for explanations. The money boxes (11 for a W-2, 13 for a 1099-R) appear only after the form type is picked.

| Section | Opens when | Questions | Remark |
|---|---|---|---|
| Before you use Form 4852 | always | 0 | Three notes with three help icons, in the palest text colour on the page, plus the list of statements on file. |
| Form 4852 N (repeats) | user clicks 'Add a Form 4852' | 16 | Type; name-address-ZIP in one box; TIN; then 11 W-2 amounts/boxes or 13 Form 1099-R ones (not captured - type not picked); 2 explanations. |

Counts: sections 2, questions default 0, questions all open 16, help icons 8, notes 4, words all open 145, height default px 856, height expanded px 1192, first question y px 605

## Findings

- **[High / flow / effort M]** The screen lives under Applications, but the need arises while adding statements ('I never got my W-2'). The Employment screen already has to send people here ('Before continuing this form, add a Form 4852 ...').
  - Evidence: shell.component.ts:1134; findings/incomes.md:257
  - Recommendation: Offer it where W-2s and 1099-Rs are added: 'My form is missing or wrong' on Select statements and on the W-2 / 1099-R lists. (S11)
- **[High / speed / effort L]** The user types the W-2 or 1099-R figures into a second, different layout (11 or 13 boxes in a 3-column grid, ordered box 1, 3, 5, 7, 2, 4, 6) although the app has statement screens that look like the paper forms.
  - Evidence: component :153-166, :174-188 (from code; amounts not in the capture)
  - Recommendation: Reuse the statement screen with a switch 'These are my own figures - I have no correct form', then ask the two explanation questions. Until then, order the boxes as on a pay stub: wages | federal tax; Social Security wages | Social Security tax; Medicare wages | Medicare tax; state; local. (S11,S26)
- **[Medium / accessibility / effort S]** The three advice paragraphs in 'Before you use Form 4852' - including 'the IRS can help (800-829-1040)' - are in the palest grey on the page (the class measured at about 2.6:1 in the visual review).
  - Evidence: screens/applications/form4852-taxpayer.default.png (y 375-465); findings/visual_shell.md VS-37
  - Recommendation: Normal text colour; make the phone number a link; cut to two lines. (S21,S22)
- **[Medium / language / effort S]** Card title 'Form 4852 1' (digit after a form number) and button 'Add a Form 4852'. Labels: 'Which form does it replace? (line 4)', 'Employer's or payer's name, address and ZIP code (line 5)', 'Employer's or payer's TIN, if known (line 6)', 'Wages, tips, other compensation (7a; W-2 box 1)', 'Taxable amount not determined? (8c - then line 8b stays blank)', 'Is line 8a a total distribution? (8d)'.
  - Evidence: screens/applications/form4852-taxpayer.expanded.png (y 611, y 1099); component :135-190, :356-359
  - Recommendation: 'Missing form 1 - Acme Corp', 'Add another missing or wrong form'; labels in pay-stub words with the W-2 box number only ('Wages (W-2 box 1)'). (S12,S14,S20)
- **[Medium / layout / effort M]** In one card: a white bordered 621 px text area (81 px high, radius 6) beside a grey borderless 298 px TIN box (41 px, radius 8) whose label wraps to 'Employer's or payer's TIN, if known (line' / '6)'; then two 943 px text areas, full width.
  - Evidence: screens/applications/form4852-taxpayer.expanded.png (y 700-1020); metrics controlWidths 943 x2, 621, 298; controlHeights 81 x3, 41
  - Recommendation: One field skin; employer name, street, city, state, ZIP as separate boxes (as on a W-2); text areas capped at the reading column. (S2,S15,S16)
- **[Medium / validation / effort S]** The two explanations ('How did you figure the amounts? (line 9)', 'What was done to get the form or a corrected one? (line 10)') are needed - the calculation raises FORM_4852_EXPLANATION_MISSING - but nothing marks them as required.
  - Evidence: data/flag-form-links.ts:1333-1334; component :196-207
  - Recommendation: Mark both required; offer two or three starter sentences to pick ('From my last pay stub of 2026', 'I asked my employer on <date>'). (S18,S23,S26)
- **[Medium / flow / effort S]** After adding a card nothing shows that amounts are still to come: with no type picked the card shows type, name, TIN and the two explanations only.
  - Evidence: screens/applications/form4852-taxpayer.expanded.png (card 580-1055)
  - Recommendation: Ask the type when adding ('Add a missing W-2' / 'Add a missing 1099-R') so the card opens complete. (S6,S11)
- **[Medium / prefill / effort M]** Good: the person's statements are listed with links and the one a Form 4852 replaces is marked 'left out, replaced by Form 4852 1' (matched by employer number, else by name). In the capture the list shows only 'Form W-2' with no employer name.
  - Evidence: screens/applications/form4852-taxpayer.default.png (y 490); component :103-112
  - Recommendation: Start from the statement: a 'This one is wrong' action on each listed W-2 that copies its employer details into a new card. Always show the employer name in the list. (S8,S9,S26)
- **[Low / validation / effort S]** The employer's number is masked like a password after the first character although it is 'if known' and not secret.
  - Evidence: component :146-148
  - Recommendation: Plain text box with the 12-3456789 pattern. (S15)
- **[Low / validation / effort S]** Good: plain warnings exist - 'Federal income tax withheld is entered but the wages on line 7a are blank.', 'Social security wages are more than Medicare wages ...', wage-base check.
  - Evidence: component :167-171 (from code, not seen)
  - Recommendation: Keep; drop the line numbers from the sentences. (S23)

## Proposed form

1. **Start** - shown when: always
   - Which form is missing or wrong? Add a missing W-2 / Add a missing 1099-R / 'This one is wrong' beside each statement on file
   - _Two-line advice above: ask the employer first; IRS number. No box._
2. **Who should have sent it** - shown when: an entry exists
   - Employer or payer name
   - Street; city; state; ZIP
   - Employer's tax ID number (EIN), if you know it
   - _Copied from the statement when started from 'This one is wrong'._
3. **Your figures - W-2** - shown when: type = W-2
   - Wages (box 1) | Federal income tax taken out (box 2)
   - Social Security wages (box 3) | Social Security tax (box 4)
   - Medicare wages (box 5) | Medicare tax (box 6)
   - Social Security tips (box 7) - under 'more'
   - State: state, state tax; local tax, locality - under 'more'
   - _Pairs in pay-stub order. Existing checks kept._
4. **Your figures - 1099-R** - shown when: type = 1099-R
   - Total paid to you (box 1)
   - Taxable part (box 2a) - or tick 'I don't know how much is taxable'
   - Federal income tax taken out (box 4)
   - Distribution code (box 7)
   - Did you take out the whole balance? Was it from a traditional, SEP or SIMPLE IRA?
   - More: capital gain, your own contributions, state and local
5. **Two short explanations (required)** - shown when: an entry exists
   - How did you work out these amounts? (pick a starter or write)
   - What did you do to get the form, or a corrected one?
6. **Result** - shown when: an entry exists
   - We will add Form 4852 to your return. <Employer>'s W-2 on file is not counted.
   - _S13._

## Label rewrites

| Current | Proposed | Why |
|---|---|---|
| Missing or wrong W-2 or 1099-R (Form 4852) | My W-2 or 1099-R is missing or wrong | First person matches the user's thought; form number in small text. |
| Before you use Form 4852 | First try to get the form | Says what to do. |
| Form 4852 1 | Missing form 1 - <employer name> | No digit after a form number. |
| Add a Form 4852 | Add a missing or wrong form | Plain. |
| Which form does it replace? (line 4) | Which form is missing or wrong?  W-2 (job) / 1099-R (pension, IRA) | Plain; line in help. |
| Employer's or payer's name, address and ZIP code (line 5) | Employer or payer: name / street / city, state, ZIP | Separate boxes. |
| Employer's or payer's TIN, if known (line 6) | Employer's tax ID number (EIN), if you know it | 'TIN' is not on a pay stub; 'EIN' is on a W-2. |
| Wages, tips, other compensation (7a; W-2 box 1) | Wages (W-2 box 1) | Short. |
| Taxable amount not determined? (8c - then line 8b stays blank) | Don't know how much of it is taxable? | Plain. |
| Is line 8a a total distribution? (8d) | Did you take out the whole balance? | Plain. |
| How did you figure the amounts? (line 9) | How did you work out these amounts? | 'Figure' is on the banned list (S20). |
| What was done to get the form or a corrected one? (line 10) | What did you do to get the form, or a corrected one? | Second person. |

## Notes and help

| Current | Action | Proposed |
|---|---|---|
| If you didn't get a Form W-2 or Form 1099-R for 2026, or got one that is wrong and wasn't corrected, enter your best estimate of the amounts here (Form 4852). They are used on the return the way the statement's would be. | shorten | No W-2 or 1099-R, or a wrong one that was never fixed? Enter your own best figures here. We use them like the real form. |
| First ask the employer or payer for the form; after February the IRS can help (800-829-1040). Enter one Form 4852 for each missing or wrong statement. | keep | First ask your employer or payer. After February the IRS can help: 800-829-1040. Add one entry for each missing or wrong form. |
| Lines 1-3 (name, social security number, address) come from Identification and Address. | cut |  |
| Form W-2 amounts (line 7) - from the final 2026 pay stub where the Form W-2 is missing or wrong. | shorten | Copy the year-to-date totals from your last 2026 pay stub. |
| <statement> - left out, replaced by Form 4852 1 | keep | <Employer> W-2 - not counted, because your own figures replace it (undo) |

## Hide when not relevant

| What | Hide when | The app already knows from |
|---|---|---|
| Sidebar item under Applications | Always - reach it from Statements instead | Select statements; W-2 and 1099-R lists; Employment's 'missing W-2' answer (hasEmploymentIncome / missing-form flags MISSING_FORM4852_AFTER_USER_REPORTED_MISSING_W2_*) |
| 1099-R boxes | Type is W-2 (and the reverse) | this form (already applied) |
| Taxable amount | 'Don't know how much is taxable' ticked | this form (already applied for 8b / 8c) |

## Ask once

| Question | Also asked on | Should live on |
|---|---|---|
| Name, Social Security number, address (lines 1-3) | Identification, Address | Those screens (already not re-asked - good) |
| Employer name, address, EIN | The W-2 / 1099-R statement on file when the form is 'wrong' rather than missing | Statement; copied into the entry |

## Fill in for the user

| Field | From | How shown |
|---|---|---|
| Employer details | The statement being replaced | Copied, editable |
| Explanations | Starter sentences | Pick list plus free text |
| State | Address state | Pre-selected state in the 'more' part |

## Input speed

- Typical user: Worker whose employer closed and never sent a W-2
- Today: Estimate: find the screen under Applications, 1 click Add, 1 radio, type name + address in one box, 6-8 amounts, 2 explanations of a sentence each - about 12 typed fields.
- After: Estimate: reached from the W-2 list; 3 address boxes, 6 amounts in pay-stub order, 2 picks for the explanations - about 9 typed fields, no hunting.
- Biggest saving: Finding it where W-2s are added; pay-stub order.

## Quick wins

- Darken the advice text.
- Rename the card title and the Add button.
- Drop '(line N)' from labels.
- Mark the two explanations required.
- Unmask the employer number.
- Show the employer name in 'statements on file'.

## Bigger changes

- Entry from the statement lists, with 'this one is wrong' copying the statement.
- Reuse the statement layout or reorder amounts to pay-stub order.
- Separate address boxes.

## Questions for the owner

- May this screen move under Statements?
- May a missing W-2 be entered on the normal W-2 screen with an 'own figures' switch (Form 4852 produced from it)?
- If the employer's number is unknown and the name differs slightly, how should the replaced statement be matched - should the user pick it?

## Possible defects

- 'Statements on file' lists a bare 'Form W-2' with no employer name (seen; may be a blank test entry).
- Matching the replaced statement by EIN, else by name (from code comment :80-81): when neither matches, both the statement and the Form 4852 could count - not verified.

## Suggestions for the standard

- A rule for long-text answers: height, width within the reading column, starter phrases.
- A rule that advice the user must act on outside the app (phone numbers, 'ask your employer') is normal-contrast text, never a pale note.

## Tax wording to verify

- Form 4852 requires the explanations on lines 9 and 10 - keep both, in the user's own words.
- 'Don't know how much is taxable' must still map to box 2b 'Taxable amount not determined' and leave the taxable amount blank.
- The IRS asks filers to try the employer first and to wait until after February before calling - keep that order in the advice.
- 'EIN' applies to employers; a payer of a 1099-R also has a TIN - keep 'tax ID number' as the label, with EIN / TIN in brackets.

## Not checked

- The W-2 and 1099-R amount grids were not in the capture (no type picked) - order and labels from code.
- Help texts (data/form4852-help.ts) not read beyond the subtitle.
- Spouse screenshot not opened.
- questions_all_open (16) is for a W-2 entry, from code; words is an estimate.

