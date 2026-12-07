# Form 1040 lines 25a-25d - how the app does it

Tax year 2026. IRS rules: `C:/us-tax/lines_2026/25abcd.md`. Picture: `C:/us-tax/flowcharts_2026/25abcd.md`. `TRCS` =
`us-tax-be/src/main/java/com/ustax/microservices/TaxReturnComputeService.java`, `MS` = `us-tax-be/src/main/java/com/ustax/microservices/`.
Line numbers as of be `1a1be6fc` (2026-12-07).

## 1. Status

Supported. Every statement box the 2026 instructions name for lines 25a-25c is read, each filtered to this return's filer(s). Form 8805
and Form 8288-A withholding are not supported (no statement). **No deviation** on these lines.

## 2. Where the user enters it

Statements: Form W-2 (box 2), Forms 1099-R / -INT / -DIV / -OID / -B / -DA / -G / -MISC / -NEC / -K / -PATR (box 4), RRB-1099-R (box 9),
SSA-1099 (box 6), RRB-1099 (box 10), W-2G (box 4), 1042-S (box 10), Schedules K-1 (withholding codes); personal forms Form 4852 (taxpayer /
spouse: line 7e W-2 substitute, line 8f 1099-R substitute). Field names per `C:/us-tax/mappings_2026/` (`federalIncomeTaxWithheldAmount`;
SSA-1099 `voluntaryFederalIncomeTaxWithheldAmount`; 1099-K `federalIncomeTaxWithheld4Amount`).

## 3. Where it is stored

Statements in their `se_*` tables; result in `out_form_1040` (payments columns for `withholdingW2`, `withholding1099`, `withholdingOther`,
`totalWithholding`, `MS/output/Form1040OutputMapper.java`).

## 4. How it is computed

`computeLine31ThroughLine38` (`TRCS:44063`), called from the compute at `TRCS:8531` after Schedule 3 and lines 20-24.

1. **25a** (`TRCS:44128-44156`): the W-2 list is filtered to the scoped filer's SSN and, on a separate return, without the other spouse's
   SSN; `sumFederalWithholdingFromEntries` adds box 2; Form 4852 line 7e of the taxpayer (and spouse unless MFS) is added;
   `Wave2FieldsW0.chapter11Withholding` moves a chapter 11 estate's withholding; rounded.
2. **25b** (`TRCS:44168-44196`): `filterWithholdingEntriesForScopedFiler` on each 1099 list, `SsaRrbWithholding.rrb` / `.ssa` (box 10 / box 6
   follow the statements whose benefits are on line 6a), Form 4852 line 8f; rounded.
3. **25c** (`TRCS:44201-44227`): W-2G list - which the call site extends with Form 1042-S withholding (`Withholding1042S.withForm1042S`),
   Schedule K-1 (Form 1041) box 13 code B (`K1Form1041Items.withBox13BackupWithholding`) and K-1 (1065 / 1120-S) backup withholding
   (`K1CodedItems.withBackupWithholding`, `TRCS:8535-8537`) - plus Form 8959 line 24 when positive.
4. **25d** (`TRCS:44236-44239`): 25a + 25b + 25c, null when zero.

## 5. Flags and advisories

None of their own; statement ownership flags (`STATEMENT_DOES_NOT_BELONG_TO_FAMILY`) and territory W-2 advisories (`MS/TerritoryW2s.java`)
come from the statements.

## 6. What it produces

`form1040.payments.withholdingW2 / withholding1099 / withholdingOther / totalWithholding`. Form 1040 preview fields
`line25a_w2_withholding`, `line25b_1099_withholding`, `line25c_other_withholding`, `line25d_total_withholding`
(`us-tax-ui/src/app/forms/form-tax-return-1040.component.ts:999-1002`).

## 7. Tests

e2e `line25abcd-withholding.spec.ts` (all three sub-lines, Form 8959 line 24, 1099-NEC backup), `form1116-part2-withholding-breakdown.spec.ts`;
unit `ChildWithholdingOffParentTest`, the 1099-DA lock-in `line25bWithholdingFrom1099Da` in `TaxReturnComputeServiceTest`.

## 8. Compared with the IRS rules

| IRS rule (source) | What the app does | Status |
|---|---|---|
| 25a = W-2 box 2 (`i1040gi.pdf p. 42`) | Box 2 of this return's W-2s + Form 4852 line 7e | Match |
| 25b = 1099 box 4, SSA-1099 box 6, RRB-1099 box 10 (`p. 42`) | 11 Form 1099 types + RRB-1099-R box 9 + SSA / RRB + Form 4852 line 8f | Match |
| 25c = W-2G box 4, Form 8959 line 24, K-1 withholding, 1042-S / 8805 / 8288-A (`p. 42`) | W-2G, 8959, K-1 (1041 / 1065 / 1120-S), 1042-S | Match; Form 8805 / 8288-A **Not supported** (no statement) |
| Territory tax (W-2GU / AS / VI box 2) is not line 25a (`iw2w3.pdf p. 18`) | Stored as `territoryIncomeTaxWithheldAmount`, never on 25a | Match |
| MFS: only own statements | SSN filters on every list | Match |

## 9. Limits and out of scope

Form 8805 / 8288-A (partnership / real-property withholding) have no statement. USVI tax (Form 8689 -> Schedule 3 line 13z per
`i1040gi.pdf p. 121`) is not produced; note: `mappings_2026/w-2-vi.md` cites Pub. 570 "line 33" while the 2026 i1040gi says Schedule 3 line
13z - both are outside lines 25a-25c (text only, see findings).

## 10. History

`history.md`: sc_00177 (MFS withholding attribution), D-rrb-1099-1 / D-ssa-1099-1 (2026-10-28), D-1042-s-1 / -2, D-k1-1041-2, D-k1-1065-6,
D-1a-7 (chapter 11 estate withholding).
