# Findings - step 28a (Form 1040 line 8, part A: Schedule 1 lines 1, 2a / 2b, 3; Schedule C, Schedule SE, Forms 4562, 8829; mappings 1099-NEC / K / MISC / G)

Analysis only (parallel step, 2026-12-06). No code was changed. Paths relative to `C:/us-tax`. `TRCS` =
`us-tax-be/src/main/java/com/ustax/microservices/TaxReturnComputeService.java`; `MS` = `us-tax-be/src/main/java/com/ustax/microservices/`.
Line numbers as of 2026-12-06.

Files written: `lines_2026/8.md`, `knowledge_2026/8.md`, `flowcharts_2026/8.md` (+ .drawio); `forms/schedule-c.md`, `forms/schedule-se.md`,
`forms/4562.md`, `forms/8829.md` in `lines_2026`, `knowledge_2026`, `flowcharts_2026` (+ .drawio); `mappings_2026/1099-nec.md`,
`1099-k.md`, `1099-misc.md`, `1099-g.md`.

Summary: 21 findings. Wrong tax amount: D26-sch-c-1, D26-sch-c-2, D26-8-1, D26-8-3, D26-1099misc-1, D26-1099g-1, D26-4562-3, D26-8829-1,
D26-8829-2, D26-8829-3, D26-8829-5, D26-8829-6. Form display: D26-8829-4. Text only: D26-sch-c-3, D26-sch-se-1, D26-8-2, D26-4562-2,
D26-8829-7, D26-8829-8. Owner decisions: D26-1099misc-1, D26-1099g-1, D26-4562-4, D26-8829-2, D26-8829-5, D26-8829-6 (D26-4562-1 already
decided 2026-12-05).

---

## D26-sch-c-1 - Form 8990 section 163(j) disallowance reaches Schedule 1 line 3 only, not Schedule C lines 16 / 31, Schedule SE or QBI

- Severity: wrong tax amount (SE tax too low, QBI deduction too low, printed Schedule C line 31 does not add to Schedule 1 line 3). Rare:
  only a Schedule C filer that is not a small business taxpayer (Form 8990 required).
- IRS: `docs/books/2026/i1040sc.pdf p. 8`: "If you must file Form 8990, figure the limit on your business interest expenses on Form 8990
  before completing lines 16a, 16b, and 16c. Follow the instructions under How to report, later, but report the reduced interest on lines
  16a, 16b, and 16c." `p. 14`: "Individuals. Enter your net profit or loss on line 31 and include it on Schedule 1 (Form 1040), line 3.
  Also, include your net profit or loss on Schedule SE (Form 1040), line 2."
- Code: `MS/Schedule1Computations.java:388-394` adds `form8990InterestIncomeAdjustment` to line 3 only. Form 8990 is figured at
  `TRCS:5402-5459`, after `computeScheduleSE` (`TRCS:5013`) and after `computeScheduleC` built `netForSe`, the QBI components and the
  attached Schedule C copy (`AttachedFormsBuilder.noteScheduleC`, `TRCS:25802`).
- Fix: after Form 8990 is known, distribute the signed adjustment to the businesses (and farms) in proportion to their line 16a-16c
  interest; reduce each business's printed lines 16a / 16b / 16c and line 31 (ScheduleCFormFields), add the share to `netForSe` and the
  QBI component, then re-run Schedule SE (or move the Form 8990 pass before Schedule SE using the two-pass mechanism already in
  `Form8990TwoPass`). Put the logic in a helper (e.g. `Section163jBusinessShare`), not in TRCS (constant pool). Same for Schedule F
  line 21 (check with part B).
- Test: one Schedule C, gross receipts $40,000,000 (not a small business), interest 16c $3,000,000, ATI such that Form 8990 allows
  $1,000,000 -> Schedule C line 16c printed $1,000,000, line 31 up by $2,000,000, Schedule SE line 2 = line 31, Schedule 1 line 3 =
  sum of line 31s (no separate adjustment).
- Owner decision needed: no.

## D26-sch-c-2 - Form 8990 line 1 leaves out Schedule C line 16b vehicle loan interest

- Severity: wrong tax amount (rare: Form 8990 filers with business vehicle loans).
- IRS: `i1040sc.pdf p. 8` - line 16b is business interest ("interest paid or accrued on debt incurred to purchase a vehicle that is used in
  your trade or business"); the Form 8990 limit applies to "lines 16a, 16b, and 16c".
- Code: `TRCS:9483-9491` `sumActivityInterest8990` reads `interestMortgage`, `vehicleLoanInterest`, `interestOther` of each business row;
  a Schedule C row has no `vehicleLoanInterest` (line 16b is figured from `vehicles[].carLoanInterest` x business share in
  `scheduleCVehicleLoanInterest`, `TRCS:27295-27319`).
- Fix: for business rows add the same business share (call a static version of `scheduleCVehicleLoanInterest` without flags, or record
  the per-business figure in `BizIntermediate.scheduleCFigures[6]` and sum it).
- Test: Form 8990 filer, Schedule C 16c $10,000 + one vehicle loan interest $3,000 with 6,000 / 10,000 business miles -> Form 8990 line 1
  = $11,800.
- Owner decision needed: no.

## D26-sch-c-3 - Business income screen / help: $600 threshold and line 16b / 16c labels (2026)

- Severity: text only.
- IRS: `i1040sc.pdf p. 1, p. 5`: "For 2026, the information reporting threshold for certain payments reported on Forms 1099 increased
  from $600 to $2,000"; `p. 7`: "You must file Form 1099-NEC to report contract labor payments of $2,000 or more"; `p. 8`: line 16a "If you
  did not receive a Form 1098, enter the interest on line 16c"; "Line 16c. Enter any business-related interest not listed on line 16a or
  16b"; `p. 6`: line 6 includes "Credit for federal tax paid on fuels claimed on your 2025 Form 1040 or 1040-SR".
- Code: `us-tax-ui/src/app/forms/form-business-income.component.ts:118` ("for example $600 or more to a contractor");
  `us-tax-ui/src/app/data/business-income-help.ts:103` and `:153` ($600), `:163` ("Without a Form 1098, use line 16b"), `:164`
  (`interestOther` labelled '16b'), `:145` (line 6 list without the federal fuel credit).
- Fix: $2,000 in all three places; 16b -> 16c for `interestOther` and the 16a sentence; add the federal fuel tax credit claimed on the
  2025 return to the line 6 help.
- Test: UI unit / e2e text check on the Business income screen (label "Other interest (16c)", question text with $2,000).
- Owner decision needed: no.

## D26-sch-se-1 - Self-employment tax options help and javadoc name 2025

- Severity: text only.
- IRS: `docs/books/2026/i1040sse.pdf p. 1` (2026 instructions; wage base $184,500), `p. 2` (the 30 agreement countries).
- Code: `us-tax-ui/src/app/data/se-tax-options-help.ts:2` ("2025 Instructions for Schedule SE"), `:22` and `:94` ("a 2025 agreement");
  `TRCS:27796` javadoc "$176,100".
- Fix: change to 2026 / the current text (use TAX_YEAR in the UI string); javadoc $184,500.
- Test: none needed (grep check).
- Owner decision needed: no.

## D26-8-1 - Line 1: Pub. 525 exceptions 2-9 are not detected

- Severity: wrong tax amount in those cases (the worksheet result is used where the IRS sends the filer to Pub. 525).
- IRS: `docs/books/2026/i1040gi.pdf p. 92-93`: "See Itemized Deduction Recoveries in Pub. 525 instead of using the State and Local Income
  Tax Refund Worksheet ... if any of the following applies" - 2 refund of a non-income tax, 3 tax zero because of the 0% rate, 4 refund
  more than income tax deduction minus sales tax, 5 last 2025 estimate paid in 2026, 6 AMT in 2025, 7 credits more than 2025 line 18, 8
  could be claimed as a dependent in 2025, 9 refund from a joint state return and not filing jointly with the same person in 2026.
- Code: `TRCS:3486-3515` runs `computeStateLocalRefundTaxablePortion` whenever the itemizing answer exists; only exception 1 is handled
  (`MS/LowIrsFixesChunk1.java:650-670`).
- Fix: in a helper, raise a non-blocking advisory `STATE_REFUND_PUB525_EXCEPTION` (worksheet still used, user may type the Pub. 525
  figure in `taxableStateLocalRefundsLine1`) when data the app has shows an exception: prior-year AMT > 0 (`Form8801PriorYearLines` /
  prior-year Form 1040 data), prior-year filing status MFJ and this year not MFJ (exception 9), prior-year tax zero with taxable income > 0
  (exception 3), the filer was a dependent last year (prior-year data if present). Otherwise one general advisory listing the exceptions
  whenever the worksheet runs.
- Test: prior-year status MFJ, 2026 single, 1099-G box 2 $1,000 itemized last year -> advisory present, line 1 unchanged.
- Owner decision needed: no (advisory only). If a new prior-year question is wanted instead: yes - "Ask the nine Pub. 525 exception
  questions on Refund and amount owed (new fields)?"

## D26-8-2 - Line 1 "verify the tax benefit rule" advisory: stale $10,000 and fires on the app's own worksheet

- Severity: text only.
- IRS: 2025 SALT limit "$40,000 ($20,000 if married filing separately)" (`docs/books/2026/i1040sca.pdf p. 1`, 2025 edition); worksheet
  `i1040gi.pdf p. 94`.
- Code: `MS/Schedule1Computations.java:354-368` - text "if your 2025 SALT deduction was capped at $10,000"; condition fires on
  `imported1099GLine1TaxableRefunds`, which the worksheet itself writes (`TRCS:3508`).
- Fix: fire only for a typed `taxableStateLocalRefundsLine1` or when the worksheet did not run (unanswered, already flagged by
  `STATE_REFUND_PRIOR_YEAR_ITEMIZING_UNANSWERED`); reword the limit as "the 2025 limit ($40,000, $20,000 MFS, less at higher income)".
- Test: worksheet answered Yes, refund $1,500 taxable $1,500 -> no `OTHER_INCOME_LINE1_VERIFY_TAX_BENEFIT_RULE_TAXPAYER`.
- Owner decision needed: no.

## D26-8-3 - Refund worksheet line 6 never counts the spouse's boxes on a 2025 MFS return

- Severity: wrong tax amount (small, rare: line 7 too low -> taxable refund too high).
- IRS: `i1040gi.pdf p. 94` worksheet line 6: "* If your filing status is married filing separately, you can check the boxes for your spouse
  only if your spouse had no income, isn't filing a return, and can't be claimed as a dependent on another person's return."
- Code: `TRCS:10094` (age box only `if (mfj ...)`), `MS/LowIrsFixesChunk1.java:691` (blind box only `mfj`).
- Fix: no data says whether the 2025 spouse had no income; add the spouse boxes for 2025 MFS when this year's return is MFS with
  `mfsSpouseNoIncome`-type facts if such a filing-status answer exists (check the Filing status form), else an advisory naming the rule.
- Test: 2025 MFS, spouse 66 with no income (answer present), itemized $20,000, refund $3,000 -> line 7 = 15,750 + 1,600 = 17,350,
  taxable = min(3,000, 2,650) = $2,650.
- Owner decision needed: no if an existing answer is used; yes if a field is needed - "Ask on Refund and amount owed whether the 2025
  separate-return spouse had no income (new field)?"

## D26-1099misc-1 - Form 1099-MISC box 3 that is business income cannot leave Schedule 1 line 8z

- Severity: wrong tax amount (counted twice when the user follows the advisory and adds it to gross receipts; or no SE tax / QBI when not).
- IRS: `docs/IRS-Forms/2026/f1099msc.pdf p. 5`: "Box 3. Generally, report this amount on the "Other income" line of Schedule 1 ... If it is
  trade or business income, report this amount on Schedule C or F (Form 1040)."
- Code: `MS/Misc1099Income.java:55-84` `withBox3` always makes lines 8i + 8z at least the box 3 total; `MS/LowIrsFixesChunk2.java:249-275`
  only advises `FORM_1099_MISC_BOX3_WITH_BUSINESS`.
- Fix: a per-statement answer "box 3 is income of my business" (or a business picker); when set, the statement's box 3 joins the
  Schedule C statement total (like boxes 5 / 6 / 11 in `withMiscBoxes5And6`) and is skipped by `withBox3`.
- Test: 1099-MISC box 3 $5,000 marked business, one business with blank receipts -> Schedule C line 1 $5,000, line 8z no 1099-MISC item.
- Owner decision needed: **yes** - "Add a 'box 3 is business income' answer to the Form 1099-MISC statement (new field) so box 3 goes on
  Schedule C instead of Schedule 1 line 8z?"

## D26-1099g-1 - Form 1099-G box 6 taxable grant dropped when any business or farm exists

- Severity: wrong tax amount (income left out unless the user types it into gross receipts).
- IRS: `docs/IRS-Forms/2026/f1099g.pdf p. 5`: "Box 6. Shows taxable grants you received from a federal, state, or local government."
- Code: `MS/LowIrsFixesChunk1.java:575-583` (`with1099GOtherIncome`): with any business or farm (`has(...)`), only advisory
  `FORM_1099G_BOX6_GRANT_IN_BUSINESS`; nothing is added to line 8z or Schedule C.
- Fix: either (a) a statement answer "grant is for my business / farm" - Yes: add to that business's line 6 (Schedule F line 8), No: line
  8z; or (b) without a new field: with exactly one business and no farm add it to that business's line 6 (like 1099-PATR), otherwise
  line 8z plus the advisory.
- Test: 1099-G box 6 $4,000, one Schedule C business -> option (b): Schedule C line 6 +$4,000; with no business -> line 8z $4,000.
- Owner decision needed: **yes** - "Add a 'grant is for my business or farm' answer to Form 1099-G box 6 (new field), or route the grant
  automatically to the only business?"

## D26-4562-1 - Amortization beginning in 2026 belongs on new Form 4562-B

- Severity: wrong form display. Owner decision already made 2026-12-05: stays on Form 4562 Part VI until Form 4562-B is published
  (outstanding 58, WAITING). IRS: `i1040sc.pdf p. 2, p. 16`. Code: `MS/Wave2FieldsW3a.java:477-506`, `MS/Form4562Builder.java:271-279`.
  No action now.

## D26-4562-2 - Depreciable assets help: wrong year and rate for the special allowance

- Severity: text only.
- IRS: 100% for property acquired after January 19, **2025**; property acquired earlier and placed in service in 2026 gets the phase-down
  (20%, 40% for long production property / certain aircraft) (`docs/books/2026/i2106.pdf p. 6-7`; `i1040sc.pdf p. 1`).
- Code: `us-tax-ui/src/app/data/depreciation-asset-help.ts:49-51` - "acquired after January 19, ${TAX_YEAR}, 100%; ... placed in service in
  ${TAX_YEAR}, 40% (60% ...)".
- Fix: "acquired after January 19, 2025, 100%; under a contract signed before January 20, 2025 and placed in service in 2026, 20% (40%
  for long production property and certain aircraft)".
- Test: none (text).
- Owner decision needed: no.

## D26-4562-3 - MFS: Form 4562 line 2 leaves out the other spouse's section 179 property

- Severity: wrong tax amount (only when the couple's section 179 property is over $4,090,000).
- IRS: Form 4562 instructions line 2 (2025 edition, `docs/books/2026/i4562.pdf p. 4`): include the spouse's section 179 property "even if
  you are filing a separate return".
- Code: `TRCS:4938` passes `null` for the spouse's depreciation form on MFS; `Section179Limit.line2` then sees only the filer's assets.
- Fix: on MFS read the other spouse's depreciation-asset form (or a typed "spouse's section 179 property cost" if the other spouse is not
  in the household data) only for line 2.
- Test: MFS, taxpayer's 179 property $500,000, spouse's $4,000,000 -> line 2 $4,500,000, line 4 $410,000, line 5 $2,150,000, MFS share
  $1,075,000.
- Owner decision needed: no if the household's spouse form is available; yes if a new field is needed - "Add 'spouse's section 179 property
  cost' to Depreciable assets for separate returns?"

## D26-4562-4 - MFS section 179 split always 50%

- Severity: not supported (wrong amount only if the spouses elect another split).
- IRS: `i4562.pdf p. 5` - 50% unless both elect a different allocation.
- Code: `MS/Section179Limit.java:57` halves.
- Fix: an allocation percentage field on separate returns.
- Owner decision needed: **yes** - "Add an 'allocation of the section 179 limit to you (%)' field for married filing separately?"

## D26-8829-1 - Form 8829 line 5 and line 41 first-year tests keyed to 2025, not the return year

- Severity: wrong tax amount (silent).
- IRS: `docs/books/2026/i8829.pdf p. 2` (line 5: started or stopped **in 2026** -> 24 x days available), `p. 6` (line 41: first used for
  business **in 2026** -> the month table; before 2026 -> 2.564%).
- Code: `MS/HomeOfficeDates.java:32-35` (`start.getYear() == 2025`) and `:49-55` (line 5, `LocalDate.of(2026, 1, 1)`); Form 4562 line 19j
  row follows the same test (`MS/Form8829FormFields.java`).
- Fix: use the compute year (`ReferenceData.computeYear()`) instead of 2025 and `LocalDate.of(year + 1, 1, 1)`.
- Test: business basis $25,000, first used December 2026 -> line 42 $27 (IRS) not $641; first used March 2025 -> $641, not $508; daycare
  started July 1, 2026 -> line 5 = 184 x 24 = 4,416.
- Owner decision needed: no.

## D26-8829-2 - Line 41: no QPP 100% allowance, stopped-use, pre-1993 / pre-1987 home cases

- Severity: wrong tax amount in those cases (not supported).
- IRS: `i8829.pdf p. 1, p. 6-7` (QPP special allowance; Pub. 946 / 534 cases).
- Code: every home 2.564% or the first-year rate (`HomeOfficeDates.depreciationRate`).
- Fix: new answers (home first used before May 13, 1993 / before 1987; stopped using in 2026 - mid-month; QPP election).
- Owner decision needed: **yes** - "Add Form 8829 line 41 questions (stopped using in 2026, placed in service before May 13, 1993 / 1987,
  qualified production property) to Home office?"

## D26-8829-3 - Line 11 Worksheet: one extra pass instead of repeating until MAGI changes by $1 or less

- Severity: wrong tax amount (low; only near the SALT phase-down).
- IRS: `i8829.pdf p. 5` - repeat the computation until modified AGI changes by $1 or less.
- Code: `MS/Form8829Line11Worksheet.java:94-115`, called at `TRCS:8829`.
- Fix: loop the re-run (bounded, e.g. 10 passes) until the limit's MAGI changes by $1 or less.
- Test: MAGI near $505,000 where two passes differ -> converged limit.
- Owner decision needed: no.

## D26-8829-4 - Line 42 printed as basis / 39 next to line 41 "2.564%"

- Severity: wrong form display (about $1 per $1,000,000 of basis).
- IRS: `f8829.pdf p. 1` line 42 = line 40 x line 41.
- Code: full-year amount = line 40 / 39 (knowledge_2026/forms/8829.md row 17; `MS/Form8829FormFields.java`).
- Fix: line 42 = line 40 x 0.02564.
- Test: line 40 $390,000 -> line 42 $10,000 (390,000 x 0.02564 = 9,999.60 -> 10,000), app now 10,000; at $1,000,000 -> 25,640 vs 25,641.
- Owner decision needed: no.

## D26-8829-5 - Simplified Method Worksheet lines 1B (home gain) and 1D (unrelated losses) not asked

- Severity: wrong tax amount in those cases (not supported).
- IRS: `i1040sc.pdf p. 12` (worksheet line 1 = A + B - D).
- Code: `MS/Wave2FieldsW2.java:258-355` - only line A and the other-location share.
- Owner decision needed: **yes** - "Add simplified-method gain / loss inputs (worksheet lines 1B and 1D) to Business income?"

## D26-8829-6 - One business with two homes: simplified for one, Form 8829 for the other

- Severity: wrong tax amount in that case (not supported).
- IRS: `i1040sc.pdf p. 11, p. 14` (line 30 = simplified amount + Form 8829 line 36 of the other home).
- Code: one `homeOfficeMethod` per business.
- Owner decision needed: **yes** - "Allow a second home-office method per business (simplified for one home, Form 8829 for the other)?"

## D26-8829-7 - Mortgage insurance premiums (lines 10 / 16) not named on the Home office screen

- Severity: text only.
- IRS: `i8829.pdf p. 1, p. 3-5` (2026: premiums are deductible with mortgage interest on lines 10 / 16).
- Code: labels / help of the home office interest fields; `MS/HomeOfficeMortgageInsurance.java:31-62` advisory only.
- Fix: say "mortgage interest and mortgage insurance premiums" in the labels / help.
- Owner decision needed: no.

## D26-8829-8 - 2025 references in Form 8829 comments and help

- Severity: text only. Code: javadoc / help citing "2025 Instructions" and the year 2025 (`MS/HomeOfficeDates.java:15`, home office help);
  preview comment "Blank until ...". Fix: 2026 / TAX_YEAR. Owner decision needed: no.

---

## Could not settle from the IRS texts

- Whether a passive (line G "No") Schedule C loss limited by Form 8582 also limits Schedule SE line 2 - the 2026 Schedule C / SE texts
  read do not say; the app leaves SE earnings unchanged.
- 2026 line 8z "If you made contributions to a governmental paid family leave program, include the full amount of those contributions in
  your income" (`i1040gi.pdf p. 96`, draft) - unclear wording; the app includes the full 1099-G box 10 benefits.
- Form 4562 and its instructions for 2026 are not published (2025 edition used); Form 4562-B is not in the library.
- Pub. 525 / 587 / 946 (2026) not in the library - the Pub. 946 order of the section 179 and home office limits was not re-checked.
