# Schedule 3-A (Form 1040), Federal Public Benefit - how the app does it

Tax year 2026. IRS rules: `C:/us-tax/lines_2026/forms/schedule-3-a.md`. Picture: `C:/us-tax/flowcharts_2026/forms/schedule-3-a.md`. Lines:
`knowledge_2026/32abc.md`. `MS` = `us-tax-be/src/main/java/com/ustax/microservices/`. Line numbers as of be `1a1be6fc` (2026-12-07).

## 1. Status

Supported in the compute (V623): `MS/Schedule3AFederalPublicBenefit.java` figures lines 5-8 and Form 1040 lines 32b / 32c; two answers
are asked (line 7 on Refund and amount owed, line 8 per person on Identification). **Produced as a form** (2026-12-08, D26-sch-3a-1):
the Schedule 3-A preview and PDF map are built from the IRS DRAFT (f1040s3a--dft.pdf, 6/24/26) - re-check when the final is posted. Deviations recorded with the
lines: D26-32abc-1 (32c display), D26-32abc-2 (owner decision: unanswered line 8), D26-32abc-3 (fixed: line 5 = line 24a - Schedule 2 line 20, from the draft).

## 2. Where the user enters it

Line 7: `wantsFederalPublicBenefit` (`pf_refund_amount_owed`), blank = Yes. Line 8: `usCitizenNationalOrQualifiedAlien` on the taxpayer's
and spouse's Identification (`pf_identification`); help text on both screens.

## 3. Where it is stored

`out_form_1040`: `sch3a_refundable_credits`, `sch3a_line5_tax_liability`, `sch3a_line6_federal_public_benefit`, `sch3a_line7_wants_benefit`,
`sch3a_line8_eligible`, `pay_federal_public_benefit_not_received_32b`, `pay_total_after_schedule_3a_32c`.

## 4. How it is computed

`Schedule3AFederalPublicBenefit.apply` (`:34-71`):
1. Credits = EIC + ACTC + refundable AOTC + refundable adoption credit (each floored at 0). Zero -> nothing set (no Schedule 3-A).
2. Line 5 = Form 1040 `totalTax` (line 24a) - the class javadoc (`:23-24`) records this as a RE-CHECK item.
3. Line 6 = max(0, credits - line 5).
4. Line 7: No only on an explicit `false`; No -> 32b = line 6, line 8 left null.
5. Line 8 (`eligible`, `:74-82`): Yes when the taxpayer, or on a joint return either spouse, answered Yes; No when every asked person
   answered No; otherwise null -> figured Yes + `SCHEDULE_3A_STATUS_NOT_ANSWERED` (non-blocking, only when line 6 > 0).
6. 32b = 0 (Yes) or line 6 (No); 32c = max(0, 32a - 32b).

## 5-6. Flags; output

`SCHEDULE_3A_STATUS_NOT_ANSWERED`. `payments.schedule3A*`, `federalPublicBenefitNotReceived`, `totalAfterSchedule3A`.

## 7. Tests

`Schedule3AFederalPublicBenefitTest` (six cases).

## 8. Compared with the IRS rules

| IRS rule (`i1040gi.pdf p. 122-124`) | What the app does | Status |
|---|---|---|
| Only when 27a / 28 / 29 / 30 has an amount | Credits > 0 | Match |
| Line 6 = credits - income tax liability (line 5) | Line 5 = line 3 (Form 1040 line 24a) - line 4 (Schedule 2 line 20), as the IRS draft prints it | **Fixed (43e0e490)** D26-32abc-3 (re-check at the final) |
| Line 7 No -> 32b = line 6, no Part II | Same | Match |
| Line 8 single / MFS: own status; joint: either spouse, the other treated as qualified | Same; MFS spouse answer not read | Match |
| Line 8 answered Yes / No | Blank figured Yes, blocking non-overrideable when line 6 > 0 | Fixed (3e83c36b) |
| Schedule 3-A attached | Preview from the IRS draft (attachedForms.schedule3aList, form-tax-return-schedule-3a) | **Fixed (43e0e490 / e8a7d07) D26-sch-3a-1** (re-check at the final) |
| IRS-figured EIC: no Schedule 3-A | The app always figures the EIC | n/a |
| Status on the date the first return claiming the credit is filed | One answer, no amended-return history | Not supported (original returns only) |

## 9-10. Limits; history

V623 (2026). Re-check when the IRS publishes the form (lines 1-5 wording).
