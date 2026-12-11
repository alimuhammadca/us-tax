# Farm income averaging (Schedule J)

- Tab: taxpayer | Section: Incomes | Form id: `farm-income-averaging-taxpayer`
- Component: `C:/us-tax/us-tax-ui/src/app/forms/form-farm-income-averaging.component.ts:109`
- Purpose: If farming or fishing gave you an unusually good year, this lets part of that income be taxed at the rates of the three earlier years - we use it only if it lowers your tax.
- Who needs it: Only farmers and fishermen with farm or fishing income this year, and only useful when this year's tax rate is higher than in the three years before. Very rare (a few tens of thousands of returns nationally - estimate).
- Proposed name: **(none - reached from Farm)** - Check whether taxing part of this year's farm or fishing income at your 2023-2025 rates lowers your tax.
- Placement: merge with Farm income: an optional step at the end of the farm ('Spread a good year'), not a separate sidebar item for every user.

## Scores (1 poor - 5 good)

| Area | Score | Why |
|---|---|---|
| layout | 3 | Short and regular, gate in the first window; but three 298 px columns with 1-line, 3-line and 3-line labels in the same row, and year cards titled with a bare number. |
| language | 1 | Gate is the form's name as an imperative; labels such as '2023 taxable income, or the Schedule J line named in the help (line 5) - negative if the worksheet gives a loss' and 'Which worksheet figured your 2023 tax?' cannot be answered without the paper form and its instructions. |
| sections | 3 | One card for the amount and one per year is the right shape; titles need words. |
| flow | 2 | Asks the election before showing whether it helps; asks 'which worksheet' before the amounts that decide it. |
| speed | 2 | This year's farm profit and (when available) last year's figures are filled in - good. But a first-time user types up to 9 figures per year from three old returns, and the app cannot say whether averaging saves anything until compute. |
| relevance | 2 | Listed for every household; meaningful only with farm or fishing income on this return. The Form 2555 question is asked for each year of every user. |
| consistency | 3 | Shared list-driven kit; same deviations as siblings. |

## Today

A gate worded as an instruction, "Figure the tax with farm income averaging (Schedule J)? *", with a line under it: 'Farming or fishing income only - enter the farms on Farm income (Schedule F) first.' Yes opens four cards: 'The farm income to average (lines 2a-2c)' and one card per earlier year titled only '2023', '2024', '2025'. Each year asks filing status, taxable income, tax, 'Which worksheet figured your 2023 tax?' and whether Form 2555 was filed, with up to 8 more boxes on conditions. Labels are 20-30 words with Schedule J and Form 1040 line numbers. 2,240 px all-open.

| Section | Opens when | Questions | Remark |
|---|---|---|---|
| Farm income averaging | always | 1 | Gate; a pointer to Farm income. |
| The farm income to average (lines 2a-2c) | gate = Yes | 2 | Elected farm income, of that net capital gain; 1 conditional. Filled from the farm profit on the last computed return, with a note. |
| 2023 | gate = Yes | 5 | Up to 8 more depending on worksheet / Form 2555 / capital gain. |
| 2024 | gate = Yes | 5 | Same. |
| 2025 | gate = Yes | 5 | Same; can be filled from last year's return when done here. |

Counts: sections 5, questions default 1, questions all open 24, help icons 24, notes 2, words all open 350, height default px 856, height expanded px 2240, first question y px 384

## Findings

- **[High / language / effort S]** Gate: 'Figure the tax with farm income averaging (Schedule J)? *' - the user is asked to choose a tax method they have never heard of, with no hint of when it helps.
  - Evidence: farm-income-averaging-taxpayer.default.png; expanded tile 01
  - Recommendation: 'Was your farming or fishing income higher than usual in 2026? You may pay less by spreading part of it over 2023-2025 - want us to check?' State the cost: 'You will need your 2023, 2024 and 2025 tax returns.' (S5,S14,S20)
- **[High / relevance / effort M]** The form is in every user's Incomes list; it applies only when this return has farm or fishing income (Schedule F, a farm partnership, or fishing business).
  - Evidence: all sidebars; component template pointer 'enter the farms on Farm income (Schedule F) first'
  - Recommendation: List it only when Farm income has a farm with profit or a fishing business exists; better, offer it as a card at the end of Farm income: 'Your farm profit is $X. Check whether income averaging lowers your tax.' (S5,S7)
- **[High / language / effort M]** Labels carry two sources and a sign rule: '2023 taxable income, or the Schedule J line named in the help (line 5) - negative if the worksheet gives a loss'; '2023 tax from Form 1040 line 16 (section 1 tax), or the Schedule J line named in the help (line 19)'.
  - Evidence: tile 01; component :66-68
  - Recommendation: Ask first 'Did you use farm income averaging on your 2023 return?' No: 'Taxable income on your 2023 return (Form 1040 line 15)' and 'Tax (line 16)'. Yes: show the Schedule J lines instead. (S6,S11,S14)
- **[High / language / effort M]** 'Which worksheet figured your 2023 tax?' with options 'None (Tax Table or Tax Computation Worksheet)', 'Qualified Dividends and Capital Gain Tax Worksheet', 'Schedule D Tax Worksheet'.
  - Evidence: tile 01; component :44-48, :69
  - Recommendation: Ask what the user can see on the old return: 'Did your 2023 return have qualified dividends (line 3a) or a capital gain (line 7)?' and derive the worksheet; ask the Schedule D details only when needed. (S14,S20,S26)
- **[Low / sections / effort S]** Year cards are titled only '2023', '2024', '2025'; the first card is 'The farm income to average (lines 2a-2c)'.
  - Evidence: tile 01
  - Recommendation: 'From your 2023 tax return', etc.; 'How much farm income to spread'. (S14)
- **[High / speed / effort L]** The user cannot see whether averaging helps. The purpose text says 'we ... use it for the tax only when it is lower', but nothing on screen shows the comparison, and the whole entry may be for nothing.
  - Evidence: tile 01 (purpose text); component (no result)
  - Recommendation: After the three years are in, show 'Tax without averaging $X - with averaging $Y - you save $Z' (or 'No saving this year - nothing more to do'). (S13)
- **[Medium / prefill / effort L]** 2025 can be filled from last year's return 'figured here'; 2023 and 2024 are typed by hand even when those returns were prepared in the app or uploaded as 'Last year 1040'.
  - Evidence: component :334 (priorNote); personal 'prior-year-1040' upload
  - Recommendation: Fill every base year the app has; for the others accept an uploaded Form 1040 and read lines 15, 16, 3a and 7. (S9,S26)
- **[Medium / relevance / effort S]** 'Did you file Form 2555 (Foreign Earned Income) for 2023?' is asked in every year card.
  - Evidence: tile 01; component :70
  - Recommendation: Move to one question for all three years under less common: 'Did you exclude foreign earned income in any of these years?' (S6,S7)
- **[Medium / layout / effort M]** Row 1 of each year card has a 1-line label ('2023 filing status') beside two 3-line labels, so the select sits 34 px above the two money boxes; the select is white and bordered, the money boxes grey and borderless.
  - Evidence: tile 01
  - Recommendation: One column; short labels; one box style. (S2,S15,S16)
- **[Medium / language / effort S]** 'Elected farm income (line 2a)' / 'Of that, net capital gain (line 2b) - blank if none'; the fill note says 'Filled in with the farm profit on your last computed return (Schedule 1 line 6). You can elect less - check it.'
  - Evidence: tile 01; component :57-59, :280
  - Recommendation: 'How much of your 2026 farm profit do you want to spread? (up to $X - we suggest all of it)'; 'Of that, how much is gain from selling farm land or equipment held over a year?' (S14,S20)
- **[Low / validation / effort S]** Note under the worksheet select when line 2b has an amount: 'Line 2b has an amount, so this year's line uses the Schedule D Tax Worksheet with a third of lines 2b and 2c whatever the answer.'
  - Evidence: component template pointer-note
  - Recommendation: Remove; it explains the engine, not what to enter. (S21)
- **[Medium / flow / effort S]** The gate's pointer says 'enter the farms on Farm income (Schedule F) first' but the gate can be answered and the cards filled with no farm entered; nothing blocks or warns on this screen.
  - Evidence: component template; findings/incomes.md IN-11
  - Recommendation: With no farm or fishing income on the return, replace the form with one line and a link: 'This applies only with farming or fishing income. Add your farm first.' (S5,S7,S23)

## Proposed form

1. **Is it worth checking?** - shown when: only when the return has farm or fishing profit
   - Your 2026 farm profit is $X. Was it higher than in 2023-2025? Do you want us to check whether spreading it lowers your tax?
   - _No farm: one line and a link to Farm. Cost stated: three old returns needed._
2. **How much to spread** - shown when: Yes
   - How much of the profit to spread (prefilled with all of it)
   - Of that, long-term gain from selling farm property > part from depreciation on buildings
3. **From your 2025 return** - shown when: Yes
   - How did you file?
   - Taxable income (line 15)
   - Tax (line 16)
   - Did it have qualified dividends or a capital gain? > the amounts needed
   - Did you use income averaging that year? > the Schedule J lines instead
   - _Shown as filled and read-only when last year's return was done here._
4. **From your 2024 return** - shown when: Yes
   - same five questions
   - _Offer 'upload the return' to read the lines._
5. **From your 2023 return** - shown when: Yes
   - same five questions
6. **Result** - shown when: all three years complete
   - Tax without averaging $X - with averaging $Y - saving $Z. 'Use it' is automatic when lower.
7. **Less common** - shown when: closed disclosure
   - You excluded foreign earned income (Form 2555) in one of these years
   - Form 4952 lines 4e / 4g amounts in a base year
   - 28% rate gain or section 1250 gain in a base year

## Label rewrites

| Current | Proposed | Why |
|---|---|---|
| Farm income averaging (Schedule J) | Spread a good farm year (income averaging) | Says what it does. |
| Figure the tax with farm income averaging (Schedule J)? * | Do you want us to check whether spreading part of this year's farm or fishing income over 2023-2025 lowers your tax? | A question the user can answer. |
| Elected farm income (line 2a) | How much of your 2026 farm or fishing profit to spread | Plain. |
| Of that, net capital gain (line 2b) - blank if none | Of that, long-term gain from selling farm property | Plain. |
| Of that, unrecaptured section 1250 gain (line 2c) | Of that gain, the part from depreciation on farm buildings | Section number to help. |
| 2023 filing status | How did you file for 2023? | Question. |
| 2023 taxable income, or the Schedule J line named in the help (line 5) - negative if the worksheet gives a loss | Taxable income on your 2023 return (Form 1040, line 15) | One source per label; the Schedule J variant shown only if averaging was used that year. |
| 2023 tax from Form 1040 line 16 (section 1 tax), or the Schedule J line named in the help (line 19) | Tax on your 2023 return (Form 1040, line 16) | Same. |
| Which worksheet figured your 2023 tax? | Did your 2023 return have qualified dividends or a capital gain? | Observable fact. |
| 2023 net capital gain: the smaller of Schedule D lines 15 and 16 (or Form 1040 line 7 without Schedule D) | 2023 capital gain (Schedule D: the smaller of lines 15 and 16; no Schedule D: Form 1040 line 7) | Slightly shorter; unavoidable reference. |
| 2023 deductions you couldn't claim because they related to the excluded income | 2023 deductions lost because they belonged to the excluded foreign income | Plain. |

## Notes and help

| Current | Action | Proposed |
|---|---|---|
| Farm income averaging taxes part of this year's farming income at the tax rates of 2023, 2024 and 2025 instead of 2026. We figure Schedule J (Form 1040) and use it for the tax only when it is lower. You need your 2023, 2024 and 2025 returns. | keep | Good content. Shorten: 'After a good year, part of your farm or fishing income can be taxed at your 2023-2025 rates. We use it only if it lowers your tax. Have those three returns ready.' |
| Farming or fishing income only - enter the farms on Farm income (Schedule F) first. | keep | Becomes the hide rule; shown only when no farm is entered. |
| Filled in with the farm profit on your last computed return (Schedule 1 line 6). You can elect less - check it. | shorten | We filled in your farm profit of $X. You can spread less. |
| Line 2b has an amount, so this year's line uses the Schedule D Tax Worksheet with a third of lines 2b and 2c whatever the answer. | cut |  |

## Hide when not relevant

| What | Hide when | The app already knows from |
|---|---|---|
| Whole form | No farm (Schedule F) profit, no fishing business and no farm partnership income on this return | farm-income form, business-income (fishing activity code), Schedule K-1 statements; last computed return (already read for the fill note) |
| Form 2555 question per year | Until asked under less common | this form |
| Qualified dividends / capital gain / Form 4952 / 28% / 1250 boxes | No dividends or gain that year and no capital gain elected (already so) | this form |
| Schedule J line variants in labels | Averaging not used in that year | new question on this form; prior-year form in the app |

## Ask once

| Question | Also asked on | Should live on |
|---|---|---|
| 2025 filing status, taxable income, tax, qualified dividends, capital gain | Last year 1040 upload (Personal); Prior-year carryovers; last year's return in the app | Last year's return / upload; read here |
| This year's farm profit | Farm income (Schedule F) | Farm income; shown here |
| Whether Form 2555 was filed | Foreign income (this year) - earlier years asked only here | Here, once for all three years |

## Fill in for the user

| Field | From | How shown |
|---|---|---|
| How much to spread | Farm profit on the last computed return (already done) | Amount with 'your farm profit - change' |
| 2025 figures | Last year's return in the app (already done when available); Last year 1040 upload | Read-only with source |
| 2023 and 2024 figures | Earlier years' returns in the app, or an uploaded Form 1040 | Read-only with source; otherwise typed |

## Input speed

- Typical user: A farmer with a strong 2026, no capital gains, three plain earlier returns, first year in the app (estimate)
- Today: 1 gate click; 3 selects x 2 (status, worksheet), 3 Form 2555 'No' clicks, 6 amounts typed; reads six 25-word labels (estimate)
- After: 1 click; 3 status picks, 3 'No' on dividends / gains, 6 amounts; 2025 prefilled when available = 4 amounts (estimate)
- Biggest saving: Reading time: short labels with one line reference each, and a visible answer to 'does it help?'.

## Quick wins

- Reword the gate as a question with the 'three returns needed' cost.
- Title the year cards 'From your 2023 tax return'.
- Remove the engine note about line 2b.
- One Form 2555 question instead of three.

## Bigger changes

- Hide unless the return has farm or fishing profit; reach from Farm income.
- Replace 'which worksheet' with facts visible on the old return.
- Show the with / without comparison.
- Fill base years from stored or uploaded returns.

## Questions for the owner

- Should the app always run the averaging check silently when it has the three base years, and only ask the user when data is missing?
- Fishing income: is there an intake path for a fishing business that feeds this form (the gate text mentions fishing, the pointer names only Schedule F)?

## Possible defects

- The form can be completed with no farm entered; only a pointer says to enter farms first.
- The pointer and the note mention only Schedule F although the help line says 'Farming or fishing income'.

## Suggestions for the standard

- Add a rule for 'optional tax-saving choices': the app should offer them with the expected benefit and the cost to the user, never as a bare election question.
- Add a pattern for 'figures from an earlier return' (line reference in muted text after a plain label, prefill from stored / uploaded return).

## Tax wording to verify

- Elected farm income may include gain from selling farm property (not land) used in farming; 'long-term gain from selling farm property' must match the Schedule J instructions on what qualifies.
- Base-year taxable income can be negative and has special rules for NOL years; the plain label drops 'negative if the worksheet gives a loss' - it must stay available in help and the box must accept negatives.
- If averaging was used in a base year, the Schedule J lines of that year (not Form 1040 lines) must be used; the proposed extra question has to be mandatory.
- 'Use it only when lower' is the app's choice; Schedule J is an election the taxpayer makes by filing it - keep the user's Yes.

## Not checked

- Conditional capital-gain, Form 4952 and Form 2555 boxes: labels from code; only the Form 2555 pair was seen in the capture.
- Help texts (data/farm-income-averaging-help.ts) not read.
- Tile 02 (2024 and 2025 cards) spot-checked only.
- yamls/farm-income-averaging-taxpayer.yaml not compared field by field.

