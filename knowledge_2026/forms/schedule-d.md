# Schedule D (Form 1040) - how the app does it

Tax year 2026. IRS rules: `C:/us-tax/lines_2026/forms/schedule-d.md`. Flowchart: `C:/us-tax/flowcharts_2026/forms/schedule-d.md`.
The amounts that feed it are followed in `C:/us-tax/knowledge_2026/7a.md`; the Form 8949 rows in `forms/8949.md`.
Paths are relative to `C:/us-tax`. `TRCS` = `us-tax-be/src/main/java/com/ustax/microservices/TaxReturnComputeService.java`;
`CGLC` = `us-tax-be/src/main/java/com/ustax/microservices/CapitalGainLossComputations.java`; `MS` =
`us-tax-be/src/main/java/com/ustax/microservices/`. Line numbers as of 2026-12-06.

---

## 1. Status

Schedule D is built inside `computeCapitalGainLoss` whenever Exception 1 fails (`CGLC:710`, object `CGLC:722-798`). Lines 1a-16,
the QOF question, lines 17-22, the 28% and section 1250 worksheet results (lines 18 / 19) and the next-year carryover are set;
line 20 is turned to No when a Form 4952 is on the return (`TRCS:6188`, `MS/LowIrsFixesChunk2.java:478-485`). The Schedule D Tax
Worksheet itself is figured for line 16 (`TRCS:11984-11990`, `MS/ScheduleDTaxWorksheetLines.java`) with the 2026 thresholds
(`MS/ReferenceData.java:435-490`).

The 2026 Schedule D draft has the same lines as 2025, so no layout change was needed. All six 2025 form-level deviations
(D-sch-d-1 ... 6) were fixed in October 2026 and still hold (section 1250 worksheet cap at Form 4797 line 7 less line 8,
`TRCS:3768-3779`; 28% worksheet lines 1 and 3 automatic, `CGLC:398-416`; typed non-broker totals on Form 8949 box A / D with code O
when adjusted, `CGLC:345-352`; QOF box Yes only for a disposal; lines 17 / 22 answered only when the form says so; line 20 with Form
4952).

At form level (both fixed 2026-12-06, be c05e7b7e / caa4a832): **D26-7a-4** - on a married-filing-separately return the QOF question reads
the other spouse's Forms 1099-B / 1099-DA (`CGLC:727` passes the unfiltered lists to `qofDisposedThisYear`,
`MS/LowIrsFixesChunk2.java:450-472`). **D26-7a-2** - an "Ordinary"-box loss can be counted on line 1a / 8a (`TRCS:23384-23387`,
`:23530-23532`).

## 2. Where the user enters it

No Schedule D screen. Everything comes from the statements and the Capital gain or loss screen (`7a.md` section 2), plus Forms
4797 / 6252 / 6781 / 4684 / 8824 entries and K-1 statements.

## 3. Where it is stored

| Data | Table |
|---|---|
| Computed Schedule D | `out_schedule_d` (`us-tax-be/src/main/java/com/ustax/entity/OutScheduleD.java`; mapper `MS/output/ScheduleDOutputMapper.java`) - lines 1a-3 / 8a-10 columns d, e, g, h; lines 4-7, 11-16, 18, 19, 21; checkboxes QOF, 17, 20, 22; next-year short / long carryover |

## 4. How it is computed

1. **Lines 1a / 8a** - `buildDirectAggregationRow` (`TRCS:24514-24531`): rows in box A / G (short) or D / J (long) marked
   `directScheduleDEligible` (no code, no adjustment, no QOF - `TRCS:23384-23387`, `:23530-23532`); typed broker totals without an
   adjustment (`CGLC:345-352`, `TRCS:24505-24512`). Cents kept, rounded on the form.
2. **Lines 1b-3 / 8b-10** - `buildForm8949AggregateRow` (`TRCS:24533-24547`) by box pair A+G, B+H, C+I, D+J, E+K, F+L from the
   rounded Form 8949 rows, so the form foots.
3. **Lines 4, 5, 11, 12** - per-person sums of statements and typed amounts (`CGLC:373-376`); 2439 box 1a, 4797 line 9 gain, 6781
   lines 8 / 9, 6252 by holding period, 4684, 8824, K-1 boxes (`TRCS:23725-...`); K-1 (1041) box 11 C / D.
4. **Lines 6 / 14** - carryovers (`CGLC:420-433`). **Line 13** - box 2a + typed distributions - nominee (`CGLC:505`), + Form 8814
   line 10 when Schedule D is filed (`CGLC:649-656`).
5. **Lines 7, 15, 16** - `CGLC:506-525`. **Line 21** - min(|line 16|, $3,000 / $1,500) when line 16 < 0 (`CGLC:637-662`).
6. **Line 17** - asked only for a gain on line 16; Yes when lines 15 and 16 are both positive (`CGLC:748-752`).
7. **Lines 18 / 19** - only with line 17 Yes (`CGLC:761-772`). 28% worksheet: typed amount + box 2d + section 1202 taxable part +
   1099-B collectibles + code-C rows + collectibles on other forms + the child's 28% part, less the short-term loss and long-term
   carryover (incl. K-1 1041 code D) (`CGLC:398-416`, `:539-551`). Section 1250 worksheet: typed + K-1 / 4797 / 6252 amounts + box
   2b + the child's part, less (losses - 28% components) (`CGLC:417-418`, `:553-566`).
8. **Line 20** - Yes when lines 18 and 19 are both zero (`CGLC:764-766`), then No when Form 4952 is filed (`TRCS:6188`).
9. **Line 22** - qualified dividends > 0, answered only when line 17 is not Yes (`CGLC:782-786`).
10. **QOF question** - Yes when a typed row has code Y or a 1099-B / 1099-DA QOF box is checked (`CGLC:727-729`) - unfiltered on
    MFS (**D26-7a-4**).
11. **Next-year carryover** - `computeCapitalLossCarryover` (`TRCS:24468-24502`) when line 16 < 0 (`CGLC:777-781`), refined with
    taxable income (`TRCS:7365-7383`).
12. **Schedule D Tax Worksheet** for Form 1040 line 16 when line 18 or 19 > 0 and lines 15 / 16 are gains, or with Form 4952 line
    4g (`TRCS:12305`, `:11984-11990`, `:12625-12640`).

## 5. Flags and advisories

See `7a.md` section 5 (upload, carryover, QOF / Form 8997, 28% typed amount, double-count). No Schedule D-only flag.

## 6. What it produces

| Item | Value |
|---|---|
| Output model | `ScheduleD` (`us-tax-be/src/main/java/com/ustax/model/output/ScheduleD.java`), JSON `scheduleD` |
| Preview | `us-tax-ui/src/app/forms/form-tax-return-scheduled.component.ts` (2026 hover captions `:58-60`) |
| Used by | Form 1040 line 7a; line 16 worksheets; Form 8615; Form 6251; Form 8960; Form 4952; next year's carryover bridge |

## 7. Tests

| Test (`TaxReturnComputeServiceTest` unless named) | Proves |
|---|---|
| `computesScheduleDWithoutForm8949ForDirect1099BSales` (:4318) | line 1a / 8a |
| `scheduleDLine18SkippedWhenLine15IsLossEvenIfLine16Gain` (:2230) | lines 17-20 skip rule |
| `phase3_*` (:3249-3407), `capGainsAudit1/4/7_*` (:3477-3550) | worksheets, Schedule D Tax Worksheet |
| `capitalLossCarryoverWorksheetComputesNextYearShortAndLongTermCarryovers` (:4260) | carryover |
| `SchD28CollectiblesStraddleTest`, `LowIrsFixesChunk2Test`, `MediumIrsFixesTest` | D-sch-d fixes |
| e2e `line7ab-capital-gain-loss.spec.ts`, `unrecaptured-1250-with-capital-losses.spec.ts` | API end to end |

## 8. Compared with the IRS rules

| # | IRS rule (source) | What the app does | Result |
|---|---|---|---|
| 1 | Line 1a / 8a: basis reported, no 1f / 1g / 1h / 1i, Ordinary and QOF unchecked, not collectibles (`i1040sd.pdf p. 10`) | Box A/G/D/J rows with no code or adjustment, no QOF; collectibles get code C so they stay off; an Ordinary-box **loss** row can still be eligible | Match - D26-7a-2 fixed 2026-12-06 (be caa4a832) |
| 2 | Lines 1b-3, 8b-10 = Form 8949 totals by box pair (`f1040sd.pdf p. 1`) | Same | Match |
| 3 | Lines 4, 5, 11, 12 sources (`f1040sd.pdf p. 1`) | Same | Match |
| 4 | Lines 6 / 14 from the carryover worksheet (`i1040sd.pdf p. 10`) | Typed / imported; line 21 alone blocks | Match |
| 5 | Line 13 your share + Form 8814 line 10 (`i1040sd.pdf p. 2`; `i8814.pdf p. 4`) | Same | Match |
| 6 | QOF question = a disposal during the year (`i1040sd.pdf p. 10`) | Code Y or a QOF box - but from the household lists on MFS | Match - D26-7a-4 fixed 2026-12-06 (be c05e7b7e) |
| 7 | Lines 16-22 routing (`f1040sd.pdf p. 2`) | Same | Match |
| 8 | 28% and section 1250 worksheets (`i1040sd.pdf p. 11-13`) | Same, incl. caps and offsets | Match |
| 9 | Line 20 "and you are not filing Form 4952" (`f1040sd.pdf p. 2`) | `line20WithForm4952` | Match |
| 10 | Line 21 limit (`f1040sd.pdf p. 2`) | Same | Match |
| 11 | Schedule D Tax Worksheet with 2026 thresholds (`i1040gi.pdf p. 39, 41, 84`) | `ReferenceData.java:435-490` (49,450 / 98,900 / 66,200; 201,775 / 403,550 / 201,750; 545,500 / 306,850 / 613,700 / 579,600) | Match |
| 12 | Rounding (`i1040sd.pdf p. 9`) | Cent totals, rounded per line | Match |

## 9. Limits and out of scope

- Form 8997 is not computed. The worksheets are not printed (the IRS says keep them); only lines 18 / 19.
- The nominee and Regulations section 1.1(h)-1(e) statements are not produced. Traders' mark-to-market is a Form 4797 matter.

## 10. History

| Date | Entry |
|---|---|
| 2026-12-06 | Fix round: D26-7a-1, -2, -3, -4 and D26-1099-cap-1 fixed (be 0311bd26, caa4a832, d9c25c5e, c05e7b7e, c728258c) |
| 2026-11-28 | Schedule D Tax Worksheet lines moved to `ScheduleDTaxWorksheetLines` (batch G #118) |
| 2026-10-26 / 28 | D-sch-d-1 ... 6 fixed |
| 2026-10-21 | B115 - Schedule D whenever Exception 1 fails |
| 2026-08-04 | Schedule D audit C2 - lines 18-20 only after line 17 Yes |
