# Business property sales (Form 4797)

- Tab: taxpayer | Section: Incomes | Form id: `business-property-sales-taxpayer`
- Component: `us-tax-ui/src/app/forms/form-business-property-sales.component.ts:157`
- Spouse copy: `business-property-sales-spouse` - Same component; wording switches to 'your spouse' and the title to '(spouse)'. No other difference seen (default screenshot only).
- Purpose: Tell us about a building, land, vehicle, equipment or farm animals that you used in a business, farm or rental and sold or got rid of in 2026.
- Who needs it: Landlords, farmers and the self-employed in a year they sell or scrap an asset - rare for the general public; irrelevant to anyone with no business, farm or rental on the return.
- Proposed name: **Sale of business or rental property** - Buildings, land, vehicles or equipment from a business, farm or rental that you sold or scrapped in 2026.
- Placement: stay in Incomes but show only to households with a business, farm or rental; consider merging Installment sales in as a follow-up ('Is the buyer paying over more than one year?').

## Scores (1 poor - 5 good)

| Area | Score | Why |
|---|---|---|
| layout | 3 | Shared look, sensible 3-column amounts; but full-width frame, a lone 621 px money box in the last card, a wide gap around the 'Not figured here' footnote, tick box styled differently from everything else. |
| language | 2 | The gate is plain; the property list and several labels are section numbers ('section 1250', 'section 1245', 'Section 1231 losses', 'partial disposition of a MACRS asset', 'Depreciation allowed or allowable'). |
| sections | 3 | Card per sale with sensible groups; rare groups (Condemnation, Qualified opportunity fund) have the same weight as Amounts; capital-letter sub-headings. |
| flow | 3 | Property, dates, amounts is the natural order; the related-buyer and partial-disposition questions interrupt 'The property'. |
| speed | 3 | Can start a sale from a disposed asset or a Form 1099-S (good), but no result is shown and the same sale is touched on up to three screens. |
| relevance | 2 | Offered to every household; condemnation and opportunity-fund questions on every sale; the 1231 lookback asked of everyone. |
| consistency | 4 | Shared list-driven pattern; small deviations (browser tick box, 'Used in' as a label, footnote paragraph outside any section). |

## Today

One clear gate ('Did you sell, trade or otherwise dispose of business, farm or rental property in 2026?') with a pointer line to Capital gain/loss and Installment sales. After Yes each sale is a card with capital sub-headings: The property, Dates, Amounts, (Special rules), Condemnation, Qualified opportunity fund - 15 visible questions, an info icon on each. The 'What kind of property?' list has 12 options written with tax-code section numbers. A final card 'Section 1231 losses from earlier years' asks one money box. Two sales give 3,012 px. There is no gain or loss shown anywhere.

| Section | Opens when | Questions | Remark |
|---|---|---|---|
| Business property sales | always (gate inside) | 1 | also lists the person's Forms 1099-S and assets marked disposed on Depreciable assets, with 'Use this Form 1099-S' / 'Add the sale of this asset' - shown whatever the gate answer |
| Sale N (repeats) | gate Yes | 15 | 6 sub-groups; Condemnation (3 questions) and Qualified opportunity fund (1-4) shown on every sale |
| Section 1231 losses from earlier years | gate Yes | 1 | label: 'Net section 1231 losses of 2021-2025 on returns not prepared here, not yet recaptured' |

Counts: sections 4, questions default 1, questions all open 32, help icons 32, notes 3, words all open 405, height default px 856, height expanded px 3012, first question y px 346

## Findings

- **[High / language / effort S]** 'What kind of property?' offers 12 options such as 'Building or other real property (section 1250)', 'Equipment, vehicle or other depreciable property (section 1245)', 'Farm or horticultural structure used for one purpose (livestock barn, greenhouse) or a petroleum storage facility (section 1245)', 'Property bought or improved with excluded cost-sharing payments (section 1255)', 'A growing crop sold with the farmland, to the same buyer at the same time (section 1231(b)(4))'.
  - Evidence: us-tax-ui/src/app/forms/form-business-property-sales.component.ts:52-65
  - Recommendation: Plain names first ('Building', 'Vehicle or equipment', 'Land', 'Farm animals', 'Timber', ...), section numbers dropped or in help; show the 5 common ones and 'Other kinds' for the rest; farm options only when a farm is on the return. (S14 S20 S7)
- **[Medium / relevance / effort S]** Every sale card shows 'CONDEMNATION - Was it condemned - taken by a government or other authority for public use (or sold under threat of that)?' and 'QUALIFIED OPPORTUNITY FUND - Amount invested in a qualified opportunity fund to defer the gain - optional'.
  - Evidence: screens/incomes/business-property-sales-taxpayer.expanded.png y=1180-1400 (tile .00)
  - Recommendation: Put both in a closed 'Less common for this sale' disclosure. (S6)
- **[Medium / relevance / effort S]** 'Section 1231 losses from earlier years - Net section 1231 losses of 2021-2025 on returns not prepared here, not yet recaptured' is asked of every seller in a 621 px money box.
  - Evidence: screens/incomes/business-property-sales-taxpayer.expanded.png y=2742-2890 (tile .02)
  - Recommendation: Move under 'Less common', fill from prior-year returns done here, and reword (see rewrites). (S6 S9 S15 S20)
- **[High / speed / effort M]** No result: after typing price, expenses, cost and depreciation the card never shows the gain or loss, nor how much is taxed as ordinary income.
  - Evidence: screens/incomes/business-property-sales-taxpayer.expanded.png y=980-1170
  - Recommendation: Result line per sale: 'Gain $42,000 (of which $18,000 is depreciation taken back)'; say 'figured when you compute' if it cannot be shown live. (S13)
- **[High / prefill / effort M]** 'Add the sale of this asset' starts a sale from a disposed asset and shows a 'filled from' note, but the amounts stay ordinary editable boxes with no source shown ('Depreciation allowed or allowable (incl. section 179 and bonus)', 'Cost or other basis'); the app holds the asset's cost, date placed in service and depreciation. (from code, not seen; how much is filled was not verified)
  - Evidence: us-tax-ui/src/app/forms/form-business-property-sales.component.ts disposedAssets / saleFromAsset; filledFrom note
  - Recommendation: Fill cost, date acquired and depreciation from the asset and show them as 'from Depreciable assets - change'. (S9 S26)
- **[Medium / flow / effort S]** Inside 'The property' the 55-word question 'Was it sold to a related company, trust or estate that will depreciate it - a corporation or partnership you (with your family) own more than 50% of, a trust you or your spouse benefit from, or an estate where you are the executor?' appears as soon as a depreciable type is picked, before dates and amounts. (from code, not seen)
  - Evidence: us-tax-ui/src/app/forms/form-business-property-sales.component.ts:77-78
  - Recommendation: Move to 'Less common for this sale' as 'Was the buyer a company, trust or estate you control?'. (S11 S6 S20)
- **[Medium / language / effort S]** 'This is a partial disposition of a MACRS asset (for example a replaced roof)' - a browser tick box, the only one on the screen.
  - Evidence: screens/incomes/business-property-sales-taxpayer.expanded.png y=781
  - Recommendation: 'I replaced part of a building or asset (for example the roof) and am writing off the old part' under Less common; use the standard control. (S14 S16 S20)
- **[Medium / language / effort M]** 'Used in' (a label, not a question) with options 'A business (Schedule C)', 'A farm (Schedule F)', 'A rental (Schedule E)', 'Another trade or business', 'Held for investment or a not-for-profit activity - not a business'; then a second list 'Which rental, farm or business'.
  - Evidence: us-tax-ui/src/app/forms/form-business-property-sales.component.ts:66-70, 79
  - Recommendation: 'What did you use it for?' -> pick the actual business / farm / rental by name from the return in one step ('Rental - 12 Elm St'), with 'Something else' last. (S14 S8)
- **[Medium / flow / effort S]** The lists 'Your Forms 1099-S' and 'Disposed of on Depreciable assets' with their action links sit in the gate card and show before / regardless of the answer. (from code, not seen)
  - Evidence: us-tax-ui/src/app/forms/form-business-property-sales.component.ts template (own1099S / disposedAssets blocks outside the gate *ngIf)
  - Recommendation: Use them to pre-answer the gate: 'You marked 1 asset as disposed of in 2026 - add its sale?' (S5)
- **[Low / layout / effort S]** Footnote 'Not figured here: a securities or commodities trader's mark-to-market sales (section 475(f)).' floats between 'Add a sale' and the last card.
  - Evidence: screens/incomes/business-property-sales-taxpayer.expanded.png y=2700 (tile .02 y=160)
  - Recommendation: Move to the gate's help. (S21 S19)
- **[Low / validation / effort S]** 'Was it inherited? Yes' hides 'Date acquired' (correct), but nothing explains it; dates show a 'YYYY-MM-DD' placeholder.
  - Evidence: screens/incomes/business-property-sales-taxpayer.expanded.png y=840-960
  - Recommendation: One-line confirmation 'Inherited property counts as held more than one year'; MM/DD/YYYY. (S15 S21)
- **[Low / other / effort S]** Sidebar label carries the form number 'Business property sales (Form 4797)'; the section title repeats the page title; generic card title 'Sale 1' until a description is typed.
  - Evidence: shell.component.ts:1023; screens/incomes/business-property-sales-taxpayer.expanded.png
  - Recommendation: Sidebar 'Sale of business or rental property'; card title from the description. (S1 S12)

## Proposed form

1. **Start** - shown when: always
   - Did you sell, trade, scrap or give up anything you used in a business, farm or rental in 2026?
   - _Pre-answered when Depreciable assets has an asset with a 2026 disposal date, a rental is marked sold, or a business-type Form 1099-S is on file: 'You marked the Ford F-150 as disposed of on 06/30/2026 - add its sale'._
2. **Your sales (list)** - shown when: Yes
   - Row per sale: description, date sold, price, result - Edit / Remove
   - Add a sale (from a disposed asset / from a Form 1099-S / start blank)
3. **Sale - what and when** - shown when: a sale is open
   - Describe it
   - What was it? (short list)
   - What did you use it for? (the named business / farm / rental)
   - Was it inherited?
   - Date you got it (hidden if inherited)
   - Date sold or given up
4. **Sale - the money** - shown when: a sale is open
   - Sale price
   - Costs of selling
   - What it cost you, plus improvements
   - Total depreciation claimed (shown from Depreciable assets when linked)
   - _Result line: gain or loss._
5. **Sale - less common (closed)** - shown when: user opens; type-specific items appear open when the type needs them
   - Buyer is a company, trust or estate you control
   - Only part of the asset was replaced
   - Taken by the government (condemned) -> replace and postpone? -> cost of replacement
   - Gain invested in a qualified opportunity fund -> amount, fund EIN, date, value
   - It was also my main home -> home-sale exclusion
   - Extra depreciation above straight line; alternative-minimum-tax depreciation
   - Farm / mineral / timber amounts (only for those types)
6. **Earlier years (closed)** - shown when: Less common at the end
   - Net losses on business property sales in 2021-2025 not yet offset
   - _Prefilled from earlier returns done here._

## Label rewrites

| Current | Proposed | Why |
|---|---|---|
| Did you sell, trade or otherwise dispose of business, farm or rental property in 2026? | Did you sell, trade, scrap or give up anything you used in a business, farm or rental in 2026 - a building, land, vehicle, equipment or animals? | Examples make 'property' concrete. |
| Building or other real property (section 1250) | A building | No section numbers. |
| Equipment, vehicle or other depreciable property (section 1245) | A vehicle, machine, furniture or other equipment |  |
| Used in | What did you use it for? | A question, not a fragment. |
| Gross sales price | Sale price (before any costs) |  |
| Commissions and other expenses of sale | Costs of selling (commission, legal fees) |  |
| Cost or other basis, including improvements | What it cost you, plus improvements |  |
| Depreciation allowed or allowable (incl. section 179 and bonus) | Total depreciation you claimed (or could have claimed) on it, all years |  |
| Depreciation above straight line - optional | Extra depreciation above the straight-line amount (older buildings only) - optional |  |
| AMT depreciation, if different - optional | Depreciation as figured for the alternative minimum tax, if different - optional | Spell out AMT. |
| Do you choose to postpone the gain by buying replacement property similar or related in use? | Will you replace it with similar property and put off the tax on the gain? |  |
| Net section 1231 losses of 2021-2025 on returns not prepared here, not yet recaptured | Net losses on business property sales you deducted in 2021-2025 (on returns not done in this app) that later gains have not yet offset | Explains the idea. |
| Section 1231 losses from earlier years | Earlier losses on business property sales |  |

## Notes and help

| Current | Action | Proposed |
|---|---|---|
| Tell us about each business, farm or rental property you sold, traded, scrapped or otherwise got rid of in 2026. We figure the depreciation recapture and the gain or loss on Form 4797 (Sales of Business Property). | shorten | Tell us about each thing you used in a business, farm or rental and sold, traded or scrapped in 2026. We work out the gain or loss. |
| Stocks and a personal home go on Capital gain/loss; a sale at a gain paid over more than one year also on Installment sales. | keep | Shares and your own home go on Capital gain/loss. If the buyer pays you over more than one year, also fill in Installment sales. |
| A Form 1099-S for a home, land or investment goes on Capital gain/loss instead. | keep |  |
| Not figured here: a securities or commodities trader's mark-to-market sales (section 475(f)). | move to help |  |

## Hide when not relevant

| What | Hide when | The app already knows from |
|---|---|---|
| Whole form in the sidebar | no Schedule C business, farm, rental, depreciable asset, or business-type Form 1099-S on the return, and not chosen in 'Select tax scenarios' | business-income, farm-income, rental-income, depreciation-asset forms; Statements |
| Farm-only property kinds (cattle, livestock, farmland, cost-sharing, growing crop) | no farm on the return | farm-income / farm-rental forms |
| Mineral / timber kinds | no royalty property or farm | rental-income royaltyKind |
| Condemnation, opportunity fund, related-buyer, partial disposition | until 'Less common for this sale' is opened | user |
| Earlier-losses box | until opened; hidden entirely if all 2021-2025 returns were done here | prior-year returns in the app |

## Ask once

| Question | Also asked on | Should live on |
|---|---|---|
| Did you sell the whole property / asset disposed | Rental & royalty income ('Did you sell or dispose of the whole property in 2026?' + related buyer), Depreciable assets (date disposed) | Start here from those answers; never ask the date and buyer twice |
| Installment sale | Installment sales (Form 6252) - same property described again | This form, with 'paid over more than one year?' opening the installment details in place |
| Home-sale exclusion | Capital gain/loss (home sale), Like-kind exchanges | Capital gain/loss owns the home; this form reads the excluded amount |
| Qualified opportunity fund investment | Capital gain/loss (QOF rows) | Capital gain/loss; link here |

## Fill in for the user

| Field | From | How shown |
|---|---|---|
| Description, date acquired, cost, depreciation | Depreciable assets row marked disposed (started via 'Add the sale of this asset') | Read-only values with 'from Depreciable assets - change' |
| Date sold, sale price | Form 1099-S ('Use this Form 1099-S' exists) | Filled with the source named |
| What it was used for | the business / farm / rental the asset belongs to | Preselected |
| Earlier 1231 losses | prior-year Forms 4797 prepared here | Read-only |

## Input speed

- Typical user: Landlord who sold the one rental house (already on Rental and Depreciable assets)
- Today: Estimate: gate + ~7 clicks (type, used in, which rental, inherited, condemned, 2 dates) + 5 amounts typed, 2 windows; the same sale also touched on Rental and Depreciable assets
- After: Estimate: confirm the pre-started sale, type price and selling costs (2 amounts), 1 window
- Biggest saving: Carrying cost, dates and depreciation over from Depreciable assets.

## Quick wins

- Plain names in the 'What kind of property?' list.
- 'Less common for this sale' disclosure for condemnation, opportunity fund, related buyer, partial disposition.
- Reword the 1231 box and narrow it to money width.
- Move the 'Not figured here' footnote to help.
- Pre-answer the gate from disposed assets.

## Bigger changes

- Result line per sale.
- Full prefill from Depreciable assets and Form 1099-S, shown with its source.
- Hide farm/mineral kinds without a farm or royalty.
- Fold Installment sales into the sale card.

## Questions for the owner

- May section numbers be removed from the property-kind list (they would stay in help)?
- Should this form disappear from the sidebar when the return has no business, farm or rental?

## Possible defects

- Lists of Forms 1099-S and disposed assets are shown even when the gate is No (template blocks sit outside the gate condition) - from code, not seen.
- Tick box 'partial disposition' is a raw browser checkbox, visually unlike the rest (screens/incomes/business-property-sales-taxpayer.expanded.png y=781).

## Suggestions for the standard

- A rule for long option lists: at most 5-6 common options plus 'Other kinds', never statute numbers in option text.
- A rule that a section-level footnote ('Not figured here ...') belongs in help.

## Tax wording to verify

- 'Total depreciation you claimed (or could have claimed)' must keep 'allowed or allowable'.
- Removing section numbers must not merge categories that are taxed differently (single-purpose farm structures are section 1245 although they are buildings).
- 'Inherited counts as held more than one year' is the general rule; livestock has its own holding periods (the code keeps the date for livestock).
- The earlier-losses rewrite must still mean nonrecaptured net section 1231 losses of the 5 preceding years.

## Not checked

- Special rules group, related-buyer question, 1099-S and disposed-asset lists, the 'filled from' note: from code, not seen.
- What saleFromAsset / saleFrom1099S actually prefill (utils/business-property-sales-screen.ts not read).
- Help texts (data/business-property-sales-help.ts) not read.
- Spouse copy: default state only.
- words_all_open is an estimate (captured characters / 6).

