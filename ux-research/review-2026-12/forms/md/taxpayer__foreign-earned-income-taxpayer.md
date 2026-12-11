# Foreign income

- Tab: taxpayer | Section: Incomes | Form id: `foreign-earned-income-taxpayer`
- Component: `C:/us-tax/us-tax-ui/src/app/forms/form-foreign-earned-income.component.ts:165`
- Spouse copy: `foreign-earned-income-spouse` - Same component with 'your spouse' wording; each spouse has their own exclusion, so two copies are correct. A cross-note appears when the other spouse also has foreign income ('Each spouse figures their own exclusion; the Family Head's is on Foreign income.' - uses 'Family Head'). Two household questions and one deductions box are asked only on the family-head copy. Default screenshot seen: identical layout.
- Purpose: If you lived and worked in another country, tell us where and what you earned, so part of that pay (and some housing costs) can be left out of U.S. tax.
- Who needs it: U.S. citizens and residents who live and work abroad. Rare among domestic filers (estimate: under 1 in 300 returns) but the main form for expatriates.
- Proposed name: **Working abroad** - If you lived and worked in another country, part of that pay can be left out of U.S. tax.
- Placement: stay in Incomes, renamed 'Working abroad'; hide unless relevant; link both ways with Foreign tax credit.

## Scores (1 poor - 5 good)

| Area | Score | Why |
|---|---|---|
| layout | 3 | Clean cards, gate in the first window, reveal keeps it short; but full width, three 298 px selects with 2-line labels, and option texts doing the job of help. |
| language | 3 | Best gate in the section and several plain labels; but 'Which test is met?', 'tax home', 'the abode', 'Bona fide residence' and 'Reasonable pay share, if capital is a material factor - optional' are instruction words. |
| sections | 3 | Four cards with clear jobs; titles 'Which test' and 'Where' are fragments. |
| flow | 2 | The hardest question (which test) is first; the choice 'exclude or keep taxable and take the credit' - the real decision - is last; the Cuba question sits with countries for everyone. |
| speed | 3 | Forms W-2 are offered with one click, local currency is converted, days are checked live. Dates, days and trips still have to be typed; address facts already on file are not used. |
| relevance | 3 | Reveal by test and by kind of pay works. Cuba, the waiver question, 'abode in the United States' and citizenship are shown to all; the form is in every user's list. |
| consistency | 3 | Shared list-driven kit; same deviations as siblings; trip cards have Remove only (no Clear) unlike other item cards. |

## Today

A good plain gate, "Did you earn pay for work done in a foreign country in 2026? *". Yes opens four cards: 'Which test', 'Where', 'Pay for the work abroad' and 'Exclusion and housing'. The first question is a choice between 'Bona fide residence: ...' and 'Physical presence: ...'; follow-ups appear by choice. Forms W-2 on file are listed with a 'Use this Form W-2' button. Live checks ('At least 330 full days are needed.') appear as the user types. 1,966 px all-open with the choices unpicked; up to about 40 fields.

| Section | Opens when | Questions | Remark |
|---|---|---|---|
| Foreign income | always | 1 | Gate. |
| Which test | gate = Yes | 1 | 3-5 more by test; a 'Trips during the 12-month period (Form 2555 line 18)' repeat list for physical presence. |
| Where | gate = Yes | 5 | Three country selects and two yes/no (abode in the U.S.; Cuba). |
| Pay for the work abroad | gate = Yes | 1 | Kind of pay; 8 more for wages, 3 for self-employment. |
| Exclusion and housing | gate = Yes | 2 | Up to 9 more for housing. |

Counts: sections 5, questions default 1, questions all open 17, help icons 17, notes 2, words all open 280, height default px 856, height expanded px 1966, first question y px 384

## Findings

- **[High / flow / effort M]** The first thing after Yes is 'Which test is met?' with two legal definitions as radio labels: 'Bona fide residence: living in a foreign country for a period that includes a whole calendar year' / 'Physical presence: at least 330 full days in foreign countries in 12 months in a row'.
  - Evidence: foreign-earned-income-taxpayer.expanded tile 01; component :84-87
  - Recommendation: Ask facts and let the app pick: 'Which country did you live in?', 'When did you move there?', 'Did you live there for all of 2026?' If not a full calendar year, ask the 330-day questions. Show the result: 'You qualify because you lived in France for the whole year.' (S11,S14,S26)
- **[High / flow / effort L]** 'Do you choose to exclude the foreign earned income (instead of keeping it taxable and claiming the foreign tax credit)?' is the last card; the user fills dates, countries, pay and trips before the one choice that decides whether any of it is needed.
  - Evidence: tile 01 (bottom); component :126-128
  - Recommendation: Explain the choice once the pay and country are known, with numbers: 'Leave up to $X of this pay out of U.S. tax, or keep it taxable and claim credit for foreign tax paid.' Keep it near the top of the path, or show both results side by side. (S11,S13)
- **[Medium / relevance / effort S]** Shown to every person who earned foreign pay: 'Was any of the time or work in Cuba without U.S. government authorization?' and 'Did war, civil unrest or similar conditions force you to leave a country the IRS lists for the waiver of the time test?'.
  - Evidence: tile 01; component :95-96, :103
  - Recommendation: Cuba: ask only when Cuba is one of the countries picked. Waiver: offer only when the days or dates fall short ('You are 12 days short. Did war or unrest force you to leave?'). (S6,S7)
- **[Medium / language / effort S]** 'Country of the main place of work (tax home)', 'Country of the residence or the days present', 'Were your family, economic and personal ties (the abode) in the United States?'.
  - Evidence: tile 01; component :99-102
  - Recommendation: 'Which country did you mainly work in?'; 'Which country did you live in?' (prefilled with the same); 'Was your real home - family, house, bank, daily life - still in the United States?' with the consequence (no exclusion). (S14,S20)
- **[Medium / prefill / effort S]** The household's address (Address form: foreign country) and the employer address on a Form W-2 are known, but the three country selects start empty; the W-2 list only sorts 'the ones naming <country> first' after the user picks.
  - Evidence: component template w2s note; :99-101
  - Recommendation: Prefill the country from the mailing address or the W-2 employer address, saying so; default the second country select to the first. (S5,S9,S26)
- **[Low / language / effort S]** Section titles 'Which test' and 'Where'; trips heading 'Trips during the 12-month period (Form 2555 line 18)'; trip label 'Full days present in the country'.
  - Evidence: tile 01; component :84, :98; template
  - Recommendation: 'Do you qualify?', 'Where you lived and worked', 'Your pay', 'What to leave out of tax'; 'Your stays abroad and trips to the U.S. in that period'. (S14)
- **[High / speed / effort M]** For physical presence the user types the 12-month period, the full days abroad, and then each trip with country, two dates and 'Full days present in the country'; the app then warns 'The trips' full days add up to N, not the M full days ... entered above - check both.'
  - Evidence: component template (trips, tripDaysMismatch)
  - Recommendation: Ask only the trips (arrived / left); count the days and pick the best 12-month period for the user; show 'Full days abroad: 341'. (S13,S26)
- **[Medium / language / effort S]** Self-employment and optional boxes: 'Reasonable pay share, if capital is a material factor - optional', 'Reasonable pay share from a partnership - optional', 'Deductions that belong to the excluded pay - optional', 'Deductions or exclusions you could not take because they relate to the excluded income - optional', 'Employer-provided amounts - optional'.
  - Evidence: component :118-121, :129-130, :140
  - Recommendation: Move all five under 'less common' with fuller questions; '- optional' as a label suffix becomes '(optional)' per the standard. (S6,S14,S18)
- **[Low / validation / effort S]** Good live checks worth keeping: 'At least 330 full days are needed.', 'The period has no day in 2026, so it gives no 2026 exclusion.', 'Up to $X can be excluded for a full year (less for a part year); the rest stays taxable.', 'The high-cost locality chosen is not in <country> ...'.
  - Evidence: component template field-warning lines
  - Recommendation: Keep; restyle to the shared error / info pattern and place at the field. Add the result line 'Left out of tax: $X'. (S13,S23)
- **[Medium / layout / effort S]** 'Where' has three selects in one row with 2-line, 2-line and 1-line labels (third select sits 17 px higher); the two test options are long sentences as radio labels; the W-2 line mixes a green link, black text and a blue bold 'Use this Form W-2' with no button shape.
  - Evidence: tile 01
  - Recommendation: One column; selects 320 px; 'Use this Form W-2' as a small standard button. (S2,S15,S16)
- **[Low / consistency / effort S]** Trip cards have 'Remove' but no 'Clear', titled 'Trip 1' with an h5 styled as a section title; other item cards in the batch have both buttons and an h6 title.
  - Evidence: component template trip-card
  - Recommendation: One item-card pattern. (S12)
- **[Low / language / effort S]** Cross-note on the spouse copy: 'Each spouse figures their own exclusion; the Family Head's is on Foreign income.'
  - Evidence: component template pointer-note
  - Recommendation: 'You and your spouse each have your own limit. <Name>'s is on their Foreign income screen.' (S20)
- **[Medium / relevance / effort S]** Sidebar label is 'Foreign income' but the form is only about pay for working abroad (Form 2555). A user with foreign bank interest, dividends or a foreign pension will open it, answer No and find nothing for them.
  - Evidence: shell.component.ts:1035; default screenshot
  - Recommendation: Rename 'Working abroad'; on No, point to where foreign interest / dividends / pensions and the foreign tax credit are entered. (S1,S14)
- **[Medium / validation / effort M]** Note 'Attach a statement explaining the departure and write "Claiming Waiver" at the top of Form 2555 (Foreign Earned Income).' tells the user to mark a form the app produces.
  - Evidence: component template pointer-note
  - Recommendation: The app writes it; say 'We will mark the form "Claiming Waiver". You will need to add a short explanation - write it here.' (S21,S24)

## Proposed form

1. **Did you work abroad?** - shown when: always when listed
   - Did you live abroad and earn pay for work you did there in 2026?
   - _No: pointers to foreign interest / dividends / pension and the foreign tax credit._
2. **Where you lived and worked** - shown when: Yes
   - Which country did you live in? (prefilled from your address)
   - Did you mainly work in the same country? > which
   - Your citizenship (United States preselected)
   - Was your real home still in the United States?
3. **Do you qualify?** - shown when: after step 2
   - When did you move there? Has it ended? > date
   - (not a full calendar year) Your stays abroad and trips to the U.S.: country, arrived, left - rows
   - (short of 330 days) Did war or unrest force you to leave? > short explanation
   - _Result line: 'You qualify: lived in <country> all year' or 'You qualify: 341 full days abroad between <dates>' or what is missing._
4. **Your pay** - shown when: qualifies
   - Were you an employee, or did you work for yourself?
   - Employee: pick the Form W-2 (if on file) or employer name and address abroad; pay in U.S. dollars or in local currency; already entered elsewhere?; was the employer the U.S. government?
   - Self-employed: net profit abroad
5. **What to leave out of tax** - shown when: after step 4
   - How do you want this pay treated? Leave it out (up to $X) / Keep it taxable and claim the foreign tax credit
   - Do you also want to leave out housing costs? > costs (dollars or local currency), country, city on the IRS list
   - _Result: 'Left out of U.S. tax: $X. Still taxable: $Y.'_
6. **Less common** - shown when: closed disclosure
   - Days worked in the United States during the year
   - Deductions that belong to the excluded pay
   - Self-employed: reasonable pay share where capital matters / from a partnership
   - Employer-provided amounts; housing deduction carried from last year
   - Both spouses claim housing: same household? within commuting distance?
   - Time or work in Cuba (only if Cuba was picked)

## Label rewrites

| Current | Proposed | Why |
|---|---|---|
| Foreign income (sidebar) | Working abroad | Matches what the form covers. |
| Did you earn pay for work done in a foreign country in 2026? * | Did you live abroad and earn pay for work you did there in 2026? | Adds 'live abroad' - a business trip does not qualify. |
| Which test is met? | (derive) Did you live in that country for all of 2026? | Facts instead of the test name. |
| Date the residence abroad began | When did you move there? | Plain. |
| Was the foreign country told that this person isn't a resident there, and does it charge no income tax because of that? | Did you tell that country's tax office you are not a resident there, so that it does not tax you? | Second person. |
| First day of the 12-month period / Last day of the 12-month period | (derive from the trips) | App picks the period. |
| Country of the main place of work (tax home) | Which country did you mainly work in? | Term to help. |
| Were your family, economic and personal ties (the abode) in the United States? | Was your real home (family, house, daily life) still in the United States? | Plain. |
| Kind of pay | Were you an employee, or did you work for yourself? | Question. |
| Is this pay already on a Form W-2 or another income entry on this return? | Have you already entered this pay somewhere else (for example on a Form W-2)? | Plain. |
| Do you choose to exclude the foreign earned income (instead of keeping it taxable and claiming the foreign tax credit)? | How do you want this pay treated? - Leave it out of U.S. tax (up to the yearly limit) / Keep it taxable and claim credit for foreign tax paid | Two named options instead of Yes/No on a compound question. |
| Claim the foreign housing exclusion? | Do you also want to leave out housing costs your employer paid for? | Says what it is. |
| Locality on the IRS high-cost list, if any | City or area (only if it is on the IRS list of expensive places) | Plain. |

## Notes and help

| Current | Action | Proposed |
|---|---|---|
| If you lived and worked abroad, part of the pay for that work and of the housing costs there can be excluded from U.S. tax. Tell us where you lived and worked and what was earned; we figure Form 2555 (Foreign Earned Income). | shorten | If you lived and worked abroad, part of that pay can be left out of U.S. tax. Tell us where you lived and what you earned. |
| Each spouse figures their own exclusion; the Family Head's is on Foreign income. | shorten | Each of you has your own limit; <name>'s is on their own screen. |
| We add this pay to wages so it is in income; the exclusion then takes it back out. | keep |  |
| The business stays on Business income and self-employment tax still applies; the excluded part comes off on Schedule 1 (Additional Income and Adjustments to Income) line 8d. | shorten | Your business stays on Business income. Self-employment tax is still due on it. |
| Form 2555 line 18 has room for four trips. Trips 5 and later are listed in a statement you attach to the return (the computed return lists them). | shorten | More than four trips: we list the rest on an extra page. |
| Attach a statement explaining the departure and write "Claiming Waiver" at the top of Form 2555 (Foreign Earned Income). | shorten | See findings: the app marks the form; ask for the explanation here. |

## Hide when not relevant

| What | Hide when | The app already knows from |
|---|---|---|
| Whole form (sidebar item) | U.S. address, no foreign-address Form W-2, scenario not ticked, nothing last year | address-taxpayer; Forms W-2 (employer address already inspected: r.inCountry); tax-scenarios-select; prior-year form |
| Cuba question | Cuba not among the countries entered | this form |
| Waiver question | Time test already met | this form (days / dates) |
| 330-day period, days, trips | Lived there for a whole calendar year (already so by test) | this form |
| Both-spouses housing questions | Not both spouses claiming housing (already so) | the other spouse's form (ctx.bothClaimHousing) |
| 'Paid by the U.S. government' question | A Form W-2 was picked whose employer is not a U.S. agency - cannot be known reliably; keep but after the W-2 pick | Form W-2 |

## Ask once

| Question | Also asked on | Should live on |
|---|---|---|
| Pay / wages amount | Form W-2 statement; Employment (foreign employer pay without a Form W-2) | The statement or Employment; here pick it ('Use this Form W-2' exists) |
| Exclude vs keep taxable and claim the credit | Foreign tax credit (Form 1116) asks about the same income | This form; Foreign tax credit shows the choice read-only |
| Deductions not allowed because of excluded income | Other tax items (16-tax-taxpayer) holds the same worksheet figure (LINE16_FORM constant) | This form |
| Country of residence / foreign address | Address | Address; prefill here |
| Net profit of the business abroad | Business income (Schedule C) | Business income; pick the business here |
| Citizenship | Identification / Filing status (nonresident alien questions) | Identification |

## Fill in for the user

| Field | From | How shown |
|---|---|---|
| Country lived in / worked in | Address form; Form W-2 employer address | Preselected with 'from your address - change' |
| Employer, pay | Form W-2 (already offered) | Picked statement shown read-only |
| Dates moved, test used, country | Last year's Foreign income form | Same as last year - change |
| Housing deduction carried from last year | Last year's computed Form 2555 | Amount with source |
| Net profit abroad | Business income entry | Picked business, amount read-only |

## Input speed

- Typical user: An employee living in one foreign country all year with one foreign employer and no Form W-2 (estimate)
- Today: 1 gate; 1 test choice read from two legal sentences; 2 dates; 3 country selects; 4 yes/no (waiver, abode, Cuba, statement to the country); kind of pay; employer name, address, amount; 3 yes/no; exclusion yes/no; housing yes/no - about 22 inputs over 2.5 screens (estimate)
- After: About 13 inputs: gate, country (prefilled), same-country yes, real-home no, move date, employee, employer, address, amount, entered-elsewhere, treatment choice, housing (estimate)
- Biggest saving: Deriving the test and the 12-month period, and not asking Cuba / waiver / citizenship of everyone.

## Quick wins

- Rename the sidebar item.
- Ask Cuba only when Cuba is picked; waiver only when short of the time test.
- Retitle the four cards.
- Default the second country to the first; preselect United States for citizenship.
- Replace 'Family Head' in the cross-note with the person's name.
- Move the five '- optional' boxes under less common.

## Bigger changes

- Derive the qualifying test from facts and show the result.
- Count days and choose the 12-month period from the trips list.
- Show the exclude-vs-credit choice with numbers.
- The app writes 'Claiming Waiver' and collects the explanation.

## Questions for the owner

- May the app choose the qualifying test and the best 12-month period for the user (it changes the exclusion amount) and show them for confirmation?
- Can the screen show an estimated tax under 'exclude' and under 'credit' before the return is figured?

## Possible defects

- Sidebar 'Foreign income' promises more than the form covers.
- Days are asked twice (period total and per trip) and then cross-checked with a warning - a self-made inconsistency.
- 'Claiming Waiver' instruction asks the user to write on a generated form.

## Suggestions for the standard

- Add: when a legal test decides eligibility, ask the facts and show the verdict - never ask the user to name the test.
- Add a standard for choices between two tax treatments: two named options with the effect of each, not Yes/No on a compound sentence (S17 exception).
- '- optional' suffix should be '(optional)' everywhere (S18).

## Tax wording to verify

- Bona fide residence is a facts-and-circumstances test (intent, ties), not just 'lived there all year'; the derived verdict must still let the user choose physical presence, and must keep the 'statement to foreign authorities' disqualifier.
- 'Real home still in the United States' paraphrases 'abode' (which defeats a foreign tax home); keep the IRS definition in help.
- Choosing the exclusion, then revoking it, bars re-election for five years without consent - the treatment choice must say so.
- Housing 'exclusion' applies to employer-provided amounts, 'deduction' to the self-employed; the plain label must switch as today.
- The exclusion limit shown ($X) must come from reference data for 2026.

## Not checked

- Bona fide and physical presence follow-ups, trips list, wage and housing follow-ups: from code, not seen (the capture left the two choices unpicked).
- Tile 02 (end of page) spot-checked only.
- Help texts (data/foreign-earned-income-help.ts) not read.
- yamls/2555-foreign-earned-income-taxpayer.yaml not compared field by field.
- Country list length and searchability of the select not tested.

