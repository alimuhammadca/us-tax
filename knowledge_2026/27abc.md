# Form 1040 lines 27a, 27b, 27c - how the app does it

Tax year 2026. IRS rules: `C:/us-tax/lines_2026/27abc.md`. Picture: `C:/us-tax/flowcharts_2026/27abc.md`. `TRCS` =
`us-tax-be/src/main/java/com/ustax/microservices/TaxReturnComputeService.java`, `MS` = `us-tax-be/src/main/java/com/ustax/microservices/`,
`UI1040` = `us-tax-ui/src/app/forms/form-tax-return-1040.component.ts`. Line numbers as of be `1a1be6fc` (2026-12-07).

## 1. Status

Supported: Steps 1-6 (the "credit figured by the IRS" choice is not offered), Worksheets A and B through the 2026 EIC Table parameters,
Schedule EIC, Form 8862 gates and bans, line 27b (clergy) and line 27c. The 2026 amounts are in the code. **Deviations: D26-27abc-1** (ban
years counted from a fixed 2025 - also CTC / ACTC / AOTC), **D26-27abc-2** (fixed 2026-12-07, be a689bf78 / V650 - was: line 27c checked on every return without an EIC),
**D26-27abc-3** (text: a 2026 constant named `_2025`, code comments citing the 2025 instructions).

## 2. Where the user enters it

- Personal tab - Earned income credit (`earned-income-credit-taxpayer` / `-spouse`; `MS/personal/EarnedIncomeCreditMapper.java`): typed
  qualifying-child rows for children not on Dependents, `couldBeQualifyingChildOfAnother`, `mainHomeInUsMoreThanHalfYear`,
  `qualifiesForMfsSeparatedSpouseEicException`, prior disallowance (`eicPreviouslyDenied`, `eicPriorDisallowanceReason`,
  `eicPriorDeterminationYear`, `eicAllowedSinceForm8862`), `hasForm2555`.
- Worked out from other screens by `EicInputs.prepare` (`MS/EicInputs.java:43-66`, called `TRCS:6465`): Dependents (children's DOB,
  relationship, student / disabled, months, SSN valid for work), Standard deduction ("someone can claim you", dual-status alien), Filing
  status (spouse nonresident alien), Child tax credit screen (bona fide Puerto Rico resident = no U.S. main home).
- Earned income from line 1z and the self-employment results; combat pay from line 1i; Medicaid waiver choice from Wages.

## 3. Where it is stored

`pf_earned_income_credit`; result `out_form_1040` (`earnedIncomeCredit`, `clergyFilingScheduleSe`); Schedule EIC fields in the attached
forms (`AttachedFormInputs`, form `SCHEDULE_EIC`).

## 4. How it is computed

`computeLine27aEIC` (`TRCS:45501`), called at `TRCS:44254`.

1. **Step 1** - dependent's own return -> none; `hasForm2555` -> none; nonresident alien off a joint return -> none; "qualifying child of
   another" off a joint return -> none (`TRCS:45527-45540`); ITIN (leading 9) for the filer or (joint) spouse -> none; `SsnForWork.eicBarred`
   ("Not valid for employment") -> none.
2. **Form 8862 / bans** (`TRCS:45577-45615`): reckless disregard bans 2 years, fraud 10 from the determination year - **the test uses
   `2025 <= detYear + banYears - 1` (D26-27abc-1)**; math / clerical error, allowed since Form 8862, or a child found not qualifying with no
   child now -> no Form 8862; otherwise Form 8862 Part II must pass (`FORM_8862_EIC_REQUIRED`, `Form8862Facts.blocked`).
3. **MFS** - only with `qualifiesForMfsSeparatedSpouseEicException` (and a qualifying child), then the single columns
   (`TRCS:45620-45640`).
4. **Step 5 earned income** - `Line1zConsumers.eicStep5Line1` (line 1z + statutory employee W-2 box 1, `MS/Line1zConsumers.java:85-99`),
   less unchosen Medicaid waiver payments, plus the elected combat pay (line 1i), plus net SE earnings (Schedule C / F / K-1 14A with the
   Schedule SE EIC adjustments - clergy housing, notary, optional methods) less the Schedule 1 line 15 deduction. Zero or less -> none.
5. **Step 2 investment income** - `computeInvestmentIncomeForEic` (`TRCS:45985`): lines 2a + 2b + 3b + 7a (gain only) + Form 8814 line 12 +
   the Pub. 596 Worksheet 1 royalty / passive tiers (`EicInvestmentIncomeTiers`); over `INVESTMENT_INCOME_CEILING_EIC_2025` = $12,200 ->
   none.
6. **Step 3 children** - `countEicQualifyingChildren` (valid SSN for the amount; relationship; not a joint filer; months > 6; under 19 /
   student under 24 / disabled; younger than the older spouse; tiebreaker B106; married child V480). Children without a valid SSN still
   count for "has a qualifying child" (skip Step 4, self-only EIC).
7. **Step 4** - main home in the United States (an explicit No bars every filer); HOH without a child -> none; childless: not claimable as
   a dependent (not asked on a joint return), age 25-64 (`meetsChildlessEicAgeTest`, `TRCS:37877` - either spouse on a joint return).
8. **Worksheets** - `eicTableLookup` (`TRCS:45868`) reproduces the 2026 EIC Table (midpoint of the $50 row, plateau rows, last row,
   half-up rounding) with the 2026 parameters; the AGI lookup applies only when AGI >= the phase-out start (`eicPhaseoutStart`);
   Medicaid-waiver choice B18 keeps the larger EIC. Zero -> null.
9. **27b** - `ClergyLine27b` (Schedule SE) -> `payments.clergyFilingScheduleSe` (`TRCS:44264`).
10. **27c** - not computed in the backend; the preview checks it whenever line 27a is blank (`UI1040:1033`).

## 5. Flags and advisories

`EIC_DISALLOWANCE_BAN_PERIOD`, `FORM_8862_NOT_ALLOWED_DURING_BAN`, `FORM_8862_EIC_REQUIRED`, `EARNED_INCOME_CREDIT_MFS_DISALLOWED`,
`MEDICAID_WAIVER_LEFT_OUT_OF_EIC_EARNED_INCOME`, `EIC_MARRIED_CHILD_*`, SSN-for-work advisories; all non-blocking except where noted in
`NonOverrideableFlags`.

## 6. What it produces

`form1040.payments.earnedIncomeCredit` (27a), `clergyFilingScheduleSe` (27b); preview `line27_earned_income_credit` (the PDF field name),
`line27b_clergy_schedule_se`, `line27c_no_schedule_eic_claim` (`UI1040:1011-1033`); Schedule EIC (`forms/schedule-eic.md`); Schedule 3-A
input (`MS/Schedule3AFederalPublicBenefit.java`); Schedule 8812 line 24.

## 7. Tests

e2e `line27a-earned-income-credit.spec.ts`, `eic-*.spec.ts` (investment income, tiers, SE coordination, married child, line 1h, disability
pension), `mfs-eic-blocked.spec.ts`, `dependent-own-eic-ineligible.spec.ts`, `open-questions-b106-eic-tiebreaker.spec.ts`,
`form1040-line27b-clergy.spec.ts`; unit `EicInputsTest`, `EicInvestmentIncomeTiersTest`, `EicMarriedChildTest`, `EicTiebreakerTest`,
`EicChildWithoutSsnSkipsStep4Test`, `Line27cEicElectionTest`, `ScheduleEicTest`; UI `form-tax-return-1040.line27c.spec.ts`.

## 8. Compared with the IRS rules

| IRS rule (source) | What the app does | Status |
|---|---|---|
| 2026 limits, maximums, phase-out starts (`i1040gi.pdf p. 44-52`, EIC Table p. 53-64; e.g. row 30,000-30,050 one child $3,447) | `eicTableLookup`, `eicPhaseoutStart` | Match |
| Investment income limit $12,200 (`p. 44`) | 12,200 | Match (D26-27abc-3 text - Fixed 2026-12-07, be 5b5262ba: constant renamed, comments cite the 2026 instructions) |
| Childless age: born after 12/31/1961 and before 1/2/2002 (`p. 45`) | `meetsChildlessEicAgeTest` with `computeYear()` | Match |
| Step 5 line 1 = line 1z; Medicaid waiver; combat pay; Worksheet B SE (`p. 46, 51`) | As described | Match |
| Clergy box 27b (`p. 47`) | `ClergyLine27b` | Match |
| Line 27c: "do not want to claim ... or ... instructed" - instructed only at Step 1 Q2, nonresident alien, Step 3 Q6, Step 4 Q3 / Q5, Worksheet A line 2 = 0, Worksheet B line 4b / Part 4 line 5 / line 7 (`p. 44-52`) | Checked whenever 27a is blank - also AGI or earned income over the limit, Form 2555, investment income, MFS without the exception, childless HOH / age / dependent, Form 8862 not filed | **Deviation D26-27abc-2 - Fixed 2026-12-07 (be a689bf78, ui fc6f521; V650)**: `EicLine27c` walks the flowchart in its order and sets `payments.eicLine27cChecked` only at the instructed stops; the preview prints it (old saved returns: no line 27a) (form display) |
| Ban: 2 / 10 years from the final determination; i8862 example: December 2025 determination bars 2025 and 2026 (`i8862.pdf p. 1-2`) | Counts `detYear .. detYear + n - 1` but compares with a fixed **2025** (`TRCS:45583`; shared `priorDisallowanceOutcome` `TRCS:11452` for CTC / ACTC / AOTC and `Form8862Facts.needed`) - a 2024 determination still bars 2026 | **Deviation D26-27abc-1 - Fixed 2026-12-07 with D26-19-4 (be e4bd94e4; ui 4692c97)**: the 2026 i8862 example (the 2025 claim, denied December 2026, bars 2026 and 2027) counts the ban from the tax year of the claim - the year the screens ask for - so it is Y + 1 ... Y + N, now tested against `ReferenceData.computeYear()`; the EIC calls the shared `priorDisallowanceOutcome` |
| Schedule EIC line 3 "born after 2007" (`f1040sei.pdf`) | "after 2006" | D26-sch-eic-1 - Fixed 2026-12-07 (be 481511f3), see `forms/schedule-eic.md` |
| Schedule 3-A for an EIC claim (`p. 44`) | Line 27a enters `Schedule3AFederalPublicBenefit` | see `32abc.md` |
| Credit figured by the IRS ("EIC" on the dotted line, `p. 47`) | Not offered (the app always figures it) | Not supported (by design) |
| Pub. 596 cases (Form 4797 filers - Worksheet 1 lines 5-7) | Form 4797 gain treated as in line 7a; the Worksheet 1 4797 refinement not applied | Not supported (Pub. 596 not in the sources; carried from 2025) |

## 9. Limits and out of scope

Pub. 596 is not in the sources; "credit figured by the IRS" not offered; Form 2555 bars the credit.

## 10. History

V459 (EIC screen review, 2026-11-10), V480 (married child), V490 (SSN not valid for employment), B18 (Medicaid waiver choice), B106
(tiebreaker), A37 (Form 8862 reasons), D26-1z-1 (2026-12-06, Step 5 line 1 = line 1z), 1C-28 (27b), 1C-29 (Schedule EIC).
