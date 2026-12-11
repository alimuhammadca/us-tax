# Farm rental (Form 4835)

- Tab: taxpayer | Section: Incomes | Form id: `farm-rental-taxpayer`
- Component: `us-tax-ui/src/app/forms/form-farm-rental.component.ts:135 (template 135-271; field lists 57-122; help data/farm-rental-help.ts)`
- Spouse copy: `farm-rental-spouse` - Same component with 'your spouse' wording (screens/spouse/farm-rental-spouse.default.png looked at: same layout). The joint-venture question is asked only on the family head's copy when filing jointly; the spouse copy then shows a note that the farm 'is reported as a qualified joint venture on <head>'s Farm rental ... don't enter it again here' (from code, line 187-190, not seen).
- Purpose: For people who own farmland, let a farmer work it, and are paid with a share of the crop or livestock instead of cash rent.
- Who needs it: Landowners paid in crop or livestock shares who do not help run the farm. Very rare among ordinary filers; cash farm rent and working farmers belong on other forms.
- Proposed name: **Farmland rented for a crop share** - You own farmland, a farmer works it, and you are paid with part of the crop or livestock (Form 4835).
- Placement: move next to (or inside) Rental & royalty income as a kind of rental - it flows to the same schedule and users think of it as rent; keep it out of the default list.

## Scores (1 poor - 5 good)

| Area | Score | Why |
|---|---|---|
| layout | 3 | Tidy grid and first window; full-width, equal 298 px boxes, wrapped labels knock rows out of line ('Income from production (crop or livestock shares)', 'Agricultural program payments (Form 1099-G)'). |
| language | 2 | Gate needs two tax ideas at once ('share of the crops', 'materially participating'); 'CCC loans reported under election', 'Costs to capitalize under section 263A - rare', 'trade or business for the qualified business income deduction'. |
| sections | 3 | Four clear groups per farm, but 'The farm' appears as card title fallback, group title and field label; 'Loss limits' is a rare bucket shown to all. |
| flow | 3 | Follows Form 4835 top to bottom, which suits someone copying from last year's form; rare lines are mixed with common ones. |
| speed | 2 | A landlord with one crop share and four expenses faces 45 boxes; statement fill and carry-forward from last year help. |
| relevance | 2 | The whole screen is in every user's Incomes list; CCC loans, crop insurance deferral, section 263A and at-risk are open for every farm. |
| consistency | 3 | Same pattern as Business income (good); same departures from the standard. |

## Today

One boxed Yes/No ('Did you rent out farmland for a share of the crops or livestock in 2026, without materially participating in the farm? *') with a line of links to Rental & royalty income and Farm income. Yes opens one card per farm rental with four upper-case groups: The farm, Income (12 amounts), Expenses (27 amounts plus 'Other expense' cards) and Loss limits. All amounts are open at once in a three-column grid, each with a help icon. The captured state with two farm rentals is 4,530 px (5.6 screens).

| Section | Opens when | Questions | Remark |
|---|---|---|---|
| Farm rental | always | 1 | One Yes/No in a card with Clear; routing sentence under it is useful. |
| Farm rental 1 > THE FARM | gate = Yes | 4 | Description, EIN, active participation, QBI trade-or-business; joint venture / community share / real-estate-professional questions appear by filing status and by an answer on Rental & royalty. |
| Farm rental 1 > INCOME | gate = Yes | 12 | Form 4835 lines 1-6 in pairs (amount, taxable amount); three boxes about CCC loans. |
| Farm rental 1 > EXPENSES | gate = Yes | 28 | 27 amounts in form order plus repeatable 'Other expense' cards. |
| Farm rental 1 > LOSS LIMITS | gate = Yes | 4 | At-risk amount, two carryovers, 'sold your entire interest' - all rare, all open. |

Counts: sections 3, questions default 1, questions all open 99, help icons 97, notes 2, words all open 730, height default px 856, height expanded px 4530, first question y px 346

## Findings

- **[Medium / layout / effort M]** The white page card is 1,057 px wide and the form inside it 993 px, with no maximum width; a Yes/No question's help icon sits at the far right edge, up to 940 px away from the question it explains.
  - Evidence: data/metrics (card.w 1057, formView.w 993, maxWidth none); tiles/forms/incomes_1/farm-rental-taxpayer.expanded.t1.png, t2.png
  - Recommendation: Put the content in one reading column of about 800 px and place the help icon directly after the label text. (S2, S14)
- **[Medium / consistency / effort M]** Text and amount boxes are pale grey fills with no border (298 px wide whatever goes in them), while dropdowns and the date button have a 1 px border and white fill - two kits on one screen. Yes/No is a pair of small radio buttons.
  - Evidence: data/metrics (control borderWidth 0px); tiles/forms/incomes_1/farm-rental-taxpayer.expanded.t1.png, t2.png
  - Recommendation: Use one box style (1 px border, white, 40 px) for text, amount, select and date; size money boxes to about 160 px; make Yes/No the two-button choice. (S15, S16, S17)
- **[Medium / layout / effort M]** Reset and Save sit at the very end of the page (not sticky); on the long state the user must scroll to the bottom to save, and nothing shows where they are. 'Reset' (wipes the whole screen) is the same size as Save and sits where 'Back' would be expected.
  - Evidence: tiles/forms/incomes_1/farm-rental-taxpayer.expanded.t1.png, t2.png; form-actions bar
  - Recommendation: Sticky footer with Back / Save / Save and continue; move 'Reset this screen' into a quiet overflow action with its confirmation. (S4, S24)
- **[High / relevance / effort M]** 'Farm rental (Form 4835)' sits in every household's Incomes list between 'Farm income averaging (Schedule J)' and 'Foreign income'.
  - Evidence: tiles/forms/incomes_1/farm-rental-taxpayer.default.t1.png (sidebar)
  - Recommendation: Hide unless farming or rental is chosen on Select tax scenarios, a farm statement (1099-PATR, 1099-G box 7) is on file, or last year's return had Form 4835; reach it from Rental & royalty income as 'Farmland rented for a share of the crop'. (S7)
- **[High / language / effort S]** Gate: 'Did you rent out farmland for a share of the crops or livestock in 2026, without materially participating in the farm? *' - two conditions in one question, the second in legal words.
  - Evidence: tiles/forms/incomes_1/farm-rental-taxpayer.default.t1.png
  - Recommendation: Ask the plain part first; then one follow-up ('Did you help run the farm - make management decisions or work on it regularly?') that routes Yes to Farm income. (S5, S20)
- **[Medium / language / effort S]** Income labels are form lines: 'CCC loans reported under election', 'CCC loans forfeited', 'Taxable CCC loans forfeited', 'Taxable cooperative distributions', 'Taxable crop insurance - blank to have it figured'. 'CCC' is never spelled out on the page.
  - Evidence: tiles/forms/incomes_1/farm-rental-taxpayer.expanded.t1.png
  - Recommendation: Spell out Commodity Credit Corporation once; pair each total with its taxable part on one row ('Total' / 'Taxable part - leave blank if all of it'). (S14, S20)
- **[Medium / reveal / effort M]** 12 income and 27 expense boxes are open for each farm; most crop-share landlords use 1-2 income lines and 4-6 expense lines (estimate).
  - Evidence: tiles/forms/incomes_1/farm-rental-taxpayer.expanded.t1.png, t2.png
  - Recommendation: Show crop/livestock share income and the 8 most used expenses; the rest behind 'More income types' / 'More expense types'. (S6, S11)
- **[Medium / relevance / effort S]** 'LOSS LIMITS' (at-risk amount, passive loss carried over from 2025, at-risk loss carried over, 'Did you sell or otherwise dispose of your entire interest ... in a fully taxable sale to an unrelated buyer?') and 'Costs to capitalize under section 263A - rare' are shown for every farm.
  - Evidence: tiles/forms/incomes_1/farm-rental-taxpayer.expanded.t2.png (y 840-1000, 551-600)
  - Recommendation: Move to 'Other / less common situations'; fill the two carryovers from last year's return when it was done here. (S6, S7)
- **[Low / sections / effort S]** Card title 'Farm rental 1', group title 'THE FARM', first label 'The farm' - three names for one thing; the placeholder '120 acres, Hale County' is the only clue what to type.
  - Evidence: tiles/forms/incomes_1/farm-rental-taxpayer.expanded.t1.png (y 561-655)
  - Recommendation: Label 'Name or description of the farmland (for example 120 acres, Hale County)'; drop the group title for the first group. (S10, S14)
- **[Medium / language / effort S]** 'Is this farm rental a trade or business for the qualified business income deduction?' has no plain meaning for a landowner; 'Did you actively participate in the operation of this farm in 2026 (approving the tenant, rental terms, repairs)?' is better but still asks for a legal conclusion.
  - Evidence: tiles/forms/incomes_1/farm-rental-taxpayer.expanded.t1.png (y 718-815)
  - Recommendation: Ask the facts ('Did you choose the tenant, set the terms or approve repairs yourself?'); move the QBI question to less common with a plain rewrite. (S20)
- **[Low / prefill / effort S]** Statement amounts fill blank lines with the note 'Filled in from your statements: line 2a; line 3a. Check each.' - the note names form lines, not the boxes on screen (from code, not seen).
  - Evidence: us-tax-ui/src/app/forms/form-farm-rental.component.ts:443
  - Recommendation: Name the fields ('Cooperative distributions, Agricultural program payments') and show the statement source beside each. (S9)
- **[Low / layout / effort S]** Rows out of line where labels wrap: 'Income from production (crop or livestock shares)', 'Agricultural program payments (Form 1099-G)', 'Crop insurance and disaster payments received', 'Costs to capitalize under section 263A - rare'.
  - Evidence: tiles/forms/incomes_1/farm-rental-taxpayer.expanded.t1.png (y 872-1120)
  - Recommendation: Single-column amount list or bottom-aligned boxes. (S15)
- **[Medium / accessibility / effort S]** Same help-icon pattern as Business income: 97 icon tab stops, click handler only (code reading).
  - Evidence: us-tax-ui/src/app/forms/form-farm-rental.component.ts:207-209
  - Recommendation: One real help button per group or per unfamiliar term. (S25)
- **[Low / other / effort M]** No total: income, expenses and the resulting net farm rental income are never shown.
  - Evidence: tiles/forms/incomes_1/farm-rental-taxpayer.expanded.t1.png, t2.png
  - Recommendation: Running line per farm: income - expenses = net. (S13)

## Proposed form

1. **Does this apply?** - shown when: Reached from Rental and royalty income or the scenario list
   - Did you rent out farmland in 2026 and get paid with a share of the crop or livestock (not cash rent)?
   - Did you help run the farm - make management decisions or work on it regularly? (Yes sends you to Farm income)
   - _Last year's farm rentals offered by name._
2. **The farmland** - shown when: Step 1 = Yes / No
   - Name or description of the farmland
   - Did you choose the tenant, set the rental terms or approve repairs yourself?
   - _One collapsed card per farm with net income so far._
3. **Income** - shown when: After step 2
   - Income from your share of crops or livestock sold
   - Payments on your statements (read-only: Form 1099-PATR, Form 1099-G) with 'taxable part' only if different
   - More income types (closed): CCC loans, crop insurance and disaster payments (with the defer-to-next-year choice), other income
4. **Expenses** - shown when: After step 3
   - Common: Taxes; Insurance; Depreciation (from Depreciable assets); Repairs; Fertilizer and lime; Seeds and plants; Chemicals; Mortgage interest
   - More expense types (closed): the other 19 lines
   - Other expenses: description + amount rows
   - _Running line: income - expenses = net._
5. **Other / less common situations** - shown when: Closed
   - The rental has its own employer ID number (EIN)
   - Owned with your spouse (joint filers)
   - Money you could lose is limited (at-risk)
   - Losses carried over from 2025 (filled from last year's return)
   - Sold all of the farmland in 2026
   - Run like a business (20% deduction)
   - Costs that must be added to the cost of crops or animals

## Label rewrites

| Current | Proposed | Why |
|---|---|---|
| Did you rent out farmland for a share of the crops or livestock in 2026, without materially participating in the farm? * | Did you rent out farmland in 2026 and get paid with a share of the crop or livestock (not cash rent)? | One idea; the 'did you help run it' test becomes its own follow-up. |
| The farm | Name or description of the farmland | Says what to type. |
| Income from production (crop or livestock shares) | Income from your share of crops or livestock sold | Plain. |
| CCC loans reported under election | Commodity Credit Corporation (CCC) loans you chose to report as income | Spells out CCC and the choice. |
| Taxable crop insurance - blank to have it figured | Taxable part of crop insurance (leave blank and we work it out) | 'figured' is on the avoid list (S20). |
| Labor hired, less employment credits | Hired labor (after subtracting any employment credits) | Reads as a sentence. |
| Costs to capitalize under section 263A - rare | Costs you must add to the cost of crops or animals instead of deducting (rare) | No section number. |
| Amount at risk (Form 6198) - leave blank if all investment is at risk | Money you could actually lose in this farm rental (only if part of your investment is protected) | Explains the term. |
| Did you sell or otherwise dispose of your entire interest in this farm rental in 2026, in a fully taxable sale to an unrelated buyer? | Did you sell all of this farmland in 2026 to someone who is not a relative? | Shorter; 'fully taxable' stays in help. |
| Is this farm rental a trade or business for the qualified business income deduction? | Do you run this rental like a business - regularly and for profit? (This can allow an extra 20% deduction.) | Says why it matters. |

## Notes and help

| Current | Action | Proposed |
|---|---|---|
| For farmland you rented out for a share of the tenant's crops or livestock without taking part in running the farm. This income is passive and has no self-employment tax; cash farm rent goes on Rental & royalty income instead. | shorten | For farmland you rent to a farmer in return for a share of the crop or livestock. Paid in cash instead? Use Rental and royalty income. |
| Cash farm rent goes on Rental & royalty income; a landlord who takes part in running the farm uses Farm income. | keep | Paid cash rent? Go to Rental and royalty income. Help run the farm? Go to Farm income. |
| These statements also fill a farm on Farm income; enter here only the part for this farm rental. | keep | These statements are also used on Farm income. Enter here only the part that belongs to this rented farmland. |

## Hide when not relevant

| What | Hide when | The app already knows from |
|---|---|---|
| The form in the sidebar | No farm or rental scenario selected, no farm statement on file, no Form 4835 last year | tax-scenarios-select; Statements; prior-year return |
| Joint-venture question | Not filing jointly, or on the spouse copy | Filing status (already applied: ctx.qjv) |
| Real-estate-professional questions | Not a real estate professional | Rental & royalty income isRealEstateProfessional (already applied: ctx.rePro) |
| Community share | Not MFS in a community property state | Filing status (already applied) |
| Crop insurance deferral question | No crop insurance amount | This form (already applied) |
| Loss limits group, section 263A, EIN | Until opened under less common | none needed |

## Ask once

| Question | Also asked on | Should live on |
|---|---|---|
| Depreciation and section 179 | Depreciable assets (Form 4562) | Depreciable assets |
| Passive loss carried over from 2025 (Form 8582) | Suspended passive losses (Form 8582) | One place - the carryover screen or the prior-year import; show read-only here |
| Farm statements (1099-PATR, 1099-G) | Farm income (Schedule F) | Ask once which farm each statement belongs to |

## Fill in for the user

| Field | From | How shown |
|---|---|---|
| Cooperative distributions, agricultural program payments, CCC, crop insurance | Forms 1099-PATR / 1099-G (already done when there is no Schedule F farm) | Read-only lines naming the statement |
| Farm description, EIN, answers | Last year's Farm rental (already offered: 'Add the N farm rentals from 2025') | Offer by name |
| Passive and at-risk carryovers | Last year's return computed here | Filled, marked 'from your 2025 return' |

## Input speed

- Typical user: A retired landowner with one tract, one crop-share payment and five expenses (estimate).
- Today: About 8 typed fields, 4 clicks, 45 boxes in view, about 2.5 screens scrolled (estimate from 2,000 px per farm).
- After: About 8 typed fields, 3 clicks, 12 boxes in view, about 1 screen (estimate).
- Biggest saving: Hiding the form from everyone else, and the 30 unused boxes from those who need it.

## Quick wins

- Split the gate into two plain questions.
- Spell out CCC; reword the 10 labels.
- Rename the first field; drop the THE FARM group title.
- Name fields, not line numbers, in the 'Filled in from your statements' note.

## Bigger changes

- Scenario-based hiding of the form.
- Common-first income and expense lists with disclosures.
- Less-common block for loss limits and elections.
- Running net income per farm.

## Questions for the owner

- Should Farm rental be an entry inside Rental & royalty income rather than its own sidebar item?

## Possible defects

- The fill note cites 'line 2a; line 3a' - line numbers the screen never shows (form-farm-rental.component.ts:443, from code).

## Suggestions for the standard

- A routing pattern for 'wrong form' answers: when an answer means another form applies, show one sentence with a button to that form and close this one.

## Tax wording to verify

- Material participation decides Form 4835 versus Schedule F and self-employment tax; the plain follow-up must map to the Form 4835 / Schedule F tests, not replace them.
- 'Active participation' (for the $25,000 allowance) is a different test from material participation; the two plain questions must not be merged.
- The QBI rewrite ('run like a business') paraphrases section 162 trade-or-business status; check against the Form 8995 instructions.

## Not checked

- Statement rows, fill note, carry-forward and the joint-venture note - from code, not seen.
- Tiles 3-4 of the expanded capture (second farm rental) not opened.
- yamls/farm-rental-taxpayer.yaml not compared field by field; help texts sampled only.

