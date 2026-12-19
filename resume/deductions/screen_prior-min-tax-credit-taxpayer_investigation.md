# Credit for minimum tax paid in an earlier year, Form 8801 (`prior-min-tax-credit-taxpayer`) - read-only investigation (2026-12-19)

Sources: review page `taxpayer__prior-min-tax-credit-taxpayer.md`; `us-tax-ui/src/app/forms/form-prior-min-tax-credit.component.ts` (400 lines),
`data/prior-min-tax-credit-help.ts` (131); backend `TaxReturnComputeService` ~35600-35750 (computeForm8801), `Form8801Rules.java`,
`Form8801PriorYearLines.java`, `prior1040/PriorYearAttachedForms.java`, `personal/PriorMinTaxCreditMapper.java`; yaml `8801-prior-min-tax-credit-*.yaml`.
IRS: **2026 Form 8801** `docs/IRS-Forms/2026/f8801.pdf`, 2026 Instructions for Form 8801 `docs/books/2026/i8801.pdf`. TurboTax static fdi3351,
fdi1469-1475, fdi10102634; H&R Block `F8801KB.cxml`. Sidebar/heading already "Credit for minimum tax paid in an earlier year" (`screen-names.data.ts:154`).

Since the review: R12 (2026-12-12) - every line number names its form ("Form 8801 line 2", "2025 Form 6251 line 10"); Part III labels now
"Form 8801 Part III line 28" etc.

Spouse copy `prior-min-tax-credit-spouse`: joint return -> a one-question screen "Did your spouse exclude foreign earned income or housing on
a 2025 Form 2555 (Foreign Earned Income)?" + one amount (`priorYearFeitwLine3Spouse`), listed for every joint couple; two returns -> her own
full Form 8801 (`spouseHasPriorMinTaxCreditInputs` gate, MfsFormScoper).

Context the owner should know: this is the first tax year the app files (TY2026 only, owner 2026-12-03), so "your 2025 return done here" never
exists this season. The bridges that fill line 26 and lines 1, 2, 14, 16 from last year's return here (`Form8801PriorYearLines`, carryforward
bridge) cannot fire for 2026 returns. The "Last year's return" upload reads only Form 1040 figures; it detects which forms were attached by their
page heading, including Form 6251 and Form 8801 (`PriorYearAttachedForms` :39, :56), but reads none of their lines.

## A. Possible defects

| # | Item | Verdict | Evidence |
|---|---|---|---|
| A1 | Part III labels name only this year's Form 8801 line, not the 2025 paper the user copies from | REAL (partly fixed) | :288-294 "Form 8801 Part III line 28 / 35 / 42". 2026 Form 8801: line 28 = "line 4 of your 2025 Qualified Dividends and Capital Gain Tax Worksheet, the amount from line 13 of your 2025 Schedule D Tax Worksheet"; line 35 = QDCG line 5 or SDTW line 14 (or 2025 Form 1040 line 15); line 42 = QDCG line 5 or SDTW line 21. Lines 29 and 30 are labelled right. |
| A2 | Five Part III boxes asked even when the 2025 return used the QDCG worksheet | REAL (new) | Form 8801: "If you figured your 2025 tax using the 2025 Qualified Dividends and Capital Gain Tax Worksheet, skip line 29 and enter the amount from line 28 on line 30"; lines 35 and 42 are then both QDCG line 5. Ask "Which worksheet did your 2025 return use?" -> QDCG: 2 boxes (line 4, line 5); Schedule D Tax Worksheet: 5 (lines 13, Sch D 19, 10, 14, 21). Saved columns stay; the screen copies values. |
| A3 | Lines 2025 Form 6251 10 / 11 typed with lines 1+2e and 2 blank -> all of the 2025 AMT becomes credit | REAL (new) | `missingAnswers` :333-335 asks only for lines 10 and 11 (or line 26). Compute: `Form8801Rules.line4` (:95-97) treats blank lines 1-3 as 0 -> line 4 = 0 -> line 10 = 0 -> line 15 = 0 -> line 18 = whole line 16. Example: 2025 AMT $3,000 caused only by state tax (exclusion item, line 2a). Typed: line 10 $20,000, line 11 $3,000, rest blank -> line 21 $3,000 credit available; correct figures (line 1 + line 2 large) give line 15 = $3,000 -> line 18 = 0, no credit. Compute's own import keeps "all four together" for this reason (`Form8801PriorYearLines` doc) - the typed path does not. Fix: lines 1+2e and 2 required when line 11 is typed (a blank changes the return, so the required mark is allowed). |
| A4 | "lines 1b and 2e combined" - user adds two lines | REAL | :277. Compute has a dead fallback reading `priorYearForm6251Line1` + `priorYearForm6251Line2e` (TaxReturnComputeService :35737-35745) that nothing saves. Two boxes on screen, summed into the saved `priorYearForm6251Line1Plus2e` - no new field. |
| A5 | Carry note promises a value it does not show; talks about "the box below" | REAL | :62-65. Also moot for 2026 (no 2025 return here). Replace with nothing, or with the value when a bridge fills it. |
| A6 | Spouse copy listed for every joint couple | REAL | joint copy matters only if the Family Head's gate is Yes and the spouse filed a 2025 Form 2555. One Form 8801 per joint return; the Foreign Earned Income Tax Worksheet line 2c is the couple's total -> ask both amounts on the Family Head's screen. Sidebar change -> NEEDS OWNER. |
| A7 | "Family Head's screen" in the spouse subtitle | REAL (wording) | help `priorMinTaxCreditSubtitle` (joint). |
| A8 | Filing status select with "Same as this year" placeholder and a clear (x) | REAL (UX) | :78-85; compute: blank = this year's status (:35611-35614) - so the placeholder is a real default; show it as a fact with "change". |
| A9 | Electric vehicle line, NOL (line 3), line 12 always open | REAL (UX) | :281-295. Line 20 = "2025 unallowed qualified electric vehicle credit" - rare. |
| A10 | Old-year names in code ("a 2024 Form 1040-NR", "2024 Form 2555" in compute comments) | REAL (comments only) | TaxReturnComputeService :35640, :35650. Labels use `PRIOR_TAX_YEAR`. |
| A11 | Local CSS (unused `.radio-group`/`.radio-option`, 3-col `mtc-row`, 0.85rem stack) | REAL (consistency) | styles :146-153. |
| A12 | yaml: no `priorYearFeitwLine3Spouse` / `spouseHasPriorMinTaxCreditInputs` on the taxpayer yaml (expected), spouse yaml not compared | NOTE | mapper has both; screen keys = mapper keys. |

Tax wording verified (2026 Form 8801): line 1 "Combine lines 1b and 2e of your 2025 Form 6251"; line 14 = 2025 Form 6251 line 10; line 16 = line 11;
line 19 = 2025 Form 8801 line 26; line 20 EV credit; Part III gate = line 11 wording (qualified dividends / 7a distributions / gain on Sch D 15 and 16)
- the screen's question matches. Credit only to the extent 2026 regular tax (less credits) exceeds 2026 tentative minimum tax (line 22-24) -> the
result line must explain a $0 credit in an AMT year.

## B. Not-checked states (from code)
- Gate No/blank: everything cleared on save. Gate Yes: three sections; Form 2555 Yes -> the worksheet line 2c amount and Part III; Part III Yes ->
  five boxes; 1040-NR Yes -> the real-property gain (line 10 floor, `Form8801Rules.line10NrFloor`).
- Spouse two-returns: full copy with "your spouse" wording; joint: one question + amount.
- Field comparison: screen keys = mapper keys = compute reads (plus the dead line1/line2e fallback, A4). No mismatch beyond A4.

## C. Owner questions

| Q | IRS | TurboTax | H&R Block | Verdict / recommendation |
|---|---|---|---|---|
| C1 Can the last-year upload read Form 6251 / Schedule D figures? | n/a | fdi1470 "Review the amounts transferred from your {year} return" (TT imports its own prior return) | "If you have imported last year's tax data, the program has already carried the essential information" (its own prior file only) | **Fact, not a decision: today it reads only Form 1040 figures and detects that a Form 6251 / 8801 page is attached.** Recommend: use that detection to pre-answer the gate ("Your 2025 return has a Form 6251 - did it show alternative minimum tax?") and keep typing for the figures; reading 6251 lines would be a new extraction project (OPEN for the owner). |
| C2 Hide the screen when last year's return shows no AMT? | Form 8801 is filed only with a 2025 AMT from deferral items, a 2025 line 26 carryforward or a 2025 unallowed EV credit (i8801 "Who Should File"). | fdi3351 "You paid alternative minimum tax last year, so let's see if you qualify" - topic offered from last year's data | gate question asked ("In 2024, did you pay alternative minimum tax, or have a minimum tax credit carryforward ...?") | **IRS SILENT on screens; competitors differ (TT offers it from last year, HRB asks)** -> OPEN (sidebar). Recommend: keep listed under "less common / from last year"; promote it when the upload shows a Form 6251 or 8801 page. |
| C3 Remove the spouse copy on joint returns? | One Form 8801 per joint return; FEITW line 2c covers both spouses' 2025 exclusions. | not found (one form) | one form | **SETTLED BY IRS TEXT that it is one form per joint return** -> move the spouse's 2025 Form 2555 amount onto the main screen ("you / your spouse" two boxes), drop the joint spouse item. Sidebar change -> owner sign-off. |
| C4 Are lines 2, 3, 12 ever worked out? | Line 2 = combine 2025 Form 6251 lines 2a, 2b, 2c, 2d, 2g, 2h (+ K-1 1041 code J); line 3 and 12 from 2025 worksheets. | fdi10102634 asks them ("Look at your {year} tax return and provide or verify") | Last Year's Data Worksheet (forms mode) | **Fact: line 2 is worked out only from a 2025 return done here (impossible this season); 3 and 12 always typed** -> keep them, line 2 visible (A3), 3 and 12 under "Less common". |

## D. Build list

| Item | Decision |
|---|---|
| Gate in the S5 shape with the paper named ("Did your 2025 return include alternative minimum tax (Form 6251) or an unused minimum tax credit (Form 8801, line 26)?"); pre-suggested from the upload's attached-forms detection | DO |
| Line 26 carryforward first (alone it can produce a credit) | DO |
| Lines 1b and 2e as two boxes, summed into the saved field (A4) | DO |
| Require lines 1+2e and 2 when line 11 is typed (A3) | DO |
| Part III: "Which worksheet did your 2025 return use?" -> 2 or 5 boxes, each labelled by the 2025 paper line (A1, A2) | DO (no new saved field: the answer can be inferred from which boxes are filled; if a saved answer is wanted -> NEEDS OWNER) |
| Filing status as a fact with "change" (A8) | DO |
| "Less common" closed group: NOL line 3, line 12, EV line 20, Form 1040-NR gain (A9) | DO |
| Result line after compute (credit for 2026, carried to 2027, why $0 in an AMT year) - TT fdi1475 does this | DO |
| Spouse joint copy folded into the main screen (A6, C3) | NEEDS OWNER (sidebar) |
| Purpose to one sentence; drop the carry note (A5); "Family Head" (A7) | DO |
| CSS / comments (A10, A11) | DO |
| Standard: "copy from last year's paper" rule (label = meaning + "(2025 Form X, line N)", paper order); no user arithmetic | suggest |

Pinned today: e2e `prior-min-tax-credit-screen.spec.ts`, `line8801-prior-min-tax-credit.spec.ts`, `form8801-1040nr-real-property-floor.spec.ts`,
`form8801-mfs-spouse-bridge.spec.ts`, `mfs-spouse-prior-min-tax-credit.spec.ts`; Karma `form-prior-min-tax-credit.component.spec.ts`.

## E. Not verified
Nothing run. Help file and spouse yaml not read in full. Whether compute copies line 35 into 42 when blank (QDCG case) not traced.
