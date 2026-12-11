# Farm income (Schedule F)

- Tab: taxpayer | Section: Incomes | Form id: `farm-income-taxpayer`
- Component: `C:/us-tax/us-tax-ui/src/app/forms/form-farm-income.component.ts:194`
- Spouse copy: `farm-income-spouse` - Same component; wording switches to 'your spouse' ("Did your spouse run a farm in 2026?"). The joint-ownership (qualified joint venture) questions are asked only on the family-head copy on a joint return. Default screenshot seen (screens/spouse/farm-income-spouse.default.png): identical layout.
- Purpose: Tell us what each farm you ran took in and spent this year, so we can work out the farm's profit or loss and the self-employment tax on it.
- Who needs it: Only people who ran a farm or ranch as their own business (not landlords paid a share of the crop - they use Farm rental). Rare: roughly 1 in 80 returns nationally (estimate), far fewer among ordinary wage earners.
- Proposed name: **Farm** - What your farm took in and spent in 2026 - we work out the profit and the tax on it.
- Placement: stay in Incomes, but only listed for households with a farm; group with Farm rental, Farm income averaging and Depreciable assets under one 'Farm' heading.

## Scores (1 poor - 5 good)

| Area | Score | Why |
|---|---|---|
| layout | 2 | First question is in the first window (y 384) but content is 993 px wide, three columns of 298 px for every money amount, ragged label heights, and a single farm is 4 screens of undivided boxes. |
| language | 3 | Gate and most expense names are the plain Schedule F words; but 'Activity code', 'CCC loans reported under election', 'materially participate', 'at risk', 'Amount (263A as negative)' and 'a hedging loss as negative' need a tax background. |
| sections | 3 | Five sub-groups per farm are sensible and consistently titled; but repeat-cards sit inside the farm card (card in card), and the 'At-risk rules' group mixes passive-loss questions. |
| flow | 3 | Farm facts > income > expenses follows Schedule F. But 4 rule questions (participation, foreign, two about Forms 1099) come before any money, and expenses are alphabetical rather than biggest-first. |
| speed | 2 | Statements fill blank lines and last year's farms carry over (good). Still 42 money boxes shown whether used or not, no way to pick only the lines that apply, no running profit. |
| relevance | 3 | Whole form is behind one gate and cash/accrual sets swap correctly. Inside a farm, rare lines (CCC loans, deferred crop insurance, conservation carryover, prepaid-supplies limit, weather livestock note) are shown to every farmer. |
| consistency | 3 | Uses the shared list-driven kit (same as Business income, Rental). Deviates from the target standard on width, Yes/No control, date format and nested cards like its siblings. |

## Today

The page opens with a card 'Farm income' holding one question, "Did you run a farm in 2026? *". Yes adds a card 'Farm 1' with five upper-case sub-groups (THE FARM, INCOME, EXPENSES, VEHICLES, AT-RISK RULES): 16 income money boxes, 26 expense money boxes, then repeat-cards for classes of livestock, vehicles and other expenses. Everything for a farm is on screen at once in three 298 px columns; one farm is about 3,300 px tall, and the two-farm capture is 7,143 px (8.8 screens). Nothing shows a running profit; only the car-and-truck mileage amount is calculated on screen.

| Section | Opens when | Questions | Remark |
|---|---|---|---|
| Farm income | always | 1 | Gate card. Also lists this person's farm statements (1099-PATR, 1099-G, 1099-C ...) when any are on file, and notes for last year's farms. |
| Farm 1 > The farm | Did you run a farm = Yes | 8 | Name of crop, activity code, cash/accrual, EIN, material participation, foreign income, two Form 1099 questions; plus community share (married filing separately in a community state) and 3 joint-venture questions (joint return). |
| Farm 1 > Income | accounting method = Cash (pre-selected) | 16 | 16 money boxes always shown; 3 more appear on amounts typed. An 'Income (accrual method)' set of 14 replaces it for Accrual. |
| Farm 1 > Class of livestock (repeat) | 'Add a class of livestock' button | 4 | Weather-forced sales; a 40-word note above it is shown to every farmer. |
| Farm 1 > Expenses | always inside a farm | 28 | 26 money boxes in alphabetical order, then prepaid supplies and a three-way question that starts 'Only if supplies prepaid in 2025 were over the 50% limit then:'. |
| Farm 1 > Vehicles (repeat) | 'Add a vehicle' button | 8 | 8 boxes per vehicle; the mileage amount is shown as a blue italic line. |
| Farm 1 > Other expense (repeat) | 'Add another expense' button | 2 | Label 'Amount (263A as negative)'. |
| Farm 1 > At-risk rules | always inside a farm | 1 | Up to 4 more on No / on not materially participating. |

Counts: sections 3, questions default 1, questions all open 137, help icons 115, notes 7, words all open 1050, height default px 856, height expanded px 7143, first question y px 384

## Findings

- **[High / layout / effort L]** One farm is a single card about 3,300 px tall with 60+ boxes; with two farms the page is 7,143 px. There is no way to collapse a farm or jump to a group.
  - Evidence: farm-income-taxpayer.expanded.png tiles 01-03; data/metrics farm-income-taxpayer.expanded.json (137 controls)
  - Recommendation: Show each farm as a collapsed summary line ('Farm 1 - Corn and soybeans - profit $12,400') that opens to its groups; groups open one at a time, with a small section list on the side while scrolling. (S4,S12,S13)
- **[High / relevance / effort M]** Every farmer sees 16 income boxes and 26 expense boxes, including 'CCC loans reported under election', 'CCC loans forfeited', 'Taxable CCC loans forfeited', 'Crop insurance deferred from 2025', 'Conservation expenses carried over from earlier years', 'Pension and profit-sharing plans (employees)'.
  - Evidence: form-farm-income.component.ts:84-108; tile 02
  - Recommendation: Open Income and Expenses with a tick-list ('Which of these did the farm have?') in plain words; show a money box only for ticked lines. Keep the 8-10 most common expenses pre-shown (feed, seed, fertilizer, fuel, repairs, supplies, taxes, insurance, utilities, hired labor). (S6,S7,S26)
- **[High / speed / effort M]** No running result. A farmer types 20-40 amounts and never sees income, expenses or profit until the return is computed.
  - Evidence: form-farm-income.component.ts (no total); tile 02-03
  - Recommendation: Show three live lines at the end of each farm: 'Income so far', 'Expenses so far', 'Profit or loss so far' (marked as before depreciation and limits). (S13)
- **[Medium / flow / effort S]** Before any money the farmer answers 'Did you materially participate in running the farm?', 'Is this farm's income from outside the United States?', 'Did the farm make payments in 2026 that require filing Forms 1099 ...?' and 'Did you file or will you file all required Forms 1099?'.
  - Evidence: form-farm-income.component.ts:136-139; tile 01
  - Recommendation: Keep name, kind of farming and cash/accrual first; move the four rule questions to a last group 'A few yes/no questions the IRS asks'. Default nothing. (S11)
- **[Medium / language / effort S]** 'Activity code' is a 943 px wide select with placeholder 'Select the code'; 'Principal crop or activity' sits next to it. The user must already know the IRS code list.
  - Evidence: tile 01; form-farm-income.component.ts:131-132
  - Recommendation: Ask one question 'What kind of farming is it?' as a list of plain kinds (grain, cattle, dairy, fruit and nuts ...); the code is stored silently and the crop name becomes the farm's title. (S14,S20,S26)
- **[Medium / language / effort S]** 'Accounting method: Cash / Accrual' has Cash pre-selected with no explanation; 'at risk', 'materially participate', 'qualified joint venture' and 'hedging loss' appear as bare terms.
  - Evidence: tile 01, 03; component :133, :136, :141, :171
  - Recommendation: Rewrite as plain questions with a one-line gloss (see label_rewrites). Keep Cash as the stated default: 'Most farms count income when paid (cash method). Change'. (S14,S17,S18,S20)
- **[Medium / language / effort S]** Labels carry bookkeeping instructions: 'Other income - a hedging loss as negative', 'Amount (263A as negative)', 'Car and truck (line 10): ... (business miles x 72.5 cents, those driven from July 1 x 76 cents, plus parking and tolls)'.
  - Evidence: component :107, :410, :385
  - Recommendation: Move sign rules and formulas to help; keep the label as the thing being asked. A rare uniform-capitalization adjustment belongs under 'less common'. (S14,S21)
- **[Medium / relevance / effort S]** A 40-word paragraph about weather-forced livestock sales and an 'Add a class of livestock' button show on every cash-method farm, including a corn farm.
  - Evidence: component :311-346; tile 02
  - Recommendation: Move to 'Less common situations' at the end of the farm as one question: 'Did drought, flood or other weather force you to sell more animals than usual, and do you want to report that income next year?'. (S6,S7)
- **[Medium / relevance / effort S]** 'Only if supplies prepaid in 2025 were over the 50% limit then: were they used or consumed in 2026?' (All of them / Part / None) is shown to every cash farmer.
  - Evidence: component :165-168; tile 03
  - Recommendation: Show only when last year's return in the app had supplies over the limit (the prior-year form is already read for carry-over); otherwise put it under 'less common'. (S6,S7,S8)
- **[Medium / sections / effort M]** Repeat-cards (Class of livestock, Vehicle, Other expense) are white cards inside the farm card; the 'Other expense' cards appear under the VEHICLES heading, not under EXPENSES.
  - Evidence: tile 02-03; component :352-416
  - Recommendation: Use one row pattern without a nested card: a compact table row per vehicle / other expense, 'Add' under it. Put 'Other expenses' directly after the expense list. (S10,S12)
- **[Medium / layout / effort M]** Money boxes are 298 px in three columns across 943 px; labels of 1 and 2 lines in the same row push boxes to different heights (rows 1, 2 and 4 of Income).
  - Evidence: tile 01-02; metrics control_widths 298x90
  - Recommendation: One reading column: label left, 160 px right-aligned money box on the same line (a ledger list), so 26 expenses read as a list like the paper Schedule F. (S2,S15)
- **[Medium / consistency / effort M]** Dates show 'YYYY-MM-DD' ('Date placed in service on the farm'); selects are white with a border while text and money boxes are grey with no border; Yes/No are round radios.
  - Evidence: tile 01, 03
  - Recommendation: Adopt the kit in the standard: MM/DD/YYYY, one bordered box style, segmented Yes/No. (S15,S16,S17)
- **[Medium / prefill / effort M]** Statements fill blank lines only when there is exactly one farm; the note reads 'Filled in from your statements: line 3a; line 4a. Check each, and enter the taxable part if it is less.' - line numbers, not names.
  - Evidence: component :630-634
  - Recommendation: Name the boxes filled and the statement ('Cooperative distributions $2,300 - from Form 1099-PATR, Midwest Co-op'). With several farms ask 'Which farm is this statement for?' on the statement line. (S9)
- **[Medium / validation / effort M]** Save reports 'Saved. Still to answer before the return can be computed: farm 1: the principal crop or activity, the activity code, whether you materially participated.' as one sentence in the banner at the top of a 4-screen page.
  - Evidence: component :719-732, :801
  - Recommendation: List each missing answer as a link that jumps to the field; mark the fields. Do not use the word 'computed'. (S20,S23,S24)
- **[Low / defect / effort S]** The 'still to answer' text is not person-aware: on the spouse copy it still says 'whether you materially participated'.
  - Evidence: component :727
  - Recommendation: Use the same who-wording as the labels. (S20)
- **[Low / relevance / effort S]** Expanded capture shows the amber warning 'With five or more vehicles used at the same time the standard mileage rate can't be used ...' only after Yes; but the question 'Did you use five or more vehicles on the farm at the same time?' appears as soon as one vehicle is added.
  - Evidence: component :162; tile 02-03
  - Recommendation: Ask it only when 5 or more vehicles are listed (the count is on screen). (S7,S26)
- **[Low / language / effort S]** Page title is 'Farm income (E2E)' with the person's first name in brackets; the section below repeats 'Farm income'; the purpose line says 'We figure the profit or loss on Schedule F (Profit or Loss From Farming) and the self-employment tax on it.'
  - Evidence: farm-income-taxpayer.default.png
  - Recommendation: Title 'Your farm', person's name as a small line, purpose in one plain sentence; drop the duplicate section title. (S1,S20)
- **[Medium / accessibility / effort M]** 115 help icons, one per box, each a tab stop at the right end of the label row; a keyboard user tabs through about 230 stops per farm pair. Placeholder '0.00' is the only hint of format and has low contrast.
  - Evidence: metrics help_icons 115; tile 02
  - Recommendation: Take help icons out of the tab order (reachable by a key from the field) or keep them only on the hard lines; add a $ prefix instead of a placeholder. (S22,S25)
- **[Low / other / effort S]** 'Remove' on a farm deletes about 60 answers after one confirm ('This will delete the data in this section and cannot be undone'); 'Clear' sits next to it in the same size.
  - Evidence: component :248-249, :671
  - Recommendation: Offer Undo after remove; separate Clear from Remove or drop Clear on item cards. (S24)

## Proposed form

1. **Do you have a farm?** - shown when: always (skipped with a line 'You told us about N farms last year' or 'A farm statement is on file' when the app knows)
   - Did you run a farm or ranch as your own business in 2026?
   - _Farm statements on file are listed here with their amounts. Last year's farms are offered as cards to keep or drop._
2. **Farm list** - shown when: Yes
   - One summary card per farm: name, profit so far, 'Edit', 'Remove'
   - Add a farm
   - _Only one farm is open at a time._
3. **About this farm** - shown when: a farm is opened
   - What does the farm mainly produce? (kind list; free text for the name)
   - How do you keep the books? (cash stated as the usual answer)
   - Employer ID number, if the farm has one (optional)
   - Joint return only: Do you and your spouse own and run it together?  > your share, did your spouse work in it
   - _Community-property share only when filing separately in a community-property state (from Filing status)._
4. **What the farm took in** - shown when: after step 3
   - Which of these did the farm have in 2026? (tick-list: sold animals or crops you raised; sold animals or goods you bought to resell; co-op payments; government farm payments; crop insurance; machine work for others; CCC loans; other)
   - For each ticked line: amount (and 'taxable part, if less')
   - Crop insurance ticked: Do you want to count it next year instead? > amount
   - Government payments ticked: how much was Conservation Reserve Program payments?
   - Canceled farm debts on Form 1099-C (only if any on file): which belong to this farm?
   - _Statement amounts are shown as 'from Form 1099-PATR - change'. Running line: Income so far._
5. **What the farm spent** - shown when: after step 4
   - Common costs shown as a ledger list: feed, seed and plants, fertilizer and lime, chemicals, fuel, repairs, supplies, utilities, insurance, taxes, wages paid, vet and breeding, rent, interest
   - More costs (tick to add): conservation, freight, storage, employee benefits, pension plans, custom hire, other costs not listed (name + amount rows)
   - Wages on the Forms W-2 you gave farm workers (only if wages paid > 0)
   - Of the costs above, how much was for supplies you will use next year? (cash method)
   - _Running lines: Expenses so far; Profit or loss so far. Depreciation is shown read-only from 'Equipment and buildings' with a link._
6. **Cars and trucks** - shown when: 'Did you use a car or truck for the farm?' = Yes
   - Per vehicle row: vehicle, date first used on the farm, farm miles in 2026, of those from July 1, commuting miles, other personal miles, parking and tolls
   - Or: type your actual car and truck costs instead
   - _Five-or-more question appears only with 5+ rows._
7. **A few yes/no questions the IRS asks** - shown when: after step 5
   - Did you work in the farm regularly during the year?
   - Did the farm pay anyone $2,000 or more for rent or services (so that Forms 1099 are required)? > Did you send them, or will you?
   - Could you personally lose all the money you put in?  > No: amount you could lose; loss held over from last year
   - Is the farm's income from outside the United States?
   - _Not-working-regularly opens: loss not allowed last year (prefilled from last year's return when done here)._
8. **Less common situations** - shown when: closed disclosure at the end of each farm
   - Weather forced you to sell more animals than usual (classes of animals)
   - Supplies prepaid last year were over the limit
   - Conservation costs carried over from earlier years
   - Uniform capitalization (section 263A) adjustment
   - Hedging loss

## Label rewrites

| Current | Proposed | Why |
|---|---|---|
| Did you run a farm in 2026? * | Did you run a farm or ranch as your own business in 2026? | Separates owners from landlords (Farm rental) and partners (Schedule K-1). |
| Principal crop or activity / Activity code | What does the farm mainly produce? (pick the closest kind) | One question instead of a name plus an IRS code. |
| Accounting method: Cash / Accrual | How do you keep the farm's books? - I count income when I am paid and costs when I pay them (most farms) / I count them when earned or owed (accrual) | Explains the two words. |
| Did you materially participate in running the farm? | Did you work in the farm regularly during the year (not only as an investor)? | IRS term moved to help; meaning kept. |
| Is all of your investment in this farm at risk? | Could you personally lose all the money you put into this farm? (Answer No only if part is protected, for example by a loan you are not liable for.) | 'At risk' is not understood. |
| CCC loans reported under election | Commodity Credit Corporation (CCC) loans you chose to count as income | Spell out and say what the election does. |
| Other income - a hedging loss as negative | Other farm income | Sign rule goes to help. |
| Amount (263A as negative) | Amount | Rare adjustment; move to less common. |
| Labor hired, less employment credits | Wages paid to farm workers | Plain; the credit reduction can be asked only if a credit is claimed. |
| Custom hire (machine work) | Paid to others for machine work (custom hire) | Reads as an expense. |
| Of these expenses, supplies prepaid for next year | Of the costs above, how much was for feed, seed or supplies you will use next year? | Says what 'prepaid' means. |
| Do you and your spouse own this farm together (the only owners) and choose to report it as a qualified joint venture? | Do you and your spouse own and run this farm together, just the two of you, and want to split it between you? | Term to help. |
| Business miles driven July 1 - December 31, 2026 | Of those, miles driven from July 1 on | Shorter; the rate change explained in help. |
| Add another expense | Add an expense that is not in the list | First click is not 'another'. |

## Notes and help

| Current | Action | Proposed |
|---|---|---|
| Tell us about each farm you ran in 2026 - its income and expenses. We figure the profit or loss on Schedule F (Profit or Loss From Farming) and the self-employment tax on it. | shorten | Enter what each farm took in and spent in 2026. We work out the profit and the tax on it. |
| If drought, flood or other weather made you sell more livestock than usual and you choose to report the income from the extra animals in 2027: add each class of animals sold (for example beef cattle). | move to help | Becomes the gate question of a less-common block; the detail goes to its help. |
| Add each car or truck used on the farm. Leave Car and truck blank to use the standard mileage rate; enter it to use the actual expenses. The vehicles are listed on Form 4562 Part V either way. | shorten | Add each car or truck used on the farm. We use the mileage rate unless you type your actual costs under 'Car and truck'. |
| A picked debt is added to the other income above when the return is figured - don't include it in the amount typed. Debts not picked are reported on Schedule 1 line 8c. | shorten | Ticked debts are added to this farm's income for you - do not type them again. |
| Car and truck (line 10): $X (business miles x 72.5 cents, those driven from July 1 x 76 cents, plus parking and tolls). | shorten | Car and truck, worked out from your miles: $X. How we got this |
| Filled in from your statements: line 3a; line 4a. Check each, and enter the taxable part if it is less. | keep | Rewrite with box names and statement names instead of line numbers. |

## Hide when not relevant

| What | Hide when | The app already knows from |
|---|---|---|
| Whole form (sidebar item) | No farm last year, no farm statement on file (1099-PATR, 1099-G farm payment), and 'farm' not ticked on Select tax scenarios | prior-year form (getPriorYearForm), statements list (loadOwnFarmStatements), tax-scenarios-select |
| Joint-ownership (qualified joint venture) questions | Filing status is not married filing jointly | filing-status form (already read: ctx.qjv) |
| Community share of this farm (%) | Not married filing separately in a community-property state | filing-status (already read: ctx.communityMfs) |
| Which Form 1099-C canceled debts are debts of this farm? | No Form 1099-C on file | statements (already done: own.cancelledDebts) |
| Supplies prepaid last year over the 50% limit | Last year's Farm income in the app shows no prepaid supplies over the limit | prior-year farm-income form / last computed return |
| Weather livestock block and its note | Farm kind has no livestock, or until asked for under less common | kind of farming chosen on this form |
| Five or more vehicles question | Fewer than 5 vehicle rows | this form |
| Loss not allowed last year / passive deduction question | Worked in the farm regularly = Yes (already so) and prior-year return shows none | this form; prior-year computed return |

## Ask once

| Question | Also asked on | Should live on |
|---|---|---|
| Depreciation and section 179 (an expense box here) | Depreciable assets (Form 4562), which replaces the typed amount | Depreciable assets; show read-only here with a link |
| Vehicle, date placed in service, business / commuting / personal miles | Depreciable assets > Vehicles and listed property (same vehicle, same miles) | One vehicle record shared by both screens |
| Whether the person got Social Security benefits when CRP payments were made | Self-employment tax options (a pointer note sends the user there) | Ask here, next to the CRP amount, only when CRP > 0 |
| Self-employment / farm yes-no | Select tax scenarios; Other incomes asks self-employment again (earlier finding IN-5) | Select tax scenarios or this gate, once |

## Fill in for the user

| Field | From | How shown |
|---|---|---|
| Cooperative distributions, agricultural program payments, crop insurance, CCC loans | Forms 1099-PATR and 1099-G on file (already filled when there is one farm) | Amount with 'from Form 1099-PATR, <payer>' and a 'change' link |
| Farm name, kind, EIN, accounting method, rule answers | Last year's Farm income (already carried over) | Kept as answered, with 'same as last year - change' |
| Depreciation | Depreciable assets for this farm | Read-only total with a link |
| Loss carried over under the at-risk rules; passive loss not allowed last year | Last year's computed return when prepared here | Amount with source; editable via 'change' |

## Input speed

- Typical user: A single-farm cash-method grain farmer with 2 statements and one pickup (estimate)
- Today: About 30 amounts typed, 6 yes/no, 1 code picked from a list, 8 vehicle boxes; about 4 screens scrolled past 42 money boxes of which roughly half stay empty (estimate)
- After: Same 30 amounts minus 2-4 filled from statements, 4 yes/no, kind picked from 10 plain choices; under 2 screens visible at any time (estimate)
- Biggest saving: Not having to read and skip the 20 or so lines that do not apply, and seeing the profit while typing.

## Quick wins

- Move the four rule questions below the money.
- Rename 'Activity code' and drop 'Select the code'.
- Take '263A as negative' and 'a hedging loss as negative' out of labels.
- Ask the five-vehicle question only with 5+ vehicles.
- Fix 'whether you materially participated' on the spouse copy.
- Put 'Other expense' cards under Expenses, not under Vehicles.

## Bigger changes

- Collapsed farm cards with one group open at a time and running income / expenses / profit.
- Tick-list first, then only the ticked lines.
- Ledger layout (label left, 160 px amount right) in a reading column.
- One shared vehicle record with Depreciable assets.

## Questions for the owner

- May the app hide Schedule F lines the user did not tick, or must every line stay visible because some farmers copy from a prepared Schedule F line by line? (A 'show all lines' switch would serve both.)
- Should the farm, its equipment (Form 4562), its sales and Schedule J become one 'Farm' area in the sidebar?

## Possible defects

- Spouse copy: 'Still to answer ... whether you materially participated' is not reworded for the spouse (component :727).
- The 'Other expense' cards render under the VEHICLES sub-heading (component :392 follows the Vehicles block), so an accounting fee looks like a vehicle item.
- Statement amounts fill only when there is exactly one farm; with two farms nothing is filled and only a note says to enter them by hand (component :631) - may be intended.

## Suggestions for the standard

- Add a 'ledger list' pattern for long runs of money lines (label left, amount right, total at the bottom) - S15 only covers single fields.
- Add a rule for tick-list-then-amounts ('which of these apply?') as the standard way to shorten schedules with 15+ lines.
- Say whether help icons are tab stops (S25).

## Tax wording to verify

- 'Work in the farm regularly' is a simplification of material participation (seven tests); help must carry the tests, and the retired-farmer rule.
- 'Could you personally lose all the money you put in' paraphrases the at-risk question (Schedule F line 36a/36b); nonrecourse loans and stop-loss agreements must be in help.
- Splitting a jointly run farm between spouses is an election with conditions (only owners, both materially participate, joint return); keep the conditions on screen.
- Hiding unticked lines must not drop a statement amount that the IRS matches (1099-PATR, 1099-G).

## Not checked

- Accrual-method view (from code, not seen in a screenshot).
- Statement list, carry-over notes and the Form 1099-C picker (from code, not seen: the test account had none).
- Help modal texts (data/farm-income-help.ts) were not read one by one.
- yamls/farm-income-taxpayer.yaml not compared field by field.
- Keyboard order and screen-reader output were not tested live.
- Tiles 04-06 (Farm 2) only spot-checked: they repeat Farm 1.

