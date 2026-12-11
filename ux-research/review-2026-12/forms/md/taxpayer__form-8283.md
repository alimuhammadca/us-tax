# Noncash charity (Form 8283)

- Tab: taxpayer | Section: Deductions | Form id: `form-8283`
- Component: `C:/us-tax/us-tax-ui/src/app/forms/form-form-8283.component.ts:41`
- Purpose: List the things (not money) you gave to charity - clothes, furniture, a car, shares - so the paper the IRS wants for gifts over $500 can be filled in.
- Who needs it: People who itemize deductions and gave more than $500 of goods or property to charity in the year. Occasional (common among itemizers, but most filers take the standard deduction).
- Proposed name: **Things you gave to charity** - List clothes, furniture, cars, shares or other items you gave to charity in 2026 (Form 8283, needed above $500).
- Placement: stay as its own form but open it from the charity part of Standard or itemized deductions as well ('List the things you gave'); rename; reason: it is the detail behind one line of that screen and should not be found separately under a form number.

## Scores (1 poor - 5 good)

| Area | Score | Why |
|---|---|---|
| layout | 3 | Clean three-column grid, but two box styles side by side (grey borderless inputs, white bordered selects 36 px vs 41 px high), a tick box sitting in a field slot, and a full-width 943 px description. |
| language | 3 | Among the plainest in the section ('Date you got it', 'How you got it', 'If the charity paid you for it'), but the cross-screen note, 'private non-operating foundation', 'cost or adjusted basis', 'Section B, Part II' and line numbers '(line 4b)' are not. |
| sections | 3 | One card per gift is right; the appraisal part adds a sub-heading with form part numbers; verdict notes pile up at the bottom of the card. |
| flow | 3 | Charity before the item, and the two rarest yes/no questions (family foundation; traded shares) before the type of property that would answer one of them. |
| speed | 2 | Every amount is entered twice (here and on Standard or itemized deductions) and the screen then polices the difference; a bag of clothes needs about 11 answers. |
| relevance | 3 | Good gate and good conditional questions, but shown to people who take the standard deduction and to people under $500, for whom nothing here is filed. |
| consistency | 3 | Shared frame and gift cards with Clear + Remove (with confirmation); but 'Select or type' editable selects exist only here, Part II fields have no help icon, and Add sits outside the last card. |

## Today

The screen opens with a two-line paragraph and a card 'Noncash gifts' with one Yes/No: 'Did you give property other than cash to a charity in 2026?'. Yes shows a 271-character note in the same card ('The deduction is figured from the noncash amounts on Standard or itemized deductions (none entered yet); this list is what Form 8283 reports about each gift ...') and a 'Gift 1' card. Each gift asks charity name and address, a full-width description, two yes/no questions, then a 3-column grid of dates, 'How you got it', cost, value, 'How the value was found' and a bargain-sale amount; more questions appear by type (vehicle, clothing, appraisal, partial interests). A grey verdict line tells the user 'Form 8283 Section A' or 'Section B ... a qualified appraisal is needed'. The amounts themselves must also be typed on another screen, Standard or itemized deductions.

| Section | Opens when | Questions | Remark |
|---|---|---|---|
| Noncash gifts | always | 1 | Card + Clear around one Yes/No, then a long cross-screen note and (when they disagree) a warning. |
| Gift 1, Gift 2 ... (title becomes the description once typed) | Gate Yes; 'Add a gift' | 12 | 12 questions on the simplest path, about 24 on the appraisal path; each card 611 px tall on the short path. |

Counts: sections 3, questions default 1, questions all open 25, help icons 25, notes 2, words all open 275, height default px 856, height expanded px 1958, first question y px 346

## Findings

- **[High / speed / effort L]** The gift values are typed twice. This screen says: 'The deduction is figured from the noncash amounts on Standard or itemized deductions (none entered yet); this list is what Form 8283 reports about each gift (the part given in a bargain sale is deducted from this list). Listed here: $0.00.' and warns 'Standard or itemized deductions has $X of noncash gifts, more than this list ($Y)' or 'No noncash amounts are entered on Standard or itemized deductions, so none of these gifts is deducted.'
  - Evidence: component deductionNote :371-375, listWarning :376-384; tiles/forms/deductions_4/form-8283.expanded.1.png y 440-470; findings/deductions.md DE-11
  - Recommendation: One owner: the gift list. Standard or itemized deductions shows 'Goods and property given to charity: $1,240 - from your list of gifts - change'. Delete the note and both warnings. (S8, S26)
- **[High / relevance / effort M]** Anyone who gave a bag of clothes answers Yes and gets the full list, though the form is filed only when noncash gifts total more than $500 (the subtitle says so) and only matters when the person itemizes.
  - Evidence: noncashCharitySubtitle; gate :60; component reads standard-deductions-* and filing-status but uses them only for the note
  - Recommendation: Ask first 'About how much were the things you gave worth in total?' with two choices ($500 or less / more than $500). At $500 or less ask one amount and stop. When the return takes the standard deduction, say 'These gifts will not change your tax this year' before asking for detail. (S5, S6, S7)
- **[Medium / flow / effort M]** Inside a gift the order is: charity name, charity address, description, 'Is the charity a private non-operating foundation (for example a family foundation)?', 'Is it stock, bonds or mutual fund shares traded on an exchange?', then 'Type of property'. The two yes/no questions are rare-Yes and come before the type list, which could answer the second one.
  - Evidence: component :93-125; expanded.1.png y 768-860
  - Recommendation: Start with 'What did you give?' (type list including 'Shares traded on a stock exchange'), then value and dates, then the charity. Move the family-foundation question into the charity part, asked only for the types where it changes the result (from code: it hides the 'own exempt purpose' question). (S11)
- **[Medium / reveal / effort S]** 'If the charity paid you for it: the amount paid' is always open in each gift, and 'Your cost or adjusted basis' and 'How you got it' are asked for every item including a bag of used clothes.
  - Evidence: component :186-218; expanded.1.png y 1054-1125
  - Recommendation: Put the bargain-sale amount behind 'Did the charity pay you anything for it?' under less common. Check against the Form 8283 instructions whether cost and how-acquired may be left out for Section A items valued at $500 or less, and hide them when allowed. (S6, S26)
- **[Medium / language / effort S]** Technical terms without a plain version on screen: 'private non-operating foundation', 'Your cost or adjusted basis', 'Fair market value when given', 'qualified appraisal', 'Partial interests and conditions (Section B, Part II)', 'Amount deducted for it in earlier years (line 4b)', 'Is there a restriction, temporary or permanent, on the charity's right to use or dispose of it (line 5a)?'
  - Evidence: component :93, :187, :195, :221, :226-241
  - Recommendation: See label_rewrites; drop '(line 4b)' style references and the Section/Part heading. (S14, S20)
- **[Low / layout / effort S]** 'Date you got it' has a date box with a tick box under it, 'Various dates (similar items, all held at least 12 months)'; when ticked the date box disappears and the tick box floats alone in the field slot, wrapping to two lines. Date placeholders read 'YYYY-MM-DD'.
  - Evidence: component :152-161; expanded.1.png y 915-945 (tick box alone under the label)
  - Recommendation: Offer the choice first as two options ('One date' / 'Several dates over time') and show the date box only for the first; dates as MM/DD/YYYY. (S15, S17)
- **[Low / consistency / effort S]** 'How you got it' and 'How the value was found' are editable selects with the placeholder 'Select or type' - a control used nowhere else in Deductions - drawn with a white fill and a 1 px border, 36 px high, beside grey borderless 41 px inputs.
  - Evidence: component :168-169, :201-202; metrics form-8283.expanded.json controlHeights 41 x14, 36 x4; expanded.1.png y 907-1022
  - Recommendation: Plain select with an 'Other' option that reveals a text box; one box style for all controls. (S16)
- **[Medium / other / effort M]** The per-gift verdict is a grey sentence at the very bottom of the card: 'Form 8283 Section A.' or 'Form 8283 Section B - with the other art given ($7,000 in all): over $5,000, so a qualified appraisal is needed, signed by the appraiser, and the charity signs too.' Up to four more grey notes and a warning can follow it (Form 1098-C match, art over $20,000, Part III statement, not deductible).
  - Evidence: component :245-256; verdictNote :394-402
  - Recommendation: Tell the user what they must do, not which section: a short checklist under the value - 'Keep the receipt' / 'You need a written appraisal and the charity's signature'. Show 'not deductible' at the question that caused it. (S13, S21, S23)
- **[Medium / prefill / effort M]** For a vehicle the user types the VIN ('Vehicle identification number (VIN)', placeholder 'Not needed with the Form 1098-C') and the app then matches it to a Form 1098-C on file and says which one. Charity name, date and value are on that statement too.
  - Evidence: component :130-140, :246, ngOnInit :441-447 (loads 1098-c entries)
  - Recommendation: When a Form 1098-C is on file, offer 'Add the vehicle from Form 1098-C (<charity>)' and fill charity, date, VIN and sale price from it. (S8, S9)
- **[Medium / sections / effort M]** There is no total. 'Listed here: $0.00' is inside the long note in the gate card; the gift cards collapse nowhere, so three gifts make a page over 2,500 px (estimate from 611 px per short-path card).
  - Evidence: metrics: Gift cards 610.6 px each; expanded.1.png
  - Recommendation: Collapsed summary row per gift ('Used winter coats - Harbor Thrift Shop - $240') and a running 'Total given: $...' above Add. (S12, S13)
- **[Low / accessibility / effort S]** The seven 'Partial interests' text boxes and the amount box have labels but no help icon, while every other field has one; the Part II yes/no questions all open one popup. Help icons are click-only <i> elements (from code).
  - Evidence: p2Text template :281-286 (no icon); p2YesNo opens 'sectionBPartII'
  - Recommendation: Consistent help; real buttons. (S21, S25)
- **[Low / language / effort S]** Sidebar 'Noncash charity (Form 8283)', title 'Noncash charity (E2E)', first card 'Noncash gifts', link text 'Standard or itemized deductions'. 'Noncash' is the form's word, not the user's.
  - Evidence: shell.component.ts:1059; component :45, :54
  - Recommendation: 'Things you gave to charity' everywhere, with '(Form 8283)' small. (S1, S14, S20)

## Proposed form

1. **Did you give things to charity?** - shown when: Always (or reached from 'Gifts to charity' on Standard or itemized deductions)
   - In 2026, did you give things - not money - to a charity?
   - Were they worth more than $500 in total? ($500 or less / more than $500)
   - _$500 or less: one amount box 'Total value of what you gave' and done. If the return takes the standard deduction: 'These gifts will not change your tax this year - you can skip the details.'_
2. **Gift 1 - <what> - <charity> - $<value>** - shown when: More than $500
   - What did you give? (type list, incl. shares traded on an exchange and vehicle)
   - What was it, and what condition was it in?
   - Who gave it? (married only)
   - What it was worth when you gave it
   - How did you work out the value?
   - Date you gave it
   - _Titled item card, collapsed summary when not edited. Vehicle with a Form 1098-C on file: 'Fill from Form 1098-C'._
3. **How you came to own it** - shown when: When the form needs it (value over $500, or any Section B item - rule to confirm)
   - When did you get it? (one date / several dates)
   - How did you get it? (bought, gift, inherited, exchange, made it, other)
   - What you paid for it
   - _Sub-group heading inside the gift card, not a nested card._
4. **The charity** - shown when: Inside each gift
   - Charity's name
   - Charity's address (street, city, state, ZIP as separate boxes)
   - Is it a private family foundation? (only for the types where it matters)
   - Will the charity use the item itself? (art, collectibles and similar only)
   - _Offer charities already typed in other gifts or on the cash-gifts part of Standard or itemized deductions._
5. **Type-specific questions** - shown when: By type and value (as today)
   - Clothing / household: in good used condition or better?
   - Vehicle: VIN (or from Form 1098-C)
   - Over $5,000 group: do you have a written appraisal?
   - _Each shows a 'What you need to keep or attach' checklist instead of 'Section A / B'._
6. **Less common** - shown when: Closed disclosure per gift
   - Did the charity pay you anything for it? -> amount
   - Did you give only part of it? -> earlier deductions, earlier charity, where it is kept, who has it
   - Any conditions on how the charity may use it, or rights given to someone else?
   - _A Yes on conditions shows 'Attach a statement explaining the conditions'._
7. **Total** - shown when: Below the list
   - _'Total given: $...' and Add another gift; the total feeds Standard or itemized deductions. Sticky footer._

## Label rewrites

| Current | Proposed | Why |
|---|---|---|
| Did you give property other than cash to a charity in 2026? | In 2026, did you give things - not money - to a charity? (clothes, furniture, a car, shares, art) | 'Property other than cash' is form language; examples make it instant. |
| Is the charity a private non-operating foundation (for example a family foundation)? | Is the charity a private family foundation? (Most charities are not.) | Leads with the example; tells the user the usual answer. |
| Is it stock, bonds or mutual fund shares traded on an exchange? | (fold into 'What did you give?' as the option 'Shares, bonds or mutual funds traded on a stock exchange') | One question instead of two. |
| Description and condition of the property | What was it, and what condition was it in? | A question; keeps the placeholder example. |
| Your cost or adjusted basis | What you paid for it (your cost) | 'Adjusted basis' explained in help. |
| Fair market value when given | What it was worth when you gave it | Plain; 'fair market value' in muted text. |
| How the value was found | How did you work out the value? | Question form. |
| If the charity paid you for it: the amount paid | Did the charity pay you anything for it? (Yes shows: Amount they paid you) | Rare; should not be an always-open box. |
| Will the charity use the item for its own exempt purpose (not sell it or use it for something unrelated)? | Will the charity use the item itself in its work, rather than sell it? | Shorter; 'exempt purpose' is jargon. |
| Do you have a qualified appraisal for it? | Do you have a written appraisal from a qualified appraiser? | Says what the paper is. |
| Partial interests and conditions (Section B, Part II) | Shares of an item, and conditions on the gift | No Section / Part numbers. |
| Did you give less than your entire interest in this property (for example a half share)? | Did you give only part of it (for example a half share) and keep the rest? | Plain. |
| Amount deducted for it in earlier years (line 4b) | How much have you already deducted for this item in earlier years? | Drop the line number. |
| Various dates (similar items, all held at least 12 months) | Bought at several different times (all owned for at least a year) | Plain. |
| Given by | Who gave it? | Question form; options You / Your spouse / Both of you are good. |

## Notes and help

| Current | Action | Proposed |
|---|---|---|
| List each gift of property - not cash - that you gave to a charity in 2026: clothing, household items, stock, a car, art. When these gifts add up to more than $500, they are listed on Form 8283 (Noncash Charitable Contributions), which goes with your return. | shorten | List the things you gave to charity in 2026. The IRS wants this list when they add up to more than $500. |
| The deduction is figured from the noncash amounts on Standard or itemized deductions (none entered yet); this list is what Form 8283 reports about each gift (the part given in a bargain sale is deducted from this list). Listed here: $0.00. | cut | (Not needed once the list is the only place the amounts are entered. Replace with a running total: 'Total given: $...'.) |
| Form 8283 Section B - with the other art given ($7,000 in all): over $5,000, so a qualified appraisal is needed, signed by the appraiser, and the charity signs too. | shorten | Because your art gifts total $7,000 (over $5,000) you need: a written appraisal, the appraiser's signature and the charity's signature on Form 8283. |
| Valued at $500 or less, it is listed in Form 8283 Section B Part III (Taxpayer (Donor) Statement) - sign that statement before you file. If this row covers several items, enter them as separate rows so each item's value is known. | shorten | You must sign a short statement on Form 8283 for this item before you file. Enter each item on its own row. |
| Clothing and household items not in good used condition can't be deducted unless one item is claimed at more than $500 with a qualified appraisal. Leave it out of the amounts on Standard or itemized deductions. | shorten | Not deductible: clothes and household items must be in good used condition (unless one item is worth over $500 and has an appraisal). We will leave it out. |

## Hide when not relevant

| What | Hide when | The app already knows from |
|---|---|---|
| The detailed list | Total is $500 or less | new first question on this form |
| The whole form (soft hide: one line with a link) | The return takes the standard deduction and the user has not chosen to itemize | standard-deductions-taxpayer form / computed return (already read in ngOnInit) |
| 'Who gave it?' | Not married (already done via married) | filing-status form |
| 'Will the charity use the item itself?' | Type is not a physical item, or the charity is a private foundation (already done) | propertyCategory, doneePrivateFoundation |
| VIN | A matching Form 1098-C is on file | 1098-c statement entries (already loaded) |
| Bargain sale, partial interest, conditions | 'Less common' not opened | n/a |

## Ask once

| Question | Also asked on | Should live on |
|---|---|---|
| Value of noncash gifts | Standard or itemized deductions - 'Gifts of property (clothing, household goods)', 'Appreciated property held over a year (value)' (sd-charity.component.ts) | This gift list; the deductions screen shows the total read-only with a link |
| Donated vehicle | Standard or itemized deductions 'Vehicle n' rows; Form 1098-C statement | Form 1098-C statement when on file, otherwise this list |
| Charity name and address | Possibly the cash-gift rows on Standard or itemized deductions (not checked) | A shared list of charities typed once |

## Fill in for the user

| Field | From | How shown |
|---|---|---|
| Vehicle gift: charity, date, VIN, value | Form 1098-C on file | 'From Form 1098-C (<charity>) - change' |
| Who gave it? | Not married: you | Not asked (as today) |
| How did you work out the value? | Type of property (clothing -> 'Thrift shop value', traded shares -> 'Stock market price', vehicle -> 'Used car guide') | Pre-selected suggestion the user can change (safe default: it is descriptive, not a tax position) |
| Charity | Charities already entered in other gifts | Suggestions while typing |

## Input speed

- Typical user: An itemizer who gave three bags of clothes and some furniture to one thrift shop over the year, about $800 in all
- Today: Estimate: per gift 6 typed fields, 2 selects, 2 dates and 3-4 yes/no clicks (about 13 answers), times 2-3 gifts; plus re-typing the totals on Standard or itemized deductions; about 2.5-3 windows of scrolling.
- After: Estimate: 2 clicks to get in; per gift 4 typed fields, 2 selects, 1 date, 1 click (about 8 answers); charity picked from suggestions on the second gift; no re-typing.
- Biggest saving: Entering the amounts once instead of on two screens, and the $500 short path.

## Quick wins

- Rename to 'Things you gave to charity'.
- Move 'Type of property' above the two yes/no questions.
- Put the bargain-sale amount behind a yes/no.
- Replace 'Section A / Section B' verdicts with what the user must do.
- Show 'Total given' above 'Add a gift'; drop '(line 4b)' etc.

## Bigger changes

- Single entry of the amounts: this list feeds Standard or itemized deductions.
- $500 short path and a standard-deduction notice before the detail.
- Fill vehicles from Form 1098-C.
- Collapsible gift cards with summary lines.

## Questions for the owner

- May the gift list become the only place noncash gift amounts are entered (changes the Standard or itemized deductions screen)?
- For gifts of $500 or less in total, is one total amount enough for the app, or does it still want the list for its records?

## Possible defects

- Gate card can show a note and a warning that contradict the user's sense of done-ness: with gifts listed but nothing on the other screen it says 'none of these gifts is deducted' - correct today, but a trap created by double entry.
- Part II text and amount fields have no help icon although the popup 'sectionBPartII' exists (p2Text template).
- Editable select values are free text ('Select or type'); typed variants are stored as typed, so the same method can be saved in different spellings (from code, effect on the printed form not checked).
- 'Date you got it' with 'Various dates' ticked leaves a label with no input under it.

## Suggestions for the standard

- A rule for detail lists that feed another form's line: the list owns the number, the other form shows it read-only (extends S8 to amounts).
- A pattern for 'what you must keep or attach' checklists produced by answers (appraisal, signatures, statements).
- A rule for 'date or several dates' inputs.

## Tax wording to verify

- 'Fair market value', 'cost or adjusted basis' and 'qualified appraisal' are the form's terms; keep them in muted text or help beside the plain wording.
- Whether cost, date acquired and how acquired may be omitted for items of $500 or less must be checked in the Instructions for Form 8283 before hiding them.
- 'Private non-operating foundation' is narrower than 'family foundation'; the plain wording must not turn operating foundations into Yes.
- The $500 filing threshold applies to the total deduction for all noncash gifts, and the over-$5,000 test groups similar items - the short path must use the same totals the calculation uses.

## Not checked

- The captured expanded state answered 'traded on an exchange' Yes, so the type list, vehicle, clothing, appraisal and Part II questions were read from code, not seen.
- Help popups (19 items) not read in full; not seen rendered.
- How Standard or itemized deductions renders the matching amounts.
- Word count is an estimate (rendered characters / 6); the multi-gift page height is an estimate.
- Keyboard behaviour; intake YAML (8283-noncash-charitable-contributions.yaml) not compared line by line.

