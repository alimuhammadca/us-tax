# Schedule 3 (Form 1040) Part II, lines 9-15 - how the app does it

Tax year 2026. IRS rules: `C:/us-tax/lines_2026/forms/schedule-3-part2.md`. Picture: `C:/us-tax/flowcharts_2026/forms/schedule-3-part2.md`.
Part I: `knowledge_2026/forms/schedule-3.md` (step 35). `TRCS` = `us-tax-be/src/main/java/com/ustax/microservices/TaxReturnComputeService.java`,
`MS` = `us-tax-be/src/main/java/com/ustax/microservices/`. Line numbers as of be `1a1be6fc` (2026-12-07).

## 1. Status

Every 2026 Part II line is computed or carried, including the new line 13e (Form 1062 line 14). **No deviation.** Comments in
`finalizeSchedule3Totals` / its breadcrumb still describe the 2025 numbering ("13c - was 13d", "removed 2026-06-02") - text only, not
recorded as a finding (the code itself is right).

## 2. Where the user enters it

| Line | Source in the app |
|---|---|
| 9 | Form 8962 (step 34 / `knowledge_2026/forms/8962.md`) - `netPremiumTaxCredit` |
| 10 | Form 4868 screen (`applyForm4868ToSchedule3`) + Other payments `amountPaidWithOtherExtension` (Form 2350 etc.) |
| 11 | W-2 box 4 and box 14 tier 1 tax (`W2Box14.tier1Tax`), Form 4852 line 7h |
| 12 | Form 4136 (`MS/Form4136Compute.java`, `knowledge_2026/forms/4136.md`) |
| 13a | Form 2439 box 2 (`taxPaidOnUndistributedGains`) + K-1 (1065) code H (`K1CodedItems.addUndistributedGainsTax`) |
| 13b | Figured: claim of right (A15) and social security repayment (A63) - the typed amount is ignored (`MS/OtherPaymentsInputs.java:59-67`) |
| 13c | Figured on Form 3800 Part III column (j) (`Form7210Compute.withNetEpe`) |
| 13d | Other payments `deferredNet965TaxLiability` |
| 13e | `Form1062Compute.RESULT` (Form 1062 line 14) |
| 13z | Other payments `otherRefundableCreditItems` (description + amount) |

Personal form `31-other-payments` (`pf_other_payments_31`, `pf_other_payment_item`); joint returns add both spouses' copies
(`OtherPaymentsInputs.prepare`).

## 3. Where it is stored

`out_schedule_3` (`MS/output/Schedule3OutputMapper.java`), items `out_schedule_3_other_refundable_credit_item`.

## 4. How it is computed

1. `computeExcessSocialSecurityTax` (`TRCS:43663`, called `TRCS:8493` with this return's W-2s): per person, W-2s grouped by EIN (box 4 +
   tier 1), each employer capped at $11,439.00 (`ReferenceData.MAX_EMPLOYEE_SOCIAL_SECURITY_TAX`), two or more employers, excess over
   $11,439.00 (`computeExcessSsRrtaForPerson`, `TRCS:43716`).
2. `applyForm2439CreditToSchedule3` (`TRCS:43303`), `applyOtherPaymentsFormToSchedule3` (`TRCS:43334`: 13b, 13z, 12, 13d, 13c, 10).
3. `finalizeSchedule3Totals` (`TRCS:43515-43570`): line 13e from Form 1062; line 14 = 13a + 13b + 13c + 13d + 13e + 13z; line 15 = 9 + 10 + 11
   + 12 + 14.

## 5-6. Flags; output

`schedule3.otherPaymentsCredits.*`; preview `us-tax-ui/src/app/forms/form-tax-return-schedule3.component.ts:346-373` (the semantic field
names of 13c / 13d follow an older layout; the values are mapped to the printed 2026 lines, preview sweep 2026-12-01).

## 7. Tests

e2e `line31-other-payments.spec.ts`, `schedule3-credits-sum-line20.spec.ts`, `tax-return-4136-preview.spec.ts`; unit `OtherPaymentsInputsTest`,
`Form4136ComputeTest`, excess-SS cases in `TaxReturnComputeServiceTest`.

## 8. Compared with the IRS rules

| IRS rule (`i1040gi.pdf p. 120-121`, `f1040s3.pdf`) | What the app does | Status |
|---|---|---|
| Line 9 = Form 8962 line 26 | Form 8962 net PTC | Match (Form 8962 in its own step) |
| Line 10 = extension payment (Form 4868, Form 2350), no fee | Both | Match |
| Line 11: two or more employers, over $184,500 wages, excess over $11,439.00, one employer over the max -> Form 843, per spouse | Per EIN cap, per person | Match |
| Line 12 = Form 4136 | Form 4136 line 17 | Match |
| 13a Form 2439 box 2 | + K-1 code H | Match |
| 13b, 13c, 13d | figured / entered | Match |
| 13e = Form 1062 line 14 (new 2026) | `Form1062Compute` | Match |
| 13z: 960(c), Form 8689 | free items | Match (the app does not figure them) |
| 14, 15 sums | Same | Match |

## 9-10. Limits; history

Form 8689 / section 960(c) are typed, not figured. History: G-NEW-1..5 (2026-06-11), excess-SS audit 2026-08-05, D-w-2-1 (tier 1 on line 11),
V483 (line 12 from Form 4136), V487 (13c figured), V629 (Form 1062).
