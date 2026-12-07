# Form 1040 lines 24a, 24b, 24c - how the app does it

Tax year 2026. IRS rules: `C:/us-tax/lines_2026/24abc.md`. Flowchart: `C:/us-tax/flowcharts_2026/24abc.md`. Form 1062: `knowledge_2026/forms/1062.md`.
Paths are relative to `C:/us-tax`. `TRCS` = `us-tax-be/src/main/java/com/ustax/microservices/TaxReturnComputeService.java`; `MS` =
`us-tax-be/src/main/java/com/ustax/microservices/`. Line numbers as of 2026-12-07.
Analysis step (parallel): no code was changed; the findings are in `lines_2026/_findings/step36_23-24c.md`.

---

## 1. Status

All three lines are computed in `computeLine20ThroughLine24` (`TRCS:43894-43950`), after `finalizeSchedule2OtherTaxes`. 24a = max(0, line 22 +
line 23); 24b = Form 1062 line 15 from `Form1062Compute.RESULT` (set while line 16 is figured, `TRCS:12115-12157`); 24c = 24a + 24b. Lines
34 / 37 compare line 33 with 24c (`TRCS:44404-44407`). Form 1062 was implemented 2026-12-03 (V629).

Deviations (Fixed 2026-12-07 (be 7845dfa6; ui 337b0fb)): **D26-24c-1** - with a section 1062 election an overpayment is refunded / applied to next year instead of to the
next installment. Form 1062 items **D26-1062-1** (no preview, owner decision) and **D26-1062-2** (elected gain not capped) are in
`forms/1062.md`.

## 2. Where the user enters it

No input for 24a / 24c. 24b: the Other tax items screen (`16-tax-taxpayer` / `-spouse`, `us-tax-ui/src/app/forms/form-line16-tax.component.ts:51-56`):
"Section 1062 election (Form 1062)" Yes / No (`section1062Election`), gain on the sale (`section1062FarmlandGain`), long-term? (`section1062GainIsLongTerm`),
buyer a qualified farmer, farmed 10 years, 10-year covenant (`section1062BuyerQualifiedFarmer`, `section1062FarmedTenYears`, `section1062FarmingCovenant`).
On a joint return either spouse's Yes counts and the gains add (`TRCS:36240-36246`).

## 3. Where it is stored

`pf_line16_tax` (V629 columns `section1062_*`); output `out_form_1040.tac_total_tax_24` (24a, `tacTotalTax24`), `tac_section1062_installment_24b`,
`tac_total_24c` (`us-tax-be/src/main/java/com/ustax/entity/OutForm1040.java:418-422`, `Form1040OutputMapper.java:322-324`);
`out_schedule_3.opc_section1062_net_tax_liability_13e`.

## 4. How it is computed

1. Line 22 = max(0, line 18 - line 21) (`TRCS:43930`).
2. Line 24a = line 22 + line 23 (`otherTaxes`, null -> 0); stored as `totalTax`, ZERO when not positive (`TRCS:43937-43940`).
3. Line 24b = `Form1062Compute.RESULT[1]` (line 15 = line 14 / 4, whole dollars) or null (`TRCS:43942-43943`).
4. Line 24c = 24a + (24b or 0) (`TRCS:43944`), always set when there is a tax context.
5. Line 31 / Schedule 3 line 13e carries Form 1062 line 14 (`TRCS:43550-43556`); line 33 includes it.
6. Lines 34 / 37 use 24c (fallback 24a when 24c is null) (`TRCS:44404-44430`); no Form 1062 check on the refund (D26-24c-1).

Other users of 24a: `JointEstimatedPayments.fold` (`TRCS:8529`), Schedule 3-A (`TRCS:44351`), the MFS / MFJ optimizer
(`MS/multireturn/OptimizerService.java:158`), the Pub. 915 method comparison (`netTaxAfterPayments`, `TRCS:15165`).

## 5. Flags and advisories

| Code | Blocks | When |
|---|---|---|
| `FORM_1062_INSTALLMENT_ELECTION` | no | election applied; names line 14, line 15 and "Attach Form 1062" |
| `FORM_1062_NOT_QUALIFIED` | no | election Yes but an eligibility answer is No / blank - election not applied |

## 6. What it produces

`TaxAndCredits.totalTax` (24a), `line24bSection1062Installment`, `line24cTotal`. Form 1040 preview: `form-tax-return-1040.component.ts:995-997`
(24c falls back to 24a); 1040-SR preview labels at `form-tax-return-1040sr.component.ts:156-157`.

## 7. Tests

e2e `line24-total-tax.spec.ts` (24a = 22 when no other taxes; = 23 when credits zero line 22), `farmland-1062-help.spec.ts` (help only). Unit
`Ty2026TaxAndCreditsRulesTest.form1062Installments` / `form1062NeedsEveryEligibilityAnswer` (helper only), `TaxReturnComputeServiceTest`
`line24TotalTaxZeroWhenNoTax`. **No test pins 24b / 24c through a compute** (see D26-24c-1 test).

## 8. Compared with the IRS rules

| # | IRS rule (source) | App | Status |
|---|---|---|---|
| 1 | 24a = 22 + 23 (`f1040.pdf` p. 2) | `TRCS:43937-43940` | Match |
| 2 | 24b = Form 1062 line 15, first installment (`i1040gi.pdf` p. 42) | line 14 / 4 | Match as far as the sources go (Form 1062 not published - `forms/1062.md`) |
| 3 | 24c = 24a + 24b; lines 34 / 37 against 24c (`f1040.pdf`) | yes | Match |
| 4 | Schedule 3 line 13e = Form 1062 line 14 (`p. 120`) | yes | Match |
| 5 | Overpayment applied to the next installment, no refund until the section 1062 liability is paid (`p. 66`) | refunded | **D26-24c-1** Deviation - Fixed 2026-12-07 (be 7845dfa6; ui 337b0fb) |

## 9. Limits and out of scope

Later-year installments (years 2-4) are not tracked as a carryforward; the 2027 return would need them (Form 1062 instructions not available).

## 10. History

- 2026-12-03T19:00 - "Lines 16-24 / Schedules 2, 3 (051e4474, V628-V629)": Form 1062 implemented; 24c = 24a + 24b; 34 / 37 against 24c; UI
  previews 24b / 24c.
- 2026-11-19 - section 1062 not available on a 2025 return (help texts).
