# Schedule 2 - how the app does it - Part I

Tax year 2026. IRS rules: `C:/us-tax/lines_2026/forms/schedule-2.md`. Flowchart: `C:/us-tax/flowcharts_2026/forms/schedule-2.md`.
Line: `knowledge_2026/17.md`. **Part I only; Part II (lines 4-21) is added with step 36.**
Paths are relative to `C:/us-tax`. `TRCS` = `us-tax-be/src/main/java/com/ustax/microservices/TaxReturnComputeService.java`;
`MS` = `us-tax-be/src/main/java/com/ustax/microservices/`; `UI` = `us-tax-ui/src/app/`. Line numbers as of 2026-12-07 (analysis only).

---

## 1. Status

Lines 1a (Form 8962), 1b / 1c (clean vehicle repayments) and 2 (AMT) are figured and their total is Form 1040 line 17. Lines 1d-1f and 1y
are never filled (Form 4255, Form 8911 recapture, Form 8933 not supported). Lines 1z and 3 are **not stored** on Schedule 2, so the preview
prints them blank even when 1a or 2 has an amount.

- **D26-sch2-1** - lines 1z and 3 not set (form display) - Fixed 2026-12-07 (be a49d6cdb).
- **D26-sch2-2** - lines 1d, 1e, 1f, 1y not figured - Not supported.

## 2. Where the user enters it

Nothing on Schedule 2 Part I itself (inputs: Form 1095-A / Premium tax credit, clean vehicle credit, the AMT inputs).

## 3. Where it is stored

`out_schedule_2` (`entity/OutSchedule2.java`): `tax_excess_advance_premium_tax_credit_repayment` (1a), clean vehicle columns (1b / 1c),
`tax_recapture_net_epe_form4255_line2a_col_l`, `tax_excessive_payments_form4255`, `tax_twenty_percent_excessive_payments_form4255`,
`tax_other_additions_to_tax` (1d-1y), `tax_total_additions_to_tax2` (1z), `tax_alternative_minimum_tax` (2), `tax_total_tax3` (3);
mapper `MS/output/Schedule2OutputMapper.java:67-76, 207-216`.

## 4. How it is computed

| Line | Code |
|---|---|
| 1a | `applyExcessAptcRepaymentToLine17` (`TRCS:34961-34990`): `setExcessAdvancePremiumTaxCreditRepayment(Form 8962 line 27)` |
| 1b / 1c | `CleanVehicleRules.wireRepayments` (`MS/CleanVehicleRules.java:122-140`) |
| 1d-1f, 1y | no writer (fields in `us-tax-be/src/main/java/com/ustax/model/output/Schedule2Tax.java:10-13`, checkboxes `:101-115`) |
| 1z | **no writer** - `Form8379Compute.schedule2Line1z` (`MS/Form8379Compute.java:41-48`) and `AmtLine10Schedule2.additionsAfterLine1a` add the parts when they need them, but `Schedule2Tax.totalAdditionsToTax` is never set |
| 2 | `wireLine17ToOutputs` (`TRCS:34992-35026`), lowered by `AmtLine10Schedule2.apply` |
| 3 | **no writer** - `Schedule2Tax.totalTax` is never set; the same total lives only in `TaxAndCredits.additionalTaxSchedule2` (Form 1040 line 17) |

## 5. Flags and advisories

None for Part I (see the forms).

## 6. What it produces

Preview `UI/forms/form-tax-return-schedule2.component.ts:378-403`: `line1a_excess_aptc_repayment` ... `line1y_other_additions_amount`,
`line1z_total_additions` = `tax.totalAdditionsToTax` (always blank), `line2_alternative_minimum_tax`, `line3_partI_tax_total` =
`tax.totalTax` (always blank).

## 7. Tests

`AmtLine10Schedule2Test`, `amt-line10-clean-vehicle-repayment.spec.ts`, `form8962-premium-tax-credit.spec.ts`. No test reads Schedule 2
lines 1z / 3.

## 8. Compared with the IRS rules

| # | IRS rule (source) | What the app does | Result |
|---|---|---|---|
| 1 | 1a = Form 8962 line 27 (`p. 113`) | `TRCS:34984` | Match |
| 2 | 1b / 1c (`p. 113`) | `CleanVehicleRules.wireRepayments` | Match |
| 3 | 1d-1f, 1y (`p. 113`) | not figured | **Not supported D26-sch2-2** |
| 4 | 1z = 1a-1y; 3 = 1z + 2, printed on Schedule 2 (`f1040s2.pdf p. 1`) | not stored; preview blank | **Deviation D26-sch2-1 - Fixed 2026-12-07 (be a49d6cdb)** (form display) |
| 5 | 2 = Form 6251 line 11 (`p. 114`) | `wireLine17ToOutputs` | Match |
| 6 | Form 1040 line 17 = line 3 | `additionalTaxSchedule2` = 1a + 1b + 1c + 2 | Match |

## 9. Limits and out of scope

Form 4255 (elective payment / credit transfer) and Form 8933 recapture (`MS/Form8933Compute.java:260` blocks it) are not supported; Form 8911
recapture (ARPCR) is not asked.

## 10. History

| Date | Entry |
|---|---|
| 2026-12-07 | This rebuild (analysis only): D26-sch2-1, D26-sch2-2 |
| 2026-11-22 | Form 6251 line 10 takes lines 1b-1y (`AmtLine10Schedule2`) |
| 2026-11-09 | Clean vehicle repayments on lines 1b / 1c |
| 2026 (sc_00241) | Excess APTC repayment wired unconditionally |
