# Depreciable assets (Form 4562)

- Tab: taxpayer | Section: Incomes | Form id: `depreciation-asset-taxpayer`
- Component: `C:/us-tax/us-tax-ui/src/app/forms/form-depreciation-asset.component.ts:168`
- Spouse copy: `depreciation-asset-spouse` - Same component with 'your spouse' wording ('Does your spouse have business, farm or rental property that is depreciated?'). Default screenshot seen: identical, including the open 'Amortized costs' card.
- Purpose: List the equipment, vehicles and buildings you use for a business, farm or rental, so we can spread their cost over the years the tax rules allow.
- Who needs it: Only people with a business, farm or rental that owns equipment, vehicles, buildings or bought intangibles. Occasional (most landlords and many self-employed); irrelevant to everyone else.
- Proposed name: **Equipment, vehicles and buildings** - Things your business, farm or rental owns that last more than a year - we spread their cost for you.
- Placement: move: reach it from inside each business / farm / rental ('Equipment and buildings') and list it under a 'Business and rental' group, not alphabetically under Incomes (it is a deduction).

## Scores (1 poor - 5 good)

| Area | Score | Why |
|---|---|---|
| layout | 2 | Gate is in the first window; but 993 px wide, three 298 px columns, a 4-line label beside 1-line labels, tick-boxes and selects in a different box style, and 'Amortized costs' open under an unanswered gate. |
| language | 1 | The labels are the Form 4562 column heads: 'Recovery period', 'Method', 'Convention', 'ADS recovery period - class life (years)', 'Section 179 expense elected', 'Listed property', 'Special kind of property'. The gate itself uses 'depreciated'. |
| sections | 3 | Six groups per asset are logical and consistently titled; a seventh always-open card (amortized costs) is outside the gate; elections are asked in the gate card. |
| flow | 2 | Asset identity and cost first is right; but the three technical selects come before the easier section 179 / bonus choice, vehicle ticks come last although they decide the rules, and two elections precede the first asset. |
| speed | 2 | Last year's assets carry over with one button (good) and the business is picked from the user's own list (good). But the app asks period, method and convention for each asset, which follow from the kind of asset and date in nearly all cases. |
| relevance | 2 | Three vehicle ticks, 'Special kind of property', 'ADS recovery period', the traded-property tick and 'Date disposed of' are shown for every asset, including a desk or a roof. |
| consistency | 3 | Shared list-driven kit, same as Farm income and Rental; same deviations from the standard (width, radios, date format, card-in-page length). |

## Today

The page opens with a gate card "Do you have business, farm or rental property that is depreciated? *" and, already open below it, a second card 'Amortized costs' with an 'Add an amortized cost' button. Yes adds 'Asset 1' with six upper-case sub-groups: THE ASSET, COST AND USE, HOW IT IS DEPRECIATED, SECTION 179 AND BONUS, VEHICLES AND LISTED PROPERTY and (sometimes) RECAPTURE IN AN EARLIER YEAR - about 20 controls before conditionals, 39 at most. The user must pick 'Recovery period', 'Method' and 'Convention' from lists. The two-asset capture is 4,034 px (5 screens).

| Section | Opens when | Questions | Remark |
|---|---|---|---|
| Depreciable assets | always | 1 | Gate; on Yes can add 'Elect to group the assets placed in service in 2026 into general asset accounts?' and (married filing separately) 'Your share of the section 179 limit (%)' before any asset. |
| Asset 1 > The asset | gate = Yes | 6 | Name, used for, which business, date placed in service, traded-property tick, date disposed. |
| Asset 1 > Cost and use | gate = Yes | 2 | Up to 4. |
| Asset 1 > How it is depreciated | gate = Yes | 5 | Recovery period, Method, Convention, ADS period, Special kind of property. |
| Asset 1 > Section 179 and bonus | gate = Yes | 2 | Up to 4. |
| Asset 1 > Vehicles and listed property | gate = Yes (3 ticks always shown) | 3 | Up to 12 after a tick. |
| Asset 1 > Recapture in an earlier year | placed in service earlier and listed or section 179 | 1 |  |
| Amortized costs | always (outside the gate) | 0 | 8 fields per added cost. |

Counts: sections 4, questions default 1, questions all open 58, help icons 58, notes 4, words all open 550, height default px 856, height expanded px 4034, first question y px 384

## Findings

- **[High / speed / effort M]** For every asset the user must choose 'Recovery period' (3 ... 50 years), 'Method' (200% declining balance / 150% / Straight line / ADS) and 'Convention' (Half-year / Mid-quarter / Mid-month (buildings)).
  - Evidence: depreciation-asset-taxpayer.expanded tile 01; component :63-68, :116-118
  - Recommendation: Ask 'What kind of thing is it?' (computer or office equipment, machinery, car or light truck, furniture, residential rental building, other building, land improvement, farm equipment ...) and set the three values from it; show them as one read-only line with 'change' for experts. (S5,S14,S26)
- **[High / language / effort S]** Gate: 'Do you have business, farm or rental property that is depreciated? *'. A new landlord or freelancer does not know whether their things 'are depreciated'.
  - Evidence: depreciation-asset-taxpayer.default.png; component template
  - Recommendation: 'Did you buy or still own equipment, vehicles, furniture or buildings used for your business, farm or rental (things that last more than a year)?' (S14,S20)
- **[High / relevance / effort M]** The form is offered to everyone; it has meaning only with a business, farm or rental. The 'Which business, farm or rental' select then says 'None entered yet - add it on <screen>'.
  - Evidence: component :101; template pointer-note
  - Recommendation: Hide the form unless Business income, Farm income, Rental or Farm rental has an entry (or last year had assets). Better: reach it from inside the business / rental ('Equipment and buildings for this rental'). (S5,S7)
- **[Medium / defect / effort S]** 'Amortized costs' card is open below the gate before it is answered and stays after No; 48 px under the gate card.
  - Evidence: depreciation-asset-taxpayer.default.png; component template (section outside *ngIf)
  - Recommendation: Put it behind its own question at the end: 'Did you have start-up costs or buy goodwill, a customer list or similar?' (S6,S7)
- **[Medium / flow / effort S]** On Yes, before the first asset, the gate card adds 'Elect to group the assets placed in service in 2026 into general asset accounts?' and for separate filers 'Your share of the section 179 limit (%)'.
  - Evidence: component template lines after the gate; findings/incomes.md IN-10
  - Recommendation: Move both to 'Less common choices' after the asset list. (S6,S11)
- **[Medium / relevance / effort M]** Each asset shows three ticks 'Listed property (a vehicle, aircraft, or entertainment equipment)', 'Passenger automobile (6,000 pounds or less - the yearly caps apply)', 'Heavy SUV (6,001-14,000 pounds - section 179 up to $32,000)' whatever the asset is; ticking opens up to 9 more questions.
  - Evidence: tile 01-02; component :132-148
  - Recommendation: Derive from the kind of asset: only 'car or light truck' / 'heavy SUV, van or pickup' kinds open the vehicle questions. (S7,S11)
- **[High / language / effort M]** 'Claim the special depreciation allowance (bonus) - untick to elect out for this class' is a pre-ticked checkbox; 'Section 179 expense elected' is a money box.
  - Evidence: tile 01; component :125-126
  - Recommendation: One question: 'How do you want to deduct it? - As much as allowed this year (usual) / Spread over the years / Let me set the amounts'. Show the resulting first-year deduction. (S13,S14,S17,S18)
- **[Medium / layout / effort S]** 'Part of its use that is leasing it to, or providing it as pay to, someone who owns more than 5% of the business or a relative of theirs (%) - blank if none' wraps to 4 lines in a 298 px column beside two 1-line labels; its box sits 51 px lower.
  - Evidence: tile 02; metrics longest_label
  - Recommendation: Make it a Yes/No in the less-common part ('Is it leased to, or used as pay for, an owner of more than 5% or their relative?') with the percent as follow-up. (S6,S14,S15)
- **[Medium / consistency / effort M]** Percent boxes are 298 px with placeholder '100%'; years boxes '0'; dates 'YYYY-MM-DD'; selects white with a border beside grey borderless text boxes; ticks are a fourth control style with the label to the right.
  - Evidence: tile 01
  - Recommendation: Percent 96 px with a % suffix, dates MM/DD/YYYY, one box style; ticks become Yes/No or part of the kind list. (S15,S16,S17)
- **[High / speed / effort L]** No result is shown: after entering an asset the user cannot see this year's depreciation or whether the section 179 amount is within the limit.
  - Evidence: component (no computed note); tile 01-02
  - Recommendation: Per asset: 'Deduction for 2026: about $X' and a total for the list. (S13)
- **[High / sections / effort L]** Each asset is a full open card; two assets = 5 screens. A landlord with a building, a roof, appliances and flooring would scroll 10+ screens.
  - Evidence: metrics height 4,034 for 2 assets
  - Recommendation: Table of assets (name, used for, date, cost, 2026 deduction, Edit / Remove); one asset open at a time. (S12)
- **[Low / flow / effort S]** 'Date disposed of, if in 2026' and 'This is the carried-over part of a property I traded (keep the old schedule)' are in the first group of every asset.
  - Evidence: tile 01; component :103-107
  - Recommendation: Offer 'Sold, traded or stopped using it in 2026?' as an action on a carried-over asset row, not a field on every new asset. (S6,S11)
- **[Low / language / effort S]** Dead-end note: 'Vehicles your business provides to employees (Form 4562 Part V Section C) aren't supported.'
  - Evidence: tile 02; component template pointer-note
  - Recommendation: Say what to do: 'If employees use the vehicle, this app cannot prepare that part - contact support', and only show it when relevant. (S21)
- **[Low / validation / effort S]** Two evidence questions ('Is there evidence to support the business use claimed?', 'Is the evidence written?') are plain Yes/No with no consequence shown; a No silently affects the deduction.
  - Evidence: tile 02; component :136-137
  - Recommendation: Explain at the control what No means ('Without records the IRS can disallow the deduction'), or move to a single acknowledgment. (S21,S23)
- **[Low / accessibility / effort S]** 58 help icons for 58 controls: the icon no longer signals a hard field, and each is a tab stop.
  - Evidence: metrics help_icons 58
  - Recommendation: Help on the kind picker and the money fields only; inline one-line gloss elsewhere. (S21,S25)

## Proposed form

1. **Your list** - shown when: form is listed only when a business, farm or rental exists; no gate question then
   - Table: item, used by, started using, cost, deduction for 2026; Edit / Remove / 'Sold or stopped using it'
   - Add an item
   - Bring back the N items from last year (one click; shown already added when the screen was blank)
   - _Empty state: 'Nothing listed yet. Add things that cost more than a small amount and last more than a year.' Total line: Deduction for 2026._
2. **The item** - shown when: Add or Edit
   - What is it?
   - What kind of thing is it? (plain list)
   - Which business, farm or rental uses it?
   - Date you started using it for the business
   - What it cost you
   - How much of its use in 2026 was for the business? (%)
   - _Written-off-over line appears after the kind is chosen._
3. **How fast to deduct it** - shown when: item started in 2026
   - How do you want to deduct it? As much as allowed this year (usual) / Spread over the years / Let me set the amounts
   - (set amounts) Amount to deduct right away (section 179); extra first-year amount Yes/No
   - _Result line: 'Deduction for 2026: about $X'._
4. **Earlier years** - shown when: item started before 2026 and not carried over from the app
   - Total deducted for it in earlier years
   - Business use in the first year, if different (%)
   - _Prefilled when last year's return was done here._
5. **Vehicle questions** - shown when: kind is car, truck, van or SUV
   - Business miles, commuting miles, other personal miles in 2026 (shared with the vehicle on Business / Farm income)
   - Do you have records of the business use?  Are they written?
   - Was it available for personal use off duty?  Do you have another vehicle for personal use?
6. **Start-up costs and things like goodwill** - shown when: 'Did you have start-up costs or buy goodwill, a customer list or similar?' = Yes
   - Per cost: what it was, kind, amount, date the write-off starts, months, used by, deducted in earlier years
7. **Less common choices** - shown when: closed disclosure
   - Group this year's items into general asset accounts
   - Married filing separately: your share of the section 179 limit
   - Special kinds: qualified production property, fruit or nut plants, long production period, unit-of-production or pre-1987 methods
   - Traded-in property keeping the old schedule
   - Leased to or used as pay for a more-than-5% owner; aircraft
   - Recapture reported on this item in an earlier year

## Label rewrites

| Current | Proposed | Why |
|---|---|---|
| Do you have business, farm or rental property that is depreciated? * | Did you use equipment, vehicles, furniture or buildings that you own for your business, farm or rental in 2026? | No tax verb. |
| The asset | What is it? (for example 'Ford F-150 pickup') | A question. |
| Used for / Which business, farm or rental | Which business, farm or rental uses it? | One pick from the user's own list. |
| Date placed in service | Date you started using it for the business | IRS term in help. |
| Cost or basis | What it cost you (including sales tax, delivery and set-up) | 'Basis' is not known. |
| Business use in 2026 (%) | How much of its use in 2026 was for the business? (%) | Question form. |
| Recovery period / Method / Convention | (set from the kind of asset; shown as 'Written off over 5 years, faster in the early years - change') | Three expert selects become one line. |
| Section 179 expense elected | Amount you choose to deduct right away (section 179) | Says what the election is. |
| Claim the special depreciation allowance (bonus) - untick to elect out for this class | Deduct the extra first-year amount the law allows (bonus depreciation)? Yes / No | No pre-ticked box; plain. |
| Depreciation taken in earlier years (incl. section 179 and bonus) | Total deducted for it in earlier years | Shorter. |
| Listed property (a vehicle, aircraft, or entertainment equipment) | (derive from kind) | Not a user term. |
| Amortized costs | Start-up costs and things like goodwill | Plain title. |
| Code section | What kind of cost is it? (start-up costs / goodwill, customer list or similar / other) | No section numbers. |
| Period (months) | Written off over how many months? (usually 180) | States the usual value. |

## Notes and help

| Current | Action | Proposed |
|---|---|---|
| List the business, farm and rental property you are writing off over several years, and any start-up or purchased intangible costs. We figure this year's depreciation and amortization on Form 4562 (Depreciation and Amortization) for each business, farm or rental. | shorten | List the equipment, vehicles and buildings your business, farm or rental uses. We work out how much of their cost you can deduct this year. |
| Start-up costs, section 197 intangibles (goodwill, a customer list, a covenant not to compete) and other costs written off over a set number of months. | shorten | Costs of starting a business, or goodwill and customer lists you bought. They are deducted over a set number of months. |
| Your 2025 list has N assets not disposed of. They stay on the return until fully depreciated or sold. | keep | You listed N items last year. They stay until fully deducted or sold - add them back? |
| Vehicles your business provides to employees (Form 4562 Part V Section C) aren't supported. | shorten | See findings: say what to do and show only when relevant. |

## Hide when not relevant

| What | Hide when | The app already knows from |
|---|---|---|
| Whole form | No entry on Business income, Farm income, Rental & royalty income or Farm rental, and no assets last year | those four forms (activityList already reads them); prior-year form |
| Gate question | A business / farm / rental exists (go straight to the list) or last year's list was carried in | same |
| Vehicle ticks and questions | Kind of asset is not a vehicle | kind picked on this form |
| Your share of the section 179 limit (%) | Not married filing separately (already so) | filing-status (isMfs) |
| Elected the 40% (or 60%) rate on your 2025 return | Item not started in 2025 (already so) | date on this form |
| Group into general asset accounts | No item started in 2026 (already so); otherwise only under less common | this form |
| Amortized costs card | Until its own question is answered Yes | this form |
| Date disposed of / traded-property tick | New item; show as actions on existing rows | this form |

## Ask once

| Question | Also asked on | Should live on |
|---|---|---|
| Vehicle business / commuting / personal miles; date placed in service | Farm income > Vehicles; Business income > vehicles | One vehicle record; entered once, shown on both |
| Depreciation amount | Typed 'Depreciation and section 179' boxes on Farm income, Business income, Rental (this form replaces them) | This form; the other screens show the result read-only |
| Section 179 deduction carried over from last year | Self-employment tax options (holds last year's carryover) | This form, prefilled from last year |
| Sale of an asset | Business property sales offers 'Add the sale of this asset' (good) | Keep: start from the asset row here |

## Fill in for the user

| Field | From | How shown |
|---|---|---|
| Asset list with dates, cost, method and earlier-years depreciation | Last year's Depreciable assets (already carried, one button) | Rows already in the table, marked 'from 2025' |
| Recovery period, method, convention | Kind of asset + date + type of activity (residential rental building 27.5 years, mid-month, straight line, and so on) | One read-only line with 'change' |
| Which business, farm or rental | Entries on those screens (already a pick-list); preselect when there is only one | Preselected |
| Business use % | Vehicle miles when entered | Calculated, shown with the miles |

## Input speed

- Typical user: A landlord adding one new appliance to a rental that already has a building on last year's list (estimate)
- Today: Gate 1 click, 'Add the assets from 2025' 1 click, then for the appliance: 2 text/date/cost fields typed, 5 selects (used for, which rental, period, method, convention), 1 percent; scroll about 3 screens (estimate)
- After: Add item, name, kind (1 pick), date, cost; rental preselected; 4 typed fields, 2 clicks, 1 screen (estimate)
- Biggest saving: Not choosing recovery period, method and convention by hand.

## Quick wins

- Reword the gate.
- Put 'Amortized costs' behind its own question.
- Move the two elections below the asset list.
- Preselect the business / rental when there is only one.
- Percent boxes 96 px; dates MM/DD/YYYY.

## Bigger changes

- Kind-of-asset picker that sets period, method and convention.
- Asset table with one item open at a time and a 2026 deduction per row.
- Single 'how fast to deduct' choice replacing the section 179 box and the bonus tick.
- Shared vehicle record with Business / Farm income.

## Questions for the owner

- Is it acceptable to set recovery period / method / convention from a kind list and keep the three selects only behind 'change'? (The IRS tables decide them; a wrong kind would give a wrong schedule.)
- Should the form disappear from the sidebar and live only inside each business / rental?
- Can the screen show an estimated 2026 deduction per asset before the return is figured?

## Possible defects

- 'Amortized costs' is shown and usable while the gate is unanswered or No (template: section outside the gate's *ngIf) - confirmed in the default screenshot.
- The traded-property checkbox, the bonus checkbox and the three vehicle checkboxes all render ticked in the expanded capture (capture ticks everything) - bonus is 'claimed unless unticked' for 2026 assets (component :89), so an untouched box and a ticked box mean the same; the user cannot tell an answered from an unanswered state.

## Suggestions for the standard

- Add a rule against pre-ticked or tri-state checkboxes for elections; use an explicit choice (S17/S18).
- Add a table-with-drawer variant of S12 for lists that commonly exceed 3 items (assets, sales, transactions).
- Add 'derive, show, allow change' as the pattern for values the app can work out (S26).

## Tax wording to verify

- 'What it cost you' must still allow a basis that is not cost (inherited, gifted, converted from personal use: lower of cost or value). Keep 'or other basis' in help and a less-common path.
- 'As much as allowed this year' hides two different elections (section 179 with its business-income limit and carryover; bonus, which is automatic unless elected out by class). The result line must say which was used.
- Kind-to-period mapping must follow the IRS tables (for example farm machinery, qualified improvement property 15 years, nonresidential 39 years); mid-quarter convention depends on all assets of the year, not one.
- 'Date you started using it' is placed-in-service (ready and available), not purchase date.

## Not checked

- 'Recapture in an earlier year' group and the carried-over-asset notes: from code, not seen.
- Amortized cost card fields: from code (no cost was added in the capture).
- Help texts in data/depreciation-asset-help.ts not read one by one.
- yamls/depreciation-asset-taxpayer.yaml not compared field by field.
- Tile 03 (Asset 2 and the end of the page) spot-checked only.

