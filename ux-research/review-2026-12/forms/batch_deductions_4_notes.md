# Batch deductions_4 - notes across the 8 forms (2026-12-11, analysis only)

Forms: Advanced manufacturing production credit (Form 7207), Carbon oxide sequestration credit (Form 8933), Business interest
limit (Form 8990), Noncash charity (Form 8283), Self-employed health insurance and retirement plans, Alternative fuel vehicle
refueling credit (Form 8911), Credit for the elderly or disabled (Schedule R), District of Columbia homebuyer credit (Form 8859).
One JSON per form in `forms/json/taxpayer__<form_id>.json`. Tiles in `tiles/forms/deductions_4/`.

## Scores (1 poor - 5 good; sum of 7)

| Form | Layout | Language | Sections | Flow | Speed | Relevance | Consistency | Sum |
|---|---|---|---|---|---|---|---|---|
| Carbon oxide sequestration (8933) | 2 | 1 | 2 | 2 | 2 | 1 | 3 | 13 |
| Business interest limit (8990) | 2 | 1 | 2 | 2 | 2 | 2 | 2 | 13 |
| Advanced manufacturing (7207) | 2 | 2 | 2 | 2 | 2 | 1 | 3 | 14 |
| Alternative fuel refueling (8911) | 2 | 3 | 2 | 2 | 2 | 3 | 2 | 16 |
| Self-employed health / retirement | 3 | 3 | 3 | 2 | 3 | 2 | 3 | 19 |
| Noncash charity (8283) | 3 | 3 | 3 | 3 | 2 | 3 | 3 | 20 |
| Elderly or disabled (Schedule R) | 3 | 3 | 3 | 3 | 4 | 2 | 3 | 21 |
| DC homebuyer credit (8859) | 3 | 3 | 3 | 4 | 4 | 1 | 3 | 21 |

## Patterns seen in all eight (from the screenshots and metrics)

1. **Same closed state everywhere.** Each form opens 856 px tall with: title + person name in brackets ("(E2E)"), a 2-3 line
   grey paragraph (242-365 characters), one card holding a single Yes/No with its own title and Clear button, Reset and Save.
   First question at y 346-375 px (S3 met). The card around one yes/no breaks S10 on all 8.
2. **Relevance is the weakest score.** Six of the eight are listed for every filer on both tabs although the app holds the fact
   that rules them out: no business (7207, 8933, 8990, self-employed), age and income (Schedule R), last year's return (8859).
   Only Noncash charity and the charger credit are reasonable to offer widely, and both lack a threshold / date rule in the gate.
3. **No reading column.** Content is 993 px wide inside a 1,057 px card on all 8 (no max width); field widths are whatever the
   grid gives: 460 px (two columns: 7207, 8933), 298 px (three columns: 8990, 8283, self-employed, Schedule R, 8859), 288 / 248 px
   (charger credit, nested card). Unit counts and percentages sit in 298-460 px boxes (S2, S15).
4. **Two box styles on one page.** Text and number inputs: grey fill rgb(249,250,251), transparent border, 41 px. Selects:
   white, 1 px border, 36-39 px. Seen side by side on 8283, self-employed, 7207 (S16).
5. **Dates in machine format.** Placeholder "YYYY-MM-DD" on every date box (7207, 8933, 8283, 8911) and "Born 1990-01-01" on
   Schedule R (S15).
6. **Blockers and disqualifiers come last and look like ordinary questions.** 7207 (3 questions that stop the return), 8933
   (5), charger credit (4 "gets no credit" answers after address, coordinates and cost). The consequence is in help only, or
   a small orange line that closes nothing.
7. **No outcome shown, or shown as a line reference.** None for self-employed, charger credit, Schedule R, 8859. "Credit (Form
   7207 line 8a): $0", "Credit (Form 8933 line 9): $0", "Deductible this year (line 34): $0" for the others. Result lines use
   three different styles (16 px black, 13.6 px grey, pale grey).
8. **Imports and figured values are described, not displayed.** "Figured if left blank" (10 boxes on 8990), "When last year's
   return was done here and this is blank, it is filled from line 4 of its Form 8859", "The limits come from the business
   income entered on ...". The good counter-example is Schedule R's age line and the charger credit's "Construction began
   before January 29, 2023, so ..." sentence.
9. **Pale notes.** `section-instructions` notes measure rgb(148,163,184) on white, about 2.6:1 (calculated) - on Schedule R,
   8859, 8933 - and they carry real obligations (Form 7220 must be attached; the age rule).
10. **Form line / part / column numbers in user text.** 7207 (every unit label, "Part III", "Part IV"), 8933 ("(line 1)"),
    8990 (all 22 labels, "column c"), 8283 ("Section B, Part II", "(line 4b)"), Schedule R ("signed on line B"), 8859 ("line 4 of
    your 2025 Form 8859").
11. **Repeated rows are built five ways in eight forms.** Full section card per item with Clear + Remove and confirmation
    (7207 facility, 8933 facility, 8283 gift); card nested in a section card (8911 property); bordered `bi-item` with unstyled
    native buttons and no confirmation (8990); bare grid row with Remove in the label row (7207 minerals); grid row with Remove
    in the third column (self-employed long-term care); Remove on a radio line (7207 vessels).
12. **Spouse copies.** Six forms have a full second copy on the spouse tab. Two make the tabs depend on each other for one
    credit (Schedule R: "answer Yes there too, or your spouse's answers here aren't used"; 8859: "isn't in the Family Head's
    amount"). 8283 shows the better pattern: one form per return with "Given by".
13. **Help icon inflation.** 17-41 icons per form opening 4-22 distinct popups (7207: 40 icons, 10 popups). Icons are `<i
    role="button" tabindex="0">` with a click handler only (from code; keyboard not tested).

## Merge / split / move

- **Move out of the default list into a "Business credits" chooser** (shown only when the return has a business or a K-1):
  7207, 8933 - together with Form 7210 and the own-business credits from other batches. They should share one facility block
  (address, coordinates, owner, registration number, elective payment) - today three near-copies with small differences.
- **8990**: keep as its own form under a Business group; hide unless a business, a K-1 or a carried-forward amount exists.
- **8859**: merge into one "Carried over from earlier years" screen (with Form 8834, general business credit carryovers,
  prior-year minimum tax, the carryover parts of 8396 and home energy). No sidebar item of its own.
- **Schedule R**: one screen per return with a block per spouse; list only for age 65+ or indicated disability.
- **8283**: stays, renamed "Things you gave to charity", and becomes the single owner of noncash gift amounts (today typed
  again on Standard or itemized deductions).
- **Self-employed health / retirement**: stays; reached from Business income / Farm income as the next step; split its gate
  into two ticks.
- **8911**: stays, renamed "Home EV charger credit", grouped with Clean vehicle credit and Electric vehicle credit.

## Suggestions for the standard

- S-new: a form with fewer than about three questions is a row on a shared screen, not a sidebar item.
- S-new: business-only forms never appear in the default list; one chooser, shown when a business exists.
- S-new: questions whose answer ends the form (not supported / not eligible) come first, say so on screen, and close what
  follows; eligibility checks are phrased so Yes always means "qualifies".
- S-new: imported and figured values are displayed with amount + source + "change"; never an empty box with a placeholder or a
  note saying "if blank, it is filled".
- S-new: every form shows its outcome once computed (amount, or the plain reason for none), in one result-block style.
- S-new: quantity fields carry the unit as a suffix beside the box, not in the label.
- S-new: placeholders never carry rules ("Optional", "If any", "Only for ..."); rules go in the label or under the box.
- S-new: papers the user must attach themselves (Form 7220, appraisals, statements) appear as one end-of-form checklist.
- S-new: never ask "Do you want to claim ...?" when the app can decide.
- S12 addition: shared button styles must come from the shared stylesheet (8990 shows what happens when a form forgets its
  private copy).
- S15 addition: a pattern for "one date or several dates" and for a month picker ("any month?" -> "All year" -> grid).

## Possible defects worth a ticket (details in each JSON)

1. 8990: "Remove", "Add a partnership", "Add an S corporation" render as unstyled native buttons (seen).
2. 8990: gate and subtitle omit the partner-with-excess-business-interest-expense case that the screen's own help names.
3. 8990: spouse copy never loads figured values or the imported carryforward (code: `person === 'taxpayer'` only).
4. Self-employed: with no spouse, label reads "Long-term care premiums paid for spouse or a dependent" and "spouse" is a
   selectable covered person; "if both of you are self-employed" share box shown (seen).
5. 8933: sub-heading "The industrial facility" is also shown for an electricity-generating facility; the wage question is asked
   even when the construction date already answers it (8911 handles this).
6. 7207: mineral / vessel rows removed without confirmation; vessel "New / Retrofitted" radios have no label; help quote says
   the election "applies for 2025 and the 4 succeeding years".
7. 8859: "Family Head" in user text (spouse subtitle, gate, help).
8. 8911: a filer with only a K-1 (code AO) credit must answer Yes to having installed property and gets an empty property card.
9. Schedule R (joint): spouse answers ignored unless the other tab's gate is Yes - the screen asks the user to fix it.
10. Help source lines cite revisions that differ from the file headers (7207, 8933, 8990).

## Not checked

- No browser: keyboard order, focus, Enter behaviour, help popups as rendered, and Save messages were not exercised.
- Spouse screenshots opened for 8990, Schedule R and 8859 only; the other three spouse copies were read from code.
- Expanded captures did not reach every branch: 8933 with a facility kind chosen, 8283 non-stock path (type, vehicle,
  appraisal, Part II), 8911 business-use path, self-employed partial-months path, Schedule R at age 65+ and married filing
  separately - those were read from code and are marked so in each JSON.
- Word counts are estimates (rendered characters / 6). Contrast ratios are calculated from measured colours, not measured
  with a tool. Speed figures are estimates.
- Intake YAMLs were located but not compared line by line with the components.
- Tax figures quoted in proposals (Schedule R income limits, K-1 box and code for excess business interest expense, the
  charger credit rate, the DC credit end year, the 2026 retirement plan limit) are flagged in `tax_wording_cautions` and need
  checking against the IRS texts before use.
