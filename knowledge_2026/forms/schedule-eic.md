# Schedule EIC (Form 1040) - how the app does it

Tax year 2026. IRS rules: `C:/us-tax/lines_2026/forms/schedule-eic.md`. Picture: `C:/us-tax/flowcharts_2026/forms/schedule-eic.md`. `MS` =
`us-tax-be/src/main/java/com/ustax/microservices/`. Line numbers as of be `1a1be6fc` (2026-12-07).

## 1. Status

Produced (1C-29, owner-approved 2026-11-25) as a pure-HTML preview when line 27a is more than zero and the EIC counted a qualifying child
(or a child without a valid SSN - self-only EIC). **Deviations: D26-sch-eic-1** (line 3 skip test uses "born after 2006" - the 2026 form
says 2007), **D26-sch-eic-2** (text: class / preview comments say 2025). Not supported: "Died" on line 2 for a child born and died in 2026
without an SSN; the "7" / "12" months rules of line 6 (the months entered are printed, capped at 12).

## 2. Where the user enters it

Dependents (name, SSN, DOB, relationship, student, disabled, months in the United States) and the typed child rows of the Earned income
credit screen (`childFirstName`, `childLastName`, `childSSN`, `childYearOfBirth`, `relationship`, `isFullTimeStudent`,
`isPermanentlyDisabled`, `monthsLivedWithTaxpayer`) - `MS/EicInputs.java:150-171`.

## 3. Where it is stored

The children are noted during the EIC (`ScheduleEicCompute.note`, called in `computeLine27aEIC`) and written as attached-form fields
(`AttachedFormInputs.note(FORM "SCHEDULE_EIC", ...)`) by `ScheduleEicCompute.finish` (`TaxReturnComputeService.java:9262`).

## 4. How it is computed

`MS/ScheduleEicCompute.java`:
1. `finish` (`:46-53`): only when line 27a > 0.
2. `fields` (`:55-61`): the counted children with a valid SSN (first three); with none, child 1 of those meeting the conditions without a
   valid SSN (self-only EIC) - its ITIN / ATIN printed only when 9 digits.
3. `child` (`:63-90`): line 1 name; line 2 SSN; line 3 four year digits; **skip 4a / 4b when `year > 2006` and younger (`:77`)**; else 4a
   Yes for a student under 24 and younger, No otherwise, then 4b from `isPermanentlyDisabled`; line 5 relationship (capitalised); line 6
   months (0-12).

## 5-6. Flags; output

None of its own. `computation.attachedForms.scheduleEicList[0].fields`; preview `us-tax-ui/src/app/forms/form-tax-return-schedule-eic.
component.ts` from `public/irs/f1040sei_elements.json` (the 2026 layout - its text contains "2007" and "2026").

## 7. Tests

Unit `ScheduleEicTest` (lines 1-6, self-only with ITIN, none without the credit).

## 8. Compared with the IRS rules

| IRS rule (`f1040sei.pdf`, 2026) | What the app does | Status |
|---|---|---|
| Attach with a qualifying child, also without a valid SSN (p. 1-2) | Yes, when 27a > 0 | Match |
| Up to three children | First three | Match |
| Self-only: child 1, ITIN / ATIN / invalid SSN on line 2, else blank | Same | Match |
| Line 3: "If born after 2007 and the child is younger ... skip lines 4a and 4b" | `year > 2006` - a child born in 2007 (19 at the end of 2026, so a student or disabled to qualify) gets 4a / 4b left blank | **Deviation D26-sch-eic-1 - Fixed 2026-12-07 (be 481511f3)**: `year > computeYear() - 19` |
| Line 2 "Died" for a child born and died in 2026 without an SSN | Not printed | Not supported (no input for it) |
| Line 6 "7" when more than half the year but less than 7 months; "12" when born or died in 2026 and home more than half the time alive | Prints the months entered (the EIC itself requires > 6) | Not supported (whole months entered; born / died rule left to the user's entry) |
| Form year | 2026 layout file; Java / TS comments say "(2025)" | D26-sch-eic-2 (text) - Fixed 2026-12-07 (be 481511f3, ui 353c32a) |

## 9-10. Limits; history

1C-29 (2026-11-25, option a). This rebuild: D26-sch-eic-1 / -2 recorded.
