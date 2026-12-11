# Credit for increasing research activities (Form 6765)

- Tab: taxpayer | Section: Deductions | Form id: `research-credit-taxpayer`
- Component: `us-tax-ui/src/app/forms/form-own-business-credit.component.ts:37 (config: us-tax-ui/src/app/data/own-business-credit-config.ts:169)`
- Spouse copy: `research-credit-spouse` - Same config-driven screen. Title doubles the brackets: 'Credit for increasing research activities (Form 6765) (spouse)'. The gate reads 'Did the business pay qualified research expenses in 2026?' on both copies (no 'your spouse's business'). The extra section for a research credit passed through a Schedule K-1 appears on the Family Head copy only (from code).
- Purpose: If your own business spent money trying to develop or improve a product, process or software, this works out a tax credit for part of that spending.
- Who needs it: Very rare for individual filers: a sole proprietor or farmer who paid wages, supplies or contractors for real research, or someone whose Schedule K-1 passes a research credit through. Not for employees or investors.
- Proposed name: **Research credit (business)** - For a business that spent money developing or improving a product, process or software.
- Placement: move to a 'Business credits' group shown only when a business, farm or K-1 credit exists (with Disabled access, Empowerment zone, Small employer health / retirement, General business credit); do not list for ordinary filers.

## Scores (1 poor - 5 good)

| Area | Score | Why |
|---|---|---|
| layout | 2 | One 460 px column inside a 993 px card (half the page empty), 2,529 px tall for 21 controls, 48 px between cards; the first question is in the first window. |
| language | 1 | Section titles are 'Items A and B', '(Section F)', '(Section E)'; questions are fragments ('Elect the reduced credit under section 280C? (item A)'); help texts are 'Line 39.', 'See section 41(e).', 'See the instructions for line 46.' |
| sections | 2 | Two cards share the title 'The credit'; a one-question card; grouping follows the paper form's sections, not the user's task. |
| flow | 2 | Elections and classification questions (280C, controlled group, small business) come before the user has entered a single expense; the method choice sits in the middle of amounts. |
| speed | 2 | A real claimant needs about 4-6 numbers; the form shows 21 controls and makes them choose a method and an election with no advice or result. |
| relevance | 2 | Good single gate, but the item is offered to every filer, the gate does not check that a business exists, and every rare amount is open by default. |
| consistency | 2 | Config-driven screen with its own 2-column grid (others use 3), title with the form number while sibling titles have none, fields without help icons, 'Remove' styled as 'Clear' and no confirmation in its row pattern (not used on this screen). |

## Today

The page opens with the longest title in the section ('Credit for increasing research activities (Form 6765) (E2E)'), a three-line purpose paragraph about '14% of this year's qualified research expenses over half the average of the last 3 years' and the 'reduced-credit election', and one boxed yes/no at y=366. Yes opens five more cards in a single 460 px column: 'The business' (a 'Kind of business' select), 'Items A and B' (three yes/no), 'Qualified research expenses (Section F)' (six amounts), a second card also titled 'The credit' (a pre-selected 'Which credit' select, three amounts, a yes/no and one more amount) and 'Other information (Section E)' (a count and two yes/no). The page grows to 2,529 px; the right half of the card is empty all the way down.

| Section | Opens when | Questions | Remark |
|---|---|---|---|
| The credit | always | 1 | A card with one yes/no and Clear (S10). Same title is reused by the fifth card. |
| The business | gate = Yes | 2 | 'Kind of business' (Business (Schedule C) / Farm (Schedule F)) then 'Which business'. No help icons - the only fields on the page without one. |
| Items A and B | gate = Yes | 3 | Named after the paper form's header items; three sentence fragments ending in '?'. |
| Qualified research expenses (Section F) | gate = Yes | 6 | Six amounts with line numbers 42, 38, 43, 44, 45, 46 - out of order (38 after 42) and 38 is not an expense but a sub-total of wages. |
| The credit | gate = Yes | 6 | 'Which credit' pre-selected to 'Alternative simplified credit (Section B)'; two more fields appear for the regular method. |
| Other information (Section E) | gate = Yes | 3 | Statistics the form wants; help for two of them is just 'Line 39.' and 'Line 40.' |
| Research credit from partnerships and S corporations | a Schedule K-1 shows code M (Family Head copy only) | 1 | From code, not seen. Independent of the gate above. |

Counts: sections 6, questions default 1, questions all open 21, help icons 19, notes 1, words all open 300, height default px 856, height expanded px 2529, first question y px 366

## Findings

- **[High / relevance / effort S]** 'Credit for increasing research activities (Form 6765)' is listed for every filer, and wraps to two lines in the sidebar. The gate 'Did the business pay qualified research expenses in 2026?' says 'the business' even when the person has no business.
  - Evidence: research-credit-taxpayer.default.png; shell.component.ts:1107; config :174
  - Recommendation: Show the item only when the person has a Schedule C business or farm, or a Schedule K-1 with a research credit (code M). Otherwise leave it out, or list it once under 'Business credits - rare'. (S7, S5)
- **[High / language / effort S]** Section titles are paper-form references: 'Items A and B', 'Qualified research expenses (Section F)', 'Other information (Section E)'; and two different cards are both titled 'The credit'.
  - Evidence: research-credit-taxpayer.expanded.p01/p02 tiles; component :50, config :191-221
  - Recommendation: Title by task: 'Did your business do research?', 'Which business', 'What the research cost in 2026', 'Earlier years', 'A few more questions the form asks'. (S10, S14, S20)
- **[High / language / effort S]** Questions are fragments with section numbers: 'Elect the reduced credit under section 280C? (item A)', 'A member of a controlled group or business under common control? (item B)', 'An eligible small business (average annual gross receipts of $50 million or less for the 3 prior years)?', 'Acquired or disposed of a major portion of a trade or business in the year? (line 39)', 'Included new categories of expenses as research expenses this year? (line 40)'.
  - Evidence: config :192-196, :219-220
  - Recommendation: Write full questions with 'you / your business' (see label_rewrites); pre-answer the small-business and controlled-group questions for a sole proprietor and show them only under 'Less common'. (S14, S20, S6)
- **[High / language / effort M]** Help that does not help: 'Line 39.', 'Line 40.', 'Section E, line 38.', 'See the instructions for line 46.', 'See section 41(e).', 'Certain amounts paid to energy research consortia.' The page's one note says 'Without the reduced-credit election, the research expenses deducted go down by the credit.' before the user knows what the election is.
  - Evidence: config :171-174, :200-220
  - Recommendation: Each help must say what it is, where to find it and give an example; move the election explanation next to the election, with the consequence in dollars once amounts are entered. (S21)
- **[Medium / flow / effort M]** Order is the paper form's: business, then three election / status questions, then expenses, then method, then statistics. The user is asked to 'Elect the reduced credit under section 280C' before entering any cost, and to choose 'Which credit' (pre-selected 'Alternative simplified credit (Section B)') in the middle.
  - Evidence: research-credit-taxpayer.expanded.p01/p02 tiles
  - Recommendation: Order: which business -> what the research cost -> the last three years' research costs -> result with both options compared ('full credit and smaller deduction' vs 'smaller credit and full deduction') -> rare questions. (S11, S13)
- **[High / other / effort L]** No result and no advice: the form asks the user to choose between two methods and to make an election that changes both the credit and the Schedule C deduction, and shows no figure. The subtitle already admits 'Most small filers use the alternative simplified credit'.
  - Evidence: No total line for this config (totalNote exists only for row fields); config :171-174
  - Recommendation: Use the simplified method without asking (keep 'Use the regular method' under 'Less common'); show 'Research credit so far: $X' and, for the election, the two outcomes side by side. (S13, S6, S18)
- **[Medium / reveal / effort S]** Rare amounts are open by default in the method card: 'Paid to energy consortia (line 1 / 14)', 'Basic research payments to qualified organizations (line 2 / 15)', 'Qualified organization base period amount (line 3 / 16)' sit above the question most people need ('Qualified research expenses in each of the 3 prior years?'). Same for 'Applicable basic research payments (line 46)' and 'Officers' wages included above (line 38)'.
  - Evidence: research-credit-taxpayer.expanded.p02 tile; config :199-216
  - Recommendation: Put energy consortia, basic research payments, base period amount, officers' wages and the regular-method fields behind one 'Less common situations' disclosure. (S6, S11)
- **[Medium / layout / effort M]** Every field is in a single 460 px column in a 993 px card; the page is 2,529 px for 21 controls, and section cards are 48 px apart. Money boxes are 460 px wide, borderless grey.
  - Evidence: metrics research-credit-taxpayer.expanded.json: controlWidths 460 x13; mainScrollHeight 2529; sectionGaps 48
  - Recommendation: Standard reading column with 160 px money boxes; group the costs as one compact list; the page should fit in about 1.5 windows. (S2, S15, S16, S19)
- **[Medium / prefill / effort S]** 'Kind of business' asks Business (Schedule C) / Farm (Schedule F) and then 'Which business' even when the person has exactly one business. If none exists the second select is empty with the note 'None entered yet - add it on Business income'.
  - Evidence: component :60-75, :219
  - Recommendation: With one business, name it in a read-only line; with several, one list of all businesses and farms by name; with none, replace the whole form with a link to Business income. (S8, S26, S7)
- **[Medium / defect / effort M]** The wages that count for the credit are typed here, but wages used for this credit reduce the wage deduction on Schedule C unless the election is made; the form does not show or link the Schedule C wage figure, so the user cannot see the connection the subtitle warns about.
  - Evidence: config :171-174 (subtitle), no link to business-income in the sections
  - Recommendation: Show the business's wages and contract labour from Business income as context ('Schedule C wages: $X') and state what the app will do to the deduction. (S9, S13)
- **[Low / consistency / effort S]** Title carries the form number and the person in two brackets ('... (Form 6765) (E2E)') while sibling pages show no form number in the title; 'Kind of business' / 'Which business' have no help icon while all other fields do; the select's value text is 18 px, larger than labels.
  - Evidence: research-credit-taxpayer.expanded.p01 tile; component :40, :63, :69
  - Recommendation: Plain title with the form number small and muted; one field kit. (S1, S16)
- **[Medium / validation / effort M]** 'Officers' wages included above (line 38)' can exceed 'Wages for qualified services (line 42)'; 'Total qualified research expenses for the 3 prior years (line 21)' asks for a total the user must add up from three returns; 'Fixed-base percentage (line 6, at most 16%)' puts its limit in the label.
  - Evidence: config :199-214 (no cross-field checks in ownMissing, from code)
  - Recommendation: Ask the three prior years separately (the app adds them and can tell whether any year was zero - which removes the yes/no above it); check officers' wages against wages. (S23, S26)
- **[Low / other / effort M]** Missing piece: the payroll tax election for a qualified small business (Form 6765 Section D / Form 8974) is not on the screen, and the K-1 pass-through section is independent of the gate so a K-1 holder who answers the gate No still gets a question lower down.
  - Evidence: config sections list (:190-222) has no payroll election; component :154-161
  - Recommendation: Decide whether the payroll election is in scope; if not, say so in help. Put the K-1 question first when a K-1 credit exists, with its amount shown. (S11, S9)

## Proposed form

1. **Credit passed to you on a Schedule K-1** - shown when: A Schedule K-1 shows a research credit (code M)
   - Read-only: '<Partnership> passed you a research credit of $X.'
   - Did that business, and you, each take in $50 million or less a year on average over the last 3 years?
   - _First because it needs no other input; decides only where the credit goes._
2. **Did your own business do research?** - shown when: The person has a Schedule C business or farm
   - In 2026, did your business pay people or buy supplies to develop or improve a product, process or software by trial and testing?
   - _The only opening question. No business and no K-1 credit: the form is not listed._
3. **Which business** - shown when: Step 2 = Yes and the person has 2+ businesses
   - Which business did the research?
   - _With one business: a read-only line naming it._
4. **What the research cost in 2026** - shown when: Step 2 = Yes
   - Wages you paid employees for the research work
   - Supplies used up in the research
   - Cost of renting computers used for the research
   - Amounts paid to outside contractors for research (full amount)
   - Running line: 'Research costs counted: $X'
   - _One compact list, 160 px money boxes._
5. **Earlier years** - shown when: Step 4 has an amount
   - Research costs in 2025
   - Research costs in 2024
   - Research costs in 2023
   - _Pre-filled when those years were done here. Replaces the yes/no and the hand-added total._
6. **Your credit** - shown when: Steps 4-5 filled
   - Result: 'Research credit: $X'
   - Choose one: 'Full credit ($X) and your expense deduction drops by $X' or 'Smaller credit ($Y) and keep the full deduction'
   - _The 280C election presented as two outcomes with amounts; neither pre-selected._
7. **A few more questions the form asks** - shown when: Step 2 = Yes
   - How many separate products or projects was the research for?
   - Did you buy or sell a large part of a business in 2026?
   - Are you counting a kind of cost as research this year that you did not count before?
   - _Short, at the end._
8. **Less common situations (closed)** - shown when: User opens it
   - Of the wages, how much was paid to company officers?
   - Is this business part of a group of businesses owned by the same people?
   - Did the business take in more than $50 million a year on average? (default No from Schedule C receipts)
   - Payments to universities or research organizations for basic research, and the base amount
   - Payments to energy research groups
   - Use the older 'regular' method: fixed-base percentage, average yearly receipts for the 4 prior years
   - _All optional fields of today's form live here._

## Label rewrites

| Current | Proposed | Why |
|---|---|---|
| Did the business pay qualified research expenses in 2026? | In 2026, did your business pay people or buy supplies to develop or improve a product, process or software by trial and testing? | Explains 'qualified research' in the question; uses 'your business'. |
| Kind of business / Which business | Which business did the research? (list of your businesses and farms by name) | One question; skipped when there is one business. |
| Elect the reduced credit under section 280C? (item A) | Which do you prefer: a smaller credit and keep your full expense deduction, or the full credit and a smaller deduction? | States the trade-off; app should show both amounts. |
| A member of a controlled group or business under common control? (item B) | Is this business part of a group of businesses owned by the same people? | Plain; rare for a sole proprietor - move to 'Less common'. |
| An eligible small business (average annual gross receipts of $50 million or less for the 3 prior years)? | Did the business take in $50 million or less a year, on average, over the last 3 years? | A question; should default from Schedule C gross receipts. |
| Wages for qualified services (line 42) | Wages you paid employees for the research work | Plain; note in help that wages used for the work opportunity credit are left out. |
| Officers' wages included above (line 38) | Of those wages, how much was paid to company officers? (optional) | It is a part of the line above, not another cost. |
| Contract research paid to others (65% counts - line 45) | Amounts paid to outside contractors for research (enter the full amount; 65% counts) | Avoids typing 65% by mistake. |
| Rental or lease cost of computers (line 44) | Cost of renting computers or cloud computing used for the research | Modern wording; verify 'cloud' against the instructions. |
| Which credit - Alternative simplified credit (Section B) / Regular credit (Section A) | (no question; under Less common:) Use the older 'regular' method instead of the simplified one | The subtitle says most small filers use the simplified credit. |
| Qualified research expenses in each of the 3 prior years? + Total qualified research expenses for the 3 prior years (line 21) | Research costs in 2025 / in 2024 / in 2023 (enter 0 for a year with none) | Three boxes replace a yes/no plus a hand-added total. |
| Business components generating the expenses (line 37) | How many separate products or projects was the research for? | Plain. |
| Acquired or disposed of a major portion of a trade or business in the year? (line 39) | Did you buy or sell a large part of a business in 2026? | Full question. |
| Included new categories of expenses as research expenses this year? (line 40) | Are you counting a kind of cost as research this year that you did not count before? | Full question. |

## Notes and help

| Current | Action | Proposed |
|---|---|---|
| A credit for qualified research - developing or improving a product, process, software or formula through experimentation. Most small filers use the alternative simplified credit: 14% of this year's qualified research expenses over half the average of the last 3 years (6% of them when a year had none). Without the reduced-credit election... | shorten | A credit for money your business spent developing or improving a product, process or software. Rare - most businesses do not qualify. |
| Help (gate): Qualified research expenses: wages for research, supplies used in it, computer rental for it, and 65% of contract research paid to others (Form 6765 Section F). | keep | Research here means trying to remove a technical uncertainty by testing - not routine work, market research or design styling. Costs that count: wages for the research, supplies used up in it, rented computing, and outside contractors. |
| Help: Line 39. / Line 40. / Section E, line 38. / See the instructions for line 46. / See section 41(e). | merge | Replace each with one sentence of meaning and an example, or remove the icon. |
| Help (item A): With the election the credit is reduced (to 79% on the simplified credit, 15.8% / 20% on the regular credit) and the research expenses stay deductible in full; without it the deduction goes down by the credit. | shorten | Smaller credit (79% of it) and your business keeps its full expense deduction - or the full credit and the deduction drops by the credit. We show both results; this choice cannot be changed later for this year. |
| None entered yet - add it on Business income. | keep | You have not added a business yet. Add it on Business income, then come back. |

## Hide when not relevant

| What | Hide when | The app already knows from |
|---|---|---|
| Whole form (sidebar item) | No Schedule C business, no farm, and no Schedule K-1 with a research credit code | Business income / Farm income screens (the component already lists the person's businesses); K-1 code check k1HasCode('M') in the component |
| 'Kind of business' and 'Which business' | The person has exactly one business or farm | businessOptions built from Business income / Farm income |
| 'An eligible small business ... $50 million or less' | Schedule C gross receipts are far below $50 million (answer Yes for them) | Business income gross receipts (this year); prior years if done here |
| Regular-method fields, energy consortia, basic research payments, base period amount, officers' wages | Always until 'Less common situations' is opened | user choice |
| 'Qualified research expenses in each of the 3 prior years?' | Always - derived from the three yearly amounts | the three prior-year boxes / prior returns done here |
| K-1 pass-through question | No K-1 with code M (today already so); also hide on the spouse copy only if the K-1 is not the spouse's | Schedule K-1 statements |

## Ask once

| Question | Also asked on | Should live on |
|---|---|---|
| Which business / kind of business | Business income (Schedule C), Farm income; the same two selects repeat on Disabled access credit, Empowerment zone credit, Small employer health insurance credit (same component) | Business income; the credit screens read it |
| Wages paid by the business | Business income (Schedule C wages line) | Business income for the total; this form asks only the research part |
| Average gross receipts $50 million or less | Asked twice on this form (own business; K-1 pass-through) and relevant to Form 8990 (business interest limit) | One household/business fact reused |

## Fill in for the user

| Field | From | How shown |
|---|---|---|
| The business | Business income / Farm income | Read-only name when there is one |
| Research costs for 2025, 2024, 2023 | Earlier years' Form 6765 done here | 'From your 2025 return - change' |
| Small-business answer | Schedule C gross receipts | Stated: 'Your business is a small business for this credit' with 'change' |
| K-1 credit amount | Schedule K-1 box 15 / 13 code M | Read-only with link to the statement |

## Input speed

- Typical user: A sole-proprietor software developer with one employee doing research, first year claiming (estimate).
- Today: Estimate: 9 clicks (gate, 2 selects, 3 yes/no in 'Items A and B', method left as is, 1 prior-years yes/no, 2 statistics yes/no), 3-5 typed amounts, 2.8 screens of scrolling, 11 optional boxes to read and skip.
- After: Estimate: 2-4 clicks (gate, election choice, 2 statistics), 3-7 typed amounts (costs plus up to 3 prior years), about 1.3 screens.
- Biggest saving: Not asking for a method or a controlled-group / small-business status that the app can assume for a sole proprietor, and moving 8 rare boxes out of the way.

## Quick wins

- Rename the three paper-form section titles and stop reusing 'The credit' for two cards.
- Turn the five fragment labels into full questions.
- Replace the one-word help texts ('Line 39.', 'Line 40.') with real help or remove the icons.
- Remove '(Form 6765)' from the page title so the spouse copy stops showing two brackets.
- Skip 'Kind of business' / 'Which business' when there is one business.
- Shorten the purpose paragraph to one sentence.

## Bigger changes

- Hide the sidebar item unless a business, farm or K-1 research credit exists.
- Reorder to costs -> earlier years -> result -> election as two outcomes with amounts.
- Three prior-year boxes instead of a yes/no plus a total.
- 'Less common situations' for the regular method and the five rare amounts.

## Questions for the owner

- Is the payroll tax election for new small businesses (Form 6765 Section D, Form 8974) in or out of scope? It is not on the screen.
- May the simplified method be used without asking, with the regular method under 'Less common'?
- May the small-business and controlled-group answers be assumed for a sole proprietor with receipts well under $50 million?
- Should the four own-business credit screens become one 'Business credits' screen with a checklist of which credits apply?

## Possible defects

- Two sections share the heading 'The credit' on the same page (component :50 and config :204).
- Spouse title shows two bracket groups: 'Credit for increasing research activities (Form 6765) (spouse)'.
- Gate says 'the business' even with no business on file; a Yes then leads to an empty 'Which business' list.
- Line order in the expenses card: 42, 38, 43, 44, 45, 46 - line 38 (officers' wages) is a statistic placed among the costs and could be read as an extra expense.
- Help content for several fields is a bare line reference ('Line 39.', 'Line 40.', 'See section 41(e).').
- No check that officers' wages do not exceed research wages (from code).

## Suggestions for the standard

- Add a rule for elections with a money consequence: show both outcomes with amounts, never pre-select, say whether it can be changed later.
- Add a rule that a section title is never repeated on one page and never a paper-form reference ('Items A and B', 'Section F').
- Add a minimum for help content: never a bare line number.

## Tax wording to verify

- 'Qualified research' has a four-part legal test (technological in nature, permitted purpose, elimination of uncertainty, process of experimentation); the plain gate must keep help that lists what does not count (routine testing, surveys, research after commercial production, funded research).
- The section 280C reduced-credit election must be made on a timely filed original return and is irrevocable for the year - say so at the choice.
- Contract research counts at 65% (75% for qualified research consortia, 100% for some eligible small businesses / universities for energy research) - 'full amount; 65% counts' is right only for the general case.
- 'Cloud computing' as computer rental should be checked against the Form 6765 instructions before the label uses the word.
- The simplified credit rate is 14% over half the 3-year average, or 6% when any of the 3 years had no research costs - the three-box redesign must reproduce exactly that rule.
- For a K-1 holder, the eligible-small-business test applies to both the entity and the partner or shareholder (the current help quotes this correctly).

## Not checked

- The K-1 pass-through section and the regular-method fields were not in the capture - from code, not seen.
- The other three screens that share this component (disabled access, empowerment zone, small employer health) are outside this batch.
- yamls/6765-research-credit-taxpayer.yaml not compared field by field.
- Not run live; Save messages and keyboard order are from code.
- Word count is an estimate (rendered characters / 6).

