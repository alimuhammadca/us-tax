# Child Tax Credit settings

- Tab: taxpayer | Section: Applications | Form id: `ctc-actc-screening-taxpayer`
- Component: `C:/us-tax/us-tax-ui/src/app/forms/form-ctc-actc-screening.component.ts:55`
- Spouse copy: `ctc-actc-screening-spouse` - Same component. On a joint return it shows one sentence only ('On a joint return these questions are answered once, for both of you, on <name>'s Child Tax Credit settings') and still has a Save button with nothing to save. On separate returns it asks the same questions with 'your spouse's'. From code; spouse screenshot not opened.
- Purpose: Tells the app whether the IRS cut or refused your child tax credit in an earlier year, because then extra proof is needed before you can claim it again.
- Who needs it: Only someone who claims a child or other dependent this year AND had the credit reduced or denied for a year after 2015. Very rare. Today every filer sees it, with or without children.
- Proposed name: **(no item of its own) - part of 'Credit denied in an earlier year'** - Only for people whose child credit the IRS cut or refused in an earlier year.
- Placement: merge with form8862 (and the denial blocks on Earned income credit and Education credits) into one 'Credit denied in an earlier year' screen in the credits area - today the topic is spread over four screens.

## Scores (1 poor - 5 good)

| Area | Score | Why |
|---|---|---|
| layout | 3 | Short page, but the one question starts at y=518 (below the 500 px line), full-width boxes 993 px wide, a 298 px select beside empty space. |
| language | 2 | 'settings', 'Schedule 8812', 'line 19', 'line 28', 'Bona fide resident', 'Form 8862', 'Reckless or intentional disregard of the rules' - none explained on the page. |
| sections | 2 | Two of three boxes hold no question; the name 'settings' does not say what the page is about. |
| flow | 3 | The question order is right (denied? why? year? allowed since?) but the user is then sent to a second screen (Credits after disallowance) to finish the same topic. |
| speed | 3 | One click and Save for nearly everyone - but it is a click nobody should need. |
| relevance | 1 | Shown to a filer with no children; shows a Puerto Rico box to everyone; asks 'allowed since Form 8862' even after 'A math or clerical error'. |
| consistency | 3 | Uses the shared frame, but small radios, grey borderless year box beside a white bordered select, two note colours in one box. |

## Today

The page opens with a 39-word intro and three boxes. Box 1 is status text only ('No child qualifies for the child tax credit. From Dependents' and 'On the last computed return: line 19 ... $0, line 28 ... $0'). Box 2 holds the only question: 'Did the IRS reduce or deny your child tax credit, additional child tax credit or credit for other dependents for a year after 2015?' - Yes opens a reason pick list, a year box (two of the four reasons) and 'Since then, was Form 8862 filed and the credit allowed?'. Box 3 'Bona fide resident of Puerto Rico' is one read-only sentence that points to another screen. Reset and Save sit under the three boxes; there is no Back or Next.

| Section | Opens when | Questions | Remark |
|---|---|---|---|
| Qualifying children and other dependents | always | 0 | Two status sentences in two different greys; no input. |
| Credit reduced or denied before | always | 4 | 1 question by default; Yes adds reason, year (only for 2 reasons) and 'allowed since'. Asked even when no child qualifies. |
| Bona fide resident of Puerto Rico | always | 0 | Read-only sentence, 'Not answered yet - whether you lived in a U.S. territory is asked on Income earned in a US territory'. Shown to everyone. |

Counts: sections 3, questions default 1, questions all open 4, help icons 5, notes 5, words all open 160, height default px 856, height expanded px 987, first question y px 518

## Findings

- **[High / relevance / effort S]** A filer with no dependents sees 'No child qualifies for the child tax credit.' and, directly under it, is asked 'Did the IRS reduce or deny your child tax credit ...?'. From code, saving without answering returns 'Saved. Still to answer: whether the credit was reduced or denied before'.
  - Evidence: screens/applications/ctc-actc-screening-taxpayer.default.png; component :77-88, :311
  - Recommendation: Do not list this screen (and do not nag on Save) unless at least one dependent is marked as qualifying for the child tax credit or the credit for other dependents. (S5,S7)
- **[Medium / relevance / effort S]** Box 3 'Bona fide resident of Puerto Rico' is shown to every filer and reads 'Not answered yet - whether you lived in a U.S. territory is asked on Income earned in a US territory'. It has no input.
  - Evidence: screens/applications/ctc-actc-screening-taxpayer.default.png (y about 700-770); component :112-120
  - Recommendation: Remove the box. If the person is a Puerto Rico resident, say so in one line inside the result ('Counted the Puerto Rico way because you lived there all year - change'). (S7,S10)
- **[Medium / relevance / effort S]** After 'Why was it reduced or denied?' = 'A math or clerical error' the page still asks 'Since then, was Form 8862 filed and the credit allowed?' although the help says a math error needs no Form 8862.
  - Evidence: component :104 (no condition on the reason); help text 'A math or clerical error needs no Form 8862' (from code, not seen with that reason picked)
  - Recommendation: Hide the 'allowed since' question when the reason is a math or clerical error; show a one-line result instead ('Nothing more is needed'). (S6,S7)
- **[High / flow / effort L]** The same four 'denied before' questions exist three times (here, on Earned income credit and on Education credits) and a fourth screen, Credits after disallowance, collects the proof. A link under the last question says 'Form 8862 is filled in on Credits after disallowance'.
  - Evidence: component :106-108; findings/deductions.md:232-233
  - Recommendation: One screen 'Credit denied in an earlier year' that asks once which credits were denied and then asks the proof questions in place. See proposed_structure and the form8862 file. (S8,S6)
- **[Medium / language / effort S]** Sidebar and title say 'Child Tax Credit settings'. A user looking to claim the credit finds no children here and no amount to enter; a user who was denied would not look under 'settings'.
  - Evidence: shell.component.ts:1157; component :59
  - Recommendation: If the screen survives, call it by its one question: 'Child tax credit - denied before?'. (S1,S14,S20)
- **[Medium / language / effort S]** Intro: 'The child tax credit, the credit for other dependents and the additional child tax credit are figured on Schedule 8812 from Dependents and the return. Answer the few questions the return can't answer.' Status line: 'On the last computed return: line 19 (child tax credit and credit for other dependents) $0, line 28 (additional child tax credit) $0.'
  - Evidence: data/ctc-settings-help.ts:43-45; component :271-274
  - Recommendation: Intro: 'We work out your child credits from the children you entered. One thing we can't know is below.' Result: 'Child credits on your return so far: $2,200 (of which $1,700 can be paid as a refund)'. (S20,S21,S13)
- **[High / language / effort S]** 'Year of the IRS final decision' - the help says to enter the TAX YEAR the denied claim was for ('your 2025 claim was denied in December 2026 - enter 2025'). The label invites 2026.
  - Evidence: component :98; data/ctc-settings-help.ts ctcPriorDeterminationYear
  - Recommendation: Label: 'Which tax year was the denied claim for?' with the example under the box. (S14,S21)
- **[Medium / layout / effort S]** First (only) question at y=518: title 196, rule, 2-line intro, then a status box 123 px high sits above the question box. Boxes are 993 px wide for a Yes/No.
  - Evidence: data/metrics/ctc-actc-screening-taxpayer.default.json (controls[0].y 518.1, card.w 1057)
  - Recommendation: Put the question first; show the children/result line after it; cap the column at about 800 px. (S2,S3)
- **[Medium / consistency / effort M]** Box 1 has two note styles side by side: 'No child qualifies ... From Dependents' in pale grey (the same class is measured at about 2.6:1 in findings/visual_shell.md VS-37) and the computed line in darker 12.8 px grey. The reason select is white, bordered, 39 px, radius 6; money and text boxes on sibling screens are grey, borderless, 41 px, radius 8.
  - Evidence: screens/applications/ctc-actc-screening-taxpayer.expanded.png; metrics expanded controlHeights 39
  - Recommendation: One note style at 4.5:1 or better; one field skin. (S16,S22)
- **[Low / layout / effort S]** In the open state the select's bottom edge (y about 670) almost touches the next question label 'Since then, was Form 8862 filed ...' (y about 679): 9 px, against 28-36 px between other questions.
  - Evidence: screens/applications/ctc-actc-screening-taxpayer.expanded.png
  - Recommendation: 24 px between questions everywhere. (S19)
- **[Low / other / effort S]** Reset and Save are shown on a page whose spouse copy (joint return) has no input at all; 'Clear' on the box for one Yes/No needs a confirm dialog ('Clear this section? ... cannot be undone').
  - Evidence: component :85, :124, :289
  - Recommendation: No Save without a field; no Clear button on a single-question box. (S10,S24)
- **[Medium / accessibility / effort M]** Help icons are <i role='button' tabindex='0'> with a click handler only in the template; from code there is no key handler, so Enter/Space may not open help. Radios are 20 px PrimeNG circles.
  - Evidence: component :93, :132 (from code, not tested live)
  - Recommendation: Make help a real button; use the two-button Yes/No. (S17,S25)

## Proposed form

1. **Who counts (read-only)** - shown when: at least one dependent qualifies
   - Children counted for the child tax credit: Maya, Leo - from Dependents (change)
   - _One line, not a box. If nobody qualifies the whole screen is not listed._
2. **Denied before?** - shown when: always (when the screen is listed)
   - Has the IRS ever cut or refused a child credit you claimed (for 2016 or a later year)? Yes / No
   - _First thing on the page; 'Most people answer No' as a hint, not a default._
3. **What happened** - shown when: step 2 = Yes
   - What reason did the IRS letter give? (4 choices)
   - Which tax year was the denied claim for? (only for 'ignored the rules' or 'fraud')
   - Since then, have you claimed the credit again and received it? (not for a math mistake)
   - _Result line after each answer: 'Nothing more needed' / 'You can't claim the credit for 2026 and 2027' / 'Two more questions below'._
4. **Show you qualify again** - shown when: proof is needed
   - For each child: Is <name> a U.S. citizen, U.S. national or U.S. resident? Yes / No
   - _This is today's Form 8862 Part III question, asked here instead of on a second screen._

## Label rewrites

| Current | Proposed | Why |
|---|---|---|
| Child Tax Credit settings | Child tax credit - denied before? | Says what the page asks. |
| Did the IRS reduce or deny your child tax credit, additional child tax credit or credit for other dependents for a year after 2015? | Has the IRS ever cut or refused a child credit you claimed (for 2016 or a later year)? | Shorter; 'child credit' covers the three names, which go in help. |
| Why was it reduced or denied? | What reason did the IRS letter give? | Tells the user where the answer is. |
| A math or clerical error | A simple mistake in the numbers (math or clerical error) | Plain first, IRS term kept. |
| Reckless or intentional disregard of the rules | The IRS said I ignored the rules (reckless or intentional disregard) | Plain first, IRS term kept. |
| Year of the IRS final decision | Which tax year was the denied claim for? | Matches what the calculation needs (help text example). |
| Since then, was Form 8862 filed and the credit allowed? | Since then, have you claimed the credit again and received it? | No form number needed to answer. |
| Qualifying children and other dependents | Who counts for the credit | Plain. |
| Bona fide resident of Puerto Rico | (remove; one line only for Puerto Rico residents) | Not a question; irrelevant to almost everyone. |

## Notes and help

| Current | Action | Proposed |
|---|---|---|
| The child tax credit, the credit for other dependents and the additional child tax credit are figured on Schedule 8812 from Dependents and the return. Answer the few questions the return can't answer. | shorten | We work out your child credits from the children you entered. We only need to know one more thing. |
| On the last computed return: line 19 (child tax credit and credit for other dependents) $0, line 28 (additional child tax credit) $0. | shorten | Child credits on your return so far: $X. |
| Not answered yet - whether you lived in a U.S. territory is asked on Income earned in a US territory. | cut |  |
| Form 8862 is filled in on Credits after disallowance. | merge | Ask the follow-up questions right here (see proposed_structure). |
| Help 'Credit reduced or denied before' (about 95 words, two paragraphs, 3 sources) | shorten | The IRS sends a letter when it cuts or refuses a credit. If that happened to you, you must show you qualify before you can get the credit again. A simple math mistake does not count. Example: your 2024 credit was refused because the child did not live with you - answer Yes. |

## Hide when not relevant

| What | Hide when | The app already knows from |
|---|---|---|
| The whole screen and its checklist entry | No dependent has qualifiesForCTC or qualifiesForODC | Dependents list (personalData.listDependents, fields qualifiesForCTC / qualifiesForODC) - the component already reads it at :264-265 |
| Puerto Rico box | Always, unless Income earned in a US territory says Puerto Rico, bona fide resident all year | possession-residence-exclusion-taxpayer / -spouse (component :34-39) |
| 'Allowed since' question | Reason = math or clerical error | ctcPriorDisallowanceReason on this form |
| Spouse copy | Joint return | Filing status (already used: jointSpouseCopy) |

## Ask once

| Question | Also asked on | Should live on |
|---|---|---|
| Was a credit reduced or denied before / why / year / allowed since | Earned income credit (EIC denial block), Education credits (AOTC denial block), then Credits after disallowance | One screen 'Credit denied in an earlier year' |

## Fill in for the user

| Field | From | How shown |
|---|---|---|
| Children who count | Dependents | Read-only names with 'change' link (exists today as a sentence) |
| Puerto Rico resident | Income earned in a US territory | Read-only line only when Yes |

## Input speed

- Typical user: Parent of two, never denied a credit
- Today: Estimate: open the screen from Applications, read about 80 words, 1 radio click, Save - 3 clicks, 0 typed; and a 'Still to answer' warning if skipped.
- After: Estimate: 1 click inside the children/credits step, or 0 if the question moves to a single 'anything unusual?' list.
- Biggest saving: Filers without children never see the screen.

## Quick wins

- Hide the screen when no dependent qualifies.
- Remove the Puerto Rico box.
- Hide 'allowed since' for a math error.
- Relabel the year box.
- Darken the pale note.

## Bigger changes

- One denied-credit screen for the three credits, with the Form 8862 questions inline.

## Questions for the owner

- May the denied-before question for all three credits be asked once on a single screen (it is three questions on three screens today)?
- Should the question be skipped entirely unless the user ticks 'the IRS denied a credit before' on Select tax scenarios?

## Possible defects

- 'Since then, was Form 8862 filed and the credit allowed?' is shown for the reason 'A math or clerical error' (component :104, from code).
- 'Year of the IRS final decision' label conflicts with its help (tax year of the claim) - a user may enter the calendar year of the letter and get the ban period wrong by one year.
- Save shows 'Still to answer' to a filer with no qualifying child (:311, from code).

## Suggestions for the standard

- A rule for read-only status boxes: a section that only reports another screen's answer is a line, not a card.
- A rule that a form is not listed in the sidebar when its precondition (a dependent, a business, a joint return) is missing.

## Tax wording to verify

- 'Child credit' as a short name must still cover the child tax credit, the additional child tax credit and the credit for other dependents (2026 Instructions for Schedule 8812).
- 'For 2016 or a later year' must keep the IRS 'for a year after 2015'.
- The 2-year and 10-year bans count from the tax year of the final determination (Instructions for Form 8862) - keep the example.

## Not checked

- Help popups read from data/ctc-settings-help.ts, not opened live.
- Spouse screenshot not opened; spouse behaviour from code.
- words_all_open is an estimate (text characters / 6).
- Keyboard behaviour of help icons not tested live.
- The year box (only for two reasons) was not in the capture.

