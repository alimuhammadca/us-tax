# Step 26b - Form 1040 line 7a feeder forms (part 2): Forms 4797, 6781, 8824, 6252, 4684; Forms 1099-S, 3921, 3922

Analysis only (parallel brief): no code changed. Paths are relative to `C:/us-tax`. `TRCS` =
`us-tax-be/src/main/java/com/ustax/microservices/TaxReturnComputeService.java`; `MS` = `us-tax-be/src/main/java/com/ustax/microservices/`.
Line numbers as of 2026-12-06. Every 2025 deviation of these forms (D-4797-1..9, D-6781-1..9, D-8824-1..7, D-6252-1..7, D-4684-1..12,
D-1099-s-1..5, D-3921-1..3) was checked against the current code and is closed.

Owner decisions needed: D26-4684-4, D26-4684-6, D26-4797-5, D26-4797-6, D26-8824-4, D26-1099-s-1.

---

## Form 4797

### D26-4797-1 - Unrecaptured section 1250 gain: the lookback amount is not subtracted in full
- **Severity:** wrong tax amount (medium).
- **IRS:** `books/2026/i1040sd.pdf p. 12` (2025 edition), Unrecaptured Section 1250 Gain Worksheet: "7. Enter the smaller of line 6 or
  the gain from Form 4797, line 7 ... 8. Enter the amount, if any, from Form 4797, line 8 ... 9. Subtract line 8 from line 7" (2025
  lines 7 / 8 = 2026 lines 8 / 9). Result min(U, G) - L.
- **Code:** `TRCS:3771-3779` and `TRCS:1902` call `InstallmentSaleLink.capUnrecaptured(entries, line9Total)`
  (`MS/InstallmentSaleLink.java:45-74`) = min(U, G - L), too high when U < G. Example: building gain 105,000, depreciation 95,000, land
  loss 5,000, lookback 6,000 (G 100,000) -> IRS 89,000, app 94,000. Stale e2e `form4797-section1250-lookback-cap.spec.ts:83` pins 10,000;
  IRS gives 0 (U 30k, G 50k, L 40k).
- **Fix:** helper doing worksheet lines 7-9: w7 = min(U, Form 4797 line 8 gain before the lookback); w9 = max(0, w7 - L), L =
  `recharacterizedAsOrdinary`; scale the per-slot unrecaptured keys to total w9. Call at `TRCS:3771-3779` instead of the cap; remove the
  cap in `section1231RoutingDelta` (`TRCS:1902`). Coordinate with the Schedule D step.
- **Test:** the example -> Schedule D line 19 = 89,000, line 11 = 94,000; e2e expectation 0.
- **Owner decision needed:** no.

### D26-4797-2 - Lookback balance not figured oldest-first
- **Severity:** wrong tax amount (low).
- **IRS:** `books/2026/i4797.pdf p. 6-7` (2025 edition), line 8 (2026 line 9) example: losses 4,000 (2020) and 6,000 (2021), gains 3,000
  (2024) and 2,000 (2025) -> "you have $5,000 of section 1231 losses from 2021 left".
- **Code:** `nonrecapturedPriorYear1231Losses` (`TRCS:1802-1826`) nets losses and recaptures summed over the 5 prior years only -> 1,000
  for 2026 on those records.
- **Fix:** read 10 prior years; apply each year's recapture to the oldest loss still in its 5-year window; balance = what is left of the
  5 prior years' losses. Helper class.
- **Test:** those records, year 2026 -> 5,000; with a 2026 gain of 8,000 -> line 13 = 5,000, line 10 = 3,000.
- **Owner decision needed:** no.

### D26-4797-3 - Inherited livestock always section 1231 property
- **Severity:** wrong tax amount (low).
- **IRS:** `i4797.pdf p. 6` (2025): cattle and horses "held for 24 months or more from acquisition date"; other livestock 12 months; chart
  p. 1.
- **Code:** `MS/Form4797SalesCompute.java:147` stores "INHERITED" and drops the date the screen asks for inherited livestock
  (`us-tax-ui/src/app/forms/form-business-property-sales.component.ts:96`); `MS/Wave2FieldsW4.java:70` returns long for inherited.
- **Fix:** keep the date for inherited `cattle_horses` / `livestock_other` in an internal key, use it in `livestockLongTerm`; column (b)
  still "INHERITED".
- **Test:** inherited cattle, date 2025-12-01, sold 2026-06-01, gain 3,000 -> line 18 ordinary, not line 7 / Schedule D.
- **Owner decision needed:** no.

### D26-4797-4 - Line 20a not supported
- **Severity:** wrong tax amount (rare).
- **IRS:** `i4797.pdf p. 9` (2025 line 18a): with a gain on line 3, a loss on line [12] and a Form 4684 line 35 column (b)(ii) loss, the
  smaller goes to Schedule A; 2026 draft form: "Enter the loss from income-producing property on Schedule A (Form 1040), line 17d".
- **Code:** `MS/Form4797Fields.java:317-318` line 20b = line 19, 20a never figured; whole loss on Schedule 1 line 4 (`TRCS:3741-3760`).
- **Fix:** when Form 4684 line 39 > 0 and line 8 < 0: line 20a = min(|line 8|, Form 4684 (b)(ii) loss), moved from Schedule 1 line 4 to
  Schedule A line 17d; print `line20a_loss_from_income_producing_property`; 20b = 19 - 20a.
- **Test:** (b)(ii) loss 2,000, casualty gain 5,000 (line 3 = 3,000), equipment 1231 loss 10,000 -> line 12 (7,000), 20a 2,000 (Schedule A
  17d), 20b (5,000).
- **Owner decision needed:** no.

### D26-4797-5 - New 2026 line 27 (change in use of qualified production property) not supported
- **Severity:** wrong tax amount / form display (rare).
- **IRS:** `IRS-Forms/2026/f4797.pdf p. 2` (draft): "Check the box if the disposition is a change in use of qualified production
  property"; `books/2026/i4562.pdf p. 8` (2025): ceasing QPP use within 10 years -> "recapture the entire allowance as ordinary income".
  2026 i4797 not published.
- **Code:** `MS/Form4797Fields.java:202` leaves the box blank; QPP allowance only in the year placed in service
  (`MS/Wave2FieldsW3a.java:170-186`). Already outstanding #58 (WAITING).
- **Fix:** after the instructions are published - answer + allowance amount, then lines 27 / 27a / 27b.
- **Owner decision needed:** yes. **Q:** When the 2026 Form 4797 instructions are published, add a "change in use of qualified production
  property" answer (and the allowance amount) to Business property sales so line 27 and its recapture are figured? (yes/no)

### D26-4797-6 - QOF deferral of a section 1231 gain not supported
- **Severity:** wrong tax amount (low).
- **IRS:** `i4797.pdf p. 4` (2025): "A taxpayer may elect to temporarily defer a qualified section 1231 gain ... Sections 1245 and 1250
  gain may not be deferred ... on Form 4797, line 2 ... 'QOF investment to defer gain' ... as a (loss) in column (g)"; Form 8997.
- **Code:** no QOF input on Business property sales (`form-business-property-sales.component.ts:84-127`).
- **Fix:** per-sale QOF amount capped at the section 1231 part -> line 2 row with negative column (g) + Form 8997 row (mirror
  `MS/Form8824Qof.java`).
- **Test:** building gain 105,000, QOF 50,000 -> line 8 55,000, Schedule D line 11 55,000.
- **Owner decision needed:** yes. **Q:** Add a QOF investment amount to each Business property sale so a section 1231 gain can be deferred
  (line 2 "QOF investment to defer gain", Form 8997)? (yes/no)

### D26-4797-7 - Preview prints line 10 when it should be skipped; help / advisory use 2025 numbers and years
- **Severity:** form display / text only.
- **IRS:** `f4797.pdf p. 1` (2026): with no prior-year losses "skip lines 9, 10, 12, and 13".
- **Code:** `MS/Form4797Fields.java:274-277` prints line 10 whenever line 8 > 0. `us-tax-ui/src/app/data/business-property-sales-help.ts`
  2025 numbers (:40, :65, :66, :71, :76, :79, :85, :94, :100, :117, :123, :125-127, :133), "2020-2024" (:131-132), Form 1062 "isn't
  available on a 2025 return" (:47-52). Advisory `FORM_4797_POSSIBLE_SECTION_1250_REAL_PROPERTY` says "line 26a" (`TRCS:4116-4117`).
- **Fix:** line 10 only when line 9 > 0; help to 2026 numbers (2/11/21, 22, 23, 24, 27, 28a, 11, 30, 29, 31/31a, 9), year range from
  `TAX_YEAR`, Form 1062 available; advisory "line 28a".
- **Test:** 10,000 section 1231 gain, no prior losses -> line 8 printed, no line 9 / 10 / 13 keys; served bundle has the new help.
- **Owner decision needed:** no.

## Form 6781

### D26-6781-1 - Schedule D adds per-entry rounded 40 / 60 amounts; the printed form rounds once
- **Severity:** wrong form display ($1 between Form 6781 lines 8 / 9 and Schedule D lines 4 / 11).
- **IRS:** `IRS-Forms/2026/f6781.pdf p. 1`: line 8 "Multiply line 7 by 40% (0.40). Enter here and include on line 4 of Schedule D"; line
  9 60% -> line 11. One line 7 per form.
- **Code:** each source is its own entry with its own rounded split - 1099-B per TIN (`MS/Form6781Compute.java:47-53`), each K-1 code C
  (`:97-101`), contracts without a 1099-B (`MS/Wave2FieldsW3b.java:127-129`), line 4 (`MS/Form6781Extras.java:48-52`), carryback
  (`MS/Wave2FieldsW3b.java:108-110`); Schedule D sums them (`TRCS:23768-23781`); preview rounds the combined line 7 once
  (`MS/Form6781Compute.java:167-171`). Example: box 11 1,001 + K-1 code C 1,001 -> Schedule D line 4 800, Form 6781 line 8 801.
- **Fix:** helper `Form6781Compute.scheduleDSplit(entries, ownerSsn, joint)`: sum the person's unrounded line 7 (+ line 6 carryback), line
  8 = round(40%), line 9 = total - line 8 (joint: round the return total once, spouse = total - taxpayer). Use it in
  `aggregateStatementCapitalAmountsForPerson` for entries with `partiLine7CombineLines5And6` or `form6781Line6Carryback`; keep Part II
  entries' own ST / LT.
- **Test:** `Form6781ComputeTest`: the example -> Schedule D line 4 801 / line 11 1,201 = Form 6781 lines 8 / 9.
- **Owner decision needed:** no.

### D26-6781-2 - Box D carryback not limited by the capital loss carryover
- **Severity:** wrong tax amount (rare).
- **IRS:** `f6781.pdf p. 3`, box D: net section 1256 contracts loss "is the smaller of: • The excess of your losses ... over ... gains
  plus ... $3,000 ($1,500 if married filing separately), or • The total you would figure as your short-term and long-term capital loss
  carryovers to 2027 if line 6 of Form 6781 were zero."
- **Code:** `MS/Wave2FieldsW3b.java:89-112` applies the first test only; `FORM_6781_LINE6_LIMITED` asks the filer to check the second.
  Example: box 11 (20,000), other long-term gain 15,000 -> carryover with line 6 = 0 is 2,000; a typed 17,000 is accepted.
- **Fix:** cap line 6 at min(first test, the pass-1 capital loss carryover to 2027 from `CapitalGainLossComputations`); pass it in via a
  ThreadLocal like `Form6781Extras.DEALER` and rerun the carryback step; keep the advisory.
- **Test:** `OwnerApprovedFieldsW3bTest`: the example, typed 17,000 -> line 6 2,000, line 7 (18,000), lines 8 / 9 (7,200) / (10,800),
  Schedule D line 16 (3,000); flag names 2,000.
- **Owner decision needed:** no.

### D26-6781-3 - Straddle advisory names the wrong year
- **Severity:** text only.
- **IRS:** `f6781.pdf p. 3`: "The part of the loss not allowed is treated as if incurred in the following year" (2027).
- **Code:** `MS/Wave2FieldsW3b.java:79-82` `FORM_6781_STRADDLE_LOSS_DEFERRED` hard-codes "incurred in 2026".
- **Fix:** tax year + 1 (`ReferenceData.computeYear() + 1` or the context year).
- **Test:** `OwnerApprovedFieldsW3bTest.aShortTermStraddleLossIsAllowedOverTheUnrecognizedGain` asserts "incurred in 2027".
- **Owner decision needed:** no.

### D26-6781-4 - Prior-year disallowed straddle loss; QOF and section 988 / conversion routes (not supported)
- **Severity:** wrong tax amount when it applies (rare, low).
- **IRS:** `f6781.pdf p. 4`, line 10 column (f): "Include in this column any loss not allowed in the prior year to the extent of the
  unrecognized gain"; `p. 3-4`: QOF deferral through Form 8949; section 988 mixed straddle / conversion transactions -> Form 4797 line 10.
- **Code:** no input for the carried loss (`MS/Wave2FieldsW3b.java:164-215`); no QOF / 988 / conversion inputs.
- **Fix (no field):** help on `form6781StraddlePositions` (`us-tax-ui/src/app/data/capital-gain-loss-help.ts:315-319`): enter last year's
  disallowed loss as a position with sales price 0 and cost = that loss, this year's unrecognized gain in (g).
- **Test:** none (help).
- **Owner decision needed:** no.

## Form 8824

### D26-8824-1 - Related-party 2-year window counted from the date given up, not the last transfer
- **Severity:** wrong tax amount (rare).
- **IRS:** `IRS-Forms/2026/f8824.pdf p. 1`, lines 9 / 10: "before the date that is 2 years after the last transfer of property that was
  part of the exchange"; `books/2026/i8824.pdf p. 4`.
- **Code:** `MS/Form8824Compute.java:117` drops an earlier-year exchange when `twoYearWindowEnd(s, transferred).getYear() < taxYear`;
  `twoYearWindowEnd` (`:1014-1019`) uses `dateTransferred` (line 4) + 2 years + tolled days, ignoring `dateReceived` (line 6). UI gate
  (`us-tax-ui/src/app/forms/form-like-kind-exchanges.component.ts:239`) asks only about exchanges "in 2024 or 2025". Example: given up
  2023-12-15, received 2024-03-01, resold 2026-01-20 -> IRS taxes line 24 in 2026; app FORM_8824_EARLIER_YEAR_NOTHING_TO_FILE.
- **Fix:** window from the later of `dateTransferred` / `dateReceived`; widen the gate wording (no field change).
- **Test:** taxYear 2026, related, transferred 2023-12-15, received 2024-03-01, disposed, no exception, basis 100,000, FMV received 300,000
  -> line 24 200,000 (Form 4797 line 5) + FORM_8824_RELATED_PARTY_DISPOSITION; control received 2023-12-20 -> nothing to file.
- **Owner decision needed:** no.

### D26-8824-2 - Business section 1043 sale (Part IV) printed on Form 4797 lines 5 / 17 instead of 2 / 11
- **Severity:** wrong form display (tax the same).
- **IRS:** `i8824.pdf p. 7` (2026): line 35 "Report ... on Form 4797, line 11 ... 'From Form 8824, line 35'"; line 36 for business property
  "on Form 4797, line 2 or line 11"; `f8824.pdf p. 2`.
- **Code:** `MS/Form8824Compute.java:959-960` stores lines 36 / 35 under SALE_GAIN / RECAPTURE; `form4797Amounts` (`:586-604`) ->
  FORM_4797_LINE5 / LINE17; `MS/Form4797Fields.java:112-113` prints lines 5 and 17.
- **Fix:** mark the 1043 entry; record line 2 / line 11 rows ("From Form 8824, line 36/35", column (g)) and print them there. Coordinate with
  the 4797 fix.
- **Test:** business 1043 sale, acquired 2020-01-10, sold 2026-02-01, price 100,000, basis 40,000, replacement 90,000 on 2026-03-01,
  recapture 5,000 -> lines 34 / 35 / 36 / 37 = 10,000 / 5,000 / 5,000 / 50,000; preview line 2 row 5,000 and line 11 row 5,000; lines 5 /
  17 blank; tax unchanged.
- **Owner decision needed:** no.

### D26-8824-3 - Like-kind exchanges help: stale section 1062 sentence and 2025 Form 4797 line numbers
- **Severity:** text only.
- **IRS:** `i8824.pdf p. 1` (2026): section 1062 "Effective for tax years beginning after July 4, 2025"; `p. 5`: "see the Form 4797
  instructions for line 28"; 2026 f4797 draft lines 28 / 29 / 30 / 31.
- **Code:** `us-tax-ui/src/app/data/like-kind-exchanges-help.ts:48-50` ("isn't available on a 2025 return"), `:130-133` (27b / 28a / 29a,
  "lines 27-29"), `:146` ("line 26"), header `:2-5` (2025).
- **Fix:** section 1062 available (Form 1062); lines 28 / 29b / 30a / 31a; header 2026.
- **Test:** served bundle check.
- **Owner decision needed:** no.

### D26-8824-4 - Lines 25a-25c blank when investment property is traded for a rental building
- **Severity:** wrong form display (no tax effect this year).
- **IRS:** `f8824.pdf p. 2` Note: "Complete lines 25a, 25b, and 25c if property received in the exchange is like-kind section 1250, 1245
  ... property"; `i8824.pdf p. 6`.
- **Code:** `MS/Form8824Compute.java:271` sets `line25a` only when the property **given up** was business use (`:130-132`).
- **Fix:** new yes/no `receivedIsDepreciableRealProperty` (default = the given-up use); print 25a when Yes.
- **Test:** investment land basis 50,000 for a rental building FMV 200,000, Yes -> line 25 = 25a = 50,000.
- **Owner decision needed:** yes. **Q:** Add a yes/no question "Will the property received be depreciated (a rental or business
  building)?" to the Like-kind exchanges screen so Form 8824 line 25a is printed when investment property is traded for a rental building?
  (yes/no)

## Form 6252

### D26-6252-1 - Typed Form 6252 line 12 not carried to the synthesized Form 4797
- **Severity:** wrong tax amount (rare).
- **IRS:** `IRS-Forms/2026/f6252.pdf p. 3`, line 12: "complete Form 4797, Part III. The ordinary income recapture is the amount on line 31
  of Form 4797. Enter it on line 12 of Form 6252 and also on line 13 of Form 4797" (2026 draft Form 4797: lines 33 / 14).
- **Code:** `MS/Form6252Compute.java:264-267` uses the typed `ordinaryRecaptureYearOfSale` on line 12 (changes lines 13 / 14 and gross
  profit), only advisory FORM_6252_RECAPTURE_DIFFERS (`:268-272`); `form4797For` (`:507-527`) never passes line 12 and sets 26a "0" for
  business_real (`:525`); Part III loop (`TRCS:2293-2352`) then recaptures 0 (real property) or min(gain, depreciation) (1245). Real
  property: the typed recapture leaves gross profit and is never reported; 1245: double-counted or lost.
- **Fix:** in `form4797For`, BUSINESS_REAL: set `partiiiLine26aPropertyASection1250AdditionalDepreciationAfter1975` to line 12 when > 0;
  BUSINESS_OTHER: use the figured min(gain, depreciation) on line 12, typed value only for the advisory ("figured amount used on both
  forms").
- **Test (`Form6252ComputeTest`):** business_real, acquired 2015-06-01, sold 2026-03-01, price 500,000, basis 300,000, depreciation 100,000,
  typed line 12 20,000, payments 100,000 -> Form 6252 lines 13 220,000 / 14 280,000 / 19 0.5600 / 26 56,000; Form 4797 line 28g 20,000 and
  Schedule 1 line 4 includes 20,000; unrecaptured 1250 this year 56,000.
- **Owner decision needed:** no.

### D26-6252-2 - Installment sales screen / help say "Form 4797 line 31" and cite 2025
- **Severity:** text only.
- **IRS:** 2026 f4797 draft p. 2 line 33 "...Enter here and on line 14", p. 1 line 16 "from Form 6252, line 25 or 36"; `i8824.pdf p. 5`
  (2026) uses line 16; the 2026 f6252 (final) still prints the old numbers.
- **Code:** `us-tax-ui/src/app/forms/form-installment-sales.component.ts:111` "(Form 4797 line 31)" (comments :63, :151);
  `us-tax-ui/src/app/data/installment-sales-help.ts:2-7` (2025 header), `:124`.
- **Fix:** "Form 4797 Part III" without a line number; header "Form 6252 (2026)".
- **Test:** served bundle has no "Form 4797 line 31".
- **Owner decision needed:** no.

## Form 4684

### D26-4684-1 - Qualified disaster loss still limited to the 2025 window
- **Severity:** wrong tax amount.
- **IRS:** `books/2026/i6251.pdf p. 1`: "P.L. 119-108, permanently extended the special rules for certain personal casualty losses
  attributable to major disasters. A net qualified disaster loss may be deducted in addition to the standard deduction";
  `books/2026/i1040gi.pdf p. 37`: "Qualified disaster loss refers to losses arising from certain disasters occurring in 2016 and subsequent
  years." The 2025 window is from `i4684.pdf p. 2-3` (2025 edition).
- **Code:** `TRCS:47308-47323` (`isQualifiedDisaster`) requires declared <= 2025-09-02, incident began <= 2025-07-04, ended <= 2025-08-03;
  `MS/Form4684SectionA.java:145-147, 162-166` never qualifies a Section D casualty; UI `us-tax-ui/src/app/forms/standard-deductions/sd-casualty.component.ts:118`,
  `:164-171`, `us-tax-ui/src/app/data/standard-deductions-help.ts:245-247`. A 2026 major disaster gets $100 / 10% AGI on Schedule A line
  16 instead of $500 / no 10% on line 17b; a non-itemizer gets nothing.
- **Fix:** keep the lower bounds (declared on/after 2020-01-01, incident on/after 2019-12-28) and the DR test, drop the upper bounds; let
  Section D qualify; UI label "a major disaster (DR-) declared on or after January 1, 2020" + getter + help. Re-check with the 2026 i4684.
- **Test:** DR-4999 declared 2026-04-10, incident 2026-04-01..05, basis 20,000, decline 30,000, MFJ, AGI 100,000, itemizing -> line 11 500,
  line 12 19,500, line 15 19,500 to Schedule A line 17b, line 18 0 (now 100 / 19,900 / line 17 10,000 / line 18 9,900).
- **Owner decision needed:** no.

### D26-4684-2 - Section D election checked against 2025 - always blocks a 2026 return
- **Severity:** blocks the return; the elected 2027 loss can't be deducted.
- **IRS:** `IRS-Forms/2026/f4684.pdf p. 4` Section D (loss elected into the year "immediately preceding the tax year the loss was
  sustained"); `i4684.pdf p. 4`.
- **Code:** `MS/Form4684SectionA.java:31-32` `TAX_YEAR = 2025`, passed at `:290` to `MS/Wave2FieldsW3b.java:471-497` -> blocking
  `FORM_4684_SECTION_D_DATE` unless the loss date is in 2026, while the UI only accepts 2027 (`sd-casualty.component.ts:64-65, 125-126`).
  `OwnerApprovedFieldsW3bTest.a2026DisasterCanBeElectedIntoThe2025Return` pins the 2025 constant.
- **Fix:** `taxYear` parameter on `Form4684SectionA.withGain`, remove `TAX_YEAR`; at `TRCS:3787` pass the context year as `:3676-3677`
  does; update the test to 2026 / 2027.
- **Test:** election on, federally declared, date 2027-03-02, tax year 2026 -> no flag; 2026-03-02 -> `FORM_4684_SECTION_D_DATE`; full
  compute: Section D line 53 shows 03/02/2027.
- **Owner decision needed:** no.

### D26-4684-3 - Preview ignores the state-declared answer on a further casualty
- **Severity:** wrong form display (tax and Schedule D gain right).
- **IRS:** `f4684.pdf p. 1` (2026): losses deductible only for a "federally declared or state-declared disaster"; line 14 / Worksheet 1-1
  (`i4684.pdf p. 9`).
- **Code:** `MS/StateDeclaredDisaster.java:19-50` marks state-declared casualties only in the Schedule A copy (`TRCS:4181`); the Schedule D
  gain path (`TRCS:3787`) and the preview (`TRCS:9298`) read the raw form -> box unchecked, line 14 capped, lines 16-18 = 0.
- **Fix:** apply `StateDeclaredDisaster.asDeclaredDisaster` in `Form4684SectionA.events` (or to the maps at `:3787` and `:9298`).
- **Test:** further casualty federal No / state Yes, basis 15,000, decline 15,000, AGI 50,000 -> preview line 12 14,900, line 14 14,900,
  line 17 5,000, line 18 9,900, box checked.
- **Owner decision needed:** no.

### D26-4684-4 - Fraudulent-scheme operator's name, TIN, address not asked or printed
- **Severity:** wrong form display.
- **IRS:** `i4684.pdf p. 10`, line 19: "you must enter the name, taxpayer identification number (if known), and address (if known) of the
  individual or entity that conducted the fraudulent arrangement"; `f4684.pdf p. 3` Section C Part II.
- **Code:** no inputs (`us-tax-be/src/main/java/com/ustax/entity/PfStandardDeductions.java:302-325`; `MS/Form4684SectionB.java:529-544`);
  `sectionc_part2_*` fields never filled.
- **Fix:** operator name / TIN / address / prior returns on the Theft from an investment questions (V### migration); print on Section B
  line 19 or Section C Part II via `Wave2FieldsW3b.putSectionC`.
- **Test:** safe-harbor theft 50,000, operator "Example Fund LLC", TIN 00-0000000 -> Section C Part II shows them.
- **Owner decision needed:** yes. **Q:** Add fields for the name, TIN and address of the person or entity that ran a fraudulent investment
  scheme (and Section C Part II's prior-return list) to the Theft from an investment questions? (yes/no)

### D26-4684-5 - Messages say a federally declared disaster is required (one says "2025")
- **Severity:** text only.
- **IRS:** `f4684.pdf p. 1` (2026); `i1040gi.pdf p. 7`.
- **Code:** `MS/ScheduleAComputations.java:1086-1089` (`SCHEDULE_A_INVESTMENT_THEFT_NOT_FOR_PROFIT`), `MS/MixedUseSplit.java:209-213`
  ("2025"), `us-tax-ui/src/app/data/business-casualties-help.ts:137`.
- **Fix:** "federally declared or State declared disaster"; tax year from context in `MixedUseSplit`.
- **Test:** advisory contains "State declared"; `MixedUseSplitTest` message contains "2026".
- **Owner decision needed:** no.

### D26-4684-6 - Personal part of a mixed-use business casualty has no state-declared answer
- **Severity:** wrong tax amount (low; workaround: enter the personal part on the deductions screen).
- **IRS:** `i4684.pdf p. 7` (personal part in Section A); `f4684.pdf p. 1` (2026).
- **Code:** `MS/MixedUseSplit.java:107-109, 115` disaster only with a FEMA number; `form-business-casualties.component.ts:108-111` asks only
  that.
- **Fix:** yes/no "State declared disaster?" on a partly personal Business casualties row, copied to `casualtyEventIsStateDeclaredDisaster`
  in `personalEvent`.
- **Test:** 60% business, casualty 2026-05-01, basis 10,000, value 10,000 -> 0, state Yes, AGI 30,000 -> personal part 4,000 - 100 =
  3,900; line 18 900 to Schedule A line 16 (now 0).
- **Owner decision needed:** yes. **Q:** Add a "State declared disaster?" yes/no to a Business casualties and thefts property used partly
  personally, so its personal part counts as a declared-disaster loss in 2026? (yes/no)

## Form 1099-S

### D26-1099-s-1 - Separate returns: a joint sale on one Form 1099-S
- **Severity:** wrong tax amount (MFS only): one spouse's share omitted, the other's overstated.
- **IRS:** `books/2026/i1099s.pdf p. 3`: "If the transferors were spouses who held the property as joint tenants, tenants by the entirety,
  tenants in common, or as community property, treat them as a single transferor. Only one Form 1099-S showing either spouse as the
  transferor is required."
- **Code:** `ownEntries(uid, "1099-s")` (`TRCS:3835`; `MS/ReturnStatementOwners.java:53`) drops the 1099-S naming the other spouse on an
  MFS return; this spouse's disposition row has no statement -> `PROPERTY_SALE_WITHOUT_1099S_PROCEEDS`, row held back (`TRCS:24224-24232`;
  an override leaves the sale off Schedule D). The named spouse's row uses 100% of box 2a (`TRCS:24219-24223`); no ownership share.
- **Fix:** "Your share of this sale (%)" on the disposition row (`us-tax-ui/src/app/utils/capital-gain-loss-screen.ts:147-182`, V
  migration); on MFS with no own match, match the other spouse's 1099-S (`ReturnStatementOwners.applyBeforeSplit`) and use box 2a (and
  box 4) x share; the named spouse applies the share too. (Without a field: 50% each - weaker.)
- **Test:** MFS, 1099-S transferor = spouse A, box 2a 400,000; B's row (investment land, basis 150,000, share 50%) -> B's Form 8949 (d)
  200,000, (e) 75,000; A's row 50% -> (d) 200,000.
- **Owner decision needed:** yes. **Q:** On a married-filing-separately return, may we add a "your share of this sale (%)" field to the Home
  and land sales (Form 1099-S) rows, so a jointly sold property reported on one spouse's Form 1099-S can be split between the two returns?
  (yes/no)

## Form 3921

### D26-3921-1 - AMT basis figured for shares exercised and sold in the same year
- **Severity:** wrong tax amount (AMT).
- **IRS:** `books/2026/i6251.pdf p. 4` (2026 draft): "If you acquired stock by exercising an ISO and you disposed of that stock in the same
  year, the tax treatment under the regular tax and the AMT is the same, and no adjustment is required."
- **Code:** `MS/IsoAmtBasis.java:24-55` returns shares x box 4 for any picked Form 3921; `TRCS:5082-5111` makes a line 2k adjustment even
  when box 2's year is 2026 or `disqualifyingDispositionSameYear` is set.
- **Fix:** `IsoAmtBasis.figure` returns null when the exercise year (`TaxReturnComputeService.yearOf(dateOptionExercised)`) = tax year or
  the checkbox is set; advisory "same-year sale: no AMT adjustment".
- **Test:** Form 3921 exercised 2026-03-01, box 3 10 / box 4 25 / box 5 100, checkbox set; 1099-B proceeds 3,000, basis 1,000, picked ->
  line 2i 0, line 2k 0 (now (1,500)).
- **Owner decision needed:** no.

### D26-3921-2 - Line 2k ignores the filer's Form 8949 basis correction on the ISO sale
- **Severity:** wrong tax amount (AMT).
- **IRS:** `i6251.pdf p. 4`, line 2k: refigure the gain using the AMT basis against the regular gain on the return (Form 8949 incl. column
  (g), code B).
- **Code:** `TRCS:5097` isoDelta = `costOrOtherBasisAmount` (box 1e) - AMT basis; the 1099-B's `correctionAmount` (column (g),
  `MS/CapitalStatementCharacter.java:78-79`) is in Schedule D line 16 but not in this regular basis. Example: exercised 12/2025 (10 / 25 /
  100), sold 3/2026 for 3,000, 1099-B basis 1,000, correction (1,500) code B -> regular gain 500, AMT gain 500, line 2k should be 0; app
  (1,500).
- **Fix:** isoDelta = (box 1e - correctionAmount) - AMT basis.
- **Test:** the example -> Form 6251 line 2k 0.
- **Owner decision needed:** no.

### D26-3921-3 - Same-year sale of part of the shares; stale advisory
- **Severity:** wrong tax amount (AMT, line 2i overstated).
- **IRS:** `i6251.pdf p. 4`: no adjustment for stock disposed of in the same year - the rest still counts.
- **Code:** `TRCS:34116-34118` drops the whole statement with the checkbox; otherwise all of box 5 (`TRCS:34138-34146`);
  `AMT_ISO_EXERCISE_ADJUSTMENT_APPLIED` (`TRCS:34150-34157`) does not point to the checkbox.
- **Fix (no field):** when a Capital gain/loss form picks this Form 3921 (`isoForm3921EntryId`) and its exercise year is the tax year, line
  2i uses box 5 - `isoSharesSoldCount` (blank = all -> 0); message names the checkbox and the pick.
- **Test:** 2026 exercise 10 / 25 / 100, pick with 40 shares sold -> line 2i 900.
- **Owner decision needed:** no.

### D26-3921-4 - Restricted ISO stock, amount paid for the option, 30-day election (not supported)
- **Severity:** wrong tax amount when it applies (rare, low).
- **IRS:** `i6251.pdf p. 4`: FMV "when your rights ... first become transferable or ... no longer subject to a substantial risk of
  forfeiture"; amount paid "including any amount you paid for the ISO"; the 30-day election.
- **Code:** box 4 and box 3 only (`TRCS:34138-34146`).
- **Fix:** help text on the Form 3921 screen; no field.
- **Owner decision needed:** no.

## Form 3922

No finding: no compute reads it, and the IRS has no line for it in the year of transfer (`IRS-Forms/2026/f3922.pdf p. 3`).

---

## Not settled from the IRS texts

- 2026 Instructions for Forms 4797 and 4684 are not published (2025 editions used): line 27 QPP recapture, livestock with depreciation
  vs new lines 7 / 18, line 1a and section 1244 limits; the 2026 qualified-disaster window after P.L. 119-108; what counts as a state
  declaration.
- Form 6252 (2026 final) still cites the 2025 Form 4797 line numbers, while the 2026 Form 4797 draft and i8824 (final) use the new ones.
- Section 453A interest rate (code 7% for December 2026, `MS/Form6252Compute.java:40-47`) and whether 25% applies to unrecaptured 1250
  gain in the deferred-tax figure: Pub. 537 not in the sources.
- MFS split of a loss on jointly owned property (Pubs. 504 / 547 not in the sources).
- Out of scope noted by the 4684 analysis: `pdfs/2026/f4684_field_map_semantic.csv` still names the line 33 field `..._from_form_4797_line32`.
