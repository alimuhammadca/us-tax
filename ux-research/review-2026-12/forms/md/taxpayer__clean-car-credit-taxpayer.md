# Clean vehicle credit (Form 8936)

- Tab: taxpayer | Section: Deductions | Form id: `clean-car-credit-taxpayer`
- Component: `us-tax-ui/src/app/forms/form-clean-car-credit.component.ts:73`
- Spouse copy: `clean-car-credit-spouse` - On a joint return the gate changes to 'Did your spouse buy a clean vehicle in 2026 whose seller's report is in your spouse's name?' and the 'Income limit' section is not shown ('your joint income is on the Family Head's screen'). The vehicle cards are the same. On separate returns it is a full copy with its own income section.
- Purpose: A tax credit for buying an electric or plug-in vehicle - but for 2026 it is only for a vehicle ordered under a signed contract by September 30, 2025 and delivered in 2026.
- Who needs it: Very rare for 2026: the credit has ended, and only someone who signed and paid on a contract by September 30, 2025 and received the car in 2026 can claim. In earlier years this was a common credit, so many users will open it expecting to qualify.
- Proposed name: **Electric vehicle credit (ordered by Sept 30, 2025)** - This credit has ended; for 2026 it is only for a vehicle ordered and paid on by September 30, 2025 and received in 2026.
- Placement: stay in Deductions for 2026 but under an 'ended credits - only if ordered before the cutoff' group together with Home energy credits and Alternative fuel refueling; merge the leftover Electric vehicle credit (Form 8834) carryforward into the same place; remove for 2027.

## Scores (1 poor - 5 good)

| Area | Score | Why |
|---|---|---|
| layout | 3 | Short opening with the question in the first window; tidy 3-column card. Full-width content, borderless boxes ('Name for this vehicle', 'Make', 'Model' are faint ghost rectangles with no placeholder), 298 px box for a 4-digit year. |
| language | 2 | The gate is plain; but 'binding written contract (signed and paid)', 'placed in service', 'seller's report', 'modified AGI (Form 8936 line 3a)', 'excluded income added to AGI (lines 1b-1d)', 'Incremental cost', 'Tentative credit' need explaining, and one note leaks 'Schedule A line 13g' (of Form 8936). |
| sections | 3 | Three sensible groups; a single-question card; vehicle card nested in a section; no sub-groups inside a card of up to 22 fields. |
| flow | 2 | The two dates that decide everything for 2026 are the 7th and 8th fields of the card, after nickname, VIN, year, make and model; income comes before the vehicle. |
| speed | 2 | Up to 12 fields are typed before the app says 'no clean vehicle credit for this vehicle'; VIN, make, model, year typed by hand although a VIN encodes them. |
| relevance | 2 | The credit has ended for nearly everyone, yet the form is listed for all and the gate does not ask the deciding question (contract by September 30, 2025). |
| consistency | 3 | Shared look, Clear/Remove with confirmation, shared date control, inline warnings - consistent with siblings; commercial-vehicle path duplicates a business-credit concern on a personal screen. |

## Today

The page opens with a purpose paragraph whose first sentence invites ('A credit of up to $7,500 for a new, or $4,000 for a used, electric, plug-in hybrid or fuel cell vehicle you took delivery of in 2026.') and whose second sentence takes it back ('The credits have expired: they are allowed only for a vehicle with a binding contract by September 30, 2025 that was delivered after December 31, 2025.'). One boxed yes/no follows at y=346 with a pale note repeating the cutoff. Yes opens 'Income limit' (a 2025 income box and a 2026 add-back box) and then 'Vehicles' with a 'Vehicle 1' card: a 'New, previously owned or commercial' select, nickname, VIN, model year, make, model, two dates, then three yes/no; choosing a kind adds 3-7 more fields. Up to 11 amber 'no credit' lines can appear inside the card, but the card stays open and editable. Captured all-open height 1,578 px (no kind selected).

| Section | Opens when | Questions | Remark |
|---|---|---|---|
| Claiming the credit | always | 1 | One yes/no in a card with Clear; the cutoff rule is a pale grey note under it. |
| Income limit | gate = Yes (Family Head copy, or spouse on separate returns) | 2 | Comes before the vehicle. '2025 modified AGI (Form 8936 line 3a)' and '2026 excluded income added to AGI (lines 1b-1d)' with placeholder 'Figured from the return'. |
| Vehicles > Vehicle 1 | gate = Yes (first card added automatically) | 22 | 8 always + 3 yes/no (+1 amount) for new/used, + 4 (new) or 3 (used) or 7 (commercial). A nested 'row-card' inside the section. |

Counts: sections 3, questions default 1, questions all open 30, help icons 15, notes 4, words all open 235, height default px 856, height expanded px 1578, first question y px 346

## Findings

- **[High / relevance / effort S]** The credit has ended, but the gate asks only 'Did you buy a new, used or commercial clean vehicle (electric, plug-in hybrid or fuel cell) and start using it in 2026?'. Someone who bought an electric car in 2026 answers Yes, fills the income section and 8+ vehicle fields, and only then sees 'Acquired after September 30, 2025: no clean vehicle credit for this vehicle.'
  - Evidence: clean-car-credit-taxpayer.expanded.p01 tile; component :89-90, :163; findings/deductions.md DE-10
  - Recommendation: Make the deciding fact the opening question: 'Did you sign a contract and make a payment for an electric or plug-in vehicle on or before September 30, 2025, and receive it in 2026?' No = one closing sentence ('The credit ended for vehicles bought after that date') and nothing else. (S5, S7, S11)
- **[High / language / effort S]** The purpose paragraph contradicts itself: sentence 1 offers 'A credit of up to $7,500 for a new, or $4,000 for a used ... vehicle you took delivery of in 2026', sentence 2 says 'The credits have expired'. The same cutoff is then repeated in a pale note under the gate.
  - Evidence: clean-car-credit-taxpayer.default.png / expanded.p01 tile (y~262-300, y~446)
  - Recommendation: Lead with the limit: 'This credit has ended. For 2026 it is only for a vehicle you ordered and paid something on by September 30, 2025 and received in 2026.' Say it once. (S1, S21)
- **[High / flow / effort S]** Inside the vehicle card the order is: kind, 'Name for this vehicle', VIN, model year, make, model, then 'Date of the binding written contract (signed and paid)' and 'Delivery date (placed in service)'. The dates - which alone can rule the vehicle out - come after six fields.
  - Evidence: clean-car-credit-taxpayer.expanded.p01 tile (y~860-1110); component :119-161
  - Recommendation: Dates first, with the verdict at once ('This vehicle can qualify' / 'No credit: the contract date is after September 30, 2025'); identity fields only after a pass. (S11, S23)
- **[Medium / reveal / effort M]** When a 'no credit' rule fires (11 different amber lines: resold within 30 days, no seller's report, price over the cap, model year too recent, dependent, and so on) the card stays fully open and editable, and the amber text is the only signal.
  - Evidence: clean-car-credit-taxpayer.expanded.p02 tile ('No credit for a vehicle resold within 30 days - the transferred amount is repaid on Schedule 2 (Additional Taxes).'); component :162-230
  - Recommendation: On a knock-out, collapse the rest of the card to one verdict line with the reason and what happens next (for a transferred credit: 'You must repay the $X the dealer gave you - we add it to your tax'), with 'change my answer'. (S6, S13, S23)
- **[Medium / flow / effort M]** 'Income limit' is asked before any vehicle: '2025 modified AGI (Form 8936 line 3a)' and '2026 excluded income added to AGI (lines 1b-1d)' (placeholder 'Figured from the return'). It does not apply to commercial vehicles, and the 2026 figure is the app's own.
  - Evidence: clean-car-credit-taxpayer.expanded.p01 tile (y~567-690); component :93-105
  - Recommendation: Move after the vehicle, show the app's verdict ('Your 2026 income is under the $150,000 limit') and ask for the 2025 income only when 2026 is over the limit and 2025 is not already known. (S11, S7, S8)
- **[Medium / prefill / effort S]** '2026 excluded income added to AGI (lines 1b-1d)' is an input box for something the return already figures (foreign and territory income exclusions); the 2025 income is typed unless last year's return was done here.
  - Evidence: component :100-104 (auto-answer note 'Filled in from your 2025 return (line 11 plus the income it excluded)...')
  - Recommendation: Remove the 2026 box (show the figure read-only if at all). Fill 2025 from last year's return or the uploaded one. (S8, S9, S26)
- **[Medium / speed / effort M]** VIN, model year, make and model are four typed fields; the seller's report (which the user must have) carries all of them plus the sale price, credit amount and transfer election. 'Name for this vehicle' is a fifth, optional field in the second position of the card.
  - Evidence: component :126-150
  - Recommendation: Ask for the VIN first and fill year and make from it (standard VIN decoding) for confirmation; drop the nickname (title the card from make and model); follow the seller's report order for the rest. (S26, S11)
- **[Medium / language / effort S]** Field wording from the form: 'New, previously owned or commercial', 'Date of the binding written contract (signed and paid)', 'Delivery date (placed in service)', 'Was the credit transferred to the dealer at the time of sale?', 'Tentative credit (seller's report)', 'Business or investment use %', 'Incremental cost' (placeholder 'Blank: $7,500'), 'Gross vehicle weight rating (pounds)', 'Section 179 deduction for it'.
  - Evidence: component :121, :152, :157, :168, :184-191, :213-215
  - Recommendation: See label_rewrites; keep the IRS term in muted text. (S14, S20)
- **[Low / language / effort S]** A note under the used-vehicle questions reads 'Schedule A line 13g (can you be claimed as a dependent?): No - from "Someone can claim you as a dependent" on the Standard deduction screen.' The reference is to Schedule A of Form 8936, which the user will read as the itemized deductions schedule.
  - Evidence: component :229-230 (from code, not seen - used path not captured)
  - Recommendation: 'Nobody can claim you as a dependent (from Standard or itemized deductions - change).' No line reference. (S8, S20)
- **[Medium / relevance / effort S]** The 'Commercial (business vehicle)' path (depreciable?, bought to use not resell?, also a gas engine?, weight rating, cost, Section 179, incremental cost) sits on a personal screen and is offered to people with no business.
  - Evidence: component :176-194, :307-308
  - Recommendation: Offer 'business vehicle' only when the person has a business or farm; otherwise two choices (new / used). (S7)
- **[Medium / layout / effort S]** Text boxes 'Name for this vehicle', 'Make', 'Model' are faint grey rectangles with no border; 'Make' and 'Model' have no placeholder and look like blank space. 'Model year' is a 288 px box for 4 digits. Dates show 'YYYY-MM-DD'.
  - Evidence: clean-car-credit-taxpayer.expanded.p01 tile (y~905-1030); metrics controlWidths 288 x7; visual_deductions.md
  - Recommendation: Standard kit: bordered white boxes, 96 px year, 160 px dates as MM/DD/YYYY, VIN in a 320 px monospace-friendly box with a 17-character counter. (S15, S16)
- **[Low / validation / effort S]** The VIN warning 'A VIN is 17 letters and digits, without I, O or Q.' is driven by a check on every render rather than on leaving the field (from code); a credit over $7,500 or a price over $25,000 is warned but still saved.
  - Evidence: component :162, :217-218, :226 (from code, not seen live)
  - Recommendation: Validate on leaving the field; cap the credit at the limit with a message; turn knock-outs into the verdict line above. (S23)
- **[Medium / other / effort M]** No result: the user is not told the credit for each vehicle or the total, nor - when the credit was transferred to the dealer - whether anything must be repaid because income is over the limit.
  - Evidence: template has no result line (findings/deductions.md mentions running totals as a pattern on other screens, not here)
  - Recommendation: Per vehicle: 'Credit: $7,500 (already given to you by the dealer: $7,500 - nothing more to claim)'. If income is over the limit and the credit was transferred: 'You must repay $7,500'. (S13)

## Proposed form

1. **Does it still apply?** - shown when: Always
   - Did you sign a contract and make a payment for an electric or plug-in vehicle on or before September 30, 2025, and receive the vehicle in 2026?
   - _No -> 'The credit ended for vehicles bought after September 30, 2025. Nothing to enter.' One sentence, done. Also covers the spouse: 'you or your spouse'._
2. **The vehicle (item card)** - shown when: Step 1 = Yes
   - Date you signed the purchase contract and made a payment
   - Date you received the vehicle
   - Verdict line: 'These dates qualify' or the reason they do not
   - Was the vehicle new or used? (business vehicle only if a business exists)
   - Whose name is on the dealer's report? (you / your spouse) - joint returns only
   - Did the dealer give you a 'time of sale' report?
   - VIN (17 characters) - year and make filled from it for confirmation; model typed
   - _Knock-outs stop the card at the verdict line. Replaces the separate spouse copy on joint returns by asking whose name is on the report._
3. **From the dealer's report** - shown when: Vehicle passes step 2
   - New: type of vehicle (van, SUV or pickup / car or other); sticker price (MSRP); credit amount on the report
   - Used: sale price; in the 3 years before, did you claim this credit for another used vehicle?
   - Did the dealer take the credit off the price or pay it to you? - amount
   - Did you sell the vehicle within 30 days of receiving it?
   - _Order follows the dealer's report._
4. **Your income** - shown when: A new or used vehicle passes steps 2-3
   - Verdict: 'Your 2026 income is under the limit - nothing needed.'
   - Only if 2026 is over the limit and 2025 is unknown: Your income for 2025 (2025 Form 1040, line 11)
   - _No box for the 2026 add-backs._
5. **Less common situations (closed)** - shown when: User opens it
   - Did you use the vehicle for a business? - share of business use
   - Business vehicle path: is it depreciated; bought to use or lease, not resell; also has a gas or diesel engine; weight rating; cost; Section 179 amount; extra cost over a comparable gas vehicle
   - _Business vehicle path shown only with a business or farm._
6. **Result** - shown when: Vehicle complete
   - 'Credit for this vehicle: $X. Already received from the dealer: $Y. Still to claim: $Z' or 'To repay: $Y'
   - _S13._
7. **Add another vehicle** - shown when: Link at the end
   - Same card
   - _Small link - a second qualifying vehicle is very unlikely for 2026._

## Label rewrites

| Current | Proposed | Why |
|---|---|---|
| Did you buy a new, used or commercial clean vehicle (electric, plug-in hybrid or fuel cell) and start using it in 2026? | Did you sign a contract and make a payment for an electric or plug-in vehicle on or before September 30, 2025, and receive the vehicle in 2026? | Asks the fact that decides the credit for 2026. |
| New, previously owned or commercial | Was the vehicle new or used? (and 'for my business' only when a business exists) | Plain; hides the business path from non-business users. |
| Date of the binding written contract (signed and paid) | Date you signed the purchase contract and made a payment | Plain; 'binding written contract' in help. |
| Delivery date (placed in service) | Date you received the vehicle | Plain. |
| Did you get the seller's report for this vehicle? | Did the dealer give you a 'time of sale' report for this vehicle? (a one-page form with the VIN and the credit amount) | Describes the paper. |
| Was the credit transferred to the dealer at the time of sale? | Did the dealer take the credit off the price (or pay it to you) when you bought the vehicle? | How the user experienced it. |
| Amount transferred (seller's report) | Amount the dealer gave you for the credit (on the dealer's report) | Plain. |
| Was the vehicle resold within 30 days of the date placed in service? | Did you sell the vehicle within 30 days of receiving it? | Plain. |
| Vehicle class - Car or other vehicle (MSRP up to $55,000) / Van, SUV or pickup (MSRP up to $80,000) | What type of vehicle is it? - Van, SUV or pickup truck / Car or anything else | Limits belong in the verdict, not in the option labels. |
| Manufacturer's suggested retail price | Sticker price (MSRP) shown on the dealer's report | Names the everyday word and the source. |
| Tentative credit (seller's report) | Credit amount shown on the dealer's report | Plain. |
| Business or investment use % | Did you use the vehicle for a business? - if Yes: share of business use (%) | Yes/no before a percent most people leave empty. |
| 2025 modified AGI (Form 8936 line 3a) | Your income for 2025 (adjusted gross income from your 2025 Form 1040, line 11) | Names the paper; asked only when needed. |
| Did you claim the used clean vehicle credit for another vehicle bought in the 3 years before this one? | In the 3 years before you bought this vehicle, did you claim this credit for another used vehicle? | Reordered for reading. |

## Notes and help

| Current | Action | Proposed |
|---|---|---|
| A credit of up to $7,500 for a new, or $4,000 for a used, electric, plug-in hybrid or fuel cell vehicle you took delivery of in 2026. The credits have expired: they are allowed only for a vehicle with a binding contract by September 30, 2025 that was delivered after December 31, 2025. | shorten | This credit has ended. For 2026 it applies only to an electric or plug-in vehicle you ordered and paid something on by September 30, 2025 and received in 2026. |
| No credit is allowed for a vehicle acquired (contract signed and a payment made) after September 30, 2025. | cut | (now part of the opening question) |
| The 2026 modified AGI is figured from the return; the credit is also allowed if the 2025 one was under the limit. | shorten | Your income must be under the limit in 2026 or in 2025. We check 2026 for you. |
| Filled in from your 2025 return (line 11 plus the income it excluded). Change it if that return isn't the one this test uses. | shorten | From your 2025 return. [Change] |
| Schedule A line 13g (can you be claimed as a dependent?): No - from 'Someone can claim you as a dependent' on the Standard deduction screen. | shorten | Nobody can claim you as a dependent (from Standard or itemized deductions - change). |
| No credit for a vehicle resold within 30 days - the transferred amount is repaid on Schedule 2 (Additional Taxes). | keep | No credit: you sold the vehicle within 30 days. The $X the dealer gave you is added back to your tax. |
| On a joint return the credit for a vehicle bought in your spouse's name goes on the same return. Enter here the vehicles whose seller's report names your spouse; your joint income is on the Family Head's screen. | shorten | Add here only vehicles whose dealer's report names your spouse. |

## Hide when not relevant

| What | Hide when | The app already knows from |
|---|---|---|
| Whole form (sidebar item) | Tax year 2027 and later (no vehicle can qualify); for 2026 keep but place under 'ended credits / less common' | tax year constant (tax-year.ts) |
| Everything after the opening question | Opening question = No | this form |
| 'Income limit' inputs | 2026 modified income from the computed return is under the limit, or the vehicle is a business (commercial) vehicle | computed return AGI; vehicle kind |
| '2026 excluded income added to AGI' box | Always (figured from the return) | computed return: Form 2555 / territory exclusions |
| 'Commercial (business vehicle)' option and its fields | The person has no Schedule C business or farm | Business income / Farm income screens |
| Remaining fields of a vehicle card | A knock-out fired (dates after cutoff, no seller's report, price over cap, resold in 30 days, used + dependent, used + claimed in prior 3 years) | this card's answers; dependent status from Standard or itemized deductions |
| Spouse copy on a joint return | Always, once the card asks whose name is on the report | filing status |

## Ask once

| Question | Also asked on | Should live on |
|---|---|---|
| Can someone claim you as a dependent? | Standard or itemized deductions (correctly read here, not re-asked) | Standard or itemized deductions / Filing status |
| 2025 adjusted gross income | Last year's return upload; other screens that need last year's income | One 'last year' fact set |
| Vehicle make, model, year, VIN | Additional deductions (Schedule 1-A) car loan interest asks for a vehicle and VIN; Alternative fuel refueling and Electric vehicle (Form 8834) screens ask vehicle facts | One 'your vehicles' list reused by each screen |
| Business use percentage / Section 179 for the vehicle | Depreciation / vehicle expenses on Business income | Business screens |

## Fill in for the user

| Field | From | How shown |
|---|---|---|
| 2025 income | 2025 return done here or uploaded (already done when available) | 'From your 2025 return - change' |
| 2026 income test | Computed return | Verdict sentence, no box |
| Model year and make | VIN (10th character = model year; first 3 = maker) | Filled after the VIN is typed, editable |
| Vehicle already entered elsewhere | Additional deductions car loan vehicle (VIN) | 'Use the vehicle you entered for car loan interest: 2026 <make> ...' |
| Dependent status | Standard or itemized deductions (already read) | Read-only line with 'change' link |

## Input speed

- Typical user: Someone who bought an electric car in spring 2026 and remembers there was a $7,500 credit (estimate) - they do not qualify.
- Today: Estimate: gate Yes, 0-1 income amount, then kind, VIN (17 characters), year, make, model and the contract date - about 7 fields and 30+ keystrokes - before 'Acquired after September 30, 2025: no clean vehicle credit for this vehicle.' appears; about 1.5 screens.
- After: Estimate: 1 click (No) and one sentence. A real 2026 claimant: 1 click + 2 dates + VIN + 3-4 values from the dealer's report + 3 clicks.
- Biggest saving: Asking the September 30, 2025 contract question first, so the many people who no longer qualify leave after one click.

## Quick wins

- Rewrite the purpose paragraph so the limit comes first and is said once.
- Change the gate to the contract-by-September-30 question.
- Move the two dates to the top of the vehicle card.
- Remove the '2026 excluded income added to AGI' box (or make it read-only).
- Drop 'Schedule A line 13g' from the dependent note.
- Give 'Make' and 'Model' visible borders; shrink 'Model year' to 96 px.

## Bigger changes

- Verdict-first card: knock-outs collapse the card to a reason line.
- Income check as a stated result; ask 2025 income only when needed.
- VIN-first entry with year and make filled; no nickname.
- Whose-name question to remove the spouse copy on joint returns; business-vehicle path only with a business.

## Questions for the owner

- For 2026, should this item be grouped with other ended credits and hidden by default?
- May the gate become the 'contract and payment by September 30, 2025' question (the current gate lets non-qualifying buyers in)?
- Should the business (commercial) vehicle path move to the business credits group?
- Is the app allowed to assume the 2026 income test from the computed return without showing an input?
- Can the spouse copy be replaced by a 'whose name is on the dealer's report' question?

## Possible defects

- Purpose text invites a claim in sentence 1 and says the credits have expired in sentence 2.
- 'Schedule A line 13g' in a user-facing note points to Schedule A of Form 8936 but reads as the itemized deductions schedule (component :229).
- The same help ('creditPath') is attached to 'Model year', and the VIN help to 'Make' and 'Model' (component :138, :143, :148) - help icons that open unrelated text.
- A knocked-out vehicle keeps all inputs open; amounts typed afterwards are saved (from code).
- Gate wording 'start using it in 2026' admits vehicles whose contract is after the cutoff; the card then rejects them.
- 'Incremental cost' placeholder 'Blank: $7,500' / 'Required' puts rules in placeholders.

## Suggestions for the standard

- Add a rule for ended or year-limited credits: the opening question is the cutoff fact; the purpose line starts with the limit; the item leaves the list the year after.
- Add a rule for knock-out answers: collapse the remaining questions and show a verdict with the reason and a 'change my answer' link.
- Add a field type for VIN (17 characters, no I/O/Q, checked on leaving).

## Tax wording to verify

- 'Acquired' means a written binding contract was entered into and a payment was made; both parts must stay in the opening question. 'Placed in service' is the date the buyer takes possession - 'received' is acceptable only with that help text.
- Confirm against the 2026 Form 8936 instructions that a vehicle acquired by September 30, 2025 and placed in service in 2026 is claimed on the 2026 return (the app's subtitle says so).
- The income test uses the lesser of current-year and prior-year modified AGI ($300,000 / $225,000 / $150,000 for new; $150,000 / $112,500 / $75,000 for used); the verdict sentence must state the right limit for the filing status and vehicle kind.
- If the credit was transferred to the dealer and the buyer is over the income limit, the amount is repaid as additional tax - the result line must say so plainly.
- MSRP caps ($80,000 vans, SUVs, pickups; $55,000 others) and the $25,000 used price cap; used vehicles need a model year at least 2 years earlier than the year of purchase and a dealer sale.
- Do not call the seller's report by a made-up name; IRS calls it the time-of-sale report / seller report from IRS Energy Credits Online.

## Not checked

- New, used and commercial sub-paths were not in the capture (no kind selected) - from code, not seen.
- Help popups (2,028 words) were not read in full.
- Whether a VIN decode is available or acceptable was not checked.
- yamls/8936sa-clean-car-credit-taxpayer.yaml not compared field by field.
- Not run live; word count is an estimate (rendered characters / 6).

