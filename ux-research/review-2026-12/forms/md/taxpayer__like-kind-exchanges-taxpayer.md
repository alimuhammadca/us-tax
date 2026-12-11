# Like-kind exchanges (Form 8824)

- Tab: taxpayer | Section: Incomes | Form id: `like-kind-exchanges-taxpayer`
- Component: `us-tax-ui/src/app/forms/form-like-kind-exchanges.component.ts:226`
- Spouse copy: `like-kind-exchanges-spouse` - Same component; wording switches to 'your spouse' and the title to '(spouse)'. No structural difference (default screenshot only).
- Purpose: Tell us if you swapped one business or investment property (land or a building) for another instead of selling it for cash, so we can work out how much gain is taxed now and how much is put off.
- Who needs it: Real estate investors and landlords who did a '1031 exchange' in 2026, or one with a relative in 2024-2025 - very rare. (A federal official's forced sale under a certificate of divestiture uses the same form - extremely rare.)
- Proposed name: **Property swaps (1031 exchange)** - You traded one business or investment property for another instead of selling it.
- Placement: stay, shown only when relevant; group with Business property sales and Business casualties under one 'Sold, swapped or lost business property' entry.

## Scores (1 poor - 5 good)

| Area | Score | Why |
|---|---|---|
| layout | 3 | Shared look and a workable 3-column grid; the orphan star, a blank-labelled second description box, selects squeezed beside 621 px text boxes, no result. |
| language | 2 | Explains the idea in the subtitle, but the gate, group names and many labels are code references: 'section 1031', 'section 1245 parts', 'Section 1252, 1254 or 1255 recapture if sold', 'Section 1043 sale (Part IV)', 'exchange accommodation titleholder (parking)'. |
| sections | 3 | Groups follow the form's logic (given up / received / cash and debt / related party), which is right; ten equal-weight groups with rare ones in the middle. |
| flow | 2 | The special-case tick list sits in the first group and one of its options swaps the whole card; identification date before the receipt date; related party last although it decides whether prior-year exchanges matter. |
| speed | 2 | About 30 answers for a plain swap, most of them '- optional' boxes the user must read to skip; nothing computed back. |
| relevance | 3 | Gate is specific and several follow-ups are conditional; but section-1245/1250/125x boxes, intangibles, other property given up and the federal-official option are in everyone's path. |
| consistency | 4 | Shared list-driven pattern; deviations: browser tick boxes, footnote outside sections, a section-level title that repeats the page title. |

## Today

The gate is a 33-word question that names 'a section 1031 exchange' and two earlier years; its required star wraps alone onto a second line. Under it a note points to three other screens and to 'Form 8824 line 25'. After Yes each exchange is a card with up to 10 capital-letter sub-groups (The properties, Dates, Property given up, Property received, Cash, other property and debt, Other property given up, Related party ...) and roughly 30-45 questions, plus a tick list 'Does any of these apply?' whose third option turns the whole card into a different form ('Section 1043 sale (Part IV)'). The page ends with a footnote citing 'Rev. Proc. 2010-14'. No gain, deferred gain or new basis is shown.

| Section | Opens when | Questions | Remark |
|---|---|---|---|
| Like-kind exchanges | always (gate inside) | 1 | note with 3 links; lists last year's related-party exchanges and disposed buildings with action links, whatever the gate answer |
| Exchange N (repeats) | gate Yes | 13 | 13 visible in the capture (section 1043 path); a normal exchange shows about 30, up to ~45 with a related party; 'Exchange groups - optional' sub-cards |

Counts: sections 3, questions default 1, questions all open 27, help icons 27, notes 3, words all open 495, height default px 856, height expanded px 2438, first question y px 363

## Findings

- **[High / language / effort S]** Gate: 'Did you trade business or investment real property for other real property (a section 1031 exchange) in 2026, or with a related party in 2024 or 2025? *' - 33 words, two questions in one, and the '*' wraps alone to its own line.
  - Evidence: screens/incomes/like-kind-exchanges-taxpayer.expanded.png y=384-400; visual finding VI (star wraps)
  - Recommendation: Split: 'Did you swap one business or investment property for another in 2026 (a "1031 exchange")?' The earlier-years case is asked only when last year's return shows a related-party exchange (the app already lists them). (S5 S14 S20)
- **[High / flow / effort M]** 'Does any of these apply? Check all that apply; leave blank if none.' sits under the first three fields; its third option 'It is a section 1043 sale under a certificate of divestiture (federal officers, employees and judges) - Part IV' relabels the card ('Property sold (divested)', 'Replacement property bought') and hides every like-kind group.
  - Evidence: screens/incomes/like-kind-exchanges-taxpayer.expanded.png y=812-1240 (capture ticked all four); us-tax-ui/src/app/forms/form-like-kind-exchanges.component.ts:70-75, 86-88
  - Recommendation: Move the federal-official case out of this list into a separate closed 'Less common' entry ('I am a federal official who had to sell property - conflict-of-interest sale'). Keep the other three as follow-ups in the groups they affect. (S6 S11)
- **[High / language / effort S]** Labels with section numbers: 'Depreciation on section 1245 parts - optional', 'Value of those section 1245 parts', 'Section 1252, 1254 or 1255 recapture if sold - optional', 'Value of the same kind of section 1252, 1254 or 1255 property', 'Home-sale exclusion (section 121) claimed'. (from code, not seen)
  - Evidence: us-tax-ui/src/app/forms/form-like-kind-exchanges.component.ts:111-124
  - Recommendation: Plain names ('Depreciation on equipment or fixtures that went with the building'); put the farm / mineral recapture boxes behind 'Less common'. (S14 S20 S6)
- **[High / speed / effort M]** No result is shown: gain realized, gain taxed now, gain put off and the basis of the new property - the four numbers the user did the exchange for - never appear; the note only says the new property 'is depreciated ... starting from its basis on Form 8824 line 25'.
  - Evidence: screens/incomes/like-kind-exchanges-taxpayer.expanded.png; us-tax-ui/src/app/forms/form-like-kind-exchanges.component.ts template notes
  - Recommendation: Result block per exchange: 'Gain $120,000 - taxed now $15,000 - put off $105,000 - your cost for the new property $310,000' (or 'shown after you compute'). (S13)
- **[Low / layout / effort S]** 'Replacement property bought' / 'Property received' text box has no placeholder and sits beside a 298 px select 'How was the property sold held?' on the same row, while 'Property sold (divested)' has its own row with an empty right column.
  - Evidence: screens/incomes/like-kind-exchanges-taxpayer.expanded.png y=655-790
  - Recommendation: Two description boxes on one row (given up / received) with examples in both; the use question on the next row. (S15)
- **[Medium / flow / effort M]** In 'Dates' the order is acquired, transferred, 'Date the replacement was identified in writing (blank if received within 45 days)', received - and a fifth field 'How was the exchange done?' (5 options incl. 'Reverse, through an exchange accommodation titleholder (parking)') appears only when the two dates differ. (from code, not seen)
  - Evidence: us-tax-ui/src/app/forms/form-like-kind-exchanges.component.ts:101-108
  - Recommendation: Ask 'How was it done?' first in plain words (same-day swap / through an exchange company / other) and show the identification date only for a delayed exchange; warn at once when 45 / 180 days are exceeded. (S11 S23)
- **[Medium / relevance / effort M]** 'Was the property given up used in an actively run business?' with options 'Yes - a rental meeting the real estate professional 500-hour safe harbor' repeats facts held on Rental & royalty income / Business income.
  - Evidence: us-tax-ui/src/app/forms/form-like-kind-exchanges.component.ts:43-47, 81-82
  - Recommendation: Derive from the property's activity; ask only when the property is not on the return. (S8)
- **[Low / validation / effort M]** Choosing 'Held mainly to sell (a flip ...)' or 'Only a personal home' blocks the exchange and hides the other questions with a note. (from code, not seen)
  - Evidence: us-tax-ui/src/app/forms/form-like-kind-exchanges.component.ts:66-67, isNotExchange
  - Recommendation: Good guard; word the note as what to do next ('This is taxed as a sale - enter it on Capital gain/loss') with a button that carries the data over. (S23 S26)
- **[Medium / language / effort S]** Footnote: 'Not figured here: a qualified intermediary's default (Rev. Proc. 2010-14). A gain invested in a Qualified Opportunity Fund is postponed on Capital gain/loss (see the help for Cash received).' - while the 'How was the exchange done?' list offers 'The intermediary defaulted or went bankrupt holding the money'.
  - Evidence: us-tax-ui/src/app/forms/form-like-kind-exchanges.component.ts template end; METHODS :69
  - Recommendation: Remove the footnote; if the default option cannot be figured, say so on that option when chosen. (S21 S20)
- **[Low / flow / effort S]** Gate note: 'A sale for cash goes on Business property sales or Capital gain/loss. The property received is depreciated on Depreciable assets, starting from its basis on Form 8824 line 25.' Three links before the user has answered.
  - Evidence: screens/incomes/like-kind-exchanges-taxpayer.expanded.png y=460-480
  - Recommendation: First sentence stays as help for No; the second becomes the end-of-card action that already exists ('Add the property received to Depreciable assets'). (S21)
- **[Low / accessibility / effort S]** Four browser tick boxes for the special cases and two for 'outside the United States', unlike the PrimeNG radios beside them; the related party's SSN/EIN has a show/hide eye (good).
  - Evidence: screens/incomes/like-kind-exchanges-taxpayer.expanded.png y=838-942
  - Recommendation: Shared checkbox control. (S16)
- **[Low / prefill / effort M]** Good: disposed buildings on Depreciable assets can start an exchange, last year's related-party exchanges are offered ('Add this exchange'), and the property received can be added to Depreciable assets from the card. (from code, not seen)
  - Evidence: us-tax-ui/src/app/forms/form-like-kind-exchanges.component.ts carryable / disposedAssets / canAddAsset
  - Recommendation: Keep; also fill the given-up property's dates, basis and depreciation from the asset and show the source. (S9 S26)

## Proposed form

1. **Start** - shown when: always
   - Did you swap one business or investment property for another in 2026, instead of selling for cash?
   - _When last year's return has a related-party exchange: 'Your 2025 return shows an exchange with a relative - it must be reported again. Add it'. That replaces the second half of today's gate._
2. **The two properties** - shown when: Yes (per exchange card)
   - The property you gave up (pick from Depreciable assets / rentals, or describe)
   - The property you got in return
   - What did you use the property you gave up for? (business or rental / investment / to resell / only my home)
   - Are both land or buildings held for business or investment?
   - Is either property outside the United States? (none / gave up / received / both)
   - _'To resell' or 'only my home' stops here with a route to the sale screens._
3. **How and when** - shown when: exchange continues
   - How was it done? (same-day swap / through an exchange company / other)
   - Date you got the old property
   - Date you handed it over
   - (delayed) Date you named the new property in writing
   - Date you received the new property
   - _Immediate check of the 45- and 180-day limits._
4. **The property you gave up** - shown when: exchange continues
   - What it cost you, plus improvements, less depreciation
   - Total depreciation claimed
   - _Prefilled from the asset when picked._
5. **What you received and paid** - shown when: exchange continues
   - What the new property was worth
   - Will you depreciate it (rental or business building)?
   - Cash you received
   - Cash you paid
   - Debt the other side took over
   - Debt you took over
   - Exchange costs (fees)
   - Did you also receive anything that is not land or buildings? -> value, what it was
   - Did you also give anything else? -> value, its cost, what it was, kind, date
   - _Result block: gain, taxed now, put off, cost of the new property; 'Add the new property to Depreciable assets'._
6. **The other side** - shown when: exchange continues
   - Was the other side a relative or a company, trust or estate you control?
   - (Yes) name, relationship, SSN or EIN, address
   - (Yes) follow-ups on later sales, exceptions, explanation, risk of loss
7. **Less common for this exchange (closed)** - shown when: user opens
   - The old property was my main home for 2 of the last 5 years -> exclusion, % still home
   - I received a note to be paid later -> face amount, principal paid in 2026
   - More than one property changed hands -> exchange groups
   - Equipment or fixtures went with the building -> depreciation, value, basis
   - Farm or mineral recapture amounts
   - Intangible property rights received
   - Extra depreciation above straight line
8. **Federal official's required sale (closed, end of page)** - shown when: user opens
   - Certificate number, sales price less costs, basis, is the replacement permitted property, cost of replacement within 60 days, ordinary income recapture
   - _Separate card type; never mixed with a swap._

## Label rewrites

| Current | Proposed | Why |
|---|---|---|
| Did you trade business or investment real property for other real property (a section 1031 exchange) in 2026, or with a related party in 2024 or 2025? | Did you swap one business or investment property (land or a building) for another in 2026, instead of selling for cash? This is often called a 1031 exchange. | One question; plain. |
| Property given up | The property you gave up (address or description) |  |
| Property received | The property you got in return (address or description) |  |
| How was the property given up used? | What did you use the property you gave up for? |  |
| Are both properties real property held for business or investment (not mainly for sale)? | Are both properties land or buildings that you hold for business or investment, not to resell? |  |
| Date transferred to the other party | Date you handed over your property |  |
| Date the replacement was identified in writing (blank if received within 45 days) | Date you named the new property in writing (leave blank if you received it within 45 days) |  |
| Adjusted basis | What the property you gave up cost you, plus improvements, less depreciation |  |
| Depreciation on section 1245 parts - optional | Depreciation on equipment or fixtures included with the building - optional |  |
| Fair market value | What the property you received was worth |  |
| Debt on the property given up that the other party took over | Mortgage or other debt on your old property that the other side took over |  |
| Debt on the property received that was taken over | Mortgage or other debt on the new property that you took over |  |
| Was the exchange made with a related party, directly or indirectly (for example through an intermediary)? | Was the other side a relative or a company, trust or estate you control (even through an exchange company)? |  |
| It is a section 1043 sale under a certificate of divestiture (federal officers, employees and judges) - Part IV | I am a federal official who was required to sell property to avoid a conflict of interest | Moves to Less common. |

## Notes and help

| Current | Action | Proposed |
|---|---|---|
| Tell us about each trade of business or investment real property for other real property you made. We figure how much gain is taxed now, how much is put off, and the basis of the property received, and fill in Form 8824 (Like-Kind Exchanges). | shorten | Tell us about each swap of one business or investment property for another. We work out how much gain is taxed now and how much is put off. |
| A sale for cash goes on Business property sales or Capital gain/loss. The property received is depreciated on Depreciable assets, starting from its basis on Form 8824 line 25. | shorten | If you sold for cash, use Business property sales or Capital gain/loss instead. |
| Form 8824 is filed again for the 2 years after a related-party exchange. | keep | An exchange with a relative must be reported again for the next two years. |
| Not figured here: a qualified intermediary's default (Rev. Proc. 2010-14). A gain invested in a Qualified Opportunity Fund is postponed on Capital gain/loss (see the help for Cash received). | cut |  |

## Hide when not relevant

| What | Hide when | The app already knows from |
|---|---|---|
| Whole form in the sidebar | no rental, business, farm or investment real property on the return, no related-party exchange on last year's return, and not chosen in 'Select tax scenarios' | rental-income, depreciation-asset, business forms; prior-year form (carryable already loaded) |
| '... or with a related party in 2024 or 2025' half of the gate | no related-party exchange on last year's return (or no prior-year data: then one line in Less common) | prior-year like-kind form |
| 'Used in an actively run business?' list | the given-up property is linked to an activity on the return | Rental & royalty income / Business income participation answers |
| Section 1245 / 125x / intangible boxes | until 'Less common' is opened | user |
| Section 1043 fields | until that card type is chosen | user |
| Identification date | same-day swap | dates / method |

## Ask once

| Question | Also asked on | Should live on |
|---|---|---|
| Actively run business / 500-hour safe harbor | Rental & royalty income; Business casualties (same list) | Rental & royalty income / Business income |
| Home-sale exclusion on the property given up | Capital gain/loss (home sale); Business property sales | Capital gain/loss |
| Note received / installment method | Installment sales (Form 6252) | Installment sales; link with the amounts carried over |
| Given-up property disposed | Depreciable assets (date disposed), Rental & royalty income (sold the whole property) | Start the exchange from there (exists for assets) |
| Related party identity | last year's like-kind exchange | Carried forward (exists) |

## Fill in for the user

| Field | From | How shown |
|---|---|---|
| Given-up property description, date acquired, basis, depreciation | Depreciable assets ('Start an exchange from this asset' exists) | 'from Depreciable assets - change' |
| Related-party exchange of 2024/2025 | last year's form (exists) | 'Add this exchange' with a reason line |
| New property as a depreciable asset | this card after compute (exists as a button) | Button at the end with the computed cost |
| Sale date / price evidence | Form 1099-S on file for the given-up property | Suggested, source named |

## Input speed

- Typical user: Landlord who swapped one rental building for another through an exchange company, some cash paid, mortgages on both
- Today: Estimate: gate + ~12 clicks + 4 dates + 2 descriptions + ~9 amounts, reading ~30 labels (half marked optional), about 2.5 windows
- After: Estimate: gate + pick the old property + ~7 clicks + 3 dates + 6 amounts, about 1.5 windows, with the result shown
- Biggest saving: Hiding the optional recapture / special-case boxes and starting from the asset.

## Quick wins

- Shorten the gate and fix the orphan star.
- Move the federal-official (section 1043) case out of the special-case list.
- Remove the Rev. Proc. footnote.
- Plain labels for debt, value and 'section 1245 parts'.
- Example text in the 'Property received' box.

## Bigger changes

- Result block with the four numbers.
- 'How was it done?' first, with live 45/180-day checks.
- Per-exchange 'Less common' disclosure.
- Derive the active-business answer from the activity.

## Questions for the owner

- Should the federal divestiture sale (Form 8824 Part IV) be a separate entry, given it shares only the form number with a swap?
- When a use rules out an exchange, may the data be carried to the sale screen automatically?

## Possible defects

- The '*' of the gate wraps alone to a second line (screens/incomes/like-kind-exchanges-taxpayer.expanded.png y=400).
- A footnote says an intermediary's default is 'not figured here' while the method list offers that case as an option - one of them misleads.
- The lists of last year's exchanges and disposed assets show whatever the gate answer (from code, not seen).

## Suggestions for the standard

- A rule that the required mark never wraps apart from its label (non-breaking).
- A rule for showing computed results of a transaction (gain, deferred amount, new basis) on the input form.

## Tax wording to verify

- 'Swap' must still cover delayed and reverse exchanges done through an intermediary - most real exchanges are not direct swaps; say so in the hint.
- Only real property qualifies after 2017; 'land or a building' should not exclude other real property interests (long leases, easements) - keep 'real property' in help.
- 'Relative or a company, trust or estate you control' must match the related-party definition in the Form 8824 instructions (sections 267(b) and 707(b)(1)).
- 45-day identification and 180-day receipt limits (or the return due date, if earlier) must be stated exactly.

## Not checked

- The normal like-kind groups (Property given up, Property received, Cash/debt, Other property, Related party, Dates method): from code, not seen - the capture ticked the section 1043 option, which hides them.
- Help texts (data/like-kind-exchanges-help.ts) not read.
- Carry-forward and asset lists: from code, not seen.
- Spouse copy: default state only.
- words_all_open is an estimate (captured characters / 6) and reflects the section 1043 path.

