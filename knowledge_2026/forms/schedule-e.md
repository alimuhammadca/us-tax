# Schedule E (Form 1040) - how the app does it

Tax year 2026. IRS rules: `C:/us-tax/lines_2026/forms/schedule-e.md`. Flowchart: `C:/us-tax/flowcharts_2026/forms/schedule-e.md`.
Passive limit: `forms/8582.md`; at risk: `forms/6198.md`; farm rental (line 40): `forms/4835.md`; K-1 boxes:
`C:/us-tax/mappings_2026/schedule-k1-1065.md`, `schedule-k1-1120s.md`, `schedule-k1-1041.md`.
Paths are relative to `C:/us-tax`. `TRCS` = `us-tax-be/src/main/java/com/ustax/microservices/TaxReturnComputeService.java`;
`MS` = `us-tax-be/src/main/java/com/ustax/microservices/`; `SEP` = `MS/ScheduleEParts.java`. Line numbers as of 2026-12-06
(read-only step; no code changed).

---

## 1. Status

Schedule E is computed and produced as one preview per return (the 2026 three-page layout, `us-tax-ui/public/irs/f1040se_elements.json`).
Part I is figured property by property in `computeRentalScheduleE` (`TRCS:29305`): rents, royalties with percentage / cost depletion,
granular lines 5-17 including the **new 2026 line 13a vehicle loan**, line 18 only from the property's depreciation assets (V612),
the under-15-day rule, the home-use test and vacation-home limit, a Form 1098 per property for line 12. Each loss is capped at its
amount at risk, then pooled with Form 4835 farm rentals and passive K-1s in one section 469 engine (Form 8582). Part II / III have one
row per K-1 (`SEP:311-456`), after the partnership and S corporation basis limits; Part IV REMIC rows (`MS/Wave2FieldsW4.java:672`);
line 40 Form 4835; line 41 = 26 + 32 + 37 + 39 + 40; lines A / B, 1b type codes, line 2 days and QJV, line 42, line 43.

All eight 2025 deviations (D-sch-e-1 ... D-sch-e-8: K-1 royalties on line 4, Part II / III rows, 1041 boxes 5 / 7 / 8, line 22 / 23c /
25 / 43, Form 1098 before the day split, REMIC, joint real estate professional, basis limits) were fixed in October 2026. This step
found **four** new ones, all "Deviation - fix pending" (findings `C:/us-tax/lines_2026/_findings/step28b_8-sch1-4to7.md`):

- **D26-sch-e-1** (form display) - line 28 column (b) "P" / "S" is written to the column (c) foreign-partnership **checkbox** key (the **Status 2026-12-07: D26-sch-e-1: Fixed be 21738578.**
  field-map names of the two boxes are swapped), so column (b) prints blank.
- **D26-sch-e-2** (form display) - line 27 is never answered, prior-year at-risk / basis losses now allowed are netted into the K-1's **Status 2026-12-07: D26-sch-e-2: Fixed (a2eeb61a).**
  own row instead of a separate "PYA" row, and columns (e) (basis computation) and (f) (amount not at risk) are never checked.
- **D26-sch-e-3** (form display) - line 21 prints the loss **before** Form 6198; for an at-risk-limited royalty line 25 then uses that **Status 2026-12-07: D26-sch-e-3: Fixed be 0f64bd85.**
  larger loss, so lines 24 + 25 do not equal line 26.
- **D26-sch-e-4** (text) - the royalty choices / help don't mention the 2026 name, image and likeness (NIL) royalties. **Status 2026-12-07: D26-sch-e-4: Fixed ui 42b1438.**

The 2026 amounts (mileage, $2,000 line A threshold, section 179 limits) are in the code; line 13a and the Schedule 1-A tie are built
(`MS/VehicleLoanInterestEF.java`).

## 2. Where the user enters it

| Sidebar | Form (id) | Question / field | Saved key | Line |
|---|---|---|---|---|
| Incomes | Rental & royalty income (`rental-income-taxpayer` / `-spouse`) | Any rental or royalty income; real estate professional (750 hours, more than half); section 199A safe harbor; other passive income; payments needing Forms 1099 / filed them | `hasRentalOrRoyaltyIncome`, `isRealEstateProfessional`, `claims199aRentalSafeHarbor`, `otherPassiveIncome`, `paymentsRequiring1099`, `filedRequired1099` | gate, 469, A / B |
| | per property | Type (rental / royalty), royalty kind (oil gas / mineral / IP / other), property kind (single, multi, vacation, commercial, other + description), land, self-rental, QJV | `propertyType`, `royaltyKind`, `mineralType`, `propertyKind`, `otherPropertyDescription`, `mostlyLand`, `rentedToYourOwnBusiness`, `qualifiedJointVenture` | 1a, 1b, 2 |
| | | Rents, royalties, lease bonus / advance royalties, depletion inputs | `rentsReceived`, `royaltiesReceived`, `leaseBonusAndAdvanceRoyalties`, `advanceRoyalties`, `depletionAmount`, ... | 3, 4, 18 |
| | | Expense lines 5-17, 19 | `advertising` ... `managementFees`, `mortgageInterest`, **`vehicleLoanInterest`** (13a), `otherInterest` (13b), `repairs`, `supplies`, `taxes`, `utilities`, `otherOperatingExpenses` | 5-19 |
| | | Form 1098 for this property and share | `form1098EntryId`, `form1098SharePct` | 12 |
| | | Fair-rental / personal days, expenses entered as rental share or whole-year totals, below-market, vacation carryovers | `rentalDays`, `personalUseDays`, `expensesEnteredAs`, `isBelowMarketRental`, `priorYearVacation*Carryover` | 2, 280A |
| | | Active / material participation, rental activity type, amount at risk, prior at-risk loss, prior suspended passive loss (and AMT), sold / related buyer | `activeParticipation`, `materialParticipation`, `rentalActivityType`, `amountAtRisk`, `priorYearAtRiskCarryforward`, `priorYearSuspendedPassiveLoss`, `fullyDisposedInCurrentYear`, `soldToRelatedParty` | 6198, 8582 |
| | | REMIC rows | `remicInterests` (name, EIN, Schedules Q columns) | 38-39 |
| Incomes | Depreciable assets | assets tagged to the rental | `depreciation-asset-*` | 18 |
| Deductions | Suspended passive losses (K-1) (`passive-activity-carryforward-*`) | per-K-1 prior passive / at-risk losses, basis, disposed K-1s | `k1Carryovers`, ... | 28 |
| Statements | Schedules K-1 (1065, 1120-S, 1041), Form 1098 | see the mappings files | | 4, 28-37, 42 |

UI: `us-tax-ui/src/app/forms/form-rental-income.component.ts` (royalty kinds `:105-112`, line 13a `:162`, amount at risk `:210-211`,
real estate professional `:560`). Not asked: the real estate professional aggregation election, the 10% ownership test, K-1 Schedule
K-3 / foreign partnership box.

## 3. Where it is stored

| Data | Table | Notes |
|---|---|---|
| Rental form / properties | `pf_rental_income`, `pf_rental_property` (`MS/personal/RentalIncomeMapper.java`) | V117 ... V385, V582 (lines A / B, types, QJV), V612 (assets only), V640 (line 13a) |
| K-1 companion | `pf_passive_activity_carryforward` | V219, V258, V512 |
| Output | `out_schedule_e` (`line26_total_rental_royalty`, `line32_total_partnership_scorp`, `line41_total_income_or_loss`, `fields_json`) | V152 |

## 4. How it is computed

Order in `prepare`: K-1 basis limits (`TRCS:4587` partnerships, `:4602` S corporations), per-K-1 carryovers, K-1 disposition,
`K1PassiveClasses.plan` (`TRCS:4636`), the passive K-1 at-risk cap, Form 4835 activities (`TRCS:4702`), the MFS allowance
(`TRCS:4728-4741`), joint real estate professional status (`TRCS:4745`, `MS/RentalProfessionalStatus.java`), then
`computeRentalScheduleE` (`TRCS:4748` -> `:29305`). Output `SEP.output` (`TRCS:9143`), REMIC (`:9145`), lines A / B (`:9146`), line
42 (`:9147`, `MS/Form2210FGrossIncome.java:100`). Schedule 1 line 5: `MS/Schedule1Computations.java:399-406`.

1. **Lines A / B, 1a, 1b, 2** - `SEP.linesAB` (`:89`, one answer per return; advisory `SCHEDULE_E_FORMS_1099_NOT_FILED` names $2,000),
   `typeCode` (`:68`: 6 royalty, 7 self-rental, 5 land, else 2 / 3 / 4 / 8 / 1), `line2` (`:55`, days and QJV, not for royalties).
2. **Days tests** - under 15 days with home use: skipped, advisory (`TRCS:29484-29512`); whole-year totals split by days
   (`applyRentalAnnualTotalsSplit`, after the Form 1098 link, `TRCS:2937-2938`).
3. **Lines 3-4** - rents + Form 4797 Part IV recapture; royalties + restored depletion; K-1 (1065 box 7 / 1120-S box 6) royalties as an
   extra Part I column "From Schedule K-1" (`SEP:265-275`).
4. **Lines 5-19** - `SCHEDULE_E_GRANULAR_EXPENSES` (`TRCS:29102-29117`): line 13a `vehicleLoanInterest`, line 13b written to the
   `line13_property_x_other_interest` box (the 2026 13b box; hover text corrected in the preview component). Tier 1 (interest and taxes,
   including 13a and 13b) / tier 2 for the vacation-home order.
5. **Line 18** - royalty depletion (`RoyaltyKind`, percentage / cost, 65% limit); rental depreciation only from matched assets, split
   by days for a home also used personally (`MS/RentalAssetDaySplit.java`).
6. **Lines 20-21** - line 20 = tier 1 + tier 2 + line 18; the vacation-home limit (Worksheet 5-1 order, carryovers). The printed line 21
   is the **raw** net (`incomeLossBeforeLimit`, `TRCS:29754`), not the Form 6198 result (**D26-sch-e-3**).
7. **At risk** - loss capped at `amountAtRisk`, own prior at-risk loss released up to its room (`TRCS:29730-29773`); `forms/6198.md`.
8. **Passive or not** (`TRCS:29778-29840`) - royalty: portfolio unless material participation Yes; rental: nonpassive only for a real
   estate professional who answered Yes; Pub. 925 exceptions; self-rental recharacterized (`Wave2FieldsW4.recharacterizedNonpassive`);
   a section 280A home is not passive.
9. **Form 8582** - pools and line 22 per property (`SEP.tag` `:127`, `allocate` `:145`, `Form8582Notes.line22`); `forms/8582.md`.
10. **Lines 23a-26** (`SEP:276-285`) - totals; line 25 = royalty line 21 losses + rental line 22 losses; line 26 = engine net less the
    passive K-1 part plus K-1 royalties.
11. **Part II / III** (`SEP:311-456`) - one row per K-1: passive (box 1 when passive, boxes 2 / 3 as reclassified by
    `K1PassiveClasses`) and nonpassive (box 1, guaranteed payments), section 179, UPE as its own row; 1041 box 6 / boxes 7-8 / box 5;
    loss columns scaled (`fit`) so the rows add to what Schedule 1 line 5 uses; more than four (two) rows -> "See attached statement".
    Column (b) letter goes to the wrong key (**D26-sch-e-1**); PYA rows, line 27, columns (e) / (f) filled since a2eeb61a (**D26-sch-e-2**).
12. **Part IV** - `Wave2FieldsW4.remicScheduleE` (`:672-698`): line 38 row(s), line 39, line 41 raised by line 39; column (c) floors
    Form 1040 line 15 and Form 6251 line 4.
13. **Part V** - line 40 `farmRentalNetForLine40`; line 41; line 42 Form 4835 line 7 + 1065 box 14 B + 1120-S box 17 AN + 1041 box 14 F;
    line 43 nonpassive professional rentals + professional K-1 box 2 (`SEP:302-307`).

## 5. Flags and advisories

| Code | Blocks? | When | Where |
|---|---|---|---|
| `RENTAL_UNDER_15_DAYS_INTEREST_AND_TAXES_NOT_DEDUCTED` | No | Home rented under 15 days with interest / taxes | `TRCS:29497` |
| `RENTAL_EXPENSES_SPLIT_BY_DAYS`, `RENTAL_VACATION_HOME_CARRYOVER_NOT_ASSIGNED` | No | Day split; carryovers with several homes | `TRCS` engine |
| `ROYALTY_LEASE_BONUS_EXCEEDS_ROYALTIES`, `ROYALTY_ADVANCE_ROYALTIES_EXCEED_BONUS_FIELD` | Yes | Inconsistent royalty amounts | `TRCS:29531`, `:29547` |
| `ROYALTY_DEPLETION_METHOD`, `ROYALTY_MINERAL_PERCENTAGE_DEPLETION` | No | Depletion method / rate | engine, `MS/RoyaltyKind.java` |
| `RENTAL_MATERIAL_PARTICIPATION_DOES_NOT_MAKE_NONPASSIVE`, `RENTAL_SOLD_TO_RELATED_PARTY_LOSSES_STAY_SUSPENDED` | No | as named | `TRCS:29811`, `:29827` |
| `RENTAL_AT_RISK_CARRYOVER_NOT_ASSIGNED_TO_A_PROPERTY`, `FORM6198_MORE_THAN_ONE_ACTIVITY` | No | at-risk notes | engine, `MS/AttachedStatementAdvisories.java:99` |
| `RENTAL_MFS_LIVED_APART_ALL_YEAR_UNANSWERED` | Yes (overrideable) | MFS, allowance depends on the answer | `TRCS:4790` |
| `SCHEDULE_E_FORMS_1099_NOT_FILED`, `SCHEDULE_E_OTHER_PROPERTY_STATEMENT` | No | Line B No; type 8 | `SEP:105`, `:119` |
| `FORM_1098_*` (link, differs, points, Schedule A) | No | Form 1098 link | `MS/Form1098RentalLink.java` |
| Vehicle loan interest notes | No | Line 13a vs Schedule 1-A | `MS/VehicleLoanInterestEF.java:73` |

## 6. What it produces

| Item | Value |
|---|---|
| Output model | `com.ustax.model.output.ScheduleE` (`line26TotalRentalRoyalty`, `line32TotalPartnershipScorp`, `line41TotalIncomeOrLoss`, `fields`) |
| JSON path | `scheduleEDetail` |
| Database | `out_schedule_e` |
| Preview | `us-tax-ui/src/app/forms/form-tax-return-schedule-e.component.ts` (pure HTML, 3 pages; line 13 / 13b hover text) |
| Next | Schedule 1 line 5 `schedule1.additionalIncome.rentalRealEstateRoyalties`; carryforwards (passive, at risk, vacation home); Form 8960, Form 461, QBI, Form 6251 line 2m, EIC investment income |

## 7. Tests

Unit (`us-tax-be/src/test/java/com/ustax/microservices/`): `ScheduleEQuestionsTest`, `ScheduleELine2DaysTest`, `RentalActivityTypeTest`,
`RentalAtRiskPerPropertyTest`, `RentalAnnualTotalsSplitTest`, `VacationHomeCarryoverTest`, `Section280ADepreciationCarryforwardTest`,
`RentalDepreciationAssetsTest`, `RentalHomeCasualtyTest`, `RoyaltyCostDepletionTest`, `RoyaltyDepletionLimitTest`, `RoyaltyKindTest`,
`Form1098RentalLinkTest`, `CommunityPropertyRentalSplitTest`, `RentalReProNiitTest`, `K1RentalBoxRoutingTest`,
`VehicleLoanInterestScheduleFETest` (line 13a), `OwnerApprovedFieldsW4Test` (REMIC).
E2E (`us-tax-be/e2e/tests/`): `schedule-e-output`, `schedule-e-rental-income`, `schedule-e-granular-expenses`, `schedule-e-questions`,
`rental-annual-totals-split`, `form1098-rental-link-and-5329-lines-12-20`, `rental-at-risk-*`, `rental-material-participation-no-ui`,
`rental-re-professional-niit-safe-harbor`, `royalty-*`, `mfs-spouse-rental-income`, `rental-income-screen`.
Not pinned: the line 28 column (b) letter (D26-sch-e-1); PYA rows (D26-sch-e-2) pinned in Deferred1FBatch9Test; line 21 of an at-risk-limited property (D26-sch-e-3).

## 8. Compared with the IRS rules

| # | IRS rule (source) | What the app does | Result |
|---|---|---|---|
| 1 | Line 13a vehicle loan, business part; not also on Schedule 1-A (`i1040se.pdf p. 8`) | Field, box, Schedule 1-A tie | Match |
| 2 | Line A threshold $2,000 (`i1040se.pdf p. 5`) | Advisory text $2,000 | Match |
| 3 | Line 1b codes, line 2 days and QJV (`i1040se.pdf p. 6`) | `typeCode`, `line2` | Match |
| 4 | Under 15 days / 14-day-or-10% test / allocation by days (`i1040se.pdf p. 6`) | Engine | Match |
| 5 | Line 21 = Form 6198 deductible loss, "Form 6198" to the left (`i1040se.pdf p. 9`) | Prints the raw loss; royalty line 25 uses it | **Status 2026-12-07: D26-sch-e-3: Fixed be 0f64bd85** (was: Deviation - fix pending D26-sch-e-3 (display)) |
| 6 | Line 22 after Form 8582; blank for royalties (`i1040se.pdf p. 9`) | Per property share; blank for royalties | Match |
| 7 | Lines 23a-26 (`f1040se.pdf p. 1-2`) | `SEP:276-285` | Match (except row 5) |
| 8 | Line 28 column (b) P / S (`f1040se.pdf p. 2`) | Letter written to the column (c) checkbox key | **Status 2026-12-07: D26-sch-e-1: Fixed be 21738578** (was: Deviation - fix pending D26-sch-e-1 (display)) |
| 9 | Line 27; PYA rows not netted; columns (e) / (f) checked (`i1040se.pdf p. 10, 12, 13`) | A "PYA - <name>" line for the prior-year basis / at-risk loss joined to box 1; line 27 Yes with a PYA / UPE line, else No; column (e) for an S corporation loss or box 16 code D; column (f) for an at-risk carryover or a loss over the amount at risk (`ScheduleEParts`) | **Status 2026-12-07: D26-sch-e-2: Fixed (a2eeb61a)** (was: Deferred - outstanding 1F 99) |
| 10 | UPE separate row (`i1040se.pdf p. 12`) | UPE row | Match |
| 11 | Basis, then at risk, then passive (`i1040se.pdf p. 3, 10`) | Order in `prepare` | Match |
| 12 | Real estate professional, joint either spouse (`i1040se.pdf p. 4`) | `RentalProfessionalStatus` | Match |
| 13 | Royalties not passive; 280A home not passive (`i1040se.pdf p. 4`) | Portfolio / nonpassive buckets | Match |
| 14 | Part III from K-1 (1041) (`i1040se.pdf p. 13`) | Rows 33 | Match |
| 15 | Part IV REMIC, column (c) floor (`i1040se.pdf p. 13`) | `Wave2FieldsW4` | Match |
| 16 | Line 41 = 26 + 32 + 37 + 39 + 40 (`f1040se.pdf p. 3`) | Same | Match |
| 17 | Line 42 codes 1065 14B, 1120-S 17AN, 1041 14F (`f1040se.pdf p. 3`) | Same codes | Match |
| 18 | Line 43 (`f1040se.pdf p. 3`) | Professional rentals + K-1 box 2 | Match |
| 19 | NIL royalties on line 4 when not SE income (`i1040se.pdf p. 7`) | No mention in choices / help | **Status 2026-12-07: D26-sch-e-4: Fixed ui 42b1438** (was: Deviation - fix pending D26-sch-e-4 (text)) |
| 20 | Excess business loss not on Schedule E (`i1040se.pdf p. 3`) | Form 461 -> Schedule 1 line 8p | Match |
| 21 | Gambling partnership 90% (`i1040se.pdf p. 12`) | K-1 code K loss to Schedule A line 17a (`MS/K1CodedItems.java:116`); no trade-or-business gambling partnership row | Not supported (rare) - see `schedule-k1-1065.md` |

## 9. Limits and out of scope

- Pub. 527 (vacation-home order) and Pub. 925 are not in the sources; the code follows the 2025 texts cited in its comments.
- Form 8990 for a rental trade or business, Form 8873, Form 7205 (179D), Form 8826: typed into line 19 by the user if wanted.
- More than three properties: three columns printed; totals include all.
- Real estate professional aggregation election, 10% ownership test: not asked.

## 10. History

| Date | Entry |
|---|---|
| 2026-12-04 | TY2026 feeder round: line 13a vehicle loan (V640), mileage 72.5 / 76 cents |
| 2026-11-30 | Depreciation only from assets (V612) |
| 2026-11-17 / 12 | Per-K-1 carryovers (V512); per-activity passive / at-risk carryovers (V469-V471) |
| 2026-11-11 / 12 | Line 1b types, line 2 days; V582 lines A / B, QJV, line 43 |
| 2026-10-26 / 28 | D-sch-e-1 ... D-sch-e-8 fixed (V389, V391, REMIC) |
| 2026-07-20 | Schedule E output model and preview |
