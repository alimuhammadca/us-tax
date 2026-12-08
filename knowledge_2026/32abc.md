# Form 1040 lines 32a, 32b, 32c - how the app does it

Tax year 2026. IRS rules: `C:/us-tax/lines_2026/32abc.md`. Picture: `C:/us-tax/flowcharts_2026/32abc.md`. Schedule 3-A:
`knowledge_2026/forms/schedule-3-a.md`. `TRCS` = `us-tax-be/src/main/java/com/ustax/microservices/TaxReturnComputeService.java`, `MS` =
`us-tax-be/src/main/java/com/ustax/microservices/`, `UI1040` = `us-tax-ui/src/app/forms/form-tax-return-1040.component.ts`. Line numbers as
of be `1a1be6fc` (2026-12-07).

## 1. Status

Supported since V623: 32a, Schedule 3-A lines 6-8, 32b and 32c are computed and persisted; the preview prints 32a-32c. The Schedule 3-A
form itself has no preview (the IRS hasn't published it). **Deviations: D26-32abc-1** (line 32c blank when 32a has only a Schedule 3 line
15 amount), **D26-32abc-2** (owner decision: an unanswered citizenship / qualified-alien question is figured as Yes with a non-blocking
note), **D26-32abc-3** (fixed 43e0e490: Schedule 3-A line 5 = Form 1040 line 24a less Schedule 2 line 20, from the IRS draft).

## 2. Where the user enters it

- Refund and amount owed screen: `wantsFederalPublicBenefit` ("Refunded credits (Schedule 3-A, line 7)"; blank = Yes;
  `us-tax-ui/src/app/forms/form-refund-and-amount-owed.component.ts:106`, help `us-tax-ui/src/app/data/refund-and-amount-owed-help.ts:46`).
- Identification (taxpayer / spouse): `usCitizenNationalOrQualifiedAlien` (Schedule 3-A line 8; `form-identification-taxpayer.component.ts:
  201-212`, spouse `:231-242`).

## 3. Where it is stored

`pf_refund_amount_owed.wants_federal_public_benefit`, `pf_identification.us_citizen_national_or_qualified_alien` (V623); results in
`out_form_1040` (`pay_federal_public_benefit_not_received_32b`, `pay_total_after_schedule_3a_32c`, `sch3a_*`;
`MS/output/Form1040OutputMapper.java:345-351`).

## 4. How it is computed

`computeLine31ThroughLine38`:

1. **32a** (`TRCS:44314-44347`): 27a + 28 + 29 + 30 + 31, null when 0 (`totalOtherPaymentsAndRefundableCredits`).
2. **Schedule 3-A** - `Schedule3AFederalPublicBenefit.apply` (`MS/Schedule3AFederalPublicBenefit.java:34-71`, called `TRCS:44351`):
   credits = 27a + 28 + 29 + 30; none -> return 0 **without setting 32b / 32c** (D26-32abc-1); line 5 = Form 1040 `totalTax` (line 24a,
   D26-32abc-3); line 6 = max(0, credits - line 5); line 7 = `wantsFederalPublicBenefit` (blank = Yes); line 7 No -> 32b = line 6; else
   line 8 = `eligible(joint, taxpayer, spouse)` (Yes if either spouse on a joint return says Yes; No if all asked say No; null when
   unanswered -> figured Yes with `SCHEDULE_3A_STATUS_NOT_ANSWERED`, non-blocking, D26-32abc-2); 32b = 0 on Yes, line 6 on No; 32c = 32a -
   32b.
3. MFS: the spouse's status is not passed (`TRCS:8549-8550`).

## 5. Flags and advisories

`SCHEDULE_3A_STATUS_NOT_ANSWERED` (non-blocking; only when line 6 > 0).

## 6. What it produces

`payments.totalOtherPaymentsAndRefundableCredits` (32a), `federalPublicBenefitNotReceived` (32b), `totalAfterSchedule3A` (32c),
`schedule3ARefundableCredits`, `schedule3ALine5TaxLiability`, `schedule3ALine6FederalPublicBenefit`, `schedule3ALine7WantsBenefit`,
`schedule3ALine8Eligible`. Preview fields `line32_total_other_payments_refundable_credits` (labelled 32a), `line32b_amount_from_schedule3a`,
`line32c_subtract_line32b_from_line32a` (`UI1040:1045-1047`; the 2026 `f1040_fields.json` has all three boxes). Form 1040-SR / -NR / -SS
previews have their own copies.

## 7. Tests

Unit `Schedule3AFederalPublicBenefitTest` (citizen, line 7 No, not qualified, joint one spouse, unanswered, no credit); e2e
`line32-total-other-payments.spec.ts`.

## 8. Compared with the IRS rules

| IRS rule (source) | What the app does | Status |
|---|---|---|
| 32a = 27a + 28 + 29 + 30 + 31 (`f1040.pdf p. 2`) | Same | Match |
| Line 6 = credits - income tax liability (line 5), if more (`i1040gi.pdf p. 122`) | line 5 = Form 1040 line 24a (`totalTax`) | **Fixed (43e0e490)** D26-32abc-3: the IRS draft prints line 5 = line 3 (line 24a) - line 4 (Schedule 2 line 20); re-check at the final |
| Line 7 No -> line 6 on 32b, skip Part II (`p. 124`) | Same | Match |
| Line 8 Yes -> 0; No -> line 6; joint: either spouse (`p. 124`) | Same | Match |
| Line 8 must be answered (Yes or No) - a declaration | Unanswered: figured Yes, blocking non-overrideable `SCHEDULE_3A_STATUS_NOT_ANSWERED` when line 6 > 0 | Fixed (3e83c36b) |
| 32c = 32a - 32b; line 33 adds 32c (`f1040.pdf p. 2`) | Line 33 uses 32a - 32b; but 32c is set only when a Schedule 3-A credit exists - with only line 31 the preview prints 32a and leaves 32c blank (`UI1040:1047`) | **Deviation D26-32abc-1 - Fixed 2026-12-07 (be 176e827f)**: with no Schedule 3-A, `totalAfterSchedule3A` = 32a |
| Attach Schedule 3-A when 27a-30 has an amount | No Schedule 3-A preview / form produced | **Fixed (43e0e490 / e8a7d07)** D26-sch-3a-1: Schedule 3-A preview from the IRS draft (`forms/schedule-3-a.md`) |
| Status tested on the date the return first claiming the credit is filed (`p. 123`) | One answer per person, no date / amended-return history | Not supported (original returns only - the app has no amended-return flow) |

## 9. Limits and out of scope

Form 1040-X timing rules; the Schedule 3-A printed form.

## 10. History

V623 (2026 Schedule 3-A, lines 32b / 32c, the two answers).
