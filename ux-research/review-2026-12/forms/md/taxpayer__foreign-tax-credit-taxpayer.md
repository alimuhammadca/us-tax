# Foreign tax credit (Form 1116)

- Tab: taxpayer | Section: Deductions | Form id: `foreign-tax-credit-taxpayer`
- Component: `us-tax-ui/src/app/forms/form-foreign-tax-credit.component.ts:80`
- Spouse copy: `foreign-tax-credit-spouse` - On a joint return the spouse copy has no 'Credit or deduction' question and no alternative minimum tax section (a note says the choice is made 'on the Family Head's Foreign tax credit screen'); it keeps the statements list, 'Paid or accrued' and the manual income cards with 'your spouse' wording. On separate returns it is a full copy. With nothing on file it is 963 px tall and still shows 'Paid or accrued' and 'Adjusted basis of all your spouse's investment assets'.
- Purpose: If a foreign country took income tax from you (most often from a mutual fund's foreign dividends), this lets that tax reduce your U.S. tax.
- Who needs it: Common in a small way: anyone whose Form 1099-DIV or 1099-INT shows foreign tax paid (usually a few dollars to a few hundred) - for them the app could do everything without questions. Occasional: people with foreign wages, pensions, rent or a K-1 with foreign tax. Rare: the manual per-country entry with categories.
- Proposed name: **Tax paid to other countries** - Income tax another country took from you can reduce your U.S. tax.
- Placement: stay in Deductions (credits group) but show the item only when a statement has foreign tax or the user says they have foreign income; rename in plain words.

## Scores (1 poor - 5 good)

| Area | Score | Why |
|---|---|---|
| layout | 2 | 1,330 px for 4 controls on the empty state; three levels of nested cards; four box widths (298/288/278/238) on one screen; first control at 498 px. |
| language | 2 | 'Paid or accrued', 'Passive category income', 'Section 951A category income', 'Expenses definitely related to it', 'section 904(b)(6)', 'PTEP' - the manual part is the IRS form's vocabulary unchanged; the top question is plain. |
| sections | 2 | Three single-question cards; nested cards break the three-level rule; the dollar and foreign-currency groups are marked only by a pale grey line. |
| flow | 3 | Statements first and the simple case detected is the right order; but the accrual election and the investment-assets basis come before the user has entered any income, and the AMT history question is asked of everyone. |
| speed | 3 | The common case (tax on a 1099-DIV) needs 1-3 clicks; the manual case needs up to 17 controls per country, 5 of them typed twice in two currencies. |
| relevance | 2 | No applicability gate: a person with no foreign tax anywhere still gets four sections and four questions (DE-8). |
| consistency | 2 | Shared look and bars, but its own card nesting, 'Take the credit / Deduct' radios instead of the common yes/no, unlabeled-help tax boxes (20 without help icons), and 'Family Head' in user text. |

## Today

With no foreign tax on file the page is 1,330 px with five boxed sections: a grey line saying no statement shows foreign tax, then 'Credit or deduction' (two radios), 'Paid or accrued' (yes/no), 'Foreign income and tax not on a statement' (an amount box 'Adjusted basis of all your investment assets' and an 'Add income' button) and 'The credit against the alternative minimum tax' (three radios). The first answerable control is at y=498, right at the limit of the first window. Adding income opens a card inside the section, and each country is a second card inside that card: 1 select + 5 amounts + a section 904(b)(6) yes/no + 5 foreign-tax amounts in dollars + the same 5 again in foreign currency + a date. Two countries make the page 2,866 px. Notes are pale grey; all amount boxes are borderless grey fills.

| Section | Opens when | Questions | Remark |
|---|---|---|---|
| Foreign tax on your statements | always | 0 | Read-only list with links when statements carry foreign tax ('Added for you:'); per Form 1099-DIV two optional boxes appear ('Foreign-source part of box 1a', 'Your adjusted basis in this fund'). Empty state is one grey sentence naming 5 forms. |
| Credit or deduction | always on the Family Head copy (also on the spouse copy for separate returns) | 1 | Shown even when there is no foreign tax at all. |
| Claiming without Form 1116 | statement tax > 0 and within $300 / $600 and nothing typed manually | 2 | From code, not seen. Good detection; two legal-sounding questions. |
| Paid or accrued | not deducting | 1 | Single yes/no in a card with Clear; shown to everyone. |
| Foreign income and tax not on a statement | not deducting and the no-form election not taken | 20 | Per income card: category, carried tax, (year), 2025 excess limit; per country: 17 controls. Card inside card inside card. |
| The credit against the alternative minimum tax | same as 'Credit or deduction' | 2 | Three-way history question; a permanent election behind one of the answers. |

Counts: sections 5, questions default 4, questions all open 30, help icons 28, notes 9, words all open 495, height default px 1330, height expanded px 2866, first question y px 498

## Findings

- **[High / relevance / effort M]** A filer with no foreign tax is told so ('No Form 1099-DIV, Form 1099-INT or Schedule K-1 (Form 1065, Form 1120-S or Form 1041) with foreign tax is entered for you under Statements.') and then still asked 'How do you want to use the foreign taxes?', 'Do you credit foreign taxes when they accrue, instead of when paid?', 'Adjusted basis of all your investment assets' and 'Have you claimed a foreign tax credit against the alternative minimum tax on an earlier return?'.
  - Evidence: foreign-tax-credit-taxpayer.default.png (1,330 px, 5 sections, 4 controls); component :126-198, :339
  - Recommendation: With nothing on statements, show one line and one question: 'Did you pay income tax to another country in 2026 that is not on a statement?' Everything else appears only after Yes (or when statements carry foreign tax). (S5, S6, S7)
- **[High / speed / effort M]** For the usual case - a few dollars of foreign tax on Form 1099-DIV, under $300 ($600 joint) - the user is still asked 'How do you want to use the foreign taxes?', 'Were the stocks and bonds held at least 16 days, and was every foreign tax legally owed (not refundable under a treaty) to a recognized country?' and 'Claim the credit without Form 1116?', plus 'Paid or accrued' and the AMT history.
  - Evidence: component :159-182 (from code, not seen - the capture had no statements)
  - Recommendation: State the outcome and offer a change: 'Your statements show $84 of foreign tax. We will take it as a credit, the simple way (no Form 1116). Change'. Keep the 16-day question as one short yes/no only if it cannot be assumed. (S5, S26)
- **[High / sections / effort L]** Card inside card inside card: section 'Foreign income and tax not on a statement' > 'Income 1' card > 'Country 1' card, each with its own Clear and Remove (up to 5 pill buttons in view). The 'Add a country' button sits inside the Income card and 'Add income' below it, 60 px apart, easy to confuse.
  - Evidence: foreign-tax-credit-taxpayer.expanded.p01/p02 tiles; component :199-336
  - Recommendation: Flatten: one item card per 'income from a country' (category chosen inside it, defaulting to the common one); carryover from earlier years moves to its own small section. Add at the bottom only. (S10, S12)
- **[High / speed / effort M]** Every country asks for the same five tax amounts twice: 'Foreign tax in U.S. dollars' (Withheld on dividends / rents and royalties / interest / Other foreign tax / PTEP) and 'The same tax in the foreign currency' with the same five labels, then a date. The two groups are separated only by a pale grey line of text.
  - Evidence: foreign-tax-credit-taxpayer.expanded.p02 tile; component :289-321
  - Recommendation: Ask 'What kind of income was the tax taken from?' once (one choice), then two boxes: amount in the foreign currency and amount in U.S. dollars, plus the date. Show the other kinds only via 'Add another kind of tax'. (S26, S6, S11)
- **[High / language / effort M]** Category select lists 'Passive category income', 'General category income', 'Section 951A category income', 'Foreign branch category income', 'Section 901(j) income', 'Certain income re-sourced by treaty', 'Lump-sum distributions' with no plain description; the card stays titled 'Income 1' until one is picked.
  - Evidence: component :41-45, :201
  - Recommendation: Ask 'What kind of income was it?' with plain choices: 'Interest, dividends, rent or other investment income', 'Wages, pension or business income', and the five rare ones under 'Other (rare)'. Map to the IRS category behind the scenes. (S14, S20, S6)
- **[High / language / effort M]** Legal and form wording in labels: 'Is this income from U.S. produced inventory sold outside the United States and treated as foreign source under section 904(b)(6)?' (asked for every country), 'Expenses definitely related to it', 'Business or passive activity interest', 'Adjusted basis of the assets producing it', 'Losses from other foreign sources', 'Withheld on distributions of previously taxed earnings (PTEP)', 'PTEP group of the distribution' with options like 'RPR951A - Reclassified pre-6/29/25 section 951A PTEP'.
  - Evidence: component :275, :429-450
  - Recommendation: Move the section 904(b)(6) question, PTEP fields, interest apportionment and asset-basis boxes into 'Less common situations' inside the item; rewrite the two that stay (see label_rewrites). (S6, S14, S20)
- **[Medium / flow / effort S]** 'Paid or accrued' ('Do you credit foreign taxes when they accrue, instead of when paid?') is a section of its own before any income is entered, with the warning 'Once chosen, accrual applies to every later year.' appearing only after Yes. A non-expert cannot answer; almost every individual is 'paid'.
  - Evidence: foreign-tax-credit-taxpayer.expanded.p01 tile (y~722-790); component :174-182
  - Recommendation: Assume 'paid' and say so in one line under the date field ('We count the tax in the year you paid it. Use the year it was owed instead - rare, permanent'), as a link that opens the election with the warning shown before the choice. (S6, S11, S18)
- **[Medium / relevance / effort M]** 'The credit against the alternative minimum tax' asks everyone 'Have you claimed a foreign tax credit against the alternative minimum tax on an earlier return?' with options 'Yes - and the simplified method was chosen that first time', 'Yes - and it was not chosen', 'No - this is the first year'. The section's own note says 'This matters only in a year the alternative minimum tax applies.'
  - Evidence: foreign-tax-credit-taxpayer.expanded.p03 tile; component :339-365
  - Recommendation: Show it only when the return actually has alternative minimum tax and a foreign tax credit; otherwise never. When shown, explain in one sentence and default nothing. (S7, S6)
- **[Medium / layout / effort S]** 'Adjusted basis of all your investment assets' is the first box of the manual section, above the 'Add income' button and outside any item. It is needed only when investment interest must be split between U.S. and foreign income.
  - Evidence: foreign-tax-credit-taxpayer.default.png (y~935-990); component :188-198 (comment: Form 1116 line 4b asset method)
  - Recommendation: Show it only when the return has investment interest expense and manual foreign income; put it in 'Less common' with a plain label. (S7, S11)
- **[Medium / accessibility / effort S]** Notes and group labels are pale grey on white: the empty-state sentence, 'One card for each category of income, with a row for each country. Leave this empty when the statements above are all.', 'Foreign tax in U.S. dollars', 'The same tax in the foreign currency', 'This matters only in a year the alternative minimum tax applies.' The two currency group titles are the only thing separating ten identical boxes.
  - Evidence: foreign-tax-credit-taxpayer.default.png and expanded.p02 tile (section-instructions colour; visual_deductions.md measures this class below 4.5:1)
  - Recommendation: Use body-text colour for notes; make group titles real sub-headings. (S22, S10)
- **[Low / language / effort S]** User-facing 'Family Head': 'On a joint return the choice is made once, on the Family Head's Foreign tax credit screen.' Also the link text 'Standard or itemized deductions (line 6)' and the option 'Deduct them on Schedule A'.
  - Evidence: component :143, :147-155
  - Recommendation: 'This choice is made once for both of you, on <first name>'s screen.' and 'Deduct them instead (only helps if you itemize)'. (S20, S14)
- **[Low / validation / effort S]** After Save the status reads 'Saved. Still to answer: income 1: the category; income 1: a country' - positions, not field names, and no jump to the field. Twenty tax boxes per country have no help icon; the legacy box 'Total foreign tax (an older entry - better split above)' can appear with developer wording.
  - Evidence: component :723-741, :299-303 (from code)
  - Recommendation: List missing items as links in plain words ('Choose the kind of income for France'); remove or migrate the legacy box. (S23, S24)
- **[Medium / other / effort M]** No result line: the user never sees the foreign tax counted, the credit expected or what carries forward; the statements list shows amounts but not their total.
  - Evidence: template :91-124 has per-row amounts only
  - Recommendation: Add 'Foreign tax counted so far: $X' under the list and, after compute, 'Credit: $Y; carried to 2027: $Z'. (S13)
- **[Medium / consistency / effort M]** Frame: content 993 px wide with no maximum; 48 px between sections; static Reset / Save bar at the foot of up to 2,866 px; dates 'YYYY-MM-DD'; small radios.
  - Evidence: metrics foreign-tax-credit-taxpayer.expanded.json (formView w 993, widths 278 x32 / 288 x3 / 238 x2 / 298 x1, actionsBar static)
  - Recommendation: Apply the standard page frame, field kit and sticky footer. (S2, S4, S15, S16, S17, S19)

## Proposed form

1. **What we already have** - shown when: Always
   - Read-only list: '<Fund name> Form 1099-DIV: $84 foreign tax' with links, and a total 'Foreign tax counted so far: $84'
   - Or: 'None of your statements show foreign tax.'
   - _No card when empty - one sentence._
2. **The simple case (verdict, not questions)** - shown when: All foreign tax is on statements and is $300 or less ($600 joint), no territory income excluded
   - 'We will take this as a credit the simple way - no extra form.'
   - Did you hold these investments for more than 15 days around the dividend date? (Yes / No)
   - Links: 'Deduct it instead' and 'Use the full form anyway'
   - _The form can end here for most people: 0-1 clicks._
3. **Anything not on a statement?** - shown when: Always (the only opening question when step 1 is empty)
   - Did you pay income tax to another country in 2026 that is not on a statement? (for example on foreign wages, a pension, rent or a bank account abroad)
   - _No = done. Yes opens step 4._
4. **Income and tax from <country> (repeatable item card)** - shown when: Step 3 = Yes; one card per country and kind of income
   - Which country?
   - What kind of income was it? (investment income / wages, pension or business / other - rare)
   - Income you received from this country in 2026 (U.S. dollars)
   - What was the tax taken from? (dividends / interest / rent or royalties / other)
   - Tax in the foreign currency
   - Tax in U.S. dollars
   - Date the tax was paid
   - Less common for this income: costs paid only to earn it; losses from other foreign income; share of business or rental interest; goods you made in the U.S. and sold abroad; previously taxed earnings of a foreign company (PTEP) and its group
   - _Collapsed summary when done: 'France - dividends - $120 tax'. Add another at the bottom; Remove with confirmation._
5. **From earlier years** - shown when: Last year's return here carried foreign tax (pre-filled, read-only with 'change'), or the user answers Yes to 'Do you have foreign tax from earlier years that you could not use?'
   - Kind of income it belongs to
   - Amount not used yet
   - Which year is it from?
   - Unused credit room from 2025 (only when 2025 was not done here)
   - _Separated from the country cards._
6. **Statement details we may need (per Form 1099-DIV)** - shown when: A Form 1099-DIV with foreign tax exists AND the full form is being used
   - How much of these dividends came from outside the U.S.? (empty = all)
   - What this fund cost you (only when you also have investment interest)
   - _Hidden in the simple case, where they do not matter._
7. **Less common choices (closed)** - shown when: User opens it, or the fact applies
   - Deduct foreign tax instead of taking a credit
   - Count foreign tax in the year it was owed, not paid (permanent)
   - What all your investments cost you (only with investment interest)
   - Alternative minimum tax: earlier use of the foreign tax credit and the simplified method (only when AMT applies this year)
   - _Each with one line of consequence before the choice._
8. **Result** - shown when: After compute
   - 'Foreign tax credit: $X. Carried to 2027: $Y.'
   - _S13._

## Label rewrites

| Current | Proposed | Why |
|---|---|---|
| How do you want to use the foreign taxes? - Take the credit / Deduct them on Schedule A | We will take your foreign tax as a credit (this is almost always better). [Deduct it instead] | States the default; the alternative helps only itemizers and rarely wins. |
| Were the stocks and bonds held at least 16 days, and was every foreign tax legally owed (not refundable under a treaty) to a recognized country? | Did you hold these investments for more than 15 days around the dividend date? (If you did not buy and sell them within a few weeks, answer Yes.) | One idea per question; the treaty-refund condition goes to help. |
| Claim the credit without Form 1116? | (no question) 'Your foreign tax is $84, under the $300 limit, so no extra form is needed.' [Use the full form anyway] | The app already knows the conditions are met. |
| Do you credit foreign taxes when they accrue, instead of when paid? | Count foreign tax in the year it was owed rather than the year you paid it? (rare; once chosen it stays for all later years) | Explains 'accrue' and puts the permanence in the question. |
| Category of income | What kind of income was it? | Question form; options in plain words. |
| Income from that country | Income you received from this country in 2026 (before tax, in U.S. dollars) | Says gross and currency. |
| Expenses definitely related to it | Costs you paid only to earn this income (optional) | Plain; 'definitely related' is form wording. |
| Unused tax carried from earlier years / Year it arose | Foreign tax from earlier years you could not use yet / Which year is it from? | Plain; matches the carryover schedule on last year's Form 1116. |
| 2025 excess limit for this category (if that return wasn't prepared here) - placeholder 'Blank = last year's return here' | Unused room for foreign tax credit from 2025 (from your 2025 Form 1116) - shown only when 2025 was not done here | Removes the condition from the label and the instruction from the placeholder. |
| Foreign tax in U.S. dollars / The same tax in the foreign currency - Withheld on dividends, Withheld on rents and royalties, Withheld on interest, Other foreign tax, Withheld on distributions of previously taxed earnings (PTEP) | What was the tax taken from? (dividends / interest / rent or royalties / other) - Tax in the foreign currency - Tax in U.S. dollars | One kind is the norm; two boxes instead of ten. |
| Date accrued / Date paid | Date the tax was paid (or 'Date the tax was owed' when the rare election is on) | Plain; format MM/DD/YYYY. |
| Adjusted basis of all your investment assets | What all your investments cost you, in total (needed only to split investment interest) | Says why it is asked; belongs in 'Less common'. |
| Foreign-source part of box 1a ($X) - placeholder 'All of box 1a' | How much of these dividends came from outside the U.S.? (your fund's year-end statement shows it; leave empty if unsure and we use all $X) | Tells the user where to find it and what blank means. |
| Have you claimed a foreign tax credit against the alternative minimum tax on an earlier return? | In an earlier year, did you owe alternative minimum tax and use a foreign tax credit against it? - No, never / Yes, with the simplified method / Yes, without it / Not sure | Adds 'Not sure' and plain order; shown only when AMT applies. |

## Notes and help

| Current | Action | Proposed |
|---|---|---|
| Income tax you paid to a foreign country or U.S. territory in 2026 can lower your U.S. tax - as a credit (Form 1116, Foreign Tax Credit) or as a deduction. The tax on your statements is added for you; enter here only what no statement shows. | shorten | Income tax another country took from you can reduce your U.S. tax. Tax shown on your statements is already counted - add here only what no statement shows. |
| No Form 1099-DIV, Form 1099-INT or Schedule K-1 (Form 1065, Form 1120-S or Form 1041) with foreign tax is entered for you under Statements. | shorten | None of your statements show foreign tax. |
| One card for each category of income, with a row for each country. Leave this empty when the statements above are all. | cut | (replaced by the opening question 'Did you pay income tax to another country that is not on a statement?') |
| Once chosen, accrual applies to every later year. | merge | Shown before the choice, inside the question. |
| This matters only in a year the alternative minimum tax applies. Answer from earlier returns. | cut | (the section is hidden unless alternative minimum tax applies) |
| Enter the foreign taxes on Standard or itemized deductions (line 6); nothing more is needed here. | shorten | You chose to deduct. Enter the foreign tax on Standard or itemized deductions, under taxes you paid. [Go there] |
| On a joint return the choice is made once, on the Family Head's Foreign tax credit screen. | shorten | Credit or deduction is chosen once for both of you, on <name>'s screen. |

## Hide when not relevant

| What | Hide when | The app already knows from |
|---|---|---|
| Whole form in the sidebar | No statement shows foreign tax AND the user has not said they have foreign income (keep reachable through one question on a 'less common' list) | Form 1099-DIV box 7, Form 1099-INT box 6, Schedule K-1 box 21 / foreign tax codes (already read by this component into 'statements') |
| 'Credit or deduction', 'Paid or accrued', manual cards, AMT section | No foreign tax on statements and 'not on a statement' is unanswered or No | component 'statements' list + new single question |
| 'The credit against the alternative minimum tax' | The computed return has no alternative minimum tax (Form 6251 result) or no foreign tax credit | computed return (Form 6251), TaxReturnService |
| 'Adjusted basis of all your investment assets' and per-fund basis boxes | No investment interest expense on the return | Investment interest (Form 4952) screen / computed Form 4952 |
| Section 904(b)(6) inventory question | The person has no Schedule C business with inventory | Business income (Schedule C, cost of goods sold) |
| PTEP amounts and group | No Form 5471 / section 962 / 965 data on the return | section962 / Form 8992-type inputs, if any |
| '2025 excess limit for this category' | The 2025 return was prepared here | prior-year return (the placeholder already says 'Blank = last year's return here') |
| Spouse copy's 'Paid or accrued' and manual section on a joint return | Spouse has no foreign tax on statements and has not answered the opening question Yes | same statements check, spouse-owned |

## Ask once

| Question | Also asked on | Should live on |
|---|---|---|
| Credit or deduction for foreign taxes | Standard or itemized deductions has a foreign taxes line (line 6) the user is sent to when deducting | This form; the deductions screen shows it read-only |
| Foreign tax amounts on dividends and interest | Form 1099-DIV box 7 / Form 1099-INT box 6 (statements) - correctly not re-asked | Statements (keep as is) |
| Territory income exclusion (affects the no-form election) | Form 4563 / territory screens | Those screens (already read) |
| Alternative minimum tax foreign tax credit history | Possibly the AMT inputs (not checked) | One place, shown only when AMT applies |

## Fill in for the user

| Field | From | How shown |
|---|---|---|
| Foreign tax and country per statement | Form 1099-DIV, Form 1099-INT, Schedules K-1 | Already listed with links ('Added for you:') - keep, add a total |
| Credit vs deduction | Default to credit | Stated as a sentence with a 'Deduct it instead' link (a default, flagged as changeable) |
| Carryover of unused foreign tax and its year; 2025 excess limit | Last year's return done here, or the uploaded last-year return's Form 1116 | 'From your 2025 return - change' |
| Paid vs accrued, AMT simplified-method history | Last year's answers (these never change once chosen) | Carried forward silently; visible under 'Less common choices' |

## Input speed

- Typical user: An investor with one or two Forms 1099-DIV showing $20-$200 of foreign tax, filing jointly (estimate).
- Today: Estimate: 5 clicks (credit, holding question, claim without form, paid/accrued, AMT history) across a 1,300-1,500 px page, reading about 200 words including 'accrue' and 'simplified method'; nothing typed.
- After: Estimate: 0-1 clicks on a page that fits one window; nothing typed.
- Biggest saving: Turning the simple case into a stated outcome ('we will take it as a credit, no extra form') instead of five questions.

## Quick wins

- Hide 'Credit or deduction', 'Paid or accrued', the manual section and the AMT section when no foreign tax exists and nothing was entered.
- Replace 'Family Head's' in the spouse note.
- Darken the section notes and the two currency group titles.
- Move 'Adjusted basis of all your investment assets' below the income cards and show it only with investment interest.
- Show the accrual warning before the choice, not after.
- Add a total under the statements list.

## Bigger changes

- Simple-case verdict with no questions (or one).
- Flatten the Income > Country nesting into one item card with plain 'kind of income' choices.
- One kind of tax, two currency boxes, instead of 5 + 5.
- 'Less common' disclosure for section 904(b)(6), PTEP, apportioned interest, losses, asset basis, accrual, AMT history.

## Questions for the owner

- May the app default to 'credit' and to the no-Form-1116 election when the conditions are met, showing only a 'change' link?
- May 'paid' be assumed (accrual offered as a rare, permanent choice under 'Less common')?
- Can the 16-day holding and 'legally owed' conditions be reduced to one plain question, with the rest in help?
- Should the sidebar item be hidden when no statement shows foreign tax, with entry through a 'less common' question?

## Possible defects

- Empty state still asks four questions that cannot matter (no foreign tax anywhere).
- A legacy field label can reach the user: 'Total foreign tax (an older entry - better split above)' (component :300).
- 20 foreign-tax boxes per two countries have no help icon while every other box has one (component :292-314).
- 'missing answers' text uses positions ('income 1: the category'), not the card's visible title once a category is chosen.
- Spouse copy on a joint return shows 'Paid or accrued' although the comment says paid/accrued is one answer per person - confirm it is really per person and not per return for a joint Form 1116.

## Suggestions for the standard

- Add a 'verdict instead of questions' rule: when the app can decide an election in the user's favour from known facts, state the outcome with a 'change' link.
- Add a rule for amounts needed in two currencies (pair of boxes side by side, currency named in the label).
- Add a rule that permanent elections show their consequence before the choice and are never pre-selected.

## Tax wording to verify

- The choice of credit vs deduction applies to all foreign taxes for the year - a plain rewrite must not suggest it can be mixed.
- The no-Form-1116 election has more conditions than the amount: all foreign income is passive, all reported on a payee statement, and the holding-period and 'legally owed' tests; with the election no carryover to or from the year is allowed. A defaulted election must still tell the user it gives up carryovers.
- '16 days within the 31-day period around the ex-dividend date' is the actual test (longer for some preferred stock); the plain question is an approximation and needs the exact rule in help.
- Accrual is an election that binds all later years; cash-basis is the default for individuals.
- Mapping plain 'kind of income' choices to IRS categories: wages are general category, but some high-taxed passive income is re-categorised; keep the IRS category visible in help or in a 'details' line.
- U.S. territories count as foreign countries here, except the U.S. Virgin Islands special case (Form 8689) - keep that in the country help.

## Not checked

- The state with statements carrying foreign tax ('Added for you', 'Claiming without Form 1116') was not in the captures - described from code, not seen.
- The 2,454-word help file was sampled by title, not read in full.
- yamls/foreign-tax-credit-taxpayer.yaml not compared field by field.
- Separate-return (MFS) variant of the spouse copy not seen.
- No live run: keyboard order, the searchable country list and Save messages are from code.
- Word count is an estimate (rendered characters / 6).

