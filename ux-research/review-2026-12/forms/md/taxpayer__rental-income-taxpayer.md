# Rental & royalty income

- Tab: taxpayer | Section: Incomes | Form id: `rental-income-taxpayer`
- Component: `us-tax-ui/src/app/forms/form-rental-income.component.ts:253`
- Spouse copy: `rental-income-spouse` - Same component (formId switches the wording to 'your spouse'). Title shows '(spouse)'. On a joint return it lists the other spouse's Forms 1098 too, marked "(the Family Head's)" - a program word. No structural difference; a jointly owned rental has no stated home (which tab?) except the qualified-joint-venture question.
- Purpose: Tell us about each house, flat, land or other property you rent out, and any royalties you get (oil, gas, books, patents), so we can work out the income or loss.
- Who needs it: Landlords and royalty owners only - occasional (roughly 1 filer in 10 has a rental; royalties and REMICs are rare / very rare).
- Proposed name: **Rental property and royalties** - Property you rent out, and royalties from oil, gas, books or patents.
- Placement: stay in Incomes; merge Farm rental (Form 4835) in as a property type later; move REMIC under 'Less common' here or to Other incomes - it is not rental income in a user's mind.

## Scores (1 poor - 5 good)

| Area | Score | Why |
|---|---|---|
| layout | 3 | Shared card look and a tidy 3-column expense grid, but full 993 px width, address as 5 stacked 621 px rows, a 2,300 px property card with no collapse and no totals. |
| language | 2 | Gate and expense labels are plain; the block before the first property and the 'Passive loss and at-risk rules' group are tax-code language ('section 469(c)(7)(A) election', 'materially participate', 'Amount at risk'). |
| sections | 3 | Property card with sub-groups is the right idea, but sub-headings are shouting capitals, rare groups are equal in weight to Income/Expenses, and REMIC is a top-level section for everyone. |
| flow | 2 | Seven professional/election questions come before 'what is the address and how much rent'; days-rented (which decides how expenses are split) comes after the expenses. |
| speed | 2 | A one-house landlord meets ~45 questions and answers ~12 Yes/No radios that are almost always the same; no defaults, no totals, every money box shows cents. |
| relevance | 2 | REMIC, real-estate-professional chain, QBI safe harbor, at-risk, AMT carryover, mostly-land and self-rental questions are shown to every landlord. |
| consistency | 4 | Built on the shared list-driven pattern (Clear/Remove pills, form-view styles); deviations are the stacked address and capital sub-headings shared with sibling screens. |

## Today

The page opens with two boxes: a Yes/No gate ('Did you have rental real estate or royalty income in 2026?') and, already open for everyone, 'Residual interests in REMICs' with an 'Add a REMIC' button. After Yes, up to 7 more Yes/No questions about being a real estate professional, the 'section 469(c)(7)(A) election', a QBI safe harbor and Forms 1099 appear BEFORE the first property. Each property is then one card about 2,300 px tall with 8 capital-letter sub-headings (The property, Income, Expenses, Days and personal use, Passive loss and at-risk rules, Sale ...), 36 visible questions and an info icon on every one. Two properties make the page 6,373 px (7.9 windows). There is no total anywhere: the user never sees rent minus expenses.

| Section | Opens when | Questions | Remark |
|---|---|---|---|
| Rental and royalty income | always (gate inside) | 9 | 1 gate + up to 7 rare Yes/No questions + 'Passive income not entered anywhere else' money box; all shown before any property |
| Property N (repeats) | gate = Yes | 36 | 8 sub-groups; 14 expense boxes; mineral-royalty groups (Depletion, Cost depletion, Lease) swap in when 'Royalty' is picked; up to ~60 saved keys per property |
| Residual interests in REMICs | always - not gated | 5 | Open even when the gate is No or unanswered; 5 fields per REMIC after 'Add a REMIC' |

Counts: sections 4, questions default 1, questions all open 86, help icons 86, notes 8, words all open 1100, height default px 856, height expanded px 6373, first question y px 346

## Findings

- **[High / relevance / effort S]** 'Residual interests in REMICs' is a full section on the first window for every user, even after answering No: "Only for the holder of a residual interest in a real estate mortgage investment conduit, from the quarterly Schedules Q (Form 1066). Most people have none."
  - Evidence: screens/incomes/rental-income-taxpayer.default.png (card at y=435); us-tax-ui/src/app/forms/form-rental-income.component.ts:404-447 (no *ngIf)
  - Recommendation: Move to a closed 'Less common' disclosure at the very end, shown only after the gate is Yes or when a REMIC row already exists; or move it to Other incomes. (S6 S7)
- **[High / flow / effort M]** After Yes the user is asked, before any property: 'Did you qualify as a real estate professional in 2026 (more than 750 hours and more than half of your work in real estate businesses)?', then 'Do your rentals meet the safe harbor for the qualified business income deduction (250 hours of rental services, separate books)?', then 'Did you make any payments in 2026 for these rentals that would require filing Forms 1099 ...?' and a money box 'Passive income not entered anywhere else (not a Schedule K-1 entered under Statements)'.
  - Evidence: screens/incomes/rental-income-taxpayer.expanded.png y=440-1060; us-tax-ui/src/app/forms/form-rental-income.component.ts:581-595
  - Recommendation: Put the properties first. Move these to a final section 'About all your rentals' with the professional question behind 'Less common'; ask the Forms 1099 pair last (it is a Schedule E tick box, not a money question). (S11 S6)
- **[Medium / language / effort S]** 'Do you treat all your rental real estate as one activity (the section 469(c)(7)(A) election)?' followed by a 3-line note: "In the first year the election is made, attach a statement to the original return declaring that you are a qualifying taxpayer for the year and are making the election under section 469(c)(7)(A)..."
  - Evidence: screens/incomes/rental-income-taxpayer.expanded.png y=512-610; us-tax-ui/src/app/forms/form-rental-income.component.ts:584, 312-315
  - Recommendation: Reword to 'Have you chosen to count all your rentals as one for the hours test?' and move the statement requirement to help; the app should say whether it produces that statement. (S20 S21)
- **[Medium / layout / effort S]** Address is five stacked rows, each 621 px wide: 'Address (number and street)', 'Apt. no.', 'City or town', 'State', 'ZIP code' - 400 px of height for one address; State is a free text box.
  - Evidence: screens/incomes/rental-income-taxpayer.expanded.png y=1500-1880; us-tax-ui/src/app/forms/form-rental-income.component.ts:144-150, .field.span2
  - Recommendation: One address block: street (long), apt (96), city (320), state as a list (200), ZIP (96) on two lines, as on the Address form. (S15 S12)
- **[High / speed / effort M]** Every property shows 14 expense money boxes with '0.00' placeholders and no total; nothing shows rent minus expenses or whether the loss will be limited.
  - Evidence: screens/incomes/rental-income-taxpayer.expanded.png y=2000-2400
  - Recommendation: Add a result line at the foot of each property ('Rent $14,400 - expenses $9,850 = $4,550 before depreciation') and one page total; whole dollars. (S13 S15)
- **[High / flow / effort S]** 'Days rented at a fair rental price' and 'Days of personal use' come after the expenses, yet they decide whether the follow-up 'How are the expenses above entered?' (rental share / whole-year totals) appears - the user learns after typing 14 numbers that they may have entered the wrong kind of number.
  - Evidence: us-tax-ui/src/app/forms/form-rental-income.component.ts:201-209
  - Recommendation: Ask days and personal use straight after the address, before income and expenses; if personal days > 0, ask how the amounts will be entered first. (S11)
- **[High / relevance / effort M]** Every rental property shows the whole 'Passive loss and at-risk rules' group: 5-option 'What kind of rental is this?', 'Did you take part in managing it', 'Did you materially participate ...', 'Is it rented to a business you materially participate in', 'Is less than 30% of its cost depreciable (mostly land)?', 'Amount at risk - leave blank if fully at risk', three carryover boxes including 'The same carryover for the alternative minimum tax - only if different'.
  - Evidence: screens/incomes/rental-income-taxpayer.expanded.png y=2600-3200; us-tax-ui/src/app/forms/form-rental-income.component.ts:213-228
  - Recommendation: Keep two questions open (kind of rental defaulting to long-term; did you help manage it). Put the rest under 'Less common for this property'. Show carryover boxes only when last year's return on file has a carryover or the user opens them. (S6 S7 S11)
- **[Medium / prefill / effort M]** Carryovers ('Passive loss carried over from 2025 (Form 8582)', 'Loss carried over from 2025 because it was more than the amount at risk (Form 6198)') are typed per property even though last year's properties are carried forward by 'Add the N properties from 2025'.
  - Evidence: us-tax-ui/src/app/forms/form-rental-income.component.ts:225-227, 665-677
  - Recommendation: When last year's return was done here, fill the carryovers from it and show them read-only with 'from your 2025 return - change'. (S8 S9 S26)
- **[Medium / language / effort M]** Royalty path uses specialist wording: 'Which mineral?' with options like 'From a U.S. deposit: lead, zinc, nickel, lithium, tungsten, asbestos, bauxite, mica or another mineral the law lists at 22% (22%)', 'Units (barrels, mcf, tons) paid for in 2026', 'Depletion - leave blank to have it figured'. (from code, not seen: capture used rental properties)
  - Evidence: us-tax-ui/src/app/forms/form-rental-income.component.ts:115-133, 184-200
  - Recommendation: Lead with the common case (oil or gas / book, music, patent). Keep mineral detail behind the 'Another mineral' choice and move the percentage out of the option text. (S20 S6)
- **[Medium / sections / effort M]** Sub-headings inside a property are 13.6 px capitals with a rule ('THE PROPERTY', 'PASSIVE LOSS AND AT-RISK RULES'); the property title 'Property 1' stays generic until the street is typed; a card cannot be collapsed, so property 2 starts 2,300 px down.
  - Evidence: screens/incomes/rental-income-taxpayer.expanded.png y=1170, 3450
  - Recommendation: Sentence-case small headings; title the card with the address as soon as known; collapse saved properties to one summary line ('12 Elm St - rent $14,400, expenses $9,850'). (S10 S12)
- **[High / flow / effort L]** Three pointer notes at the bottom of each property send the user to other screens: 'Depreciation (Schedule E line 18) is figured from this property's assets ... Add each on Depreciable assets as a rental asset described "as this property is".', 'Enter the sale itself on Business property sales', and the Schedule A note.
  - Evidence: screens/incomes/rental-income-taxpayer.expanded.png y=3250-3300; us-tax-ui/src/app/forms/form-rental-income.component.ts:386-394
  - Recommendation: Depreciation is the largest rental deduction: show it in the property card ('Depreciation: 2 assets, $5,300 - open') with an 'Add the building' action, instead of a note. The empty-description text 'as this property is' reads as a bug. (S13 S21)
- **[Low / defect / effort S]** With no address typed the depreciation note reads: 'Add each on Depreciable assets as a rental asset described "as this property is".' - a fallback string that makes no sense to a reader.
  - Evidence: screens/incomes/rental-income-taxpayer.expanded.png y=3270; us-tax-ui/src/app/forms/form-rental-income.component.ts:392
  - Recommendation: Hide the quoted part until the property has an address, or say 'for this property'. (S20)
- **[Low / language / effort S]** 'Mortgage interest paid to banks, etc.', 'Other interest', 'Vehicle loan interest (business-use part)', 'Taxes', 'Commissions' copy the Schedule E line names; 'Taxes' alone is ambiguous to a non-expert (income tax? property tax?).
  - Evidence: us-tax-ui/src/app/forms/form-rental-income.component.ts:164-181
  - Recommendation: 'Mortgage interest', 'Property taxes and other taxes on the rental', 'Loan interest on a vehicle used for the rental'; keep the Schedule E line in help. (S14 S20)
- **[Low / consistency / effort S]** Related-buyer question is a radio list 'No - an unrelated buyer / Yes - a related buyer' while every other Yes/No on the page is the Yes/No pair; property type and rental kind are 5-line radio lists.
  - Evidence: screens/incomes/rental-income-taxpayer.expanded.png y=3160-3230
  - Recommendation: Use the one Yes/No control; use a select for 5+ options to save 150 px per list. (S17)
- **[Medium / validation / effort M]** Required answers are only reported after Save in one sentence: 'Saved. Still to answer before the return can be computed: property 1: the address, the rents received, the days rented.' Only the gate carries '*'.
  - Evidence: us-tax-ui/src/app/forms/form-rental-income.component.ts:709-726, 792
  - Recommendation: Mark required fields per the standard and make the after-save list clickable to the field. (S18 S23 S24)
- **[Medium / accessibility / effort S]** Section instruction under REMIC is rgb(148,163,184) on white (about 2.6:1); 86 info icons are extra tab stops (tabindex=0) between every pair of fields.
  - Evidence: data/metrics/rental-income-taxpayer.expanded.json notes[7]; us-tax-ui/src/app/forms/form-rental-income.component.ts:272
  - Recommendation: Darken notes to 4.5:1; take help icons out of the Tab order or make help reachable by a key from the field. (S22 S25)
- **[Low / other / effort S]** The spouse copy can show a Form 1098 labelled "(the Family Head's)".
  - Evidence: us-tax-ui/src/app/forms/form-rental-income.component.ts:655
  - Recommendation: Use the person's first name. (S20)
- **[Low / prefill / effort M]** Good: last year's unsold properties fill a blank screen with the note 'Filled in from your 2025 Rental & royalty income: N properties. Enter the 2026 amounts and check each property.', and a Form 1098 can be linked so box 1 is used. Keep both.
  - Evidence: us-tax-ui/src/app/forms/form-rental-income.component.ts:665-677, 172-174
  - Recommendation: Keep; extend the same idea to carryovers and to Form 1099-MISC box 1 (rents) / box 2 (royalties) on file. (S5 S9)

## Proposed form

1. **Start** - shown when: always
   - Did you rent out property or receive royalties in 2026? (Yes / No)
   - _Pre-answered Yes with a reason when last year's return has unsold properties or a Form 1099-MISC with box 1 or 2 is on file. No = nothing else shows._
2. **Your properties (list)** - shown when: Yes
   - Summary row per property: address, rent, expenses, result - Edit / Remove
   - Add a property / Add a royalty
   - Add the N properties from 2025
   - _Collapsed rows; page total 'Rental income so far: $...'._
3. **Property - basics** - shown when: a property is open
   - Is this a rental property or a royalty?
   - What type of property is it? (list)
   - Address (one block)
   - Days rented at a normal rent in 2026
   - Days you or your family used it yourselves
   - (if personal days > 0) Are the amounts below for the whole year or only the rental part?
   - (joint return) Do the two of you own and run it together?
   - _Days before money._
4. **Property - money in** - shown when: property open
   - Rent received in 2026 (or royalties received)
   - _Prefill from Form 1099-MISC box 1/2 when matched._
5. **Property - money out** - shown when: property open
   - Mortgage interest (pick the Form 1098, or type)
   - Property taxes
   - Insurance
   - Repairs
   - Cleaning and maintenance
   - Utilities
   - Management fees
   - Advertising
   - Legal and professional fees
   - Supplies
   - Auto and travel
   - Commissions
   - Other interest
   - Other expenses
   - Depreciation: shown from Depreciable assets, with 'Add the building'
   - _Common first; result line under the group._
6. **Property - sold?** - shown when: property open
   - Did you sell or give up the whole property in 2026?
   - (Yes) Was the buyer related to you?
   - _Link to the sale screen appears only on Yes._
7. **Property - less common (closed)** - shown when: user opens, or last year's data has values
   - What kind of rental is this? (default long-term)
   - Did you help manage it?
   - Did you work on it regularly and substantially?
   - Is it rented to your own business?
   - Is it mostly land?
   - Amount you could lose, if not all
   - Unused losses from 2025 (three boxes)
   - Vacation-home carryovers (only when the days make it a home)
8. **About all your rentals** - shown when: at least one rental saved
   - Did you pay anyone $2,000 or more for work on the rentals (Forms 1099 needed)? - then: did you or will you file them?
   - Less common (closed): Is real estate your main job? -> count rentals as one -> hours questions; 250-hour business-income deduction test; other passive income
9. **Royalty detail** - shown when: property is a royalty
   - What kind of royalty? (oil or gas / other mineral or timber / book, music, patent / other)
   - (mineral only) depletion questions
   - _Mineral questions never show for a copyright royalty._
10. **Mortgage pool investments (REMIC)** - shown when: Less common at the end, closed
   - Name
   - EIN
   - Schedule Q amounts

## Label rewrites

| Current | Proposed | Why |
|---|---|---|
| Did you qualify as a real estate professional in 2026 (more than 750 hours and more than half of your work in real estate businesses)? | Is real estate your main job? (You worked more than 750 hours in 2026 in real estate businesses, and that was more than half of all your work.) | Leads with the plain idea; test stays intact. |
| Do you treat all your rental real estate as one activity (the section 469(c)(7)(A) election)? | Have you chosen to count all your rentals together as one when adding up your hours? | Removes the statute number from the label. |
| Did you materially participate in this rental (for example more than 500 hours in 2026)? | Did you work on this rental regularly and substantially in 2026 (for example more than 500 hours)? | 'Materially participate' is unknown to non-experts. |
| Do your rentals meet the safe harbor for the qualified business income deduction (250 hours of rental services, separate books)? | Did you (or people you hired) spend at least 250 hours on your rentals in 2026, and do you keep separate books for them? | States the test, not its name. |
| Passive income not entered anywhere else (not a Schedule K-1 entered under Statements) | Other income from businesses or investments you do not work in, not entered anywhere else (optional) | 'Passive income' is jargon; mark optional. |
| Days rented at a fair rental price | Days it was rented at a normal market rent in 2026 | Plain. |
| Amount at risk - leave blank if fully at risk | Only if you could not lose all the money you put in (for example a loan you are not personally liable for): the amount you could lose | Explains when to fill it. |
| Passive loss carried over from 2025 (Form 8582) | Loss from this property you could not use in 2025 (2025 Form 8582) | Plain. |
| The same carryover for the alternative minimum tax - only if different | The same unused loss, as figured for the alternative minimum tax - only if it is a different amount | Complete sentence. |
| Is less than 30% of its cost depreciable (mostly land)? | Is it mostly land (buildings and equipment are less than 30% of what it cost)? | Plain first. |
| Rental or royalty | What is this? | Label is not a question; options carry the meaning. |
| Taxes | Property taxes and other taxes on this rental | Ambiguous one-word label. |
| Residual interests in REMICs | Mortgage pool investments (REMIC residual interests - you would have a Schedule Q) | Tells a normal user they can skip it. |
| Excess inclusion (Schedules Q, line 2c) | Excess inclusion - Schedule Q, line 2c (add the four quarters) | Says to add the quarters. |

## Notes and help

| Current | Action | Proposed |
|---|---|---|
| Tell us about each property you rented out or got royalties from in 2026. We figure the income or loss on Schedule E (Supplemental Income and Loss), including the passive loss and at-risk limits. | shorten | Tell us about each property you rented out, and any royalties you received, in 2026. We work out the income or loss. |
| In the first year the election is made, attach a statement to the original return declaring that you are a qualifying taxpayer for the year and are making the election under section 469(c)(7)(A). It applies to that year and all later ye... | move to help | We answer the hours questions once for all your rentals. (Help: the first year you choose this, a signed statement goes with the return.) |
| Depreciation (Schedule E line 18) is figured from this property's assets - the building, improvements, furniture and appliances. Add each on Depreciable assets as a rental asset described "...". | merge | Replace with a row in the card: 'Depreciation for this property: $0 - add the building and anything else you depreciate'. |
| Only for the holder of a residual interest in a real estate mortgage investment conduit, from the quarterly Schedules Q (Form 1066). Most people have none. | shorten | Only if you received a Schedule Q. Most people have none. |
| The personal share of this property's mortgage interest and real estate taxes is carried to Schedule A - don't enter it again on Standard or itemized deductions. | keep | The part of the mortgage interest and property tax for your own use is moved to your itemized deductions for you - do not enter it there again. |
| Help texts (37 KB, about 4,150 words; every one ends 'Source: 2026 Instructions for Schedule E ...') | shorten | Cut each to what it is / where to find it / example, under 80 words; drop the Source line from the user's view. |

## Hide when not relevant

| What | Hide when | The app already knows from |
|---|---|---|
| REMIC section | always until opened from 'Less common' (or a REMIC row exists) | saved remicInterests length |
| Qualified joint venture question | filing status is not married filing jointly | Filing status form (already used: ctx.joint) |
| Community share of this property (%) | not married filing separately in a community property state | Filing status form (already used: ctx.communityMfs) |
| Which Form 1098 / share %  | no Form 1098 on file for this person | Statements (already used: ctx.has1098) |
| Real estate professional chain (4 questions) | until the user opens 'Less common' | user action; saved answers reopen it |
| Carryover boxes | no carryover on last year's return and user has not opened them | prior-year form via getPriorYearForm (already loaded) |
| All mineral / depletion fields | royalty kind is not oil, gas or another mineral | propertyType / royaltyKind (already done) |
| Whole form in the sidebar | user did not tick rentals/royalties on 'Select tax scenarios' and no prior-year properties and no 1099-MISC box 1/2 | tax-scenarios-select, prior-year form, Statements |

## Ask once

| Question | Also asked on | Should live on |
|---|---|---|
| Real estate professional / 500-hour safe harbor | Business casualties ('a rental meeting the real estate professional 500-hour safe harbor'), Like-kind exchanges (same option) | Rental & royalty income; the other two should read it |
| Rental safe harbor for the business-income deduction | Qualified business income deduction form | Rental & royalty income (already says 'don't enter them again') |
| Did you sell the whole property | Business property sales, Depreciable assets (disposed date) | One place (the property card) should start the sale and mark the assets disposed |
| Mortgage interest and property tax of a home also rented | Standard or itemized deductions | Rental (already carried to Schedule A when whole-year totals are chosen) |

## Fill in for the user

| Field | From | How shown |
|---|---|---|
| Properties | last year's Rental & royalty income (already done) | Collapsed rows with 'from 2025 - check' |
| Mortgage interest | Form 1098 box 1 picked from the list (already done) | Read-only amount with the lender's name and 'change' |
| Rents / royalties received | Form 1099-MISC box 1 / box 2 on file for this person | Suggested amount with source named |
| Unused losses from 2025 | last year's Form 8582 / 6198 worksheet when prepared here | Read-only with 'change' |
| Depreciation | Depreciable assets rows for this property | Read-only line in the card with a link |
| State | list, defaulting to the home state from Address | Select |

## Input speed

- Typical user: Owner of one long-term rental house with a mortgage, no personal use
- Today: Estimate: ~12 numbers typed, 5 address fields, ~16 Yes/No or list clicks (7 before the property, 9 inside it), about 3.5 windows scrolled, plus a trip to Depreciable assets
- After: Estimate: ~10 numbers, one address block, 4 clicks (gate, type, sold?, Forms 1099), about 1.5 windows; depreciation started from the card
- Biggest saving: Hiding the professional/at-risk/carryover questions by default and showing a running result.

## Quick wins

- Gate the REMIC section behind the Yes answer / a 'Less common' disclosure.
- Move the 7 pre-property questions below the properties.
- Address in one block with a State list.
- Fix the 'as this property is' fallback text.
- Sentence-case sub-headings; darken the grey note.

## Bigger changes

- Collapsible property rows with a summary line and a per-property result.
- Per-property 'Less common' disclosure for passive/at-risk questions with safe defaults.
- Depreciation shown and started inside the property card.
- Carryovers filled from last year's computed return.

## Questions for the owner

- May 'What kind of rental is this?' default to long-term, and 'Did you help manage it?' stay unanswered = No? (An unanswered active-participation answer changes the $25,000 allowance.)
- Should a jointly owned rental live on one tab only, with the spouse tab pointing to it?
- Does the app produce the one-activity election statement, or must the user write it?

## Possible defects

- Depreciation note prints 'described "as this property is"' when the address is blank (us-tax-ui/src/app/forms/form-rental-income.component.ts:392).
- REMIC section can be saved with data while the gate is No - normalizeForSave keeps remics regardless of the gate (us-tax-ui/src/app/forms/form-rental-income.component.ts:743, 759); intended? The screen gives no hint.
- 'Clear' on the first section clears the gate and the hidden follow-ups but the properties stay in memory until Save (not verified live).

## Suggestions for the standard

- Add a rule for an address block (street / apt / city / state list / ZIP on two lines) - three screens in this batch stack it or use one free-text box.
- Add a rule for a per-item 'Less common for this item' disclosure inside repeated cards (S6 only speaks of one at the end of the form).
- Add a rule for the result line of a repeated item and a page total.

## Tax wording to verify

- 'Is real estate your main job?' must keep both statutory tests (more than half of personal services AND more than 750 hours, with material participation) - keep them in the same sentence.
- 'Did you help manage it?' = active participation; 'worked regularly and substantially' = material participation. They are different tests; do not merge.
- Forms 1099 threshold shown as $2,000 (2026) - keep in reference data.
- 'Days rented at a normal market rent' must still mean fair rental days as Schedule E line 2 defines them.

## Not checked

- Royalty / mineral path, Form 1098 picker, carry-forward note and joint-venture question: from code, not seen (capture used two blank rental properties on a single-filer account).
- Help modal texts read only in part (first entries of data/rental-income-help.ts).
- Keyboard order and focus not tested live.
- words_all_open is an estimate (captured text characters / 6).
- yamls/rental-income-taxpayer.yaml checked for section list only.

