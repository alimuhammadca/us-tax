# Credits after disallowance

- Tab: taxpayer | Section: Applications | Form id: `form8862`
- Component: `C:/us-tax/us-tax-ui/src/app/forms/form-form8862.component.ts:91`
- Spouse copy: `form8862-spouse` - Same component. On a joint return: a box 'Joint return' with one sentence ('A joint return has one Form 8862, on <name>'s Credits after disallowance') plus Save. On separate returns the spouse's own questions. From code.
- Purpose: If the IRS refused one of three credits in an earlier year, this collects the few facts that prove you qualify again.
- Who needs it: Only someone whose earned income credit, child tax credit or American opportunity credit was reduced or denied before (not for a math error) and who claims it again. Very rare. Today every filer sees it.
- Proposed name: **Credit denied in an earlier year** - Only if the IRS cut or refused your earned income credit, child credit or college credit before.
- Placement: merge with ctc-actc-screening and the denial blocks of Earned income credit / Education credits; move to the credits area (Deductions and credits); list only when it applies.

## Scores (1 poor - 5 good)

| Area | Score | Why |
|---|---|---|
| layout | 3 | Clean when empty; a bullet's link in brackets breaks over two lines. |
| language | 2 | 'disallowance', '(line 2)', 'Part II/III/IV', 'Section B', '(19a)', 'Line 4 - qualifying child of another person'. |
| sections | 3 | Sections follow the IRS form's Parts, which is a fair grouping, but titles are form addresses. |
| flow | 2 | The gate answers are on three other screens; the user is bounced out and back. |
| speed | 4 | Almost everything is worked out; a 'Use 365' shortcut exists for days. |
| relevance | 1 | A no-input 'not needed' page is listed for every filer, with Save. |
| consistency | 3 | Shared frame; amber warnings and grey notes as elsewhere in this batch; no page-level differences. |

## Today

As captured (nobody denied): a 39-word intro and one box 'Credits disallowed before (line 2)' with three bullets, each '<credit>: not disallowed for an earlier year, or no Form 8862 needed (<link>)', then 'Form 8862 isn't needed: ...'. Reset and Save follow although the page has no field. From code, not seen: when a credit needs the form, up to three more boxes appear - 'Earned income credit (Part II)', 'Child tax credit and credit for other dependents (Part III)', 'American opportunity credit (Part IV)'. The answers that decide this live on three other screens.

| Section | Opens when | Questions | Remark |
|---|---|---|---|
| Credits disallowed before (line 2) | always | 0 | Read-only status of three credits with links to three other screens. |
| Earned income credit (Part II) | Earned income credit screen says denied and proof needed (from code, not seen) | 4 | 1 Yes/No; then days per child (one box per child) and 1-2 'days your main home was in the United States' boxes; several read-only facts with line numbers. |
| Child tax credit and credit for other dependents (Part III) | Child Tax Credit settings says denied and proof needed (from code, not seen) | 1 | One citizen/resident Yes/No per dependent. |
| American opportunity credit (Part IV) | Education credits says denied and proof needed (from code, not seen) | 0 | Read-only list of students: 'eligible student (19a) Yes; claimed for 4 earlier years (19b) No'. |

Counts: sections 1, questions default 0, questions all open 5, help icons 1, notes 2, words all open 140, height default px 856, height expanded px 856, first question y px 0

## Findings

- **[High / relevance / effort S]** Every filer has a sidebar item 'Credits after disallowance' that opens to three lines saying 'not disallowed for an earlier year, or no Form 8862 needed' and 'Form 8862 isn't needed'. Reset and Save are offered with nothing to reset or save. The 'expanded' capture is identical to the default one (856 px).
  - Evidence: screens/applications/form8862.default.png = form8862.expanded.png; metrics counts.controls 0
  - Recommendation: List the screen only when one of the three credits is claimed and a denial was reported; otherwise nothing. (S5,S7)
- **[High / flow / effort L]** The page cannot be answered here: each bullet ends in a link ('Earned income credit', 'Child Tax Credit settings', 'Education credits') where the denial is reported. After answering there the user must come back to find new boxes.
  - Evidence: component :109-120
  - Recommendation: Ask 'which credit was denied, why, which year, allowed since' on this one screen and drop the three copies elsewhere. (S8,S11)
- **[Medium / language / effort S]** Title 'Credits after disallowance'; box titles 'Credits disallowed before (line 2)', 'Earned income credit (Part II)', '... (Part III)', '... (Part IV)'; notes 'Line 4 - qualifying child of another person: not answered on Earned income credit', 'No child has 183 days, so the credit is figured without a qualifying child (Section B):', 'eligible student (19a) Yes; claimed for 4 earlier years (19b) No'.
  - Evidence: component :109, :124, :146, :162, :191, :218
  - Recommendation: Plain titles ('Earned income credit - show you qualify'); move line and part numbers to help. (S14,S20)
- **[Medium / language / effort S]** 'Was the only reason the credit was reduced or disallowed that you reported the earned income or investment income incorrectly?' (21 words, hard to parse).
  - Evidence: component :130 (from code, not seen)
  - Recommendation: 'Was the credit cut only because an income amount on your return was wrong?' (S14,S20)
- **[Low / layout / effort S]** Second bullet: the opening bracket ends line 1 and the link starts line 2 - 'needed (' / 'Child Tax Credit settings ->)'.
  - Evidence: screens/applications/form8862.default.png (y about 405-423)
  - Recommendation: Drop the brackets; put the link as 'Change on ...' at the end of each line, or remove the list. (S19)
- **[Low / prefill / effort S]** Good: days a child lived with you offers 'Lived with you all year (Dependents): 365 Use'; ages and 'can be claimed' come from Identification and Standard or itemized deductions; students come from Education credits.
  - Evidence: component :154-155, :176-180 (from code, not seen)
  - Recommendation: Keep, but fill 365 directly (shown as 'from Dependents - change') instead of a hint plus a 'Use' link. (S9,S26)
- **[Medium / validation / effort S]** Verdicts appear as small amber text: 'Fewer than 183 days: the earned income credit can't be claimed.', 'Then the credit can't be claimed for <name>.'. They are consequences, shown in the same style as warnings on other screens.
  - Evidence: component :182, :208, :339-341 (from code, not seen)
  - Recommendation: A clear result line per credit: 'You can claim it' / 'You can't claim it this year because ...'. (S13,S23)
- **[Medium / defect / effort S]** The issues review reports that FORM_8862_* flags have no 'take me there' button by omission, so a user told that Form 8862 is required may not be led to this screen.
  - Evidence: findings/issues_and_overrides.md:62, :409 (not re-verified; data/flag-form-links.ts does list FORM_8862_EIC_REQUIRED, _CTC_REQUIRED, _AOTC_REQUIRED)
  - Recommendation: Re-check which FORM_8862 codes lack a link.
- **[Low / consistency / effort S]** Days boxes accept 0-366 with placeholder 'Days'; 2026 has 365 days.
  - Evidence: component :152, :166 [max]=366 (from code)
  - Recommendation: Cap at the days in the tax year. (S23)
- **[Medium / accessibility / effort M]** Help icons are <i> elements with click handlers only (from code); a help icon sits inside a sentence ('Line 4 - ...: <strong>..</strong> (i)').
  - Evidence: component :143-145
  - Recommendation: Real buttons; help beside a label, not inside running text. (S25)

## Proposed form

1. **Which credit** - shown when: the return claims at least one of the three credits
   - Has the IRS ever cut or refused one of these for you (2016 or later for child credits)? Tick any: Earned income credit / Child tax credit or credit for other dependents / American opportunity (college) credit / None
   - _'None' ends the screen. Only credits actually on the return are offered._
2. **What happened (per ticked credit)** - shown when: a credit is ticked
   - What reason did the IRS letter give?
   - Which tax year was the denied claim for? (only for 'ignored the rules' / 'fraud')
   - Since then, have you claimed it again and received it?
   - _Result line per credit: nothing more needed / banned until <year> / questions below._
3. **Earned income credit - show you qualify** - shown when: EIC needs proof
   - Was the credit cut only because an income amount on your return was wrong? Yes / No
   - (if No) For each child: days <name> lived with you in the United States in 2026 - filled with 365 when Dependents says all year
   - (if no child reaches 183) Days your main home was in the United States; your spouse's days on a joint return
   - _Ages and 'can be claimed as a dependent' shown read-only with source._
4. **Child credits - show you qualify** - shown when: child credit needs proof
   - Is <name> a U.S. citizen, U.S. national or U.S. resident? (per child)
5. **College credit** - shown when: AOTC needs proof
   - Read-only: each student and whether they qualify, from Education credits (change)
   - _No input._
6. **Result** - shown when: always when listed
   - We will add Form 8862 to your return for: <credits>
   - _S13._

## Label rewrites

| Current | Proposed | Why |
|---|---|---|
| Credits after disallowance | Credit denied in an earlier year | 'Disallowance' is not an everyday word. |
| Credits disallowed before (line 2) | Which credits did the IRS cut or refuse before? | A question, no line number. |
| Was the only reason the credit was reduced or disallowed that you reported the earned income or investment income incorrectly? | Was the credit cut only because an income amount on your return was wrong? | Shorter. |
| Days your main home was in the United States (line 9a) | How many days in 2026 was your main home in the United States? | Question form; no line number. |
| <child name> (label of a days box) | How many days in 2026 did <name> live with you in the United States? | The box label is only a name today; the question is in a paragraph above. |
| Is <name> a U.S. citizen, U.S. national or U.S. resident? (child) | Is <name> a U.S. citizen, U.S. national or U.S. resident? | Drop the trailing '(child)' / '(other dependent)'. |
| Earned income credit (Part II) | Earned income credit - show you qualify again | Plain. |
| American opportunity credit (Part IV) | College credit (American opportunity credit) - your students | Plain first. |

## Notes and help

| Current | Action | Proposed |
|---|---|---|
| If the IRS reduced or disallowed your earned income credit, child tax credit or American opportunity credit for an earlier year, you must show you qualify again to claim it for 2026. Most of that form is filled in from the return; answer the few questions below. | shorten | If the IRS cut or refused one of these credits before, we need a few facts to show you qualify again. |
| Form 8862 isn't needed: no credit on the return was reduced or disallowed for an earlier year, other than for a math or clerical error. | cut | (the screen is not shown in this case) |
| Line 4 - qualifying child of another person: not answered on Earned income credit | merge | Show the answer from Earned income credit as a plain sentence with 'change', or ask it here if unanswered. |
| No child has 183 days, so the credit is figured without a qualifying child (Section B): | shorten | No child lived with you for more than half the year, so we need this about you: |

## Hide when not relevant

| What | Hide when | The app already knows from |
|---|---|---|
| Whole screen | None of EIC / child credits / AOTC is claimed, or no denial reported | earned-income-credit-*, ctc-actc-screening-*, education-credits-* answers (component :383-392) and the computed return |
| Spouse copy | Joint return | Filing status (jointSpouseCopy) |
| Days-at-home boxes | A child has 183 days or more | this form (childMeetsDays) |

## Ask once

| Question | Also asked on | Should live on |
|---|---|---|
| Denied before / reason / year / allowed since | Earned income credit, Child Tax Credit settings, Education credits | This screen |
| Could you be the qualifying child of another person (line 4) | Earned income credit | Earned income credit (show read-only here) |

## Fill in for the user

| Field | From | How shown |
|---|---|---|
| Days each child lived with you | Dependents (months lived with you = 12, or born in 2026) | Filled in, 'from Dependents - change' |
| Age, can be claimed as dependent | Identification, Standard or itemized deductions | Read-only facts |
| Students | Education credits | Read-only list |

## Input speed

- Typical user: Any filer (never denied)
- Today: Estimate: 1 sidebar click to find a page that says it is not needed; 0 typed.
- After: 0 - not listed.
- Biggest saving: For the rare denied filer: one screen instead of four.

## Quick wins

- Hide when not needed.
- Remove Reset/Save when there is no field.
- Plain titles without '(line 2)' / '(Part II)'.
- Fill 365 days directly.

## Bigger changes

- Single denied-credit screen that owns the gate questions for all three credits.

## Questions for the owner

- Same as Child Tax Credit settings: may the three 'denied before' blocks be merged into this screen?

## Possible defects

- Days boxes allow 366 in a 365-day year (:152, :166, from code).
- issues_and_overrides.md reports FORM_8862_* flags without a jump link - to re-verify.
- shell.component.ts:2233 shows the Form 8862 return form unconditionally (TEMP debug toggle; known).

## Suggestions for the standard

- A screen with no input must not show Save / Reset.
- Result lines ('you can / can't claim') need their own style, separate from warnings.

## Tax wording to verify

- 'Cut or refused' must map to IRS 'reduced or disallowed' and exclude math or clerical errors.
- The 183-day (more than half the year) test and the Form 8862 line 7/9 wording should stay exact in help.
- 'U.S. citizen, U.S. national or U.S. resident' must not be shortened.

## Not checked

- Parts II-IV were not captured (the test user has no denial) - analysed from code only.
- Help texts (data/credits-after-disallowance-help.ts) not read.
- questions_all_open (5) is a from-code estimate for one child; words is an estimate.
- first_question_y_px is 0 because the captured page has no question.

