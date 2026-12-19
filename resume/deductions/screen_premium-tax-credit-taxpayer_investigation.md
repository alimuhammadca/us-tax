# Marketplace health insurance (premium tax credit), Form 8962 (`premium-tax-credit-taxpayer`) - read-only investigation (2026-12-19)

Sources: review page `taxpayer__premium-tax-credit-taxpayer.md`; `us-tax-ui/src/app/forms/form-premium-tax-credit.component.ts` (712 lines),
`data/premium-tax-credit-help.ts`; backend `microservices/Form8962Computations.java` (924 lines), `Form8962Line6.java`,
`Form8962ColumnB.java`, `personal/PremiumTaxCreditMapper.java`, `entity/PfPremiumTaxCredit.java`; yamls `8962-premium-tax-credit-{taxpayer,spouse}.yaml`.
IRS: **2026 Instructions for Form 8962 (draft, Oct 20 2026)** `docs/books/2026/i8962.pdf`, 2026 Form 8962 `docs/IRS-Forms/2026/f8962.pdf`.
Pub. 974 (2026) not on file. TurboTax `static/screens.csv` (aca5, aca20, aca205, aca159); H&R Block `ACAIntro`, `PTCIntro`, `PTCSummary`, `F1095A` .cxml.
Sidebar name already "Marketplace health insurance (premium tax credit)" / Form 8962 (`shell/screen-names.data.ts:186`); screen heading the same (:59).

Spouse copy `premium-tax-credit-spouse`: same component. Joint return -> one note ("Marketplace coverage for both of you goes on the ...
screen on the Family Head's tab") AND the subtitle saying the same (`premiumTaxCreditSubtitle` help.ts:31-33) = said twice. Neither joint nor
two returns -> R159 subtitle "Your filing status is not a joint return, so nothing is entered here." (:458-464). Two returns (MFS or
married-HOH apart) -> full form saved as `spousePtc<Key>`, no Part V, own Forms 1095-A / W-2 code FF only, own claimed dependents.

## A. Possible defects

| # | Item | Verdict | Evidence |
|---|---|---|---|
| A1 | Immigration question kept though "no longer changes the credit" | REAL | :139-140 asks it; compute reads it only to add one sentence to a below-100% message (`Form8962Line6.flag` :50-62, `Form8962Computations` :317-318). IRS 2026 i8962 What's New: "For tax years beginning after 2025, an individual with household income below 100% of the federal poverty line is ineligible for the PTC unless ... Estimated household income at least 100%". Removing = field delete (`noncitizen_marketplace_coverage` + `spousePtc...` key) -> NEEDS OWNER. |
| A2 | Spouse copy (joint) says the same thing twice; "Family Head" | REAL (partly fixed) | R159 fixed the non-joint case. Joint: subtitle help.ts:33 + note :67-69. "Family Head's tab" is the tab name (allowed by the word rule) but the subtitle's "on the Family Head's screen" is not. |
| A3 | Poverty-table placeholder cut off | ALREADY FIXED (R160) | placeholder now the short label (:121); "Left blank, the poverty table is ..., from the address." note (:129-131). |
| A4 | "Did you marry in 2026?" hidden without statements while the Part V question always shows | REAL | :299-301 (`*ngIf="statements.length"`) vs :312-313 always. With no 1095-A the whole Part V is moot anyway (compute returns null / blocks), so simplest fix: hide the whole section until a 1095-A exists. |
| A5 | Worked-out family size / table shown as grey placeholders | REAL (UX) | :112-131. |
| A6 | "Still to answer: whether a policy is shared" for every user | REAL | :661. Compute treats blank as No (no allocation rows) - a blank cannot stop the return -> violates the one-required-mark rule / S52. |
| A7 | **Part V (year-of-marriage) question shown to a married-filing-separately filer** | REAL (new) | `isMarried` = MFS or MFJ (:448-450) -> section shown on MFS; i8962 2026 Table 4 q3 "Are you filing a joint return with your spouse for 2026? ... No. You are not eligible to elect the alternative calculation. Do not complete Part V." Compute does not test the status (`useAltCalc` :280, applied :536-641 with only the excess-APTC test). Example: MFS filer married 06/2026, answers Yes -> Part V worked and `partVAlternativeCalculationElected` true on a return that may not elect it. Fix: section on MFJ only + compute guard. |
| A8 | **Gate "No" with a Form 1095-A that shows advance payments** | REAL (new) | Compute files Form 8962 anyway and raises blocking `PTC_FORM_REQUIRED_FOR_1095A_ADVANCE_PAYMENTS` (:172-183) - correct per i8962 "If APTC was paid on your behalf ... you must file Form 8962" - but the screen, on No, hides and clears every other answer (normalizeForSave :619-620). The user must come back and say Yes. The gate should not be askable as No when an own 1095-A shows column C. |
| A9 | Dependents note says "Leave this empty when none is" - but empty means "taken from the dependents' own returns" | REAL (wording) | Compute: none typed -> `DependentOwnMagi.fromOwnReturns` (:250-258) + Form 8814 child part. The screen never says so; a parent may type a figure the app already has, and a typed list switches both automatic parts off (:251, :263). |
| A10 | Spouse copy on separate returns: no worked-out family-size note | REAL (small) | `figuredFamilySize = isSpouse ? null : ...` (:509) though her leg's compute defaults line 1 to her return's family (:208-209). |
| A11 | Local CSS: unused `.radio-group` / `.radio-option`; 3-column `ptc-row`; `.field.stack 0.85rem` (< S19 20-24 px); local `.section-remove`, `.row-card`, `.toolbar-button` | REAL (consistency) | styles :359-377. |
| A12 | Month tick boxes are native 13 px checkboxes, no "All year" | REAL (UX) | :349-356. |
| A13 | Allocation: typed policy number though the 1095-As are on file; three percentages | REAL (UX) | :238-273; see C3. |
| A14 | yaml drift | REAL (docs) | taxpayer yaml lacks `marriedDuringTaxYear` (V728), says marriageMonth shows only on alt-calc Yes, header says "The noncitizen answer now decides the below-100% rule" (false since 2026), header "Form 8962 (2025)"; spouse yaml keys mis-cased (`spousePtctaxFamilySize`, `spousePtcfplRegion`, `spousePtcmfsException`, `spousePtcnoncitizen...`, `spousePtcineligibleCoverageMonths`, `spousePtchasSharedPolicyAllocation`; code: `spousePtcTaxFamilySize` etc.) and has no `spousePtcDependentMagiEntries` (mapper :112/:147 has it). |
| A15 | Component doc comment / help header cite "Form 8962 (2025)" | REAL (comment only) | :41-49, help.ts:1-8 (help items already say 2026). |

Tax wording verified (2026 i8962): repayment cap eliminated ("the taxpayer must repay the full excess amount") - help OK; 400% cliff back -
help OK; QSEHRA affordability 9.96% - OK; MFS exception "more than 3 consecutive" years - OK; higher table if moved / AK-HI - OK; SEP based
only on income -> no PTC - help OK. "Anyone on your tax return" = tax family (filer, spouse on joint, dependents claimed) - OK as label.

## B. Not-checked states (from code)
- Separate-return exception: on `legMfs` only; No -> amber "On a separate return no credit is allowed without the exception; advance payments
  are still settled." (correct per i8962 "Married filing separately (not in Exception 2) ... must repay the APTC allocated to you").
- QSEHRA block: only with a W-2 box 12 code FF on this return (or a saved QSEHRA answer); with both Worksheet N facts the yes/no hides and is cleared.
- Dependents: only when the return claims dependents; "Dependent n" card picks a name; MFS legs list the dependents each claims.
- Part V: Family Head copy, married (MFJ or MFS - see A7); month after "Did you marry" Yes or alt-calc Yes; family sizes after alt-calc Yes.
- Allocation: max 4 cards; `substituteMonthlySlcspAmount` only on separate returns; percentages saved as fractions.

Field comparison (taxpayer): every screen key has a column and a mapper entry (mapper keys = SCALARS + MARRIAGE + POLICY_KEYS + dependents).
Compute reads all of them; `noncitizenMarketplaceCoverage` only for message text (A1). yaml mismatches in A14.

## C. Owner questions

| Q | IRS | TurboTax | H&R Block | Verdict / recommendation |
|---|---|---|---|---|
| C1 Remove the immigration question for 2026? | i8962 2026 What's New ends the lawfully-present exception (quoted A1). | not found as a 2026 screen | 2025 `PTCIntro` "Ineligible for Medicaid ... alien lawfully present ... ?" asked only when income is below 100% (2025 rule). | **SETTLED BY IRS TEXT: remove.** Needs owner sign-off only because it deletes a saved field (+ spouse key). Example: income 90% of FPL - answer Yes or No, the credit is the same. |
| C2 Treat the gate as Yes when a Form 1095-A is on file? | "If APTC was paid on your behalf, or if APTC was not paid ... but you wish to take the PTC, you must file Form 8962" (i8962 p.2). | aca5 "Did you receive Form 1095-A ...?" asked. | `ACAIntro` "What kind of insurance did your household have ...? Check all that apply ... (Form 1095-A)" asked. | **SETTLED BY IRS TEXT for a 1095-A with column C (advance payments): Yes, no question** (compute already forces it, A8). 1095-A with no advance payments: keep a one-line "Do you want to claim the credit?" (default Yes). |
| C3 One share for the three allocation percentages? | Situation 1 (divorced) and 4: "you must allocate all three amounts using the same percentage" / "you must use the same allocation percentage for all policy amounts ... in a month". Situation 2 (MFS / living apart): fixed 0.50 in (e) and (g), (f) blank, own SLCSP. | aca205 asks three boxes. | not found | **SETTLED BY IRS TEXT: one share box.** Situation 2 filled automatically (50% / blank). Example: divorced parents agree 67% -> one box "67", copied to (e)(f)(g). |
| C4 Marriage date on Filing status, reused here? | i8962 needs only the month (column (b) marriage rule; Part V first full month). | aca20 asks the month inside the PTC "situations" list ("Congrats on tying the knot! What month did you get married?"). | Part V not supported (`PTCSummary`: "The alternative calculation is complex and isn't included in our program"). | **OPEN (both competitors ask it inside the PTC topic).** Recommend: keep it here, asked once (married in 2026? -> month), no new field on Filing status. |

## D. Build list

| Item | Decision |
|---|---|
| Remove immigration question (A1) | NEEDS OWNER (field delete; IRS settles it) |
| Gate: a 1095-A with advance payments on file -> statement line, no question; without one -> ask, Yes shows "Add my Form 1095-A" button (A8) | DO |
| Result band from the last computed Form 8962 (credit due / advance paid / more back or repay) - both competitors show it (TT aca159 "How much you qualify for / Minus how much you got in advance"; HRB PTCSummary) | DO |
| Family size and poverty table as read-only facts with "change" (A5, A10 incl. spouse leg) | DO |
| Spouse joint copy: one sentence, no repeated subtitle, no "Family Head's screen" (A2) | DO |
| "Did any of these happen?" closed list for shared plan / months with other coverage / married in 2026 / dependent must file / (QSEHRA auto with code FF) - same as TT aca20 and HRB "Unique Situations" | DO (S56); unticked = No, drop the "still to answer" for shared policy (A6) |
| Part V on MFJ only + compute guard (A7); hide Part V until a 1095-A exists (A4) | DO |
| Alt-calc yes/no derivable: Table 4 q1-q3 = married in 2026 on a joint return; q4-q5 from the 1095-A months and column C. Ask "married in 2026? -> month", work out eligibility, keep the two family sizes | ADAPT (the yes/no column stays, set by the screen; no delete) |
| Allocation: pick the policy from the 1095-As on file, months default to the policy's, one share box with "different shares" only for Situation 2 (C3) | DO |
| Dependents note: "Filled from <name>'s own return when worked out here; add only if not" (A9) | DO |
| Labels: drop "(line 1)", "(line 4)", "(line 2b)", "(Part IV)", "(Part V)", "Allocation n" -> "Shared plan n", MFS exception kinder wording (page's label table) | DO |
| Shared month picker with All year / None | DO (suggest for the standard) |
| Kill local CSS (A11), yaml/comment drift (A14, A15) | DO |
| Standard suggestions: worked-out values are facts with "change"; no-effect questions removed; month picker; one-line reason before sensitive questions | DO (suggest) |

Pinned today: e2e `form8962-premium-tax-credit.spec.ts` and `premium-tax-credit-screen.spec.ts` (both use `noncitizenMarketplaceCoverage`),
`mfs-premium-tax-credit.spec.ts`, `mfs-spouse-premium-tax-credit.spec.ts`, `form8962-monthly-whole-dollar-rounding.spec.ts`,
`amt-ptc-foreign-assets-bridges.spec.ts`, `owner-approved-fields-v389.spec.ts`, `open-questions-batch-1018-ui.spec.ts`, `low-medium-b.spec.ts`,
`batch-610-sweep.spec.ts` (18 files grep the form id); unit `PremiumTaxCreditScreenReviewTest.java`; Karma `form-premium-tax-credit.component.spec.ts`.

## E. Not verified
Nothing run. Pub. 974 (2026) not on file - Worksheets I-V / N not re-checked. Compute body of Part V and allocation not traced line by line.
Whether the Form 1095-A statement screen gives column C per month (needed for the gate rule) not checked.
