# Mortgage subsidy recapture (Form 8828)

- Tab: taxpayer | Section: Incomes | Form id: `form-8828`
- Component: `us-tax-ui/src/app/forms/form-form-8828.component.ts:35 (template 35-202; help data/mortgage-subsidy-help.ts)`
- Purpose: If you sold or gave away a home within about nine years of buying it with a special state or local first-time-buyer mortgage or a mortgage credit certificate, you may have to pay back part of that help.
- Who needs it: Sellers of a home bought with a tax-exempt bond mortgage or a mortgage credit certificate, sold within 9 years. Very rare.
- Proposed name: **Home sale: pay back mortgage help** - Only if you sold a home bought with a tax-exempt bond mortgage or a mortgage credit certificate (Form 8828).
- Placement: move out of Incomes; make it a follow-up of the home sale (Capital gain/loss) or a rare-situations item, hidden unless triggered.

## Scores (1 poor - 5 good)

| Area | Score | Why |
|---|---|---|
| layout | 3 | Short, two tidy cards; full-width; one orphan field; bordered dropdown and date buttons beside borderless boxes. |
| language | 2 | Good gate; then 15 labels with '(line N)', 'Adjusted qualifying income', 'Federally subsidized amount', 'QSML government lender'. |
| sections | 3 | Two sections with sensible names; 'Figuring the recapture' mixes sale figures the user knows with lender-notice figures. |
| flow | 2 | Paperwork details (issuer, lender) come before the two dates and the gain that decide whether any tax exists. |
| speed | 3 | About 14 typed fields; several could come from the home-sale entry or be skipped when no tax can arise. |
| relevance | 1 | In every household's Incomes list; almost nobody needs it. |
| consistency | 3 | Shared look; same departures; tax screen under Incomes; 'figured' in user text. |

## Today

A well-worded gate ('Did you sell or give away a home in 2026 that was financed with a tax-exempt bond mortgage or a mortgage credit certificate?') under a 60-word purpose. Yes opens two cards: 'The home and the loan' (subsidy type, address, issuer, lender, three dates) and 'Figuring the recapture' (six amounts, a percentage, a Yes/No about a 'QSML government lender'). Every label ends in a Form 8828 line number; three amounts ('Adjusted qualifying income (line 16)', 'Federally subsidized amount (line 19)', 'Holding period percentage (line 20)') come from a notice the lender gave at closing, which the screen does not mention. Notes say how long the home was held and whether tax is due. 1,479 px all open.

| Section | Opens when | Questions | Remark |
|---|---|---|---|
| Federal mortgage subsidy | always | 1 | Plain question; no required mark. |
| The home and the loan | gate = Yes | 7 | Form header order (lines 1-8); 'Original lender: name and address (line 4)' sits alone on a row. |
| Figuring the recapture | gate = Yes and the loan closed in 1991 or later | 10 | Lines 9-20; income box shows 'Figured if left blank'. |

Counts: sections 3, questions default 1, questions all open 18, help icons 19, notes 3, words all open 265, height default px 856, height expanded px 1479, first question y px 366

## Findings

- **[Medium / layout / effort M]** The white page card is 1,057 px wide and the form inside it 993 px, with no maximum width; a Yes/No question's help icon sits at the far right edge, up to 940 px away from the question it explains.
  - Evidence: data/metrics (card.w 1057, formView.w 993, maxWidth none); tiles/forms/incomes_1/form-8828.expanded.t1.png
  - Recommendation: Put the content in one reading column of about 800 px and place the help icon directly after the label text. (S2, S14)
- **[Medium / consistency / effort M]** Text and amount boxes are pale grey fills with no border (298 px wide whatever goes in them), while dropdowns and the date button have a 1 px border and white fill - two kits on one screen. Yes/No is a pair of small radio buttons.
  - Evidence: data/metrics (control borderWidth 0px); tiles/forms/incomes_1/form-8828.expanded.t1.png
  - Recommendation: Use one box style (1 px border, white, 40 px) for text, amount, select and date; size money boxes to about 160 px; make Yes/No the two-button choice. (S15, S16, S17)
- **[Medium / layout / effort M]** Reset and Save sit at the very end of the page (not sticky); on the long state the user must scroll to the bottom to save, and nothing shows where they are. 'Reset' (wipes the whole screen) is the same size as Save and sits where 'Back' would be expected.
  - Evidence: tiles/forms/incomes_1/form-8828.expanded.t1.png; form-actions bar
  - Recommendation: Sticky footer with Back / Save / Save and continue; move 'Reset this screen' into a quiet overflow action with its confirmation. (S4, S24)
- **[High / relevance / effort M]** 'Mortgage subsidy recapture (Form 8828)' is listed for every user under Incomes.
  - Evidence: tiles/forms/incomes_1/form-8828.expanded.t1.png (sidebar y 448-471)
  - Recommendation: Show only when a home sale is entered (Form 1099-S or Capital gain/loss home sale) and the person has or had a mortgage credit certificate (Mortgage interest credit screen) or answers Yes to one follow-up on the home sale. (S7)
- **[Medium / flow / effort S]** The card asks subsidy type, address, 'Bond or certificate issuer: state, city or county, agency (line 3)' and 'Original lender: name and address (line 4)' before the closing date, sale date and gain - the facts that decide whether anything is owed (no gain means no tax: the note says 'No gain on the sale (line 13), so no recapture tax.').
  - Evidence: tiles/forms/incomes_1/form-8828.expanded.t1.png (y 590-815)
  - Recommendation: Dates and gain first; say the outcome at once; collect issuer and lender only for the form. (S11, S6)
- **[High / language / effort S]** 'Adjusted qualifying income (line 16)', 'Federally subsidized amount (line 19)', 'Holding period percentage (line 20)' - nothing on screen says these are printed on the recapture notice the lender gave at closing.
  - Evidence: tiles/forms/incomes_1/form-8828.expanded.t1.png (y 1061-1180)
  - Recommendation: Add 'from the notice your lender gave you when you bought the home' to the group; line numbers in muted text. (S14, S21)
- **[Medium / language / effort S]** 'Did you pay part of the gain to a QSML government lender (a qualifying subordinate mortgage loan or grant)?' - an acronym few borrowers know.
  - Evidence: tiles/forms/incomes_1/form-8828.expanded.t1.png (y 1218)
  - Recommendation: Less common; plain wording. (S20, S6)
- **[Medium / relevance / effort M]** 'Sales price of your interest (line 9)', 'Expenses of sale (line 10)', 'Adjusted basis of your interest (line 12)' repeat the home-sale figures of Capital gain/loss; 'Modified adjusted gross income (line 15)' is an input with the placeholder 'Figured if left blank'.
  - Evidence: tiles/forms/incomes_1/form-8828.expanded.t1.png (y 980-1096)
  - Recommendation: Read the sale figures from the home sale entry; show income as a read-only line with a 'use my own number' link. (S8, S9)
- **[Low / layout / effort S]** 'Original lender: name and address (line 4)' is a 298 px box alone on its row for a value that needs a name and a full address; the 'Type of federal subsidy' dropdown is bordered while the boxes beside it are not.
  - Evidence: tiles/forms/incomes_1/form-8828.expanded.t1.png (y 688-740, 605-643)
  - Recommendation: Full-column box (or name + address); one box style. (S15, S16)
- **[Medium / other / effort S]** Result notes are small grey sentences in form language: 'There is no gain on the sale (line 13), so the lender's share does not change anything.', 'The recapture tax is figured when the return is computed (line 15 comes from your return).', 'Line 15 is not more than line 16, so no recapture tax.'
  - Evidence: tiles/forms/incomes_1/form-8828.expanded.t1.png (y 1355-1385); us-tax-ui/src/app/forms/form-form-8828.component.ts:283-289 (class section)
  - Recommendation: One clear result row in plain words ('Nothing to pay back: your income is under the limit on your lender's notice'). (S13, S20)
- **[Low / other / effort S]** The warning 'The loan closed before January 1, 1991, so recapture tax does not apply ...' covers a case that cannot occur for a 2026 sale within 9 years; no message was found in the component for the real cut-off (a sale more than 9 years after closing).
  - Evidence: us-tax-ui/src/app/forms/form-form-8828.component.ts:84-86 of the template (from code, not seen)
  - Recommendation: Replace with the 9-year message, worked out from the two dates. (S7, S24)
- **[Low / other / effort S]** Only one home can be entered; under Incomes though the result is an added tax.
  - Evidence: us-tax-ui/src/app/forms/form-form-8828.component.ts (single model h)
  - Recommendation: Acceptable for one home; move to a taxes / rare situations group. (S1)

## Proposed form

1. **Does this apply?** - shown when: Asked as a follow-up on a home sale, or prefilled when a mortgage credit certificate is known
   - Did you sell or give away a home in 2026 that you bought with a tax-exempt bond mortgage or a mortgage credit certificate?
2. **When** - shown when: Step 1 = Yes
   - Date you closed on the original mortgage
   - Date you sold or gave away the home
   - _More than 9 years apart: 'Nothing to pay back.' and stop._
3. **Your gain** - shown when: Within 9 years
   - Sale price (your share)
   - Selling costs
   - What the home cost you, plus improvements
   - _Prefilled from the home sale. No gain: 'Nothing to pay back - we still file the form for you.'_
4. **From your lender's notice** - shown when: There is a gain
   - Income limit for your family size and year of sale
   - Federally subsidized amount
   - Your income for this test (read-only, from your return)
   - _Holding-period percentage worked out from the dates. Result row: 'To pay back: $X' or 'Nothing to pay back'._
5. **Details for the form** - shown when: After the result
   - Which kind of help did you get?
   - Address of the home (prefilled)
   - Who issued the bond or certificate?
   - Original lender's name and address
   - Whose home is it? (married only)
6. **Other / less common situations** - shown when: Closed
   - You paid off or refinanced the loan before the sale (date)
   - You shared your gain with a government agency that gave you a second loan or grant (amount, date)

## Label rewrites

| Current | Proposed | Why |
|---|---|---|
| Federal mortgage subsidy | Home bought with a first-time-buyer mortgage program | Section title in plain words. |
| Type of federal subsidy (line 2) | Which kind of help did you get? A mortgage funded by tax-exempt bonds / A mortgage credit certificate (MCC) | Visible choice of two. |
| Bond or certificate issuer: state, city or county, agency (line 3) | Who issued the bond or certificate? (state, city or county and agency - on your lender's notice) | Says where to find it. |
| Closing date of the original loan (line 5) | Date you closed on the original mortgage | Plain. |
| Date of sale or other disposition (line 6) | Date you sold or gave away the home | Plain. |
| Date the loan was fully repaid, if before the sale (line 8) | Date you paid off or refinanced the loan, if before the sale (optional) | Adds the common case. |
| Sales price of your interest (line 9) | Sale price (your share) | Plain. |
| Adjusted basis of your interest (line 12) | What the home cost you, plus improvements (your share) | Explains basis. |
| Modified adjusted gross income (line 15) | Your income for this test (we take it from your return) | Not an input for most. |
| Adjusted qualifying income (line 16) | Income limit for your family size and year of sale - from your lender's notice | Says what and where. |
| Federally subsidized amount (line 19) | Federally subsidized amount - from your lender's notice | Keeps the notice's own term so the user can match it. |
| Did you pay part of the gain to a QSML government lender (a qualifying subordinate mortgage loan or grant)? | Did you have to share your gain with a government agency that gave you a second loan or grant? | No acronym. |

## Notes and help

| Current | Action | Proposed |
|---|---|---|
| If you sold or gave away a home in 2026 that was bought with a tax-exempt bond mortgage or a mortgage credit certificate in the last 9 years, part of that subsidy may have to be paid back. Your answers fill in Form 8828 (Recapture of Federal Mortgage Subsidy), and any tax is added to your return. | shorten | Sold a home you bought in the last 9 years with a state or local first-time-buyer mortgage or a mortgage credit certificate? You may have to pay back part of that help. |
| Held 4 years and 3 full months (line 7). | keep | You owned the home for 4 years and 3 months. |
| The recapture tax is figured when the return is computed (line 15 comes from your return). | shorten | We work out the amount when you compute your return, because it depends on your income. |
| Help for the gate (202 words) | shorten | Under 80 words: what the two kinds of help are, how you would know (a notice at closing), and that there is nothing to pay after 9 years or with no gain. |

## Hide when not relevant

| What | Hide when | The app already knows from |
|---|---|---|
| The form in the sidebar | No home sale entered and no mortgage credit certificate on file | Form 1099-S / Capital gain-loss home sale; Mortgage interest credit (Form 8396) screen |
| Gain and lender-notice steps | Sale date more than 9 years after closing | The two dates on this form |
| Lender-notice step | No gain | Sale figures |
| 'Whose home is it?' | Not married (already applied) | Filing status |
| Income input | Unless the user chooses to override | Computed return |

## Ask once

| Question | Also asked on | Should live on |
|---|---|---|
| Sale price, selling costs, cost basis, sale date, address of the home | Capital gain/loss (home sale) and Form 1099-S | Home sale entry; read here |
| Mortgage credit certificate issuer | Mortgage interest credit (Form 8396) - not checked in this batch | Mortgage interest credit |
| Address of the home | Address form (if the sold home was the address on file) | Offer as default |

## Fill in for the user

| Field | From | How shown |
|---|---|---|
| Sale date, price, selling costs, basis | Home sale on Capital gain/loss / Form 1099-S | Read-only with 'change on Capital gain/loss' |
| Kind of help, issuer | Mortgage interest credit screen (certificate) | Pre-selected with a sentence |
| Income for the test | Computed return (already done when left blank) | Read-only line |
| Holding-period percentage | Closing and sale dates (already worked out in one case) | Never typed |

## Input speed

- Typical user: A first-time buyer who sold after 5 years at a gain and still has the lender's notice (estimate).
- Today: 1 gate, 1 dropdown, 3 text fields, 3 dates, 6 amounts, 1 percentage, 1 Yes/No: about 14 typed fields.
- After: 2 dates, 2 amounts from the notice, 2 form details; sale figures and address prefilled: about 6 typed fields (estimate).
- Biggest saving: Stopping after two dates when the sale is outside 9 years or at no gain, and reusing the home-sale figures.

## Quick wins

- Put the three dates first.
- Add 'from your lender's notice' to the three notice amounts.
- Line numbers to muted text.
- Rewrite the result notes.
- Replace the pre-1991 warning with the 9-year rule.

## Bigger changes

- Trigger-only visibility tied to a home sale.
- Reuse the home-sale figures.
- Early stop with a clear result.

## Questions for the owner

- Should this become a follow-up question on the home sale instead of a sidebar item?
- Is one home enough (no repeat)?

## Possible defects

- No 9-year cut-off message found in the component (only the pre-1991 warning and the held-time note) - to verify in the helper that works out the result.
- 'Modified adjusted gross income (line 15)' placeholder 'Figured if left blank' looks like a disabled value in the same grey as real placeholders.

## Suggestions for the standard

- Rule: where numbers come from a paper the user holds (a lender's notice, a K-1 statement), name the paper in the group heading.
- Rule: early exit - as soon as the answers show nothing is owed, say so and stop asking.

## Tax wording to verify

- 'First-time-buyer mortgage program' is a paraphrase of a federally subsidized loan (qualified mortgage bond or MCC); keep the exact terms in help and in the two choices.
- Form 8828 must be filed even when no recapture tax is due if the home was sold within 9 years; an early stop must still collect lines 1-8.
- Refinancing or repaying the loan has its own rule (line 8 and the line 20 worksheet); moving it to less common must not hide it from people who refinanced - consider asking it as a plain Yes/No in the main flow.
- 'What the home cost you, plus improvements' approximates adjusted basis; check against the Form 8828 line 12 instructions.

## Not checked

- Married variant, pre-1991 warning, held-time note, worksheet note, result with numbers - from code, not seen.
- form-8828.expanded.t2.png (bottom 220 px: Reset / Save) not opened.
- yamls/8828-mortgage-subsidy-recapture.yaml not compared; help read for one entry only.
- Whether the result helper stops at 9 years.

