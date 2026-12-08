# Schedule A (Form 1040) - how the app does it (2026)

Tax year 2026. IRS rules: `C:/us-tax/lines_2026/forms/schedule-a.md`. Flowchart: `C:/us-tax/flowcharts_2026/forms/schedule-a.md`. Line
12e choice: `knowledge_2026/12abcde.md`. Paths relative to `C:/us-tax`; `TRCS` = `us-tax-be/src/main/java/com/ustax/microservices/
TaxReturnComputeService.java`; `MS` = `us-tax-be/src/main/java/com/ustax/microservices/`; `SAC` = `MS/ScheduleAComputations.java`.
Line numbers as of 2026-12-07 (read-only analysis step, no code changed).

---

## 1. Status

Schedule A is built by `ScheduleAComputations.buildScheduleA` (`SAC:129-1188`), called from `computeLine12` (`TRCS:14679`), with the
2026 layout: lines 8d (mortgage insurance premiums with the phase-out), 13 / 14 / 15 (0.5% floor, carryover split), 16 (Form 4684
line 18, federally or state-declared disaster), 17a-17k / 17z (each "other" item on its own line, `MS/ScheduleALine17.java`), 18 (the
2/37 limit, `MS/ItemizedDeductionLimit.java`) and 19 (the election box). The 2026 SALT amounts ($40,400 / $20,200; $505,000 /
$252,500; floor $10,000 / $5,000; 30%) are in `MS/ReferenceData.java:355-374`.

The 2026 Instructions for Schedule A are not out, so the two new worksheets (line 13, line 18) were built from the statute and are on
the owner's re-check list (`outstanding.md` item 48: the floor's order against the limits and the carryover, the line 18 worksheet).
They are not repeated as deviations here.

New findings (details `lines_2026/_findings/step32_11b-12e.md`):

- **D26-sch-a-1** - preview line 18 "Yes / No" follows whether a reduction was made, not the form's question (line 11b - 13a - 13b over
  $384,350). Wrong form display (low). Fixed 2026-12-07 (ui 3881d5c).
- **D26-sch-a-2** - line 8 box ("If you didn't use all of your home mortgage loan(s) to buy, build, or improve your home ... check this
  box") is always blank and no question asks it; all Form 1098 interest is treated as home acquisition debt interest. Not supported -
  owner decision (a new question).
- **D26-sch-a-3** - line 17a box (gambling winnings reported on Schedule C or Schedule E) is never filled, and the 17a winnings limit
  counts only Schedule 1 line 8b. Not supported - owner decision (a new question).
- **D26-sch-a-4** - two user messages call the 2%-of-AGI miscellaneous deduction "suspended through 2025" and one names "2025
  unemployment" on a 2026 return. Text only. Fixed 2026-12-07 (be c2c0e846).
- **D26-sch-a-5** - the medical mileage rate is still 21 cents (`MS/ReferenceData.java:320`); no 2026 IRS text for it is in the
  sources (the 2026 Form 3903 instructions give 20.5 / 23.5 cents for moving). Not settled - IRS text pending.

The line 12e choice before the line 18 limit is **D26-12abcde-2** (`knowledge_2026/12abcde.md`).

## 2. Where the user enters it

**Deductions -> Standard or itemized deductions** (`standard-deductions-taxpayer` / `-spouse`), sections in
`us-tax-ui/src/app/forms/standard-deductions/`: `sd-medical` (line 1: expenses, mileage, reimbursements, home improvements),
`sd-taxes` (5a-5c, 6: income or sales tax choice, sales tax table amount, real estate tax with sale / purchase day split, foreign taxes),
`sd-interest` (8a-8c: Form 1098 interest, seller-financed interest with lender details, points with their type and term, debt balances
and origination date; 8d from Form 1098 box 5), `sd-charity` (11-14: cash by organization type, noncash by property type, vehicles,
carryovers), `sd-casualty` (16 / 17b / 17d: events, declared / qualified disaster dates), `sd-other` (17a gambling losses, the typed
"other" amount with its line 17f / 17g / 17i, impairment-related expenses), `sd-territory`, `sd-paid-by` (separate returns). Investment
interest (line 9) only from **Investment interest expense** (Form 4952). Noncash detail on **Noncash charity (Form 8283)**.
Statements: Form 1098 (`Form1098RentalLink` keys), Form 1098-C, W-2 / 1099 state withholding, Schedule K-1 (Form 1041) box 10 / 11.

## 3. Where it is stored

Inputs: `pf_standard_deductions` (`us-tax-be/src/main/java/com/ustax/entity/PfStandardDeductions.java`). Output: `out_schedule_a`
(`us-tax-be/src/main/java/com/ustax/entity/OutScheduleA.java:12`), mapper `MS/output/ScheduleAOutputMapper.java`; output model
`us-tax-be/src/main/java/com/ustax/model/output/ScheduleA.java`.

## 4. How it is computed (`SAC` unless noted)

1. **Medical, lines 1-4** (`:178-212`): expenses + mileage x `MEDICAL_MILEAGE_RATE` 0.21 (D26-sch-a-5) + home-improvement part + the
   self-employed premiums Schedule 1 line 17 could not take, minus reimbursements; Pub. 570 territory share at the input; floor 7.5% x
   line 11b.
2. **Taxes, lines 5-7** (`:214-244`): income **or** sales taxes (actual + table + major purchases); real estate with the sale / purchase
   day split; personal property; cap `saltLimitForStatusAndMagi` (`TRCS:47293-47312`: $40,400 - 30% x (MAGI - $505,000 / $252,500),
   floor $10,000, halved when separate); MAGI = line 11b + Puerto Rico / Form 2555 lines 45, 50 / Form 4563 (`TRCS:6156-6161`). Line 6
   foreign taxes unless Form 1116 is claimed (`:781-782`).
3. **Interest, lines 8-10** (`:246-457`): Form 1098 interest + seller-financed (8b, lender details required, flags `:254-262`); Pub. 936
   acquisition-debt limit by vintage (Table 1, `:292-328`; average from box 2 and the year-end balance `:276-291`); Form 8396 reduction
   (`:356-360`); K-1 (Form 1041) box 11 code B mortgage interest (`:364-367`); points in full / amortized / refinance remainder
   (`:371-416`); line 8d `mortgageInsurancePremiums` (`:455`, `:1191-1203`: 10% per $1,000 / $500 or part over $100,000 / $50,000);
   line 9 from Form 4952 line 8. No input for proceeds not used to buy, build or improve (D26-sch-a-2).
4. **Charity, lines 11-15** (`:460-770`): Form 8283 list fills blank noncash amounts (`Form8283Deduction.fill`), bargain sales, short-held
   property at basis, vehicles limited by Form 1098-C box 4c, `FORM_8283_DETAIL_REQUIRED` over $500; the section 170(b) limits with
   five categories and 5-year vintages (`computeCharitableDeduction`, TRCS); then the **0.5% floor** on the total allowed (`:747-766`,
   2026+ only) with its carryover share (`MS/CharitableFloorCarryover.java`); line 14 split (`MS/CharitableCarryoverUsed.java`). Order
   and carryover: outstanding item 48.
5. **Casualty, line 16** (`:784-910`): Form 4684 Section A line 18 when the Form 4684 screen is used (supersedes the guided entry,
   flag `:893`); guided entry: lesser of basis / value decline - reimbursement, $100 per event, 10% of AGI, declared disasters only
   (state-declared marked as declared, `MS/StateDeclaredDisaster.java`); qualified disasters to 17b ($500, no 10%).
6. **Other, line 17** (`:912-1105`; `MS/ScheduleALine17.java`): 17a gambling = min(90% x losses, Schedule 1 line 8b winnings)
   (`:923-940`); 17d Form 4684 Section B; 17e estate tax on IRD (+ K-1 (Form 1041) box 10); 17f bond premium; 17h claim-of-right over
   $3,000 (repayments of Social Security / unemployment / typed; $3,000 or less excluded with a message, `:1031`); 17i, 17g by the
   filer's line pick (`SCHEDULE_A_OTHER_ITEMIZED_LINE_REQUIRED`); 17j impairment-related; 17k educator expenses over the Schedule 1
   limit (`EDUCATOR_EXCESS`, `:1105`); 17z total.
7. **Total** (`:1106`, set `:1181`): lines 4 + 7 (5e + 6) + 10 + 15 + 16 + 17z.
8. **Line 18 limit** - after lines 13a / 13b are final, `ItemizedDeductionLimit.apply` (`TRCS:7470`; `MS/ItemizedDeductionLimit.java:41-70`):
   reduction = 2/37 x min(total, (line 11b - 13a - 13b) - 37% bracket start (`ReferenceData.LINE16_BRACKET_*_35_TO_37`: 640,600 /
   768,700 / 384,350 / 640,600)); stored as `itemizedDeductionLimitation`; line 12e, 14, 15 refigured.
9. **Line 19** box: `TRCS:14848-14852`.
10. **Standard deduction with a net qualified disaster loss**: other lines blanked, 17b / 17c / 17z (`TRCS:14732-14778`).

## 5. Flags and advisories (main ones)

| Code | Blocks | When |
|---|---|---|
| `SCHEDULE_A_SELLER_FINANCED_LENDER_MISSING` | yes | Line 8b without the seller's name, number, address |
| `SCHEDULE_A_MORTGAGE_AVERAGE_BALANCE_NEEDED` | yes | Debt over the limit, average balance blank |
| `SCHEDULE_A_POINTS_ANSWERS_MISSING` | no | Points without type / term |
| `FORM_8283_DETAIL_REQUIRED` | yes (overrideable) | Noncash over $500 without the Form 8283 list |
| `CHARITABLE_VEHICLE_CAPPED_TO_1098C`, `CHARITABLE_VEHICLE_1098C_REQUIRED` | no / yes | Donated vehicle |
| `SCHEDULE_A_CHARITY_CARRYOVER_EXPIRED` | no | Carryover older than 5 years |
| `SCHEDULE_A_QUALIFIED_DISASTER_LOSS`, `CASUALTY_DISASTER_BEFORE_RETURN_YEAR` | no | Casualty routing |
| `SCHEDULE_A_GAMBLING_LOSSES_EXCEED_WINNINGS` | no | 90% of losses over winnings |
| `SCHEDULE_A_OTHER_ITEMIZED_LINE_REQUIRED` | yes (overrideable) | Typed "other" amount without its line |
| `SCHEDULE_A_IMPAIRMENT_*`, `ESTATE_TAX_ON_IRD_COMPUTED_DIFFERS`, `SCHEDULE_A_INVESTMENT_THEFT_*` | mixed | Their lines |
| `SE_HEALTH_PREMIUMS_ADDED_TO_SCHEDULE_A` / `_MARKETPLACE` | no | Form 7206 leftover premiums |

## 6. What it produces

`form1040`-level `scheduleA` object (only when itemizing, the disaster-loss path, or a carryforward to keep, `TRCS:15006-15028`);
`out_schedule_a`; preview **Tax Return -> Schedule A** (`us-tax-ui/src/app/forms/form-tax-return-schedulea.component.ts:228-330`): lines
1-17z, line 18 Yes / No from `itemizedDeductionLimitation > 0` (`:320-322`, D26-sch-a-1), line 18 amount = total - limitation, line 19
from `electsToItemizeAlthoughLessThanStandard`; line 8 box always `false` (`:269`, D26-sch-a-2); the line 17a box
`line17a_checkbox_gambling_winnings_reported_on_schedule_c_or_e` (in `us-tax-ui/public/irs/f1040sa_elements.json`) never set
(D26-sch-a-3).

## 7. Tests

Java: `ScheduleALine17Test`, `CharitableCarryoverUsedTest`, `CharitableCarryoverTest`, `CharityPrivateFoundationLimitTest`,
`CharitableQualifiedAppraisalGateTest`, `MortgageAverageBalanceNeededTest`, `MortgagePointsDebtLimitTest`, `SeHealthPremiumsScheduleATest`,
`TerritoryPerLineScheduleATest`, `TerritoryScheduleALinesTest`, `MfsScheduleAStatementOwnerTest`, `Ty2026DeductionRulesTest` (8d
phase-out, 2/37 limit, state-declared disaster), `Ty2026BackendFixesTest` (floor carryover :150-190), `StandardDeductionsScreenReviewTest`.
E2E: `schedule-a-itemized.spec.ts`, `schedule-a-line16-other-itemized.spec.ts`, `schedule-a-mortgage-over-limit.spec.ts`,
`schedule-a-disaster-theft-short-held-ui.spec.ts`, `schedule-a-territory-income-tax.spec.ts`, `charitable-carryover-bridge.spec.ts`,
`charitable-private-foundation.spec.ts`, `mfs-schedule-a-allocator.spec.ts`, `ltc-premiums-schedule-a.spec.ts`,
`recovery-allocation-and-schedule-a-lines.spec.ts`.

## 8. Compared with the IRS rules

| # | IRS rule (source) | What the app does | Result |
|---|---|---|---|
| 1 | Line 2 = line 11b; line 3 = 7.5% (`f1040sa.pdf` p. 1) | `SAC:211` | Match |
| 2 | Line 5e: $40,400 / $20,200; over $505,000 / $252,500 phase-down; floor $10,000 / $5,000; MAGI add-backs (`f1040sa.pdf`; `i1040gi.pdf` p. 7; 2025 worksheet p. 7) | `TRCS:47293-47312`, `ReferenceData.java:355-374` | Match |
| 3 | Line 8d: qualified mortgage insurance premiums, permanent (`i1040gi.pdf` p. 7) | `SAC:455`, `:1191-1203` (phase-out from the statute) | Match (premiums without a Form 1098: Fixed 833f452c / ui 8782d6b, V696 - owner answer Q-48-pmi) |
| 4 | Line 8 box: loan proceeds not all used to buy, build or improve -> check, interest limited (`f1040sa.pdf` p. 1; 2025 i1040sca p. 8) | No input; box always blank (`schedulea.component.ts:269`) | Fixed (39910aad) |
| 5 | Line 13: 0.5% floor (`i1040gi.pdf` p. 6) | `SAC:747-766` on the total allowed incl. carryover | Match in amount for the common case; order / carryover: outstanding item 48 |
| 6 | Line 16: federally or state-declared disaster, Form 4684 line 18 (`f1040sa.pdf` p. 2; `i1040gi.pdf` p. 7) | `StateDeclaredDisaster`; Section A line 18 | Match |
| 7 | Line 17a: lesser of 90% of losses or winnings (`i1040gi.pdf` p. 7) | `SAC:923-940` (winnings = Schedule 1 line 8b) | Match for Schedule 1 winnings |
| 8 | Line 17a box: winnings reported on Schedule C or E (`f1040sa.pdf` p. 2) | Not asked, not printed; Schedule C / E winnings not in the cap | **Not supported D26-sch-a-3 - owner decision** |
| 9 | Lines 17b-17k each item; 17z total (`f1040sa.pdf` p. 2) | `ScheduleALine17` | Match |
| 10 | Line 17k educator expenses not on Schedule 1 (`i1040gi.pdf` p. 7) | `EDUCATOR_EXCESS` `SAC:1105` | Match |
| 11 | Line 18 question: line 11b - 13a - 13b more than $384,350 -> "Yes" (`f1040sa.pdf` p. 2) | Preview "Yes" only when a reduction is made (`schedulea.component.ts:320-322`) | **Fixed D26-sch-a-1** (ui 3881d5c: Yes / No from line 11b - 13a - 13b over $384,350) |
| 12 | Line 18 amount: Itemized Deductions Worksheet (unpublished) | 2/37 statute formula (`ItemizedDeductionLimit.java`) | Re-check: outstanding item 48 |
| 13 | Line 19 box | `ItemizedDeductionLimit.line19` - compares the line 18 (limited) total (be fce60f2c) | Match |
| 14 | No line for 2%-of-AGI miscellaneous deductions on the 2026 form (`f1040sa.pdf` p. 2) | Excluded, but messages say "suspended through 2025" (`SAC:1031`; `TRCS:15290-15293`, also "2025 unemployment") | **Fixed D26-sch-a-4** (be c2c0e846: messages name the return year's Schedule A) |
| 15 | Medical mileage rate 2026 | 21 cents (`ReferenceData.java:320`) | **Not settled D26-sch-a-5** (no 2026 IRS text in the sources; on the outstanding item 48 re-check list) |
| 16 | Disaster loss with the standard deduction: 17b + 17c = 17z, nothing else (`i1040gi.pdf` p. 37) | `TRCS:14732-14778` | Match |

## 9. Limits and out of scope

- Sales tax tables: the 2025 optional tables are used (2026 instructions not out; noted at line 1i).
- Mortgage insurance premiums only from Form 1098 box 5 (outstanding item 48).
- Pub. 936 debt averages: the filer types the average unless the first / last balance method applies.
- Community-property allocation of Schedule A items on separate returns: `sd-paid-by` (Pub. 555 not in the sources).

## 10. History

| Date | Entry |
|---|---|
| 2026-12-07 | Fixes: D26-sch-a-1 (ui 3881d5c), D26-sch-a-4 (be c2c0e846); line 19 with the limit (be fce60f2c); -2 / -3 owner questions; -5 on item 48 |
| 2026-12-07 | This rebuild (analysis only): D26-sch-a-1 ... -5 recorded |
| 2026-12-04 | Floor carryover (IRC 170(d)(1)(C), `CharitableFloorCarryover`); preview lines 11-15 (V648) |
| 2026-12-03 | TY2026 logic round: 8d, 13 floor, 16 state-declared, 17a 90%, 17a-17k / 17z (V641), 18 limit, 17k educator |
| 2026-11-10 / 11-16 | Screen review (V455, V498): points answers, investment interest only from Form 4952, mortgage over limit |
| 2026-06-08 | 12e gaps: SALT MAGI, Form 1116 vs line 6, disaster-loss printed lines |
