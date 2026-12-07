# Schedule H - how the app does it

Tax year 2026. IRS rules: `C:/us-tax/lines_2026/forms/schedule-h.md`. Flowchart: `C:/us-tax/flowcharts_2026/forms/schedule-h.md`.
`TRCS` = `us-tax-be/src/main/java/com/ustax/microservices/TaxReturnComputeService.java`; `MS` = `us-tax-be/src/main/java/com/ustax/microservices/`.
Line numbers as of 2026-12-07.

---

## 1. Status

Computed from the Household employees screen (one row per employee, V342; states V435) by `MS/ScheduleHCompute.java` (`compute`, `:41`).
2026 amounts are in the code ($3,000, $184,500, $7,000, CA 0.015). One text-only item: the class javadoc still quotes 2025 figures
(**D26-sch-h-1**).

## 2. Inputs

Household employees (`schedule-h-taxpayer` / `-spouse`; entities `PfScheduleH`, `PfScheduleHEmployee`, `PfScheduleHState`): `hasHouseholdEmployees`;
per employee `cashWagesPaid`, `relationship` (SPOUSE / CHILD_UNDER_21 / PARENT), `parentExceptionApplies`, `under18AtAnyTime`,
`householdWorkPrincipalOccupation`, `employeeState`; `federalIncomeTaxWithheld`; `paidCashWages1000PlusAnyQuarter`; state disability fields;
line 10-12 answers and line 17 state rows.

## 3. How it is computed (`MS/ScheduleHCompute.java`)

1. Per employee not excluded and paid >= $3,000 (`ReferenceData.HOUSEHOLD_EMPLOYMENT_SS_MEDICARE_THRESHOLD`): line 1 += min(wages, $184,500),
   line 3 += wages, line 5 += wages over $200,000 (`:51-69`). FUTA wages += min(wages, $7,000) for non-family employees.
2. State disability payments added / subtracted (V526, `:70-120`).
3. Lines 2, 4, 6 at 12.4% / 2.9% / 0.9%; line 8; line C / line 9 from the quarter answer (blocking flag `SCHEDULE_H_FUTA_QUESTION_UNANSWERED`
   when unanswered, `:93-97`).
4. Part II: Section A when one state, on time and all wages taxable (line 16 = 0.6%); else Section B with columns (e)-(h), Worksheet 1 (90%
   late credit) and Worksheet 2 (credit reduction, `ReferenceData.FUTA_CREDIT_REDUCTION_RATES`, `:150-272`).
5. Line 25 = line 8; line 26 = line 8 + FUTA (`:139-141`).
6. TRCS: taxpayer's Schedule H always, spouse's only on MFJ; both line 26s -> Schedule 2 line 17a (`TRCS:6700-6733`); same employee on both
   spouses' forms -> `SCHEDULE_H_EMPLOYEE_ON_BOTH_SPOUSES` (B63).

## 4. Output and preview

`model/output/ScheduleH.java`; preview `us-tax-ui/src/app/forms/form-tax-return-schedule-h.component.ts`.

## 5. Tests

e2e `schedule-h-household-employment.spec.ts`, `tax-return-schedule-h-preview.spec.ts`, `household-employees-screen.spec.ts`; unit
`form-tax-return-schedule-h.component.spec.ts`.

## 6. Compared with the IRS rules

| # | IRS rule (source) | App | Status |
|---|---|---|---|
| 1 | $3,000 test, family / under-18 exclusions (`i1040sh.pdf` p. 3-5) | yes | Match |
| 2 | Wage base $184,500 (`p. 1, 5`) | `ReferenceData.SOCIAL_SECURITY_WAGE_BASE` | Match |
| 3 | Line 5 over $200,000 | yes | Match |
| 4 | FUTA $7,000, 0.6% / 6.0% / 5.4% | yes | Match |
| 5 | California only credit reduction state, 0.015 (`p. 10`) | `ReferenceData.java:219-220` | Match |
| 6 | Line 25 = 0 when line C was Yes | line 8 is 0 then | Match |
| 7 | Two Schedules H on a joint return | yes | Match |
| 8 | Class javadoc cites 2025 instructions, $2,800, $176,100 | comment only | **D26-sch-h-1** Deviation (text) - Fixed 2026-12-07 (be cc933ae3) |

## 7. History

V342 per-employee rows; V435 line 17 states; V526 state disability payments (2026-11-20); B63 two Schedules H (2026-10-19).
