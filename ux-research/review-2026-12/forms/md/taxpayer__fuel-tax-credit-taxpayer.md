# Fuel tax credit (Form 4136)

- Tab: taxpayer | Section: Deductions | Form id: `fuel-tax-credit-taxpayer`
- Component: `us-tax-ui/src/app/forms/form-fuel-tax-credit.component.ts:98 (template) ; help in data/fuel-tax-credit-help.ts`
- Spouse copy: `fuel-tax-credit-spouse` - On a joint return the spouse copy is only a pointer ('On a joint return the fuel tax credit is claimed once, for both of you, on Fuel tax credit (<name>).') - from code. In the captured household (not a joint return) the spouse copy is the full form reworded to 'your spouse' (seen: screens/spouse/fuel-tax-credit-spouse.default.png). Note the rule differs from Premium tax credit, whose spouse copy shows a 'joint return' pointer whenever the return is not separate - two sibling screens decide 'joint' differently.
- Purpose: Gets back the federal fuel tax you paid on fuel that was not used on public roads - for example in farm machinery or off-road business equipment, or kerosene you burned to heat your home.
- Who needs it: Rare: farmers, owners of off-road business equipment (construction, landscaping, boats, aviation), and households that heat with undyed kerosene. Ordinary drivers, commuters and ride-share drivers do not qualify - the most likely visitors.
- Proposed name: **Fuel tax refund (farm, off-road, home kerosene)** - Get back the federal tax on fuel used on a farm, in off-road business equipment, or as kerosene to heat your home.
- Placement: stay, but under a 'Less common credits' group with a name that says who it is for; link to it from Farm income and Business income.

## Scores (1 poor - 5 good)

| Area | Score | Why |
|---|---|---|
| layout | 2 | Closed it fits a window; open on the home path, 1,893 px of which about 700 px are five empty boxes 48 px apart; full-width; result as unstyled text. |
| language | 2 | The gate and subtitle are among the plainest in the section. The rest is the form: 'Nontaxable use taxed at $.244 - $.243 a gallon', 'Type of use', 'LUST tax on aviation fuels used in foreign trade', 'Principal business activity code', '(not from a blocked pump)', 'visible evidence of dye', 'registered ultimate vendors'. |
| sections | 2 | Sections are the form's fuel lines, shown whether or not that fuel was used; two sections share the title 'The credit'; empty sections render. |
| flow | 3 | Good: applicability first, then the short home path split from the business path. Weak: the business path never asks which fuels were used before listing all 35 lines. |
| speed | 2 | Home path: 2 typed numbers but 3 chained questions and a long scroll past empty boxes. Business path: business name, EIN and activity code retyped; the user must find their line among 35. |
| relevance | 3 | Properly gated, and the subtitle warns drivers off. But the home path shows six irrelevant sections and a dye question, and the business facts are not taken from the business on file. |
| consistency | 2 | Toolbar buttons as activity tabs, bold 'line-title' paragraphs as sub-headings, a result in 16 px black text, a section without Clear, dye note with a different class - several one-off patterns. |

## Today

The page opens with a clear 3-line subtitle (it even says that car fuel for personal use, commuting or ride sharing doesn't qualify) and a box called 'The credit' with a well-worded gate that gives three examples. A Yes chains two more yes/no (only kerosene at home? a qualifying business?). The home-kerosene path then shows seven fuel boxes of which five are empty shells - a title and a Clear pill and nothing else ('Gasoline (line 1)', 'Aviation gasoline (line 2)', 'Kerosene used in aviation (line 5)', 'Alternative fuel (line 11)', 'Diesel-water fuel emulsion (line 14)') - one asks an irrelevant question about dyed diesel, and one holds the two boxes actually needed (gallons, actual fuel cost). The business path (from code) adds a 'The business (Part I)' box of seven fields and then every line of every fuel - 35 lines, each with gallons, cost and often a numbered 'Type of use' dropdown. The page ends with a result in plain black text ('Fuel tax credit: $0.00 - Form 4136 line 17, on Schedule 3 line 12.') and a grey note listing form lines that are 'Not prepared here'.

| Section | Opens when | Questions | Remark |
|---|---|---|---|
| The credit | always | 3 | 'Did you pay federal tax on fuel used in 2026 in a way that isn't taxed (for example on a farm, in off-road business equipment, or kerosene to heat a home)?' -> 'Is the only claim for undyed kerosene you bought (not from a blocked pump) and used at home for heating, lighting or cooking?' -> 'Did you own or operate a business that used the fuel in a qualifying way?'. Good chain; the title is empty of meaning. |
| The business (Part I) | business path (from code, not seen) | 7 | 'Number of qualifying business activities', business name, EIN, 'Principal business activity code', equipment make / model / type. With more than one activity a row of toolbar buttons acts as tabs - a pattern used nowhere else. Name, EIN and activity code are already on Business income / Farm income. |
| Gasoline (line 1) ... Diesel-water fuel emulsion (line 14) - seven fuel sections | home or business path | 70 | Business path: 35 lines (1a-1d, 2a-2d, 3a-3e, 4a-4f, 5a-5e, 11a-11h, 14a-14b), each 'Gallons' + 'Actual fuel cost', 13 of them also 'Type of use'. Home path: only line 4a has fields; the other six boxes still render (five empty, one with the diesel dye question). |
| The credit (line 17) | home or business path | 0 | Result sentence and the 'Not prepared here: lines 6-8, 13, 15 and 16 ...' note. Second section on the page called 'The credit'. |

Counts: sections 9, questions default 1, questions all open 5, help icons 6, notes 4, words all open 240, height default px 856, height expanded px 1893, first question y px 383

## Findings

- **[High / defect / effort S]** On the home-kerosene path five sections are empty shells - a title and a 'Clear' pill with nothing to clear: 'Gasoline (line 1)', 'Aviation gasoline (line 2)', 'Kerosene used in aviation (line 5)', 'Alternative fuel (line 11)', 'Diesel-water fuel emulsion (line 14)'. Together with gaps they add about 700 px between the question and the result.
  - Evidence: screens/deductions/fuel-tax-credit-taxpayer.expanded.png t0 (y 607-805) and t1 (y 48-372); us-tax-ui/src/app/forms/form-fuel-tax-credit.component.ts:194-236 (sections loop over all fuels; linesOf() returns only line 4a at home, :369-371)
  - Recommendation: On the home path show one section only: 'Kerosene you used at home' with gallons and cost. In general never render a section with no fields. (S6 S7 S10)
- **[High / defect / effort S]** On the home-kerosene path the 'Undyed diesel fuel (line 3)' box still asks 'Did any of this diesel fuel contain visible evidence of dye?' - there is no diesel on this path - and a Yes shows 'Attach an explanation to the return.'
  - Evidence: screens/deductions/fuel-tax-credit-taxpayer.expanded.png t0 (y 855-1020); us-tax-ui/src/app/forms/form-fuel-tax-credit.component.ts:199-205 (condition f.n === 3 has no '!home')
  - Recommendation: Hide the diesel section and its question on the home path. (S7)
- **[High / speed / effort M]** The business path lists every line of every fuel: 35 lines, about 70-85 inputs, with titles like '1a. Off-highway business use - $.183 a gallon, type of use 2'. Most claimants use one or two (farm gasoline or diesel).
  - Evidence: us-tax-ui/src/app/forms/form-fuel-tax-credit.component.ts:30-72 (LINES, FUELS), :206-235 (from code, not seen)
  - Recommendation: Ask first 'Which fuels did you use?' (tick list: gasoline, diesel, kerosene, aviation fuel, propane / natural gas, other) and 'What for?' (farm, off-road equipment, other); show only the matching lines. (S6 S11 S26)
- **[Medium / prefill / effort M]** 'The business (Part I)' asks for 'Business name (if any)', 'EIN (if any)' and 'Principal business activity code' - all three are on Business income (Schedule C) / Farm income (Schedule F) when the business is entered there. 'Number of qualifying business activities' is a number box that then creates toolbar buttons to switch between activities.
  - Evidence: us-tax-ui/src/app/forms/form-fuel-tax-credit.component.ts:131-191, :146-155
  - Recommendation: Pick the business from the ones on the return (as the own-business credit screens do) and show its name, EIN and code read-only; one card per business instead of a count box plus tab buttons. (S8 S12 S26)
- **[Medium / language / effort M]** Line titles repeat the form's wording and contradict themselves to a lay reader: '4a. Nontaxable use taxed at $.244 - $.243 a gallon' (two rates in one title), '2d. LUST tax on aviation fuels used in foreign trade', '5c. Nontaxable use (other than by a state or local government) taxed at $.244'. 'Type of use' is a dropdown of numbered codes.
  - Evidence: screens/deductions/fuel-tax-credit-taxpayer.expanded.png t0 (y 1135); us-tax-ui/src/app/forms/form-fuel-tax-credit.component.ts:31-66, :207
  - Recommendation: Plain row names by purpose ('Used on a farm', 'Used in off-road equipment', 'Exported'), credit rate shown as feedback ('24.3 cents a gallon back'), type of use as words; line ids in help. (S14 S20)
- **[Medium / language / effort S]** The second gate carries three conditions in brackets: 'Is the only claim for undyed kerosene you bought (not from a blocked pump) and used at home for heating, lighting or cooking?'. The closing note is written for a preparer: 'Not prepared here: lines 6-8, 13, 15 and 16 (claims by registered ultimate vendors, credit card issuers, emulsion blenders and exporters of dyed fuels, each with an IRS registration number) and the reduced bus rate (type of use 5) on lines 11 and 14.'
  - Evidence: screens/deductions/fuel-tax-credit-taxpayer.expanded.png t0 (y 483), t1 (y 523-541); us-tax-ui/src/app/forms/form-fuel-tax-credit.component.ts:249-253, :353-355
  - Recommendation: Gate 2: 'Is this only for kerosene you burned at home (heating, lighting or cooking)?' with the pump rule in help. Replace the note with one line: 'Fuel sellers and blenders with an IRS registration number can't use this screen.' under 'Less common'. (S20 S21)
- **[Low / sections / effort S]** Two sections are both called 'The credit' - the gate box at the top and 'The credit (line 17)' at the bottom; the first title tells the user nothing.
  - Evidence: screens/deductions/fuel-tax-credit-taxpayer.expanded.png t0 (y 372), t1 (y 451)
  - Recommendation: Top: no title needed (the question is the page's first line) or 'Does this apply to you?'. Bottom: 'Your fuel tax credit'. (S10 S14)
- **[Low / other / effort S]** The result line is plain 16 px black text ending in form references: 'Fuel tax credit: $0.00 - Form 4136 line 17, on Schedule 3 line 12.' Per-line feedback 'Credit: $12.34' appears only after gallons are typed (good).
  - Evidence: screens/deductions/fuel-tax-credit-taxpayer.expanded.png t1 (y 488); findings/visual_deductions.md VD-6
  - Recommendation: Keep the idea, restyle as the shared result line: 'Your fuel tax credit so far: $48.60' with the form reference in muted text. (S13 S14)
- **[Medium / flow / effort M]** A Yes to the dye question says 'Attach an explanation to the return.' but the app offers no place to write or attach one. A No to the business question ends in 'Without a qualifying business the credit can't be claimed, and Form 4136 isn't filed.' with the earlier Yes answers left standing.
  - Evidence: us-tax-ui/src/app/forms/form-fuel-tax-credit.component.ts:124-126, :202-204
  - Recommendation: Give the explanation a text box here (it has to travel with the return), or say exactly what the user must do. After the dead end offer 'Change my first answer to No'. (S23 S24)
- **[Low / language / effort S]** 'Actual fuel cost' is a new 2026 column the user must find in their own records; the label gives no hint of what to include, and it sits beside 'Gallons' at the same 298 px width.
  - Evidence: screens/deductions/fuel-tax-credit-taxpayer.expanded.png t0 (y 1160-1215); us-tax-ui/src/app/data/fuel-tax-credit-help.ts:109
  - Recommendation: Label 'What you paid for this fuel in 2026 (from your receipts)'; gallons box narrower than the money box. (S14 S15)
- **[Medium / relevance / effort S]** The sidebar item sits in the Deductions list with a car icon; the most likely visitors are drivers who cannot claim. The subtitle handles it well ('Fuel used in a car for personal use, commuting or ride sharing doesn't qualify.') but only after the click.
  - Evidence: screens/deductions/fuel-tax-credit-taxpayer.default.png (sidebar)
  - Recommendation: Rename so the menu already says who it is for: 'Fuel tax refund (farm, off-road equipment, home kerosene)'; move under 'Less common credits'. (S7 S14)
- **[Low / validation / effort S]** Untouched, Save reports 'Saved. Still to answer: whether there is a fuel tax credit.' After a Yes the list uses form terms: 'the principal business activity code; the equipment that used most of the fuel; the type of use on line 1c; the actual fuel cost on line 4a'.
  - Evidence: us-tax-ui/src/app/forms/form-fuel-tax-credit.component.ts:585-610, :637
  - Recommendation: No reminder for an untouched optional gate; name fields as on screen and link to them. (S23)
- **[Medium / consistency / effort M]** Spouse-copy rule differs from the sibling Premium tax credit screen: here the pointer shows only on a joint return; there it shows whenever the return is not separate. In the same test household the Premium spouse copy says 'On a joint return ... nothing is entered here' while this one shows the full form.
  - Evidence: screens/spouse/fuel-tax-credit-spouse.default.png vs screens/spouse/premium-tax-credit-spouse.default.png; us-tax-ui/src/app/forms/form-fuel-tax-credit.component.ts:107-112
  - Recommendation: One shared rule for 'is there a separate spouse return?' used by every spouse copy. (S8)

## Proposed form

1. **Does this apply to you?** - shown when: always; the only thing shown at first
   - In 2026, did you buy fuel for a farm, for off-road business equipment, or kerosene to heat your home? (Yes / No) - pre-suggested Yes with the reason when a farm (Schedule F) is on the return
   - -> What was it for? (choose all) [ ] Kerosene burned at home  [ ] My farm  [ ] My business's off-road equipment, boat or aircraft  [ ] Something else
   - _One multi-choice replaces the two chained yes/no. 'Something else' alone -> 'This credit needs a farm, a business or home kerosene.' with 'change my answer'._
2. **Kerosene at home** - shown when: 'Kerosene burned at home' ticked
   - Gallons of kerosene you bought in 2026 and burned at home
   - What you paid for it ($)
   - (feedback) You get back 24.3 cents a gallon: $48.60
   - _No other fuel sections on this path._
3. **Fuel used in your business or farm** - shown when: 'My farm' or 'My business' ticked; one card per business / farm picked from the return
   - (read-only) Business: Ruiz Farms - EIN 12-3456789 - code 111100 (from Farm income - change)
   - The machine that used most of the fuel: make, model, what it is
   - Which fuels? (tick list: gasoline, diesel, kerosene, aviation fuel, propane / natural gas, other)
   - -> for each ticked fuel, rows named by purpose (Used on the farm / Off-road business use / Exported / Other): gallons, what you paid, and 'what for?' only where the form needs it
   - -> (diesel or kerosene ticked) Was any of it dyed? -> explain (text box)
   - Add another business
   - _Per-row feedback 'Credit: $x'._
4. **Your fuel tax credit** - shown when: any amount entered
   - (read-only) Your fuel tax credit so far: $x (by business when more than one)
   - _Muted: 'Form 4136'. Sticky footer Back / Save / Save and continue._

## Label rewrites

| Current | Proposed | Why |
|---|---|---|
| The credit (first section title) | (no title) or 'Does this apply to you?' | Meaningless title. |
| Did you pay federal tax on fuel used in 2026 in a way that isn't taxed (for example on a farm, in off-road business equipment, or kerosene to heat a home)? | In 2026, did you buy fuel for a farm, for off-road business equipment, or kerosene to heat your home? (Fuel for driving on roads doesn't count.) | Keep the good examples; drop 'in a way that isn't taxed'. |
| Is the only claim for undyed kerosene you bought (not from a blocked pump) and used at home for heating, lighting or cooking? | Is this only for kerosene you burned at home for heating, lighting or cooking? | Pump rule to help. |
| Did you own or operate a business that used the fuel in a qualifying way? | Did you use the fuel in your own business or farm? | 'Qualifying way' is circular. |
| Number of qualifying business activities | (remove - one card per business, 'Add another business') | A count box that builds tabs. |
| Principal business activity code | (read-only from the business on file) Business code | Already known. |
| Equipment that used most of the fuel: make / Model / Type of equipment | The machine that used most of the fuel: Make - Model - What it is (for example tractor) | Same content, reads as one question. |
| 4a. Nontaxable use taxed at $.244 - $.243 a gallon | Kerosene used at home (you get back 24.3 cents a gallon) | Two rates in one title. |
| Type of use | What was it used for? | Words instead of the form's column name; options as words, not numbers. |
| Actual fuel cost | What you paid for this fuel in 2026 | Plain. |
| Did any of this diesel fuel contain visible evidence of dye? | Was any of this diesel dyed (red)? | Plain; show only with diesel lines. |
| The credit (line 17) / Fuel tax credit: $0.00 - Form 4136 line 17, on Schedule 3 line 12. | Your fuel tax credit: $0.00 | Form lines to muted text. |

## Notes and help

| Current | Action | Proposed |
|---|---|---|
| A credit for the federal excise tax you paid on gasoline, diesel fuel, kerosene or an alternative fuel used in 2026 where that tax doesn't apply - for example fuel used on a farm or in off-road business equipment, or kerosene used to heat your home. Fuel used in a car ... | shorten | Get back the federal tax on fuel you used on a farm, in off-road business equipment, or as kerosene to heat your home. Fuel for driving - including commuting and ride sharing - doesn't qualify. |
| Without a qualifying business the credit can't be claimed, and Form 4136 isn't filed. | shorten | Without a business or farm that used the fuel, there is no credit - nothing more to enter. |
| Attach an explanation to the return. | merge | Replace with a text box: 'Explain how dyed fuel came to be in this claim (the IRS asks for this).' |
| Each business activity gets its own Schedule A (Form 4136), and Form 4136 adds them up. Choose an activity, then enter its business, its equipment and the fuel it used. | cut | Not needed with one card per business. |
| Not prepared here: lines 6-8, 13, 15 and 16 (claims by registered ultimate vendors, credit card issuers, emulsion blenders and exporters of dyed fuels, each with an IRS registration number) and the reduced bus rate (type of use 5) on lines 11 and 14. | move to help | Under 'Less common': 'Fuel sellers, card issuers and blenders registered with the IRS, and intercity bus operators, can't use this screen.' |
| Help 'Type of use (column (a))' and 'Actual fuel cost (column (d))' | shorten | Drop the column letters from titles; lead with what to type and where to find it. |

## Hide when not relevant

| What | Hide when | The app already knows from |
|---|---|---|
| Six of the seven fuel sections and the diesel dye question | the home-kerosene path is chosen | this form's answer homeKeroseneOnly |
| Fuel sections for fuels not used (business path) | the fuel is not ticked in 'Which fuels?' | new answer on this form; today all 35 lines show |
| 'The business (Part I)' name / EIN / activity-code boxes | the business or farm is on the return - show read-only | business-income-* / farm-income-* forms |
| Aviation, alternative-fuel and emulsion lines; 'LUST tax' lines; 'Not prepared here' note | always, until 'aviation fuel' / 'other' is ticked | new answer on this form |
| Spouse copy questions | joint return - done today (pointer shown) | filing-status |

## Ask once

| Question | Also asked on | Should live on |
|---|---|---|
| Business name, EIN, principal business activity code | Business income (Schedule C) and Farm income (Schedule F) | The business / farm screens |
| Is there a farm / business at all | Farm income, Business income | Those screens; used here to pre-suggest the gate |

## Fill in for the user

| Field | From | How shown |
|---|---|---|
| Gate | a Schedule F farm on the return | Suggested, not forced: 'You have a farm on this return - farm fuel often qualifies.' |
| Business identity (name, EIN, code) | business-income-* / farm-income-* | Read-only line with a change link |
| Type of use | the row's purpose (farm = 1, off-highway business = 2, export = 3 are printed on the form) | Not asked where the form prints it (done today for printed types) |

## Input speed

- Typical user: A household that heats with kerosene (2 numbers), or a small farmer with gasoline and diesel for machinery.
- Today: Estimate. Home: 3 yes/no clicks, scroll about 1.5 windows past empty boxes, 2 typed numbers, 1 irrelevant dye question visible, Save. Farmer: 3 clicks, 7 typed business fields, find 2-3 lines among 35, 2-3 fields each, about 14 typed fields over 4+ windows.
- After: Estimate. Home: 2 clicks, 2 typed numbers, one window. Farmer: 2 clicks, business prefilled, 3 equipment fields, tick 2 fuels, about 6 typed fields.
- Biggest saving: Showing only the fuels that were used, and reusing the business already on the return.

## Quick wins

- Do not render fuel sections with no lines (home path) and hide the diesel dye question there.
- Rename both 'The credit' sections.
- Restyle the result line and drop the form lines from it.
- Shorten the 'Not prepared here' note and move it to help.
- Stop the 'still to answer' message on an untouched screen.

## Bigger changes

- 'Which fuels did you use?' pick before any line is shown.
- Business cards picked from the return in place of the count box and tab buttons.
- A text box for the dyed-fuel explanation.

## Questions for the owner

- How should the 'explanation' for dyed diesel or kerosene be collected - a text box on this screen that prints with the return? Today the screen only says 'Attach an explanation to the return.'
- May the business details (name, EIN, activity code) be taken from Business income / Farm income instead of typed again?
- Rename the menu item so drivers know it is not for them?

## Possible defects

- Home-kerosene path renders five empty sections with a Clear button each (us-tax-ui/src/app/forms/form-fuel-tax-credit.component.ts:194-198; seen in the expanded capture).
- Home-kerosene path shows the diesel dye question and its 'Attach an explanation' note (us-tax-ui/src/app/forms/form-fuel-tax-credit.component.ts:199; seen).
- Two sections titled 'The credit' on one page.
- 'Attach an explanation to the return.' - no means to do so in the app.
- Line title '4a. Nontaxable use taxed at $.244 - $.243 a gallon' reads as a range of rates (label text plus the credit rate).
- Spouse-copy 'joint' rule differs from Premium tax credit's (see spouse_copy).

## Suggestions for the standard

- Add: a section with no visible fields is never rendered.
- Add: when a form has many parallel lines (fuels, credit types, asset classes), a pick list of the ones that apply comes first.
- Add: an instruction to 'attach' something must come with the control to do it.
- Define one shared rule for when a spouse copy is a pointer vs its own form.

## Tax wording to verify

- Home kerosene: the instructions require undyed kerosene not bought from a blocked pump and used in the home for heating, lighting or cooking - help must keep 'blocked pump'.
- 'Used in your own business or farm' must still map to Form 4136 line A (owned or operated a business that used the fuel in a qualifying way); some nontaxable uses are not 'business' (for example a school bus or a nonprofit) - check the instructions before narrowing.
- Credit rates per gallon are from the component's table (Form 4136, 2025 edition per the code comment) - not re-checked for 2026.
- 'Type of use' numbers are required on the filed form; words on screen must map one-to-one to Table 1 of the instructions.

## Not checked

- Nothing run live. The business path was not captured: 'The business (Part I)', activity buttons, the 35 lines, type-of-use dropdowns and per-line credit feedback are from code.
- The joint-return spouse pointer was not seen (the captured household is not a joint return).
- Help texts were read by title only; yamls/4136-fuel-tax-credit-taxpayer.yaml not read.

