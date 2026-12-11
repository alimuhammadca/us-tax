# Third party designee

- Tab: taxpayer | Section: Personal | Form id: `third-party-designee-taxpayer`
- Component: `C:/us-tax/us-tax-ui/src/app/forms/form-third-party-designee.component.ts:22 (template 26-116; help data/third-party-designee-help.ts; shell.component.ts:504, sidebar item :964)`
- Spouse copy: `third-party-designee-spouse (same component, isSpouse)` - Only meaningful when the spouse files a separate return. Text switches to the third person: 'The spouse's third party designee for their own separate (Married filing separately) return. On a joint return the designee is set on the Family Head tab.' and 'Does your spouse want to allow another person to discuss their separate return with the IRS?'. On a joint return the spouse page still exists and is listed on the spouse's checklist as unfinished. Capture: screens/spouse/third-party-designee-spouse.default.png (not opened).
- Purpose: Name one person - a relative, friend or adviser - whom the IRS may phone about this return if it has questions.
- Who needs it: Optional for everyone; few self-filers use it (occasional to rare).
- Proposed name: **Final questions (merged page)** - Short questions the IRS prints on the first and last page of every return.
- Placement: merge with digital-assets-taxpayer and presidential-election-campaign-taxpayer into one 'Final questions' page at the end of Personal (or in the final review/filing step, next to the signature it sits beside on Form 1040)

## Scores (1 poor - 5 good)

| Area | Score | Why |
|---|---|---|
| layout | 3 | Simple and compact; three equal 322 px boxes regardless of content (a 5-digit PIN gets 322 px). The question starts at about 350 px because of the double title and paragraph. Page mostly empty. |
| language | 2 | 'Third party designee', 'Designee's name', 'Personal identification number (PIN)' are IRS words nobody uses; the PIN is easily confused with the Identity Protection PIN on Identification and the e-file PIN. The paragraph repeats the question. |
| sections | 3 | One gate, three boxes behind it - correct gradual reveal. Double title is noise. |
| flow | 3 | Right to be last. But it ends the section with no Next: the user reaches a dead end with Prev and Save only and no cue what to do after Personal. |
| speed | 3 | One click for most (No). For Yes: name, phone, and inventing a 5-digit number. |
| relevance | 3 | Optional, yet the checklist treats the Yes/No as required ('Still needed: Allow another person to discuss this return with the IRS'). Shown on the spouse tab for joint returns where it does not apply. |
| consistency | 2 | Different title case, grey help icons (others green), larger question font (16 px label vs 12.8 px on Identification), 'hint-error' class instead of 'error', own button layout (Prev / Save), form submit disabled on Enter - a one-off implementation. |

## Today

Last screen of the Personal section. Card title 'Third Party Designee' in Title Case (the sidebar says 'Third party designee'), a rule, a bold sub-title 'Third party designee', a two-line paragraph ('If you want to allow a friend, family member, or any other person you choose to discuss this tax return with the IRS, select Yes and fill in the information below. This authorization ends no later than April 18, 2028.'), then the question 'Do you want to allow another person to discuss this return with the IRS?' with Yes / No radios. On Yes three boxes appear in one row, 322 px each: 'Designee's name', 'Phone number' (with a checkbox under it 'Phone number outside the U.S.') and 'Personal identification number (PIN)' with an eye icon. Help icons are grey here (green on the other Personal screens). The action bar shows only Prev and Save - no Next - with Save where Next sits on other forms.

| Section | Opens when | Questions | Remark |
|---|---|---|---|
| Third party designee | always | 1 | Plain bold heading, no card - closer to the standard than its siblings. |
| (designee details) | 'Do you want to allow another person...' = Yes | 3 | Name, phone (+ outside-U.S. checkbox), 5-digit PIN. All three become required for the checklist once Yes is chosen. |

Counts: sections 1, questions default 1, questions all open 4, help icons 4, notes 1, words all open 75, height default px 856, height expanded px 856, first question y px 307

## Findings

- **[High / language / effort S]** The screen is named and labelled in IRS vocabulary: 'Third Party Designee', 'Designee's name', 'Personal identification number (PIN)'. A user cannot tell from the sidebar label what the screen is for, and the PIN box invites entering a bank PIN or the IRS Identity Protection PIN.
  - Evidence: screens/personal/third-party-designee-taxpayer.expanded.png; template lines 29, 33, 70, 96
  - Recommendation: Name it by purpose ('Someone the IRS can talk to about your return'); label the boxes 'Their name', 'Their phone number', 'A 5-digit number they choose' with one line explaining that the person quotes it when the IRS calls. (S14, S20)
- **[High / flow / effort S]** The action bar has only 'Prev' and 'Save' (Save in the place where Next is on every other form). It is the last Personal screen, so there is no forward button and no hint of what comes next (documents, incomes, working out the return).
  - Evidence: data/metrics/third-party-designee-taxpayer.default.json actionsBar buttons ['Prev','Save'], save right-edge 1025 vs 907 elsewhere
  - Recommendation: Same Back / Save / Save and continue bar as everywhere; 'continue' goes to the next section or back to the overview. (S4)
- **[Medium / relevance / effort S]** An optional authorisation counts as a required item: the checklist shows 'Third party designee - Not started' and 'Your information' stays at 5 of 6 until Yes or No is chosen. On a joint return the spouse tab also carries this screen though its own text says 'On a joint return the designee is set on the Family Head tab.'
  - Evidence: utils/personal-requirements.ts:33-38, 69-70; template line 38
  - Recommendation: No answer = No (box 'No' on Form 1040). Hide the spouse copy on a joint return. (S7, S18)
- **[Medium / layout / effort S]** Double title: 'Third Party Designee' (h3) and 100 px below 'Third party designee' (bold sub-title), then a paragraph that restates the question. Three boxes are forced to equal thirds (322 px each): the 5-digit PIN box is as wide as the name box.
  - Evidence: screenshot; metrics controlWidths 322x3
  - Recommendation: One title, one question, hint under the question; widths by content (name 320, phone 200, number 96). (S1, S15, S21)
- **[Low / speed / effort S]** The likeliest designee for a couple or family is a person already known to the app (the spouse on a separate return, a parent). Nothing is offered; and a checkbox 'Phone number outside the U.S.' must be found and ticked before an international number is accepted.
  - Evidence: template lines 76-88
  - Recommendation: Detect a leading '+' or more than 10 digits instead of a checkbox. Keep the name free text. (S26)
- **[Medium / language / effort S]** 'This authorization ends no later than April 18, 2028.' is shown before the user has said Yes, and says nothing about what the person may do (answer questions about processing, refund and payments; not sign, not receive refunds).
  - Evidence: template lines 36-41; data/third-party-designee-help.ts
  - Recommendation: Show after Yes: 'They can answer the IRS's questions about this return and ask about your refund or payments. They cannot sign anything or receive your refund. It ends automatically on April 18, 2028.' (S21)
- **[Medium / consistency / effort M]** This screen differs from its five siblings in six visible ways: title case, grey (not green) help icons, 16 px question text, no section box, Prev/Save bar, and the Enter key is blocked on the form.
  - Evidence: screenshots of the six Personal forms; template line 31 (keydown.enter prevent); metrics_summary.csv
  - Recommendation: Rebuild on the shared page frame and input kit. (S1, S16)
- **[Medium / validation / effort S]** After Yes, the three boxes are required by the checklist but not marked; saving with them empty gives 'Saved. Some required fields are not completed yet: Designee's name, Phone number, Personal identification number (PIN).' A format error gives the generic 'Correct the highlighted fields before saving.' and blocks the save, unlike the other Personal forms which save partial data.
  - Evidence: form-third-party-designee.component.ts:97, 115 (class lines 135-271)
  - Recommendation: Save partial data here too; mark the three boxes required once Yes is chosen; name the field in the error. (S18, S23)
- **[Low / accessibility / effort S]** Radio group is properly named here (role=radiogroup, aria-labelledby) - better than Identification/Address. Help icons are still <i role=button> with click-only handlers; the eye toggle is a real button.
  - Evidence: template lines 43-63
  - Recommendation: Keep this radio pattern as the model for the other forms; make help icons buttons. (S25)

## Proposed form

1. **Crypto and other digital assets** - shown when: always
   - see digital-assets-taxpayer
   - _First question of the merged page._
2. **$3 for the presidential campaign fund** - shown when: always
   - see presidential-election-campaign-taxpayer
   - _Second question._
3. **Someone the IRS can talk to** - shown when: always
   - Do you want to name someone the IRS can call about this return? (optional) Yes / No
   - _Unanswered = No. Hint line with examples._
4. **Their details** - shown when: answer is Yes
   - Their full name
   - Their phone number
   - A 5-digit number they choose
   - _Widths 320 / 200 / 96. Short note on what they can and cannot do and when the permission ends. The three boxes are required once Yes is chosen._
5. **Page actions** - shown when: always
   - Back / Save / Save and continue
   - _Continue returns to the overview, which shows what is left._

## Label rewrites

| Current | Proposed | Why |
|---|---|---|
| Third party designee / Third Party Designee (sidebar, title) | Someone the IRS can talk to (row on 'Final questions') | Purpose, not IRS term. |
| Do you want to allow another person to discuss this return with the IRS? | Do you want to name someone the IRS can call about this return? (optional) | Concrete; optional marked. |
| If you want to allow a friend, family member, or any other person you choose to discuss this tax return with the IRS, select Yes and fill in the information below. | For example a family member or friend who helps you with taxes. | One hint line instead of restating the question. |
| Designee's name | Their full name | Plain. |
| Phone number | Their phone number | Whose number is otherwise unclear (the Address screen also has 'Phone number'). |
| Personal identification number (PIN) | A 5-digit number they choose | Stops confusion with the Identity Protection PIN and bank PINs. |
| Phone number outside the U.S. | (remove - detect from the number) | One less control. |
| This authorization ends no later than April 18, 2028. | This permission ends automatically on April 18, 2028. | Plain; shown after Yes. |
| Correct the highlighted fields before saving. | Check their phone number - it needs 10 digits. | Names the field and the fix. |

## Notes and help

| Current | Action | Proposed |
|---|---|---|
| If you want to allow a friend, family member, or any other person you choose to discuss this tax return with the IRS, select Yes and fill in the information below. This authorization ends no later than April 18, 2028. | shorten | Before Yes: 'For example a family member or friend who helps you with taxes.' After Yes: 'They can answer the IRS's questions about this return. They cannot sign for you or receive your refund. This permission ends automatically on April 18, 2028.' |
| Help: Personal identification number (PIN) - 52 words ('Any five digits the designee chooses as their personal identification number. The designee uses it to identify themselves when they talk to the IRS...') | keep | Keep, with a first line: 'This is not your Identity Protection PIN and not a bank PIN.' |
| Help: Third party designee - 55 words ('Answer Yes if you want to allow your preparer, a friend, a family member...') | shorten | Drop 'your preparer' (self-filing product); add what the person can and cannot do. |

## Hide when not relevant

| What | Hide when | The app already knows from |
|---|---|---|
| Spouse copy of this screen | Joint return (one designee per return) | filing-status filingStatus; the screen's own text already states it |
| Checklist requirement for the Yes/No | Always - optional on Form 1040 | utils/personal-requirements.ts designee rule |
| 'Phone number outside the U.S.' checkbox | Always - infer from the number typed | phone input |
| Authorisation end-date sentence | Until Yes is chosen | allowDesignee answer |

## Ask once

| Question | Also asked on | Should live on |
|---|---|---|
| Phone number | Address ('Phone number' - the filer's own) | Different facts; label them 'Your phone' and 'Their phone' so they are not confused |
| PIN | Identification ('Identity Protection PIN (IP PIN)'); future e-file signature PIN | Different facts; distinct names required |

## Fill in for the user

| Field | From | How shown |
|---|---|---|
| Designee name, phone | Uploaded 2025 Form 1040 page 2 (if the reader extracts it) or last year's return in the app | 'Last year you named Jane Smith - use again?' (one click) |
| Yes/No | No answer | Filed as No |

## Input speed

- Typical user: Self-filer who names nobody
- Today: 1 page, about 55 words read, 1 click No, Save (2 clicks), then a dead end without Next
- After: 0 clicks (unanswered = No) or 1 click on the merged page
- Biggest saving: Not requiring an answer; sharing a page and a Save with the other two Form 1040 questions.

## Quick wins

- Add the missing Next / continue button.
- One title, sentence case; drop the repeated paragraph.
- Rename the PIN box and add 'not your Identity Protection PIN'.
- Do not count the Yes/No toward checklist completion.
- Hide the spouse copy on a joint return.
- Replace the 'outside the U.S.' checkbox with detection.
- Allow partial save like the other Personal forms.

## Bigger changes

- Merge into the three-question page on the shared page frame.
- Offer last year's designee for reuse.

## Questions for the owner

- May an unanswered designee question be filed as No?
- Should this question move to the final review/filing step, next to the signature area where it sits on Form 1040?
- The help mentions 'your preparer' although the product is self-filing only - remove?

## Possible defects

- No Next button on the last Personal screen (Prev / Save only).
- A format error blocks saving ('Correct the highlighted fields before saving.') while other Personal forms save partial data.
- Spouse copy is listed and counted on a joint return although it does not apply.
- Title 'Third Party Designee' vs sidebar 'Third party designee'; help icons grey here, green elsewhere.
- In the expanded capture 'Phone number outside the U.S.' is ticked and the placeholder switches to a UK number - capture set-up, but it shows the checkbox silently changes the accepted format.

## Suggestions for the standard

- Add to S20 glossary: plain replacements for 'third party designee', 'designee', 'PIN' (three different PINs exist in the app - each needs its own name).
- Add to S4: the last screen of a section still has 'Save and continue'.
- Add: an explanatory sentence about consequences appears when the option is chosen, not before.

## Tax wording to verify

- The designee's authority is limited (give missing information, call about processing/refund/payments, receive copies of notices on request, respond to math-error notices); it is not a power of attorney. Plain text must not overstate or understate it - check against the 2026 Form 1040 instructions.
- The authorisation ends on the due date (without extensions) of the following year's return - April 18, 2028 is computed for tax year 2026; keep it computed, not typed.
- The 5-digit number is chosen by the designee, any five digits; do not suggest it is issued by the IRS.
- On a joint return there is one designee for the return.

## Not checked

- Spouse copy screenshot was not opened; behaviour on a joint return taken from the component text.
- Error states: from code, not seen.
- third-party-designee-taxpayer.yaml not compared line by line.
- Whether the uploaded-1040 reader extracts last year's designee.
- first_question_y_px is measured from the top of the content area (below the 57 px top bar), like data/metrics; y values quoted in findings from screenshots include the top bar.

