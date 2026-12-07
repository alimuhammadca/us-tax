# Form 1040 lines 35a-35d - how the app does it

Tax year 2026. IRS rules: `C:/us-tax/lines_2026/35abcd.md`. Flowchart: `C:/us-tax/flowcharts_2026/35abcd.md`. Form 8888:
`knowledge_2026/forms/8888.md`. `TRCS` = `us-tax-be/src/main/java/com/ustax/microservices/TaxReturnComputeService.java`; `MS` =
`us-tax-be/src/main/java/com/ustax/microservices/`; `RAO` = `us-tax-ui/src/app/forms/form-refund-and-amount-owed.component.ts`.
Line numbers as of 2026-12-07 (TRCS is being edited by the fixer at the same time - search by method name if a number has moved). Analysis only; findings in `lines_2026/_findings/step38_34-38.md`.

---

## 1. Status

Supported. Line 35a = line 34 - line 36 (`TRCS:44434-44436`), then less the penalty (`MS/EstimatedTaxPenaltyLines.java:43-53`).
Lines 35b-35d come from the Refund and amount owed screen when the filer wants one account and no split (`TRCS:44438-44526`), with
blocking flags for an over-long account number, bad characters, or an incomplete triple. The routing number check (9 digits, 01-12 /
21-32, ABA check digit) is on the screen (`RAO:53-60`). The "Form 8888 attached" box is set on the preview when Form 8888 exists and
35a is positive (`us-tax-ui/src/app/forms/form-tax-return-1040.component.ts:1062-1063`). Deviations: D26-35-1 (text only). D26-8888-1
(Form 8888 header) is in `forms/8888.md`.

## 2. Where the user enters it

| Sidebar | Form | Question | Saved key |
|---|---|---|---|
| Personal | Refund and amount owed (`refund-and-amount-owed-taxpayer`, `RAO`) | "Do you want the refund deposited to one account?" (`RAO:133`) | `wantsDirectDeposit` |
| | | Routing number (masked, 9 digits) / Checking-Savings / Account number (17) (`RAO:292-325`) | `routingNumber`, `accountType`, `accountNumber` |
| | | "Do you want the refund split among two or three accounts?" (`RAO:147`; hidden with Form 8379, `RAO:144`) | `wantsRefundAllocation` |

The deposit and split sections show only when there is an overpayment (`RAO:112`) and exclude each other (`RAO:128`, `RAO:139`).

## 3. Where it is stored

`pf_refund_amount_owed` (`us-tax-be/src/main/java/com/ustax/entity/PfRefundAmountOwed.java`); output `out_form_1040.refund_amount_35a`,
`refund_direct_deposit`, `refund_routing_number`, `refund_account_type`, `refund_account_number` (`OutForm1040.java:498-511`).

## 4. How it is computed

1. All three maps (`refundAllocationData`, `applyNextYearData`, `directDepositData`) are the one Refund and amount owed form
   (`TRCS:3019-3025`).
2. 35a = 34 - capped 36; null when zero (`TRCS:44434-44436`).
3. No split and `wantsDirectDeposit` = true: routing, type, account copied (trimmed); account over 17 characters truncated with
   `LINE_35D_ACCOUNT_NUMBER_TOO_LONG`; characters outside 0-9 / A-Z / hyphen -> `LINE_35D_ACCOUNT_NUMBER_INVALID_CHARACTERS`; any of the
   three missing -> `LINE_35BCD_INCOMPLETE_TRIPLE` (`TRCS:44438-44526`).
4. Penalty: taken out of 35a first, then 36; if more than line 34, 35a and 36 null and line 37 = 38 - 34
   (`MS/EstimatedTaxPenaltyLines.java:36-53`).
5. Form 8888 is built afterwards from the final 35a (`TRCS:8695`).

## 5. Flags and advisories

| Code | Blocks | When |
|---|---|---|
| `LINE_35D_ACCOUNT_NUMBER_TOO_LONG` | yes, not overrideable | account number over 17 characters (`TRCS:44466-44477`) |
| `LINE_35D_ACCOUNT_NUMBER_INVALID_CHARACTERS` | yes | other characters (`TRCS:44481-44491`) |
| `LINE_35BCD_INCOMPLETE_TRIPLE` | yes, not overrideable | direct deposit chosen, one of the three blank (`TRCS:44505-44523`) |

## 6. What it produces

`form1040.refund.refundAmount / directDeposit / routingNumber / accountType / accountNumber`; preview keys `line35a_refund_amount`,
`line35a_form8888_attached`, `direct_deposit_routing_number`, `direct_deposit_account_type_checking` / `_savings`,
`direct_deposit_account_number` (`form-tax-return-1040.component.ts:1055-1078`).

## 7. Tests

`TaxReturnComputeServiceTest` (35a / 35b-d gaps), `EstimatedTaxPenaltyLinesTest`, UI `form-tax-return-1040.component.spec.ts`
(direct deposit emit), `form-refund-and-amount-owed.component.spec.ts`; e2e `refund-and-amount-owed.spec.ts`,
`refund-and-amount-owed-screen.spec.ts`, `form8888-refund-allocation.spec.ts`.

## 8. Compared with the IRS rules

| # | IRS rule | App | Status |
|---|---|---|---|
| 1 | 35a = part of line 34 refunded (`f1040.pdf p. 2`) | `TRCS:44434-44436` | Match |
| 2 | Penalty from 35a or 36; -0- when penalty > 34 (`i1040gi.pdf p. 69`) | `EstimatedTaxPenaltyLines` | Match |
| 3 | One account on 35b-35d, or the 35a box + Form 8888 (`i1040gi.pdf p. 66`) | split excludes 35b-d (`TRCS:44440-44442`); box on preview | Match |
| 4 | Routing 9 digits, prefix 01-12 / 21-32 (`i1040gi.pdf p. 67`) | screen check (`RAO:53-60`) | Match |
| 5 | One type box (`i1040gi.pdf p. 67`) | single select | Match |
| 6 | Account up to 17 characters, letters / numbers / hyphens (`i1040gi.pdf p. 67`) | flags (`TRCS:44456-44500`) | Match |
| 7 | No split with Form 8379 (`i1040gi.pdf p. 67`) | screen hides the split (`RAO:144`) | Match |
| 8 | Balance due: 35b-35d may be filled with no 35a (`i1040gi.pdf p. 68`) | deposit section only with an overpayment | Not supported (optional; no deviation id) |
| 9 | Section 1062: refund only after the whole liability is paid (`i1040gi.pdf p. 66`) | no note | D26-35-1 - Fixed by step 36 (be 7845dfa6, D26-24c-1): the advisory `FORM_1062_OVERPAYMENT_APPLIED_TO_INSTALLMENT` says a refund is paid only once the whole section 1062 liability is paid, and the held part is kept off 35a / 36 |

## 9. Limits and out of scope

Deceased-taxpayer Form 1310 and refund offsets are outside the return figures.

## 10. History

2026-06-13: 35a / 35b-d preview keys (gaps C / D); 2026-11-27: flags made blocking (owner review); 2026-12-03: penalty rule.
