# Business casualties and thefts (Form 4684)

- Tab: taxpayer | Section: Incomes | Form id: `business-casualties-taxpayer`
- Component: `us-tax-ui/src/app/forms/form-business-casualties.component.ts:179`
- Spouse copy: `business-casualties-spouse` - Same component; wording switches to the spouse and the title to '(spouse)'. First question sits 8 px lower (longer subtitle). No structural difference (default screenshot only).
- Purpose: Tell us about business, rental or investment property that was damaged, destroyed or stolen (storm, fire, flood, accident, theft) so we can work out the loss - or the gain if insurance paid more than it cost.
- Who needs it: Business owners, farmers, landlords and investors in a year of a disaster or theft - very rare.
- Proposed name: **Damaged or stolen business property** - Storm, fire, flood, accident or theft losses on business, rental or investment property.
- Placement: stay (Incomes is a weak fit - it is mostly a loss); show only when relevant; could become a branch of 'Sale of business or rental property' ('damaged or stolen' as one way an asset left).

## Scores (1 poor - 5 good)

| Area | Score | Why |
|---|---|---|
| layout | 3 | Shared look; but an empty sub-heading, selects at 621 px beside money at 298 px, lone fields leaving two empty columns, full-width frame. |
| language | 3 | Gate and most labels are plain ('Which casualty or theft?', 'Was it totally destroyed or stolen?'); 'Adjusted basis', 'section 1250 / 1245', 'Deductible loss under section 280A(c)(5)', 'Was it used in an actively run business?' with its safe-harbor options are not. |
| sections | 3 | Good card-per-item with logical groups; the item is the property while the event is typed per property (same hurricane typed again for each item). |
| flow | 3 | Event, property, use, cost, insurance, value is a sensible order; 'Describe the property' should come first so the card gets a title. |
| speed | 3 | Can start from a Depreciable asset; otherwise ~14 answers per item with no loss shown; fair for a rare form. |
| relevance | 3 | One clean gate and most follow-ups are conditional; but the form is listed for every household and the disaster questions show by an indirect rule. |
| consistency | 4 | Shared list-driven pattern; deviations: guidance in warning colour, 'Used in' label, empty heading, gate without the year. |

## Today

A plain gate ('Was business, rental or investment property of yours damaged, destroyed or stolen?') with a pointer line to three other screens. After Yes each damaged item is a card titled 'Property 1' with capital sub-headings: The casualty or theft, The property, Business and personal use, Basis and depreciation, Insurance and value, Gain on the reimbursement. About 14 questions show per property; lists use section numbers. An amber warning-coloured sentence appears under 'Business-use percentage' although it is only guidance. The last sub-heading 'GAIN ON THE REIMBURSEMENT' is printed with nothing under it.

| Section | Opens when | Questions | Remark |
|---|---|---|---|
| Business casualties and thefts | always (gate inside) | 1 | pointer note to Standard or itemized deductions, Home office, Depreciable assets; 'Start an entry from an asset on Depreciable assets' picker when assets exist |
| Property N (repeats) | gate Yes | 14 | 6 sub-groups; several fields appear by date or type (earlier-year loss, next-year disaster, home used personally, recurring casualty) |

Counts: sections 3, questions default 1, questions all open 29, help icons 29, notes 4, words all open 413, height default px 856, height expanded px 2908, first question y px 366

## Findings

- **[Medium / defect / effort S]** Sub-heading 'GAIN ON THE REIMBURSEMENT' is printed at the bottom of every property card with no question under it (its two fields show only when the reimbursement exceeds the basis).
  - Evidence: screens/incomes/business-casualties-taxpayer.expanded.png y=1560 (tile .01 y=295); us-tax-ui/src/app/forms/form-business-casualties.component.ts GROUPS last group has no showIf and the template has no group-level condition
  - Recommendation: Do not render a group heading when none of its fields is shown. (S7 S10)
- **[Medium / language / effort S]** Guidance is shown in amber warning colour under 'Business-use percentage': 'Enter the whole property's figures below; the business part is figured here, and the personal part is added to Form 4684 Section A for you.' A real blocker uses the same style: 'This app can't figure a casualty that recurs regularly in a passive activity, so the return can't be finished.'
  - Evidence: screens/incomes/business-casualties-taxpayer.expanded.png y=1245 (tile .00); us-tax-ui/src/app/forms/form-business-casualties.component.ts note() rendered as small.field-warning
  - Recommendation: Neutral note style for guidance; keep amber/red for problems. For the blocker say what the user can do next. (S21 S23)
- **[High / language / effort M]** Lists and labels in tax-code terms: 'Building or other real property (section 1250)', 'Equipment, vehicle or other depreciable property (section 1245)', 'Adjusted basis', 'Depreciation above straight line, including bonus', 'Deductible loss under section 280A(c)(5)', 'Was it used in an actively run business?' with the option 'Yes - a rental meeting the real estate professional 500-hour safe harbor'.
  - Evidence: us-tax-ui/src/app/forms/form-business-casualties.component.ts:52-70, 137-141
  - Recommendation: Plain option names; 'What it cost you, less depreciation' for adjusted basis; take the 'actively run business' answer from the business / rental the item belongs to. (S14 S20 S8)
- **[Medium / sections / effort M]** The event is typed inside each property ('Which casualty or theft?' placeholder 'Hurricane', date, FEMA number); the code treats properties with the same casualty name as one casualty, so the user must retype the same name exactly for each item.
  - Evidence: us-tax-ui/src/app/forms/form-business-casualties.component.ts class comment (:165-170) and GROUPS[0]
  - Recommendation: Two levels: event (what, date, disaster number) then the items damaged in it; or let the second item pick 'same event as Property 1'. (S10 S12 S26)
- **[Low / layout / effort S]** 'What kind of property?' and 'Used in' selects are 621 px wide on their own rows while 'Date acquired' sits alone in the third column; 'Business-use percentage' and 'Cost basis of the whole property' each sit alone in a three-column row.
  - Evidence: screens/incomes/business-casualties-taxpayer.expanded.png y=920-1060, 1170-1400
  - Recommendation: Selects at about 320 px side by side; cost / depreciation / insurance on one row. (S15)
- **[Medium / speed / effort M]** No loss or gain is shown; the user cannot tell whether what they typed produces a deduction.
  - Evidence: screens/incomes/business-casualties-taxpayer.expanded.png
  - Recommendation: Result line per item ('Loss $12,000 after $8,000 insurance') and a page total, or 'figured when you compute'. (S13)
- **[Medium / relevance / effort S]** 'State declared disaster? (declared by your state governor, not a federal one)' and 'FEMA declaration number, if it was a federally declared disaster - optional' appear only once the item is marked partly personal - to a user they pop up for no visible reason after answering 'Was this property also used personally?'.
  - Evidence: screens/incomes/business-casualties-taxpayer.expanded.png y=655-790; us-tax-ui/src/app/forms/form-business-casualties.component.ts disasterDeclarationNumber / stateDeclaredDisaster showIf split()
  - Recommendation: Ask 'Was this a declared disaster? (No / federal / state)' once in the event block, with the number box after 'federal'; show it only where the answer changes the return. (S11 S6)
- **[Medium / flow / effort M]** The pointer note under the gate sends the user to three other screens: 'Personal property (the home, a family car, belongings) goes on Standard or itemized deductions. A casualty to a home office is figured on Home office. Destroyed or stolen property is marked disposed of on Depreciable assets.'
  - Evidence: screens/incomes/business-casualties-taxpayer.expanded.png y=463-490
  - Recommendation: Keep the first sentence; do the third for the user (offer 'mark this asset as disposed of' when the entry was started from an asset). (S21 S26)
- **[Low / validation / effort S]** Date placeholder 'YYYY-MM-DD'; a casualty date in an earlier year silently adds 'Was the loss sustained in 2026 - for example a reimbursement claim was settled or denied in 2026?'. (second part from code, not seen)
  - Evidence: screens/incomes/business-casualties-taxpayer.expanded.png y=710; us-tax-ui/src/app/forms/form-business-casualties.component.ts:103-104
  - Recommendation: MM/DD/YYYY; one line explaining why the extra question appeared. (S15 S21)
- **[Low / language / effort S]** The gate has no year: 'Was business, rental or investment property of yours damaged, destroyed or stolen?' Sibling gates all say 'in 2026'.
  - Evidence: screens/incomes/business-casualties-taxpayer.expanded.png y=405
  - Recommendation: Add 'in 2026' (the earlier-year case is then the explained exception). (S14)
- **[Low / relevance / effort S]** Option 'Used as an employee' leads to 'Property used as an employee can't be deducted after 2017, so it is left out of the return.' (from code, not seen)
  - Evidence: us-tax-ui/src/app/forms/form-business-casualties.component.ts:68, 133
  - Recommendation: Keep (it prevents a wrong entry) but label the option 'Used in a job as an employee (not deductible)'. (S20)

## Proposed form

1. **Start** - shown when: always
   - Was anything you use for a business, farm, rental or investment damaged, destroyed or stolen in 2026?
   - _One line: your own home, car and belongings go on Standard or itemized deductions (link)._
2. **What happened** - shown when: Yes
   - What happened?
   - Date it happened
   - Was it a declared disaster? (No / federal - number / state)
   - (date in an earlier year) Did the loss become final in 2026?
   - (date in 2027) Deduct this 2027 disaster loss a year early?
   - _One event block; 'Add another event' is rare._
3. **What was damaged (item cards)** - shown when: event entered
   - Describe it and where it was (or pick from Depreciable assets)
   - What was it? (building / vehicle or equipment / land / other investment property)
   - What was it used for? (named business, farm, rental / investment)
   - Date you got it
   - Was it also used personally? -> business-use %
   - _Card title = description._
4. **Item - cost and insurance** - shown when: item open
   - What it cost you, plus improvements (whole item if partly personal)
   - Total depreciation claimed
   - Insurance or other money received or expected
   - Not yet paid by end of 2026
   - Was it totally destroyed or stolen? (No -> worth just before / just after)
   - _Result line: loss or gain._
5. **Item - less common** - shown when: only when triggered
   - (gain) Will you replace it and put off the tax? -> cost of the replacement
   - (rental or farm building) Is it a home you also used? -> which rental
   - (business/rental) Does this kind of loss happen regularly?
   - Extra depreciation above straight line (buildings)
   - _No empty headings._

## Label rewrites

| Current | Proposed | Why |
|---|---|---|
| Was business, rental or investment property of yours damaged, destroyed or stolen? | Was anything you use for a business, farm, rental or investment damaged, destroyed or stolen in 2026? | Adds the year; plain 'anything'. |
| Which casualty or theft? | What happened? (for example Hurricane Milton, shop fire, break-in) |  |
| Date of the casualty, or the date the theft was discovered | Date it happened (for a theft, the date you found out) |  |
| Used in | What was it used for? |  |
| Was it used in an actively run business? | (remove - take from the business or rental it belongs to) | Net investment income tax detail the app can derive. |
| Adjusted basis | What it cost you, plus improvements, less depreciation |  |
| Depreciation allowed or allowable, including section 179 and bonus | Total depreciation claimed (or that could have been claimed), all years |  |
| Insurance or other reimbursement | Insurance or other money you got, or expect to get, for it |  |
| Part of it not received in 2026 | How much of that had not been paid to you by the end of 2026 |  |
| Fair market value just before | What it was worth just before |  |
| Fair market value just after | What it was worth just after |  |
| The reimbursement is more than the basis - a gain. Do you choose to postpone it by buying replacement property (section 1033)? | Insurance paid more than the property cost you, so there is a gain. Will you replace the property and put off the tax on that gain? |  |
| Deductible loss under section 280A(c)(5) | Loss you can deduct for a farm building that is also your home (see help) |  |

## Notes and help

| Current | Action | Proposed |
|---|---|---|
| Tell us about business, rental or investment property you had damaged, destroyed or stolen - by a storm, fire, flood, accident or theft. We figure the loss or gain, fill in Form 4684 (Casualties and Thefts) Section B, and report the result on Form 4797 ... | shorten | Tell us about business, rental or investment property that was damaged, destroyed or stolen. We work out the loss or gain. |
| Personal property (the home, a family car, belongings) goes on Standard or itemized deductions. A casualty to a home office is figured on Home office. Destroyed or stolen property is marked disposed of on Depreciable assets. | shorten | Your own home, car or belongings go on Standard or itemized deductions instead. |
| Enter the whole property's figures below; the business part is figured here, and the personal part is added to Form 4684 Section A for you. | keep | Enter amounts for the whole item - we split them between business and personal use. (neutral style, not amber) |
| This app can't figure a casualty that recurs regularly in a passive activity, so the return can't be finished. | shorten | We cannot work this case out here. Say what the user can do next (owner to decide). |

## Hide when not relevant

| What | Hide when | The app already knows from |
|---|---|---|
| Whole form in the sidebar | no business, farm, rental, K-1 or investment activity on the return and not chosen in 'Select tax scenarios' | business-income, farm-income, rental-income forms; Statements |
| 'Gain on the reimbursement' heading | reimbursement does not exceed basis | hasGain() already computed |
| 'Was it used in an actively run business?' | always (derive) | material participation answers on Business income / Rental & royalty income |
| Farm option / farm-home amount | no farm on the return | farm-income form |
| Home-also-used questions | item is not a rental or farm building | propertyType / usedIn (already done) |

## Ask once

| Question | Also asked on | Should live on |
|---|---|---|
| Actively run business / real estate professional 500-hour safe harbor | Rental & royalty income; Like-kind exchanges (same 3-option list) | Rental & royalty income / Business income |
| Asset destroyed or stolen = disposed | Depreciable assets (date disposed) | Offer to mark it disposed from here |
| Declared disaster and its number | Standard or itemized deductions (personal casualty) | One event record when both parts exist (a mixed-use item already feeds Section A) |
| Replacement property / postponing gain | Business property sales (condemnation) | Each keeps its own; same wording |

## Fill in for the user

| Field | From | How shown |
|---|---|---|
| Description, date acquired, cost, depreciation, type, activity | Depreciable assets ('Start an entry from this asset' exists) | Filled with 'from Depreciable assets - change' |
| Rental / personal split for a rental home | Rental & royalty income property days (already used) | 'Split by the days on 12 Elm St' |
| Second item's event | first item's event | 'Same event' default |

## Input speed

- Typical user: Landlord whose rental house was damaged by a storm, insurance paid part
- Today: Estimate: gate + ~7 clicks + 3 text fields + 2 dates + 5 amounts, about 1.5 windows
- After: Estimate: gate + pick the asset + 4 clicks + 1 date + 3 amounts, 1 window
- Biggest saving: Starting from the asset and removing the derived 'actively run business' question.

## Quick wins

- Hide the empty 'Gain on the reimbursement' heading.
- Neutral style for guidance notes.
- Plain option names; reword 'Adjusted basis'.
- Add the year to the gate.
- Selects at content width.

## Bigger changes

- Event block + item cards.
- Result line.
- Derive the net-investment-income answer from the activity.
- Mark the asset disposed from here.

## Questions for the owner

- Is the 'recurring casualty' blocker meant to stop the whole return? The message gives the user no way forward.
- Should personal and business casualties share one entry point ('Something was damaged or stolen') that routes by use?

## Possible defects

- Empty sub-heading 'GAIN ON THE REIMBURSEMENT' on every property (screens/incomes/business-casualties-taxpayer.expanded.png).
- The declared-disaster questions depend on the partly-personal answer (split(p)); check whether a business-only item in a federal disaster area also needs the number (the next-year election path asks it separately).
- Gate has no year in its wording while every sibling gate says 'in 2026'.

## Suggestions for the standard

- A rule: a sub-group heading is not rendered when it has no visible question.
- A rule separating note styles: guidance (neutral) vs warning (amber) vs blocker (red, with a next step).

## Tax wording to verify

- 'Adjusted basis' rewrite must keep plus improvements and less depreciation allowed or allowable.
- Theft losses belong to the year discovered; casualty losses to the year sustained (reimbursement prospects settled) - the date label must keep both senses.
- Whether a state-declared disaster counts for the personal part in 2026 comes from the code note - confirm against the 2026 Form 4684 instructions when published.
- Postponing gain by replacement has time limits - keep in help.

## Not checked

- Earlier-year, next-year-disaster, rental-home, farm-home, recurring and gain paths: from code, not seen.
- Asset picker in the gate card: from code, not seen (no assets on the test account).
- Help texts (data/business-casualties-help.ts) not read.
- Spouse copy: default state only.
- words_all_open is an estimate (captured characters / 6).

