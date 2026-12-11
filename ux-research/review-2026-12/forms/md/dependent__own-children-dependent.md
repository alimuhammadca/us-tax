# Own children

- Tab: dependent | Section: Personal (dependent tab) | Form id: `own-children-dependent`
- Component: `us-tax-ui/src/app/forms/form-dependent-own-children.component.ts:64 (template 64-141)`
- Purpose: Lists the children of your dependent (your grandchildren, for example) who lived with the dependent, so the dependent's own tax return can claim the earned income credit for them.
- Who needs it: Only a dependent who (a) files their own return, (b) has earned income and (c) has a child of their own living with them - very rare. It cannot apply to a young child at all.
- Proposed name: **<name>'s children (shown only when it can apply)** - Only if Sample has a child of their own living with them - it can give Sample the earned income credit on Sample's own return.
- Placement: move behind the '<name>'s own tax return' screen (a gated follow-up), out of the always-on Personal list - it applies to very few dependents.

## Scores (1 poor - 5 good)

| Area | Score | Why |
|---|---|---|
| layout | 3 | Tidy 3-column card that fits one window, but full width, 298 px boxes for SSN / date / a 0-12 number, and the third box of row 2 drops 17 px because its label wraps. |
| language | 3 | Mostly plain, but the title 'Own children' does not say whose, the intro uses 'earned income credit' without explaining, and the questions say 'the child' although a first name has just been typed. |
| sections | 4 | One card per child with Clear / Remove and Add at the bottom - the pattern the standard wants; only the collapsed summary is missing. |
| flow | 3 | Sensible order inside the card; no gate question, no Back / Next. |
| speed | 3 | Six typed fields per child are unavoidable; student and disabled are asked even when the date of birth makes them irrelevant. |
| relevance | 1 | Listed for every dependent, including a 6-year-old and one with no own return; nothing checks age or the own-return switch. |
| consistency | 3 | SSN is unmasked with placeholder '123-45-6789' (Dependent form: masked, '###-##-####'); no required marks; student question worded differently from the Dependent form. |

## Today

A dependent-only screen (form-dependent-own-children; not a family-head copy). It opens as a title 'Own children (Sample)', one intro line with a help icon and an 'Add a child' button - a clean empty state. Each added child is a card 'Child 1' with Clear and Remove, six boxes in two rows of three (first name, last name, Social security number, date of birth, relationship to Sample, months lived with Sample in the United States) and two Yes/No questions. It is listed under Personal for every saved dependent, whatever their age and whether or not they file their own return. Buttons are Reset and Save.

| Section | Opens when | Questions | Remark |
|---|---|---|---|
| (intro + Add a child) | always | 0 | good empty state |
| Child 1 (repeats) | after 'Add a child' | 8 | 6 boxes + student + disabled; no summary line when not being edited |

Counts: sections 1, questions default 0, questions all open 8, help icons 2, notes 1, words all open 70, height default px 856, height expanded px 856, first question y px 380

## Findings

- **[High / relevance / effort S]** This screen is for the dependent's OWN tax return, yet it is listed for every saved dependent - including one for whom no own return is being prepared. In the screenshots the sidebar's Tax Return section says 'Dependent is claimed on the parents' return' while this screen sits a few lines above it. For a 6-year-old dependent the parent is shown a screen about that child's children.
  - Evidence: us-tax-ui/src/app/shell/shell.component.ts:1583-1634 (dependent lists depend only on dependentId); screenshots: sidebar of any dependent__*.expanded.png
  - Recommendation: Show it only after the user has said <name> needs their own return (the app already has that fact); otherwise leave it out of the sidebar and checklist. (S7 S5)
- **[High / relevance / effort S]** Nothing uses the dependent's age. The earned income credit with a qualifying child needs the dependent to be older than the child and to have a child at all; a dependent aged under about 13 cannot have 'own children' in any practical case, yet the item sits second in the sidebar, right under 'Dependent'.
  - Evidence: sidebar in dependent__own-children-dependent.expanded.png (Personal: Dependent, Own children); us-tax-ui/src/app/shell/shell.component.ts:1583-1586
  - Recommendation: Hide by age and own-return; reach it from one line on the own-return screen: 'Does <name> have a child of their own living with them?'. (S7 S6)
- **[Medium / language / effort S]** Title and sidebar say 'Own children' / 'Own children (Sample)'. Read on a parent's screen it sounds like the parent's own children. The intro explains: 'Children of Sample who lived with Sample in 2026. They are used for the earned income credit on Sample's own return.'
  - Evidence: us-tax-ui/src/app/forms/form-dependent-own-children.component.ts:69,71-72
  - Recommendation: Title '<name>'s children'; intro in one plain sentence saying why and who needs it. (S1 S14 S20)
- **[Low / language / effort S]** The two Yes/No questions say 'Was the child a full-time student in 2026?' and 'Is the child permanently and totally disabled?' after the user typed the child's first name two rows above; the Dependent form words the same test as 'a full-time student during some part of 5 months of 2026'.
  - Evidence: us-tax-ui/src/app/forms/form-dependent-own-children.component.ts:105-106; form-dependent.component.ts:191
  - Recommendation: Use the typed first name; one wording for the student test across forms. (S20)
- **[Medium / relevance / effort S]** 'Was the child a full-time student' and 'permanently and totally disabled' are asked for every child. For a child under 19 at the end of 2026 neither can change the result, and a dependent who is themselves under 24 will almost always have a child under 19.
  - Evidence: us-tax-ui/src/app/forms/form-dependent-own-children.component.ts:105-106; the date of birth is in the same card (:93)
  - Recommendation: Show the student question only when the child is 19-23 and the disabled question only when 19 or older. (S7)
- **[Medium / consistency / effort S]** Social security number is a plain visible box with placeholder '123-45-6789' and no show/hide; on the Dependent form the same kind of number is masked with an eye and uses '###-##-####'. Dates show 'YYYY-MM-DD'. No field is marked required although Save reports 'Still to answer: child 1: first name, SSN, date of birth, relationship, months lived together'.
  - Evidence: us-tax-ui/src/app/forms/form-dependent-own-children.component.ts:88-91, 112-116 (missingAnswers); form-dependent.component.ts:99-101
  - Recommendation: Same SSN control as everywhere (masked, show/hide); MM/DD/YYYY; mark the five needed fields. (S15 S18 S23)
- **[Low / layout / effort S]** Row 2: the label 'Months lived with Sample in the United States in 2026' wraps to two lines, so its box sits 17 px lower than 'Date of birth' and 'Relationship to Sample' beside it; the box is 298 px wide for a number from 0 to 12.
  - Evidence: dependent__own-children-dependent.expanded.png y=446-517; findings/visual_personal.md VP-14
  - Recommendation: Short label ('Months lived with Sample in the U.S.') in a 96 px box, or ask 'Did <child> live with Sample in the U.S. for more than half of 2026?' as Yes/No. (S15 S19)
- **[Medium / validation / effort M]** The help says 'A child already listed as a dependent on the household's return can't also be used here', but nothing on the screen checks the typed SSN against the household's dependents while typing.
  - Evidence: us-tax-ui/src/app/forms/form-dependent-own-children.component.ts:46-48 (help text); no check in the template
  - Recommendation: Warn at the SSN box when the number matches one of the household's dependents. (S23)
- **[Medium / flow / effort M]** Buttons are 'Reset' (left) and 'Save' (right) only. There is no Back / Next on a dependent's tab, the bar is not sticky, and after Save nothing says what is next for this child.
  - Evidence: screenshot bottom bar; us-tax-ui/src/app/shell/shell.component.ts:2757-2758 (the dependent tab's order is the single screen 'dependent')
  - Recommendation: Same sticky footer as every other input form: Back / Save / Save and continue, following the dependent tab's own short list. (S4 S24)
- **[Medium / layout / effort M]** Content runs the full 1,057 px card: three 298 px columns; a single child card leaves the page half empty at 1440.
  - Evidence: data/metrics (card.w 1057) + screenshot
  - Recommendation: Reading column of 760-860 px; boxes sized by content (money 160 px); help icon directly after the label. (S2 S15)
- **[Low / accessibility / effort S]** The two help icons are <i role=button tabindex=0> with a click handler only; Yes/No groups have role=radiogroup but no accessible name tied to the question text.
  - Evidence: us-tax-ui/src/app/forms/form-dependent-own-children.component.ts:73,100,123-124
  - Recommendation: Real buttons for help; label the radio groups with the question. (S25)

## Proposed form

1. **Gate (on the '<name>'s own tax return' screen, not here)** - shown when: own return is on AND <name> is 13 or older at the end of 2026
   - Does <name> have a child of their own who lived with <name> in 2026? (Yes / No)
   - _No = this screen never appears. Yes = it appears in the sidebar and opens with one empty child card._
2. **<Child's first name>** - shown when: one card per child; first card open automatically
   - First name
   - Last name
   - Date of birth (MM/DD/YYYY)
   - Social Security number (masked)
   - <child> is <name>'s ... (pick list)
   - Did <child> live with <name> in the U.S. for more than half of 2026? (Yes / No) - or months 0-12
   - _Collapsed to one line when not being edited: 'Mia Child, daughter, born 2025 - counts for the credit'._
3. **Only when the child is 19 or older** - shown when: date of birth makes the child 19+
   - 19-23: Was <child> a full-time student in at least 5 months of 2026?
   - 19+: Was <child> permanently and totally disabled in 2026?
4. **Result line** - shown when: each card
   - (no question) '<child> counts for <name>'s earned income credit' / 'does not count because ...'
   - _S13._
5. **Add another child** - shown when: bottom
   - Add another child (button)
   - _Remove asks for confirmation._

## Label rewrites

| Current | Proposed | Why |
|---|---|---|
| Own children (Sample) | Sample's children | Says whose children. |
| Children of Sample who lived with Sample in 2026. They are used for the earned income credit on Sample's own return. | Only if Sample has a child of their own who lived with Sample in 2026. It can give Sample the earned income credit on Sample's own return. | Leads with who needs it. |
| Was the child a full-time student in 2026? | Was <child> a full-time student in at least 5 months of 2026? | Name + same rule wording as the Dependent form. |
| Is the child permanently and totally disabled? | Was <child> permanently and totally disabled in 2026? | Name; year. |
| Months lived with Sample in the United States in 2026 | Months <child> lived with Sample in the U.S. (0-12) | One line; shows the range. |
| Relationship to Sample | <child> is Sample's ... (son, daughter, stepchild, foster child, brother, sister ...) | Direction of the relationship is unambiguous. |
| Child 1 | <first name> (or 'Child 1' until named) | Titled item card (S12). |

## Notes and help

| Current | Action | Proposed |
|---|---|---|
| Help 'Own children': 'A dependent who files their own return can take the earned income credit only with a qualifying child of their own, and only if they could not be someone else's qualifying child for 2026 (Form 1040 instructions, lines 27a-27c, Step 3). A qualifying child is a son, daughter, ...' (about 120 words) | shorten | Who counts: Sample's son, daughter, stepchild, foster child, brother, sister or their children, under 19 (under 24 if a student, any age if disabled), younger than Sample, who lived with Sample in the U.S. for more than half of 2026. A child already claimed on your own return can't be listed here. |
| Help 'Months lived together' | keep |  |

## Hide when not relevant

| What | Hide when | The app already knows from |
|---|---|---|
| the whole screen | the app is not preparing this dependent's own return | MultiReturnService.returns() has no 'dependent_own' row for this dependent (form-dependent.component.ts:506 ownReturnOn; the sidebar already prints 'Dependent is claimed on the parents' return') |
| the whole screen | the dependent is under 13 at the end of the year | date of birth on the dependent's record (/api/dependents, read by sibling screens) |
| student question | child under 19 or 24+ | the child's date of birth in the same card |
| disabled question | child under 19 | the child's date of birth in the same card |

## Ask once

| Question | Also asked on | Should live on |
|---|---|---|
| The child's name / SSN / date of birth | a 'dependent' record, if this grandchild is also added as the household's dependent | one place - warn here when the SSN matches a household dependent |

## Fill in for the user

| Field | From | How shown |
|---|---|---|
| Last name | the dependent's last name | pre-filled, editable |

## Input speed

- Typical user: A parent whose 19-year-old dependent daughter has a baby and files her own return (estimate; very rare).
- Today: 6 typed/picked fields + 2 Yes/No per child = 8 answers; but every other family sees the sidebar item and may open it to find out it is not for them.
- After: 1 gate click + 6 answers; 0 for everyone else (estimate).
- Biggest saving: Not showing the screen at all to the families it cannot apply to.

## Quick wins

- Rename to '<name>'s children'.
- Hide when the own return is off or the dependent is under 13.
- Use the child's name in the two questions.
- Mask the SSN like the Dependent form; MM/DD/YYYY.

## Bigger changes

- Gate question on the own-return screen.
- Per-child result line and collapsed summary.
- Live check against the household's dependents.

## Questions for the owner

- Is age 13 an acceptable cut-off for hiding this screen, or should only the own-return switch decide?

## Possible defects

- Listed for dependents with no own return (see relevance finding) - answers saved here are then unused.
- No on-screen check that a listed child is not already the household's dependent, although the help states the rule (calculation side not checked).

## Suggestions for the standard

- Add a relevance rule for whole screens: a screen that feeds a return that is not being prepared is not listed (applies to all own-return screens on a dependent's tab).
- S12 should say what the collapsed summary line contains for a person card (name, relationship, year of birth, result).

## Tax wording to verify

- Hiding student / disabled for a child under 19 assumes these only feed the earned income credit age test - confirm before hiding.
- The earned income credit also requires the dependent not to be the qualifying child of another person; if the dependent is the user's qualifying child the credit is normally unavailable - the screen may be explaining a credit most of its users cannot get. Check the IRS rule (Form 1040 instructions, lines 27a-27c) before rewording.

## Not checked

- Not opened in a browser; keyboard order, focus and error states are from code only.
- Whether the calculation ignores this form when the own return is off.
- Relationship pick-list contents were not listed.

