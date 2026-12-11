# Other tax items

- Tab: taxpayer | Section: Incomes | Form id: `16-tax-taxpayer`
- Component: `C:/us-tax/us-tax-ui/src/app/forms/form-line16-tax.component.ts:191`
- Spouse copy: `16-tax-spouse` - Same component with person='spouse' (wording via who.*). Only the default state was captured: 3,042 px vs 3,005 px - the extra lines are the joint-return note under 'Net investment income tax (Form 8960)': 'On a joint return each spouse enters their own amounts and they are added; lines 3, 9a and 9b replace a figure we work out for the household, so enter those on one copy only.' So on a joint return the whole 3,000 px list of rare taxes is shown twice, once per person, with a rule about which copy to use for three of the boxes.
- Purpose: A catch-all for rare extra taxes and adjustments that no other screen asks about - for example paying back an education credit, or tax on certain foreign investments.
- Who needs it: Almost nobody. Each of the eight topics is rare to very rare (education credit pay-back: occasional among families with students; farmland installment election, section 962, PFIC, partnership audit push-out, section 965(i): very rare; Schedule 2 odd lines and Form 8960 overrides: adviser-level).
- Proposed name: **Rare extra taxes** - A short checklist of unusual taxes. Most people tick nothing.
- Placement: split and move out of Incomes: education credit pay-back -> Education credits; farmland installment election -> its own item beside Farm income; PFIC + section 962 + section 965 -> a 'Foreign investments' item shown on trigger; partnership audit adjustment + odd Schedule 2 lines + Form 8960 adjustments -> 'Rare extra taxes' under a 'Less common' group, once per return. None of it is income.

## Scores (1 poor - 5 good)

| Area | Score | Why |
|---|---|---|
| layout | 3 | Regular shared-kit cards and a strict two-column 460 px grid (16-tax-taxpayer.default.png), first question at y = 346. But 460 px boxes for every amount, 48 px card gaps, two-line labels that push boxes out of line (y 200-240 on tile 1), and a default page of 3.7 screens. |
| language | 1 | Titles and labels are statute and form references: 'Section 962 election', 'Section 965(i) deferred tax', 'Line 1d - net elective payment recapture (Form 4255 line 2a, column (l))', 'Line 13j - excess benefits tax, 5% owners', 'NCTI (formerly GILTI) included (Form 8992 line 3)'. Only the education-credit question is plain. |
| sections | 2 | Eight unrelated topics share a page because they land on nearby lines of the return; 'Other Schedule 2 taxes' is itself a bag of 22 unrelated lines. |
| flow | 1 | No order of likelihood (the one commoner topic is first, by luck); inside 'Other Schedule 2 taxes' lines are out of numeric order (19a, 19b, then 10, 12) and 'Line 13a - type' and 'Line 13a - amount' are split across two rows. |
| speed | 2 | A user with nothing to enter must still scroll 3,005 px to learn that; a user with one item cannot find it without reading 34 labels. Nothing is prefilled although several triggers are on file (Form 1098-T box 4, K-1s, Form 1099-DIV). |
| relevance | 1 | Nothing is hidden for anyone: both spouses see all eight cards and 31 ungated boxes. |
| consistency | 3 | Uses the shared kit faithfully (cards, radios, Clear, action bar). Outliers: no page gate, H5 + H6 inside a card for the 13z list, 'Or:' labels, signed amounts explained in brackets. |

## Today

The only form in the batch with no opening question: eight cards are open at once and the default page is already 3,005 px (3.7 screens) with 34 questions and 36 help icons. Six cards start with a Yes/No in expert wording ('Are you a U.S. shareholder of a controlled foreign corporation making the section 962 election (corporate rate on its subpart F income and NCTI, formerly GILTI)?'); the last two - 'Other Schedule 2 taxes' (22 boxes labelled by line number, plus 'Line 13z - any other taxes') and 'Net investment income tax (Form 8960)' (8-9 boxes) - have no gate at all. With every gate at Yes the page is 5,268 px with 72 questions and 72 help icons. The intro itself says 'Most people leave this screen blank'.

| Section | Opens when | Questions | Remark |
|---|---|---|---|
| Paying back an education credit | always (own Yes/No) | 2 | The one topic an ordinary family may meet; plain question; one amount 'Amount to pay back (the increase in the earlier year's tax)' that the user must work out. |
| Farmland sold to a farmer (Form 1062) | always (own Yes/No) | 17 | Yes opens up to 16 fields; nine labels start 'Schedule A line N -'. |
| Section 962 election | always (own Yes/No) | 9 | Title and question are statute references; two 'Or:' / 'another way' override boxes. |
| Passive foreign investment company (Form 8621) | always (own Yes/No) | 11 | One block only (a filer with two funds has nowhere for the second); labels carry form lines; two 'Or:' override boxes. |
| Partnership adjustment (Form 8978) | always (own Yes/No) | 2 | 'Form 8978 line 14 (negative if it lowers the tax)'. |
| Section 965(i) deferred tax | always (own Yes/No) | 2 | Statute reference as title. |
| Other Schedule 2 taxes | always, no gate | 23 | 22 boxes in two columns, each labelled 'Line 1d - ...', 'Line 13h - section 409A additional tax'; order on screen is 1d, 1e, 1f, 1y, 1y code, 7, 8, 13a, 13a, 13g-13n, 19a, 19b, 10, 12; then a repeatable 'Line 13z - any other taxes' list. |
| Net investment income tax (Form 8960) | always, no gate | 9 | Override / adjustment boxes labelled 'Line 5b - gains (negative) and losses (positive) not subject to the tax'. |

Counts: sections 8, questions default 34, questions all open 72, help icons 72, notes 7, words all open 975, height default px 3005, height expanded px 5268, first question y px 346

## Findings

- **[High / relevance / effort M]** No opening question: eight cards and 34 questions are on screen for every person on every return, on a page whose own intro says 'Most people leave this screen blank; enter only what applies to you.'
  - Evidence: 16-tax-taxpayer.default.png (3,005 px); metrics default questions 34; findings/incomes.md IN-4
  - Recommendation: Replace the page with a short checklist of plain situations ('Did any of these happen in 2026?'), nothing else open; each tick opens its block or leads to the form that owns it. Better still, dissolve the screen (see placement). (S5, S6, S7)
- **[High / relevance / effort M]** 'Other Schedule 2 taxes' shows 22 boxes with no gate: 'Line 1e - excessive payments on an elective payment (Form 4255 column (n)(1))', 'Line 13i - section 457A additional tax', 'Line 13m - insider stock compensation excise tax', 'Line 13n - look-back interest (Form 8697 or 8866)' ...
  - Evidence: 16-tax-taxpayer.default.png tile 1 y 45-1100
  - Recommendation: One repeatable row: 'Add another tax' -> choose the kind from a list of plain names (each with its Schedule 2 line in muted text) -> amount (+ extra fields only for kinds that need them). Zero rows by default. (S6, S12, S26)
- **[High / language / effort S]** Gates written for specialists: 'Did you get an excess distribution from, or sell shares of, a passive foreign investment company taxed under section 1291?'; 'Did an event in 2026 end the deferral of a section 965 net tax liability you deferred as an S corporation shareholder?'; 'Did you get a Form 8986 from a partnership that pushed out an audit adjustment?'
  - Evidence: 16-tax-taxpayer.default.png y 754, 955, 1139, 1324
  - Recommendation: Plain checklist wording with the official term after it (see label rewrites); people who have these items will recognise the form number, others will see quickly it is not them. (S14, S20)
- **[High / prefill / effort M]** 'Paying back an education credit' asks a Yes/No and then 'Amount to pay back (the increase in the earlier year's tax)'. A Form 1098-T with a box 4 adjustment is the trigger and the app can work the amount out from last year's return (the backend has this recapture computation).
  - Evidence: form-line16-tax.component.ts ecr fields; project notes: recapture is figured when a Form 1098-T box 4 shows a refund
  - Recommendation: Move this topic to Education credits. Show it only when a Form 1098-T has box 4 (or the user ticks it); show the worked-out amount with 'change' rather than asking for it. (S5, S7, S9, S26)
- **[Medium / flow / effort S]** Lines in 'Other Schedule 2 taxes' are not in order: ... 'Line 19a', 'Line 19b', then 'Line 10', 'Line 12'; 'Line 13a - type and form number of the recapture' is the right-hand box of one row and 'Line 13a - amount' the left-hand box of the next; 'Line 1y - other additions to tax' and 'Line 1y - code (ARPCR, EPE8933, NEPE8933, EPGEPE or 6418(g)(2))' likewise split.
  - Evidence: tile 1 y 266-560, 850-1000
  - Recommendation: With the repeatable row each kind keeps its own fields together; if the grid stays, order by line and keep pairs on one row. (S11)
- **[Medium / sections / effort M]** Farmland card: after the eligibility questions, nine labels start with 'Schedule A line A / B / 1 / 2 / 5 / 8 / 9 / 10 / 11 / 12 -' and the card grows to about 1,050 px.
  - Evidence: metrics expanded headings: 'Farmland sold to a farmer' y 575 to next card y 1627
  - Recommendation: Give the farmland installment election its own screen next to Farm income / Capital gains, shown only when a farm exists or the user ticks it; plain labels with the line in muted text. (S6, S14)
- **[Medium / validation / effort M]** Override boxes with 'Or:' labels: 'Or: the deemed-paid foreign tax credit (Form 1118)', 'Tax figured another way - only if no income is entered above', 'Or: excess distribution allocated to earlier years', 'Or: Form 8621 line 16e, figured another way'. Nothing says which wins when both are filled.
  - Evidence: form-line16-tax.component.ts 962 and pfic fields
  - Recommendation: First ask 'Do you already have the finished figure from your adviser?' Yes -> one amount; No -> the detailed inputs. Never both sets at once. (S6, S23)
- **[Medium / defect / effort M]** The passive foreign investment company card holds one set of dates and amounts. A person with two such funds (each needs its own Form 8621) has no way to add the second.
  - Evidence: SECTIONS 'pfic' is a flat field list, no repeat; project rule: one Form 8621 per PFIC
  - Recommendation: Make it a repeatable item card ('Fund 1 - <name>'). (S12)
- **[Medium / other / effort M]** On a joint return the whole screen exists on both tabs, and the Form 8960 note says 'lines 3, 9a and 9b replace a figure we work out for the household, so enter those on one copy only.'
  - Evidence: 16-tax-spouse.default.png (3,042 px); template note for isJoint
  - Recommendation: Household-level items (net investment income tax adjustments, most Schedule 2 lines) asked once per return; person-level items (PFIC, section 962) carry a 'whose' choice instead of a second screen. (S8)
- **[Low / language / effort S]** Signed amounts are explained in brackets: 'Form 8978 line 14 (negative if it lowers the tax)', 'Line 5b - gains (negative) and losses (positive) not subject to the tax'.
  - Evidence: tile 1 y 1213; 8978 field
  - Recommendation: Ask the direction in words ('Does it raise or lower your tax?') and take a positive amount. (S14, S23)
- **[Low / language / effort S]** Note in 'Other Schedule 2 taxes': 'Household employment taxes, low-income housing and mortgage subsidy recapture, and the HSA and MSA taxes are figured on Household employees (Schedule H), Low-income housing credit recapture (Form 8611), Mortgage subsidy recapture (Form 8828), HSA (Form 8889) and Archer MSA / LTC (Form 8853).' - a list of five other screens to say what is NOT here.
  - Evidence: tile 1 y 108-145
  - Recommendation: Not needed once the list is a pick-list of kinds; otherwise move to help. (S21)
- **[Low / layout / effort S]** Every amount, date, year and code sits in a 460 px box; two-line labels on one side of a row drop that box 17 px below its neighbour.
  - Evidence: tile 1 y 168-240, 347-420; metrics widths 460x28
  - Recommendation: Reading column, one question per row, widths by content (money 160, date 160, year 96). (S2, S15)
- **[Medium / other / effort M]** The sidebar name 'Other tax items' and its place under Incomes tell the user nothing; none of it is income.
  - Evidence: sidebar; findings/incomes.md IN-1, IN-4
  - Recommendation: See placement: dissolve, or rename 'Rare extra taxes' and move out of Incomes. (S1)
- **[Low / accessibility / effort S]** 72 help icons when open, each the only explanation of its label; a keyboard user tabs through 72 extra stops (icons have tabindex 0).
  - Evidence: metrics expanded help icons 72
  - Recommendation: Fewer fields on screen (ticks / pick-list) removes most; help should be a real button reachable but skippable. (S25, S21)

## Proposed form

1. **Did any of these happen in 2026? (tick any that apply)** - shown when: always - this is the whole page until something is ticked
   - I own a foreign mutual fund or similar foreign investment company (PFIC) and got a large payout from it or sold shares
   - I own 10% or more of a foreign company and choose to be taxed at the corporate rate (section 962 election)
   - A partnership sent me Form 8986 after an IRS audit
   - I had put off a 'section 965' tax through an S corporation and that ended in 2026
   - I owe another unusual tax (pick from a list)
   - I need to adjust the net investment income tax (only if your adviser gave you Form 8960 figures)
   - _Six ticks, about 300 px. Items pre-ticked when data exists. Education credit pay-back moves to Education credits; farmland sale moves to its own screen (see placement). 'None of these' is the default - no click needed._
2. **Foreign fund (PFIC) - one card per fund** - shown when: tick 1
   - Fund name (for your reference)
   - Do you already have the final tax figure from Form 8621 (line 16e)? Yes -> amount
   - (No) Date you got the shares / Date of the payout or sale / First year it was a PFIC, if later / Payout in 2026 / Payouts in the 3 years before / Gain on shares sold in 2026 / Foreign tax paid on the payout
   - Is this payout also on a Form 1099-DIV you entered?
   - Interest charged on the deferred tax (Form 8621 line 16f) and section 1294 interest (line 24), if any
   - _The two PFIC interest lines move here from the Schedule 2 list. 'Add another fund'._
3. **Foreign company taxed at the corporate rate (section 962)** - shown when: tick 2
   - Do you already have the tax figure from your adviser? Yes -> Tax / Credits against it (Form 1118)
   - (No) Subpart F income included / NCTI (formerly GILTI) included / Take the 40% deduction on the NCTI? / Foreign taxes the company paid on each, or the deemed-paid credit
   - _Either the finished figure or the inputs - never both._
4. **Partnership audit adjustment (Form 8986)** - shown when: tick 3
   - Does it raise or lower your tax?
   - By how much? (Form 8978, line 14)
5. **Section 965 tax that became due** - shown when: tick 4
   - Deferred tax that became due in 2026
   - Section 965 installment due this year (Form 965-A), if any
   - _The 965 installment line moves here from the Schedule 2 list._
6. **Other unusual taxes - repeatable row** - shown when: tick 5
   - Which tax? (pick-list in plain words, Schedule 2 line in muted text: interest on a large installment sale; interest on timeshare / lot installment sales (dealers); recapture of a credit; extra tax on deferred pay (409A / 457A); excess benefits tax; trust accumulation distribution; insider stock pay excise tax; look-back interest; clean-energy payment recapture (Form 4255); other - describe)
   - Amount
   - (only for kinds that need them) description / form number / code / Form 4255 line
   - _'Add another tax'. Total line: 'Extra taxes entered: $X'._
7. **Net investment income tax adjustments (Form 8960) - once per return** - shown when: tick 6 AND income is above the threshold where this tax can apply (or unknown before Compute)
   - Annuities to count (line 3) - replaces our figure
   - Gains or losses to leave out (line 5b): gain / loss + amount
   - Adjustment for a partnership or S corporation interest you sold (line 5c) + Did you materially take part in its business?
   - Adjustments for foreign companies and funds (line 6)
   - Other changes to investment income (line 7)
   - Investment interest expense (line 9a) - replaces our figure
   - State, local and foreign income tax on investment income (line 9b) - replaces our figure
   - Other changes (line 10)
   - _Shown on the family-head tab only for a joint return; each 'replaces our figure' box shows the app's own figure beside it after Compute._

## Label rewrites

| Current | Proposed | Why |
|---|---|---|
| Other tax items | Rare extra taxes | Says what it is; or dissolve. |
| In 2026, did you get a refund, or tax-free help such as a scholarship, for college expenses an education credit was claimed for in an earlier year? | In 2026, did you get money back or a scholarship for college costs that you had already used for an education credit in an earlier year? | Active voice; keep the meaning. |
| Amount to pay back (the increase in the earlier year's tax) | Credit to pay back: $X (worked out from your earlier return) - change | Computed, not asked. |
| Did you sell qualified farmland to a qualified farmer and want to pay the tax on the gain in 4 yearly installments (section 1062)? | I sold farmland to a farmer and want to pay the tax on the gain over 4 years | Checklist tick; 'qualified' tests follow as questions. |
| Section 962 election / Are you a U.S. shareholder of a controlled foreign corporation making the section 962 election (corporate rate on its subpart F income and NCTI, formerly GILTI)? | I own 10% or more of a foreign company and choose to be taxed on its income at the corporate rate (section 962 election) | Plain first, official name last. |
| Did you get an excess distribution from, or sell shares of, a passive foreign investment company taxed under section 1291? | I own a foreign mutual fund or similar foreign investment company (PFIC) and got a large payout from it or sold shares | Most holders know it as a foreign fund. |
| Did you get a Form 8986 from a partnership that pushed out an audit adjustment? | A partnership sent me Form 8986 after an IRS audit of the partnership | The form number is the thing the user holds. |
| Form 8978 line 14 (negative if it lowers the tax) | Change to your tax from that form: raises / lowers it by $... | No negative-number convention. |
| Did an event in 2026 end the deferral of a section 965 net tax liability you deferred as an S corporation shareholder? | I had put off a 'section 965' tax through an S corporation, and in 2026 something ended that (for example, I sold the shares) | Example makes it recognisable; verify the example. |
| Line 13h - section 409A additional tax | Extra tax on deferred pay that broke the rules (section 409A) - shown on your W-2, box 12 code Z | Says where the user would see it; verify the box reference. |
| Line 8 - interest on deferred tax, installment sales over $150,000 | Interest on tax you put off with a large installment sale (over $150,000) | Plain; line number muted. |
| Line 13z - any other taxes / Type of tax | Another tax not listed / What is it? | Plain. |
| Line 5b - gains (negative) and losses (positive) not subject to the tax | Gains or losses that should be left out of the investment income tax (Form 8960, line 5b) | Remove the sign convention from the label. |
| Or: Form 8621 line 16e, figured another way | I already have the final tax figure from Form 8621 (line 16e) | States when to use it. |

## Notes and help

| Current | Action | Proposed |
|---|---|---|
| Taxes few people owe that no other screen asks about - paying back an education credit, foreign corporation and fund taxes, a partnership adjustment, and rare Schedule 2 and net investment income tax amounts. Most people leave this screen blank; enter only what applies to you. | shorten | Rare extra taxes. Tick anything that applies; if nothing does, you are done. |
| Household employment taxes, low-income housing and mortgage subsidy recapture, and the HSA and MSA taxes are figured on Household employees (Schedule H), Low-income housing credit recapture (Form 8611), Mortgage subsidy recapture (Form 8828), HSA (Form 8889) and Archer MSA / LTC (Form 8853). | move to help |  |
| On a joint return each spouse enters their own amounts and they are added; lines 3, 9a and 9b replace a figure we work out for the household, so enter those on one copy only. | cut | (ask these once per return instead) |
| (per-card note shown after Yes, boxNote[...]) | keep | Keep one line per block saying where the amount goes in plain words; not read in this review. |

## Hide when not relevant

| What | Hide when | The app already knows from |
|---|---|---|
| Every block on the page | its tick is not set and no saved data | this form |
| Education credit pay-back (moved to Education credits) | no Form 1098-T with a box 4 amount and no tick | Form 1098-T statements; prior-year return |
| Farmland installment election (own screen) | no Farm income / farm rental / farmland sale on Capital gain/loss or Business property sales, and no scenario tick | farm-income, farm-rental, business-property-sales forms; Select tax scenarios |
| Partnership audit adjustment tick | no Schedule K-1 (Form 1065) on file and no prior-year partnership - show only under 'show all' | K-1 statements |
| Section 965 tick | no Schedule K-1 (Form 1120-S) on file and no prior-year 965 data | K-1 statements; prior-year import |
| Net investment income tax adjustments | return income is below the threshold for that tax after Compute; spouse tab on a joint return | computed return (Form 8960 produced or not); filing status |
| Spouse copy of household-level items | filing jointly | filing status |

## Ask once

| Question | Also asked on | Should live on |
|---|---|---|
| Education credit pay-back | Education credits (Form 8863) area; Form 1098-T statement box 4 | Education credits |
| PFIC distribution also on a Form 1099-DIV | Dividend income / Form 1099-DIV statement | this block, but pick the statement from a list instead of Yes/No |
| Form 8960 lines 3, 9a, 9b | both spouses' copies of this form; investment interest also on Investment interest (Form 4952) | once per return; line 9a read from the Form 4952 screen |
| Farmland sale details (price, basis, date, gain) | Capital gain/loss or Business property sales (Form 4797) where the sale itself is reported | the sale entry; the election block points at it |
| HSA / MSA / household employment / housing recapture taxes | their own forms (already retired from this screen) | their own forms |

## Fill in for the user

| Field | From | How shown |
|---|---|---|
| Education credit pay-back amount | Form 1098-T box 4 + last year's return (existing backend computation) | worked-out amount with 'change' |
| Farmland gain, sale date, long-term flag, prices and basis | the sale entry on Capital gain/loss or Business property sales | 'From your sale of <description> - change' |
| K-1 entity name and EIN for the farmland election | Schedule K-1 statements | pick-list of K-1s |
| Section 965 installment, prior deferrals | prior-year return import | pre-ticked block with last year's figures |
| Form 8960 lines 3, 9a, 9b | the app's own computed figures | shown beside the override box after Compute |

## Input speed

- Typical user: An ordinary filer with none of these items (the overwhelmingly common case).
- Today: 0 typed; scrolls 3.7 screens (3,005 px) past 34 questions to confirm nothing applies - twice on a joint return; or skips the screen unsure (estimate).
- After: Reads six ticks in one window and moves on; or never sees the screen because nothing triggers it (estimate).
- Biggest saving: Replacing eight open cards with a six-line checklist (and hiding it when nothing triggers it).

## Quick wins

- Close every card by default behind a one-page checklist of the six gate questions in plain words.
- Gate 'Other Schedule 2 taxes' and 'Net investment income tax' behind their own ticks.
- Put Schedule 2 boxes in line order and keep the 13a and 1y pairs together.
- Reword the six gates (plain first, official term after).
- Shorten the intro; drop the five-screen cross-reference note.

## Bigger changes

- Turn the 22 Schedule 2 boxes into a repeatable 'which tax / amount' row (field restructuring - needs sign-off).
- Move education credit pay-back to Education credits and compute it from Form 1098-T box 4.
- Give farmland installment sales their own screen linked to the sale entry.
- Make the PFIC block repeatable (one card per fund).
- Ask household-level items once per return instead of on both spouses' tabs.
- Replace 'Or:' override boxes with an explicit 'I already have the final figure' branch.

## Questions for the owner

- May this screen be dissolved into the four places listed under placement?
- May the 22 fixed Schedule 2 boxes become a repeatable pick-list row (field add/delete sign-off)?
- Should PFIC be one card per fund on the input side (the return already files one Form 8621 per fund)?
- Which of these items are per person and which per return on a joint return?
- Is the education credit pay-back amount always computable, or must an override remain?

## Possible defects

- Schedule 2 boxes render out of line order (19a, 19b before 10 and 12) and split the two-part lines 13a and 1y across rows.
- Only one PFIC can be entered per person although each PFIC needs its own Form 8621.
- Field keys still carry old line numbers (schedule2Line17h... shown as 'Line 13h'; schedule2Line14... shown as 'Line 7') - harmless to users unless a key leaks into an error or flag message (not checked).
- Both the detailed inputs and the 'figured another way' override can be filled at once in the section 962 and PFIC cards; the screen does not say which is used.
- On a joint return lines 3, 9a and 9b of Form 8960 can be entered on both tabs despite the note asking for one.

## Suggestions for the standard

- A form may not open with more than one card visible unless data already exists in the others (sharpen S5/S6 for multi-topic forms).
- A fixed grid of more than about six optional amounts must become a repeatable 'kind + amount' row.
- Ban sign conventions in labels ('negative if ...'); ask direction in words.
- Rule for 'I already have the final figure' branches versus detailed inputs.
- Household-level questions appear once per return, never on both spouses' tabs.

## Tax wording to verify

- Every plain rewording here needs checking against the form instructions: 'own 10% or more of a foreign company' is a simplification of 'U.S. shareholder of a controlled foreign corporation'; 'foreign mutual fund' is the common case of a PFIC, not the definition.
- PFIC: only the section 1291 (excess distribution) regime is covered by these fields; holders with a QEF or mark-to-market election must not be led into this block.
- The farmland election (section 1062) has four eligibility tests (qualified farmland, qualified farmer, 10 years of farm use, 10-year covenant); the tick must not replace them.
- The W-2 box 12 code reference suggested for section 409A must be verified before use.
- Schedule 2 line numbers shown to the user must be the 2026 numbers; the list of line 1y codes comes from the Form 4255 instructions.

## Not checked

- Expanded capture tiles (5,268 px) were not viewed; the open state of each card was read from code and metrics. Default tiles 0 and 1 were viewed, tile 2 (rest of Form 8960 card and footer) was not.
- Per-card notes (boxNote) and help texts were not read.
- Whether the backend supports more than one PFIC from input was not checked.
- The spouse capture was compared by height and the joint note only.
- The intake spec yamls/16-tax-taxpayer.yaml was not compared with the screen.

