# Schedule B (Form 1040) - how the app does it

Tax year 2026. IRS rules: `C:/us-tax/lines_2026/forms/schedule-b.md`. Flowchart: `C:/us-tax/flowcharts_2026/forms/schedule-b.md`.
The Part I amounts are computed by the line 2a / 2b code (`C:/us-tax/knowledge_2026/2b.md`, `2a.md`), Part II by the line 3b code
(rebuilt with line 3b), line 3 by Form 8815 (`forms/8815.md`).
Paths are relative to `C:/us-tax`. `TRCS` = `us-tax-be/src/main/java/com/ustax/microservices/TaxReturnComputeService.java`;
`MS` = `us-tax-be/src/main/java/com/ustax/microservices/`. Line numbers are as of 2026-12-06.

---

## 1. Status

Schedule B is produced. `computeInterestIncome` decides whether it is required (the $1,500 tests on line 2b and line 3b plus every
other IRS condition), collects the Part I and Part II items and resolves the Part III answers (`ScheduleBPartIII`); `buildScheduleB`
puts the items under a subtotal with the IRS reduction names, and the caller adds line 7b. The preview draws the 2026 form (same
layout as 2025: 14 / 15 entry spaces).

All six 2025 form-level deviations were fixed in October 2026 and still hold: D-sch-b-1 (Part III asked whatever the interest answer,
on the spouse's screen on a separate return and on a dependent's Kiddie income screen; unanswered = blank, with a blocking flag when
Part III is required; Form 8938 foreign accounts answer line 7a), D-sch-b-2 (question 2 is the FinCEN filing question, blank when
question 1 is No), D-sch-b-3 (line 7b countries), D-sch-b-4 (grantor of a foreign trust asked), D-sch-b-5 (items past the last entry
space share it with their total), D-sch-b-6 (subtotal and IRS reduction names; the tax-credit-bond credit has its own item).

This step found, at form level: the taxable Form 1099-OID box 10 premium is now listed as an "ABP Adjustment" against the box 2
interest (D26-2b-1, `2b.md`). One open item needs the owner: on a **joint** return the Part III questions on the Family Head's
Interest income screen ask only about "you" (the spouse's screen asks them only on a separate return) - **D26-sch-b-1, owner
decision** (outstanding 76 / Q76). Nothing else open.

## 2. Where the user enters it

Parts I and II have no Schedule B screen - the items come from the statements and the Interest / Dividend screens (`2b.md`, line 3b).

| Sidebar | Form (id) | Question (label) | Saved key | Feeds |
|---|---|---|---|---|
| Incomes | Interest income (`interest-income-taxpayer`) | Section "Foreign accounts and trusts", shown once the interest question is answered (Yes or No): "At some time in 2026, you had a financial interest in, or signature authority over, a financial account in a foreign country" | `hasForeignAccountForScheduleBPartIII` | line 7a Q1; trigger |
| | | "Are you required to file FinCEN Form 114 (... the FBAR) for 2026?" (only after Q1) | `hasFbarRequirement` | line 7a Q2 |
| | | "Country or countries where the foreign accounts are" (only after Q2 Yes) | `foreignAccountCountries` | line 7b |
| | | "In 2026, you received a distribution from, or were the grantor of or transferor to, a foreign trust ..." | `hasForeignTrustDistributionOrTransfer` | line 8; trigger |
| Incomes | Interest income (`interest-income-spouse`) | The same section, **only on a separate return** (`form-interest-income-spouse.component.ts:723`) | same keys | the spouse's own Schedule B |
| Incomes (dependent tab) | Kiddie income | Part III on a dependent's own return (V589) | `DependentKiddieAnswers` | the dependent's Schedule B |
| Deductions / other | Form 8938 (`form-8938`) | Foreign deposit / custodial accounts | `items[]` | answers line 7a Yes and Q2 from the maximum values when not typed |
| Incomes | Interest / Dividend screens | Nominee, accrued interest, premium questions, seller-financed rows, Form 8815 | see `2b.md` | Part I / II items and triggers |

UI: `us-tax-ui/src/app/forms/form-interest-income-taxpayer.component.ts:990-1050` (comment "asked whatever the interest answer
(owner-approved 2026-10-25, D-sch-b-1)"), help `us-tax-ui/src/app/data/interest-income-help.ts:432-457`.

## 3. Where it is stored

| Data | Table | Columns |
|---|---|---|
| Part III answers | `pf_interest_income` (`MS/personal/InterestIncomeMapper.java`) | `has_foreign_account_for_schedule_b_part_iii`, `has_fbar_requirement`, `foreign_account_countries`, `has_foreign_trust_distribution_or_transfer` |
| Computed Schedule B | `out_schedule_b` (`us-tax-be/src/main/java/com/ustax/entity/OutScheduleB.java`; mapper `MS/output/ScheduleBOutputMapper.java`) | header, `line2_total_interest`, `line3_excludable_interest_series_ee_i`, `line4_taxable_interest`, `line6_total_ordinary_dividends`, `line7a_*`, `line7b_foreign_countries` (V388), `line8_foreign_trust_or_distribution` |
| Items | `out_schedule_b_interest_item`, `out_schedule_b_dividend_item` | `payer_name`, `amount` |

## 4. How it is computed

1. **Line 1 items** (`TRCS:17904-17912`): seller-financed rows of the taxpayer, then the spouse; each person's statement and
   hand-entered items; the tax-credit-bond credit item (`MS/LowIrsFixesChunk2.java` `bondCreditLabel`); K-1 interest items and the
   1099-B / 1099-DA market discount items. Each statement is listed at its full amount with an "ABP Adjustment" / "OID Adjustment"
   row when a statement premium reduced it (`MS/LowIrsFixesChunk1.java:72`; the taxable 1099-OID box 10 row from
   `MS/TaxableOidPremium.java`, **D26-2b-1**).
2. **Reductions.** `buildScheduleB` (`TRCS:33856`) passes the list through `LowIrsFixesChunk2.withSubtotal` (`MS/LowIrsFixesChunk2.java:368`):
   payers, a "Subtotal" row, then each negative item under its IRS name ("Accrued Interest", "Nominee Distribution", "ABP
   Adjustment", "OID Adjustment"; savings bond / frozen deposit rows keep their own text).
3. **Line 2** = taxable interest before the exclusion; **line 3** = the Form 8815 line 14 applied on the second pass; **line 4** =
   line 2 - line 3, floor 0 = Form 1040 line 2b (`TRCS:17822-17823`, `:33864-33866`).
4. **Line 5 / 6** = the dividend items and line 3b (line 3b knowledge).
5. **Required?** `TRCS:17871-17885`: line 2b over $1,500; accrued interest; nominee interest; OID / premium question or hand premium;
   a statement premium row; Form 8815 claimed or applied; seller-financed rows; savings bond interest reported before; frozen
   deposit; section 1278(b) election; dividends over $1,500 or nominee dividends; a Yes on line 7a or line 8. Otherwise no Schedule B
   (`buildScheduleB` returns null).
6. **Part III** (`MS/ScheduleBPartIII.java`): `resolve` reads the Interest income form (on an MFS spouse leg the renamed spouse
   form; on a dependent's return the Kiddie answers); an unasked question stays null (blank), a shown unticked box is No; a Form 8938
   deposit / custodial account makes line 7a Yes (advisory) and answers Q2 from the accounts' maximum value over $10,000 when Q2 is
   blank; Q2 is cleared when Q1 is not Yes. `flagIfUnanswered` (`TRCS:17886`) blocks with `SCHEDULE_B_PART_III_UNANSWERED` when Part
   III is required and a question is blank.
7. **Line 7b** (`TRCS:6402-6406`): only when Q2 is Yes - the typed countries, else the Form 8938 account countries.
8. **Output** `ScheduleB` with the return header.

## 5. Flags and advisories

| Code | Blocks? | When | Where |
|---|---|---|---|
| `SCHEDULE_B_PART_III_UNANSWERED` | Yes | Part III required and a question blank | `MS/ScheduleBPartIII.java` |
| `SCHEDULE_B_FOREIGN_ACCOUNT_FROM_FORM_8938` | No | Form 8938 lists a foreign deposit / custodial account and line 7a was not Yes | `MS/ScheduleBPartIII.java` |
| `SCHEDULE_B_PAYER_NAME_MISSING` | No | Hand-entered interest / dividends without payer names | `TRCS:2169` |
| `SELLER_FINANCED_LOAN_MISSING_REQUIRED_FIELDS_<PERSON>` | Yes | A seller-financed row lacks data | `TRCS:18324` |
| `FORM_8815_*` | No | Line 3 bars and notes | `forms/8815.md` |

## 6. What it produces

| Item | Value |
|---|---|
| Output model | `ScheduleB` (`us-tax-be/src/main/java/com/ustax/model/output/ScheduleB.java`) - `header`, `interestItems`, `dividendItems`, `line2TotalInterest`, `line3ExcludableInterestSeriesEeI`, `line4TaxableInterest`, `line6TotalOrdinaryDividends`, `line7aForeignAccountOrSignatureAuthority`, `line7aFbarRequired`, `line7bForeignCountries`, `line8ForeignTrustOrDistribution` |
| JSON path | `scheduleB` (null when not required) |
| Preview | `us-tax-ui/src/app/forms/form-tax-return-scheduleb.component.ts:194-255`: 14 line 1 and 15 line 5 rows (`fitRows` puts the rest in the last space with their total, D-sch-b-5), lines 2-4, 6, Part III Yes / No from the tri-state answers, line 7b split over the two lines |

## 7. Tests

| Test | Proves |
|---|---|
| `TaxReturnComputeServiceTest` - `computesInterestIncomeLinesAndConditionalScheduleBAndForm6251`, `requiresScheduleBWhenTaxableInterestExceedsThreshold`, `computesInterestIncomeWithoutScheduleBWhenBelowThresholdAndNoTriggers`, `requiresScheduleBForForeignAccountEvenBelowThreshold`, `nomineeInterestBelowThresholdTriggersScheduleB`, `fbarFlagIsIndependentOfForeignAccountFlag`, `scheduleBDividendItemsArePopulated`, seller-financed tests | triggers, items, Part III |
| `ScheduleBManualPayerNamesTest`, `LowIrsFixesChunk2Test` (subtotal / names), `LowIrsFixesChunk1Test` (premium rows) | layout |
| `Line2bRebuild2026Test` | the box 10 "ABP Adjustment" row and subtotal (D26-2b-1) |

E2E: `line2ab-interest-income.spec.ts` (Schedule B flow, nominee trigger, FBAR answer, seller-financed first),
`line2ab-interest-income-low.spec.ts` (no Schedule B below $1,500; the ABP Adjustment row), `open-questions-b87-schedule-b-payer-names.spec.ts`.

## 8. Compared with the IRS rules

| # | IRS rule (source) | What the app does | Result |
|---|---|---|---|
| 1 | Required over $1,500 of interest or dividends, and for the seven other conditions (`i1040sb.pdf p. 1`); Pub. 17 conditions 4 and 6 (`p17.pdf p. 63`) | All are triggers, including statement premium rows | Match |
| 2 | Part III completed with over $1,500 or a foreign account / trust (`f1040sb.pdf`; `i1040gi.pdf p. 26`) | Asked whatever the interest answer; blocking flag when required and blank | Match (D-sch-b-1 fixed) |
| 3 | Line 7a Q2 = FinCEN filing requirement, only after a Yes (`i1040sb.pdf p. 3`) | As asked; blank when Q1 is not Yes | Match (D-sch-b-2 fixed) |
| 4 | Line 7b countries when FinCEN Form 114 is required (`i1040sb.pdf p. 3`) | Typed, else Form 8938 countries | Match (D-sch-b-3 fixed) |
| 5 | Line 8 includes the grantor of a foreign trust and a loan as a distribution (`i1040sb.pdf p. 3`) | Asked so | Match (D-sch-b-4 fixed) |
| 6 | More payers than spaces: share a space with each amount and the total (`i1040sb.pdf p. 1`) | `fitRows` | Match (D-sch-b-5 fixed) |
| 7 | Subtotal, then "Nominee Distribution" / "Accrued Interest" / "OID Adjustment" / "ABP Adjustment" (`i1040sb.pdf p. 1-2`) | `withSubtotal` | Match (D-sch-b-6 fixed) |
| 8 | Taxable 1099-OID box 10 is an ABP Adjustment against the box 2 interest (`f1099oid.pdf p. 7`) | Since D26-2b-1 | **Fixed D26-2b-1** |
| 9 | Seller-financed interest first with buyer's name, address, SSN (`i1040sb.pdf p. 1`) | Listed first, blocks when incomplete | Match |
| 10 | Line 3 = Form 8815 line 14; line 4 -> line 2b (`f1040sb.pdf`) | Second pass | Match |
| 11 | Joint return: one set of Part III answers for the return (`f1040sb.pdf` asks "did you"; the instructions do not say how a spouse's own account is answered) | On a joint return the Family Head screen asks about "you or your spouse" (questions and help); the spouse's screen asks only on a separate return | **Fixed D26-sch-b-1** (owner answer Q76; Fixed (54dbf736 / 5945fc1)) |
| 12 | Brokerage firm listed as the payer (form margin note) | Statement payer name used | Match |

## 9. Limits and out of scope

- FinCEN Form 114, Forms 3520 / 3520-A and Form 5471 are filed outside the return and not produced; Form 8938 has its own slice.
- Schedule B is null (not a blank form) when no condition applies.

## 10. History

| Date | Entry |
|---|---|
| 2026-12-06 | This rebuild: taxable 1099-OID box 10 ABP Adjustment row (D26-2b-1); D26-sch-b-1 raised for the owner |
| 2026-11 | Part III on a dependent's Kiddie income screen (V589) |
| 2026-10-25/26 | D-sch-b-1 .. D-sch-b-6 (V388 line 7b) |
| 2026-10-20 | Schedule B payer names for hand-entered interest and dividends (B87) |
