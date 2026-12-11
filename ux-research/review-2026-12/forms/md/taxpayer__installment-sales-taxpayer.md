# Installment sales (Form 6252)

- Tab: taxpayer | Section: Incomes | Form id: `installment-sales-taxpayer`
- Component: `C:/us-tax/us-tax-ui/src/app/forms/form-installment-sales.component.ts:162`
- Spouse copy: `installment-sales-spouse` - Same component with 'your spouse' wording. Default screenshot seen: identical layout.
- Purpose: If you sold property and the buyer pays you over more than one year, tell us about the sale so we tax the gain bit by bit as you are paid.
- Who needs it: People who sold land, a building, a business or similar with seller financing, in this or an earlier year. Rare (estimate: about 1 in 300 returns).
- Proposed name: **Sales paid over several years** - Something you sold where the buyer pays you in more than one year.
- Placement: stay, but merge the entry point with Business property sales and Capital gain/loss into one 'Things you sold' area where 'the buyer pays over several years' is a question; hide unless relevant.

## Scores (1 poor - 5 good)

| Area | Score | Why |
|---|---|---|
| layout | 3 | Compact for what it does; but 993 px wide, three 298 px columns with labels of 1 to 3 lines in one row, and a low-contrast 4-line note glued to the gate's radios. |
| language | 2 | 'What was sold', 'Date sold', 'Payments received in 2026 (no interest)' are plain; 'Kind of sale (Form 6252 line 1 code)', 'section 1250 / 1245' in options, 'recapture' in four labels and the routing note are not. |
| sections | 3 | Four groups per sale are clear and the related-party group is properly gated. |
| flow | 3 | Property > sale > payments follows the form. But a current-year sale and an old sale still being paid need different questions, and the form learns which only from 'Date sold'; two rare questions sit in the first group. |
| speed | 3 | Carry-over of last year's sales is good, but it copies the sale and still asks the user for 'Payments received before 2026' and 'Gross profit percentage from the year of the sale'. |
| relevance | 3 | Conditionals on use, price, related party and year work. The 'Other recapture ... - rare' box and 'Could the total selling price be known ...?' are shown for every sale; the form is in everyone's list. |
| consistency | 3 | Shared list-driven kit; SSN/EIN box has show/hide; same deviations from the standard as siblings. |

## Today

A gate of 28 words, "Did you sell property in 2026 with at least one payment due after 2026, or get 2026 payments on an installment sale from an earlier year? *", with a 4-line grey note directly under the Yes/No that names Form 4797, Schedule D, Form 6252, Form 8949 and two other screens. Yes adds 'Sale 1' with four upper-case groups (THE PROPERTY, THE SALE, PAYMENTS, RELATED PARTY): about 17 controls to start, up to 34. Last year's unfinished sales can be brought in with one button. The two-sale capture is 2,493 px (3 screens).

| Section | Opens when | Questions | Remark |
|---|---|---|---|
| Installment sales | always | 1 | Gate + 90-word routing note shown before any answer. |
| Sale 1 > The property | gate = Yes | 7 | Kind of sale (code), what was sold, how used, two dates, related party?, price known?; 3 conditional. |
| Sale 1 > The sale | gate = Yes | 5 | 4 conditional (recapture, main home, traded securities, collectible). |
| Sale 1 > Payments | gate = Yes | 2 | 4 conditional; 'Other recapture (sections 1252, 1254, 1255 ...) - rare' always shown. |
| Sale 1 > Related party | sold to a related party = Yes | 4 | 5 conditional. |

Counts: sections 3, questions default 1, questions all open 39, help icons 39, notes 2, words all open 460, height default px 856, height expanded px 2493, first question y px 384

## Findings

- **[High / language / effort S]** Under the gate, before any answer, a grey note: 'One sale each below. Business or rental property is reported on Form 4797 (the depreciation is recaptured there); investment or personal property on Schedule D. A sale entered here with no gain isn't filed on Form 6252 - it is reported in full on Form 8949 or Form 4797 automatically. A sale reported in full in the year of the sale, or publicly traded stock, goes on Capital gain/loss (investments) or Business property sales instead.' (about 90 words, 4 forms).
  - Evidence: installment-sales-taxpayer.default.png / expanded tile 01; component template
  - Recommendation: Cut to what changes the user's action: 'Stocks and funds sold on an exchange do not belong here - use Capital gain/loss.' The rest is the app's job and goes to help. (S21,S22)
- **[High / language / effort S]** Gate: 'Did you sell property in 2026 with at least one payment due after 2026, or get 2026 payments on an installment sale from an earlier year? *' - two cases in one sentence, the second using the term being defined.
  - Evidence: default screenshot
  - Recommendation: Two short ticks: 'I sold something in 2026 and the buyer will still be paying me after 2026' / 'I am still being paid for something I sold in an earlier year'. The second is pre-ticked when last year's form has unfinished sales. (S5,S14,S20)
- **[High / flow / effort M]** A sale from an earlier year and a new sale use the same card; the extra old-sale boxes ('Payments received before 2026 (no interest)', 'Gross profit percentage from the year of the sale (that year's Form 6252 line 19) - leave blank to have it figured') appear only after 'Date sold' is typed.
  - Evidence: component :118-124
  - Recommendation: Ask first 'When was it sold? This year / An earlier year' and lay out the card for that case; for a carried-over sale show price, cost and profit share read-only and ask only 'Payments received in 2026'. (S6,S8,S11,S26)
- **[Medium / speed / effort M]** Carried-over sales ('Add the N sales still being paid from 2025') still require the user to enter earlier payments and the profit percentage, which last year's return in the app already has.
  - Evidence: component template addCarried; :118-124
  - Recommendation: Prefill both from last year's computed Form 6252 and show: 'Still owed to you: $X. Profit share: 42%.' (S9,S26)
- **[High / language / effort M]** 'Kind of sale (Form 6252 line 1 code)' with options '1 - Timeshare or residential lot', '2 - Personal-use property', '3 - Farm property', '4 - Any other installment sale'; 'How it was used' with '... real property (section 1250)' / '... (section 1245)'.
  - Evidence: tile 01; component :45-55
  - Recommendation: One question 'What did you sell?' (home or personal property; land or a building used for business or rental; equipment or vehicles used for business; farm property; a timeshare or house lot; investments such as a business interest or land held to invest; other) and derive both codes. (S14,S20,S26)
- **[Medium / relevance / effort S]** 'Other recapture (sections 1252, 1254, 1255, or left from a sale before June 7, 1984) - rare' is a money box in the Payments group of every sale, 460 px wide.
  - Evidence: tile 01; component :128-129
  - Recommendation: Move to a closed 'less common' block. (S6,S7)
- **[Medium / relevance / effort S]** 'Could the total selling price be known by the end of the year of the sale?' is asked for every sale and sits in 'The property' group.
  - Evidence: tile 01; component :70
  - Recommendation: Ask price first; put 'The final price was not fixed (it depended on future events)' as a tick under less common. (S6,S11)
- **[Medium / language / effort S]** 'Selling price, including debts the buyer took over (no interest)', 'Mortgages and debts the buyer took over', 'Depreciation allowed or allowable, including section 179', 'Depreciation recapture in the year of the sale (Form 4797 Part III) - leave blank to have it figured'.
  - Evidence: tile 01; component :83-92
  - Recommendation: See label_rewrites; fill depreciation from the asset on Depreciable assets when the sold thing is on that list. (S14,S20)
- **[High / speed / effort M]** No result: the user never sees the gain, the share of each payment that is profit, or this year's taxable amount.
  - Evidence: component (no computed note)
  - Recommendation: After price, cost and payments: 'Profit on the sale: $X (42% of each payment). Taxable for 2026: $Y. Still to be paid: $Z.' (S13)
- **[Medium / layout / effort M]** In 'The property' row three labels have 1, 1 and 3 lines ('Was it sold to a related party (a family member, or a related company, partnership, estate or trust)?' in a 298 px column), so the radios sit 40 px lower than the date boxes; Payments switches to two 460 px columns.
  - Evidence: tile 01; metrics control_widths 298x24 | 460x4
  - Recommendation: Single reading column, yes/no questions on their own lines, 160 px money boxes. (S2,S15)
- **[Medium / validation / effort S]** The warning 'Publicly traded stock or securities can't use the installment method: enter the sale on Capital gain/loss.' appears only after the user has filled the card and answered a question in the second group.
  - Evidence: component template warning-note; :97
  - Recommendation: Ask 'What did you sell?' first; choosing listed stocks ends the card with a button 'Enter it on Capital gain/loss'. (S11,S23)
- **[Low / relevance / effort S]** Related-party block: 'Which of these applies?' offers 'a' to 'e' with 'None of these' first, in a select; option texts run to 70 characters and are cut in a 298 px box (not seen opened).
  - Evidence: component :56-63; tile 01
  - Recommendation: Radio list of full sentences in a full-width column. (S15,S16)
- **[Medium / defect / effort S]** Low contrast: the routing note is grey on white (about #94a3b8, 15 px) with green links - the hardest-to-read text is the longest.
  - Evidence: tile 01; findings/visual_incomes.md:290
  - Recommendation: Note colour at 4.5:1 or better. (S22)

## Proposed form

1. **Is this you?** - shown when: always when listed; skipped when last year's unfinished sales exist
   - I sold something in 2026 and the buyer will still be paying me after 2026
   - I am still being paid for something I sold in an earlier year
   - Neither
   - _Last year's sales appear as ready rows: '<what> - sold 2024 - still owed $X'._
2. **Sales still being paid from earlier years** - shown when: second tick, or carried over
   - Per sale (row): how much of the sale price did the buyer pay you in 2026?
   - Did the related buyer sell it on in 2026? (only for a related buyer, within 2 years)
   - _Price, cost, profit share and earlier payments shown read-only from last year, with 'change'. Not prepared here last year: ask sale date, price, cost, earlier payments, profit share._
3. **A sale in 2026 - what and when** - shown when: first tick
   - What did you sell? (plain list; listed stocks end here with a link)
   - Short description
   - Date you bought or got it; date sold
   - Pick it from your equipment and buildings list, if it is there
4. **The price and your cost** - shown when: after step 3
   - Total sale price
   - Any loan of yours the buyer took over
   - What it cost you, plus improvements
   - Depreciation deducted over the years (business or rental only; prefilled from the asset)
   - Commissions and other selling costs
   - (home) Gain not taxed because it was your main home
   - (investment) Is it a collectible?
5. **Payments** - shown when: after step 4
   - How much of the sale price did the buyer pay you in 2026?
   - _Result: 'Profit $X (42% of each payment). Taxable for 2026: $Y. Still to be paid: $Z.'_
6. **The buyer** - shown when: after step 5
   - Did you sell it to a relative or to a company, partnership, estate or trust connected to you? > name, address, SSN or EIN; did they sell it on in 2026? > which applies; amount they got
7. **Less common** - shown when: closed disclosure per sale
   - The final price was not fixed (maximum price, fixed period)
   - You borrowed against the buyer's note (sales over $150,000)
   - Your own depreciation-recapture figure
   - Other recapture (sections 1252, 1254, 1255)
   - Business use for the net investment income tax

## Label rewrites

| Current | Proposed | Why |
|---|---|---|
| Installment sales (Form 6252) | Sales paid over several years | Plain name; form number second. |
| Kind of sale (Form 6252 line 1 code) / How it was used | What did you sell? (one list) | Derive both codes. |
| Date acquired | Date you bought or got it | Plain. |
| Was it sold to a related party (a family member, or a related company, partnership, estate or trust)? | Did you sell it to a relative, or to a company, partnership, estate or trust connected to you? | 'Related party' explained. |
| Could the total selling price be known by the end of the year of the sale? | Was the final price fixed when you sold it? | Plain; No opens the contingent questions. |
| Selling price, including debts the buyer took over (no interest) | Total sale price (include any loan of yours the buyer took over; leave out interest) | Plain. |
| Cost or other basis, including improvements | What it cost you, plus improvements | 'Basis' in help. |
| Depreciation allowed or allowable, including section 179 | Depreciation deducted for it over the years | Plain; rule in help. |
| Depreciation recapture in the year of the sale (Form 4797 Part III) - leave blank to have it figured | (less common) Your own figure for depreciation taxed in the year of sale | App figures it. |
| Payments received in 2026 (no interest) | How much of the sale price did the buyer pay you in 2026? (leave out interest) | Question. |
| Gross profit percentage from the year of the sale (that year's Form 6252 line 19) - leave blank to have it figured | Profit share from the year of sale (your earlier Form 6252, line 19), if you have it | Shorter. |
| Net proceeds of a loan secured by the buyer's note, received in 2026 | Did you borrow against the buyer's promise to pay? Amount received in 2026 | Plain. |
| Did the related party resell or dispose of the property in 2026? | Did that buyer sell it on, or give it away, in 2026? | Plain. |

## Notes and help

| Current | Action | Proposed |
|---|---|---|
| Tell us about property you sold with at least one payment received after the year of the sale. We fill in Form 6252 (Installment Sale Income) for each sale and report the gain on Schedule D (Capital Gains and Losses) or Form 4797 (Sales of Business Property) as it is paid. | shorten | For something you sold where the buyer pays you over more than one year. We tax the profit as each payment comes in. |
| One sale each below. Business or rental property is reported on Form 4797 (the depreciation is recaptured there); investment or personal property on Schedule D. A sale entered here with no gain isn't filed on Form 6252 - ... | shorten | Stocks and funds sold on an exchange do not belong here - use Capital gain/loss. |
| Your 2025 Installment sales list N sales still being paid. Form 6252 is filed every year until the last payment, even a year with no payment. | keep | You told us last year about N sales still being paid. They must be reported every year until the last payment - add them? |
| Publicly traded stock or securities can't use the installment method: enter the sale on Capital gain/loss. | keep | Becomes the end of the 'What did you sell?' path. |

## Hide when not relevant

| What | Hide when | The app already knows from |
|---|---|---|
| Whole form (sidebar item) | No unfinished sale last year and scenario not ticked | prior-year form (carryable already computed); tax-scenarios-select |
| Gate | Last year's form has unfinished sales (go straight to the list) | prior-year form |
| Old-sale fields (earlier payments, profit share, obligations still owed) | Sale date is in 2026 (already so) | this form |
| Depreciation and recapture boxes | What was sold is personal or investment property (recapture already so; depreciation not) | this form |
| Main home gain, traded securities, collectible | Business or rental property (already so) | this form |
| Loan-secured-by-the-note box | Sale price $150,000 or less, or timeshare / personal / farm (already so) | this form |
| 'Other recapture ... - rare' and 'price could be known' | Until opened under less common | this form |

## Ask once

| Question | Also asked on | Should live on |
|---|---|---|
| The property's cost, depreciation, dates | Depreciable assets (the asset), Business property sales (Form 4797), Rental & royalty income (sale of the property) | Depreciable assets; start the sale from the asset row |
| The same sale | Capital gain/loss (Form 1099-S home and land sales) and Business property sales can hold the same sale reported in full | One 'I sold something' entry point that routes by 'paid over several years?' |
| Main-home excluded gain | Capital gain/loss home sale section | Capital gain/loss; link |
| Earlier payments and profit percentage | Last year's Installment sales / computed Form 6252 | Last year's return |

## Fill in for the user

| Field | From | How shown |
|---|---|---|
| Unfinished sales (all facts) | Last year's Installment sales (already offered with one button) | Rows present, facts read-only, 'change' |
| Payments received before 2026; profit share | Last year's computed Form 6252 | Shown as 'Still owed' and 'Profit share' |
| Cost, depreciation, date bought | Depreciable assets entry for the thing sold | 'From your equipment and buildings list' |
| Sale price, date sold, address | Form 1099-S on file | 'From Form 1099-S' with a link |

## Input speed

- Typical user: Someone in year 3 of being paid for land they sold in 2024, return done here last year (estimate)
- Today: 1 gate click, 1 click to add last year's sale, then check / type payments this year, payments before, profit percentage; scroll 1.5 screens of fields that do not change (estimate)
- After: 0 clicks to open; 1 amount typed (paid in 2026) (estimate)
- Biggest saving: Treating a continuing sale as a one-number update.

## Quick wins

- Cut the routing note to one line and fix its contrast.
- Split the gate into two ticks.
- Move the 'rare' recapture box and the 'price could be known' question to less common.
- Yes/no questions on their own lines.

## Bigger changes

- 'What did you sell?' list that sets the Form 6252 code and the property type.
- Different card for continuing sales with facts read-only.
- Result line with profit share and this year's taxable amount.
- Start a sale from an asset or a Form 1099-S.

## Questions for the owner

- Can a continuing sale show last year's computed figures read-only and ask only for this year's payments?
- Should all sales (capital, business property, installment, like-kind) start from one 'Things you sold' screen?

## Possible defects

- Routing note is shown before the gate is answered and is the lowest-contrast text on the page.
- In the expanded capture the Payments row uses two 460 px columns while every other row uses three 298 px columns (tile 01) - layout depends on how many fields happen to be visible.

## Suggestions for the standard

- Add a pattern for 'continuing item from last year': facts read-only, one or two new numbers, 'change' to edit (extends S8/S9).
- Note colour and size need a number in the standard (S22 says 4.5:1 but notes today are grey 15 px).

## Tax wording to verify

- Selling price for Form 6252 includes debt assumed but the 'payments' and contract price treat debt above basis differently; the plain labels must keep 'include any loan the buyer took over' on the price only.
- 'Relative or connected company' must match the related-party definition for the resale rule (it is wider than family).
- Depreciation recapture is taxed in full in the year of sale regardless of payments; the result line must show that.
- Dealer sales, inventory and publicly traded property cannot use the method; the 'What did you sell?' list must exclude them.

## Not checked

- Related-party follow-ups, contingent-price questions and the carried-over notes: from code, not seen in full.
- Help texts in data/installment-sales-help.ts not read (the language review found the hardest sentence in the app there, grade 29).
- Tile 02 (Sale 2) spot-checked only.
- yamls/installment-sales-taxpayer.yaml not compared field by field.

