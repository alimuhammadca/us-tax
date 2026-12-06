# Findings - step 28 part B: Schedule 1 lines 4-7 (Schedule E, Schedule F, Forms 4835 / 8582 / 6198, K-1 mappings)

Analysis step (parallel, read-only), 2026-12-06. Code line numbers as of that date. `TRCS` =
`us-tax-be/src/main/java/com/ustax/microservices/TaxReturnComputeService.java`; `MS` = `us-tax-be/src/main/java/com/ustax/microservices/`.
Sources are the 2026 IRS texts in `C:/us-tax/docs/books/2026/` and `docs/IRS-Forms/2026/` (page = PDF page).

Docs written: `lines_2026/forms/{schedule-e,8582,6198,4835}.md` (+ `schedule-f.md`), the same in `knowledge_2026/forms/` and
`flowcharts_2026/forms/` (+ `.drawio`), `mappings_2026/schedule-k1-1065.md`, `schedule-k1-1065-slot-map-correct.md`,
`schedule-k1-1120s.md`, `schedule-k1-1041.md`.

Checked with no deviation: Schedule 1 line 7 (unemployment: 1099-G box 1 seeded, same-year repayment netted with the line 7 box and
amount, earlier-year repayment over $3,000 to Schedule A / credit, governmental UC contributions, community property - `MS/Schedule1Computations.java:452-479`,
`MS/Schedule1StatementDefaults.java:31-62`, `MS/Wave2FieldsW2.java:44-80`; `i1040gi.pdf` Schedule 1 line 7 p. 93); Schedule 1 line 4
check boxes 4797 / 4684 (UI `form-tax-return-schedule1.component.ts:323-325`; Form 4797 itself is another step's file); Schedule 1 line 5
(`MS/Schedule1Computations.java:399-406`); Schedule E line 13a / Form 4835 line 19b / Schedule F line 21b vehicle loan (V640 / V643);
the 2026 mileage, $2,000 line A threshold and section 179 limits.

---

## D26-8582-1 - Form 8582 line 6 MAGI: allowance figured on an estimate

- **Severity:** wrong tax amount (over-deduction).
- **IRS:** `docs/books/2026/i8582.pdf` p. 11, Line 6: "To figure MAGI, combine all the amounts used to figure adjusted gross income
  (AGI), except don't take into account: Any passive activity loss as defined in section 469(d)(1), Any rental real estate loss allowed
  to real estate professionals ..."; `f8582.pdf` p. 1 lines 6-8.
- **Code now:** the first pass uses an estimate - W-2 wages + Form 1040 lines 2b, 3b, 4b, 5b, 7a only (`TRCS:4573-4579`). The full MAGI
  is figured only when `rentalScheduleE.netIncome < 0` or a passive carryover remains (`TRCS:8702-8712`), and
  `RentalAllowanceMagi.full` adds back only a **negative** Schedule E net (`MS/RentalAllowanceMagi.java:61`). So (a) a passive rental
  loss fully covered by the allowance while other Schedule E income (portfolio royalty, a professional's rental) keeps the net positive,
  and (b) a Form 4835 farm rental loss (line 40 - kept out of `netIncome`, `TRCS:30278-30284`) never trigger the full figure and, when
  they do, are not added back. Schedule C / F, K-1 box 1 income, line 8 income are missing from the estimate.
- **Fix:** in `RentalAllowanceMagi.full`, replace the "negative Schedule E net" add-back with: + Form 8582 line 9 actually used
  (`s469.allowanceUsed()`, exposed on `RentalScheduleEResult`, e.g. a new field `specialAllowanceUsed`) + the nonpassive real estate
  professional rental losses (negative part of the nonpassive professional rental net) ; and at `TRCS:8702` trigger the full-MAGI check
  whenever the allowance was used (`specialAllowanceUsed > 0`) or a passive carryover exists (not on the sign of `netIncome`).
  `changesAllowance` stays.
- **Test:** single, W-2 $95,000; royalty property (no material participation) royalties $40,000, no expenses; rental (active
  participation) loss $20,000. Expected: Form 8582 line 6 $135,000, line 8 / 9 $7,500, carryforward $12,500, Schedule 1 line 5
  $32,500, AGI $127,500 (app now: line 6 $95,000, $20,000 allowed, AGI $115,000). Second test: farm rental only (active), Form 4835 loss
  $20,000, Schedule C profit $200,000, no W-2 -> line 6 $200,000 (less half SE tax deduction), line 9 $0, loss carried.
- **Owner decision needed:** no.

## D26-8582-2 - Form 8582 line 6 printed as the estimate

- **Severity:** wrong form display.
- **IRS:** `f8582.pdf` p. 1 line 6 "Enter modified adjusted gross income".
- **Code now:** when the full MAGI does not change the allowance (`RentalAllowanceMagi.changesAllowance` false, `TRCS:8708`), no re-run;
  `form8582.line6ModifiedAgi` stays the estimate (`TRCS:30240-30247`).
- **Fix:** after `full` is figured, always set `form8582.setLine6ModifiedAgi(full)` and refigure lines 7-8 for the printout (amounts
  unchanged by definition), or re-run on any difference.
- **Test:** W-2 $30,000, Schedule C profit $60,000, rental loss $10,000 (active): line 6 printed $90,000 less half SE tax (not $30,000);
  line 9 $10,000.
- **Owner decision needed:** no.

## D26-8582-3 - 2026 choice to treat the SE-tax deduction as a passive deduction

- **Severity:** not supported (the default - not choosing - is what the app does).
- **IRS:** `i8582.pdf` p. 1 What's New and p. 8: "you may choose whether to treat the deduction as a passive activity deduction".
- **Code now:** not offered (already `outstanding.md` item 58, "NEEDS THE OWNER").
- **Owner decision needed:** yes (existing). Question: "Add a yes/no election (and amount per passive activity) to treat the deductible
  part of SE tax from a passive activity as a passive activity deduction on Form 8582?"

## D26-sch-e-1 - Schedule E line 28 column (b) "P" / "S" goes to the column (c) checkbox key

- **Severity:** wrong form display.
- **IRS:** `f1040se.pdf` p. 2 line 28 "(b) Enter P for partnership; S for S corporation"; `(c) Check if foreign partnership`.
- **Code now:** `MS/ScheduleEParts.java:414` writes `r.ps` to `line28_row_x_partnership_p_or_s_corp_s`, which in
  `pdfs/2026/f1040se_field_map_semantic.csv` / `us-tax-ui/public/irs/f1040se_elements.json` is the **checkbox** at x 345 (column (c));
  the column (b) text box (x 267-323, maxlen 1) is named `line28_row_x_foreign_partnership`. The preview checks a box only for `true`,
  so column (b) prints blank.
- **Fix:** write the letter to `x + "foreign_partnership"` (the column (b) box) in `ScheduleEParts.parts`; leave the checkbox unset (no
  foreign-partnership input). Alternative: swap the two names in the CSV / elements JSON (asset change).
- **Test:** K-1 (1065) nonpassive box 1 $5,000 -> `scheduleEDetail.fields.line28_row_a_foreign_partnership == "P"`, no
  `line28_row_a_partnership_p_or_s_corp_s`; a 1120-S K-1 -> "S".
- **Owner decision needed:** no (fills an existing box).

## D26-sch-e-2 - Schedule E line 27, PYA rows and columns (e) / (f) never filled

- **Severity:** wrong form display.
- **IRS:** `i1040se.pdf` p. 12 Line 27: prior-year losses now allowed after the basis or at-risk rules - "Enter your total prior-year
  unallowed losses that are now deductible on a separate line in column (i) of line 28. Do not combine these losses with, or net them
  against, any current-year amounts ... Enter 'PYA' in column (a)"; p. 10 column (e) (S corporation loss, distribution ... attach Form
  7203) and column (f) (any amount not at risk - attach Form 6198); `f1040se.pdf` p. 2 line 27 Yes / No.
- **Code now:** `ScheduleEParts.rows/parts` (`:311-456`) make one row per K-1; the per-K-1 at-risk carryover is joined to box 1
  (`MS/K1TypedCarryovers.java`, `TRCS:4596`) and a basis-limited prior loss released by `PartnershipBasisLimit` is inside the row;
  `line27_*`, `line28_row_x_basis_computation_required`, `line28_row_x_amount_not_at_risk` are never put.
- **Fix:** in `ScheduleEParts`, (1) when a K-1's released prior-year at-risk / basis loss is known (`K1TypedCarryovers` /
  `PartnershipBasisLimit` released amount, carried on the K-1 copy), take it out of the K-1 row and add a row "PYA - <name>" in column
  (i); (2) set line 27 Yes when any PYA or UPE row exists (No when Part II has rows and none); (3) tick column (e) for an S corporation row
  with a loss (or box 16 code D distribution), and column (f) when the K-1 was at-risk limited (`K1AtRisk` note) or has a nonzero
  amount-at-risk entry.
- **Test:** K-1 (1065) box 1 loss $4,000, prior at-risk loss $3,000 typed, amount at risk $10,000 -> row A column (i) (4,000), row "PYA"
  column (i) (3,000), line 27 Yes, row A column (f) checked; line 32 (7,000) unchanged.
- **Owner decision needed:** no.

## D26-sch-e-3 - Schedule E line 21 printed before Form 6198

- **Severity:** wrong form display (Schedule 1 line 5 is right).
- **IRS:** `i1040se.pdf` p. 9 Line 21: "use Form 6198 to determine the amount of your deductible loss. Enter that amount in the
  appropriate column of Schedule E, line 21. In the space to the left of line 21, enter 'Form 6198.'"; `f1040se.pdf` p. 2 line 25 "Add
  royalty losses from line 21".
- **Code now:** `SchedulePropertyLine.incomeLossBeforeLimit` = raw net (`TRCS:29747-29756`) is printed on line 21
  (`ScheduleEParts.java:262`); royalty line 25 uses it (`:247`), so an at-risk-limited royalty makes lines 24 + 25 differ from line 26.
- **Fix:** print `deductibleLoss` (the at-risk-capped net, before the prior-year release) on line 21 when the cap bound, and use it for a
  royalty's line 25; if a "line21 left text" field exists, write "Form 6198".
- **Test:** royalty property royalties $2,000, expenses $10,000, amount at risk $5,000 -> line 21 (5,000), line 25 (5,000), line 26
  (5,000).
- **Owner decision needed:** no.

## D26-sch-e-4 - NIL royalties not mentioned

- **Severity:** text only.
- **IRS:** `i1040se.pdf` p. 7 Line 4: royalties from "name, image, and likeness (NIL) rights" when NIL income is royalty income that is
  not self-employment income; NIL business income goes on Schedule C.
- **Code now:** royalty kinds "Book, music, copyright, patent or other intellectual property" (`us-tax-ui/src/app/forms/form-rental-income.component.ts:110`).
- **Fix:** label "... patent, NIL (name, image, likeness) or other intellectual property" and a help sentence on NIL (Schedule C when
  it is business income).
- **Owner decision needed:** no.

## D26-6198-1 - Form 6198 leaves out the prior-year at-risk loss; none produced when only it is limited

- **Severity:** wrong form display (amounts right).
- **IRS:** `i6198.pdf` p. 2 Part I "Including Prior Year Nondeductible Amounts" - other than partners, "include those amounts on the
  appropriate form or schedule of your current year tax return before starting Part I"; line 1 includes prior-year at-risk deductions;
  p. 1 Who must file.
- **Code now:** `atRiskLimitedRawLoss` grows only when this year's loss alone exceeds the amount at risk (`TRCS:29736`, farm
  `:29975`); the released / carried prior loss (`TRCS:29766-29773`) is not part of it; `buildAtRiskForm6198` returns null for a zero raw
  loss (`TRCS:30342`).
- **Fix:** accumulate per limited activity the raw loss **plus** its prior-year at-risk carryover (and add activities where only the
  carryover was limited, i.e. `pPriorAtRisk > released`); note them with `AttachedStatementAdvisories.note`.
- **Test:** rental loss $6,000, prior at-risk loss $7,000, amount at risk $10,000 -> Form 6198 line 1 / 5 (13,000), line 10b / 20 10,000,
  line 21 (10,000); carryover $3,000 (unchanged).
- **Owner decision needed:** no.

## D26-6198-2 - Mixed rental and business at-risk limits: preview shows rental totals only

- **Severity:** wrong form display (low).
- **Code now:** `TRCS:9115-9133` - the rental Form 6198 owns the slot; Schedule C / F / K-1 limited losses are left out of its figures
  while the description says "See attached statement" for all (`MS/AttachedStatementAdvisories.java:91-120`).
- **Fix:** when both exist, build the preview from the sum of all limited activities (rental + C / F / K-1), keeping the advisory.
- **Test:** rental loss $8,000 at risk $5,000 and Schedule C loss $6,000 at risk $2,000 -> line 5 (14,000), line 20 7,000, line 21 (7,000).
- **Owner decision needed:** no.

## D26-4835-1 - Form 4835 line 32 prints a loss / the net before prior passive losses

- **Severity:** wrong form display.
- **IRS:** `i4835.pdf` p. 2-3 Line 32: "If line 31 is more than line 7, don't enter your loss on line 32"; with prior-year unallowed losses
  "If there is a net loss after applying the prior-year unallowed loss against the net farm rental income, enter zero on line 32 and enter
  the net loss on line 34c ... entering 'PAL' on the dotted line".
- **Code now:** `MS/Form4835FormFields.java:106` puts the net on `part_ii_on_schedule_e_form_1040_line_40` (line 32) always.
- **Fix:** put line 32 only when net > 0; when the farm rental has `priorYearSuspendedPassiveLoss` and net > 0, put line 32 = max(0, net -
  prior allowed) and, when that leaves a loss, 0 on line 32 and the allowed loss on 34c (the existing `deductible()` share). No "PAL" field
  exists in the elements JSON - skip the text.
- **Test:** farm rental gross $10,000, expenses $14,000 -> line 32 blank, 34c (4,000) (all allowed, MAGI $80,000).
- **Owner decision needed:** no.

## D26-k1-1065-1 / D26-k1-1120s-1 - Gambling code K of an entity in the gambling business

- **Severity:** wrong form display / possible wrong tax (losses on Schedule A instead of Schedule E for a non-itemizer).
- **IRS:** `i1065sk1.pdf` p. 17 Code K: "If the partnership was engaged in the trade or business of gambling, (a) report gambling winnings
  in column (k) of Schedule E (Form 1040), line 28; and (b) deduct allowable gambling losses in column (i)"; `i1120ssk.pdf` p. 9 same;
  `i1040se.pdf` p. 12 (90% limit, to the extent of winnings).
- **Code now:** `MS/K1CodedItems.java:116-117, 156, 242` - gains always Schedule 1 line 8b, losses Schedule A line 17a.
- **Fix:** a yes/no on the K-1 screens "Was the partnership / corporation in the trade or business of gambling?"; Yes -> code K gains to the
  K-1's nonpassive (or passive) Schedule E row, losses (90%, limited to all gambling winnings) to column (i).
- **Owner decision needed:** yes. Question: "Add a K-1 question 'Was the partnership (S corporation) engaged in the trade or business of
  gambling?' so code K goes to Schedule E line 28 instead of Schedule 1 line 8b / Schedule A?"

## D26-k1-1065-2 - Partner's basis: box 19 codes F and G not subtracted

- **Severity:** wrong tax amount (loss over basis allowed; rare).
- **IRS:** `i1065sk1.pdf` p. 25-27 Box 19 (2026: codes A-G; F and G = distributions of marketable securities / property for services);
  basis worksheet: decrease by distributions.
- **Code now:** `MS/PartnershipBasisRoll.java:54` `distributions = coded(BOX19, "A") + coded(BOX19, "C")`.
- **Fix:** add codes F and G (code D is the liability decrease already in item K; B is section 737 basis info, leave out).
- **Test:** starting basis $10,000, box 1 loss $12,000, box 19 code F $3,000 -> basis before losses $7,000, loss allowed $7,000, $5,000
  carried (now $10,000 / $2,000).
- **Owner decision needed:** no.

## D26-k1-1065-3 / D26-k1-1120s-3 - Distributions over basis not treated as gain

- **Severity:** wrong tax amount (missing capital gain; rare). Not supported.
- **IRS:** `i1065sk1.pdf` p. 25 Box 19 code A "Gain"; `i1120ssk.pdf` p. 15 box 16 code D (excess over stock basis is gain).
- **Code now:** basis floored at zero (`PartnershipBasisRoll.java:57`, `SCorpBasisLimit`); no gain.
- **Fix:** when distributions exceed basis before them, add the excess as a capital gain (Form 8949 Part II box F / Schedule D) with an
  advisory to confirm the holding period; for an S corporation use the typed stock basis.
- **Owner decision needed:** no (no new field) - but needs a holding-period default; flag for the owner if a field is wanted.

## D26-k1-1120s-2 - S corporation basis advisory names 2025 / 2026

- **Severity:** text only.
- **Code now:** `MS/SCorpBasisLimit.java:30-33` "is not deductible in 2025; it carries to 2026".
- **Fix:** use `ReferenceData.computeYear()` and +1. **Test:** the flag text contains "2026" and "2027" for a 2026 return.
- **Owner decision needed:** no.

## D26-sch-f-1 ... D26-sch-f-5 - Schedule F (details in `knowledge_2026/forms/schedule-f.md` sections 1, 4, 8)

- **D26-sch-f-1** (wrong tax amount) - the person-level 25% conservation limit (`MS/ConservationLimit.begin`, `TRCS:4697-4701`) is set
  from the farm rows before the statement fill (`TRCS:4892`), so Forms 1099-G / 1099-MISC / 1099-A / 1099-PATR amounts and the
  "taxable = total" fallbacks are missing from gross income from farming (`i1040sf.pdf p. 7` line 12; limit too low). Fix: call
  `ConservationLimit.begin` after the statement fill (or pass the filled rows). Test: farm with only Form 1099-G box 7 $40,000 income,
  conservation expenses $15,000 -> line 12 $10,000 (25%), $5,000 carried. Owner decision: no.
- **D26-sch-f-2** (wrong tax amount, low) - that gross income leaves out gains from sales of raised draft / breeding / dairy livestock
  (Pub. 225 (2025) p. 32). Fix: add the Form 4797 livestock gains of the farm to the `ConservationLimit` base. Owner decision: no.
- **D26-sch-f-3** (form display) - the preview prints line 34 before the at-risk and passive limits, no "PAL" (`TRCS:26353`;
  `i1040sf.pdf p. 11`); Schedule 1 line 6 correct. Fix: print the limited amount on line 34 (as line 36 / Form 8582 allow). Owner: no.
- **D26-sch-f-4** (text) - advisories hard-code 2024 / 2025 / 2026 (`MS/ScheduleFIncomeFill.java:138-148`,
  `MS/ConservationLimit.java:114-121`, `MS/FarmWeatherLivestock.java:80-88`, `MS/PassiveBusinessLimit.java:101-106`). Fix: years from
  `ReferenceData.computeYear()`. Owner: no.
- **D26-sch-f-5** (text) - line F question / help say "$600 or more" (farm screen, UI line ~135); 2026 is $2,000 (`i1040sf.pdf p. 1, 4`).
  Owner: no.

## Could not settle from the IRS texts

- Pub. 527 (vacation-home expense order; whether vehicle-loan / other interest are "tier 1") and Pub. 925 (recapture, grouping) are not in
  the sources - left as the code has them.
- Form 6198 has no 2026 edition (Rev. November 2025 used); Schedule E, Form 8582, Form 4835, K-1 1120-S / 1041 instructions are 2026 drafts.
