# Schedule 3 (Part I) - how the app does it

Tax year 2026. IRS rules: `C:/us-tax/lines_2026/forms/schedule-3.md`. Flowchart: `C:/us-tax/flowcharts_2026/forms/schedule-3.md`. **Part I
only; Part II (lines 9-15) comes with step 37.** `TRCS` = `us-tax-be/src/main/java/com/ustax/microservices/TaxReturnComputeService.java`.
Line numbers as of 2026-12-07.

---

## 1. Status

Every Part I line is computed and applied to `Schedule3NonrefundableCredits`; the totals are summed in `finalizeSchedule3Totals`
(`TRCS:43493-43526`). The order of the credits follows the 2026 credit limit worksheets. Deviations found: D26-8936-1 (Form 8936 limit
lists line 6i instead of 6l), D26-1116-1 (no-Form-1116 election limit), D26-8863-1 (student SSN marked "not valid for employment"),
D26-8880-1 (help text), and the line 19 items in `knowledge_2026/19.md`.

## 2-3. Where the user enters it / stored

Each credit's own screen (see the form files). Output `out_schedule_3` (`entity/OutSchedule3*`), mapper
`output/Schedule3OutputMapper.java:83`, `:170-184` (5a, 5b, 6a ... 6z columns).

## 4. How it is computed - the order in `prepare`

| # | Line | Method / call site | Its limit subtracts |
|---|---|---|---|
| 1 | 1 | `computeForm1116` / `applyForeignTaxCreditToSchedule3` (`TRCS:7858`, `7874`) | (line 20 of Form 1116) |
| 2 | 6l | `Form8978NegativeAdjustment.setLine6l` (`TRCS:7481`), capped at line 18 by `apply` (`TRCS:8519`) | - |
| 3 | 2 | `finalizeForm2441PartII` / `applyChildDependentCareCredit` (`TRCS:7928-7929`) | 1, 6l |
| 4 | 6d | `computeScheduleR` / `applyScheduleRToSchedule3` (`TRCS:7968-7979`) | (Schedule R) |
| 5 | 3 | `computeForm8863` / `applyForm8863ToSchedule3` (`TRCS:7989-7994`) | 1, 2, 6d, 6l |
| 6 | 4 | `computeForm8880` / `applyForm8880ToSchedule3` (`TRCS:8000-8002`) | 1-3, 6d, 6l |
| 7 | 5a (first pass) | `computeForm5695List` (`TRCS:8080-8090`) | - |
| 8 | 6f / 6m | `computeForm8936ScheduleAList` / `applyForm8936ScheduleAToSchedule3` (`TRCS:8091-8104`) | 1-4, (5b), 6d, **6i** (D26-8936-1) |
| 9 | Form 1040 line 19 | `computeSchedule8812` (`TRCS:8132-8137`) | 1-4, 6d, 6f, 6l, 6m |
| 10 | 6g | `computeForm8396` / `applyForm8396ToSchedule3` (`TRCS:8240-8251`) | line 19 / Worksheet B line 14, 1-4, 6d, 6f, 6l, 6m |
| 11 | 6c | `applyAdoptionCredit` (`TRCS:8270-8272`) | (Form 8839 worksheet) |
| 12 | 6h | `computeForm8859` / `applyForm8859ToSchedule3` (`TRCS:8299-8308`) | |
| 13 | 5a (final) | `finalizeForm5695` (`TRCS:8314-8319`) | 6l, 1, 2, 6d, 3, 4, 6m, 6f, line 19 / WS B 14, 6g, 6c, 6h |
| 14 | line 19 again | `finalizeSchedule8812ClwB` (`TRCS:8326`) | Worksheet A line 4 = 5a + 6c + 6g + 6h |
| 15 | 6i | `computeForm8834` (`TRCS:8333-8344`) | |
| 16 | 6j | `computeForm8911` / `applyForm8911ToSchedule3` (`TRCS:8360-8381`) | line 19 + nearly all |
| 17 | 6a | `applyGeneralBusinessCreditToSchedule3` (`TRCS:8403-8405`, method `TRCS:40554`) | line 10b = line 19 + Sch 3 2-4, 5a, 7 less 6a, 6b, 6k |
| 18 | 6b | `computeForm8801` / `applyForm8801ToSchedule3` (`TRCS:8412-8430`) | line 19 + Sch 3 1-6z less 6b, 6k |
| 19 | 6k | `computeForm8912` / `applyForm8912ToSchedule3` (`TRCS:8434-8449`) | |
| 20 | totals | `finalizeSchedule3Totals` (`TRCS:8520`) -> `computeLine20ThroughLine24` (`TRCS:8523`) | |

Line 5b is set to null (`TRCS:43271`); line 6z is never set by the compute; there is no 6e field.

## 5-6. Flags / output

Flags belong to each credit. Output `Schedule3.nonrefundableCredits` (JSON `schedule3.nonrefundableCredits.*`); preview
`us-tax-ui/src/app/forms/form-tax-return-schedule3.component.ts` (5b / 6e "Reserved for future use", `:160`, `:165`).

## 7. Tests

e2e `schedule3-credits-sum-line20.spec.ts`, `credits-ordering-audit.spec.ts`, `line20-nonrefundable-credits.spec.ts`; Java
`Ty2026TaxAndCreditsRulesTest`, `Ty2026CreditFormsTest`.

## 8. Compared with the IRS rules

| # | IRS rule (source) | What the app does | Result |
|---|---|---|---|
| 1 | Line 8 = 1 + 2 + 3 + 4 + 5a + 7; 5b reserved (`f1040s3.pdf`; `i1040gi.pdf p. 6`) | `TRCS:43517-43525`; 5b null | Match |
| 2 | 6z blank (`i1040gi.pdf p. 120`) | never set | Match |
| 3 | Form 2441 / 8863 / 8880 / 8812 / 8396 / 5695 / 3800 / 8801 worksheet lists | as table above | Match |
| 4 | Form 8936 line 11 "lines 1 through 4, 6d, 6l, and 6m"; line 16 "1 through 4, 6d, and 6l" (`i8936.pdf p. 6`) | subtracts 1-4, 5b, 6d, **6i** (and 6m for 6f); not 6l (`TRCS:43067-43100`) | **Deviation D26-8936-1 - Fixed 2026-12-07 (be 24b0eec8; "6I" read as 6l)** |
| 5 | Schedule 3 line 1 election: smaller of foreign taxes or "line 16, and Schedule 2, line 1a" (`i1040gi.pdf p. 118`) | line 16 + Schedule 2 line 1z, less Form 4972 and section 962 tax (`TRCS:50381-50384`) | **Deviation D26-1116-1 - Fixed 2026-12-07 (be 3c4703d4)** (low) |
| 6 | 6f / 6m only for a binding contract by 9/30/2025 delivered after 12/31/2025 (`i1040gi.pdf p. 119-120`) | `TRCS:31286-31330`, notes `TRCS:42927`, `43016` | Match |
| 7 | 6j ends after June 30, 2026 (`i1040gi.pdf p. 119`) | `MS/Form8911Stops.java:38` | Match |
| 8 | Negative Form 8978 worksheet (`i1040gi.pdf p. 120`) | `Form8978NegativeAdjustment` | Match |

## 9. Limits and out of scope

Schedule R, Forms 8834, 8859, 8912 and 8978 were checked only for their position and worksheet inputs (not in this step's list).

## 10. History

`history.md` 2026-12-03 TY2026 logic round; credit-ordering audits 2026-07-30, 2026-08-04, 2026-11-09 (general business credit and
Form 8801 moved after the other credits).
