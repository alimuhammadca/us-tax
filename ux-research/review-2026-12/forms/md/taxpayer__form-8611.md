# Low-income housing credit recapture (Form 8611)

- Tab: taxpayer | Section: Incomes | Form id: `form-8611`
- Component: `us-tax-ui/src/app/forms/form-form-8611.component.ts:39 (template 39-231; help data/lihc-recapture-help.ts)`
- Purpose: For owners of low-income rental housing who claimed a special tax credit in past years and must now pay part of it back.
- Who needs it: Investors in low-income housing buildings, almost always through a partnership that sends a Schedule K-1. Very rare.
- Proposed name: **Low-income housing credit to pay back** - For owners and investors of low-income housing who must return part of an earlier credit (Form 8611).
- Placement: move out of Incomes to a rare-situations / other taxes group, hidden unless triggered.

## Scores (1 poor - 5 good)

| Area | Score | Why |
|---|---|---|
| layout | 3 | Compact; K-1 amounts fall into two columns under a three-column block; result line is small grey text. |
| language | 1 | Almost every label is a form line: 'Credit recapture percentage (line 4)', 'Unused accelerated amount, if any (line 9)', 'Line 14 step 1 decimal (e) - 0 if line 14 does not apply', 'Form 8609-A line 10 (a)'. |
| sections | 3 | One card per building with a result is right; the two paths are not visually separated. |
| flow | 2 | The deciding question (K-1 or own building) comes after ten detail fields. |
| speed | 3 | A K-1 investor needs four numbers but must first fill ten building and bond fields. |
| relevance | 1 | Listed in every household's Incomes list although perhaps one filer in many thousands needs it (estimate). |
| consistency | 3 | Shared look; no required mark on the gate; under Incomes though it is a tax. |

## Today

A gate ('Must you pay back (recapture) part of a low-income housing credit claimed in earlier years?') under a 55-word purpose. Yes opens one card per building: address, building identification number, date placed in service, a Form 8609 election question, tax-exempt bond details (issuer, date, issue, CUSIP), and only then 'Does this recapture come to you on a Schedule K-1 ...?', which decides everything that follows (4 amounts on Yes; credits, percentages, qualified-basis figures and a per-year 'Line 2 Worksheet' on No). Most labels are Form 8611 or Form 8609-A line names. A result line 'Recapture tax (line 14): $0.' closes each building. Two buildings, K-1 path: 2,123 px.

| Section | Opens when | Questions | Remark |
|---|---|---|---|
| Low-income housing credit recapture | always | 1 | No required mark; jargon '(recapture)'. |
| Building N | gate = Yes | 14 | K-1 path seen: 10 fields + 4 amounts. Direct-owner path (from code, not seen) adds about 12 fields and a worksheet per year with 6 columns. |

Counts: sections 3, questions default 1, questions all open 29, help icons 31, notes 3, words all open 350, height default px 856, height expanded px 2123, first question y px 366

## Findings

- **[Medium / layout / effort M]** The white page card is 1,057 px wide and the form inside it 993 px, with no maximum width; a Yes/No question's help icon sits at the far right edge, up to 940 px away from the question it explains.
  - Evidence: data/metrics (card.w 1057, formView.w 993, maxWidth none); tiles/forms/incomes_1/form-8611.expanded.t1.png, t2.png
  - Recommendation: Put the content in one reading column of about 800 px and place the help icon directly after the label text. (S2, S14)
- **[Medium / consistency / effort M]** Text and amount boxes are pale grey fills with no border (298 px wide whatever goes in them), while dropdowns and the date button have a 1 px border and white fill - two kits on one screen. Yes/No is a pair of small radio buttons.
  - Evidence: data/metrics (control borderWidth 0px); tiles/forms/incomes_1/form-8611.expanded.t1.png, t2.png
  - Recommendation: Use one box style (1 px border, white, 40 px) for text, amount, select and date; size money boxes to about 160 px; make Yes/No the two-button choice. (S15, S16, S17)
- **[Medium / layout / effort M]** Reset and Save sit at the very end of the page (not sticky); on the long state the user must scroll to the bottom to save, and nothing shows where they are. 'Reset' (wipes the whole screen) is the same size as Save and sits where 'Back' would be expected.
  - Evidence: tiles/forms/incomes_1/form-8611.expanded.t1.png, t2.png; form-actions bar
  - Recommendation: Sticky footer with Back / Save / Save and continue; move 'Reset this screen' into a quiet overflow action with its confirmation. (S4, S24)
- **[High / relevance / effort M]** 'Low-income housing credit recapture (Form 8611)' is a two-line item in every user's Incomes list.
  - Evidence: tiles/forms/incomes_1/form-8611.expanded.t1.png (sidebar y 430-470)
  - Recommendation: Remove from the default list; open it from a Schedule K-1 that reports recapture, from last year's return, or from 'Other / less common situations' search. (S7)
- **[High / flow / effort S]** 'Does this recapture come to you on a Schedule K-1 from a partnership, S corporation, estate or trust?' is the 10th question in the building card, after address, BIN, date, election and four bond fields.
  - Evidence: tiles/forms/incomes_1/form-8611.expanded.t1.png (y 945)
  - Recommendation: Ask it first, at form level; pre-answer Yes when a Schedule K-1 on file carries the recapture code. (S11, S5)
- **[High / language / effort S]** Labels a non-expert cannot act on: 'Must you pay back (recapture) part of a low-income housing credit ...?', 'Did you elect on Form 8609 (line 10a) to start the credit period the year after it was placed in service?', 'Unused accelerated amount, if any (line 9)', 'Did the decrease put the qualified basis below the minimum set-aside (the 20-50, 40-60 or average income test)?', worksheet columns 'Form 8609-A line 10 (a)', 'Line 14 step 1 decimal (e) - 0 if line 14 does not apply'.
  - Evidence: us-tax-ui/src/app/forms/form-form-8611.component.ts:99, 126, 159, 357-362
  - Recommendation: For the K-1 path say where on the K-1 each number is; for owners keep the form's own terms (they copy from Forms 8609 / 8609-A) but add 'copy from ...' wording and put line numbers in muted text. (S14, S20)
- **[Low / layout / effort S]** On the K-1 path the four amounts sit in two columns ('Recapture amount on the Schedule K-1 (line 8)' wraps to two lines and pushes its box lower than its neighbour) under three-column rows above.
  - Evidence: tiles/forms/incomes_1/form-8611.expanded.t1.png (y 1007-1152)
  - Recommendation: Single column of amounts with right-aligned 160 px boxes. (S15, S2)
- **[Low / other / effort S]** Result is a grey 13 px sentence: 'Recapture tax (line 14): $0.' with a help icon; with missing inputs it appends instructions ('enter line 4 or the date placed in service to figure it').
  - Evidence: tiles/forms/incomes_1/form-8611.expanded.t1.png (y 1193); us-tax-ui/src/app/forms/form-form-8611.component.ts:168-170
  - Recommendation: A clear result row: 'Tax to pay back for this building: $X', and a list of what is still needed. (S13, S24)
- **[Low / sections / effort M]** The 'Line 2 Worksheet' is a fourth level: building card > sub-heading > per-year block with a Remove button > six boxes (from code, not seen).
  - Evidence: us-tax-ui/src/app/forms/form-form-8611.component.ts:134-155
  - Recommendation: A small table (one row per year) instead of stacked blocks. (S10, S12)
- **[Low / consistency / effort S]** Date boxes show 'YYYY-MM-DD'; text placeholders are full examples ('e.g. 12 Elm St, Akron OH 44302', 'e.g. OH-25-00012') - these at least say 'e.g.'.
  - Evidence: tiles/forms/incomes_1/form-8611.expanded.t1.png (y 625)
  - Recommendation: MM/DD/YYYY; keep the 'e.g.' style and use it on sibling forms. (S15)
- **[Low / other / effort S]** Under Incomes, but the result is an added tax; the title carries the household label 'E2E' or 'E2E and spouse'.
  - Evidence: tiles/forms/incomes_1/form-8611.default.t1.png
  - Recommendation: Move to a taxes / rare situations group. (S1)

## Proposed form

1. **Does this apply?** - shown when: Form reachable only from a trigger or the rare-situations list
   - Do you have to pay back part of a low-income housing tax credit from earlier years?
2. **How you know** - shown when: Step 1 = Yes; per building
   - How do you know about it? On a Schedule K-1 / I own the building myself
   - Whose is it? (married only)
   - _Pre-answered from a Schedule K-1 on file._
3. **From your Schedule K-1** - shown when: K-1 chosen
   - Amount to pay back shown on your Schedule K-1
   - Interest on the amount paid back
   - Credits from this building you have not been able to use yet (optional)
   - Part of the amount from credits never used (optional)
   - _Result: 'Tax to pay back: $X'._
4. **Your own building** - shown when: Own building chosen
   - Credits claimed in earlier years; of those, from additions
   - Did you sell or give up the building without the steps that avoid paying back? / Did the low-income share fall below the minimum?
   - Qualified basis at the end of 2025 and of 2026; additions after the first year
   - Percentage to pay back (looked up)
   - Earlier-year table from Forms 8609-A
   - Interest; unused credits
   - _Owners copy from Forms 8609 and 8609-A - keep the forms' terms here._
5. **Building details the form needs** - shown when: After step 3 or 4
   - Address of the building
   - Building identification number (BIN)
   - Date the building opened (placed in service)
   - Did the credit period start the year after it opened?
   - Financed with tax-exempt bonds? - issuer, date, name of issue, CUSIP
   - _Identity last, numbers first._

## Label rewrites

| Current | Proposed | Why |
|---|---|---|
| Must you pay back (recapture) part of a low-income housing credit claimed in earlier years? | Do you have to pay back part of a low-income housing tax credit from earlier years? (Usually you learn this from a Schedule K-1 or from the building's records.) | Plain, with where the user would know it from. |
| Does this recapture come to you on a Schedule K-1 from a partnership, S corporation, estate or trust? | How do you know about it? On a Schedule K-1 / I own the building myself | A choice, asked first. |
| Recapture amount on the Schedule K-1 (line 8) | Amount to pay back shown on your Schedule K-1 | Line number to muted text. |
| Unused accelerated amount, if any (line 9) | Part of that amount from credits you never used (optional) | Check wording against the form. |
| Interest on the recapture (line 11) | Interest on the amount paid back | Plain. |
| Credits for this building you could not use in earlier years | Credits from this building that you have not been able to use yet | Plain. |
| Building identification number (BIN) | Building identification number (BIN) - on Form 8609 or the Schedule K-1 statement | Says where to find it. |
| Did you elect on Form 8609 (line 10a) to start the credit period the year after it was placed in service? | Did the credit period start the year after the building opened? (Form 8609, line 10a) | Shorter. |
| Credit recapture percentage (line 4) | Percentage to pay back (leave blank - we look it up from the date the building opened) | Uses the app's lookup. |
| Line 14 step 1 decimal (e) - 0 if line 14 does not apply | Form 8609-A line 14, step 1 decimal (enter 0 if line 14 was not used) | Consistent with the other column names. |

## Notes and help

| Current | Action | Proposed |
|---|---|---|
| If part of the low-income housing credit you claimed in earlier years must be paid back in 2026 - because a building's qualified basis went down or it was sold or disposed of - enter each building here. Each one is reported on its own Form 8611 (Recapture of Low-Income Housing Credit), and the tax is added to your return. | shorten | Only if you must pay back part of a low-income housing credit from earlier years. Most people who need this were told on a Schedule K-1. |
| One worksheet for each earlier year in which line 7 of Form 8609-A was completed, from that year's Form 8609-A. | keep | Add one row for each earlier year where Form 8609-A line 7 was filled in; copy the numbers from that year's form. |
| Help for the gate (180 words) | shorten | Under 80 words: what recapture is, who gets it (owners and investors of low-income housing), where the number comes from. |

## Hide when not relevant

| What | Hide when | The app already knows from |
|---|---|---|
| The form in the sidebar | No Schedule K-1 with a housing-credit recapture code, no Form 8611 or 8586 history, not opened from rare situations | Statements: Schedule K-1 (1065 box 20, 1120-S box 17 - codes to confirm); prior-year return |
| 'Whose is it?' | Not married (already applied) | Filing status |
| Owner-path fields | Schedule K-1 chosen (already applied) | fromK1 on this form |
| Bond fields | Not bond-financed (already applied) | taxExemptBonds on this form |

## Ask once

| Question | Also asked on | Should live on |
|---|---|---|
| Recapture amount | Schedule K-1 statement entry (if the K-1 screen captures the code - not checked) | Schedule K-1; shown read-only here |

## Fill in for the user

| Field | From | How shown |
|---|---|---|
| K-1 or own building | Schedule K-1 on file with the recapture code | Pre-answered sentence |
| Recapture amount | Schedule K-1 box amount | Read-only with source |
| Building address, BIN, dates, bonds | Last year's Form 8611 / low-income housing credit entries | Offered per building |
| Percentage to pay back | Date placed in service (already looked up) | Shown as a fact, not a placeholder |

## Input speed

- Typical user: A limited partner with one Schedule K-1 showing recapture (estimate).
- Today: 1 gate, 3 text fields, 1 date, 2-3 Yes/No, up to 4 bond fields, then 2-4 amounts: about 9 typed fields, 4 clicks.
- After: 1 gate, 1 choice, 2 amounts, then 3 building details: about 5 typed fields, 2 clicks (estimate).
- Biggest saving: Removing the form from everyone else's list; K-1 question first.

## Quick wins

- Move the Schedule K-1 question to the top of the building card.
- Reword the gate; put line numbers in muted text.
- Make the result line prominent.

## Bigger changes

- Trigger-only visibility.
- Prefill from Schedule K-1.
- Worksheet years as a table.

## Questions for the owner

- May rare recapture forms (8611, 8828) leave the default sidebar and be reached from a 'less common situations' list or search?

## Possible defects

- Result sentence mixes a result with to-do text ('enter line 4 or the date placed in service to figure it') - form-form-8611.component.ts around line 300-305.
- Gate has no required mark although an unanswered gate is reported at save.

## Suggestions for the standard

- Rule for expert-only forms copied from another IRS form: keep the source form's terms, say 'copy from Form X line Y', and do not attempt plain rewrites of defined terms.
- Rule: trigger-only forms - a form with no general audience is listed only when a statement or prior-year fact calls for it.

## Tax wording to verify

- 'Unused accelerated amount' (line 9) and 'qualified basis' are defined terms; the plain versions offered are approximate and must be checked against the Form 8611 instructions.
- Which Schedule K-1 codes carry the recapture differs by entity type - confirm before using them as a trigger.
- Form 8611 identity lines (address, BIN, date, bonds) are required on the form even on the K-1 path; reordering must not drop them.

## Not checked

- Direct-owner path, Line 2 Worksheet, line 6 note, married 'Whose is it?' - from code, not seen (capture used the K-1 path, unmarried).
- yamls/8611-lihc-recapture.yaml not compared; help read for the gate only.
- Whether the Schedule K-1 screens capture the recapture code.

