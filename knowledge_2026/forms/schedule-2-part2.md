# Schedule 2 Part II - how the app does it

Tax year 2026. IRS rules: `C:/us-tax/lines_2026/forms/schedule-2-part2.md`. Flowchart: `C:/us-tax/flowcharts_2026/forms/schedule-2-part2.md`.
Line: `knowledge_2026/23.md` (sections 2-7 there list every source and call site). Part I: `knowledge_2026/forms/schedule-2.md`.
`TRCS` = `us-tax-be/src/main/java/com/ustax/microservices/TaxReturnComputeService.java`; `MS` = `us-tax-be/src/main/java/com/ustax/microservices/`.
Line numbers as of 2026-12-07. Analysis step: findings in `lines_2026/_findings/step36_23-24c.md`.

---

## 1. Status

Every 2026 line has an output field and a preview box; totals 14, 15, 16c, 17d, 19c, 20, 21 are figured by `finalizeSchedule2OtherTaxes`
(`TRCS:39313-39395`). Lines with no input: 12 (D26-23-3), 13o (1040-NR), 13z other than the Form 8978 adjustment (D26-23-4).

## 2. Line by line

| Line | Field (`Schedule2OtherTaxes`) | Writer |
|---|---|---|
| 4 | `selfEmploymentTax`; boxes `line4Form4361Exemption`, `line4Form4029Exemption`, `line4OtherExemption` + `...Description` | finalize (`scheduleSE.seTaxTotal`); `MS/SeExemptionBoxes.java` (`TRCS:9316`), `MS/CommunityProperty.java:525-526` (D26-23-1) |
| 5 | `additionalTaxOnIrasLine5` (total `additionalTaxOnIras`); box `form5329NotRequired` (never set) | `applyForm5329TaxToSchedule2` `TRCS:38577-38595` via `Form5329Spouses.scheduleTwoLine5` |
| 6 | `netInvestmentIncomeTax` | `TRCS:39092-39108`; `MS/Form8960Section68.java:68` |
| 7 / 8 | `interestOnInstallmentSalesResidentialLots` / `interestOnDeferredTaxInstallmentSalesOver150k` | `applyLine16TaxFormSchedule2Recaptures` (`TRCS:38689`); line 8 falls back to `Form6252Compute.FIGURED_453A` |
| 9 | `recaptureLowIncomeHousingCredit` | Form 8611 line 14 (`applyRecaptureFormsToSchedule2`, `TRCS:38628`) |
| 10 | `recaptureNetEpeForm4255Line1dColL` | typed (`schedule2Line19Form4255NetEpeRecapture`) |
| 11 / 17b | `additionalMedicareTaxSelfEmployment` / `additionalMedicareTaxWagesRrta` (total `additionalMedicareTax`) | Form 8959 lines 18 / 12 (`TRCS:6352-6366`) |
| 12 | `section965NetTaxLiabilityInstallment` | none (D26-23-3) |
| 13a | `recaptureOtherCredits` + `recaptureOtherCreditItems` (description) | typed |
| 13b | `recaptureFederalMortgageSubsidy` | Form 8828 line 23 |
| 13c-13f | HSA / MSA taxes | Form 8889 / Form 8853 |
| 13g, 13i, 13j, 13l, 13m, 13n | typed | `applyLine16TaxFormSchedule2Recaptures` |
| 13h | `incomeFromNonqualifiedDeferredCompPlan409a` | `MS/Misc1099Income.java:153-204` (1099-MISC box 15, W-2 code Z; per person typed override) |
| 13k | `goldenParachutePayments` | W-2 code K + 20% of 1099-NEC box 3 (`TRCS:38811-38829`) |
| 13o | `taxOnNonEffectivelyConnectedIncome` | none (1040-NR) |
| 13z | `otherAdditionalTaxes` + `otherAdditionalTaxItems` | only `MS/Form8978NegativeAdjustment.java:107-135` |
| 14 / 15 | `totalAdditionalTaxes` / `line15Total` | finalize |
| 16a / 16b / 16c | `unreportedTipIncomeTax` / `uncollectedSocialSecurityMedicareTaxOnWages` / `totalAdditionalSocialSecurityMedicareTax` | `TRCS:38364-38420` |
| 17a | `householdEmploymentTaxes` | Schedule H line 26, both spouses on MFJ (`TRCS:6700-6733`) |
| 17c | `uncollectedSocialSecurityMedicareRrtaTax` | W-2 codes A, B, M, N (this return's W-2s; MFS other spouse excluded) |
| 17d / 18 / 19a / 19b / 19c / 20 / 21 | `line17dTotal` / `additionalTaxOnIrasLine18` / `interestFromForm8621Line16f` / `...Line24` / `line19cTotal` / `line20Total` / `totalOtherTaxes` | finalize; 19a / 19b typed |
| (2025 line 10) | `repaymentFirstTimeHomebuyerCredit` | `TRCS:6390-6405` - nothing for 2026 (Form 5405 ended 2024); not summed |

## 3. Storage and preview

`OutSchedule2` / `out_schedule_2` (+ item tables); preview `us-tax-ui/src/app/forms/form-tax-return-schedule2.component.ts:405-466` (box
semantic names follow the 2025 layout, values are the 2026 lines - e.g. box `line12_net_investment_income_tax` prints line 6).

## 4. Compared with the IRS rules

| # | IRS rule (source) | App | Status |
|---|---|---|---|
| 1 | 2026 layout and totals (`f1040s2.pdf`) | finalize | Match |
| 2 | Line 4 box 3 "EAS" / "ECI" (`i1040gi.pdf` p. 114) | longer texts | **D26-23-1** Deviation - Fixed 2026-12-07 (be fadedbd6) |
| 3 | Form 8978 worksheet: chapter 1 taxes in Section A (`p. 116`) | 13l missing; line 10 in, line 12 out (both right) | **D26-23-2** Deviation - Fixed 2026-12-07 (be deb8f315) |
| 4 | Line 12 entry | none | **D26-23-3** Not supported - owner decision |
| 5 | Line 13z other taxes | none | **D26-23-4** Not supported - owner decision |
| 6 | Line 5 / 18 split of Form 5329 | `Form5329Spouses` | Match (Part X: D26-5329-1) |
| 7 | Line 11 / 17b split of Form 8959 | yes | Match |
| 8 | 13k 20% of 1099-NEC box 3 EPP; W-2 code K as is | yes | Match |
| 9 | 17c codes A, B, M, N | yes | Match |

## 5. Tests

See `knowledge_2026/23.md` section 7.

## 6. History

2026-12-03 (V628-V629) 2026 layout; 2026-12-05 (V638) Form 8959 renumbering; 2026-10-26 D-sch-se-6 / -9 line 4 boxes; 2026-10-22 B53 Form 8978 worksheet.
