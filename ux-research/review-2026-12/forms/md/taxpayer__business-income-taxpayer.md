# Business income (Schedule C)

- Tab: taxpayer | Section: Incomes | Form id: `business-income-taxpayer`
- Component: `us-tax-ui/src/app/forms/form-business-income.component.ts:246 (template 246-565; field lists 107-231; help data/business-income-help.ts)`
- Spouse copy: `business-income-spouse` - Same component, wording switched to 'your spouse' (default screenshot screens/spouse/business-income-spouse.default.png looked at: same layout, title 'Business income (spouse)'). The qualified-joint-venture question shows on both copies when filing jointly. Save warning text says 'whether you materially participated' on both copies (line 956).
- Purpose: Tell us about money you earned working for yourself (freelance, gig work, your own shop or practice) and what it cost you, so we can work out your profit and the self-employment tax.
- Who needs it: Anyone with self-employment or gig income, a Form 1099-NEC or 1099-K for work, a one-owner LLC, or a Form W-2 marked 'Statutory employee'. Common (roughly one filer in six - estimate); everyone else should never see more than the first question.
- Proposed name: **Self-employment and business** - Money you earned working for yourself, and what it cost you (Schedule C).
- Placement: stay in Incomes, renamed 'Self-employment and business' and shown only when self-employment is selected or a Form 1099-NEC/1099-K is on file; absorb the per-business parts of Self-employment tax options.

## Scores (1 poor - 5 good)

| Area | Score | Why |
|---|---|---|
| layout | 2 | Clean first window (question at 346 px), but full-width 993 px content, three equal 298 px columns for every kind of value, rows that go out of line when a label wraps, and 8,709 px with two businesses. |
| language | 2 | The gate and expense names are plain; a third of the rest is tax code: 'Net section 481(a) adjustment on Form 3115', 'materially participate', 'at risk', 'specified service business', 'applicable financial statement', 'qualified joint venture'. |
| sections | 2 | One card per business is right, but inside it 7 look-alike upper-case sub-groups, a fourth level (vehicle / other-expense / period cards inside the business card) and an 'Other questions' bucket. |
| flow | 2 | Follows Schedule C line order rather than what a person knows first; legal tests come before the money; the meals follow-up question sits 5 fields away from meals; the accounting-change block interrupts Income. |
| speed | 2 | A freelancer with one 1099 and five expenses must pass about 78 visible fields and look up a 6-digit code outside the app; gross receipts prefill and last-year carry-forward are real savings. |
| relevance | 2 | Only cost of goods sold is closed by default. Fishing, foreign income, statutory employee, Form 3115, gambling, ministry, at-risk and de minimis are shown to every business. |
| consistency | 3 | Uses the shared look, Clear/Remove pills and the shared bar; departs from the standard on width, Yes/No control, box style, card-in-card and note styles (blue italic, grey, amber). |

## Today

The page opens with a title 'Business income (E2E)', a two-line purpose and one boxed Yes/No ('Did you run a business or practice a profession on your own in 2026? *'). Answering Yes opens one card per business that shows everything at once: 7 upper-case sub-groups (The business, Income, Expenses, Cost of goods sold, Home office, Vehicles, Other questions), about 78 fields and 20 Yes/No questions per business in a three-column grid, each with its own help icon. Rare items (commercial fishing, section 481(a) adjustment, at-risk, ministry, de minimis safe harbor) are open by default beside the common ones. The captured all-Yes state with two businesses is 8,709 px tall (about 10.8 screens); nothing shows a running profit or where you are.

| Section | Opens when | Questions | Remark |
|---|---|---|---|
| Business income | always | 1 | A card holding one Yes/No and a Clear button; lists this person's Forms 1099-NEC/1099-K/1099-MISC/1099-B and statutory W-2s when on file (from code, not seen - test account has none). |
| Business 1 > THE BUSINESS | gate = Yes | 15 | 6 text boxes, accounting method, then 7 Yes/No; statutory employee, commercial fishing and foreign income are asked of everyone. |
| Business 1 > INCOME | gate = Yes | 8 | 3 amounts, then the Form 3115 accounting-change block (section 481(a), year of change, de minimis election, business stopped). |
| Business 1 > EXPENSES | gate = Yes | 27 | 25 amounts in Schedule C line order (alphabetical), plus 'Other expense' cards. Meals follow-ups appear only when meals > 0. |
| Business 1 > COST OF GOODS SOLD | button 'Add cost of goods sold' (opened in the capture) | 11 | The only group that is closed by default - the right pattern. |
| Business 1 > HOME OFFICE | gate = Yes | 8 | One three-way choice; follow-ups appear by method. Heading and label are both 'Home office'. |
| Business 1 > VEHICLES | gate = Yes; cards after 'Add a vehicle' | 16 | Vehicle card (10 fields) then 4 Yes/No about all vehicles. |
| Business 1 > OTHER QUESTIONS | gate = Yes | 14 | Profit motive, gambling, at-risk, passive loss, de minimis, specified service, joint venture, ministry, community share - a bundle of rare legal tests. |

Counts: sections 3, questions default 1, questions all open 157, help icons 155, notes 3, words all open 1350, height default px 856, height expanded px 8709, first question y px 346

## Findings

- **[Medium / layout / effort M]** The white page card is 1,057 px wide and the form inside it 993 px, with no maximum width; a Yes/No question's help icon sits at the far right edge, up to 940 px away from the question it explains.
  - Evidence: data/metrics (card.w 1057, formView.w 993, maxWidth none); tiles/forms/incomes_1/business-income-taxpayer.expanded.t1-t7.png
  - Recommendation: Put the content in one reading column of about 800 px and place the help icon directly after the label text. (S2, S14)
- **[Medium / consistency / effort M]** Text and amount boxes are pale grey fills with no border ( and a three-option radio row for accounting method, home office and year of change wide whatever goes in them), while dropdowns and the date button have a 1 px border and white fill - two kits on one screen. Yes/No is a pair of small radio buttons.
  - Evidence: data/metrics (control borderWidth 0px); tiles/forms/incomes_1/business-income-taxpayer.expanded.t1-t7.png
  - Recommendation: Use one box style (1 px border, white, 40 px) for text, amount, select and date; size money boxes to about 160 px; make Yes/No the two-button choice. (S15, S16, S17)
- **[Medium / layout / effort M]** Reset and Save sit at the very end of the page (not sticky); on the long state the user must scroll to the bottom to save, and nothing shows where they are. 'Reset' (wipes the whole screen) is the same size as Save and sits where 'Back' would be expected.
  - Evidence: tiles/forms/incomes_1/business-income-taxpayer.expanded.t1-t7.png; form-actions bar
  - Recommendation: Sticky footer with Back / Save / Save and continue; move 'Reset this screen' into a quiet overflow action with its confirmation. (S4, S24)
- **[High / reveal / effort L]** After the first Yes the whole business opens at once: 78 fields and 20 Yes/No per business (157 controls and 8,709 px with two businesses). Only 'Cost of goods sold' waits behind a button.
  - Evidence: data/metrics business-income-taxpayer.expanded (controls 157, height 8709); tiles/forms/incomes_1/business-income-taxpayer.expanded.t1-t7.png
  - Recommendation: Open a business as short steps: what it is, income, expenses, then one Yes/No each for vehicle, home office and goods for sale; everything else behind 'Other / less common situations'. (S6, S3)
- **[High / relevance / effort M]** Every business is asked 'Is this income from a Form W-2 with "Statutory employee" checked in box 13?', 'Is this a commercial fishing business ...?', 'Is this business's income from outside the United States?', 'Is this a gambling or wagering business?', 'Is this income from your ministry, covered by an approved Form 4361?'.
  - Evidence: us-tax-ui/src/app/forms/form-business-income.component.ts:121-123, 211, 227; tiles/forms/incomes_1/business-income-taxpayer.expanded.t1.png, t4.png
  - Recommendation: Ask none of these up front. Show statutory employee only when such a Form W-2 is on file (the screen already loads them), derive fishing from business code 114110, and move the rest to the less-common disclosure. (S7, S6)
- **[High / language / effort S]** 'Net section 481(a) adjustment on Form 3115 (negative if it lowers income)', 'Was the de minimis election made to take it all in the year of change (under $50,000)?', 'Does the business have an applicable financial statement (audited, or filed with the SEC) - a $5,000 limit?', 'Is all of your investment in this business at risk?' - no ordinary filer can answer these from the label.
  - Evidence: us-tax-ui/src/app/forms/form-business-income.component.ts:137-141, 212, 220
  - Recommendation: Rewrite as plain questions (see label_rewrites) and keep the section number and form number in muted text or help. (S14, S20)
- **[High / speed / effort M]** 'Business code (6 digits)' with the placeholder '541430' is required to compute; the code list is only in the IRS Schedule C instructions (help says so). The user must leave the app to find it.
  - Evidence: us-tax-ui/src/app/forms/form-business-income.component.ts:111, 954; help data/business-income-help.ts principalBusinessCode
  - Recommendation: Replace with a search box: type 'graphic design', pick from the list; show the code as a result. Suggest a code from the typed description. (S26)
- **[Medium / flow / effort M]** Before any money the user answers accounting method, material participation, start year, statutory employee, fishing, foreign income and two Forms 1099 questions. The answers most people have (what I earned, what I spent) come after 15 questions.
  - Evidence: tiles/forms/incomes_1/business-income-taxpayer.expanded.t1.png
  - Recommendation: Order: what you do -> income -> expenses -> vehicle/home/goods -> a short 'a few facts we must record' group (accounting method defaulted to Cash, material participation, Forms 1099). (S11)
- **[Low / flow / effort S]** 'Were these meals eaten under the Department of Transportation hours-of-service limits (80% instead of 50%)?' is defined last in the Expenses list, after 'Energy efficient commercial buildings (Form 7205)', so it appears 5 boxes after 'Business meals - the full cost'.
  - Evidence: us-tax-ui/src/app/forms/form-business-income.component.ts:166-173 (from code, not seen: meals was blank in the capture)
  - Recommendation: Place it directly under the meals amount with the '100% deductible' part. (S11)
- **[Medium / flow / effort S]** 'Did you change this business's accounting method (Form 3115) in 2026 or the 3 years before?' and its four follow-ups sit in the middle of INCOME, between 'Other income' and EXPENSES.
  - Evidence: tiles/forms/incomes_1/business-income-taxpayer.expanded.t2.png
  - Recommendation: Move to less-common situations. (S6, S11)
- **[Medium / sections / effort M]** Four levels: business card > upper-case group title (12.5 px grey, underlined) > inner white card ('Other expense 1', 'Vehicle 1', 'Period 1') > question. 'Home office' is both the group title and the only label under it; 'Vehicles' shows a title with only a button under it until a vehicle is added.
  - Evidence: us-tax-ui/src/app/forms/form-business-income.component.ts:304-316, 478, 514; tiles/forms/incomes_1/business-income-taxpayer.expanded.t3.png
  - Recommendation: Three levels only: make vehicle and other-expense rows plain repeat rows (description + amount on one line with a small remove icon), not cards inside the card. (S10, S12)
- **[Low / layout / effort S]** Rows fall out of line when one label wraps: 'Car and truck - leave blank for the mileage rate', 'Pension and profit-sharing plans (employees)' and 'Energy efficient commercial buildings (Form 7205)' push their boxes 17 px lower than their neighbours.
  - Evidence: tiles/forms/incomes_1/business-income-taxpayer.expanded.t2.png (y 431-483, 772-824, 1031-1083)
  - Recommendation: One column for amounts (label left of or above a 160 px box in a single list) so no wrap can break a row; or bottom-align the boxes. (S15, S2)
- **[Medium / speed / effort M]** 25 expense boxes are listed alphabetically (Advertising ... Wages, then Energy efficient commercial buildings). Depletion, Employee benefit programs, Pension and profit-sharing plans sit beside Supplies and Travel.
  - Evidence: tiles/forms/incomes_1/business-income-taxpayer.expanded.t2.png
  - Recommendation: Show the 10 most used expense types first; the rest behind 'More expense types'; keep 'Other expenses' as simple add rows. (S11, S6)
- **[Medium / other / effort M]** No running result: after 25 expense boxes nothing says 'Income $X - expenses $Y = profit $Z', and the item title stays 'Business 1' until a name or profession is typed.
  - Evidence: tiles/forms/incomes_1/business-income-taxpayer.expanded.t1-t7.png
  - Recommendation: Show a sticky per-business summary line (income, expenses, estimated profit) and a collapsed summary card per business when not being edited. (S13, S12)
- **[Medium / prefill / effort M]** Good: gross receipts are filled from Forms 1099-NEC/1099-K/statutory W-2 with a note ('Filled in from ... Check it.'), the gate is answered Yes from statements, and last year's businesses can be added with one button. But the filled amount lands in an ordinary editable box with a blue italic note under it.
  - Evidence: us-tax-ui/src/app/forms/form-business-income.component.ts:419, 277-280, 556 (from code, not seen: no statements in the test account)
  - Recommendation: Show statement amounts as a read-only line with the statement named and 'Add income not on a form' as the only typed box. (S9)
- **[Medium / consistency / effort M]** Three note styles in one card: blue italic ('Startup costs (before the business opened) go on Depreciable assets, under Amortization, with code 195 ...'), grey pointer notes, and an amber warning box. The blue italic note tells the user to go to another screen and use 'code 195'.
  - Evidence: tiles/forms/incomes_1/business-income-taxpayer.expanded.t1.png (y 1010-1040); us-tax-ui/src/app/forms/form-business-income.component.ts:589-593
  - Recommendation: One note style; replace the startup-cost note with a field here ('Costs before you opened') that the app routes itself. (S21, S8)
- **[Low / language / effort S]** Placeholders are realistic values ('Freelance graphic design', '541430', '210 Market St, Suite 4', 'Dayton OH 45402', '2022 Ford Transit van') in the same grey boxes as real entries, so an empty business looks filled in.
  - Evidence: tiles/forms/incomes_1/business-income-taxpayer.expanded.t1.png
  - Recommendation: Use 'e.g. ...' hints below the box or lighter 'Example:' text; never a bare value. (S16)
- **[Medium / accessibility / effort S]** Help icons are <i role="button" tabindex="0"> with only a (click) handler - no Enter/Space key handler in the template; each Yes/No group's <label for> points at a div, not a control; 155 extra tab stops in the all-open state.
  - Evidence: us-tax-ui/src/app/forms/form-business-income.component.ts:265, 390 (code reading; not tested with a keyboard)
  - Recommendation: Make help a real button, name the radio group with aria-labelledby, and take help icons out of the main tab order or reduce them to one per group. (S25)
- **[Medium / validation / effort S]** Save always works and reports what is missing ('Saved. Still to answer before the return can be computed: business 1: the principal business, the business code, the gross receipts, whether you materially participated') - good; but the required fields carry no mark on screen (only the gate has '*'), and the list does not jump to the field.
  - Evidence: us-tax-ui/src/app/forms/form-business-income.component.ts:947-961, 1031
  - Recommendation: Mark the four required answers, and make each item in the message a link to its field. (S18, S23)
- **[Low / consistency / effort S]** Vehicle date box shows 'YYYY-MM-DD'.
  - Evidence: tiles/forms/incomes_1/business-income-taxpayer.expanded.t3.png (y 519)
  - Recommendation: MM/DD/YYYY everywhere. (S15)
- **[Low / other / effort S]** Title is 'Business income (E2E)' - the person's name in brackets; the spouse copy reads 'Business income (spouse)' in lower case; the form number appears only in the sidebar label.
  - Evidence: tiles/forms/incomes_1/business-income-taxpayer.default.t1.png; screens/spouse/business-income-spouse.default.png
  - Recommendation: Standard page frame: 'Self-employment and business income', person's name on its own line, 'Schedule C' small. (S1)

## Proposed form

1. **Did you work for yourself?** - shown when: Always; skipped and stated as a fact when a Form 1099-NEC, 1099-K or statutory-employee W-2 is on file for this person
   - Did you earn money working for yourself in 2026 - freelance, gig work, or your own business?
   - _With statements on file: 'We found 2 Forms 1099-NEC ($18,400). They belong to a business - tell us about it.' Last year's businesses offered as 'Still running Acme Design in 2026? Yes / No'._
2. **Your businesses (list)** - shown when: Gate = Yes
   - One collapsed card per business: name, income, expenses, profit so far, Edit / Remove
   - Add another business
   - _Card title is what the user typed, never 'Business 1' once typed._
3. **About this business** - shown when: Editing a business
   - What does this business do?
   - Type of business (search, fills the 6-digit code)
   - Does it have its own name, employer ID number (EIN) or address? - Yes shows the three boxes
   - Which of your Forms 1099 belong to this business? (only with more than one business)
   - _Accounting method defaults to Cash, shown as 'Cash method - change'._
4. **Income** - shown when: After step 3
   - Income on your statements (read-only, each statement named)
   - Other income of this business not on a form
   - Refunds you gave customers
   - Other business income (for example interest on a business account)
   - _Running line: 'Income so far: $X'._
5. **Expenses** - shown when: After step 4
   - Common expenses, one list, amount right-aligned: Advertising; Supplies; Office expense; Contract labor; Commissions and fees; Insurance; Legal and professional; Rent; Repairs; Taxes and licenses; Travel; Meals (then: part that is 100% deductible; transportation-worker 80% question); Utilities
   - More expense types (closed): wages (and part not on W-2), employee benefits, pension plans, mortgage and other interest, depletion, energy-efficient buildings
   - Other expenses: description + amount rows
   - _Running line: 'Expenses so far: $Y. Profit so far: $Z'._
6. **Car, home and goods** - shown when: After step 5
   - Did you use a car or truck for this business? - Yes: vehicle rows (vehicle, date first used, business miles, of those July-December, commuting miles, other miles, parking, tolls, loan interest) then the four record-keeping Yes/No
   - Did you use part of your home only for this business? - Yes: simple $5 per square foot or actual costs
   - Does this business make or sell goods? - Yes: inventory and cost of goods
   - _Three Yes/No, each opening its own block; depreciation shown as a read-only total from Depreciable assets with a link._
7. **A few facts we must record** - shown when: After step 6
   - Did you work in this business regularly yourself in 2026?
   - Did you start or buy this business in 2026? (Yes: costs before you opened)
   - Did you pay any one contractor $2,000 or more in 2026? (Yes: did you or will you file the Forms 1099?)
   - Are you trying to make a profit from this work (not a hobby)?
   - _Four Yes/No, the only ones every business answers._
8. **Other / less common situations** - shown when: Closed disclosure at the end; auto-opened when a trigger exists
   - Statutory employee income (only with such a W-2)
   - Changed accounting method (Form 3115)
   - Money in the business that you cannot lose (at-risk limit) and losses carried over
   - Loss not allowed last year because you did not work in the business
   - Deduct small equipment in full
   - Health, law, consulting and similar service business
   - Business owned with your spouse
   - Ministry income; gambling business; income from outside the United States; community-property share
   - _Each item is one line with a Yes/No; follow-ups appear under it._

## Label rewrites

| Current | Proposed | Why |
|---|---|---|
| Did you run a business or practice a profession on your own in 2026? * | Did you earn money working for yourself in 2026 - freelance, gig work, or your own business? | 'practice a profession' is formal; gig workers do not think of themselves as a business. |
| Principal business or profession | What does this business do? | Plain question; the example stays as a hint. |
| Business code (6 digits) | Type of business (start typing to search) | Nobody knows the code; let the app find it. |
| Did you materially participate in this business (for example more than 500 hours in 2026)? | Did you work in this business regularly yourself in 2026? (Most owners who run their own business answer Yes.) | 'materially participate' is a legal term; the 500-hour test goes to help. |
| Did you make payments in 2026 that require filing Forms 1099 (for example $2,000 or more to a contractor)? | Did you pay any one contractor $2,000 or more in 2026? | States the test instead of naming the filing duty. |
| Gross receipts or sales | Total income of this business before expenses | 'Gross receipts' is accounting language. |
| Car and truck - leave blank for the mileage rate | Car and truck costs (only if you track actual costs; otherwise enter miles under Vehicle) | The instruction is easy to miss inside a label. |
| Net section 481(a) adjustment on Form 3115 (negative if it lowers income) | Adjustment from changing your accounting method (from Form 3115; use a minus sign if it lowers income) | Section number is not needed to answer. |
| Is all of your investment in this business at risk? | Could you personally lose all the money you put into this business? (Answer No only if part is protected, for example by a loan you are not liable for.) | 'at risk' is jargon; the common answer is Yes. |
| Write off items costing $2,500 or less at once instead of depreciating them (de minimis safe harbor)? | Deduct tools and equipment costing $2,500 or less each in full this year? | Plain; keeps the election's effect. |
| Is it a specified service business (health, law, accounting, consulting, financial services, performing arts, athletics and the like)? | Is the business in health, law, accounting, consulting, financial services, performing arts or athletics? | Drops the defined term; keeps the list. |
| Is it a qualified joint venture (only the two spouses own and run it, not through an LLC)? | Do you and your spouse own and run this business together, just the two of you, without an LLC? | Describes the situation, then the app names the choice. |
| Is this activity run to make a profit? | Are you trying to make a profit from this work (not a hobby)? | Clearer contrast. |
| Business miles driven July 1 - December 31, 2026 | Of those, miles driven from July 1 to December 31, 2026 | Makes clear it is a part of 'Business miles', not an extra amount. |
| Was the vehicle available for personal use off duty? | Could you also use this vehicle for personal trips? | 'off duty' is employment wording. |

## Notes and help

| Current | Action | Proposed |
|---|---|---|
| Tell us about each business you ran on your own in 2026 - its income, expenses, inventory, home office and vehicles. We figure the profit or loss on Schedule C (Profit or Loss From Business) and the self-employment tax. | shorten | Money you earned working for yourself in 2026, and what it cost you. We work out your profit and the self-employment tax. |
| Startup costs (before the business opened) go on Depreciable assets, under Amortization, with code 195 - up to $5,000 is deducted this year and the rest over 15 years. | move to help | Replace with a question here: 'Costs you paid before the business opened'. (Help explains the $5,000 / 15-year rule.) |
| A picked amount is added to the gross receipts above when the return is figured - don't include it in the amount typed. Amounts not picked are reported as other income on Schedule 1 line 8z. | shorten | Tick the ones that are income of this business. We add them for you - don't type them again. |
| Only if the space was used for part of the year or its size changed: add each period - count a month only if the space was used 15 days or more that month. | keep | Used the space for only part of the year, or changed its size? Add each period (count a month if used 15 days or more). |
| Assets entered on Depreciable assets for this business replace the depreciation typed here. | merge | Show the Depreciable assets total as a read-only line and hide the typed box when assets exist. |
| Help entries end with 'This is Schedule C line N.' and 'Source: 2026 Instructions for Schedule C ..., line N'. | shorten | Keep the plain explanation and an example; move the citation to one muted line. |

## Hide when not relevant

| What | Hide when | The app already knows from |
|---|---|---|
| 'Is this income from a Form W-2 with "Statutory employee" checked in box 13?' | No such Form W-2 is on file for this person | Statements: W-2 box 13 (the screen already loads statutory W-2s - utils/business-income-screen.ts) |
| 'Is this a commercial fishing business ...?' | Business code is not a fishing code | principalBusinessCode on this form (help says code 114110 counts as Yes) |
| Qualified joint venture question and share | Not filing jointly | Filing status (already applied in code: ctx.joint) |
| 'Community share of this business (%)' | Not married filing separately in a community property state | Filing status communityPropertyState (already applied) |
| 'Which Forms W-2G are from this business?' and the gambling question | No Form W-2G on file and business code is not a gambling code | Statements W-2G; business code |
| Ministry / Form 4361 question | Self-employment tax options says not a minister | se-tax-options isClergy |
| Passive-loss questions | Worked in the business regularly = Yes | materiallyParticipated on this form (already applied) |
| Form 3115 block, at-risk, de minimis, specified service, foreign income | Always, until opened under less common situations | none needed |
| The whole form in the sidebar | 'Self-employed' not ticked on Select tax scenarios and no 1099-NEC/1099-K on file | tax-scenarios-select; Statements |

## Ask once

| Question | Also asked on | Should live on |
|---|---|---|
| Loss carried over from last year because of the at-risk rules | Self-employment tax options ('Business (Schedule C) loss carried over because of the at-risk rules') | This form, per business; remove from Self-employment tax options |
| Depreciation and section 179 | Depreciable assets (Form 4562) | Depreciable assets; show its total here read-only |
| Is this income from your ministry, covered by an approved Form 4361? | Self-employment tax options ('Did the IRS approve your Form 4361 ...?') | Self-employment tax options (person-level fact); tag the business here only if more than one |
| Are you self-employed (running a business or farm, not as an employee)? | Other incomes | This form's gate; delete from Other incomes |
| Are you reporting interest earned in a business or self-employment activity? | Interest income | This form ('Other business income'); delete from Interest income |
| Home office square feet and method | Home office (Form 8829) | This form owns the choice; Form 8829 screen only for actual costs |

## Fill in for the user

| Field | From | How shown |
|---|---|---|
| Gross receipts | Forms 1099-NEC box 1, 1099-K, statutory W-2 box 1 (already done) | Read-only statement lines with a total; one extra box for income not on a form |
| Gate answer | Statements with this person's SSN (already done: 'Answered Yes because Forms 1099 ... show business income') | A sentence, not a pre-ticked radio |
| Business description, code, name, EIN, address, accounting method | Last year's Business income (already offered as 'Add the N businesses from 2025') | Offer per business with its name: 'Still running <name>?' |
| Business address | Address form | Default 'Same as home' |
| Accounting method | Default | 'Cash' pre-selected with a change link |
| Depreciation | Depreciable assets total for this business | Read-only line with link |

## Input speed

- Typical user: A freelancer or gig driver with one business, one or two Forms 1099-NEC, five expense types and one car (estimate).
- Today: About 12 typed fields and 22 clicks (all Yes/No in The business and Other questions are in view and invite an answer), one lookup of the business code outside the app, about 5 screens scrolled per business (estimate from the 4,300 px per business measured).
- After: About 10 typed fields, 8 clicks, no outside lookup, under 2 screens per step (estimate).
- Biggest saving: Not showing the 14 rare Yes/No questions and replacing the 6-digit code with a search.

## Quick wins

- Reorder groups: Income and Expenses before the legal Yes/No questions.
- Move the DOT-meals question directly under meals.
- Reword the 15 labels listed.
- Default accounting method to Cash.
- Fix the save message to use the person wording on the spouse copy.
- Drop the 'Home office' label under the HOME OFFICE heading; hide the VEHICLES heading until a vehicle exists or replace with the Yes/No.

## Bigger changes

- Stepped business editor with a collapsed summary card per business and running profit.
- Business-type search that fills the code.
- 'Other / less common situations' disclosure holding 14 questions.
- Statement amounts as read-only lines (S9).
- Common-first expense list with 'More expense types'.

## Questions for the owner

- May accounting method default to Cash (the user can change it), or must it stay unanswered?
- Is a business-type search (typed words to the IRS code list) acceptable instead of typing the code?
- Should each business be its own page (list + detail) rather than one long page?

## Possible defects

- Save warning 'business 1: ... whether you materially participated' uses 'you' on the spouse copy too (form-business-income.component.ts:956).
- 'Were these meals eaten under the Department of Transportation hours-of-service limits' is defined after 'Energy efficient commercial buildings', so it renders away from the meals box (lines 166-173).
- Help icons have (click) only - no keyboard activation seen in the template (lines 265, 390); not tested live.
- 'Home office' label repeats its group heading; the VEHICLES heading shows with no content but a button.

## Suggestions for the standard

- Add a rule for long amount lists (10+ money lines): single column, label left, amount right, common items first, 'more types' disclosure.
- Add a rule for placeholders: examples must read as examples ('e.g.'), never as a bare value.
- Add a rule for a per-item summary card with a running result for multi-item forms (business, rental, farm).
- Add a rule that a required answer inside an item is marked the same way as the gate.

## Tax wording to verify

- 'Did you work in this business regularly yourself' is looser than material participation (seven tests); the help must keep the tests and the label must not change who answers Yes.
- The $2,000 Forms 1099 threshold is the 2026 figure used on screen; keep it tied to reference data.
- 'Could you personally lose all the money you put in' paraphrases the at-risk rule (Form 6198); check against the Schedule C line 32 instructions before use.
- Defaulting accounting method to Cash is a presentation default only; Schedule C line F must still reflect the user's real method.
- The fishing answer drives Form 2210-F treatment; deriving it from the code must keep the user's ability to answer No.

## Not checked

- Statement-driven states (1099 rows, 1099-MISC / 1099-C / W-2G pick lists, filled-receipts note, carry-forward button) - from code, not seen; the test account has no such statements.
- Tiles 5 and 6 of the expanded capture (second business, same layout as the first) were not opened.
- Keyboard and screen-reader behaviour - code reading only.
- yamls/business-income-taxpayer.yaml was not compared field by field.
- Help texts: about 10 of roughly 110 entries read.

