# Tax treaty positions (Form 8833)

- Tab: taxpayer | Section: Incomes | Form id: `treaty-positions-taxpayer`
- Component: `C:/us-tax/us-tax-ui/src/app/forms/form-treaty-positions.component.ts:44`
- Spouse copy: `treaty-positions-spouse` - Same component with person='spouse'; the gate reads 'Does your spouse take the position ...' and the intro 'If your spouse takes the position ...'. Only the default state was captured (856 px), identical in layout. Labels inside a position card do not change with the person.
- Purpose: Tell the IRS when you are using a tax agreement between the U.S. and another country to pay less U.S. tax on some income.
- Who needs it: People with income from, or ties to, another country who rely on a tax treaty - for example a pension from abroad taxed only in that country. Very rare; nearly all filers should never see this form.
- Proposed name: **Tax treaty claims** - Only if you use a tax treaty with another country to pay less U.S. tax. Most people do not.
- Placement: move to a 'Foreign / less common' group together with Foreign income and Income earned in a US territory, hidden unless triggered. It is a disclosure, not an income form.

## Scores (1 poor - 5 good)

| Area | Score | Why |
|---|---|---|
| layout | 3 | Tidy two-column card on the shared kit, gate in the first window. Free-text boxes are 460 px whatever the content (a country and a Code section list get the same box); fields pair up without logic (payor address alone on a row); borderless grey boxes. |
| language | 1 | Every label is the wording of Form 8833 or the regulation: 'Treaty-based return position', 'Internal Revenue Code provision(s) overruled or modified', 'Limitation on benefits provision(s) relied on', 'Subsection(s) of Regulations section 301.6114-1(b) requiring the reporting'. A non-expert cannot answer any of them from the label. |
| sections | 3 | One gate card and one card per position - correct unit. Inside the card 13 fields have no sub-groups (treaty / who paid / what income / explanation). |
| flow | 3 | Follows the form's line order, which suits someone copying from an adviser's worksheet; for anyone else the easy questions (what income, how much, which country) come last or are mixed with legal citations. |
| speed | 2 | Everything is typed: country, article numbers, Code sections, payor details already on a statement, and the explanation. No country list, no reuse of the payer from a Form 1099-R / 1042-S. |
| relevance | 2 | One gate hides the cards, good. But the form sits in every person's Incomes list (twice on a joint return) though almost nobody needs it. |
| consistency | 4 | Built on the shared list-driven kit (cards, 20 px radios, Clear / Remove pills, shared action bar). 'Clear' beside 'Remove' on an item card and the form number in the card title are the deviations. |

## Today

Title 'Tax treaty positions (E2E)', a three-line intro, and a card 'Treaty-based return position' with one Yes/No at y = 366. Yes adds a card 'Position 1 (Form 8833)' with 12-13 fields in two 460 px columns whose labels are the lines of Form 8833: 'Treaty country (line 1a)', 'Treaty article(s) relied on (line 1b)', 'Internal Revenue Code provision(s) overruled or modified (line 2)', payor name / number / address, 'Limitation on benefits provision(s) relied on, if any (line 4)', a Yes/No citing 'Regulations section 301.6114-1(b)', the item, its amount and a free-text explanation. 'Add a position' adds another full card; the capture has two (2,495 px). Every field has a help icon (25 on the page).

| Section | Opens when | Questions | Remark |
|---|---|---|---|
| Treaty-based return position | always | 1 | A 28-word legal question in a card with Clear. |
| Position N (Form 8833) | gate = Yes (first card appears; 'Add a position' for more) | 13 | All free text: country, articles, Code sections, payor, limitation on benefits, regulation subsections, item type, amount, explanation. No pick-lists. |

Counts: sections 2, questions default 1, questions all open 14, help icons 13, notes 1, words all open 190, height default px 856, height expanded px 2495, first question y px 366

## Findings

- **[High / relevance / effort M]** 'Tax treaty positions (Form 8833)' is a permanent item in Incomes for both spouses, between 'Social Security benefits' and 'Tips'.
  - Evidence: treaty-positions-taxpayer.expanded.png sidebar y 449; shell.component.ts:1040-1041
  - Recommendation: Hide unless triggered: a foreign-income scenario ticked, a foreign statement on file (Form 1042-S, foreign pension), nonresident / dual-status facts on Filing status, or the user searches for it. (S7)
- **[High / language / effort S]** Gate: 'Do you take the position on the 2026 return that a U.S. tax treaty changes or overrules a U.S. tax rule (Form 8833)?' under the title 'Treaty-based return position'.
  - Evidence: treaty-positions-taxpayer.expanded.png y 372-405
  - Recommendation: 'Are you using a tax treaty between the U.S. and another country to pay less U.S. tax on some of your 2026 income?' with the pension example under it. (S14, S20)
- **[High / language / effort M]** Field labels are form lines: 'Internal Revenue Code provision(s) overruled or modified (line 2)', 'Limitation on benefits provision(s) relied on, if any (line 4)', 'Is this a position that Regulations section 301.6114-1(b) specifically requires to be reported (line 5)?', 'Subsection(s) of Regulations section 301.6114-1(b) requiring the reporting (line 5)'.
  - Evidence: treaty-positions-taxpayer.expanded.png y 667, 898, 975, 1037
  - Recommendation: Plain question first, form line in muted text after it; give the commonest answers as choices or examples (see label rewrites). Accept that some users will need their adviser's wording - say so on the page. (S14, S20, S21)
- **[Medium / flow / effort S]** The card asks the legal citations (lines 1b, 2, 4, 5) before the facts a person knows: what the income is, how much, who paid it.
  - Evidence: screenshot y 590-1230
  - Recommendation: Order inside the card: what income and how much -> who paid it -> which country's treaty -> the legal details -> explanation. (S11)
- **[Medium / speed / effort S]** 'Treaty country (line 1a)' is a free-text box; the U.S. has about 60 income tax treaties.
  - Evidence: screenshot y 605-645
  - Recommendation: Country pick-list limited to treaty countries; typing filters it. (S15, S26)
- **[Medium / prefill / effort M]** Payor name, identifying number and address are typed again although a foreign pension normally arrives with a statement the user has entered (payer name and address on it).
  - Evidence: screenshot y 745-860
  - Recommendation: Offer 'Who paid it?' as a choice of payers from this person's statements, plus 'Someone else'. (S8, S9)
- **[Low / sections / effort S]** 13 fields in one flat card with a 48 px-rhythm two-column grid; 'Payor's address' (a long text) gets the same 460 px as the identifying number and sits alone on its row.
  - Evidence: screenshot y 822-860; metrics widths 460x18
  - Recommendation: Three plain sub-headings in the card ('The income', 'The treaty', 'Your explanation'); widths by content (country 320, amount 160, address full column). (S10, S15)
- **[Medium / language / effort S]** Intro: 'If you take the position on the 2026 return that a U.S. tax treaty changes or overrules a U.S. tax rule and lowers the tax - for example, that a pension from another country is taxed only there - Form 8833 (Treaty-Based Return Position Disclosure) discloses it. Add one position for each item; each becomes its own Form 8833.' (325 characters, one sentence of 50 words).
  - Evidence: screenshot y 262-320
  - Recommendation: Two short sentences (see note rewrites). (S1, S21)
- **[Medium / other / effort S]** Nothing warns that not reporting can cost a penalty, or - the other way - that many treaty claims by individuals need no Form 8833 at all; the user cannot tell whether to answer Yes.
  - Evidence: template: no such note; help not read in full
  - Recommendation: Under the gate: one line on when the form is NOT needed and one on why it matters, after the wording is checked against the Form 8833 instructions. (S21)
- **[Medium / validation / effort S]** 'Explain the position and the facts it is based on (line 6)' is a 943 px, 4-row box with no example, no length guide and no indication that it is printed on the form sent to the IRS.
  - Evidence: screenshot y 1270-1385
  - Recommendation: Add an example sentence in help and a muted line 'This text is sent to the IRS with your return'; show a character count if the printed form has a limit. (S21, S23)
- **[Low / consistency / effort S]** Item card header shows 'Clear' and 'Remove' side by side and the title 'Position 1 (Form 8833)'; the card never shows what the position is about.
  - Evidence: screenshot y 558
  - Recommendation: Title from content ('Position 1 - pension, Germany'); Remove with confirmation only; collapsed summary when not being edited. (S12, S24)
- **[Low / accessibility / effort S]** Help icons are <i role="button" tabindex="0"> with a click handler only; 'What is the item?' radio pair has a <label for> pointing at an id that is not a form control.
  - Evidence: form-treaty-positions.component.ts template lines 100-110, 150-165 (from code)
  - Recommendation: Real buttons for help; group the radios under the question. (S25)

## Proposed form

1. **(no box) opening question** - shown when: form is visible (triggered - see hide rules)
   - Are you using a tax treaty between the U.S. and another country to pay less U.S. tax on some of your 2026 income?
   - _One muted line: 'Example: a pension from another country that the treaty says is taxed only there.' No = done._
2. **Treaty claim card - The income** - shown when: step 1 = Yes; one card per claim
   - What kind of income is it? (A pension from another country / Something else)
   - (Something else) What is it? (for example, royalties)
   - How much, in U.S. dollars?
   - (pension) Is this pension included in the pension amounts you entered, and should we take it out of taxable pensions? (today's line 5b question, reworded after checking its exact text)
   - Who paid it? (choose a payer from your statements or type name, address, and U.S. tax ID if you have it)
   - _Facts first. Amount field 160 px; address full column._
3. **Treaty claim card - The treaty** - shown when: after the income part
   - Which country's treaty? (pick-list)
   - Which article of the treaty? (for example, Article 18)
   - Which U.S. tax rule does the treaty change? (section number)
   - Treaty rule that shows you qualify for its benefits, if any (optional)
   - Is this one of the treaty claims the IRS lists as always reportable?
   - (if Yes) Which item of that list? (pick-list of the regulation's sub-paragraphs in plain words)
   - _Muted line at the top: 'These answers usually come from your tax adviser or the treaty text.'_
4. **Treaty claim card - Your explanation** - shown when: after the treaty part
   - Explain in a few sentences why the treaty applies to this income (sent to the IRS)
   - _Example in help. Collapsed summary when done: 'Claim 1 - pension, Germany, $12,400'._
5. **Add another treaty claim** - shown when: at least one card
   - _Remove asks for confirmation._

## Label rewrites

| Current | Proposed | Why |
|---|---|---|
| Tax treaty positions (Form 8833) | Income protected by a tax treaty | Says what it is about; form number second. |
| Treaty-based return position (section title) | (no title - the question stands alone) | Legal phrase. |
| Do you take the position on the 2026 return that a U.S. tax treaty changes or overrules a U.S. tax rule (Form 8833)? | Are you using a tax treaty between the U.S. and another country to pay less U.S. tax on some of your 2026 income? | Plain; same meaning. |
| Position 1 (Form 8833) | Treaty claim 1 - <item>, <country> | 'Position' is jargon; show content. |
| What is the item? | What kind of income is it? - A pension from another country / Something else | Concrete. |
| Amount of the item (U.S. dollars) | How much, in U.S. dollars? | Short. |
| Payor of the income - name (line 3) | Who paid it? | Plain; line reference muted. |
| Payor's identifying number, if you have it | Their U.S. tax ID number (optional) | Marks optional the standard way. |
| Treaty country (line 1a) | Which country's treaty? | Question + pick-list. |
| Treaty article(s) relied on (line 1b) | Which article of the treaty? (for example, Article 18 for pensions) | Example shows the expected form. |
| Internal Revenue Code provision(s) overruled or modified (line 2) | Which U.S. tax rule does the treaty change? (section number, for example 61) | Earlier finding IN-13 row 29; adds an example. |
| Limitation on benefits provision(s) relied on, if any (line 4) | Treaty rule that shows you qualify for its benefits, if the treaty has one (optional) | Explains the term; keep the official name in help. |
| Is this a position that Regulations section 301.6114-1(b) specifically requires to be reported (line 5)? | Is this one of the treaty claims the IRS lists as always reportable? (see help for the list) | A person cannot answer a citation; help carries the list. |
| Explain the position and the facts it is based on (line 6) | Explain in a few sentences why the treaty applies to this income (sent to the IRS) | Says what to write and that it is filed. |

## Notes and help

| Current | Action | Proposed |
|---|---|---|
| If you take the position on the 2026 return that a U.S. tax treaty changes or overrules a U.S. tax rule and lowers the tax - for example, that a pension from another country is taxed only there - Form 8833 (Treaty-Based Return Position Disclosure) discloses it. Add one position for each ... | shorten | If a tax treaty lowers your U.S. tax on some income - for example, a pension from another country that is taxed only there - the IRS wants to be told. Add one claim for each kind of income. |
| (help: A treaty-based return position is the claim that a U.S. tax treaty ...) | keep | Keep as help; add 'If a tax adviser prepared this for you, copy their wording.' and the list of claims that do not need this form. |

## Hide when not relevant

| What | Hide when | The app already knows from |
|---|---|---|
| The whole form (sidebar entry, both tabs) | no foreign-income or treaty scenario ticked, no foreign statement on file, no nonresident / dual-status fact, and Foreign income form not in use | Select tax scenarios; statements (Form 1042-S etc.); Filing status (nonresident alien facts); foreign-earned-income form |
| Regulation list question | reportable = No (already coded) | this card |
| 'What is it?' description | item is a foreign pension (already coded) | this card |
| Pension take-out question | item is not a foreign pension (already coded) | this card |

## Ask once

| Question | Also asked on | Should live on |
|---|---|---|
| Payer name, address and ID of the foreign income | the statement that reports the income (Form 1099-R / 1042-S / pension entry) | the statement; chosen here from a list |
| Foreign pension amount | Pension withdrawals (line 5a/5b amounts) | Pension withdrawals; this form points at the entry instead of re-typing the amount |
| Treaty country / residence | Foreign income; Filing status (nonresident facts) | whichever is filled first; prefill the other |

## Fill in for the user

| Field | From | How shown |
|---|---|---|
| Who paid it | payers on this person's pension / foreign statements | pick-list, 'Someone else' to type |
| Amount | the chosen statement's amount | prefilled, editable |
| Country | payer's country on the statement or the Foreign income form | preselected in the list |
| All fields | last year's return, when the same claim repeats every year (a pension) | 'Same as last year?' one-click copy - needs the prior-year import to carry Form 8833 |

## Input speed

- Typical user: A retiree with one foreign pension and an adviser's note saying which treaty article applies (estimate; any user of this form is unusual).
- Today: Gate Yes, then 9-10 typed fields (country, article, Code section, payor name, number, address, amount, explanation) and 3 clicks; about 1.5 screens (estimate).
- After: Gate Yes, choose 'pension', choose the payer (amount and country follow), type article and Code section, explanation; 4 typed fields, 5 clicks (estimate). Next year: one click 'same as last year'.
- Biggest saving: Hiding the form from everyone who does not need it; for those who do, picking the payer and country instead of typing them.

## Quick wins

- Reword the gate and the intro.
- Put the plain question first in each label and the form line in muted text.
- Reorder the card: income facts, then treaty details, then explanation.
- Country pick-list.
- Card title from content; Remove with confirmation.

## Bigger changes

- Hide the form unless a foreign trigger exists.
- Choose the payer from statements; link the pension claim to the pension entry.
- Plain-words pick-list for the regulation's reportable items.
- Carry the claim forward from last year's return.

## Questions for the owner

- The intro's example is a foreign pension taxed only abroad. The Form 8833 instructions list claims that do NOT need the form (pensions, annuities and social security of individuals appear in that list in the 2022 revision). Should the screen say when the form is not needed, and is the pension example the right one?
- Which trigger should make this form visible (scenario tick, foreign statement, Foreign income form)?
- Should the claim copy forward from last year automatically?

## Possible defects

- Label for 'What is the item?' points at an id ('itemType_i') that is not an input (from code) - clicking the label does nothing and screen readers get no group name.
- 'Amount of the item' and 'What the item is' share one help key ('itemType'), so the amount's help icon opens the item-type help (from code).

## Suggestions for the standard

- Add a rule for expert-only disclosure forms: plain question + official term in muted text + a line 'your adviser's wording goes here'; never the citation alone.
- Add a country pick-list control to the field kit (S15).

## Tax wording to verify

- 'Using a treaty to pay less U.S. tax' must still cover claims that a treaty overrides a Code rule without an immediate tax saving in the year; check against the Form 8833 instructions before replacing the legal wording.
- Some treaty claims are exempt from Form 8833 reporting under the regulations; any on-screen 'you do not need this form if ...' list must be taken from the current instructions, not paraphrased.
- Each claim is a separate Form 8833; 'one claim per kind of income' must match how the instructions define a separate position (per item / per payor).
- The explanation on line 6 must include the nature and amount (or a reasonable estimate) of the income - keep that requirement in the prompt or help.
- 'Limitation on benefits' is the treaty's own article name and must stay findable in help.

## Not checked

- Second tile of the expanded capture (position 2) not viewed; assumed identical to position 1.
- Help texts in data/treaty-positions-help.ts not read beyond the first entry.
- The exact text of the line 5b (foreign pension) question was not read.
- Whether a prior-year import carries Form 8833 data.
- Keyboard behaviour not tested.

