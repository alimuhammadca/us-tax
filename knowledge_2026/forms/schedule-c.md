# Schedule C (Form 1040) - how the app does it

Tax year 2026. IRS rules: `C:/us-tax/lines_2026/forms/schedule-c.md`. Flowchart: `C:/us-tax/flowcharts_2026/forms/schedule-c.md`.
Paths are relative to `C:/us-tax`. `TRCS` = `us-tax-be/src/main/java/com/ustax/microservices/TaxReturnComputeService.java`;
`MS` = `us-tax-be/src/main/java/com/ustax/microservices/`; `BIZ-UI` = `us-tax-ui/src/app/forms/form-business-income.component.ts`;
`BIZ-HELP` = `us-tax-ui/src/app/data/business-income-help.ts`. Line 13 is detailed in `knowledge_2026/forms/4562.md`, line 30 in
`knowledge_2026/forms/8829.md`, the SE tax in `knowledge_2026/forms/schedule-se.md`. Line numbers are as of 2026-12-06.

---

## 1. Status

Schedule C is **computed and produced**. For every business on the "Business income (Schedule C)" screen (taxpayer; spouse unless
married filing separately) `computeScheduleC` figures lines 1-7 with Part III, the expenses of Part II (meals at 50% / 80% / 100%
parts, the 2026 split mileage rate, the business share of vehicle loan interest on line 16b), line 13 from the depreciable assets
with one section 179 limit for all businesses and farms, line 30 (simplified or Form 8829, after the allowed section 179), the
section 165(d) wagering cap at 90% from 2026, the at-risk limit (Form 6198), the passive limit for a line G "No" business (Form 8582,
`PassiveBusinessLimit`) and the qualified joint venture split. `ScheduleCFormFields` fills one 2026 Schedule C per business
(`attachedForms.scheduleCList`, new lines 16b / 16c placed). The total goes to Schedule 1 line 3, each person's self-employment share
to Schedule SE, each business to the QBI deduction, and the total to Form 461.

All ten 2025 deviations (D-sch-c-1 ... D-sch-c-10) are fixed in the code (October-November 2026: passive limit, attached form, 1099-K
personal items, 1099-MISC boxes 5 / 6, statutory and hobby auto-fill, section 179 order, Simplified Method Worksheet, typed
depreciation advisory, QJV participation, line labels). The 2026 law changes are in: mileage 72.5 / 76 cents (`MS/StandardMileage.java`),
line 16b / 16c, section 179 $2,560,000 / $4,090,000, wagering 90%, de minimis and section 481(a) items (`MS/ScheduleCElections.java`).

**2026 findings (3):** D26-sch-c-1 the Form 8990 section 163(j) disallowance is added to Schedule 1 line 3 only - the attached
Schedule C lines 16a-16c / 31, Schedule SE and QBI keep the full interest (wrong tax amount, rare: only filers that are not small
business taxpayers); D26-sch-c-2 Form 8990 line 1 leaves out Schedule C line 16b vehicle loan interest (wrong tax amount, rare);
D26-sch-c-3 the screen and help still say $600 for Forms 1099 and call "Other interest" line 16b (text only).

## 2. Where the user enters it

| Sidebar | Form (id) | Question / field | Saved key | Feeds |
|---|---|---|---|---|
| Incomes | Business income (Schedule C) (`business-income-taxpayer` / `-spouse`) | "Did ... operate a sole-proprietor business ..." | `hasBusinessIncome` | list kept / empty |
| | per business (repeatable `taxpayerBusinesses` / `spouseBusinesses`) | Lines A-F, H | `principalBusinessOrProfession`, `principalBusinessCode`, `businessName`, `businessEin`, `businessAddressStreet`, `businessAddressCityStateZip`, `accountingMethod`, `startedOrAcquiredThisYear` | header; name = matching key for assets, offices, QBI |
| | | Line G material participation | `materiallyParticipated`, `priorYearUnallowedPassiveLoss` | passive limit (Form 8582) |
| | | Lines I / J ("... payments in 2026 that require filing Forms 1099 (for example $600 or more to a contractor)?", `BIZ-UI:118`) | `requiredToFile1099s`, `filed1099s` | **Status 2026-12-07: D26-sch-c-3: Fixed ui 54437d7, be 1563c2db (e2e)** (was: form only (D26-sch-c-3 text)) |
| | | Statutory employee; hobby (`operatedForProfit`); wagering; QJV and share; SSTB; ministerial; community share | `statutoryEmployeeW2Link`, `operatedForProfit`, `isWageringBusiness`, `qualifiedJointVenture`, `qjvTaxpayerSharePercent`, `isSpecifiedServiceTradeOrBusiness`, `ministerialIncome`, `communityPct` | routing |
| | | Lines 1, 2, 6; 1099-NEC explanation | `grossReceiptsOrSales`, `returnsAndAllowances`, `otherIncome`, `form1099NecExplanation` | Part I |
| | | Expenses lines 8-27a (help labels `BIZ-HELP:140-195`) | `advertising`, `carAndTruckExpenses`, ..., `interestMortgage` (16a), `interestOther` (labelled "16b", **D26-sch-c-3**), `meals`, `fullyDeductibleMeals`, `mealsSubjectToDotHoursOfService`, `wages`, `wagesNotOnW2`, `energyEfficientCommercialBldgsDeduction` | **Status 2026-12-07: D26-sch-c-3: Fixed ui 54437d7, be 1563c2db (e2e)** (was: Part II) |
| | | Part V rows; section 481(a); de minimis election | `otherExpenses[]`, `section481a*`, `deMinimisSafeHarbor`, `deMinimisApplicableFinancialStatement` | line 27b |
| | | Part III | `inventoryMethod`, `inventoryAtBeginningOfYear`, `purchasesLessPersonalUse`, `purchasesWithdrawnForPersonalUse`, `purchaseReturnsAndAllowances`, `costOfLabor`, `costOfLaborW2Wages`, `materialsAndSupplies`, `otherCosts`, `inventoryAtEndOfYear`, `inventoryMethodChanged` | line 4 |
| | | Line 30: method; simplified square feet and worksheet inputs | `homeOfficeMethod`, `homeOfficeTotalSqft`, `homeOfficeBusinessSqft`, ... | line 30 |
| | | Vehicles (Part IV / line 9 / 16b): miles, of which July-December, parking, tolls, loan interest, VIN, in-service date, leased / first-year rate answers; five or more vehicles | `vehicles[].businessMiles`, `businessMilesJulyToDecember`, `commutingMiles`, `otherMiles`, `parkingFees`, `tolls`, `carLoanInterest`, `vin`, `leased`, `usedStandardRateFirstYear`, `standardRateEntireLease`; `fiveOrMoreVehiclesAtOnce` | lines 9, 16b, Part IV |
| | | Line 32: at risk | `allInvestmentAtRisk`, `someInvestmentNotAtRisk`, `amountAtRisk`, `priorYearAtRiskCarryforward` | at-risk cap |
| Incomes | Depreciable assets (Form 4562) | per asset | see `forms/4562.md` | line 13 |
| Deductions | Home office (Form 8829) | per office | see `forms/8829.md` | line 30 |
| Incomes | Self-employment tax options | prior-year section 179 carryover, business at-risk carryforward, notary fees | `priorYearSection179Carryover`, `priorYearBusinessAtRiskCarryforward`, `notaryFeeIncome` | Part I limit, at risk, SE |

Statements read: Form 1099-NEC box 1 (`nonemployeeCompensationAmount`, by recipient TIN), Form 1099-MISC boxes 5 and 6
(`LowIrsFixesChunk2.withMiscBoxes5And6`), Form 1099-B box 13 bartering (`ScheduleCStatements.withBartering`), less the 1099-NECs of a
Form 8919 firm (`withoutForm8919Firms`), and Form 1099-K box 1a (`grossAmountTransactions1aAmount`) less the Schedule 1 entry-space
amount (`TRCS:4931-4960`, `:25451-25452`); the statutory-employee W-2 box 1 (`ScheduleCStatements.statutoryWages`); Form 1099-PATR into
line 6. Box details: `mappings_2026/1099-nec.md`, `1099-misc.md`, `1099-k.md`.

## 3. Where it is stored

| Data | Entity / table |
|---|---|
| Business form | `PfBusiness` / `pf_business` (`uid`, `owner_role`, `tax_year`, `has_business_income`) |
| One business | `PfBusinessActivity` / `pf_business_activity` (every field above) |
| Vehicles; Part V | `PfBusinessVehicle` / `pf_business_vehicle`; `PfBusinessOtherExpense` / `pf_business_other_expense` |
| Mapper | `MS/personal/BusinessIncomeMapper.java` (whole activity set replaced on save) |
| Output | No Schedule C table: the copies travel in `attachedForms.scheduleCList` (fields map); Schedule 1 line 3 in `out_schedule_1.add_inc_business_income_loss`; at-risk / section 179 / home office carryforwards on `out_schedule_1` |

## 4. How it is computed

Call site `TRCS:4925-4960` in `prepare` (spouse forms `null` on MFS); farms are computed first (`TRCS:4892-4903`) so section 179 spans
both; then `PassiveBusinessLimit.apply` (`TRCS:4998`), `computeScheduleSE` (`TRCS:5013`), the community-property split (`TRCS:5038`).
`computeScheduleC` `TRCS:25372-25994`: phase 1 per business `TRCS:25443-25601`; section 179 limit `TRCS:25621-25676`; home office
after the allowed section 179 `TRCS:25677-25703`; finalize `TRCS:25756-25934`; result `TRCS:25952-25993`. Helpers: `scheduleCCogs`
`TRCS:27244`, `scheduleCExpenses` `TRCS:27267`, `scheduleCVehicleLoanInterest` `TRCS:27295`, `scheduleCVehicleMileage` `TRCS:27338`,
`MS/ScheduleCElections.java`, `MS/StandardMileage.java`, `MS/ScheduleCFormFields.java`, `MS/AttachedFormsBuilder.java:33`.
Schedule 1 line 3: `MS/Schedule1Computations.java:385-394`.

Steps, mirroring `lines_2026/forms/schedule-c.md` section 6:

1. **Pre-pass.** `ScheduleCElections.apply` adds this year's part of a section 481(a) adjustment (positive to line 6, negative to Part V)
   and, with the de minimis election, moves 2026 items at or under $2,500 / $5,000 from the asset list to a Part V row (advisory
   `SCHEDULE_C_DE_MINIMIS_SAFE_HARBOR`). Match.
2. **Line 1.** Typed receipts; blank on a statutory business -> that person's statutory W-2 box 1; blank on a person's only
   (non-statutory) business -> the person's statement total (1099-NEC + 1099-MISC 5/6 + bartering + 1099-K, less the 1099-K entry-space
   amount) (`TRCS:25462-25469`). `ScheduleCElections.form1099NecStatement` asks for / prints the statement when the 1099-NEC total is
   more than line 1. Match.
3. **Lines 2-7, Part III.** `line 3 = 1 - 2`; `scheduleCCogs` = 35 + 36 + 37 + 38 + 39 - withdrawals / returns (not below 0) - 41;
   negative COGS -> advisory; line 7 = line 5 + line 6 + Form 4797 Part IV recapture of this business (`TRCS:25474-25491`). Match.
4. **Hobby.** `operatedForProfit == false` -> positive line 7 to Schedule 1 line 8j; no Schedule C (`TRCS:25493-25496`). Match.
5. **Line 13.** Matched assets: bonus + MACRS (section 179 held for the limit); else the typed figure; typed figure ignored next to
   matched assets with an advisory (`TRCS:25498-25512`). Match.
6. **Line 9.** `scheduleCVehicleMileage`: only when actual car expenses are blank; each vehicle's miles at 72.5 cents, the
   July-December miles at 76 cents, plus parking and tolls (`TRCS:27338-27349`, `MS/StandardMileage.java:28-34`); rate refused (blocking
   `SCHEDULE_C_STANDARD_MILEAGE_NOT_ALLOWED_*`) with five or more vehicles or a vehicle that did not use the rate in its first year /
   whole lease (`ScheduleCElections.mileageRateNotAllowed`). Match.
7. **Line 16b.** Per vehicle `carLoanInterest x business miles / all miles`, rounded (`TRCS:27295-27319`); the personal part goes to
   Schedule 1-A matched by VIN. Match. Line 16a / 16c are the typed `interestMortgage` / `interestOther`.
8. **Other expenses, line 24b.** `scheduleCExpenses`: the 21 expense keys + meals (fully deductible part in full, the rest x 50% or
   80% DOT, whole dollars, `ScheduleCElections.deductibleMeals`) + Part V rows (`TRCS:27267-27283`). The 2026 rule on employer eating
   facility / convenience meals is in the help (`BIZ-HELP:179-180`); such meals are simply not entered. Match.
9. **Line 29 / 30.** Tentative profit = line 7 - expenses - mileage - line 16b - line 13 (`TRCS:25541-25545`); the home office is
   figured after the business's share of the allowed section 179 (`HomeOfficeSection179Order`, `TRCS:25677-25703`); the line 35
   casualty part leaves line 30. Match (detail `forms/8829.md`).
10. **Section 179.** One limit for all businesses and farms with the 2026 amounts (MFS half), line 11 business income = net before
    section 179 + line 1a wages + active K-1 income; carryover in / out (`TRCS:25621-25676`). Match (detail `forms/4562.md`).
11. **Wagering business.** Deductions x 0.90 from 2026, capped at the winnings, not carried (`TRCS:25348-25351`, `:25780-25801`). Match.
12. **Line 31 / 32.** Prior-year at-risk loss released, then the loss capped at the amount at risk when 32b is checked (`TRCS:25804-25840`);
    line G "No" businesses registered with `PassiveBusinessLimit` (loss allowed only against passive income, the rest carried; "PAL"
    prior loss from `priorYearUnallowedPassiveLoss`). Match.
13. **Destinations.** `netProfitTotal` -> Schedule 1 line 3; per person non-statutory net -> Schedule SE (`netForSe`); a QJV on a joint
    return with participation is split by the taxpayer share (`TRCS:25866-25902`); each business a QBI component (`TRCS:25914-25932`).
    Match.
14. **Schedule 1 line 3** = `scheduleC.netProfitLine3` + the signed Form 8990 adjustment (`MS/Schedule1Computations.java:385-394`). The
    adjustment is figured after Schedule SE (`TRCS:5402-5459`) and never reaches the Schedule C copy, `netForSe` or the QBI components
    (**D26-sch-c-1**). Form 8990 line 1 is derived from the business rows' `interestMortgage`, `vehicleLoanInterest`, `interestOther`
    (`TRCS:9474-9492`) - a Schedule C business has no `vehicleLoanInterest` key (its line 16b comes from the vehicles), so line 16b is
    left out (**D26-sch-c-2**).
15. **Form copy.** `AttachedFormsBuilder.noteScheduleC` -> `ScheduleCFormFields.fields`: header, lines A-J, Part I, Part II (line 9
    actual or mileage, 16b vehicle loan, 16c other in the box named `part2_line16b_interest_other`, line 13 with the allowed section
    179, line 24b deductible), lines 28-32, Part III, the first vehicle in Part IV, nine Part V rows.

## 5. Flags and advisories

| Code | Blocks? | When |
|---|---|---|
| `SCHEDULE_C_GROSS_RECEIPTS_1099_MISMATCH` | No | Statement total more than gross receipts (`MS/Schedule1Computations.java:240-246`) |
| `SCHEDULE_C_1099_NEC_STATEMENT_NEEDED_*` / `SCHEDULE_C_1099_NEC_STATEMENT_*` | No | 1099-NEC box 1a total more than line 1 (`MS/ScheduleCElections.java:110-131`) |
| `SCHEDULE_C_STANDARD_MILEAGE_NOT_ALLOWED_*` | Yes | Rate not allowed (`MS/ScheduleCElections.java:67-101`) |
| `SCHEDULE_C_NEGATIVE_COGS_*` | No | Part III result below 0 (`TRCS:25479-25485`) |
| `VEHICLE_STANDARD_MILEAGE_WITH_DEPRECIATION_*` | No | Mileage rate and a depreciated passenger auto (`TRCS:25522-25536`) |
| `VEHICLE_LOAN_INTEREST_NO_MILEAGE_*`, `VEHICLE_LOAN_INTEREST_WITH_ACTUAL_EXPENSES_*` | No | Line 16b checks (`TRCS:27303-27317`) |
| `QBI_WAGE_PARTS_EXCEED_LINES_*` | No | QBI wage details inconsistent (`TRCS:27330-27334`) |
| `SCHEDULE_C_DE_MINIMIS_SAFE_HARBOR` | No | Items expensed under the election |
| `SECTION_165D_WAGERING_LOSSES_LIMITED` | No | Wagering deductions cut (`TRCS:25790-25797`) |
| `PASSIVE_BUSINESS_LOSS_SUSPENDED` | No | Line G "No" loss not allowed (`MS/PassiveBusinessLimit.java`) |
| `SCHEDULE_C_SECTION_179_LIMITED`, `HOME_OFFICE_*`, `FORM_8829_*` | No | See 4562 / 8829 files |
| `STATUTORY_EMPLOYEE_W2_SCHEDULE_C` (`MS/StatutoryEmployeeScheduleC.java`), statement-without-business advisories (`ScheduleCStatements.flagWithoutBusiness`) | No | Statement routing |

## 6. What it produces

| Item | Value |
|---|---|
| Output | `attachedForms.scheduleCList[]` (one `AttachedForm` per business, header of its owner, semantic field map); `Schedule1AdditionalIncome.businessIncomeLoss` (line 3); hobby in line 8j |
| JSON | `attachedForms.scheduleCList`, `schedule1.additionalIncome.businessIncomeLoss` |
| Preview | `us-tax-ui/src/app/forms/form-tax-return-schedule-c.component.ts:118-122` (one page per business; 2026 tooltips `:92-96`, line 16c on the box named 16b_other) |
| Next | Schedule 1 line 3 -> line 10 -> Form 1040 line 8; Schedule SE; Form 8995 / 8995-A; Form 461; EIC and SE retirement / health limits |

## 7. Tests

Java: `ScheduleCElectionsTest` (1099-NEC statement, mileage refusal, de minimis, section 481(a)), `ScheduleCMealsRoundingTest`,
`CarLoanInterestBusinessShareTest`, `Form1099PatrRoutingTest`, plus the section 179 / home office tests listed in the 4562 / 8829 files.
E2E (`us-tax-be/e2e/tests/`): `schedule-c-compute.spec.ts`, `schedule-c-1099k-cogs.spec.ts`, `schedule-c-depreciation.spec.ts`,
`schedule-c-elections.spec.ts`, `schedule-c-qbi.spec.ts`, `schedule-c-qjv.spec.ts`, `schedule-c-se-tax.spec.ts`,
`se-statutory-employee-qbi.spec.ts`, `se-cogs.spec.ts`, `se-vehicle-expense.spec.ts`, `se-vehicle-parking-tolls.spec.ts`,
`se-home-office-280a-tiers.spec.ts`, `at-risk-schedule-c-f.spec.ts`, `professional-gambler-section165d.spec.ts`,
`business-income-save-load.spec.ts`, `business-income-screen.spec.ts`, `business-income-qjv-render.spec.ts`. No test covers Form 8990
with a Schedule C business (D26-sch-c-1 / -2).

## 8. Compared with the IRS rules

| # | IRS rule (source) | What the app does | Result |
|---|---|---|---|
| 1 | One Schedule C per business; line 31 to Schedule 1 line 3 (`i1040sc.pdf p. 3, p. 14`) | Per business, summed; one copy each | Match |
| 2 | Line 1 includes 1099-NEC / MISC / K business amounts; statement when 1099-NEC box 1a > line 1 (`p. 5`) | Auto-fill and statement | Match |
| 3 | Statutory employee: own Schedule C, no SE (`p. 5, p. 14`) | Statutory W-2 fill, out of `netForSe`, in QBI | Match |
| 4 | Line 9: 72.5 / 76 cents + parking / tolls; rate limits (`p. 1, p. 6`) | `StandardMileage`, `mileageRateNotAllowed` | Match |
| 5 | New line 16b business share of vehicle loan interest; 16c other (`f1040sc.pdf p. 1`; `p. 8`) | Computed 16b; typed 16c; form boxes placed | Match |
| 6 | Line 24b 50% / 80% / 100%; no employer eating-facility / convenience meals after 2025 (`p. 9-10`) | Rates and fully deductible part; help tells the user to leave the 0% meals out | Match |
| 7 | Line 27a 179D only for construction begun before July 1, 2026 (`p. 10`) | Typed amount (Form 7205 not checked here) | Match (user figure) |
| 8 | Form 8990 limit figured first; reduced interest on lines 16a-16c, so line 31 and Schedule SE line 2 reflect it (`p. 7-8`, `p. 14`) | Adjustment only on Schedule 1 line 3; Schedule C copy, Schedule SE and QBI keep the full interest (`MS/Schedule1Computations.java:392-394`; SE at `TRCS:5013` before Form 8990 at `TRCS:5402`) | **Status 2026-12-07: D26-sch-c-1: Deferred (outstanding 1F 97)** (was: Deviation D26-sch-c-1 - fix pending) |
| 9 | All business interest of the trade, including line 16b, is Form 8990 line 1 business interest (`p. 7-8`) | `deriveBusinessInterest8990` reads `vehicleLoanInterest`, which Schedule C rows don't have (`TRCS:9483-9491`) | **Status 2026-12-07: D26-sch-c-2: Fixed be e5286d57** (was: Deviation D26-sch-c-2 - fix pending) |
| 10 | Line I: 2026 threshold $2,000, Forms 1099-NEC for $2,000 or more (`p. 1, p. 5, p. 7`); 16a without Form 1098 -> 16c (`p. 8`) | Screen: "for example $600 or more" (`BIZ-UI:118`); help "$600" (`BIZ-HELP:103`, `:153`), "Without a Form 1098, use line 16b" and "Other interest" labelled 16b (`BIZ-HELP:163-164`) | **Status 2026-12-07: D26-sch-c-3: Fixed ui 54437d7, be 1563c2db (e2e)** (was: Deviation D26-sch-c-3 - fix pending (text only)) |
| 11 | Line 30 after section 179; simplified method (`p. 10-14`) | Pub. 946 order; worksheet | Match (see `forms/8829.md`) |
| 12 | Line 31 / 32 at-risk and passive limits; PAL (`p. 4-5, p. 14-15`) | Form 6198 cap; `PassiveBusinessLimit` | Match |
| 13 | Excess business loss on Form 461, not on line 31 (`p. 14`) | Schedule 1 aggregate | Match |
| 14 | Wagering losses 90%, limited to winnings (`p. 1`) | `wageringLossAllowanceRate` 0.90 from 2026 | Match |
| 15 | QJV: joint return, both materially participate (`p. 2-3`) | Split only on MFJ with participation; advisory otherwise | Match |
| 16 | Hobby -> Schedule 1 line 8j (`p. 1`) | Line 8j | Match |
| 17 | Section 179 $2,560,000 / $4,090,000 (`p. 1`) | `ReferenceData.java:111-113` | Match |
| 18 | Part V items: de minimis, startup, section 481(a) negative (`p. 4, p. 16`) | Elections; others typed | Match |
| 19 | Amortization beginning in 2026 on Form 4562-B (`p. 2, p. 16`) | Part VI of Form 4562 | **Status 2026-12-07: D26-4562-1: Owner decided 2026-12-05 (outstanding 58, waiting for Form 4562-B)** (was: see D26-4562-1 (owner decision resolved)) |
| 20 | Line 6 includes the credit for federal tax on fuels claimed on the 2025 Form 1040 (`p. 6`) | Typed in line 6; the help lists state fuel refunds only (`BIZ-HELP:145`) | **Status 2026-12-07: D26-sch-c-3: Fixed ui 54437d7, be 1563c2db (e2e)** (was: Part of D26-sch-c-3 (text)) |
| 21 | Form 1099-MISC box 3 that is trade or business income goes on Schedule C, not Schedule 1 line 8z (`f1099msc.pdf p. 5`) | Business income picks the forms (`Misc1099BusinessBox3`, V671) | Fixed (e7b07937) |
| 22 | Form 1099-G box 6 taxable grants are income (`f1099g.pdf p. 5`); a business grant is Schedule C line 6 | One business and no farm: that business's line 6 (`Form1099GBox6Business`); otherwise line 8z + advisory | Fixed (c81a1846) |

## 9. Limits and out of scope

- Forms 3115 (accounting-method change), 8873, 8886, uniform capitalization and installment-sale statements are not produced; the user
  types the resulting amounts.
- Part IV holds the first vehicle; others go to Form 4562 Part V.
- Credit reductions of lines 14, 23, 26 (Forms 8941, 8846, 5884, 8932, 8994) are applied by the credit forms where computed; typed
  amounts are taken as entered.
- Self-employment tax on a passive business is not changed by the passive limit (the IRS texts read do not settle this either way).

## 10. History

| Date | Entry |
|---|---|
| 2026-11-26 | V581 Schedule C elections (1099-NEC statement, mileage limits, fully deductible meals, de minimis, section 481(a), PAL) |
| 2026-10-26 / 27 | D-sch-c-1 ... D-sch-c-10 fixed (V387 attached form, V402 simplified worksheet, passive business limit) |
| 2026-10-18 ... 21 | A32 DOT meals, A34 car-loan interest, A36 QBI wages, A65 COGS, B67 meals rounding, B68 car-loan once, B80, B107, B118 |
| 2026-07-20 | SE Stage 2: Schedule C computed on Schedule 1 line 3 |
