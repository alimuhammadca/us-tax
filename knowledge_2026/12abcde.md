# Form 1040 lines 12a-12e - how the app does it

Tax year 2026. IRS rules: `C:/us-tax/lines_2026/12abcde.md`. Flowchart: `C:/us-tax/flowcharts_2026/12abcde.md`. Schedule A detail:
`knowledge_2026/forms/schedule-a.md`; Form 8283: `knowledge_2026/forms/8283.md`.
Paths are relative to `C:/us-tax`. `TRCS` = `us-tax-be/src/main/java/com/ustax/microservices/TaxReturnComputeService.java`;
`MS` = `us-tax-be/src/main/java/com/ustax/microservices/`. Line numbers as of 2026-12-07 (read-only analysis step, no code changed).

---

## 1. Status

All five lines are computed in `computeLine12` (`TRCS:14465`) with the 2026 amounts (`MS/ReferenceData.java:297-307`): $16,100 /
$32,200 / $24,150, $1,650 / $2,050 a box, born before January 2, 1962, dependent worksheet $900 / $450 / $1,350. Age 65 comes from the
date of birth (and the date of death for someone who died in the year); blindness, the dependent and dual-status answers and the
separate-return spouse answers are typed. Lines 12b and 12c force a $0 standard deduction; the dependent worksheet and the age / blind
chart follow the 2026 instructions. The net qualified disaster loss is added to the standard deduction and printed on Schedule A
lines 17b / 17c / 17z (2026 layout). The 2026 choice compares itemized deductions with the standard deduction **plus line 12f**.

Three findings (details in section 8 and `lines_2026/_findings/step32_11b-12e.md`):

- **D26-12abcde-1** - the Form 1040 preview prints the line 12a / 12d **spouse** boxes from the raw answers, also on head of household,
  single and surviving-spouse returns and on a separate return whose spouse fails the no-income test - boxes the count (correctly)
  ignores. Wrong form display. Fixed 2026-12-07 (be 1a1be6fc).
- **D26-12abcde-2** - the automatic standard-or-itemized choice is made **before** the 2026 limit on itemized deductions (Schedule A
  line 18). A high-income return whose itemized deductions fall below the standard deduction after the limit stays itemized (and loses
  line 12f). Wrong tax amount (rare). Fixed 2026-12-07 (be fce60f2c).
- **D26-12abcde-3** - help texts on Standard or itemized deductions still give the 2025 SALT amounts ($40,000 / $500,000) and do not
  mention the 2026 0.5% charitable floor or the 90% gambling-loss rule. Text only. Fixed 2026-12-07 (ui e32a04e).

Schedule A findings are in `knowledge_2026/forms/schedule-a.md` (D26-sch-a-1 ... -5); Form 8283 has none.

## 2. Where the user enters it

Sidebar **Deductions -> Standard or itemized deductions** (`standard-deductions-taxpayer`; spouse tab `standard-deductions-spouse`),
component `us-tax-ui/src/app/forms/form-standard-deductions.component.ts`, line 12 part in
`us-tax-ui/src/app/forms/standard-deductions/sd-standard.component.ts:30-66`:

| Question | Field | Line |
|---|---|---|
| Standard or itemized (Automatic / Standard / Itemized) | `deductionElection` | 12e choice |
| Were you blind at the end of the year? | `youAreBlind` | 12d |
| Can someone else claim you as a dependent? (then "Is someone claiming you ...") | `someoneCanClaimYou` (`someoneIsClaimingYou`) | 12a |
| Were you a dual-status alien? (not shown on a joint return) | `youWereDualStatusAlien` | 12c |
| Spouse tab: Was your spouse blind? / Can someone else claim your spouse? | `spouseIsBlind`, `someoneCanClaimSpouse` | 12d, 12a |
| Spouse tab, separate return: Does your spouse itemize ...? / no gross income, no return, not a dependent? | `spouseItemizesSeparateReturn`, `spouseMeetsAgeBlindnessMfsRequirements` | 12b, 12d |
| Age 65 | from Identification date of birth (no question since V455); date of death for A64 | 12d |

Schedule A inputs are on the same form (sections medical, taxes, interest, charity, casualty, other; `standard-deductions/sd-*.ts`);
noncash gift details on **Noncash charity (Form 8283)** (`form-8283`). Help texts: `us-tax-ui/src/app/data/standard-deductions-help.ts`.

## 3. Where it is stored

Personal form `standard-deductions-taxpayer` / `-spouse` -> entity `PfStandardDeductions` (`pf_standard_deductions`,
`us-tax-be/src/main/java/com/ustax/entity/PfStandardDeductions.java:14`). Form 8283 list -> `pf_form_8283` / `pf_form_8283_donation`.

## 4. How it is computed

Call: `computeLine12(...)` from `prepareReturn` (`TRCS:6236`), after AGI (`buildForm1040`, `TRCS:5973`). Inputs first read by
`buildStandardDeductionIndicators` (`TRCS:14142`, called `TRCS:5973-5975`).

1. **Indicators** (`TRCS:14180-14233`). `someoneCanClaimSpouse` is nulled on a separate return (`:14182`). Age boxes: date of birth
   `isBornBeforeAge65Cutoff` (`TRCS:48107`: born on or before January 1, `TAX_YEAR - 64` = 1962), overridden by `age65AtDeath`
   (`TRCS:11712`) when the person died in the tax year (spouse: not on a separate return, `:14210`). Spouse age only when not separate
   or when the separate-return test is answered Yes (`:14199`). `spouseIsBlind` and `someoneCanClaimSpouse` (non-separate) are kept as
   typed whatever the filing status.
2. **Line 12a** (`TRCS:14528-14529`) = can claim you, or (joint only) can claim your spouse.
3. **Line 12b** (`TRCS:14552-14553`) = separate return and spouse itemizes. With an explicit Standard election ->
   `MFS_ITEMIZE_MUST_MATCH` (blocking, overrideable, `:14639-14646`).
4. **Line 12c** (`TRCS:14584-14585`) = dual-status alien and not a joint return (a joint return implies the worldwide-income election).
5. **Line 12d** (`TRCS:14612-14621`): spouse boxes passed only when not separate or the separate-return test is met;
   `countAgeBlindnessBoxes` (`TRCS:47158-47181`) counts spouse boxes only on joint and separate returns (not single, head of household,
   surviving spouse).
6. **Standard deduction** `computeStandardDeduction` (`TRCS:15115-15148`): no status -> null; 12b or 12c -> 0; 12a -> worksheet
   (earned income from `computeDependentWorksheetEarnedIncome`, `TRCS:15351-15371` = line 1z + Schedule 1 lines 3, 6, 8r, 8t, 8u -
   line 15, not below 0; line 2 = earned + $450 when over $900, else $1,350; `min(line 2, base)` + boxes x per-box amount); boxes ->
   `lookupAgeBlindnessStandardDeduction` (`TRCS:47243`, base + boxes x amount; surviving spouse capped at 2 boxes); else
   `baseStandardDeductionForStatus` (`TRCS:47214`). Per-box amount `additionalStandardDeductionForBoxes` (`TRCS:47233`): $2,050 single
   / head of household, else $1,650.
7. **Schedule A** `buildScheduleA` (`TRCS:14679`, delegating to `MS/ScheduleAComputations.java:129`) - see
   `knowledge_2026/forms/schedule-a.md`.
8. **Disaster loss with the standard deduction** (`TRCS:14717-14778`): not with 12b / 12c (`:14720`); on Automatic only when standard +
   loss beats itemizing (`:14725-14731`); then standard deduction += net qualified disaster loss, the other Schedule A lines are blanked
   and lines 17b / 17c / 17z set (`ScheduleALine17.increasedStandardDeduction`, `MS/ScheduleALine17.java:96-113`).
9. **Line 12f candidate** `line12fNonItemizerCharitable` (`TRCS:15831`, row 33).
10. **Choice** `chooseLine12e` / `chooseDeductionType` (`TRCS:15852-15890`): Itemized -> Schedule A total; Standard -> standard;
    Automatic -> the larger of (standard + 12f) and itemized. Line 12f only when Standard (`TRCS:14785`).
11. **Territory allocation** (Pub. 570) after the choice (`TRCS:14807-14845`).
12. **Schedule A line 19** box (`TRCS:14848-14852`): Itemized election and itemized < standard.
13. Output (`TRCS:14985-15001`); Schedule A kept when itemizing, with the disaster-loss path, or to carry a Form 4952 / charitable
    carryforward (`TRCS:15006-15028`).
14. **Later: Schedule A line 18 limit** `ItemizedDeductionLimit.apply` (`TRCS:7470`; `MS/ItemizedDeductionLimit.java:51-70`) - on an
    Itemized return, line 12e = Schedule A total - 2/37 x min(total, (line 11b - 13a - 13b) - the 37% bracket start); lines 14 / 15
    refigured. The choice of step 10 is **not** made again (D26-12abcde-2).

## 5. Flags and advisories

| Code | Blocks | When |
|---|---|---|
| `MFS_ITEMIZE_MUST_MATCH` | yes (overrideable) | Separate return, spouse itemizes, Standard elected |
| `SCHEDULE_A_FOREIGN_TAX_DEDUCTION_SUPPRESSED_FOR_FTC` | no | Foreign taxes typed while claiming Form 1116 (`TRCS:14692-14700`) |
| `TERRITORY_EXCLUSION_DEDUCTION_ALLOCATION_APPLIED` | no | Pub. 570 allocation (`TRCS:14832-14841`) |
| Schedule A flags | - | `knowledge_2026/forms/schedule-a.md` §5 |

## 6. What it produces

| Item | Value |
|---|---|
| Output model | `Deductions` (`us-tax-be/src/main/java/com/ustax/model/output/Deductions.java`): `line12aChecked`, `line12bChecked`, `line12cChecked`, `line12dBoxesCheckedCount`, `deductionElection`, `standardDeductionComputed`, `itemizedDeductionsFromScheduleA`, `deductionType`, `deductionAmount` (12e), `charitableDeductionNonItemizers` (12f); `StandardDeductionIndicators` (the raw answers) |
| JSON | `form1040.deductions.*`, `form1040.standardDeductionIndicators.*` |
| Database | `out_form_1040.deductions_line12a_checked` ... `deductions_line12d_boxes_checked_count`, `deductions_amount_12e` (`us-tax-be/src/main/java/com/ustax/entity/OutForm1040.java:315-340`; mapper `MS/output/Form1040OutputMapper.java:282-290`, read `:623-631`); indicators `line12d_boxes_checked_count` etc. (`:157`, `:529`) |
| Preview | Form 1040 page 2 (`us-tax-ui/src/app/forms/form-tax-return-1040.component.ts:911-918`): 12a boxes from `standardDeductionIndicators.someoneCanClaimYou / someoneCanClaimSpouse`, 12b / 12c from `deductions.line12bChecked / line12cChecked`, 12d boxes from `standardDeductionIndicators.youBornBeforeThreshold / youAreBlind / spouseBornBeforeThreshold / spouseIsBlind` (D26-12abcde-1); 12e from `deductions.deductionAmount`. Form 1040-SR preview is display-only. |

## 7. Tests

Java (`us-tax-be/src/test/java/com/ustax/microservices/`): `TaxReturnComputeServiceTest` - `mfsExcludesSpouseDependentFlagFromLine12a`
(:11596), `computesLine12UsingStandardDeductionChartForSingleFiler` (:21594), `computesLine12UsingItemizedDeductionsAndScheduleA`
(:21629), `computesLine12UsingDependentWorksheetAndDisasterLossIncrease` (:22307), `computesLine12bForcesStandardDeductionToZeroFor
MfsSpouseItemizes` (:22347), `line12eDeductionNullWhenNoFilingStatus` (:22378), `computesLine12cForcesStandardDeductionToZeroFor
DualStatusAlien` (:22411), `computesLine12dFourBoxesForMfj` (:23889), `computesLine12dForQssCapsTwoBoxes` (:23924),
`computesLine12dHohFilersIgnoreSpouseAgeBlindnessBoxes` (:24028 - count 0, but does not check the printed boxes), the MFS spouse-box
tests (:44059, :44093), `computesLine12DependentWorksheetAutoImportsWagesWhenEarnedIncomeNotEntered` (:44220), the stale-spouse-data
tests (:44572, :44602, :44629); `StandardDeductionsScreenReviewTest` (age from date of birth, dual-status on a joint return, 12b with a
disaster loss); `Line12fCharitableNonItemizerTest`; `Ty2026DeductionRulesTest.itemizedDeductionLimitTwoThirtySevenths`.
E2E (`us-tax-be/e2e/tests/`): `line12e-standard-deductions.spec.ts` (44 tests), `line12-eligibility-ui.spec.ts`,
`mfs-standard-deduction-coordination.spec.ts`, `mfs-itemize-must-match.spec.ts`, `schedule-a-itemized.spec.ts`,
`standard-deductions-screen.spec.ts`, `open-questions-b24-home-office-itemize-or-standard.spec.ts`.

Not tested: printed spouse boxes on head of household / single (D26-12abcde-1); the Automatic choice after the line 18 limit
(D26-12abcde-2).

## 8. Compared with the IRS rules

| # | IRS rule (source) | What the app does | Result |
|---|---|---|---|
| 1 | Base $16,100 / $32,200 / $24,150 (`f1040.pdf` p. 2) | `ReferenceData.java:298-302` | Match |
| 2 | Born before January 2, 1962; 65 the day before the birthday (`i1040gi.pdf` p. 36) | `TRCS:48107-48114` (on or before January 1, 1962) | Match |
| 3 | Spouse died in 2026 before 65 -> no box; filer died -> Pub. 501 | `age65AtDeath` `TRCS:11712-11717` | Match |
| 4 | 12a: you, or the spouse on a joint return (`i1040gi.pdf` p. 36) | `TRCS:14528-14529` | Match |
| 5 | 12b: separate return, spouse itemizes -> SD 0 even with 12d (p. 36-37) | `TRCS:14552`, `:15131` | Match |
| 6 | 12c: dual-status -> SD 0; not on a joint return with the election (p. 36-37) | `TRCS:14584-14585`, `:15131` | Match |
| 7 | 12d spouse boxes: joint; separate only with the no-income test; never head of household (p. 36); surviving spouse chart 1-2 boxes (p. 38) | count: `TRCS:14612-14621`, `:47172-47178` | Match (count) |
| 8 | The printed line 12a / 12d boxes are the boxes checked under rule 7 | Preview prints the raw `standardDeductionIndicators` spouse answers on any status (`form-tax-return-1040.component.ts:912, 917-918`); `spouseIsBlind` / `someoneCanClaimSpouse` are not filtered by status (`TRCS:14182, 14197`) | **Fixed D26-12abcde-1** (be 1a1be6fc: `Line12SpouseBoxes.forStatus` clears the spouse boxes that don't apply) |
| 9 | Dependent worksheet: earned income (1z + Sch 1 3, 6, 8r, 8t, 8u - 15); $900 / $450 / $1,350; line 3 base; 4b $1,650 / $2,050 (p. 38) | `TRCS:15134-15143`, `:15351-15371` | Match |
| 10 | Chart amounts (p. 38) | base + boxes x amount `TRCS:47243-47260` | Match (all 14 cells) |
| 11 | Exception 5: SD + net qualified disaster loss on Schedule A 17b / 17c / 17z -> 12e (p. 7, p. 37) | `TRCS:14717-14778`, `ScheduleALine17.java:96-113` | Match |
| 12 | Section 962 / 250: not on 12e (p. 37) | not deducted; flag with the line 16 tax | Match |
| 13 | "In most cases ... less if you take the larger of your standard deduction or itemized deductions" (p. 37); the itemized deductions are Schedule A line 18, after the Itemized Deductions Worksheet (`f1040sa.pdf` p. 2) | Automatic compares standard + 12f with the Schedule A total **before** the line 18 reduction (`TRCS:15866-15890`); the reduction is applied later and never re-compared (`MS/ItemizedDeductionLimit.java:51-70`, `TRCS:7470`). Fictional: joint, AGI $1,000,000, SALT $10,000 + mortgage interest $23,000 = $33,000 > $32,200 -> itemized; reduction $1,784 -> line 12e $31,216, $984 less than the standard deduction | **Fixed D26-12abcde-2** (be fce60f2c: `ItemizedDeductionLimit.standardWinsAfterLimit` after the first QBI pass; standard wins -> line 12e / 12f switch and QBI is figured again) |
| 14 | Line 19: itemizing although less than the SD | `ItemizedDeductionLimit.line19` compares the limited total (be fce60f2c) | Match (fixed with D26-12abcde-2) |
| 15 | Help texts state the 2026 rules (`f1040sa.pdf` 5e; `i1040gi.pdf` p. 6-7) | `standard-deductions-help.ts:119-120` "$40,000 ($20,000 ...) ... over $500,000 ($250,000)"; `:203-205` no 0.5% floor; `:263-264` no 90% rule; `:2-3`, `:10-11` cite the 2025 Form 1040 instructions | **Fixed D26-12abcde-3** (ui e32a04e: 2026 SALT amounts, 0.5% floor, 90% gambling, 2026 i1040gi cited) |

## 9. Limits and out of scope

- Blindness is typed (no eye-doctor statement is collected; it is kept by the filer).
- "Someone can claim you" is the filer's answer; the app does not test the other person's return.
- Form 1040-SR's Standard Deduction Chart is not produced (Form 1040 is filed).
- Pub. 501 (death of the filer) is not in the sources; the code follows the 2025 Pub. 17 rule (65 at death).

## 10. History

| Date | Entry |
|---|---|
| 2026-12-07 | Fixes: D26-12abcde-1 (be 1a1be6fc), -2 (be fce60f2c), -3 (ui e32a04e); unit tests `Line11bTo15Rebuild2026Test` |
| 2026-12-07 | This rebuild (analysis only): D26-12abcde-1 ... -3 recorded |
| 2026-12-03 | TY2026 logic round: 2026 amounts and age date; line 12f (V622) and the 12e choice with 12f; Schedule A 8d, 17a-17k / 17z, 18 (V641), 0.5% floor, 90% gambling |
| 2026-11-10 | Screen review (V455): age from the date of birth; dependent earned income always figured; dual-status hidden on joint returns; 12b / 12c drop the disaster-loss increase |
| 2026-06-08 | 12e gaps: dependent earned income formula; SALT MAGI; Form 1116 vs line 6; disaster-loss printed lines |
| 2026-05-13 | 12a-12e audit: separate-return guard, 12b / 12c preview boxes, 12d year keys |
