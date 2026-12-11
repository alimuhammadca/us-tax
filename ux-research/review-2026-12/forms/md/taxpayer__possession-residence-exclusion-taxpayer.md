# Income earned in a US territory

- Tab: taxpayer | Section: Incomes | Form id: `possession-residence-exclusion-taxpayer`
- Component: `C:/us-tax/us-tax-ui/src/app/forms/form-possession-residence-exclusion.component.ts:156`
- Spouse copy: `possession-residence-exclusion-spouse` - Same component with 'your spouse' wording. Default screenshot seen: identical layout. No separate yaml exists for the spouse copy (only possession-residence-exclusion-taxpayer.yaml).
- Purpose: If you lived in American Samoa, Puerto Rico, Guam, the Northern Mariana Islands or the U.S. Virgin Islands, tell us where and for how long, so income from there is left out of or divided on your U.S. return as the rules require.
- Who needs it: Only people who lived in a U.S. territory during the year. Very rare among users on the mainland (estimate: well under 1 in 500); essential for those few.
- Proposed name: **Living in a U.S. territory** - For people who lived in Puerto Rico, Guam, American Samoa, the U.S. Virgin Islands or the Northern Mariana Islands in 2026.
- Placement: move to Personal (it is about where you live and changes which return is filed), next to Address / Filing status; hide unless relevant.

## Scores (1 poor - 5 good)

| Area | Score | Why |
|---|---|---|
| layout | 3 | As rendered (gate plus one select) it is clean and short; the deeper states were not captured. Full-width card, 298 px select, same kit issues as siblings. |
| language | 2 | Gate is clear. Inside: 'bona fide resident', 'Type of living quarters', labels with form line numbers, and 50-80 word notes written in the third person ('A bona fide resident of Guam for all of 2026 files the income tax return with Guam ...'). |
| sections | 3 | Sections switch by territory, which is right; the American Samoa block puts absences and employers as full section cards between other cards. |
| flow | 3 | Territory first, then residence, then income is the right order. The most important outcome for three territories ('you do not file a U.S. return') arrives as a note after several questions. |
| speed | 3 | Forms W-2AS fill wages with one click; a total is shown. But eight income boxes ask for amounts that are already on the return's other screens. |
| relevance | 3 | Reveal by territory is good. The form is in every user's list although the Address form and the territory Forms W-2 already show who needs it. |
| consistency | 3 | Shared list-driven kit; uses 'U.S.' in the gate and 'US' in the title and sidebar; absences / employers are section cards rather than item cards. |

## Today

A plain gate naming the five territories: "Did you live in a U.S. territory in 2026 - American Samoa, Puerto Rico, Guam, the Northern Mariana Islands or the U.S. Virgin Islands? *". Yes shows one card 'Territory and residence' with a single select 'Territory'; everything else appears after the territory is picked and differs by territory: an income-to-exclude list for American Samoa and Puerto Rico, a home / absences / employers block for American Samoa only, an income-and-tax-paid list for part-year residents of Guam, the Northern Marianas and the Virgin Islands, and for full-year residents of those three a note that they do not file with the IRS at all. Labels switch to the territory's name; several notes run 50-80 words.

| Section | Opens when | Questions | Remark |
|---|---|---|---|
| US territory | always | 1 | Gate. |
| Territory and residence | gate = Yes | 1 | Territory; then resident all year?, two dates, resident last year? |
| Home and family in American Samoa | territory = American Samoa | 3 | Plus 3 text follow-ups, an 'Absence from American Samoa N' list (4 fields) and an employer list (3 fields). |
| Income from <territory> to exclude | American Samoa or Puerto Rico | 10 | 8 kinds of income, a description, a total override; Forms W-2AS listed with a 'Use these' button. |
| Income from <territory> and tax paid there | Guam / Northern Marianas / Virgin Islands and not a resident all year | 10 | Labels end in '(Form 5074 line 1)' or '(Form 8689 line 1)'. |

Counts: sections 2, questions default 1, questions all open 2, help icons 2, notes 1, words all open 100, height default px 856, height expanded px 856, first question y px 404

## Findings

- **[High / relevance / effort M]** 'Income earned in a US territory' is listed for every household; the gate must be opened and answered No by everyone who looks.
  - Evidence: all sidebars; shell.component.ts:1037
  - Recommendation: List it only when the address is in a territory, a Form W-2AS / W-2GU / W-2VI (or 499R-2/W-2PR) is on file, the scenario is ticked, or last year had it. (S5,S7)
- **[Medium / prefill / effort S]** The gate and the 'Territory' select start blank even when the Address form has a territory address or a territory Form W-2 is on file.
  - Evidence: component (no address read); template
  - Recommendation: Answer both from the address / statement: 'Your address is in Guam, so this applies - change'. (S5,S8,S9)
- **[High / flow / effort M]** For a full-year resident of Guam, the Northern Marianas or the Virgin Islands the result is a 75-word grey note: 'A bona fide resident of Guam for all of 2026 files the income tax return with Guam, on income from everywhere (U.S. income included), and generally doesn't file Form 1040 ... with the IRS. Self-employment tax is still owed to the United States, on Form 1040-SS ... Nothing is excluded on this screen.'
  - Evidence: component template (filesWithTerritory note); from code, not seen
  - Recommendation: Make it a clear result box right after the two answers: 'You file your income tax return with Guam, not with the IRS. This app prepares only <what it can>.' with next steps; stop asking further questions. (S13,S21,S24)
- **[High / language / effort S]** 'Were you a bona fide resident of Guam for all of 2026?' - the deciding question uses an undefined legal term.
  - Evidence: component :78-79
  - Recommendation: 'Did you live in Guam for all of 2026, with your main home there and no closer ties to the mainland or another country?' with the three tests in help. (S14,S20)
- **[Medium / language / effort S]** Notes are written about 'a bona fide resident' / 'a part-year resident' in the third person, not to the user: 'A part-year resident excludes only the Puerto Rico income from before the move, and only after at least 2 years there, or the whole year under the year-of-move rules - see the help.'
  - Evidence: component template field-warning
  - Recommendation: Second person, one or two lines, with the consequence for this user: 'Because you lived in Puerto Rico only part of 2026, only your Puerto Rico income from before you left can be left out, and only if you lived there at least 2 years.' (S20,S21)
- **[Medium / speed / effort L]** 'Income from <territory> to exclude' asks eight amounts (wages, interest, dividends, business profit, capital gain, rents, farm profit, other) that the user has usually entered already on statements and other screens.
  - Evidence: component :103-114
  - Recommendation: Show the income already on the return by source and let the user tick which items came from the territory; type only what is missing. (S8,S9,S26)
- **[Medium / language / effort S]** Labels for the divide-the-tax case carry line numbers and statement codes: 'Wages for work done in Guam - blank uses box 1 of the Forms W-2GU / W-2VI (Form 5074 line 1)', 'Paid to the USVI with an extension request (Form 8689 line 39)'.
  - Evidence: component :116-128
  - Recommendation: Plain label; line reference muted after it; the W-2 default shown as a prefilled amount instead of a rule in the label. (S9,S14)
- **[Medium / sections / effort M]** American Samoa: each absence ('Absence from American Samoa 1') and each employer is a full section card with Clear and Remove, placed between the 'Home and family' and 'Income' cards; 'Who, and for what period?', 'Address of each home, and whether it was rented' and 'Who lived there, and their relationship to you' are free-text boxes that mirror Form 4563 lines.
  - Evidence: component template (absences, employers); :92-98
  - Recommendation: Item rows inside the 'Home and family' card; keep the free text but with an example in the placeholder. (S10,S12)
- **[Low / consistency / effort S]** 'U.S. territory' in the gate, 'US territory' in the section title, 'Income earned in a US territory' in the sidebar and page title; 'Northern Mariana Islands (CNMI)' in the select, 'the Northern Mariana Islands' in the gate; 'USVI' in one label.
  - Evidence: possession-residence-exclusion-taxpayer.expanded.png; component :51-58, :127
  - Recommendation: One spelling ('U.S.') and full names; no 'CNMI' / 'USVI' on screen. (S20)
- **[Medium / language / effort S]** Page purpose mentions only two territories and one form: 'If you lived in American Samoa or Puerto Rico as a bona fide resident, income from there is left off the U.S. return. ... we fill in Form 4563 (Exclusion of Income for Bona Fide Residents of American Samoa) and adjust the deductions and the Social Security figures ...' while the gate lists five.
  - Evidence: expanded screenshot
  - Recommendation: 'If you lived in a U.S. territory, some income is left out of your U.S. return or the tax is shared with the territory. Tell us where you lived.' (S1,S20,S21)
- **[Low / validation / effort S]** Good: a running 'Total excluded: $X (Form 4563 line 15).' and a check 'The total entered differs from the sum of the amounts ...; the total entered is used.'
  - Evidence: component template pointer-note / field-warning
  - Recommendation: Keep the total as the standard result line; drop the 'Total, if figured differently - optional' override into less common. (S6,S13)
- **[Medium / other / effort M]** Pointer: 'The residence began or ended in 2026: if your worldwide gross income is over $75,000, Form 8898 ... may be required - it is mailed separately, by the return's due date (see the help).' - a filing duty outside the app mentioned in a small grey note.
  - Evidence: component template pointer-note
  - Recommendation: Put duties the app does not fulfil in a visible 'You also need to do this yourself' box and on the final checklist. (S24)

## Proposed form

1. **Where you lived** - shown when: always when listed; answered from the address or a territory Form W-2 when on file
   - Did you live in Puerto Rico, Guam, American Samoa, the U.S. Virgin Islands or the Northern Mariana Islands at any time in 2026?
   - Which one?
   - Did you live there for all of 2026, with your main home there?
   - (not all year) When did you move there? When did you leave?
   - Did you also live there for all of 2025?
2. **What this means for you** - shown when: after step 1
   - Result box, one of: 'Your income from <territory> is left out of your U.S. return.' / 'You file with <territory>, not with the IRS.' / 'You file with the United States and the tax is shared with <territory>.' / 'Nothing changes: your <territory> income stays on this return.'
   - _Includes anything the user must do outside the app (Form 8898, territory return)._
3. **Income from <territory>** - shown when: result = left out, or shared
   - Income already on your return, by source, with a tick 'from <territory>' (wages from Forms W-2AS / W-2GU / W-2VI pre-ticked)
   - Other <territory> income not listed: kind and amount
   - (shared) Tax you paid in advance to <territory>; paid with an extension request
   - _Result line: 'Left out: $X' or 'Share of tax to <territory>: $Y'._
4. **Your home in American Samoa** - shown when: territory = American Samoa and income is left out
   - What kind of home did you live in there?
   - Did family live with you there? > who and when
   - Did you keep a home anywhere else? > address, rented?, who lived there
   - Times you were away (rows: left, returned, reason)
   - Who you worked for (rows: kind, name, address)
   - _The form requires these facts; keep as short rows._
5. **Less common** - shown when: closed disclosure
   - Your own total, if different
   - Year-of-move rules (moved to or from the territory this year)

## Label rewrites

| Current | Proposed | Why |
|---|---|---|
| Income earned in a US territory | Living in a U.S. territory | The trigger is living there, not earning there; 'U.S.' spelled one way. |
| Did you live in a U.S. territory in 2026 - American Samoa, Puerto Rico, Guam, the Northern Mariana Islands or the U.S. Virgin Islands? * | Did you live in Puerto Rico, Guam, American Samoa, the U.S. Virgin Islands or the Northern Mariana Islands at any time in 2026? | Names first, most populous first; 'at any time'. |
| Territory | Which one? | Follows the gate. |
| Were you a bona fide resident of <territory> for all of 2026? | Did you live in <territory> for all of 2026, with your main home there? | Term to help. |
| Date the residence began / Date it ended - blank if it continues | When did you move there? / When did you leave? (leave empty if you still live there) | Plain. |
| Type of living quarters | What kind of home did you live in there? | Question. |
| Did you keep any home outside American Samoa? | Did you keep a home anywhere else while living in American Samoa? | Plain. |
| Wages for work done in <territory> (Form 4563 line 7) | Pay for work you did in <territory> | Line muted after. |
| Net profit of a business in <territory> | Profit from a business you ran in <territory> | Plain. |
| Total, if figured differently - optional | (less common) Your own total, if different | Rare override. |
| Estimated tax paid to <territory> for 2026 (Form 5074 line 31) | Tax you paid in advance to <territory> for 2026 | Plain. |
| Employer, or self-employed | Who did you work for? (kind of employer) | Question. |

## Notes and help

| Current | Action | Proposed |
|---|---|---|
| If you lived in American Samoa or Puerto Rico as a bona fide resident, income from there is left off the U.S. return. Tell us where you lived and what was earned there; we fill in Form 4563 (Exclusion of Income for Bona Fide Residents of American Samoa) and adjust the deductions and the Social Security figures that the excluded income affects. | shorten | If you lived in a U.S. territory, some income is left out of your U.S. return or the tax is shared with the territory. Tell us where you lived. |
| A bona fide resident of <territory> for all of 2026 files the income tax return with <territory>, on income from everywhere (U.S. income included), and generally doesn't file Form 1040 ... Nothing is excluded on this screen. | shorten | Result box: 'You file your income tax return with <territory>, not with the IRS. If you were self-employed you still owe U.S. self-employment tax (Form 1040-SS).' |
| You weren't a bona fide resident of <territory> for all of 2026, so the income tax return is filed with the United States and Form 5074 divides the tax with <territory>. Tax withheld on Forms W-2GU / W-2VI counts automatically. List here only the part of the income already on this return that came from <territory> sources. | shorten | You file with the United States, and the tax is shared with <territory>. Tell us which of your income came from <territory>. |
| A part-year resident excludes only the Puerto Rico income from before the move, and only after at least 2 years there, or the whole year under the year-of-move rules - see the help. | shorten | See findings: second person, with this user's consequence. |
| The residence began or ended in 2026: if your worldwide gross income is over $75,000, Form 8898 ... may be required - it is mailed separately, by the return's due date (see the help). | keep | Move to a 'You also need to do this yourself' box: 'You moved to or from <territory> in 2026. If your total income is over $75,000 you must mail Form 8898 to the IRS by the due date. We do not prepare it.' |
| Wages on an ordinary Form W-2 (Wage and Tax Statement) stay on Form 1040 line 1a; don't count them here too. | shorten | Pay on a regular Form W-2 stays taxable - do not include it here. |

## Hide when not relevant

| What | Hide when | The app already knows from |
|---|---|---|
| Whole form (sidebar item) | Address not in a territory, no territory wage statement (Form W-2AS / W-2GU / W-2VI / Puerto Rico), scenario not ticked, nothing last year | address-taxpayer; statements (territory W-2 forms exist in the catalog); tax-scenarios-select; prior-year form |
| Gate and 'Which one?' | A territory address or territory wage statement is on file (state what is known) | same |
| Home / absences / employers block | Territory is not American Samoa (already so) | this form |
| Income-to-exclude list | Guam / Northern Marianas / Virgin Islands (already so) | this form |
| All further questions | Full-year resident of Guam, Northern Marianas or Virgin Islands (files with the territory) | this form |
| 'Paid to the USVI with an extension request' | Territory is not the Virgin Islands (already so) | this form |

## Ask once

| Question | Also asked on | Should live on |
|---|---|---|
| Wages for work done in the territory | Forms W-2AS / W-2GU / W-2VI statements (already used as a default / button) | The statements |
| Interest, dividends, business profit, capital gain, rents, farm profit from the territory | Interest income, Dividend income, Business income, Capital gain/loss, Rental & royalty income, Farm income | Those forms; here only a 'from the territory' tick per item |
| Where the person lives | Address | Address |
| Estimated tax paid | Estimated tax payments (Applications) | Estimated tax payments, with a 'paid to' choice |

## Fill in for the user

| Field | From | How shown |
|---|---|---|
| Gate and territory | Address form; territory wage statements | 'Your address is in <territory> - change' |
| Wages | Forms W-2AS / W-2GU / W-2VI box 1 (already offered) | Amount with the statement named |
| Resident last year; move date | Last year's form | Same as last year - change |
| Employers in American Samoa | Employers on the Forms W-2AS | Rows prefilled |

## Input speed

- Typical user: A full-year resident of American Samoa with one Form W-2AS (estimate)
- Today: 1 gate, 1 select, 2 yes/no, 2 dates, 1 select + 2 yes/no on the home, 1 employer card (3 fields), 1 click 'Use these Forms W-2AS' (estimate: about 14 inputs)
- After: Gate and territory prefilled from the address; 2 yes/no; home kind + 2 yes/no; employer row prefilled from the statement (estimate: about 6 inputs)
- Biggest saving: Using the address and the territory wage statement; for mainland users, never seeing the form.

## Quick wins

- One spelling of 'U.S.' and full territory names.
- Rewrite the purpose line to cover all five territories.
- Second-person notes.
- Move the total override to less common.

## Bigger changes

- Hide unless address / statement / scenario says so; prefill the territory.
- Result box 'What this means for you' right after residence.
- Tick income already on the return instead of retyping eight amounts.
- Absences and employers as rows, not section cards.
- A visible list of duties outside the app (Form 8898, territory return).

## Questions for the owner

- For a full-year resident of Guam, the Northern Marianas or the Virgin Islands the app says they do not file Form 1040 with the IRS: should the app stop the user there (and what does the paid product offer them)?
- Should this question live with Address in Personal, since it can change the whole return?

## Possible defects

- Purpose text names only American Samoa and Puerto Rico while the gate lists five territories.
- 'US' vs 'U.S.' and 'CNMI' / 'USVI' abbreviations on one screen.
- No spouse yaml (only the taxpayer file) - documentation gap only.

## Suggestions for the standard

- Add a 'result / what this means for you' box as a standard element for forms whose answers change which return is filed.
- Add a standard place for 'things you must do outside this app'.
- Add 'tick what is already on your return' as the pattern for allocating income between places (also foreign tax credit, community property, multi-state).

## Tax wording to verify

- Bona fide residence in a territory has three tests (presence, tax home, closer connection); 'lived there all year with your main home there' is a simplification - the help and a 'not sure' path must cover the tests.
- Puerto Rico: income from Puerto Rico sources is excluded under section 933 without Form 4563; U.S. government pay is not excluded. The simplified result text must not promise exclusion of federal wages.
- Guam / Northern Marianas (Form 5074) and Virgin Islands (Form 8689) rules differ; result texts must be per territory.
- Form 8898 threshold ($75,000 worldwide gross income) is quoted from the screen; verify against the 2026 instructions before reuse.

## Not checked

- Everything after the 'Territory' select: from code, not seen (the capture stopped with no territory picked; expanded = 856 px).
- Help texts (data/possession-residence-exclusion-help.ts) not read.
- yamls/possession-residence-exclusion-taxpayer.yaml not compared field by field.
- Whether the Address form stores a territory in a way this form could read was not verified in code.

