# Schedule SE (Form 1040) - how the app does it

Tax year 2026. IRS rules: `C:/us-tax/lines_2026/forms/schedule-se.md`. Flowchart: `C:/us-tax/flowcharts_2026/forms/schedule-se.md`.
Paths are relative to `C:/us-tax`. `TRCS` = `us-tax-be/src/main/java/com/ustax/microservices/TaxReturnComputeService.java`;
`MS` = `us-tax-be/src/main/java/com/ustax/microservices/`. Line numbers as of 2026-12-06.

---

## 1. Status

Schedule SE is **computed and produced, one per person**. `computeScheduleSE` takes each person's Schedule C (`netForSe`, statutory
businesses and the Form 4361 ministerial slice excluded) and Schedule F nets, adds partnership K-1 box 14 code A (farm partnerships to
line 1a), clergy housing and ministerial wages, foreign-government wages, a dealer's section 1256 net and excluded territory business
income; subtracts CRP (line 1b, with the social security answer or detection), notary fees; applies the farm / nonfarm optional methods
with the 2026 amounts and gates; the $400 floor, the church employee track ($108.28), the $184,500 base against line 8a (W-2 boxes 3 +
7, RRTA tier 1, Form 4852), 8b (Form 4137) and 8c (Form 8919); rounds each printed line; and fills the form fields (Part I and II,
line A). Line 12 goes to Schedule 2 line 4, line 13 to Schedule 1 line 15.

All nine 2025 deviations (D-sch-se-1 ... D-sch-se-9) are fixed in the code. The 2026 amounts are in `ReferenceData.java:41-66`
($184,500; $7,560 / $8,186 / $11,340 / 72.189%; $108.28; 0.9235).

**2026 findings (1):** D26-sch-se-1 text only - the Self-employment tax options help names the 2025 instructions and "a 2025
agreement", and a javadoc still gives the $176,100 base (no computation effect). D26-sch-c-1 (the Form 8990 disallowance never reached
line 2; fixed 8c649192) is recorded with Schedule C.

## 2. Where the user enters it

| Sidebar | Form (id) | Fields (saved keys) | Feeds |
|---|---|---|---|
| Incomes | Self-employment tax options (`se-tax-options-taxpayer` / `-spouse`) | `form4029Exemption`, `form4361Exemption`, totalization (`Wave2FieldsW4.totalizationExempt`), `isClergy`, housing / parsonage (`ClergySeLine2`), `ministerialW2Wages`, minister's expenses, `churchEmployeeIncome`, `notaryFeeIncome`, `receivingSsBenefitsWhenCrpPaid`, `farmOptionalMethod`, `nonfarmOptionalMethod` + the 2-of-3 and 5-times answers, foreign-government wages | lines A, 1b, 2, 3, 5a, Part II |
| Incomes | Business income / Farm income | Schedule C / F | lines 1a, 2 |
| Statements | Schedule K-1 (1065) | box 14 A / B / C, box 20 AQ | 1a / 2, Part II, 1b |
| Statements | W-2, Form 4852 | boxes 3, 7, 14 RRTA; lines 7b / 7d | 8a |

Help: `us-tax-ui/src/app/data/se-tax-options-help.ts` (sources comment `:2-8`, totalization countries `:22`, `:94`).

## 3. Where it is stored

Intake `pf_se_tax_options` (`MS/personal/SeTaxOptionsMapper`); output `OutScheduleSE` / `out_schedule_se` per person (taxpayer /
spouse mappers `MS/output/ScheduleSETaxpayerOutputMapper.java`, `ScheduleSESpouseOutputMapper.java`); model
`us-tax-be/src/main/java/com/ustax/model/output/ScheduleSE.java` (`fields` map, `line12SelfEmploymentTax`, `seNetEarnings`,
`nonfarmOptionalMethodUsed`, `line13HalfSeTaxDeduction`). Prior-year answers seeded by `MS/prior1040/SeTaxOptionsPriorYearResource.java`.

## 4. How it is computed

Call `TRCS:5013-5024` (after Schedules C and F and the passive limit). Method `TRCS:27825-28196`.

1. **Exempt persons.** Form 4029 or a totalization exemption -> skipped (`TRCS:27872-27876`). Form 4361 zeroes only the ministerial
   base (`:27988`). Match.
2. **Line 2 / 1a.** `cNet` = Schedule C `netForSe` less the ministerial slice + K-1 box 14 A (nonfarm part) + territory business +
   dealer section 1256 + foreign-government wages; `fNet` = Schedule F net + farm-partnership box 14 A + territory farm
   (`:27877-27924`). Match.
3. **Line 1b.** CRP from Schedule F and K-1 box 20 AQ, when receiving SS benefits (answer wins over SSA-1099 / RRB-1099 detection,
   advisories `SE_CRP_SS_TIMING_UNCONFIRMED_*`, `SE_CRP_SS_NOT_FOUND_*`) (`:27930-27963`). Match.
4. **Notary; clergy.** Notary fees subtracted (`:27970-27972`); housing + ministerial wages less expenses form the ministerial base
   (`:27977-27989`). Match.
5. **Optional methods.** Applied only when the income tests pass (and, nonfarm, the 2-of-3 / 5-times answers); otherwise advisory and
   the regular method (`:27993-28011`); farm = min(2/3 gross, $7,560); nonfarm = min(2/3 gross less notary, $7,560 - farm), not below
   actual nonfarm earnings; lines 1a / 1b or 2 skipped; line 4a may be negative (`:28018-28064`). Match.
6. **Lines 4a-4c, 5, 6.** Whole dollars per printed line; church income >= $108.28 -> x 0.9235; the 4c church exception; the $400
   floor tested on printed 4c; the $434 CRP rule writes lines through 4c (`Wave2FieldsW4.crpLine434`) (`:28066-28127`). Match.
7. **Lines 7-12.** Line 8a `ScheduleSeLine8a.line8a` (boxes 3 + 7 + box 14 RRTA + Form 4852 7b / 7d, blank-SSN W-2 on a one-person
   return); 8b Form 4137 line 10; 8c Form 8919 line 10; line 9 = $184,500 - 8d, floor 0; lines 10 and 11 rounded separately; line 12
   = 10 + 11; line 13 = 50% rounded (`:28131-28160`). Match.
8. **Fields and result.** Each line put in the person's field map, Part II lines 15 / 17, line A (`SeExemptionBoxes.lineA`)
   (`:28163-28185`); totals to Schedule 2 line 4 (`TRCS:39237-39242`) and Schedule 1 line 15; per-person half SE, net earnings, EIC and
   Form 7206 adjustments, church net earnings, nonfarm-method use (persisted for the 5-times count).
9. **Community property MFS.** SE stays with the person who carries on the business; only income tax is split afterwards
   (`CommunityProperty.split`, `TRCS:5037-5038`). Match.

## 5. Flags and advisories

| Code | Blocks? | When |
|---|---|---|
| `SE_CRP_SS_TIMING_UNCONFIRMED_*`, `SE_CRP_SS_NOT_FOUND_*` | No | CRP and social security answer / detection differ |
| Optional method ineligible / gates failed / gates unverified (`addOptionalMethodAdvisory`, `addNonfarmOptionalGateFailedFlag`, `addOptionalMethodAppliedAdvisory`) | No | Election not applied or self-certification missing |
| Ministerial wages without a W-2 (`addMinisterialWagesNoW2Advisory`) | No | Wages entered alone |
| Retired line 2 additions (`SeTaxOptionsNotes.retiredLine2Additions`), chapter 11 note (`ClergySeLine2.chapter11`) | No | Old saved amounts; debtor |

## 6. What it produces

`scheduleSETaxpayer` / `scheduleSESpouse` (`buildScheduleSEOutput`, `TRCS:9154-9155`, `:30454`); `out_schedule_se`; previews
`us-tax-ui/src/app/forms/form-tax-return-schedule-se-taxpayer.component.ts` / `-spouse.component.ts`; Schedule 2 line 4; Schedule 1
line 15; Form 8959; EIC, Form 7206, Schedule 1 line 16 limits.

## 7. Tests

E2E: `schedule-c-se-tax.spec.ts`, `schedule-se-line8bc.spec.ts`, `se-clergy-notary-optional.spec.ts`, `se-nonfarm-optional-autoderive.spec.ts`,
`se-nonfarm-optional-gates.spec.ts`, `se-optional-method-max.spec.ts`, `se-threshold-floors.spec.ts`, `se-taxpayer-spouse-symmetry.spec.ts`,
`se-statutory-employee-qbi.spec.ts`, `se-loss-eic-earned-income.spec.ts`, `eic-se-earnings-coordination.spec.ts`,
`se-tax-options-save-load.spec.ts`, `se-tax-options-screen.spec.ts`. Java: the Schedule SE cases in `TaxReturnComputeServiceTest`.

## 8. Compared with the IRS rules

| # | IRS rule (source) | What the app does | Result |
|---|---|---|---|
| 1 | One Schedule SE per person; combined tax on Schedule 2 line 4 (`i1040sse.pdf p. 2`) | Per person, summed | Match |
| 2 | Line 2 = Schedule C line 31 + K-1 14A; statutory / notary out (`f1040sse.pdf p. 1`; `p. 5`) | As figured | **Status 2026-12-07: D26-sch-c-1: Fixed (8c649192)** (was: Match (Form 8990 part: see D26-sch-c-1)) |
| 3 | Line 1a / 1b CRP with SS benefits; $434 test (`p. 3-4`) | Figured | Match |
| 4 | 92.35%, $400 floor, church $108.28 / 5b under $100 (`f1040sse.pdf p. 1`; `p. 1`) | Figured, printed-line rounding | Match |
| 5 | Line 7 $184,500; line 8a boxes 3 + 7 + RRTA tier 1; 8b / 8c (`f1040sse.pdf p. 1`) | `ReferenceData.java:41`, `ScheduleSeLine8a` | Match |
| 6 | Optional methods $7,560 / $11,340 / $8,186 / 72.189%; 2-of-3, 5 times; not below actual nonfarm (`f1040sse.pdf p. 2`; `p. 6`) | `ReferenceData.java:58-66`, gates | Match |
| 7 | Ministers, Form 4361 line A, Form 4029, totalization (`p. 1-2`) | Figured | Match |
| 8 | Community income: SE follows the spouse who runs the business (`p. 3`) | SE before the income-tax split | Match |
| 9 | 2026 texts | Help / javadoc cite 2025 instructions, "a 2025 agreement", $176,100 (`se-tax-options-help.ts:2`, `:22`, `:94`; `TRCS:27796`) | **Status 2026-12-07: D26-sch-se-1: Fixed ui f6204c4, be 7437e71c** (was: Deviation D26-sch-se-1 - fix pending (text only)) |

## 9. Limits and out of scope

- A partner's expense reduction of box 14 A and the limited-partner guaranteed-payment rule are the K-1 amounts as entered.
- Form 1040-SS filers are out of scope (single U.S. return).
- Whether a passive (line G "No") business loss limited by Form 8582 also limits SE earnings is not settled by the IRS texts read; the
  app keeps the SE earnings unchanged.

## 10. History

| Date | Entry |
|---|---|
| 2026-11-26 / 28 | V584 clergy line 2 and chapter 11; #126 territory SE income; 1C-28 clergy line 27b |
| 2026-10-26 / 28 | D-sch-se-1 ... D-sch-se-9 fixed (optional-method rules, line 8a, Medicaid waiver, line A, farm partnerships, totalization, $434) |
| 2026-10-19 | B64 K-1 box 20 AQ CRP; A51 CRP social security answer |
| 2026-07-20 | SE Stage 2 C2: Schedule SE computed |
