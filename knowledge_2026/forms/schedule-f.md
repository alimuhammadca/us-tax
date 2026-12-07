# Schedule F (Form 1040) - how the app does it

Tax year 2026. IRS rules: `C:/us-tax/lines_2026/forms/schedule-f.md`. Flowchart: `C:/us-tax/flowcharts_2026/forms/schedule-f.md`.
The farm landlord's form: `forms/4835.md`; loss limits `forms/6198.md`, `forms/8582.md`; Schedule SE `forms/schedule-se.md`.
Paths are relative to `C:/us-tax`. `TRCS` = `us-tax-be/src/main/java/com/ustax/microservices/TaxReturnComputeService.java`;
`MS` = `us-tax-be/src/main/java/com/ustax/microservices/`; `FARM-UI` = `us-tax-ui/src/app/forms/form-farm-income.component.ts`.
Line numbers as of 2026-12-06 (read-only review; no code changed in this step).

---

## 1. Status

Schedule F is **computed and produced** - one preview copy per farm (two for a qualified joint venture). Per farm the app figures
Part I (cash) or Part III (accrual) gross income, fills blank boxes from Forms 1099-PATR / 1099-G / 1099-MISC / 1099-A, subtracts the
Part II expenses with the 25% conservation limit and its carryover, the prepaid-supplies 50% limit, line 14 from the depreciable
assets (section 179 shared with Schedule C), then the at-risk limit (line 36b), the passive-loss limit for a line E "No" farm and the
community-property split. The total is Schedule 1 line 6 (`MS/Schedule1Computations.java:410-412`, `:824`). Every farm goes to
Schedule SE whatever line E says, and to QBI.

All nine 2025 deviations (D-sch-f-1 ... D-sch-f-9) are fixed in the code (October-November 2026; verified below in section 8). The
2026 form changes are in: new line 21b vehicle loan interest (`vehicleLoanInterest`, `TRCS:26038`; preview box `f1_35`), line 21c
other interest, line 6d "deferred from 2025", 72.5 / 76 cent mileage. This review found **5 differences, all "Deviation - fix
pending"** (no code changed - parallel analysis step):

- **D26-sch-f-1** - the person-level 25% conservation limit is set from the farm rows **before** the statement fill, so 1099-G / **Status 2026-12-07: D26-sch-f-1: Fixed be a0e12634.**
  1099-MISC / 1099-A / 1099-PATR amounts and the "taxable = total" fallbacks are left out of gross income from farming (limit too low).
- **D26-sch-f-2** - that gross income also leaves out gains from sales of raised draft / breeding / dairy livestock (Pub. 225). **Status 2026-12-07: D26-sch-f-2: Fixed (e0ef8c3e).**
- **D26-sch-f-3** - the Schedule F preview prints line 34 before the at-risk and passive limits (and with no "PAL"); Schedule 1 line 6 **Status 2026-12-07: D26-sch-f-3: Fixed (1dbe50ca)** - line 34 after the at-risk cap and the passive limit (the "PAL" write-in has no box on the preview, so it is not printed).
  gets the limited amount.
- **D26-sch-f-4** - advisory texts name fixed years (2024 / 2025 / 2026) instead of the return year. **Status 2026-12-07: D26-sch-f-4: Fixed be 222dfe94.**
- **D26-sch-f-5** - line F question and help still say "$600 or more"; 2026 is $2,000. **Status 2026-12-07: D26-sch-f-5: Fixed ui 68b541a.**

## 2. Where the user enters it

| Sidebar | Form (id) | Question / field | Saved key | Line |
|---|---|---|---|---|
| Incomes | Farm income (Schedule F) (`farm-income-taxpayer` / `-spouse`) | Did ... operate a farm in 2026? | `hasFarmIncome` | gate |
| | per farm | Principal crop or activity; activity code (Part IV list); method; EIN | `principalProduct`, `activityCode`, `accountingMethod`, `ein` | A, B, C, D |
| | | Material participation | `materiallyParticipated` | E (No = passive) |
| | | Payments requiring Forms 1099 ("for example $600 or more", **D26-sch-f-5**, `FARM-UI:135`); filed them | `madePaymentsRequiring1099`, `filed1099s` | **Status 2026-12-07: D26-sch-f-5: Fixed ui 68b541a** (was: F, G) |
| | | QJV election, share %, spouse participated | `qualifiedJointVenture`, `qjvTaxpayerSharePercent`, `qjvSpouseMateriallyParticipated` | QJV |
| | Part I | lines 1a-8, deferral election and amount, deferred from 2025 | `livestockResaleSales` ... `otherIncome` (negative allowed for a hedging loss, `FARM-UI:104`), `cropInsuranceDeferElection`, `cropInsuranceDeferredAmount`, `cropInsurancePriorYearDeferred` | 1a-9 |
| | | Weather-related livestock classes; deferred from 2025 | `weather_livestock_classes_json`, `weatherLivestockPriorYearDeferred` | 2 |
| | Part III | lines 37-48 | `accrualSales` ... `accrualInventoryEnd` | 37-50 |
| | Part II | lines 10-31 incl. `vehicleLoanInterest` (21b), vehicles (mileage) | 25 keys, `TRCS:26035-26041`; `vehicles_json` | 10-31 |
| | | Conservation carried from 2025; prepaid supplies; prepaid from 2025 used | `priorYearConservationCarryover`, `prepaidFarmSupplies`, `priorYearPrepaidSuppliesUsed(Amount)` | 12, 32 |
| | | Other expenses (263A as negative, `FARM-UI:390`) | `otherExpenses[]` | 32a-32f |
| | | All / some investment at risk; amount at risk; prior at-risk loss | `allInvestmentAtRisk`, `someInvestmentNotAtRisk`, `amountAtRisk`, `priorYearAtRiskCarryforward` | 36 |
| | | Prior-year unallowed passive loss | `priorYearUnallowedPassiveLoss` | 34 (PAL) |
| | | CRP payments; Forms W-2 wages; community share; foreign source | `crpPayments`, `farmW2Wages`, `communityPct`, `foreignSourceIncome` | SE 1b, QBI, MFS |

Statements read: Form 1099-PATR (boxes 1, 2, 3, 5), Form 1099-G box 7 and box 9 (market gain), Form 1099-MISC box 9, Form 1099-A of
the Commodity Credit Corporation (`MS/ScheduleFIncomeFill.java:40-48`), each matched to the person by recipient TIN.

## 3. Where it is stored

| Data | Table | Notes |
|---|---|---|
| Farm form / farms / line 32 rows | `pf_farm`, `pf_farm_activity`, `pf_farm_other_expense` | mapper `MS/personal/FarmIncomeMapper.java`; entity `us-tax-be/src/main/java/com/ustax/entity/PfFarmActivity.java` |
| Output | Schedule 1 `out_schedule1.add_inc_farm_income_loss`; preview copies in `attachedForms.scheduleFList` (`MS/AttachedFormsBuilder.java:73`) | carryovers (conservation, prepaid, passive, at-risk) with the attached-form carryovers |

## 4. How it is computed

Order in `prepare`: `ConservationLimit.begin` (`TRCS:4697-4701`), then the fills and `computeFarmIntermediates` (`TRCS:4892-4903`),
QJV marking (`TRCS:4904`), the section 179 limit in `computeScheduleC`, `computeScheduleF` (`TRCS:4995`), `PassiveBusinessLimit.apply`
(`TRCS:4998`), Schedule SE, then `mergeFarmIntoSelfEmployment` (`TRCS:5153`).

1. **Which farms.** Taxpayer's form, and the spouse's unless MFS (`TRCS:4897`); `hasFarmIncome` must be true (`TRCS:26227`).
2. **Statement fill** (`MS/ScheduleFIncomeFill.java:30-104`, `TRCS:26122-26213`). One farm: blank 3a / 3b from Form 1099-PATR (advisory
   `FORM_1099PATR_LINE_3B_FILLED_*`), blank 4a / 4b from Form 1099-G box 7 (+ box 9 market gain, not taxable under the CCC election),
   6a / 6b from Form 1099-MISC box 9, 5b from a CCC Form 1099-A. Several farms: advisory. A blank taxable box next to a filled total
   takes the total (less a crop deferral) with `SCHEDULE_F_TAXABLE_AMOUNT_ASSUMED_*`; line 6b is capped at 6a less the deferred amount.
3. **Gross income.** Cash `scheduleFCashGrossIncome` (`TRCS:26421-26436`): 1c + 2 + (3b, else 3a) + 4b + 5a + 5c + 6b + **6d** + 7 + 8.
   Accrual `scheduleFAccrualGrossIncome` (`TRCS:26438-26452`): line 44 - (45 + 46 - 48), so a negative cost of goods adds to income
   (the form's footnote). Form 4797 Part IV recapture of the farm's assets is added as line 8 (`TRCS:26237-26240`).
4. **Expenses.** All expense keys except depreciation (`TRCS:26241-26246`) plus line 32 rows. **Conservation**
   (`MS/ConservationLimit.java:97-126`): typed + `priorYearConservationCarryover`, limited to 25% of the **person's** gross income from
   farming (all their Schedule F line 9 and Form 4835 line 7), shared by claim; the excess carries to next year (advisory
   `FARM_CONSERVATION_EXPENSES_CARRYFORWARD`, bridge `MS/ConservationCarryBridge.java`). The person's gross comes from `begin`, which
   reads the farm rows **before** step 2 (**D26-sch-f-1**) and has no Form 4797 livestock gains (**D26-sch-f-2**).
5. **Line 14** - matched depreciable assets (bonus + MACRS; section 179 deferred to the shared limit), else the typed amount
   (`TRCS:26253-26269`).
6. **Prepaid supplies** (`MS/Wave2FieldsW4.java:724-746`): cash method, prepaid over 50% of the other deductible expenses -> the excess
   is added back and carried (`SCHEDULE_F_PREPAID_SUPPLIES_LIMITED_*`).
7. **Line E.** `se = true` for every farm (D-sch-f-1 fixed, `TRCS:26272-26277`); `passive` = line E "No" (`TRCS:26291`), registered
   with `PassiveBusinessLimit`.
8. **Line 34 and at risk** (`computeScheduleF`, `TRCS:26307-26419`): net = before-179 - allocated 179; the preview copy is noted here
   (`TRCS:26353`) - **before** the prior at-risk deduction and the cap (**D26-sch-f-3**); prior-year at-risk loss subtracted; with box
   36b a loss is capped at `amountAtRisk`, the excess suspended (Form 6198).
9. **Passive** (`MS/PassiveBusinessLimit.java:77-109`): line E "No" losses plus each farm's prior unallowed loss are allowed up to
   passive income (rental pool + passive business / farm profits); the rest is added back to line 6 and carried per activity
   (advisory `PASSIVE_BUSINESS_LOSS_SUSPENDED`, "carries to 2026" - **D26-sch-f-4**).
10. **Schedule SE / QBI / EIC.** Per person net, gross and CRP of each farm (QJV: by share, `MS/Wave2FieldsW4.java`
    `farmQjvSplit`) -> `computeScheduleSE`; each non-zero farm is a QBI component; the merged result feeds EIC, Schedule 1 lines 16 / 17
    and IRA compensation (`TRCS:26457-26489`).
11. **Schedule 1 line 6** = `netFarmProfitLine6` after the passive step and the community split (`MS/CommunityProperty.java:471`), else
    the legacy `farmIncomeLossLine6OutOfScope` with no farm (`MS/Schedule1Computations.java:410-412`).
12. **Preview** (`MS/ScheduleFFormFields.java`): every Part I / III / II box, line 12 = typed + limit adjustment, line 14 = depreciation +
    allocated 179, line 33 = line 9 - line 34, line 34 in parentheses for a loss, 36a / 36b only for a loss; field names checked
    against `pdfs/2026/f1040sf_field_map_semantic.csv` (all 88 present; 21a `f1_34`, 21b `f1_35`, 21c `f1_36`).

## 5. Flags and advisories

| Code | Blocks? | When | Where |
|---|---|---|---|
| `SCHEDULE_F_FILLED_FROM_STATEMENTS_*`, `SCHEDULE_F_STATEMENT_DIFFERS_*`, `SCHEDULE_F_STATEMENTS_SEVERAL_FARMS_*` | No | Statement fill | `MS/ScheduleFIncomeFill.java:73-88`, `:162-175` |
| `SCHEDULE_F_TAXABLE_AMOUNT_ASSUMED_*` | No | Blank taxable box | `MS/ScheduleFIncomeFill.java:89-92` |
| `SCHEDULE_F_CROP_DEFERRAL_IN_LINE_6B_*`, `SCHEDULE_F_CROP_DEFERRED_TO_2026_*` | No | Deferral election (texts say 2025 / 2026 - **D26-sch-f-4**) | **Status 2026-12-07: D26-sch-f-4: Fixed be 222dfe94** (was: `MS/ScheduleFIncomeFill.java:138-148`) |
| `FORM_1099PATR_*` | No | PATR routing / mismatch / line 3b filled | `TRCS:26122-26213` |
| `FARM_CONSERVATION_EXPENSES_CARRYFORWARD` ("carries to 2026" - **D26-sch-f-4**), `FARM_CONSERVATION_CARRYOVER_FROM_PRIOR_YEAR` | No | Over the 25% limit / carryover filled | **Status 2026-12-07: D26-sch-f-4: Fixed be 222dfe94** (was: `MS/ConservationLimit.java:114-121`) |
| `SCHEDULE_F_PREPAID_SUPPLIES_*` | No | 50% limit / prior-year excess | `MS/Wave2FieldsW4.java:736-744`, `MS/PrepaidSuppliesUsed.java` |
| `SCHEDULE_F_WEATHER_LIVESTOCK_DEFERRED_*` ("reported in 2026", "deferred from 2025" - **D26-sch-f-4**) | No | Weather livestock postponed | **Status 2026-12-07: D26-sch-f-4: Fixed be 222dfe94** (was: `MS/FarmWeatherLivestock.java:80-88`) |
| `PASSIVE_BUSINESS_LOSS_SUSPENDED` ("carries to 2026" - **D26-sch-f-4**) | No | Passive farm loss over passive income | **Status 2026-12-07: D26-sch-f-4: Fixed be 222dfe94** (was: `MS/PassiveBusinessLimit.java:101-106`) |
| `SCHEDULE_F_QJV_*` | No | QJV answers | `MS/Wave2FieldsW4.java` |
| `SCHEDULE_F_CAR_TRUCK_FIGURED`, `SCHEDULE_F_STANDARD_MILEAGE_NOT_ALLOWED` | No | Vehicles / five or more at once | `MS/FarmVehicles.java` |
| `FARM_QBI_W2_WAGES_FROM_LABOR_HIRED` | No | QBI wages fell back to line 22 | QBI |

## 6. What it produces

| Item | Value |
|---|---|
| Schedule 1 line 6 | `schedule1.additionalIncome.farmIncomeLoss`; `out_schedule1.add_inc_farm_income_loss` (`MS/output/Schedule1OutputMapper.java:95`) |
| Schedule F copies | `attachedForms.scheduleFList` -> `us-tax-ui/src/app/forms/form-tax-return-schedule-f.component.ts` (2026 `f1040sf_elements.json`) |
| Schedule SE base, QBI, Form 6198, Form 8582, Form 461, Form 2210-F | as in section 4 |

## 7. Tests

| Test | Proves |
|---|---|
| `MediumHighIrsFixesTest` (D-sch-f-1), `OwnerApprovedFieldsV388Test` (conservation limit / carryover), `OwnerApprovedFieldsW4Test` (prepaid supplies, QJV), `LowIrsFixesChunk3Test` / `LowIrsFixesChunk4Test` / `LowMediumA1Test` / `LowMediumG3Test` (fills, 6d, preview), `PassiveActivityG1Test` (line E "No") | the 2025 fixes |
| `Form1099PatrRoutingTest`, `ScheduleFBlankTinTest`, `FarmQbiW2WagesTest`, `FarmQjvOwnRowTest`, `QbiFarmAggregationTest`, `FarmWeatherLivestockTest`, `CropDeferralCarryforwardTest`, `VehicleLoanInterestScheduleFETest`, `Form8995APatronFarmTest`, `Form2210FGrossIncomeGateTest` | statements, QBI, QJV, deferrals, line 21b, 2210-F |
| e2e `schedule-f-compute`, `schedule-f-depreciation`, `farm-at-risk-carryforward`, `farm-income-save-load`, `farm-income-screen`, `schedule-f-ein-weather-livestock`, `crop-deferral-carryforward-bridge`, `owner-approved-fields-w4`, `low-medium-a1`, `low-medium-g3`, `qbi-farm-aggregation`, `se-farm-qbi-ubia` | end to end |

Not pinned: a statement-filled farm under the conservation limit (D26-sch-f-1); a Form 4797 livestock gain in the limit (D26-sch-f-2);
the printed line 34 of an at-risk-limited or passive farm (D26-sch-f-3).

## 8. Compared with the IRS rules

| # | IRS rule (source) | What the app does | Result |
|---|---|---|---|
| 1 | Line 9 cash = 1c + 2 + 3b + 4b + 5a + 5c + 6b + 6d + 7 + 8 (`f1040sf.pdf p. 1`) | `TRCS:26421-26436` | Match (D-sch-f-4 fixed) |
| 2 | Accrual line 50 and the footnote (`f1040sf.pdf p. 2`) | `TRCS:26438-26452` | Match |
| 3 | Taxable columns; 3b leaves out personal / capital patronage (`i1040sf.pdf p. 5`) | Fallback with advisory; PATR fill advisory | Match (D-sch-f-5 fixed) |
| 4 | Information-return table (`i1040sf.pdf p. 5`) | 1099-PATR / G / MISC / A fill one farm | Match (D-sch-f-6 fixed) |
| 5 | Line 12: 25% of gross income from farming, carryover (`i1040sf.pdf p. 7`) | Limit and carryover per person | Match (D-sch-f-3 fixed) - but see rows 6-7 |
| 6 | The 25% base is the year's gross income from farming (`i1040sf.pdf p. 7`) | Base read before the statement fill / taxable fallback (`TRCS:4697-4701` before `:4892`) | **Status 2026-12-07: D26-sch-f-1: Fixed be a0e12634** (was: Deviation - fix pending D26-sch-f-1) |
| 7 | Base includes gains from sales of draft, breeding or dairy livestock (Pub. 225 (2025) p. 32) | Schedule F + Form 4835 gross only | **Status 2026-12-07: D26-sch-f-2: Fixed (e0ef8c3e)** - `ConservationLimit.livestockGains` adds each person's livestock sale gains (sporting animals can't be told apart and count too) (was: Deviation - fix pending D26-sch-f-2) |
| 8 | Prepaid supplies 50% (`i1040sf.pdf p. 7`) | `Wave2FieldsW4.prepaidSuppliesExcess` | Match (D-sch-f-8 fixed) |
| 9 | Hedging loss in parentheses (line 8); 263A on 32f (`i1040sf.pdf p. 6, 10`) | Negative line 8 and line 32 rows allowed | Match (D-sch-f-8 fixed) |
| 10 | Line 21b vehicle loan, not also on Schedule 1-A (`i1040sf.pdf p. 9`) | `vehicleLoanInterest` key; preview `f1_35` | Match |
| 11 | Line 34 -> Schedule SE whatever line E says (`i1040sse.pdf`: "even if you paid another person (an agent)") | `se = true` | Match (D-sch-f-1 fixed) |
| 12 | Line E "No": Form 8582; PAL on a profit (`i1040sf.pdf p. 4, 11`) | `PassiveBusinessLimit` with per-farm prior loss | Match (D-sch-f-2 fixed) |
| 13 | At risk, box 36b, carry to 2027 (`i1040sf.pdf p. 11-12`) | Cap and carryover per farm | Match |
| 14 | Line 34 is the loss after Form 6198 and Form 8582, "PAL" marked (`i1040sf.pdf p. 11`) | Line 34 after the at-risk cap (`ScheduleFFormFields.line34`) and the passive limit with the farm's own prior-year loss (`PassiveBusinessLimit.farmLine34`); "PAL" not written (no box) | **Status 2026-12-07: D26-sch-f-3: Fixed (1dbe50ca)** (was: Deferred - outstanding 1F 102) |
| 15 | Schedule F filed with the return (`f1040sf.pdf p. 1`) | One copy per farm | Match (D-sch-f-7 fixed) |
| 16 | QJV: each spouse a Schedule F and SE with their share (`i1040sf.pdf p. 3`) | Two copies, split SE / QBI, joint only | Match (D-sch-f-9 fixed) |
| 17 | CRP for a social security recipient: Schedule SE line 1b, no Schedule F change (`i1040sf.pdf p. 11`) | `crpPayments` to SE only | Match |
| 18 | Line F threshold $2,000 for 2026 (`i1040sf.pdf p. 1, 4`) | UI question and help say $600 | **Status 2026-12-07: D26-sch-f-5: Fixed ui 68b541a** (was: Deviation - fix pending D26-sch-f-5 (text)) |
| 19 | 2026 deferral texts: defer to 2027, line 6d "deferred from 2025" (`f1040sf.pdf p. 1`; `i1040sf.pdf p. 5`) | Several advisories hard-code 2024 / 2025 / 2026 | **Status 2026-12-07: D26-sch-f-4: Fixed be 222dfe94** (was: Deviation - fix pending D26-sch-f-4 (text)) |
| 20 | Mileage 72.5 / 76 cents (`i1040sf.pdf p. 7`) | `MS/ReferenceData.java:182`, UI vehicles | Match |
| 21 | MFS: own farms; community income (`i1040sf.pdf p. 3, 11`) | Spouse farm ignored on MFS; community split | Match |
| 22 | Order: at risk, passive, Form 461 (`i1040sf.pdf p. 10`) | Same order | Match |

## 9. Limits and out of scope

- On a joint return the 25% conservation limit is applied per spouse (each spouse's own farms and farm rentals). The IRS texts say
  "your gross income from farming" and do not say how spouses are combined - not settled (noted in the findings, no deviation id).
- Schedule J is a separate form (`forms` of line 16); farming NOL carryback is flagged (`MS/FarmingLossCarryback.java`).
- Form 4562-B (new 2026 amortization form) does not exist in the app; amortization stays a line 32 entry (`history.md`: "Not built ...
  Form 4562-B (no form)").
- The CCC election, crop deferral and weather-livestock statements are described in advisories, not produced.

## 10. History

| Date | Entry |
|---|---|
| 2026-11-27 | Stage 2 batch B: passive farm's prior unallowed loss per activity (`PassiveBusinessLimit`) |
| 2026-11-26 | Line D EIN and weather-related livestock (V586) |
| 2026-11-13 | Conservation and prepaid-supplies carryover bridges |
| 2026-10-26 / 28 | D-sch-f-1 ... D-sch-f-9 fixed (V388, V403, V421) |
| 2026 (V643) | 2026 line 21b vehicle loan interest (Schedule C 16b / F 21b / E 13a) |
