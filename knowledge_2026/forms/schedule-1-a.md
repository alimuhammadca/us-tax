# Schedule 1-A (Form 1040) - how the app does it

Tax year 2026. IRS rules: `C:/us-tax/lines_2026/forms/schedule-1-a.md`. Flowchart: `C:/us-tax/flowcharts_2026/forms/schedule-1-a.md`. Line:
Form 1040 line 13a (`knowledge_2026/13ab.md`). Paths are relative to `C:/us-tax`. `TRCS` =
`us-tax-be/src/main/java/com/ustax/microservices/TaxReturnComputeService.java`; `MS` = `us-tax-be/src/main/java/com/ustax/microservices/`;
`S1AC` = `MS/Schedule1AComputations.java`. Line numbers as of 2026-12-06. Analysis step (parallel): no code changed; findings in
`lines_2026/_findings/step33_12f-15.md`.

**Line numbers.** The output model `Schedule1A` keeps the 2025 field names (`line13TipsDeduction` = 2026 line 15, `line21Overtime...` =
27, `line30CarLoan...` = 36, `line37EnhancedSenior...` = 43, `line38Total` = 44; `line4cTipsAsEmployee` = line 5, `line5TipsTradeOrBusiness`
= line 7, `line6TotalTips` = line 8, `line7TipsCapped` = line 9, `line14a/14b/14c` = lines 17 / 19 / 20 ...). The preview maps them onto
the 2026 boxes (`us-tax-ui/src/app/forms/form-tax-return-schedule-1a.component.ts:159-202` tooltips, `:309-388` values).

---

## 1. Status

Computed for 2026 (`S1AC:130-1045`; `S1AC` line 44 at `:965`). Part I MAGI with computed Form 2555 lines 45 / 50 and Form 4563; Part II tips per employer (line 4,
V644) from W-2 box 12 code TP and Form 4137 column (c), box 14b TTOC rules, SSTB, trade tips from 1099-NEC 1b / MISC 13a / K 1c per
business under the net income limit, Form 8919 firms on line 4; Part III overtime from code TT / 1099-NEC 1d / MISC 14 (blank typed
amount only); Part IV per vehicle with the loan / vehicle tests, refinance proportion, business share, obligor after death, ceiling
rounding; Part V age from the date of birth (born before January 2, 1962), death before 65, valid SSN. Line 44 -> printed Form 1040 line
13a.

Deviations: **D26-sch-1a-1** (line 28 rows blank on the preview; deferred, outstanding 107), **D26-sch-1a-2** (rows 6 / 16 / 18 blank; Fixed - be a1461e83 + cdc66f03; Form 8919 firm overtime on line 16 still open, outstanding 108),
**D26-sch-1a-3** (overtime typed / derived amount wins over code TT; 2025 help - **owner decision**).

## 2. Where the user enters it

| Sidebar | Form | Questions / fields | Saved keys (taxpayer prefix shown) |
|---|---|---|---|
| Deductions | Additional deductions (Schedule 1-A) (`additional-deductions-taxpayer` / `-spouse`, `us-tax-ui/src/app/forms/form-additional-deductions.component.html`) | Qualified tips received? occupation on the list? SSTB? | `taxpayerReceivedQualifiedTips`, `taxpayerTippedOccupationConfirmed`, SSTB answer |
| | | Tips on Forms 1099 not entered as statements; qualified part of a 1099 / W-2 with TTOC 000 + a listed code; business net income limit | `taxpayerManualTipsFromNonStatementSources`, `w2TipAmounts`, `tip1099...`, `taxpayerTradeTipsNetIncomeCap` |
| | | Overtime: received? W-2 qualified overtime; "Or: total pay for the overtime hours" + rate; 1099 overtime (`:146-192`) | `taxpayerReceivedQualifiedOvertime`, `taxpayerOvertimeFromW2Box1Amount`, `taxpayerOvertimeTotalPay`, `taxpayerOvertimeRateMultiple`, `taxpayerOvertimeFromNonW2SourcesAmount` |
| | | Territory-excluded tips / overtime | `taxpayerTipsExcludedTerritory`, `taxpayerOvertimeExcludedTerritory` |
| | | Car loan: paid interest on a new vehicle? per vehicle VIN, origination date, interest, refinance, Schedule C / E / F share, new / first lien / US assembly / APV / personal use / originated by you / obligor after death | `paidCarLoanInterestOnNewVehicle`, `carLoanVehicles[]` |
| | | Puerto Rico excluded income | `puertoRicoExcludedIncome` |
| Statements | W-2 (box 12 TP / TT, box 14b), 1099-NEC (1b, 1c, 1d), 1099-MISC (13a, 13b, 14), 1099-K (1c, 1d) | - | statement fields |
| Personal | Identification | date of birth, SSN, "not valid for employment", date of death | - |

## 3. Where it is stored

Inputs `pf_additional_deductions` + `pf_additional_deductions_vehicle` / `_tip1099` / `_tip_part`. Output `out_schedule_1a`
(`us-tax-be/src/main/java/com/ustax/entity/OutSchedule1a.java`; mapper `MS/output/Schedule1AOutputMapper.java`; line 4 rows as JSON, V644).

## 4. How it is computed

1. **Opt-in** (`S1AC:148-170`): any part answered, or the senior age test (Part V needs no opt-in). Married: Parts II, III, V only on MFJ
   (`eligibleForPerPersonParts`, `S1AC:187`). Valid SSN = `SsnForWork.validForWork` (not an ITIN, not "not valid for employment").
2. **Part I** (`S1AC:189-230`): MAGI = 11b + Puerto Rico + computed Form 2555 line 45 / line 50 (`LowMediumG2.line45`,
   `LowMediumGb.line50`) + computed Form 4563 line 15. Spouse Form 2555 dropped on MFS (`TRCS:6955`).
3. **Part II tips** (`S1AC:292-410`): per person, if tips received, occupation confirmed, not SSTB, valid SSN: line 4 rows
   (`TipsByEmployer.rows`, column (v) = larger of code TP and Form 4137 column (c)), trade tips (`BusinessTipsLimit.trade`, per-business
   net income limit) -> raw tips less the territory-excluded part; combined, capped $25,000, phase-out `computeTipsOvertimePhaseout`
   (FLOOR buckets x $100 over $150,000 / $300,000, `TRCS:48039-48046`).
4. **Part III overtime** (`S1AC:464-503`): W-2 part = typed amount, or total pay x 0.5 / rate when total pay is entered
   (`schedule1AQualifiedOvertime`, `TRCS:47963-47983`); statements fill only a blank typed amount (`Schedule1AStatementCodes.withStatementOvertime`,
   `MS/Schedule1AStatementCodes.java:171-204`) - D26-sch-1a-3. Cap $12,500 / $25,000 MFJ, same phase-out.
5. **Part IV car loan** (`S1AC:577-840`): vehicles of both forms on MFJ, own on MFS; each vehicle needs VIN (blocking
   `LINE13B_CAR_LOAN_MISSING_VIN`), origination after 2024-12-31 (blocking), Yes to new / first lien / US assembly / APV / personal use /
   originated by you (No -> vehicle dropped with an advisory; unanswered -> blocking); refinance proportion; Schedule C / E / F share
   off (B68, V640). Cap $10,000; phase-out CEILING buckets x $200 over $100,000 / $200,000 (`TRCS:48053-48060`); territory proration of
   line 36 (`S1AC:962`).
6. **Part V seniors** (`S1AC:889-960`): per person born on or before 1962-01-01 (`isBornBeforeAge65Cutoff`, `TRCS:48107-48115`), or 65 at
   death (`age65AtDeath`); $6,000 - 6% x excess over $75,000 / $150,000; x eligible count.
7. **Line 44** = 15 + 27 + 36 + 43 (`S1AC:965`) -> `Deductions.additionalDeductions` (`TRCS:6979-6981`).

## 5. Flags and advisories

| Code | Blocks? | When | Where |
|---|---|---|---|
| `SCHEDULE_1A_LINE4_MORE_THAN_FIVE_EMPLOYERS` | No | more than five line 4 rows | `S1AC:1006` |
| `SCHEDULE_1A_TIPS_SPECIFIED_SERVICE` | No | SSTB answered Yes | `S1AC:1056-1074` |
| `W2_BOX14B_TIPS_NOT_QUALIFIED` / `W2_BOX14B_TIPS_PARTLY_QUALIFIED` / `W2_BOX7_TIPS_WITHOUT_CODE_TP` | No | TTOC 000 / mixed / no code TP | `MS/Schedule1AStatementCodes.java:31-36` |
| `FORM_1099_TTOC_TIPS_PARTLY_QUALIFIED` | No | 1099 TTOC mixed | `MS/Tips1099.java:21` |
| `SCHEDULE_1A_OVERTIME_RATE_REQUIRED_<p>` / `_RATE_BELOW_TIME_AND_A_HALF_<p>` | No | total pay without rate / rate < 1.5 | `TRCS:47968`, `:47976` |
| `LINE13B_CAR_LOAN_MISSING_VIN` | Yes | interest without VIN | `S1AC:629` |
| `LINE13B_CAR_LOAN_INVALID_ORIGINATION_DATE` | Yes | no date / before 2025 | `S1AC:647` |
| `LINE13B_CAR_LOAN_VEHICLE_DOES_NOT_QUALIFY` / `_VEHICLE_EXCLUDED` | Yes (unanswered) / No (a No) | vehicle tests | `S1AC:701`, `:709` |
| `LINE13B_CAR_LOAN_REFINANCED_PRE2025_LOAN` | No | refinance of a pre-2025 loan | `S1AC:727` |
| `CAR_LOAN_INTEREST_BUSINESS_SHARE_REMOVED` / `CAR_LOAN_VEHICLE_MAINLY_BUSINESS_USE` / `CAR_LOAN_INTEREST_MAY_BE_ON_SCHEDULE_C` | No | business vehicle by VIN | `S1AC:761-795` |

(The `LINE13B_` prefix is the 2025 line name of Schedule 1-A; the codes are kept.)

## 6. What it produces

| Item | Value |
|---|---|
| Output | `Schedule1A` (`us-tax-be/src/main/java/com/ustax/model/output/Schedule1A.java`), `Schedule1ATipEmployer` rows |
| JSON | `schedule1A.*`; `form1040.deductions.additionalDeductions` |
| Database | `out_schedule_1a`; `out_form_1040.deductions_additional_13b` |
| Preview | `form-tax-return-schedule-1a.component.ts` on `public/irs/f1040s1a_elements.json` (2026 page layout, 2025 semantic key names); rows 4a-4e filled; rows 6a-6e, 16a-16e, 18a-18e, 28a / 28b blank (D26-sch-1a-1, -2) |

## 7. Tests

Java: `Schedule1AReviewTest`, `Schedule1ATipsLinesTest`, `Schedule1A2026W2TipSourcesTest`, `Schedule1ATipsSpecifiedServiceTest`,
`TipsByEmployerTest`, `Tips1099AmountsTest`, `Tips1099TtocTest`, `TipsDeflationTest`, `BusinessTipsLimitTest`, `TerritoryTipsOvertimeTest`,
`CarLoanInterestBusinessShareTest`, `CarLoanObligorAfterDeathTest`; `TaxReturnComputeServiceTest` (`schedule1A*` cases, MFS guards).
E2E: `line13b-additional-deductions.spec.ts`, `additional-deductions-screen.spec.ts`, `additional-deductions-1099-tips-part.spec.ts`,
`additional-deductions-w2-tips-part.spec.ts`, `additional-deductions-tips-per-business.spec.ts`, `mfs-spouse-additional-deductions.spec.ts`,
`mfs-spouse-tips.spec.ts`, `open-questions-b68-car-loan-business-share.spec.ts`, `open-questions-b86-schedule1a-tips-lines.spec.ts`.

## 8. Compared with the IRS rules

| # | IRS rule (2026 source) | What the app does | Result |
|---|---|---|---|
| 1 | Part I MAGI = 11b + 2a-2d (`f1040s1a.pdf` p. 1) | `S1AC:189-230` | Match |
| 2 | Married must file jointly for II, III, V; IV allowed (`i1040gi.pdf` pp. 105, 108, 111; p. 109) | `eligibleForPerPersonParts`; Part IV ungated | Match |
| 3 | Valid SSN for work, the earner's (pp. 107, 109, 112) | `SsnForWork.validForWork` per person | Match |
| 4 | Line 4: code TP vs Form 4137 col (c), larger, per employer; listed occupations only (p. 107) | `TipsByEmployer`, box 14b rules | Match |
| 5 | Line 6: per business, net income less allocable deductions; 1099 box 1b / 13a / 1c (pp. 107-108) | `BusinessTipsLimit`, `Tips1099` | Match |
| 6 | Form 8919 worker's 1099 tips on line 4 (p. 107) | `Form8919Tips.split` | Match |
| 7 | SSTB tips not qualified (p. 106) | SSTB answer, `S1AC:1063` | Match |
| 8 | $25,000 combined; $100 per full $1,000 over $150k / $300k (lines 9-15) | `S1AC:385-402`, FLOOR | Match |
| 9 | Line 16 only W-2 code TT; line 18 only 1099-NEC 1d / MISC 14 (p. 109) | Statement amounts (code TT / 1099-NEC 1d / 1099-MISC 14) replace a typed one; typed counts only with none; total pay x rate removed (V687) | Fixed (1414561f) |
| 10 | $12,500 / $25,000 MFJ combined, same phase-out (lines 21-27) | `S1AC:486-500` | Match |
| 11 | Part IV loan / vehicle tests incl. obligor after death and the two Yes / No questions (pp. 110-111) | `S1AC:600-740` | Match |
| 12 | Column (ii) interest deducted elsewhere off (p. 111) | Schedule C / E / F share off (B68, V640) | Match |
| 13 | $10,000; $200 per $1,000 or part over $100k / $200k (lines 30-36) | CEILING buckets | Match |
| 14 | Born before January 2, 1962; death before 65 out; $6,000 - 6% (lines 37-43; pp. 111-112) | `isBornBeforeAge65Cutoff` (TAX_YEAR - 64), `age65AtDeath` | Match |
| 15 | VIN, columns (ii) / (iii) and the Yes / No boxes on the return (pp. 109, 111) | `line28Vehicles` (VIN, (ii), (iii), Yes / Yes per counted vehicle; note over two) | **Deviation D26-sch-1a-1 - Fixed 2026-12-07 (be ed9b99da, ui de81595; V652)** |
| 16 | Rows 6a-6e, 16a-16e, 18a-18e (`f1040s1a.pdf` pp. 1-2) | Rows 16a-16e / 18a-18e filled (`Schedule1AOvertimeRows`, reconciled to lines 17 / 19; line 18 (i) / (ii) blank); rows 6a-6e filled (`Schedule1ABusinessTipRows` from `BusinessTipsLimit.trade`, column (xiii) adds to line 7) | **Deviation D26-sch-1a-2 - Fixed (be a1461e83 + cdc66f03, ui 898c2f1 + 429ed10; V653, V697); still open: a Form 8919 firm's 1099 overtime shown on line 16 instead of 18 (outstanding 108)** |
| 17 | Line 44 -> Form 1040 line 13a | `additionalDeductions` -> printed 13a box | Match |

## 9. Limits and out of scope

- Additional Schedules 1-A (more than five rows / two vehicles) are not printed; an advisory covers line 4 only.
- Form 1040-NR Schedule 1-A variants (U.S. nationals, treaty residents) are not produced.
- Tips / overtime of a territory resident: the excluded part is entered by the filer (Pub. 570; 1A-17).

## 10. History

| Date | Entry |
|---|---|
| 2026-12-07 | D26-sch-1a-1 / -2 deferred (outstanding 107 / 108; need output JSON columns); D26-sch-1a-3 owner question Q-D26-sch-1a-3 |
| 2026-12-05 | Line 4 per employer (V644); box 14b / 1099 TTOC (V647, V648); code TP only (V642); code TT / 1099 1d / 14 overtime |
| 2026-11-23 | Territory tips / overtime (V563) |
| 2026-11-19 | SSTB tips (V523); obligor after death (V524) |
| 2026-11-10 | Opening question removed; typed Form 2555 / 4563 amounts dropped (V456); ITIN not valid (V490) |
| 2026-10 | 1099 tips amount (V494), W-2 box 14 answers (V495), per-business limit (V496), business vehicle share (B68) |
| 2026-09-10 | Senior deduction without opt-in (sc_00308) |
