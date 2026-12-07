# Schedule 8812 - how the app does it

Tax year 2026. IRS rules: `C:/us-tax/lines_2026/forms/schedule-8812.md`. Flowchart: `C:/us-tax/flowcharts_2026/forms/schedule-8812.md`.
Line 19 detail: `knowledge_2026/19.md`. **Part I is analysed here and in `19.md`; Parts II-A to II-C (line 28) are described but their
full IRS comparison is left to step 37 (one display finding, D26-8812-1, is recorded now).** `TRCS` =
`us-tax-be/src/main/java/com/ustax/microservices/TaxReturnComputeService.java`. Line numbers as of 2026-12-07.

---

## 1. Status

One method, `computeSchedule8812` (`TRCS:49283-49974`), figures the whole schedule; `recordSchedule8812Lines1To2d` (`TRCS:8138`) splits
lines 2a / 2c for the preview; `finalizeSchedule8812ClwB` (`TRCS:40047-40097`) re-figures lines 13, 14, 16a, 17 and 27 once the Credit
Limit Worksheet B credits are known. The 2026 lines match the 2025 layout (line 15 reserved, 2026 Schedule 2 lines 16c / 17c read
through the same fields). Deviations: D26-19-1 (owner), D26-19-2, D26-19-3 (see `19.md`), D26-8812-1 (Part II-B lines shown when the IRS
skips them - display only).

## 2. Where the user enters it

See `knowledge_2026/19.md` section 2. Part II also reads W-2 boxes 4, 6 and 12 code Q (`actcNontaxableCombatPay`, `TRCS:49258-49268`),
Schedule C / SE (`actcSeNetEarnings`, `actcHalfSeTax`, `TRCS:49229-49244`), Form 8959, Schedule 2, the pre-set EIC (`TRCS:8012-8028`)
and Schedule 3 line 11 (`computeExcessSocialSecurityTax` inside the method, `TRCS:49897`).

## 3. Where it is stored

`out_schedule_8812` (`entity/OutSchedule8812.java`), mapper `output/Schedule8812OutputMapper.java`; model `model/output/Schedule8812.java`.

## 4. How it is computed

Part I - `knowledge_2026/19.md` section 4. Part II-A / II-B / II-C:

1. No ACTC when no CTC child or a Form 2555 is present (`TRCS:49577-49581`), or the filer-SSN rule fails (`TRCS:49618-49642`).
2. 16a = 12 - 14; 16b = children x $1,700; 17 = min (`TRCS:49653-49662`).
3. 18a = line 1z (community property disregarded, `Line1zConsumers.actcLine1a`) + all code Q combat pay + SE earnings - ½ SE tax - the
   Medicaid waiver amounts not elected (`TRCS:49668-49693`); 19 / 20 = 15% over $2,500 (`TRCS:49695-49706`).
4. Routing (`TRCS:49811-49921`): 16b < $5,100 and not Puerto Rico -> method = line 20; **line 20 >= line 16b** -> line 20; otherwise
   Part II-B: 21 = W-2 boxes 4 + 6 (Form 4852 included) adjusted by the Additional Medicare Tax worksheet; 22 = ½ SE tax + Form 4137 +
   Form 8919 + W-2 box 12 A/B/M/N taxes; 23; 24 = EIC + Schedule 3 line 11; 25; 26 = max(20, 25).
5. Line 27 = min(16a, min(16b, method)) (`TRCS:49927-49929`); Worksheet B line 14 = line 12 - min(16b, method) (`TRCS:49966-49967`).

## 5. Flags and advisories

`knowledge_2026/19.md` section 5, plus the Medicaid waiver ACTC advisory (`addMedicaidWaiverActcAdvisory`, `TRCS:8139`).

## 6. What it produces

`Schedule8812` lines 1-27 and `creditLimitWorksheetBLine14`; line 14 -> Form 1040 line 19; line 27 -> `Payments.additionalChildTaxCredit`
(line 28, null when zero, `TRCS:8216-8224`). Preview: `us-tax-ui/src/app/forms/form-tax-return-schedule8812.component.ts` (+ `.html`).

## 7. Tests

`knowledge_2026/19.md` section 7, plus e2e `line28-actc-schedule8812.spec.ts`.

## 8. Compared with the IRS rules

| # | IRS rule (source) | What the app does | Result |
|---|---|---|---|
| 1-12 | Part I rules | `knowledge_2026/19.md` section 8 | Match except D26-19-1 (owner), D26-19-2, D26-19-3 |
| 13 | Worksheet B only when claiming 8396 / 8839 / 5695 / 8859, no Form 2555, line 4 > 0 (`i1040s8.pdf p. 3`) | line 14 substitute set whenever line 4 > 0 and no Form 2555; it only matters when one of the four credits exists (they read it) | Match in effect |
| 14 | Part II routing: "On line 16b, is the amount $5,100 or more? Yes. If line 20 is equal to or more than line 17, skip Part II-B and enter the amount from line 17 on line 27" (`f1040s8.pdf p. 2`) | tests line 20 against **line 16b**; when line 17 <= line 20 < line 16b it fills lines 21-26 (line 27 is the same) | **Deviation D26-8812-1 - Fixed 2026-12-07 (be 7c816415)** (form display) |
| 15 | Part II amounts (line 22 = Schedule 1 line 15 + Schedule 2 lines 16c + 17c, 2026 numbering) | same amounts (`TRCS:49875-49882`; comments still cite the 2025 line numbers) | Match (line 28 step to re-check) |

## 9. Limits and out of scope

Tier 1 RRTA lines 8-15 of the line 21 worksheet are not modelled (no W-2 box 14 RRTA split, no Form CT-2) - documented in the code
(`TRCS:49849-49853`); to be confirmed at line 28. Puerto Rico Form 499R-2/W-2PR boxes 21 / 23 are read only as far as the territory W-2
screens supply them.

## 10. History

See `knowledge_2026/19.md` section 10; 2026-12-03 TY2026 round (no line 28 opt-out box; Schedule 3-A line 7).
