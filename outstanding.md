# Outstanding Items

**Reorganized 2026-11-22.** Every entry of the old file (1,103 entries) was checked against the current code and history.md and
sorted into four parts:

| Part | What it holds | Count |
|---|---|---|
| [1. TODO](#1-todo--true-outstanding-work) | Real work still to do, true in today's code | **29** |
| [2. Parked](#2-parked--waiting-on-the-owner-or-something-outside-the-app) | Deferred by the owner, or waiting on something outside the app (2026 figures, a 2025 PDF, a field sign-off, the H&R Block tester) | 25 items (54 entries) |
| [3. No action](#3-no-action--decisions-accepted-limits-out-of-scope-obsolete) | Decision records, accepted limits, out of scope by design, obsolete | 147 |
| [4. Completed](#4-completed) | Already fixed or built | 854 |

The full original text of every entry is kept unchanged in [outstanding-history.md](outstanding-history.md); `(hist L123)` points
to its line there. **New items go in Part 1.** When an item is finished, move it to Part 4 ("Finished since the reorganization") as one line with the date and commit;
the remaining items keep their numbers.

---

## 1. TODO — true outstanding work

### 1A. Wrong or possibly wrong tax amounts (do these first)

48. **TY2026 re-check when the IRS publishes the 2026 forms (owner 2026-12-03: "Follow the law, mark to re-check").** Each was
    built from the statute or the November 2026 draft instructions:
    - Schedule 3-A line 5 (income tax liability) taken as Form 1040 line 24; the form is unpublished; no Schedule 3-A preview yet.
    - DONE 2026-12-09 (be bf3083a1, review26o so-1) Form 1062: published (Rev. December 2025, f1062.pdf / i1062.pdf in docs);
      line 9 "Refigure your income tax on line 1 using line 8 as your taxable income" now refigures the same way line 16 was
      (Schedule J, Foreign Earned Income Tax Worksheet, Form 8615 too) - no more rate schedule difference (only a typed Form 8615
      line 18 keeps it). Preview and lines 1-15 were done earlier (Q-D26-1062-1).
    - ~~Schedule A: the 0.5% charitable floor's order against the percentage limits and its carryforward; the line 18 Itemized
      Deductions Worksheet (2/37, QBI figured before it); line 13 (Charitable Contribution Limitation Worksheet line 6) not filled.~~
      Revised 2026-12-09 to the 2026 DRAFT Instructions for Schedule A (Dec 8, 2026; be 22804382, ui 0d27863): worksheet line 7 =
      lines 11 + 12 + 14 less 0.5% of line 11b -> line 15 (the app's order already), line 13 "Reserved for future use" (blank);
      line 18 worksheet at the printed 5.4% (0.054), base line 11b - 13a - 13b. Re-check when the final instructions are out.
    - QBI 400 minimum: ~~all QBI taken as active~~ - fixed 2026-12-07 (be df5786e2, D26-13b-1): Schedule C / F line G / E "No",
      passive or unanswered K-1s and Form 4835 farm rentals are not active QBI.
    - (2026 rebuild step 32, D26-sch-a-5) Medical mileage rate: 21 cents kept (`ReferenceData.MEDICAL_MILEAGE_RATE`); no 2026 Pub. 502 /
      Schedule A instructions in the sources. If the 2026 rate changes mid-year like the moving rate (20.5 / 23.5 cents), see
      Q-D26-3903-1 for a second miles field.
    - Form 2441 line 8 2026 table built from IRC 21(a)(2); check against the 2026 Form 2441.
    - Schedule 1-A line 4: W-2 code TP vs Form 4137 column (c) compared per person, not per employer; per-employer rows (4a-4e,
      6a-6e, 16a-16e, 18a-18e) - DONE (V644, V653, V697 cdc66f03).
    - CLOSED 2026-12-07 (be 600eb6a5, comment only) Lines 6a/6b: SSDI for terrorist attack / military action kept out of line 6a too -
      right: i1040gi 2026 p. 34 example "You must report the remaining $12,000 on line 6a" (the excluded $6,000 is not on 6a).
    - DONE 833f452c / 8782d6b (Q-48-pmi, V696) Mortgage insurance premiums: a typed amount for premiums without a Form 1098.
    - Constants from stage A marked to re-check: Roth IRA phase-outs, HSA limits, AMT 28% breakpoint and MFS addition rate,
      Form 2555 housing limit / locality table, section 117 SIMPLE enhanced catch-up, MIP phase-out, Form 2210 rate.
    - Form 8962 (2026, V631, built from the Oct 20 2026 draft i8962): (Q1) Part V - a spouse whose half of household income is
      over 400% of the alternative poverty line takes 0.0996 (ReferenceData.getAlternativeApplicableFigure; check the 2026 Pub. 974);
      (Q2) line 6 Yes with Part V applied: regular months credit 0, only the pre-marriage months print columns (a)-(e);
      (Q3) below 100%: the Marketplace-estimate relief is proxied by "APTC paid for any month" (no question for the estimate);
      (Q4) income-based special enrollment period coverage is entered as ineligible months (no own question);
      (Q5) MFS without Exception 2: lines 6-8b blank, only column (f); (Q6) the Pub. 974 SE-health solver now meets a cliff at
      400% (credit 0 above) - bisection stays monotone, the conservative clamp keeps deduction + PTC <= premiums;
      (Q7) Table 2, poverty lines and line 6 wording re-check against the final form / instructions.
    - (2026-12-04, backend fixes worktree agent-a99d839c) Schedule A 0.5% floor and the carryover, IRC 170(d)(1)(C): the floor's
      share attributable to a category over its limit joins that category's carryover, absorbed in the order (D) 20% capital gain
      to non-50% orgs, (C) 30% capital gain, (B) 30% to non-50% orgs, (E) conservation, (A) 50%, (G) 60% cash
      (CharitableFloorCarryover); the floor is still measured on the total allowed INCLUDING pre-2026 carryovers used, and is applied
      only on 2026+ returns. Check against the 2026 Pub. 526 / Schedule A worksheet.
    - QBI 400 minimum and SSTBs: an SSTB's QBI counts toward the $1,000 active-QBI test in full at or below the threshold, at its
      applicable percentage inside the phase-in range and not at all above it (i8995a 2026 draft line 40: "all active qualified
      business income taken into account for purposes of this form"; QbiMinimumDeduction.sstbNotTakenIntoAccount).
    - IRS yearly average exchange rates for 2026 are not published: Canadian / German social security benefits, accrued Form 1116
      taxes and Form 2555 pay / housing entered in a foreign currency are NOT converted on a 2026 return (advisory asks for U.S.
      dollars). Add the 2026 column to Form1116YearlyRate (RATE_YEAR) when the IRS posts it.
    - ~~Qualified disaster loss on a 2026 return (incident periods end by 08/03/2025)~~ **CLOSED 2026-12-08 (review26l):** the
      2025 window no longer applies - i6251 (2026 draft) p.1: P.L. 119-108 "permanently extended the special rules for certain
      personal casualty losses attributable to major disasters"; i1040gi (2026) p.7 "made permanent" and p.37 "disasters occurring in
      2016 and subsequent years". The app already follows it (D26-4684-1, `isQualifiedDisaster`, 2026-12-06): a 2026 major disaster
      gets $500 / no 10% of AGI / Schedule A line 17b (review26l scenario I7 matched). An incident that ended in an earlier year still
      gets the CASUALTY_DISASTER_BEFORE_RETURN_YEAR advisory (deducted the year sustained, or later only when a reimbursement claim
      settled - i4684 Disaster year); that is the general year-sustained rule, not a qualified-disaster gap. Nothing left to decide.
49. **Schedule J still figures the current year as 2025** - **DONE 2026-12-04** (e9df9ee1, V630). ScheduleJCompute / ScheduleJWorksheets: the 2026 return's
    base years are 2023-2025 and its current year 2026 (thresholds row 2026: 0% 49,450 / 98,900 / 66,200; 32% start 201,775 /
    403,550 / 201,750; 20% 545,500 / 306,850 / 613,700 / 579,600; 2025 rate schedules for the base year).
50. **Form 8959 model still in 2025 line numbers (feeder round)** - **DONE 2026-12-05** (renumbering round fedb6401, V638: lines 8-11 RRTA, 12, 13-18 SE). - Schedule 2 lines 11 / 17b and the Schedule 8812 line 21
    worksheet read it by meaning, so the amounts are right; renumber with the 2026 Form 8959.
51. **Form 5695 screen still asks for 2026 costs** - **DONE 2026-12-04** (ui 83ed59c: carryforward only). - they earn no credit (P.L. 119-21); reduce the screen to the 2025 carryforward
    (the 2026 Form 5695 is four lines) when the feeder round reaches it.
52. **Schedule A line 17 "other" lump** - **DONE 2026-12-05** (d8e38392, V641: 17a-17j / 17z each on its own line; see #60). - otherAllowedItemizedDeductions (bond premium, contingent-payment debt, unrecovered pension)
    shows only in 17z; give each its own 17f / 17g / 17i field.
53. **Feeder-form texts still say 2025 / 2024** - **DONE 2026-12-04** (feeder round, history 2026-12-04T19:00). - the year sweep (a24aca49) covered the 1040 / Schedule 1, A, 1-A, 8812 code;
    Forms 5329, 8582, 6252, 8912, 8938, K-1 codes and the other feeder forms are the next round.
54. **2026 figures no 2026 source in the repo states (kept at 2025 - re-check)**: (2026-12-04: LTC premium limits -> 500 / 930 /
    1,860 / 4,960 / 6,200 (Rev. Proc. 2025-32 / i7206 draft), section 179 2,560,000 / 4,090,000 / SUV 32,000 (Rev. Proc. 2025-32)
    and section 280F 2026 limits 20,300 / 12,300 / 19,800 / 11,900 / 7,160 (Rev. Proc. 2026-15) are DONE, incl. the 2026 row in
    AutoUnrecoveredBasis.firstYearCap / LuxuryAutoCaps), the standard mileage rates (0.70 business, 0.21 medical), the Form 2555
    high-cost locality table (Notice 2025-16 figures). (2026-12-04 feeder round: business mileage 72.5 / 76 cents split at July 1
    (StandardMileage, V634) and the Notice 2026-25 locality table are DONE; the medical / moving rate is still to check.)
55. **CLOSED 2026-12-07 (no change) - Line 12f and a partnership's cash gifts** - 12f reads only the filer's own cash gifts; a K-1 box 13 code A cash contribution
    doesn't count toward it. Confirm against the 2026 instructions. Settled from the 2026 texts: i1040gi (2026 draft) p. 37, Line 12f -
    "you (or you and your spouse if filing jointly) may be able to take a charitable contribution deduction for cash contributions made
    in 2026. Enter the total amount of your contributions on line 12f" - gives no route for a pass-through share, and the 2026 Partner's
    Instructions for Schedule K-1 (Form 1065) p. 18 and Instructions for Schedule K-1 (Form 1120-S) p. 10 say for code A only "Report
    this amount, subject to the 60% AGI limitation, on Schedule A (Form 1040), line 11" - not line 12f. The app follows the IRS texts
    (K-1 code A -> Schedule A line 11 when itemizing; line 12f = the filer's own cash gifts). Revisit if the IRS adds a 12f route.
56. **e2e specs still pin 2025 amounts** - **DONE 2026-12-04** (full regression in batches, ~520 pins re-pinned by hand, the 314 changed specs verified green; history 2026-12-04T15:30). A focused run on 2026-12-03 (57 passed, 43 failed) failed only on 2025 values and texts
    (e.g. tax 1,475 -> 1,423, EIC 649 -> 664, "$31,500 standard deduction"); re-pin them by hand like the unit tests.
57. **Left from the 2026-12-04 e2e round (decide / re-check)**:
    - CLOSED 2026-12-07 (no change). Section 1341 method 2 refigures last year's tax from its taxable income and ignores the typed prior-year total tax (Pub. 915:
      "the tax shown on your return for the earlier year") - decide which wins. Pub. 915 (2026, the latest edition), Repayments over
      $3,000, method 2: "b. ... refigure your taxable benefits as if your total benefits for the year were reduced by that part of the
      negative figure. Then, refigure the tax for that year. c. Subtract the total of the refigured tax amounts in (b) from the total of
      your actual tax amounts" (the quoted "tax shown on your return" wording is not in the 2026 edition). The credit is the DECREASE in
      that year's tax; refigured tax = actual tax less the change the smaller taxable benefits make, so actual - refigured is the same
      whichever actual figure is used. The typed prior-year total tax (Form 1040 line 24 - it also holds SE tax and other taxes the
      refigure doesn't change) cannot replace the regular tax in the subtraction without overstating the credit (e2e
      ss-repayment-1341-refigure-ui: 6,147 typed - 5,303 = 844 vs the right 6,008 - 5,303 = 705). Kept: credit = tax(TI) - tax(TI -
      included). DONE 34f602c4 (owner 2026-12-08): with last year's return computed here, both taxes use last year's Qualified Dividends and Capital Gain Tax Worksheet (2025 breakpoints; line 3a + the smaller of Schedule D lines 15 / 16, else line 7a); without it (or from an upload - no Schedule D) the ordinary-rate refigure is kept.
    - DONE (feeder round: CA 1.5% only, final 2026 Schedule H instructions). FUTA credit reduction states in ReferenceData are the 2025 list (CA 1.2%, VI 4.5%); the 2026 list (DOL, November 2026) is
      needed - household-employees-screen pins CA 1.2% meanwhile.
    - DONE 2026-12-08 (be 7e85443d / ui 343bc33). Childcare screen age: a child born January 1 shows the plain age; Pub. 501's day-before-birthday rule makes a 2013-01-01
      child 14 at the end of 2026 - check the age used for the Form 2441 under-13 test. Found: the screen passed 2025 to the
      (already day-before) helper, and the return's Form 2441 check used the plain December 31 age (13 -> "turned 13" advisory
      instead of the 14+ block). Both now give 14 (Form2441Age; the screen uses TAX_YEAR).
    - DONE 2026-12-08 (ui 26a7eb6). Save-during-save sweep after Other tax items (ui 1effe4c): 100 more personal screens returned
      silently from onSubmit while a save was in flight (entries typed after an Enter were never saved); shared fix utils/queued-save.ts
      (one more save with the screen as it is when the save ends) and the Prev / Save / Next bar keeps Save enabled while saving
      (a disabled default button blocked Enter). Form 8611 left alone (owner); Line 16 tax / Dependent already queued.
    - DONE (d8e38392: key rothConversionsLastFiveYears). The Roth conversion input key rothConversions2021To2025 keeps its name (window now computeYear-4..computeYear) - rename with the UI.
    - DONE (feeder round). Form 2555 high-cost locality limits and the standard mileage rates: 2026 notices not in the app (#54).
    - Prior-year 1040 upload: the e2e fixture is a fictional 2025 Form 1040 (scripts/ty2026/make-sample-1040-2025.py); the Azure
      prebuilt-tax.us.1040 schema targeted is 2024-11-30 - 2025 layout DONE (aabcfbd1: Azure returns tax.us.1040.2025 with renamed fields - first names, dependents, 11a/11b, 12e, 27a, Apt. no. on the street line - parser reads both).

58. **Left from the 2026-12-04 feeder-form round** - worked 2026-12-05 (owner: "ok start with #58 and #60"; backend be702edf, ui 85589a5):
    - NO CHANGE: Form 2441 under-13 test (day before the 13th birthday); Form 6765 Section G (user-attached).
    - KEEP UNTIL FINAL: Form 8863 SSN rule on a joint return (one spouse); Form 8960 section 68 cut on lines 9a/9c; K-1 codes AY / AZ,
      Form 8949 code Z, K-1 1065 code I biofuel [re-check with finals]; line 12f and K-1 cash gifts (#55).
    - DONE: Form 1099-R box 7c Trump account off Form 8606 (0cdfeda4); ReferenceData F2210 rate constants already deleted; Form 5329
      Part XI preview boxes (renumbering round); model renumbers (renumbering round fedb6401 / 038cb0d3 / 7d3daeb1); Schedule F 21b /
      Schedule E 13a vehicle loan interest (renumbering round).
    - DONE (4f5c2012): Form 8911 - no credit for property placed in service in another year (i8911: "property you placed in service
      during your tax year"). Form 5329 advisories (Form5329Advisories): exception 24 on an IRA / on a separate return, Part X is the
      Trump account beneficiary's tax (W-2 box 12 code TA). Qualified tips deducted on Schedule 1-A taken out of the business's QBI
      (i8995a 2026: "Do not include in QBI amounts that were deducted under IRC 224"; BusinessTipsLimit, pro rata when the cap /
      phase-out cuts line 15). Schedule A line 8d mortgage insurance: only the personal part with one actual-expense home office
      (i8829 2026; HomeOfficeMortgageInsurance + advisory). Schedule C line 24b meals help (i1040sc 2026).
      Not covered: tips not tied to a business with several businesses, QJVs, K-1 businesses; mortgage insurance with 2+ home offices.
    - DONE (8f6f5eb6, V646): Form 1116 line i "904(b)(6)" answer and Part II PTEP columns (p)(1)/(p)(2), (u)(1)/(u)(2) with the group
      code (Foreign tax credit screen, Form1116Ptep, FORM_1116_PTEP_GROUP_CODE_MISSING).
    - WAITING (2026 i4797 not published - the repo's i4797 is the 2025 edition): Form 4797 line 27 change-in-use of qualified
      production property checkbox and its recapture.
    - DONE 82760c04 / ff116e7 (owner Q-58-8582, V692; K-1 partnerships: Q-58-8582-k1 DONE fea27ea7 / 5d112b9, V695): Form 8582 - the 2026 choice to treat the deductible part of SE tax attributable to a passive activity as a
      passive deduction (i8582 2026; an election: yes/no + the amount per activity; moves part of Schedule 1 line 15 into the passive
      pool). The MAGI rule (line 6, no SE add-back) is already in place.
    - WAITING: Form 4562-B (not in docs/IRS-Forms/2026). Section 448(c) $32 million (RE-CHECK).
59. **Feeder-round RE-CHECK list (2026 drafts / unpublished)**: Form 5329 exception 24 cap $2,600 (2025 Notice 2024-80 figure),
    ABLE $20,000, Archer MSA 2,900 / 4,400 / 5,850 / 8,750, HSA 4,400 / 8,750; mileage 72.5 / 76 cents; Form 8582 line 6 (no SE-tax
    add-back); 168(k) phase-down 20% / 40% for pre-1/20/2025 property placed in service in 2026 (no 2026 i4562); Form 2441 line 8 table;
    Form 8863 joint rule (2025 i8863 only); Form 8839 17,670 / 265,080 / 5,120; Form 8941 34,100 / 69,000 and premiums; Form 8881
    110,000; Form 3800 labels; Form 8801 2025 AMT figures; underpayment rate 7% from 1/1/2027 (Q2 2026 6%); i8960 worksheet 5.4% vs
    2/37; i6251 / i8995 / i8995a / i8615 / i8814 / i1040sj drafts; 2026 yearly-average currency rates and the 12/31/2026 Treasury
    rates (Forms 1116 / 2555 / 8938); section 962 NCTI 40% / 90% (statute, fiscal-year CFCs not handled); 1065 / 1120-S K-1 drafts; section 415(c) annual additions limit `SE_RETIREMENT_DOLLAR_CAP` still $70,000 (2025) - no 2026 IRS text in
    docs gives the 2026 figure (searched docs/books/2026 2026-12-08, R26-deductions-1); set it when Pub. 560 (2026) is published.
    Added 2026-12-09 (review26z constants, k-1): Form 5329 exception 22
    (domestic abuse) cap $10,500 (Notice 2025-67 not in docs); Q4 2026 7% underpayment rate for the section 453A interest
    (`Form6252Compute.UNDERPAYMENT_RATE_Q4`, IRB 2026-36 not in docs); the 2026 section 7872 below-market loan rates (AFR 3.60% /
    3.96% / 3.82%, Rev. Rul. 2026-2 / 2026-12 not in docs).

46. **Form 8960 line 5b for installment sales, like-kind exchanges and casualties** - **DONE 2026-11-27**, see Part 4.
47. **Real estate professional safe harbor for K-1 box 2 and Form 4835 farm rentals** - **DONE 2026-11-27**, see Part 4.

60. **Left from the 2026-12-05 renumbering / statements round** - owner 2026-12-05: "go ahead with your recommendations"
    (2026 IRS instructions; no structure change to statement or tax-return forms; skip what really needs a decision):
    - KEPT (no change): Schedule A line 17 picker + SCHEDULE_A_OTHER_ITEMIZED_LINE_REQUIRED (personal-form input).
    - KEPT (no change): Form 982 QPRI - FORM_982_QPRI_2026_WRITTEN_ARRANGEMENT is blocking and overrideable only when a written
      arrangement made before 2026 covers the discharge (i982 2026, line 1e) - no new field needed.
    - NO CHANGE: section 108(f)(5) student-loan discharges - the app has no student-loan exclusion, so nothing excludes 2026 ones.
    - KEPT (no change): 1099-DA - box 2 decides Form 8949 box G/J vs H/K (i8949 2026: "If your statement shows cost or other basis
      but indicates it wasn't reported to the IRS (for example, if ... box 2 on Form 1099-DA isn't checked), see Box B or Box H").
    - DONE (937a447c, V642; ui 902bc47): W-2 tips from box 12 code TP only (no box 7 fallback; Schedule 1-A line 4 column (iii));
      advisory W2_BOX7_TIPS_WITHOUT_CODE_TP; W2Box14Answers + pf_additional_deductions_w2_box14 retired (2026 names only code TP /
      TT); Form 8919 workers' 1099-NEC box 1b / MISC box 13a tips (payer = the 8919 firm) on line 4 (Form8919Tips).
    - DONE (0cdfeda4, V643; ui 10c63f3): 1099-R box 7c Trump account on lines 4a/4b (box 2a), never Form 8606 (TrumpAccountIra);
      1099-MISC golden parachute columns dropped (1099-NEC box 3 only); Form 4835 line 19b vehicle loan interest (Farm rental
      screen) + CAR_LOAN_INTEREST_MAY_BE_ON_FORM_4835.
    - RESOLVED 2026-12-05 by the owner's rule (no 2026 text -> the 2025 one applies until the IRS publishes): Form 4562-B is not
      in docs/IRS-Forms/2026, so amortization stays on Form 4562 Part VI; the Trump account cases the 2026 texts don't settle (QCD,
      line 4c ABLE rollover, Form 5329 Part IX RMD, Form 8880 inherited) keep today's IRA treatment; Form 8919 firm tips stay in
      Schedule 1-A line 4 column (iii) (amount-neutral: column (v) is the larger of (iii) / (iv), (iv) is 0 without Form 4137).
      YAML specs DONE (below); Forms 4070 total removed (below); stale review note fixed.
    - DONE b09063a5 / b976aa1 (owner Q-60-address): retire the old combined statement address fields (backend reads the 2026
      split fields first on 1099-NEC / MISC / G / K / B / R, the UI saves the combined ones empty; old data still shows).
    - 2026-12-05 (#58 / #60 round): DONE (013a55e4, V644; ui c9c98aa) Schedule 1-A line 4 per employer - rows 4a-4e columns (i)-(v),
      line 5 = sum of the larger of code TP / Form 4137 col (c) per employer (TipsByEmployer), SCHEDULE_1A_LINE4_MORE_THAN_FIVE_EMPLOYERS;
      the Forms 4070 tip total input and columns removed (tips reported to the employer are in code TP, unreported tips go on Form
      4137). Form 8919 firm tips are an employer row in column (iii) - CLOSED 2026-12-08, owner: "A, keep column (iii)" (the 2026 text says
      only "report those tips on line 4"; column (v) is the same either way). OPEN: a W-2 with box 14b showing a non-tipped code beside a tipped one - the whole code TP counts (no
      input for the qualified part; W2_BOX14B_TIPS_PARTLY_QUALIFIED asks for a corrected W-2). Stale review note annotated.
      DONE: YAML intake specs (C:/us-tax/yamls, 93 files) moved to 2026 years, amounts, lines and fields.
      DONE 2026-12-05 (ui b84826d, be 59b6a1ee): UI texts checked against the 2026 forms - Form 8396 carryforward years, Schedule 2
      (8919 -> 16b, HSA 13c/13d, 453A 8, LIHC 9, 8828 13b, other-tax lines 13a-13n / 19a-19b, household 17a), Form 1040 (24a, 11a,
      12e, prior-year 2025 11a / 7a / 27a), Schedule A (casualty 16, charity 11-15, other 17 / 17d / 17f / 17j), W-2 RRTA box 14a,
      and the matching backend messages. Schedule 1-A / 1040 / Schedule 2 / 3 / A previews already print the 2026 forms.
      DONE 2026-12-05 (be 0a7fc259 - a6a3ba1e / 7408223f V647, 0755b892 V648; ui 6dae13a): W-2 box 14b and Form 1099-NEC / MISC / K
      occupation code "000" next to a listed code -> only the part the person enters on Additional deductions counts (iw2w3 / i1099mec
      2026; advisories W2_BOX14B_TIPS_PARTLY_QUALIFIED, FORM_1099_TTOC_TIPS_PARTLY_QUALIFIED); prior-year (2025) tax worksheet
      subtracts 2025 line 30 refundable adoption credit (2026 i1040 line 38); Schedule A preview lines 11-15 filled (line 14 = the
      carryover deducted this year, CharitableCarryoverUsed; line 13 = 15 - 14); 2026 hover tooltips on the Form 1040, Schedule 1-A,
      2, 3 and A previews. Schedule 3 line 13b (section 1341 credit) stays subtracted (2025 i2210 lists it; the i1040 list is "for
      most people").
      ~~RE-CHECK with the 2026 Schedule A worksheet / Pub. 526: whether the 0.5% floor applies before the line 14 carryover (today it
      applies to the total; if the floor is above this year's gifts the printed line 13 shows a negative).~~ Settled 2026-12-09 by the
      2026 draft Schedule A worksheet (floor on lines 11 + 12 + 14; line 13 reserved, left blank - ui 0d27863).

61. **2026 label check of the statements and tax-return previews (incl. IRS drafts)** - owner 2026-12-05: "double check labels of all
    the new statements and new tax return forms for 2026 including the draft versions". DONE (ui 0053f03, be 906ab792): statement
    captions / aria-labels fixed on 12 screens (W-2 family box 14a/14b and box 12, 1099-OID, 1099-S, 1099-DA, 1095-A/B/C, SSA / RRB
    year placeholder, K-1 1065); 2026 hover tooltips on ~30 previews; draft stamps removed from 2210-F / 461 / 4835; value swaps fixed
    on Form 8863 (lines 2/3, 13/14 - in the component) and Schedule C (27a/27b - ScheduleCFormFields). OWNER TO DECIDE (structure):
    - DONE (ui 701f7db; verified 2026-12-08 for owner Q-60-layouts: all 17 page-1 boxes within 2pt of the 2026 f4868 widgets, screenshot matches) Form 4868: all 17 boxes on the 2025 layout, 15.7pt low (values one row off) - regenerate the boxes from the 2026 draft.
    - DONE (ui 701f7db; verified 2026-12-08 for owner Q-60-layouts: every box of f1040s 102/60/45/1 and f1040ss 73/27/35 within 2pt of the 2026 IRS widgets, HOH / QSS boxes named and drawn once, screenshots match) Form 1040-SR / 1040-SS: HOH and QSS checkboxes missing; 1040-SS draws Single / MFJ boxes twice.
    - DONE ui e395bf2 (Q-61-schr-l37) Schedule R: extra box part2_line2_spouse_first_names. Form 1040 line 37 box (already 223ed93).
    - DONE (Q-61-5695, no change needed) Form 5695 attached statement built on the 2025 full form (2026 has 4 carryforward lines).
    - DONE 2026-12-08 (ui 5394c78): "DRAFT - DO NOT FILE" letters KEPT on the 8379 / 8828 / 8938 / 8960 / 8990 previews - all five are
      still IRS drafts (docs/IRS-Forms/2026/_status-2026-12-01.csv; remove when the final 2026 forms are published); 8379 hover text is
      now the printed 2026 line and caption for all 71 boxes (was raw IRS field ids).
    - DONE 2026-12-08 (ui 5394c78, checked - no value fix needed): every value on 8933 / 8959 / 8995 / 8995-A / 8863 lands in the box of
      its printed 2026 line (boxes matched by position against the 2026 PDFs; the fillers already map by printed line: 8959 LINES,
      8933 Form8933Compute, 8995 lines 17-19, 8995-A Form8995AColumns, 8863 lines 2/3 and 13/14); the dead 8959 textOverrides key
      (2025 "Add lines 7, 13, and 17") removed. Seen, not changed: the 8379 line 10 full name goes in the "first name and middle
      initial" box and the separate last-name boxes stay blank.
    - Semantic names out of step with printed lines on 8933 / 8959 / 8995 / 8995-A / 8863 (hover fixed only); if the assets are
      regenerated, revert the 8863 component swap. The 8959 textOverrides key is dead. form-w2.component.ts is an unused old copy.
    - Non-IRS statements (left unchanged by the owner 2026-12-02): the RRB-1099 reference PDF is a 2016 RRB-1099-R sample; the
      RRB-1099-R screen numbers its last boxes differently and its placeholder says 2025; SSA-1099 footer missing.
    - DONE 2026-12-05 (owner: "fix the following ... ensure that the online version looks the same as the print version"; ui 701f7db):
      Form 4868 online boxes moved to the 2026 rows (the print template was right) and Save as PDF keeps page 1 only (pages 2-4 are
      instructions); 1040-SR / 1040-SS HOH and QSS boxes (they carried the Single / MFJ names); Schedule R line 2 spouse first-name box
      KEPT (i1040sr 2026: "enter in the space above the box on line 2 ... the first name(s) of the spouse(s)") and added to the print
      template; IRS draft marks removed from 46 print templates and 7 online layouts; Form 5695 statement retired (2026 form is
      carryforward-only, i5695 asks for no statement; the backend stopped building it). STILL OPEN (not asked): online vs print box
      offsets of 2-4pt on Schedule D lines 6 / 14, Form 4797 line 12, Form 6251 lines 2b / 2f / 2s.

62. **2026 visual comparison of statements and previews** - owner 2026-12-05: "perform visual comparison of the new statements and
    tax return forms even draft versions. Identify the discrepencies and fix them". DONE 2026-12-06 (ui c3b2692; see history
    2026-12-06T03:10). Owner decisions: RRB-1099 / RRB-1099-R CORRECTED / DUPLICATE kept; Form 8995-A lines 20-24 A-C display boxes
    removed. STILL OPEN:
    - DONE 2026-12-06 (owner: "fix the 8 failing unit tests"; ui 840cbf6, 800 green): 8 UI unit tests failed on main from the
      earlier 2026 rounds (screens changed, specs not); the bond credit screen also stopped asking "credit figured" when it is figured: FormBondCreditComponent,
      FormCtcActcScreeningComponent (Puerto Rico 2025 -> 2026 text), FormForm8862Component x2, FormRefundAndAmountOwedComponent x3
      (2024 -> 2025 prior-year wording), FormStandardDeductionsComponent (mortgage balance wording).
    - RRB-1099 / RRB-1099-R / SSA-1099 have no current reference copy in docs (2016 RRB-1099-R sample, 2019 SSA-1099-SM draft).
    - Online vs print offsets - **DONE 2026-12-06**: Schedule D lines 6 / 14, Form 4797 line 12 and Form 6251 lines 2b / 2f / 2s
      now use the IRS field boxes online (print already did); the Schedule D 1a / 8a column (g) shaded cells got their outline. The
      2 print-only Schedule D boxes are IRS read-only fields over those shaded cells, never filled and invisible in print - kept.

### 1B. Missing features (not supported today)

18. **Form 3800 credits for the filer's own business** - **DONE 2026-11-25**: Forms 8881 (V565), 6765 / 8826 / 8844 / 8941 (V570),
    Form 3800 Part II Section B, and K-1 code M on line 4i for an eligible small business (the Research credit screen's question,
    owner-approved option b). (hist L382)
19. **Form 4136 Schedule A (more than one business)** - **DONE 2026-11-25** (Stage A preview, Stage B screen + compute, V571): an
    activity selector on the Fuel tax credit screen, a Schedule A (Form 4136) per activity, Form 4136 their total. Still not prepared:
    lines 6-8, 13, 15, 16 (registered vendors, card issuers, blenders, exporters) and the bus rate (type of use 5) on lines 11 and 14 -
    its rate goes in column (b), whose box on the form is a hidden 1-point field. (hist L47)
21. **Puerto Rico Form 499R-2/W-2PR statement.** **DONE 2026-11-25** (Stage A screen + storage V572; Stage B compute, owner-approved:
    keep the e-mail box; line 1a = box 11 + boxes 16-18 + box 19, boxes 14 / 15 left out with an advisory). A bona fide resident's wages
    are excluded and fill the territory screen's wages; a non-resident's box 13 is a Form 1116 general category credit for Puerto Rico
    (or the Schedule A deduction); boxes 20-26 count like W-2 boxes 3-7 / box 12 A-B. Still not done: upload extraction (Azure has no
    499R-2 model). (hist L691)

### 1C. Tax-return forms and previews

29. **Schedule EIC** - **DONE 2026-11-25** (owner-approved option a): the 2025 schedule produced from the EIC's qualifying children
    (ScheduleEicCompute; AttachedForms.scheduleEicList), the self-only EIC's Child 1 without a valid SSN. (hist L5980)
30. **Form 8960 preview is blank** - **DONE 2026-11-25** (owner-approved option a): lines 1-17 and the header filled from the computed
    form (Form8960Fields, AttachedForms.form8960List). (hist L3272)
31. **No Form 4562 in a year with only a §179 carryover** - **DONE 2026-11-25**: the form of the business the carryover is deducted
    on (Part I lines 1-13, line 22). (hist L2441)
32. **Form 8962 line 4 a/b/c poverty-table box is not ticked** - **DONE 2026-11-26** (V573 line4_poverty_table; the 2024 line 4
    check columns dropped). (hist L2970)
33. **Form 8863 student view shows gross, not net, education expenses** - **DONE 2026-11-26**: the student record's adjusted expenses
    are net of the tax-free assistance (lines 27 / 31 already were). (hist L2881)
34. **Territory filers: Schedule A lines print unprorated** - **DONE 2026-11-26**: lines 8a / 8c / 9 / 10, 6, 15 and the parts of 16 carry
    their allowed share; line 17 is their sum (TerritoryRelatedDeductions.prorateLines). (hist L7588)
34a. **Schedule A preview: lines 6, 9, 15 and 16** - **DONE 2026-11-26** (owner-approved): line 6 foreign income taxes (line 7 = 5e + 6),
    line 9 Form 4952 line 8, line 15 Form 4684 line 18, line 16 the other itemized deductions with their description (gambling losses
    kept apart, V574) - the printed lines add up to line 17.
35. **A partly taxable recovery is not split between Schedule 1 line 1 and line 8z** - **DONE 2026-11-26**: Pub. 525's allocation
    (RecoveryAllocation) for a state refund with a Form 1098 box 4 refund. (hist L2382)

**Found 2026-12-11 while writing the forms-in-this-return list (Q-forms-2; ReturnFormList.java).** Each is a form the IRS wants filed
that the engine does not build (so the Tax Return list and the combined PDF cannot show it), or a preview fault. None fixed yet; (a)-(d)
were found by reading the compute code, not by running a return - reproduce each with a return before fixing.

F2-a. **Form 8582 is not built for a passive business or farm loss with no rental.** A passive Schedule C or Schedule F loss with no
    rental and no passive Schedule K-1 is limited correctly (PassiveBusinessLimit), but `form8582` stays empty - the form that shows
    the limit is missing from the return. Example: a $10,000 loss from a business the filer does not materially take part in, no other
    passive income: the loss is suspended, no Form 8582. Only trace today: AttachedForms.carryovers kind `passiveActivityLoss`.
F2-b. **Form 6198 is built only when the at-risk limit cuts a loss.** The IRS also wants it when a loss activity has amounts not at
    risk and the loss still fits. Example: a $5,000 rental loss, $20,000 at risk, part of the investment a nonrecourse loan: loss allowed
    in full, no Form 6198. Nothing on the computed return marks this case.
F2-c. **Form 8959 is missing in one wage case.** One W-2 with Medicare wages over $200,000, joint filers under the $250,000 threshold,
    no excess withholding: no `form8959`, though the employer withheld Additional Medicare Tax that is claimed on the form (rare; check
    against i8959 "Who must file" before fixing).
F2-d. **Form 8958 is missing on a separate return in a community property state when nothing was split.** It is built only when an
    allocation exists; i8958 asks for it with every such separate return. Not every producer of the allocation list was traced.
F2-e. **Form 4684 shows a blank copy beside every Form 4797.** The marker `form4684` is built for any non-zero Schedule 1 line 4
    (TaxReturnComputeService ~35456), so the list shows Form 4684 for a filer with only a Form 4797 gain. A clean rule needs the marker
    limited to a real casualty or theft (the computed `form4684s` list, or an uploaded Form 4684 statement).
F2-f. **Form 2210 box E is not carried onto the no-penalty object.** The form says to file page 1 when box E applies (joint this year,
    separate last year or the reverse) even with no penalty; the NO_PENALTY branch never copies box E, so the form is never listed.
F2-g. **Form 1116 preview shows copies 0-3 only.** The shell template renders four Form 1116 copies; up to seven income categories can
    be built (passive, general, section 951A, foreign branch, treaty resourced, lump sum, section 901(j)).
F2-h. **Not checked: per-person previews on a dependent's own tab.** Forms 8606, 4972, 2555 and Schedule SE are now listed on a
    dependent's own return (they were dropped before); whether each preview shows the dependent's figures there was not opened and
    looked at.

### 1D. Tests to add

48. **Unreliable e2e tests** - **DONE 2026-11-27**, see Part 4.

### 1E. Docs and code housekeeping

117. **CLAUDE.md "Implemented Form 1040 Lines (2025)" still lists the 2025 order (R26-deductions-7, 2026-12-08)** - DONE 2026-12-08 (owner approved; CLAUDE.md updated to the 2026 order):
     the 2026 Form 1040 has 12f (charitable deduction for non-itemizers), 13a = Schedule 1-A line 44, 13b = QBI, and line 14 = 12e + 12f +
     13a + 13b; CLAUDE.md says "13a - QBI", "13b - Schedule 1-A" and "line14 = line12e + line13a + line13b". The review agent may not
     edit CLAUDE.md itself; the backend output YAMLs were corrected (be 04cfb6ea).
49. **Previews on a separate return's tab are empty after a reload** - **DONE 2026-11-27**, see Part 4.
42. **Intake YAMLs that said self-employment is out of scope** - **DONE 2026-11-26**: 17 YAMLs checked against the screens and
    compute and rewritten (10, 13b, 2555, 2ab, 4abc, 5abc, 6abcd, 7ab, 8 - each person); the Schedule C preview's stale comment fixed.
    Follow-up DONE 2026-11-26: the two retired pf_other_incomes toggles dropped (V575, owner-approved). (hist L3198)
43. **`lines/6abcd.md` is out of date** - **DONE 2026-11-26**: re-verified against the code and the 2025 Form 1040 instructions,
    Pub. 915, Pub. 590-A Appendix B and the Form 8815 instructions; 26 corrections (IRA coordination computed, Form 8839 line 30,
    Form 8815 at worksheet line 3, no SSI subtraction, excess repayments, line 6d / lump-sum blockers, flag table, method citations).
    No code change found wrong. (hist L3210)
43a. **Social Security worksheet line 5 adds Guam / USVI / CNMI mirror-code exclusions** - **CLOSED 2026-11-26, not a defect**: the
    code already adds only American Samoa and Puerto Rico (TerritoryExclusion.excludesOnUsReturn, 2026-11-07); the 1E-43 refresh misread
    the old spec text. lines/6abcd.md corrected.
45. **Refund and amount owed screen lacks OnPush change detection** - **DONE 2026-11-26**: OnPush added (the screen already read the
    return through signals and called markForCheck after every async step); unit 8/8, e2e 20/20, build. UI b1e8c14.

**INDEX - what is open from the work of 2026-12-11 and 2026-12-12** (added 2026-12-12; one line per entry below; the entries are not in number order - search for "N-17." and so on):
    N-1  Old screen names in messages - DONE.
    N-2  Full e2e regression not run - TO-DO before the next deploy (now covers 2026-12-12 too, see N-23).
    N-3  Order of the renamed sidebar sections - Personal ANSWERED 2026-12-12 (flow order, done); the other sections - OWNER DECISION.
    N-4  Warnings: length and tax language - TO-DO (a before-and-after list for you first).
    N-5  Three wordings for your spouse's "About you" screen - ANSWERED 2026-12-12: "About your spouse" everywhere (done, history 2026-12-13T05:30).
    N-6  Word rules still to apply in backend messages - TO-DO.
    N-7  The 448 warnings with line / box numbers not yet rewritten - TO-DO (details in N-25).
    N-8  A blank filing status does not stop the return - ANSWERED 2026-12-12: a blank filing status and a missing mailing address both STOP the return (N-32 (12)). DONE 2026-12-13 (history.md 2026-12-13T18:00).
    N-9  "Still to answer" lists and the required marks - OWNER DECISION.
    N-10 Year names left for you (D1-D4) - OWNER DECISION, plus one POSSIBLE DEFECT (installment-sale interest rate).
    N-11 Missing profile gives a 404 line in the browser console - OWNER DECISION (recommended: leave).
    N-12 Spouse tab pointer screens - ANSWERED 2026-12-12: removed from the spouse's tab on a joint return unless they hold old answers (done).
    N-13 Decisions from the defect fixes - (a), (b), (d) ANSWERED 2026-12-12 (N-32); (c), (e), (f), (g) OWNER DECISION; (h) DONE.
    N-14 O1-O16 from the first triage - O4, O5, O6, O7, O8, O12, O15 ANSWERED 2026-12-12 (N-32); the rest OWNER DECISION.
    N-15 P1-P5 from the second triage - P1 DONE 2026-12-19 (V798); the rest OWNER DECISION; two fixes that need more than a small change - TO-DO.
    N-16 What waits from the round-3 fixes - mixed: (a), (b), (f) ANSWERED 2026-12-12 (N-32); (c), (d) OWNER DECISION; (e), (i) POSSIBLE DEFECT; (g), (h) TO-DO; (j) test note.
    N-17 Decisions not recorded before, (a)-(s) - OWNER DECISION.
    N-18 Things that may be wrong and were not checked, (a)-(v) - POSSIBLE DEFECT (not verified).
    N-19 Small fixes, renames and refactors not done, (a)-(u) - TO-DO.
    N-20 Documents missing from the docs folder - TO-DO.
    N-21 Look and accessibility leftovers (link colour, uneven boxes, screen readers) - OWNER DECISION and TO-DO.
    N-22 Guard-test allow-lists, tests missing, tests written but not run - TO-DO / test notes.
    N-23 What is deployed, what is not, and the regression - TO-DO before the next deploy.
    N-24 Required marks: fields left as they were, marks with no red sentence - TO-DO and OWNER DECISION.
    N-25 Warnings: what is left, and the possible defects the drafters found (W-1 to W-15) - POSSIBLE DEFECT and OWNER DECISION.
    N-26 Screen 1 "Last year's return" (2026-12-12): what was done, what waits for you - OWNER DECISIONS and TO-DO.
    N-27 Screen 2 "Amounts carried over from last year" (2026-12-12): what was done, what waits for you - OWNER DECISIONS and TO-DO.
    N-28 Screen 3 "Your tax statements" (2026-12-12): what was done, what waits for you - OWNER DECISIONS and TO-DO.
    N-29 Screen 4 "What happened in 2026" (2026-12-12): what was done, what waits for you - OWNER DECISIONS and TO-DO.
    N-30 Personal screens (address, digital assets, election fund, designee) and their integration (2026-12-12): what waits for you - OWNER DECISIONS and TO-DO.
    N-31 Your checklist as the home of the return (2026-12-13): what was done, what waits for you - OWNER DECISIONS and TO-DO.
    N-32 Your answers of the evening of 2026-12-12: what you decided, what is built, what is still to build - TO-DO list.
    N-33 About you and Marital and filing status (screens 8 and 9, 2026-12-13): what was done, what waits for you - OWNER DECISIONS and TO-DO.
    N-34 Ten figure fixes from your answers (N-32 items 1-10; built 2026-12-13; (g)-(n) are from the four with migrations V744-V747): what waits for you - OWNER DECISIONS. First: (g) no Form 8621 preview exists, so "one preview per fund" is not built.
    N-35 One shared Yes / No control (2026-12-13): what waits for you - OWNER DECISIONS and TO-DO.
    N-36 The 20 decisions that mattered: researched (IRS, TurboTax, H&R Block) and answered 2026-12-13 - TO-DO list (to build).
    N-37 Adoption expenses (screen review, 2026-12-13): what was done, what waits for you - OWNER DECISIONS.
    N-38 Owner answers for the MSA / long-term care and business casualty screens (2026-12-13) - TO BUILD.
    N-39 Damaged or stolen business property: what waits after the screen review (2026-12-14) - OWNER DECISIONS and TO-DO.
    N-40 Form 8853 follow-ups after the two-screen split (2026-12-14) - OWNER DECISIONS and TO-DO.
    N-41 The dependent's tab: About <name>, Own tax return, Trump account (screen review 2026-12-14) - OWNER DECISIONS and TO-DO.
    N-43 Form 8814: what waits after the screen review (2026-12-14) - low, TO-DO.
    N-44 Schedule C: what waits after the screen review (2026-12-14) - OWNER DECISIONS and TO-DO.
    N-46 Form 4797 and Sales of investments: what waits (2026-12-14) - TO-DO.
    N-47 Sales of investments on a dependent's tab: what waits (2026-12-14) - low, TO-DO.
    N-42 <name>'s children on a dependent's tab, and the EIC January 1 age (2026-12-14) - low, TO-DO.
    N-48 Child and dependent care: what waits (2026-12-14) - OWNER DECISIONS and TO-DO.
    N-49 Jobs and wages (W-2): what waits (2026-12-14) - low, TO-DO.
    N-50 Owner follow-ups (adoption, Archer box, citizenship, Trump account for a non-dependent): what waits (2026-12-14) - low.
    N-51 Schedule C follow-ups (line 1 from the forms, at-risk per business, Form 4361): what waits (2026-12-14) - OWNER DECISIONS, TO-DO.
    N-52 Equipment, vehicles and buildings (depreciation): what waits (2026-12-14) - OWNER DECISIONS, TO-DO.
    N-53 Dividend income and Sale of your home follow-ups: what waits (2026-12-14) - OWNER DECISIONS, TO-DO.
    N-54 Income earned while living abroad (Form 2555): what waits (2026-12-14) - OWNER DECISIONS, TO-DO.
    N-55 Farm screens (Schedule F, Form 4835, Schedule J): what waits (2026-12-14) - OWNER DECISIONS, TO-DO.
    N-56 Something was damaged or stolen: what waits (2026-12-14) - one IRS-over-owner item for morning review, TO-DO.
    N-57 Combat pay screen: what waits (2026-12-15) - OWNER DECISIONS, TO-DO.
    N-58 Nanny and other household employees (Schedule H): what waits (2026-12-15) - OWNER DECISIONS, TO-DO.
    N-59 Health savings account (Form 8889): what waits (2026-12-15) - OWNER DECISIONS, TO-DO.
    N-60 Income earned in a U.S. territory: what waits (2026-12-15) - OWNER DECISIONS, TO-DO.
    N-61 Interest income: what waits (2026-12-15) - OWNER DECISIONS, TO-DO.
    N-62 IRA, student loan and other deductions from income: what waits (2026-12-15) - OWNER DECISIONS, TO-DO.
    N-63 IRA withdrawals: what waits (2026-12-15) - OWNER DECISIONS, TO-DO.
    N-64 Sales paid over several years (Form 6252): what waits (2026-12-15) - OWNER DECISIONS, TO-DO.
    N-68 Property swaps (like-kind exchange, Form 8824): what waits (2026-12-15) - OWNER DECISIONS, TO-DO.
    N-65 Income earned while living abroad (Form 2555), second review: what waits (2026-12-15) - OWNER DECISIONS, TO-DO.
    N-69 Low-income housing credit to pay back (Form 8611): 7 open questions (2026-12-15) - OWNER DECISIONS, TO-DO.
    N-70 Mortgage subsidy to pay back (Form 8828): what waits (2026-12-15) - OWNER DECISIONS, TO-DO.
    N-71 Lump-sum retirement payout (Form 4972): what waits (2026-12-15) - OWNER DECISIONS, TO-DO.
    N-66 Pay for caring for someone at home (Medicaid waiver): what waits (2026-12-15) - OWNER DECISIONS, TO-DO.
    N-67 Low-income housing credit (Forms 8586, 8609-A, 8582-CR): 13 open questions and the decisions as built (2026-12-15) - OWNER DECISIONS, TO-DO.
    N-72 Other pay that counts as wages (line 1h split) and Other income (Schedule 1 Part I): what waits (2026-12-15) - OWNER DECISIONS, TO-DO.
    N-73 Other taxes (rare cases) screen review (Schedule 2 rows, asked once, ECR moved): what waits (2026-12-15) - OWNER DECISIONS, TO-DO.
    N-74 Pensions, 401(k) and annuities (one card per Form 1099-R): what waits (2026-12-15) - OWNER DECISIONS, TO-DO.
    N-75 Rental property and royalties screen review (V784): page-polish leftovers and open questions (2026-12-15) - OWNER DECISIONS, TO-DO.
    N-76 Self-employment tax: special cases (Form 4361 split, church W-2 picks, section 179 / farm at-risk carryovers): what waits (2026-12-15) - OWNER DECISIONS, TO-DO.
    N-77 Social Security benefits screen build (lump-sum comparison, per-return worksheets, box 2 required): what waits (2026-12-15) - OWNER DECISIONS, TO-DO.
    N-78 Morning review fixes (rva: territory joint return, IRA, Form 2555, Medicaid waiver; V787): open questions Q-rva-1..8 (2026-12-15) - OWNER DECISIONS, TO-DO.
    N-79 Morning review batch 8 build (N-72 (3), N-74 (4), N-73 (6), N-77 (5)): what waits (2026-12-15) - OWNER DECISIONS, TO-DO.
    N-80 Morning review fixes (rvb: like-kind, home sale, Form 8828, Form 4972, passive credits, Form 8611; V788): what waits (2026-12-15) - OWNER DECISIONS, TO-DO.
    N-81 Second review round, builder rve (PFIC fund 1291TAX, 1099-MISC rents notice, SE optional methods both ways, CRP AQ, swapped-home reduced exclusion, passive GBC owners; V791): what waits (2026-12-16).
    N-82 Second review round, builder rvd (line 24f per W-2, insolvency per person, PSO per plan, old pension path removed, line 24b beside 8l, dependent plan RMD waiver, IRA workplace-plan rollover; V790): what waits (2026-12-19).
    N-83 Seven Incomes screens follow-ups (2026-12-18): Tips, Paid as a contractor, Long-term care, Treaty claims, Sale of your home, Futures and straddles, Opportunity funds (V794, V795, V796).
    N-92 Deductions program D6 (Form 7206 / SE deductions, Form 8829, Form 8990) - owner decisions parked (2026-12-19).
    N-89 Deductions program D5 (Forms 5695, 8936, 8911, 8834) - owner decisions parked (2026-12-19).
    N-88 Deductions program D2 (Forms 8283, 4952, 8995, 8582) - owner decisions parked (2026-12-19).
    N-86 Deductions program D4 (Forms 8962, 1116, 8801, 8396, 8859) - owner decisions parked (2026-12-19).
    N-85 Deductions screens program - owner decisions (2026-12-19): items 1-8 ANSWERED (recommendations), in build.
    N-84 Open after the Incomes section (2026-12-19): Social Security answers N-77 (2)/(4); five Dependent-tab income screens DONE (merged); leftovers 4-6; full regression not run (7).
N-31. **Your checklist as the home of the return (2026-12-13; not committed, not deployed; no migration, no new column, no new saved input field).** Built from the review page and your decisions of 2026-12-12 (history.md 2026-12-13T08:30). What waits for you, each with my recommendation:
    (a) **"Got it" on a note.** A note-level message cannot be put away by the user; it would need a saved "read" mark per flag and return (a new table or column). Recommendation: yes, a small table (uid, tax year, return, flag code, message hash) - a note comes back when its text changes. Until then notes stay listed under "Worth checking".
    (b) **A stored "I didn't get one".** Built without a new field: it unticks the statement on Your tax statements (only when nothing is entered), after a warning that the income is still taxable. Not kept: that you said so - ticking the situation again or the statement again brings the row back. Recommendation: keep it this way; no new field.
    (c) **The date of a return worked out on an earlier visit.** The band shows the date only for a return worked out in this visit; a saved return read back has no date in `GET /api/tax-return` (the table has `computed_at`, the answer does not carry it). Recommendation: add `computedAt` to the read answer (no migration) so the band can say "Worked out on 12/10/2026" after sign-in too.
    (d) **The header button says "Compute return".** The checklist says "Work out my return" (your word rule) and both run the same click. Renaming the header button changes about every e2e spec that clicks it. Recommendation: rename it to "Work out my return" in one separate pass.
    (e) **The spouse's steps on a joint return end before the checklist.** I took the step out of the spouse's Get started (the home item on every tab opens the household's list on the Family Head tab). The other choice is to keep the step and jump to the Family Head tab on it. Recommendation: as built.
    (f) **A reload keeps the page; only a sign-in opens the checklist.** "Sign-in" is taken as a new browser tab or a sign-in after sign-out. Recommendation: as built (a reload in the middle of a screen should not move the person).
    (g) **Dependents on separate returns** are listed on the checklist of the return that claims them (the Family Head's unless "Claimed on" says the spouse's). Recommendation: as built.
    (h) **A dependent's row** shows only the six answers every dependent needs (name, social security number, relationship, date of birth, citizenship, months lived with you). The questions that depend on other answers stay on the dependent's screen. Recommendation: as built; a full list needs the screen's rules moved into a shared file.
    (i) **"Done" for a screen a situation points to** is worked out (something saved and no must-fix message points to it), because these screens have no list of required answers. Recommendation: accept; a true "required answers" list per input screen is a large separate job.
    (j) **Focus on the missing box** when a row opens (review finding) is not built: no screen takes "open at this field" yet. Recommendation: build it with the screens, one by one.
    (k) **Tab names in a message's button** read "Spouse > About your spouse" / "Family Head > About you". Recommendation: use the person's first name when known ("Robin > About your spouse") - say if you want it.
    (TO-DO) outstanding N-7 (plain wording of every engine message) is untouched; the layout rule is applied.
    (NOT VERIFIED) a dependent's OWN checklist (a dependent with an own return) was unit-tested, not looked at on screen; the full e2e regression was not run.

N-32. **Your answers of the evening of 2026-12-12 (asked in batches; "differs" = not what I recommended).** Status on 2026-12-13:
    the screen answers are built; figure fixes (1), (3), (5), (8), (9), (10) are BUILT 2026-12-13 (what waits from them: N-34);
    figure fixes (2), (4), (6), (7) are BUILT 2026-12-13 with migrations V744-V747 (history.md 2026-12-13T16:00; not committed,
    e2e written but not run yet; what waits: N-34 (g)-(n)); the new stops (11), (12) are BUILT 2026-12-13 (history.md
    2026-12-13T18:00; not committed; what waits: N-34 (o)-(x)).
    Figure fixes (answer N-13, N-14, N-16):
    (1) O4 Form 2441 combat pay - the Form W-2 box 12 code Q total IS the amount; it is not typed a second time; a box to type it
        shows only when the person has no Form W-2 on file. Your words: "I am wondering why ask the amount twice. Even if we ask
        twice the second field should be filled automatically from W-2 total." BUILT 2026-12-13 (history.md 2026-12-13T12:30;
        not committed): the Child and dependent care screen shows the Forms W-2 code Q amount as text with a Yes / No; the W-2
        wins over an amount typed earlier and the screen says so. What waits: N-34 (a), (b).
    (2) O5 Medical miles - two boxes (through June 30 / after June 30). New saved field and migration APPROVED. BUILT 2026-12-13
        (V744; 20.5 cents through June 30, 23.5 cents after - Instructions for Schedule A, 2026 IRS draft; 1,000 miles in each
        half = $440, was $420).
    (3) O6 Form 8396 - a carried-forward credit is allowed with no certificate / main home this year. BUILT 2026-12-13
        (lines 1-3 blank, lines 4-9 and Part II worked out, the form goes with the return; the screen keeps the amounts on Save).
    (4) O7 At-risk amount - one per Schedule K-1. New saved field and migration APPROVED. BUILT 2026-12-13 (V745; one box per
        Schedule K-1 on "Losses from a business you own part of but do not run"; an amount saved earlier as one figure still
        counts until a per-K-1 amount is saved, and the screen says so). What waits: N-34 (h), (i).
    (5) O8 Self-employed retirement cap - fetch IRS Notice 2025-67 from irs.gov into docs/books/2026 and set the 2026 cap from it.
        APPROVED. BUILT 2026-12-13: $72,000 (section 415(c)(1)(A)) and $360,000 (section 401(a)(17)) from
        `docs/books/2026/n-25-67.pdf`. The age-50 catch-up is NOT built (not approved) and the help says so.
    (6) O12 PFIC (Form 8621) - one card per fund, one preview per fund. New saved rows and migration APPROVED. BUILT 2026-12-13
        (V746) EXCEPT the preview: one card per fund on "Other taxes (rare cases)", each fund worked out on its own, the tax of
        all funds added on Form 1040 line 16 box 3 "1291TAX". The Tax Return has NO Form 8621 preview today, so "one preview
        per fund" is NOT built - N-34 (g). What waits: N-34 (g), (j), (k).
    (7) O15 Form 8990 - add "Are you a small business (not limited yourself)?". New saved field and migration APPROVED. BUILT
        2026-12-13 (V747; a Yes: your own business interest is not limited, Form 8990 only for a partnership's interest, with
        no 30% test). What waits: N-34 (l), (m), (n).
    (8) N-13 (d) Mortgage points / interest - each box takes its amount from the Forms 1098 on its own. BUILT 2026-12-13
        (a typed amount, 0 included, replaces the statements' amount of that box only). What waits: N-34 (c).
    (9) N-16 (a) Adoption, earlier-year employer benefits for an ordinary U.S. child with nothing this year - you asked what the
        IRS rule is and what TurboTax / H&R Block do. IRS (Instructions for Form 8839, 2026 draft): Part III applies only with
        benefits this year, a special-needs child final this year, or a foreign child final this year; the earlier-year amount
        only lowers the per-child limit; the foreign-child worksheet is the one case where earlier-year benefits count alone.
        Competitors: not checked. I said I will apply "ignore the amount, with a notice" unless you object. BUILT 2026-12-13
        (notice ADOPTION_EARLIER_YEAR_BENEFITS_NOT_USED_CHILD_n; an amount entered for THIS year with no Form W-2 code T still
        stops the return). The pinned test was reversed and renamed.
    (10) N-16 (b) Social Security back payment on SEPARATE returns - your spouse's screen asks the earlier-year question (joint
        returns keep it on the Family Head's screen). BUILT 2026-12-13 (saved in the spouse form's existing
        `electsLumpSumElectionMethod`; no new field). What waits: N-34 (d), (e).
    (11) N-13 (b) A Form W-2 with a blank SSN on a joint return - STOP the return until the SSN is entered (differs). BUILT
        2026-12-13 (`JOINT_W2_MISSING_EMPLOYEE_SSN`, cannot be overridden; a return that is not joint is unchanged). What waits:
        N-34 (s), (t).
    (12) Blanks that STOP the return, each with a required mark: the filing status; the digital assets question; the mailing
        address (differs - I recommended a checklist reminder); a designee "Yes" with a blank name / phone / number (differs - I
        recommended a notice). BUILT 2026-12-13: four messages that cannot be overridden (`FILING_STATUS_MISSING`,
        `DIGITAL_ASSET_QUESTION_UNANSWERED`, `MAILING_ADDRESS_MISSING`, `THIRD_PARTY_DESIGNEE_INCOMPLETE`), the marks on the
        address boxes and on the three designee boxes (only for a Yes). EXCEPT: a foreign address is not asked for its
        country, because the screen cannot save one today - N-34 (o). What waits: N-34 (o)-(r), (u)-(x).
    (13) N-13 (a) and N-16 (f) Remove spouse - keeps your spouse's screens and statements and says so (screen 8, not built yet).
    Screen answers (built in the Personal screens work, history 2026-12-13T05:30, unless marked):
    (14) The election fund and designee questions are optional (unanswered = No). Occupation is not required. The designee screen
        stays in Personal. The designee help KEEPS "your preparer" (differs).
    (15) Your spouse's tab speaks ABOUT your spouse: "About your spouse", "Your spouse's address", "Someone who can talk to the
        IRS for your spouse".
    (16) A U.S. territory address is not pre-answered Yes for the main-home question.
    (17) The designee's number may be any five digits, 00000 included.
    (18) Digital assets on a joint return: the couple's No changes a leftover Yes in your spouse's own form.
    (19) Pointer screens on your spouse's tab (joint return) are removed from the sidebar and the checklist; one holding old
        answers stays until cleared.
    (20) A pre-set answer is saved ONLY ON SAVE (differs - I recommended Save or Next).
    (21) Phone "outside the U.S.": KEEP the tick (differs - I recommended working it out).
    (22) One shared two-button Yes / No control on every input screen: YES. About 200 radio groups. NOT STARTED (separate task).
    Still to ask you (you said: "lets deal with remaining questions for tomorrow morning"): address - your spouse's own email /
    phone on a separate return, "US address" or "U.S. address" and full State names, pre-answer on opening the screen, email from
    the sign-in, the ZIP table's source; designee - last year's 5-digit number refilled; digital assets - other signals that
    pre-set Yes; and N-9, N-10 D1-D4, N-11, N-13 (c) (e) (f) (g), O1, O2, O3, O9, O10, O11, O13, O14, O16, P1, P3, P4, P5,
    N-16 (c) (d), and the lists in N-17 to N-31.
N-33. **About you and Marital and filing status (screens 8 and 9, 2026-12-13; not committed, not deployed; no migration, no new column, no new saved field).** Built and joined to the app (history.md 2026-12-13T10:00). N-32 (13) "Remove spouse keeps the screens and statements and says so" is BUILT: one dialog, on the "Your household" list and on the spouse tab's button. What waits for you, each with my recommendation. "Screen" = the input screen that would change; none of these changes a Tax Return form or a tax statement unless it says so.
    **About you / About your spouse**
    (a) **Citizenship in two steps.** Today one question: "Are you a U.S. citizen, U.S. national or qualified alien?" A person who answers No may still be a qualified alien and not know the word. Two steps would be: "Are you a U.S. citizen?" - if No - "Which of these are you?" with the list (green card holder, refugee, ...). Example: a green card holder answers No to the first and picks "green card holder" in the second; the return treats that as Yes. Needs ONE new saved field (which group) and a migration. Recommendation: yes, when the next migration is made; until then the hint under the question names the common groups.
    (b) **A box for Jr / Sr / III.** Form 1040 has no suffix box; the IRS says to put it after the last name. Today the hint says so ("Jr, Sr or III goes after the last name, with no period"). A separate box would need a new saved field. Recommendation: no box - keep the hint.
    (c) **Should a BLANK Social Security number stop the return?** Today the screen marks the number required and shows a red line, but no message stops the return when it is blank (a blank date of birth does stop it). Example: a filer skips the number, presses "Work out my return", and gets a full return with no number on it. Recommendation: yes, stop it, with the message "Enter your Social Security number (or ITIN) on the About you screen" - it joins your N-32 (12) list of blanks that stop the return. Care: many test seeds have no number for a dependent; this is for you and your spouse only.
    (d) **"I served in a combat zone" ticked under What happened in 2026.** Today the tick only makes the question appear on About you (in "Less common situations"); the Form 1040 "Combat zone" box is checked from the answer there. Should the tick check the box by itself? Example: a soldier ticks the row and never opens About you - today the box stays empty. Recommendation: yes - the tick answers the question Yes (shown on About you as answered, changeable there). No new field.
    (e) **Hide "Does your card say Not valid for employment?" when citizenship is Yes.** A U.S. citizen's card never says it. Recommendation: yes, hide it for a Yes (keep it while a Yes is already saved there).
    (f) **Help icon colour.** The help icons, the radio dots and the library's buttons are green (the component library's own colour); the app's colour is navy / indigo. Changing it is one theme setting and changes EVERY screen. Recommendation: yes, set the library's primary colour to the app's indigo once, then look at ten screens.
    (g) **The wording about name characters.** Today, under a name with an accent or a dot: 'An e-filed return takes only letters, spaces and hyphens in a name. Type it as "Jose".' The app does not e-file yet. Recommendation: keep the check, change the words to "The IRS's records take only letters, spaces and hyphens in a name."
    (h) **Your spouse's citizenship mark on a joint return.** The required mark appears on your spouse's question only when the stopping message names the spouse; on a joint return the message names you first. Example: both blank - you answer yours, work out again, and only then your spouse's question gets its mark. Recommendation: on a joint return mark both questions as soon as the credit is on the return.
    (i) **Occupation.** Not required (your decision); "Still needed" no longer lists it. Form 1040 has the box and e-file wants it. Recommendation: when filing is built, ask for it on the filing step, not here. Nothing to decide now.
    (j) **The top button still says "Compute return".** The word rule says "work out". The button is on every page and some 300 tests click it by name. Recommendation: rename it to "Work out my return" (the checklist's own words) in one separate change.
    **Marital and filing status**
    (k) **The screen now saves the facts in more cases** (no new field): "married on December 31" for every status, "when you lived together" for any married answer, "paid more than half the cost of the home" whenever it is asked, and the date of death when you answer "my spouse died in 2024 or 2025" - also when you then choose single or head of household. I checked every place the calculation reads them: each one looks only for the status that asked the question before, so no return changes (a test computes each household both ways). Recommendation: keep it - the answers are there again when the person comes back. Tell me if you would rather save only what the chosen status needs.
    (l) **"A child or relative lived with you"** is worked out from the dependents on the return (relationship and months), not asked. Example: your sister is not yet added - the screen says "Add the child or relative who lived with you under Your household" instead of asking Yes / No. Recommendation: keep it worked out; a Yes / No would be a second place for the same fact.
    (m) **The nonresident-alien answer on separate returns.** Today the answer is saved only for a married head of household (and inside the joint choice "treat my spouse as a U.S. resident"). On married filing separately it is asked (it decides whether head of household is open) but not saved, so it is unanswered again after a reload. Saving it there is NOT neutral: the earned income credit and Form 8938 rules read a Yes whatever the status. Recommendation: save it for married filing separately too, AFTER the two rules are checked against the IRS text for that case - a small task; say yes and I do it.
    (n) **Where adding a dependent lives.** "Add dependent" on this screen opens the dependent's full screen on a new tab and comes back with "Back to Marital and filing status". A quick add (name, relationship, date of birth, months lived with you) on this screen would be faster but is a second place to enter a dependent. Recommendation: keep one place; no quick add.
    (o) **Should Remove spouse offer to delete their tax statements?** What I found: a Form W-2 left behind by a removed spouse IS counted in the income of a later single return (wages 70,000 + 40,000 = 110,000 in my test), and the return is then STOPPED by the message that a statement belongs to nobody on the return - so a wrong return is not produced, but the filer must find and delete each statement. Recommendation: yes - the dialog lists the spouse's statements with one tick "Also delete these n tax statements"; unticked keeps today's behaviour. (I tested a Form W-2 only; other statement types are not checked.)
    (p) **The spouse's own screen wins over a typed name / number.** On married filing separately, when "About your spouse" holds the name and number, this screen shows them as a line and saves those - a different name typed here earlier is replaced. Recommendation: keep (one answer, one place).
    (q) **A spouse who died during the year, living apart, with a child.** The screen offers married filing jointly or separately only (the IRS: you count as married for the whole year). Head of household for the survivor as "considered unmarried" is not offered. Recommendation: keep - Pub. 501 gives the year of death to a joint or separate return; head of household can start the next year.
    (r) **Community property on its own screen.** The questions sit at the end of this screen, for married filing separately only (five percentages). Recommendation: leave them here until Form 8958 gets its own input screen.
    (s) **One "Compare both ways" button instead of the separate-returns panel.** Today: a panel with "Work out separate returns" (makes two lasting returns) and a sentence that points to "Compare filing options" on Form 1040 (a one-time comparison). Recommendation: yes - one button here that runs the comparison and shows the three totals, with "File separately" as the choice after it; the lasting returns then follow the status, with no second switch.
    (t) **A married status with the answer "not married".** A person can leave the screen saying "not married" with married filing separately still chosen (the screen shows a red line, saving is never refused). The calculation has no message for it. Recommendation: add a stopping message ("You answered that you were not married, so you can't file as married filing separately"), as single-but-married already has.
    (u) **"Family Head" in sentences.** The first tab now reads "You" until a name is saved, but many sentences still say "on the Family Head tab". Recommendation: say "on your own tab" in a later wording pass.
    **To do, no decision needed:** the home-cost answer is now listed under "Still needed" for head of household (the screen marked it, the checklist did not); the date of death for a qualifying surviving spouse is marked on the screen but not yet listed on the checklist (it may also come from the spouse's screen); "Delete selected" on the person tabs should read "Remove spouse" / "Remove dependent"; long questions push their help icon to the far end of the line; after a reload the app did not always reopen the page I had left (seen twice in a probe: it opened About you or Last year's return) - not looked into.
N-34. **Six figure fixes from your answers (N-32 items 1, 3, 5, 8, 9, 10; built 2026-12-13; not committed, not deployed; no migration, no new column, no new saved field).** Details in history.md 2026-12-13T12:30. What waits for you, each with my recommendation. "Screen" = the input screen that would change; none of these changes a Tax Return form or a tax statement.
    (a) **Child and dependent care - combat pay for people with NO employer care benefits.** The Yes / No built now sits in the employer-benefits part of the screen (your earlier answer Q69: "for the credit only" matters when there are benefits). A filer with combat pay and no employer benefits still counts it by typing it into "earned income not in Form W-2 box 1" - so that filer still types the Form W-2 amount. Example: Form W-2 code Q $2,000, no box 10: today type 2,000 in that box. Recommendation: show the same Yes / No (amount read from the Forms W-2) to every filer whose Form W-2 has code Q, and keep the other box for pay that is not combat pay. No new field (the same saved amount), but it changes where the question sits, so it is yours to decide.
    (b) **Child and dependent care - combat pay for the BENEFITS side (Form 2441 lines 18 / 19).** The IRS gives a second, separate choice: count the combat pay for the exclusion of employer benefits too. Today that is done by typing it into "earned income not in Form W-2 box 1" (it then counts for both). A proper Yes / No needs ONE new saved field per person and a migration. Example: spouse earns $1,000 and has $2,000 of combat pay; employer benefits $2,000: with the choice all $2,000 stays out of income, without it only $1,000. Recommendation: yes, with the next migration; until then the help says how to do it, and a notice warns when the same pay seems to be counted twice (FORM_2441_COMBAT_PAY_MAYBE_COUNTED_TWICE).
    (c) **Mortgage points typed LOWER than the Forms 1098 box 6.** Each box is now on its own, so typed points replace the statements' points. When the typed points are less than box 6, the older notice "Your Forms 1098 show $X ... but $Y is entered" still shows (it compares the two totals). Example: box 1 $12,000, box 6 $3,000, points typed $1,500: line 10 is $13,500 and the notice says $15,000 against $13,500. That is true, so I left it. Recommendation: keep.
    (d) **Social Security back payment - a Yes left on your spouse's screen after changing from separate returns to a joint return.** On a joint return an older rule counts a Yes from EITHER spouse's form (D-6c-1), and the question is asked on the Family Head's screen. A Yes saved on your spouse's screen while you filed separately stays saved until that screen is saved again (Save clears it on a joint return). Example: separate returns, spouse answers Yes; you change to a joint return and answer No on your screen: the joint return still uses the earlier-year way (only when it lowers the tax, so it cannot cost you). Recommendation: on a joint return let the Family Head's answer decide when it is answered - a one-line backend change that reverses the pinned test `LowMediumG2Test` (lines 131-138), so it needs your yes.
    (e) **Social Security back payment on separate returns - "Does the notice show how much is for each year?"** The Family Head's screen asks this second question after a Yes; it changes no figure. I did not add it to your spouse's screen. Recommendation: leave it off (and consider removing it from the Family Head's screen in that screen's review).
    (f) **IRS drafts used.** Form 8396 (2026) and the Instructions for Forms 8839, 2441, 1040 and Schedule A are IRS drafts - re-check the quoted sentences when the final texts are out (N-20 (d)). Pub. 915 is not in `docs/books/2026`; the worksheet steps used for the Social Security test are the 2025 edition's.
    **From the four fixes with a new saved field (N-32 items 2, 4, 6, 7; built 2026-12-13, V744-V747; history.md 2026-12-13T16:00).**
    (g) **Form 8621 on the Tax Return - there is no preview to repeat.** You approved "one preview per fund". The Tax Return list has never had a Form 8621 (Information Return by a Shareholder of a Passive Foreign Investment Company or Qualified Electing Fund): only the blank IRS PDF and its field map exist, and the tax reaches Form 1040 line 16 directly. So nothing was repeated per fund, and I did not draw a new form without your look at it. Example: two funds on "Other taxes (rare cases)" - line 16 box 3 shows the total $8,603, but no Form 8621 is listed under Tax Return for either fund. Recommendation: yes, build it as its own job (a new Tax Return form, one copy per fund card, Parts I and V filled from the card: name, dates, lines 15a-16e), by the staged way used for Form 982. Until then the figures are right and a filer attaches their own Forms 8621.
    (h) **Amount at risk for a K-1 business you DO run (nonpassive).** The per-K-1 box limits the losses that go through the passive rules (the screen is about those). A nonpassive partnership loss is limited only from the Schedule K-1 items K and L; a nonpassive S corporation loss has no at-risk limit at all. Example: you run S corporation A, loss $20,000, $5,000 at risk: all $20,000 is deducted. Recommendation: let the same per-K-1 amount limit a nonpassive K-1 too (no new field - the row is already saved by K-1); it changes figures for nonpassive owners, so it is yours to decide.
    (i) **An amount at risk typed for a partnership that also shows items K and L.** The typed amount now wins over the amount worked out from the Schedule K-1 (items K and L are only an estimate of the amount at risk). Example: items K and L give $5,000, you type $12,000: $12,000 is used. Recommendation: keep, and the help says a blank box uses the K-1 figures.
    (j) **A PFIC fund you own jointly with your spouse.** A fund entered on both tabs with the same dates and amount is counted once, with a notice; a fund entered on both tabs with different amounts is counted twice. Recommendation: keep (the IRS lets joint filers file one Form 8621 for a jointly owned fund); the help says to enter a joint fund on one tab only.
    (k) **PFIC interest (Form 8621 line 16f) and section 1294 interest stay one box for all funds** (Schedule 2 lines 19a / 19b on the same screen). The interest is not worked out by the app. Example: fund A interest $300, fund B $120: type $420. Recommendation: keep until the Form 8621 preview is built (g), then move line 16f onto each card (a field move, your yes needed).
    (l) **Form 8990: the first question now overlaps the new one.** The first question still reads "Are you limited - gross receipts over $32 million, or a tax shelter - or did a partnership report excess business interest expense to you?", and the new one asks "Are you a small business?". Recommendation: shorten the first to "Do you have business interest to report on Form 8990 - because you are over the $32 million test or a tax shelter, or because a partnership reported excess business interest expense to you?" in that screen's review (wording only).
    (m) **Form 8990: a small business with business interest carried from a year that was NOT done in this app.** With a Yes the own-business boxes are hidden, so a carryforward typed by hand has no box; one brought in from last year's return here is deducted in full. Example: $6,000 carried on a 2025 return done elsewhere. Recommendation: show one box "Business interest you could not deduct in earlier years" to a small business (the existing line 3 field - no new field), deducted in full.
    (n) **IRS texts to re-check.** The Instructions for Form 8990 in `docs/books/2026` are Rev. December 2025 (2025 line numbers, $31 million); the $32 million figure is from the Instructions for Schedule F (2026 draft). The Instructions for Schedule A (2026) giving the two medical mileage rates are an IRS draft, and no IRS notice on the 2026 mileage rates is in the folder - re-check both when the final texts are out. The Instructions for Forms 8621 and 6198 are continuous-use editions (Rev. December 2025 / November 2025).
    **From the five blanks that stop the return (N-32 items 11, 12; built 2026-12-13; history.md 2026-12-13T18:00).**
    (o) **POSSIBLE DEFECT, found on the way - a foreign address cannot be saved with its country.** "Your address" offers the country by its full name ("France"); the saved column takes 2 characters, so Save answers "A value you entered is too large (or too long) to save" and NOTHING of the address is saved (a 2-letter code is refused too). Example: Alex in Toronto picks Canada, presses Save - the street and city are lost as well. Because of this the new address stop asks a foreign address only for the street and the city, and the Country box has no required mark. Fix needs a migration (one column made wider, its link to the country table removed) - not allowed in this task. Recommendation: approve the migration; then the country joins the stop and gets its mark (Form 1040: "do complete the spaces below that line (Foreign country name ...)"). Screen: Your address, Your spouse's address.
    (p) **A designee number that is not five digits.** The stop is for a BLANK name, phone or number (your words). A number of 3 digits passes and would print in the 5-digit box. Example: "123" saved - the return is worked out. Recommendation: stop it too ("the 5-digit number has only 3 digits"). Screen: Someone who can talk to the IRS for you.
    (q) **Your spouse's filing status on separate returns.** The spouse's screen marks "Your spouse's filing status" required and the checklist lists it, but a blank one does not stop anything: the spouse's return is worked out as married filing separately. Example: you choose married filing separately, your spouse's choice stays blank - both returns are worked out. Recommendation: keep working it out (the only other choice is head of household, which needs its own answers) and take the mark off; or say "stop it" and I add the message.
    (r) **A dependent's own return** is not stopped for an address or the digital asset question: a dependent's tab has no such screens. Form 1040 asks both of every filer. Recommendation: the dependent's return takes the household's address (say yes and I build it); the digital asset question goes on the dependent's "About" screen when that screen is reviewed - until then nothing stops.
    (s) **Box a on the Form W-2 screen has no required mark.** The stop is new, but a statement form's layout was not to be changed in this task. Also: a box a that shows only the last four digits (***-**-1234) and fits both spouses or neither is treated as blank, as on separate returns. Recommendation: add the mark to box a for a joint return when the Form W-2 screen is next touched; keep the last-four rule.
    (t) **Two older notes on a joint return now always come with the stop** ("box 12 code TA / TP / TT but box a is blank", "left out of the excess social security credit"). They were kept because they say what the blank costs. Example: one W-2 with no SSN and code TP - three messages for one blank. Recommendation: remove the two notes on a joint return (the stop says it all).
    (u) **"Still to answer" on the address screens lists two things that stop nothing:** which country the address is in, and whether the main home was in the United States. (The second is read by the earned income credit rules, which have their own messages.) Recommendation: keep both listed - they are questions Form 1040 asks - but no required mark; or say they should stop the return too.
    (v) **Your spouse's own address, box unticked and every box blank:** the spouse's separate return then uses YOUR address, so nothing stops, although the boxes show the mark. A partly typed address does stop. Recommendation: keep (ticking the box again is the clean way to say "the same").
    (w) **Dates of birth can still be overridden.** "Your date of birth is required" stops the return but "compute anyway" passes it; the five new blanks cannot be passed. With both missing, the first dialog lists only the blanks that cannot be passed. Recommendation: make the two date-of-birth messages impossible to override as well (two lines; the tests that override them need a date).
    (x) **The Social Security number (N-33 (c)) is still not a stop** - it was not in this batch. Recommendation as there: yes, for you and your spouse.
N-35. **One shared Yes / No control (built 2026-12-13; UI only).** History 2026-12-13T22:30. What waits for you, each with my recommendation:
    (a) Yes / No questions drawn as a DROPDOWN (for example on Medicaid waiver payments) were not converted or counted. Recommendation: convert them too, each with its screen in the walk.
    (b) 18 two-answer choices that are not Yes / No questions keep their radios (U.S. / foreign address; a person / a business; car / van; take the credit / deduct; Form W-2 / Form 1099-R; and so on). Recommendation: give the true either / or ones the same two-button look with their own words, each with its screen; leave U.S. / foreign address as it is.
    (c) The Schedule K-1 statement forms keep their radios (statement forms mirror the IRS paper). Recommendation: leave.
    (d) No question has its own "Clear" (the control can show one). Recommendation: keep the section's Clear only.
    (e) The chosen button is filled, with no tick mark. Recommendation: keep.
    (TO-DO) the old `.radio-group` / `.radio-option` styles are now unused on about 100 screens - one clean-up pass. The Form 8949 "fit" unit tests wait on requestAnimationFrame and fail when the test browser window is hidden - make them not depend on it.
    (NOT VERIFIED) converted screens with no e2e run: Pensions, Social Security benefits, Jobs and wages, Standard or itemized deductions, Sales of investments, HSA, MSA, credit for the elderly, saver's credit, Form 8862, Form 8990, Other earned income, combat pay, Premium tax credit, the 20% deduction, most business credits, depreciation, installment sales, like-kind exchanges, passive losses, treaty positions, Forms 8283 / 8379 / 5405, Election campaign fund. Two e2e failures that exist with and without the change were not looked into: `personal-per-person-forms.spec.ts:274` and `line8-other-incomes.spec.ts:115` (375 where 365 is pinned).
N-36. **The 20 decisions that mattered - researched (IRS texts, TurboTax 2024 and H&R Block 2025 studies) and answered 2026-12-13.** Your rule of 2026-12-13: "for each question find out what is that IRS would want? What is that other software H&R block and TurboTax would do? Still cannot answer then ask me." "Settled" = by the IRS text, or IRS silent and both products agree; "YOU" = your answer of 2026-12-13. NOTHING below is built yet except where it says so. **Order (you, 2026-12-13, after asking whether I was going my own way): "fix those two now, then go back to screen by screen" - only (10) and (14) are built now (wrong figures today), plus the foreign-address fix; every other item WAITS until its screen comes up in the screen-by-screen walk of the review (the answer is kept here, so it is not asked again).** Not on file and read from irs.gov as excerpts: Pub. 915, Pub. 596, Pub. 514, Pub. 3; Pub. 501 not on file (Pub. 17 2025 used); the MeF business-rule text is not on file. The Instructions for Forms 1040, 2441, 8839, 8962, 8938, 1116 and Schedules 8812 / 3-A used are IRS drafts.
    (1) Blank Social Security number (N-33 (c), N-34 (x)). IRS: required on the filed return, silent on when software insists. TurboTax: "We'll ask you again before you file"; H&R Block: "we'll remind you again before it's time to file". YOU: work the return out and warn loudly (a must-fix item on Your checklist, "not ready to file"); the hard stop goes on the filing / print step when it exists. TO BUILD.
    (2) Designee number under five digits (N-34 (p)). IRS: "any five digits". Settled: STOP. TO BUILD.
    (3) "Not married" with married filing separately chosen (N-33 (t)). IRS: "if you are married at the end of 2026". Both products make the combination impossible. Settled: STOP. TO BUILD.
    (4) Blank date of birth (N-34 (w)). Both products demand it before the tax is worked out (H&R Block: "To continue your return, we need your date of birth"). Settled: cannot be passed. TO BUILD.
    (5) Spouse's filing status blank on separate returns (N-34 (q)). Pub. 17: "you must use this filing status unless you qualify for head of household status". Settled: keep married filing separately, take the required mark off, add a notice that says so. TO BUILD.
    (6) Form 8911, blank date placed in service (N-17 (h)). The date is line 5 of the filed Schedule A (Form 8911) and decides the June 30, 2026 cut-off; TurboTax requires it. Settled: STOP and mark required when a cost is entered. TO BUILD. To check with it: the code calls the date "line 6" (`Form8911ScheduleA.line6PlacedInServiceDate`); the Rev. December 2025 schedule prints construction on line 4 and placed in service on line 5.
    (7) Social Security back payment, "previously reported" blank (N-17 (g)). IRS: 0 is a valid value, silent on a blank. YOU: KEEP THE HARD STOP (I recommended a passable one). Only to do: the message says "enter 0 if none of that year's benefits were taxed".
    (8) A dependent's own return (N-34 (r)). IRS: "Do not leave the question unanswered" on every return, about the filer's own assets. YOU: add both now - the household's address (changeable) and the digital assets question on the dependent's About screen with a stop on a blank (a new saved field if needed: approved). TO BUILD.
    (9) Joint return, back-payment choice (N-34 (d)). One checkbox and one worksheet per return; both products ask once. Settled: the joint screen's answer decides; reverses the pinned test in `LowMediumG2Test`. TO BUILD.
    (10) **BUILT 2026-12-13 (history 2026-12-13T23:30).** Still open, for the Losses screen in the walk: carry the S corporation's disallowed loss to next year (a new saved field - recommended yes), nonpassive K-1s on the Form 6198 preview, and whether the limit should cover more than box 1. At-risk for a Schedule K-1 business you run (N-34 (h), (i)). IRS (K-1 instructions): "the basis limitations, the at-risk limitations, the passive activity limitations" in that order, for nonpassive losses too (Schedule E: "If the activity is nonpassive, enter any deductible loss from Form 6198"). Settled - a DEFECT today for a nonpassive S corporation loss: the per-K-1 amount limits it; a typed amount wins over the items K / L estimate, and the help calls the blank-box figure an estimate. TO BUILD.
    (11) Form 2441 combat pay (N-34 (a), (b)). IRS: three separate choices (earned income credit, the credit, the exclusion), each per person. Settled (a): the Yes / No shows to everyone whose Form W-2 has code Q. YOU (b): "yes to 11b, add the new saved field" - a second saved answer per person for lines 18 / 19. TO BUILD (migration).
    (12) "I served in a combat zone" tick (N-33 (d)). The instructions do not explain the Form 1040 box and it changes no figure; TurboTax asks once. Settled: the tick answers the question Yes, changeable on About you. TO BUILD.
    (13) Nonresident-alien spouse on separate returns (N-33 (m)). Form 8938 instructions (Example 11): joint assets count in full; Form 1040 instructions line 27a step 1 question 4: no earned income credit ("Otherwise, stop; you can't take the EIC"). Pub. 596 words its rule about the filer only - the two IRS texts differ; the Form 1040 instructions are followed (as already for a married head of household). Settled: save the answer, with a notice that the credit is lost and why. TO BUILD.
    (14) **BUILT 2026-12-13 (history 2026-12-13T23:30).** Adoption, same child on both spouses' screens (O2). IRS: a couple filing jointly is one "you" - one line per child with the couple's total ("other than your spouse if filing jointly"). Both products take one entry per child. Settled, and it REVERSES my recommendation: ADD the two amounts with a notice naming both ("if this is the same money entered twice, remove one"). One shared entry per child is left for the Adoption screen's review. TO BUILD.
    (15) Form 1116 paid / accrued differ between spouses (O14). One box per form; both products ask once in the form's flow. Settled: STOP when both have rows and the answers differ. TO BUILD.
    (16) Remove spouse (N-33 (o)). H&R Block lists and deletes; TurboTax leaves it manual. YOU: an optional tick "Also delete these n tax statements", list shown; unticked keeps them. TO BUILD.
    (17) Three questions removed (O9, O11, O13). YOU: remove all three, columns dropped with no data copy - the screen-level disability-pension Yes / No on Pensions (the per-Form 1099-R answer counts), the owner picker on Social Security back-payment rows, the immigration question on Premium tax credit (2026 draft instructions: the exception ended after 2025; keep the Marketplace-estimate route). TO BUILD (migration).
    (18) (a) Citizenship (N-33 (a)). Schedule 3-A line 8 needs only Yes / No. YOU: two steps AND save the group picked (a new saved field, migration); the list follows the Schedule 3-A chart with "none of these" = No; "lawfully present" is not a Yes. TO BUILD. (b) "Got it" on a note (N-31 (a), P5): neither product has a remembered dismissal. Settled: NOT built (reverses my recommendation).
    (19) Form 8621 on the Tax Return (N-34 (g)). IRS: "A separate Form 8621 must be filed for each PFIC", attached to the return. YOU: build it, one copy per fund, in stages like Form 982; you look at the layout before it ships. TO BUILD (own job).
    (20) Form 2555 "Claiming Waiver" (P3). IRS: the words in the top margin of page 1 and an attached explanation. YOU: print the words and collect the explanation (a new saved field, migration), printed as an attached statement. TO BUILD.
    **BUILT 2026-12-13 (V748, history 2026-12-13T23:30).** Also from you on 2026-12-13: the foreign-address fix (N-34 (o)) - "no migration of data is required. you can just delete all data. we are not in production." Backend part written (V748), not yet in the main copy.
N-37. **Adoption expenses (screen review, 2026-12-13; not committed, not deployed; no migration, no new saved field, no field deleted).** From the review page `ux-research/review-2026-12/forms/md/taxpayer__adoption-expenses.md` and the investigation of that screen. IRS text used: 2026 Instructions for Form 8839 (IRS draft).
    **Done.**
    (1) **One screen per joint return** (S46; IRS line 2: "other than your spouse if filing jointly" - a couple filing jointly is one filer). Asked once on your tab, worded "Did you or your spouse ...". Your spouse's "Adoption expenses" is a pointer: not listed on a joint return unless it still holds a child, an amount or a carryforward, and then it says so and offers Clear all (the joint return still ADDS those to yours - the merge and the notice `ADOPTION_EXPENSES_BOTH_SPOUSES_ADDED` stay for old data). On separate returns each of you has the full screen, and only there the three married-filing-separately tests show, with "lived apart the last 6 months" read from Marital and filing status and a failed test said in place.
    (2) **"Is the adoption final?"** is one question with three answers (Yes, in 2026 / Yes, in an earlier year / Not yet; an earlier year asks the year), saved on the existing two fields. It decides the cost boxes exactly as line 5 does (not final, U.S.: only 2025 costs, with a line that 2026 costs go on next year's return; final 2026: both; final earlier: 2026 only; foreign not final: none; foreign final 2026: "2025 and earlier years"). A box hidden by the answer stays while it holds an amount, marked "Not used on this return".
    (3) **A blank finality with costs now STOPS the return** - new blocking code `ADOPTION_CREDIT_FINALITY_REQUIRED`, overrideable like its neighbour `ADOPTION_CREDIT_FINAL_YEAR_REQUIRED`; if overridden, nothing is claimed for that child. It used to count the 2026 costs as if the adoption were final. Example: U.S. adoption not final, $8,000 paid in 2026, finality blank: was a credit worked out on $8,000; now the return stops on the "Adoption expenses" screen. Twelve e2e seeds in `form8839-adoption-credits.spec.ts` had costs and no finality; they now say "final in 2026" (same figures).
    (4) **A foreign child is never a child with special needs** (line 1 column (d): "The child was a citizen or resident of the United States ... (U.S. child)"; Example 4). The screen does not ask special needs for a foreign child (and clears a Yes when "foreign" is chosen); the return treats a saved "both" as foreign only, with the notice `ADOPTION_FOREIGN_CHILD_NOT_SPECIAL_NEEDS`. Example: foreign child, final 2026, both Yes, $0 costs: was a credit worked out on $17,670; now 0. With $5,000 + $4,000 earlier costs: 9,000. One old JUnit test pinned the wrong result and was corrected (line 1f now -5,000 through the foreign worksheet, was -17,670).
    (5) "Are you claiming the adoption credit for this child?" dropped (the return never read it); `claimsAdoptionCredit` is saved true when a cost is entered. The on-screen estimate and the limit meter are replaced by a result line from the last worked-out return (refundable part, nonrefundable part, carried to 2027, employer benefits left out of income), or "Work out your return to see it."
    (6) Remove child moves EVERY amount of the later children with them (it moved only this year's employer benefits: Ana $5,000 / Ben $9,000, remove Ana, Ben showed $5,000 and lost $9,000 on Save). A blank card in the middle is no longer dropped on Save.
    (7) Sharing the limit with someone other than a spouse is asked whenever a child has costs (it needed Form W-2 benefits). The S corporation and the shared questions no longer nag at Save (they stop nothing). The gate's No with entries saved keeps them and says "This screen still holds entries the return uses", with Clear all.
    (8) Words and help per the IRS: special needs = a State or Indian tribal government decided the child won't be adopted without assistance; foreign child = not a U.S. citizen or resident when the adoption effort began; earlier benefits = lines 20 + 24 of the last Form 8839; ITIN via Form W-7; $17,670 and $5,120 read from `GET /api/reference-data` (the refundable cap was added there - not a saved field). Pills, the amber "recompute" pill, the 8-second saved box and "Does this total look correct?" are gone; the Form W-2 rows link to each Form W-2. "Did you file Form 8839 for <name> for an earlier year?" opens the lines 3 + 6 and lines 20 + 24 boxes. The "unable to care for themselves" question shows only for a child 18 or older.
    **Waits for you.**
    (a) **N9 - this year's employer payment taken off last year's costs.** For a U.S. adoption that is not final, line 5 holds the 2025 costs; the app subtracts the 2026 Form W-2 code T from them. Example: $6,000 paid in 2025; $5,000 paid in 2026, all by the employer; not final. App: line 5 = 1,000. IRS line 5 reading: 6,000 (the 2026 payment reimburses 2026 costs, which go on next year's return). Recommendation: subtract only the reimbursement of the years on line 5 (the 2026 code T then waits for the year the 2026 costs count). Changes Form 8839 line 5 and the credit; pinned today by `AdoptionScreenReview2026Test.n9...` (1,000).
    (b) **N16 - carryforward on a separate return when not married in the year the costs first counted.** The IRS sentence names only "married ... and you filed a joint return for that year"; the app also allows "not married that year". Recommendation: keep (a person not married then had no joint return to file; reading the sentence as a condition only on married people). Pinned by `AdoptionScreenReview2026Test.n16...`.
    (c) **Move "Adoption expenses" from Incomes to Deductions and credits?** It is mostly a credit (only the taxed employer benefits are income, line 1f). Recommendation: move it; the sidebar name stays. No figure changes; the e2e sidebar selectors change ('Income' -> the credits section).
    (d) **Fill lines 3 + 6 (and 20 + 24) from last year's return made here.** The carryforward is already brought forward at compute (`AdoptionCarryforward.seed`) but not shown on the screen with its source; the per-child earlier amounts would need last year's Form 8839 per child (a new bridge, maybe a new read). Recommendation: first show the bridged carryforward on the screen with "from your 2025 return" (no new field); the per-child prefill later.
    (e) **A special-needs child saved as "final" with no year** is still treated as final in 2026 (full amount), as before. The new question asks the year when "an earlier year" is chosen, but a blank year there saves the same as the old answer. Example: special needs, final in 2024, year left blank: full $17,670 credit instead of a credit on actual costs. Recommendation: stop the return when a special-needs child is final with no year (blocking, the screen marks the year required in that case).
    (f) **A failed U.S. adoption attempt**: the screen treats it as "Not yet" (the IRS rule: "treat those expenses in the same manner as expenses you paid for adoptions not final"), said in the note under the boxes. TurboTax has a "This was a failed adoption attempt" box. Recommendation: no new field.
    (g) **The same child on both copies when the spouse's copy has no number** still becomes two children (two limits) - only old spouse-copy data, now shown by the pointer. Recommendation: none beyond the pointer; the joint return no longer offers the spouse's screen.

N-38. **Owner answers 2026-12-13 for the next screens (researched first: IRS texts, TurboTax, H&R Block).** Not built yet unless marked.
    (a) Archer MSA / long-term care: TWO SIDEBAR SCREENS (owner, differs - I recommended one screen shown by part): "Archer and Medicare Advantage accounts" next to the HSA screen and "Long-term care payments" under income, each "Form 8853" on the second line.
    (b) Long-term care, joint return, both spouses paid for the same insured: share ONE per diem limit automatically (i8853, Multiple Payees: "the per diem limitation is allocated first to them"), with a notice. No new field.
    (c) Damaged or stolen business property, the recurring-casualty stop: NARROW IT - only for a passive activity; skipped when you actively run the business; the screen note gives a way forward.
    (d) Inherited business property: a Yes / No "Did you inherit this property?" per item - NEW SAVED FIELD AND MIGRATION APPROVED; Yes = held more than one year (i4684).
    (f) Dependent's tab, own support (2026-12-14): a young child's "did not pay over half of own support" is shown pre-answered No and changeable (H&R Block's pattern; TurboTax asks every child) - for a child under 19 or a full-time student under 24 with no income statements; asked plainly otherwise.
    (g) Adding a dependent (2026-12-14): ONE place - the top "Add dependent" button (both competitors); other screens link to it.
    (h) Self-employment and business (Schedule C), 2026-12-14: one LIST of businesses + one page per business; a blank line G (materially participated) STOPS the return; the July-December miles are required when business miles are entered (0 is valid); a "Which business is this for?" choice on each Form 1099-NEC / 1099-K when there are two or more businesses - NEW SAVED FIELD APPROVED (V751), placed outside the statement's box grid. Settled by research: the accounting method asked cash-first (both competitors), a business-code search with 999000 as fallback (both competitors).
    (i) Sale of business or rental property (Form 4797), 2026-12-14: a blank property kind and a blank cost STOP the return; NEW SAVED FIELDS APPROVED (V752): land / building split, "Sold to a related person?" (no loss deduction, section 267), the personal-use part of a home sold; section 1244 stock MOVES to Sales of investments and property; "Sales paid over several years" (Form 6252) is FOLDED INTO this screen (owner, differs - I recommended two screens linked).
    (j) Sales of investments and property, 2026-12-14: home sales get their OWN SCREEN (one per joint return, tests per spouse) and a NEW SAVED FIELD - the earlier-excluded-sale answer for each spouse (approved); Form 1099-B totals STAY on this screen (declined the move); futures and straddles (Form 6781) and opportunity funds (Form 8997) get their own screens; the Form 8949 box is worked out from plain answers. Settled by research: the routing questions go; the Form 8997 stop stays, reworded. Build after the Form 4797 build (section 1244 stock moves here).
    (k) Form 8814, 2026-12-14 (checked against the IRS texts and both competitors first, as asked): a FOSTER child cannot be elected for unless adopted (owner; 2026 Form 8615 instructions: "the term 'child' includes a legally adopted child and a stepchild" - foster not listed; Form 8814 instructions say only "your child"; neither competitor defines it); married filing separately, parents living apart: the parent the child lives with elects when that parent is "considered unmarried" (2026 Instructions for Form 8814 - settled by IRS text), otherwise the higher taxable income; a saved No while the child files their own return hides the screen (neither competitor contradicts it).
    (l) Child and dependent care (Form 2441), 2026-12-14: NEW SAVED FIELDS APPROVED - a disabled person who is not your dependent only because of the gross-income test; the provider and person for a 2025 bill paid in 2026 (Worksheet A lines 14a-15b); the full cost per person (only excluded benefits taken off); the provider address in parts; a provider-ID choice row (tax-exempt / military or LAFCP / would not give it) with an explanation box printed as the due-diligence statement. Settled by research: the spouse copy is a pointer on a joint return; Schedule H stays a link.
    (m) Depreciation, 2026-12-14: a saved "kind of asset" (NEW FIELD approved) that sets period, method and convention; four blanks STOP the return (used for, date placed in service, vehicle business-use %, which business); per-asset 2026 deduction shown from the worked-out return. Settled: earlier-year bonus counts unless elected out; "Add asset" on each activity screen.
    (n) Jobs and wages, 2026-12-14: the Chapter 11 questions move to About you, Less common situations. Settled: optional ticks, links for strike pay / other wage income, an "Add a Form W-2" link.
    (o) **BUILT 2026-12-14 (V756, history 2026-12-15T01:30; what waits: N-53).** Dividend income, 2026-12-14: NEW FIELDS approved - a per-payer list for dividends not on a Form 1099-DIV, restricted-stock dividends already in wages, box 5 held 45 days or less. Settled: nominee questions become an information line; "Have you entered every Form 1099-DIV?" removed (also on Interest income and Sales of investments and property).
    (p) Farm income (Schedule F), 2026-12-14: same rules as Schedule C (blank line E stops; July-December miles required); NEW FIELD approved - "Which farm is this for?" on farm statements with two or more farms; farm vehicles get the first-year and leased answers. Settled: one compact expense list.
    (q) Schedule J, 2026-12-14: blank base-year taxable income / tax STOPS the return; NEW FIELDS approved - "used averaging that year?" per base year, one Form 2555 question (replacing three), a spouse copy for separate returns.
    (r) Farmland rented (Form 4835), 2026-12-14: "Which farm is this for?" includes farm rentals; NEW FIELD approved - "Did you choose to report CCC loans as income?" (also Farm income). Settled: own sidebar item, section 179 allowed.
    (s) Combat pay, 2026-12-14: the user always picks (differs - I recommended pre-selecting the better answer); keep its own screen (differs - I recommended folding it into the EIC screen), listed only with Form W-2 code Q; code Q pre-answers "I served in a combat zone" (changeable); drop the dead combat pay columns.
    (t) Own children (dependent's tab), 2026-12-14: sidebar row renamed "{first}'s children"; student question only at 19-23. Capital gain or loss (dependent's tab): keep the closed Less common group; a Form 1099-R box 6 (NUA) also opens "Employer shares sold".
    (u) OWNER ANSWERS 2026-12-14 evening (for the overnight work - BUILD THESE):
        Adoption: N-37 (a) N9 FIX (subtract only the reimbursement for the years on line 5); N-37 (c) KEEP under Incomes (owner, differs).
        Dependent's tab: N-41 (a) SIX citizenship answers (Form 4547 pilot = U.S. citizen only, N-41 (b)); N-41 (c) Trump account for a child who is NOT your dependent - ADD NOW (owner, differs; new saved data); N-41 (e) ADD a "you probably must file" line from the dependent's statements against the 2026 limits.
        Schedule C: N-44 (a) statement total read-only + "income not on a form" box - DO NOW; N-44 (b) Form 4361 / at-risk carryover per business on Schedule C, total read-only on Self-employment tax options.
        Jobs and wages: a dependent's chapter 11 questions move to the dependent's Own tax return (closed group). My call: keep the employer-name match on the household-withholding stop.
        Child and dependent care: IRS wording "A provider abroad with no U.S. number" accepted.
        Casualties: N-39 (a) ONE merged "Something was damaged or stolen" screen (event, items, use; section 1033 replacement description / date) - its own job after the queue; N-39 (b) follow the 14-day / 10% personal-use rule (no split below it).
        Archer MSA: N-40 (d) DELETE the duplicate archerMsaDeductionLine23 box on IRA, student loan and other deductions.
    (v) OWNER ANSWERS 2026-12-14 late evening: merged casualty screen = EVENT FIRST (what happened, declared disaster + FEMA number, date), then the items lost in it (cost, value before / after, insurance, personal / business / rental use); a personal item outside a declared disaster gets a note and no figures unless the return has a personal casualty gain. Form 2555 vs foreign tax credit: show both results, the user picks (binding election, 5-year revocation rule). OVERNIGHT RULE: anything IRS text and both competitors leave unsettled -> build the choice closest to the IRS text and list it here for morning review; a NEW SAVED FIELD without the owner's yes WAITS (not built).
    (w) Income earned while living abroad (Form 2555), 2026-12-14 night: NEW FIELDS approved - waiver departure date, combat zone answer, several housing locations, Form 2555 lines 6 / 8a / 9 / 12 / 14 / 15, wages and business for one person; line 20a becomes GROSS business income; suggest the best 12-month period (user confirms); show exclusion vs credit, user picks.
    (x) **BUILT 2026-12-14 (V756, history 2026-12-15T01:30; what waits: N-53).** Sale of your home, 2026-12-14 night: NEW FIELDS approved - typed sale price when there is no Form 1099-S; the spouse's own earlier-sale date; depreciation before May 7, 1997 (also Form 4797 follow-up (a)). Your own earlier-excluded-sale answer REQUIRED when the sale has a gain. Spouse-tab row "Sale of your spouse's home" on separate returns. Settled: "every statement entered" check removed (dividends decision); the "I sold my home" situation maps to Sale of your home.
    (y) OWNER ANSWERS 2026-12-15 early: NEW FIELDS approved - full birth date for typed EIC children; "which farm" on Form 1099-MISC; "owned with your spouse" per casualty item (half each on separate returns, Pub. 547); Form 2555 explanation text per person (Claiming Waiver / line 15c); restricted stock dividends "of that, qualified". Schedule H STAYS under Incomes (owner, differs from both competitors). Combat pay: widen the About you help for hazardous-duty / direct-support code Q; replace the typed combat pay box on Child and dependent care with "add the Form W-2" (field delete); show the four combinations on a joint return when both spouses have code Q. Casualty: IRS day split for mixed-use property CONFIRMED (N-39 (b) superseded); section 1033 questions for a personal main home lost in a disaster. Schedule C: show last year's bridged at-risk total beside each business's box.
    (z) Health savings account (Form 8889), 2026-12-15: NEW FIELDS approved - inherited HSA with the value on the date of death; "for which year?" on Form 1099-SA code 2; a deemed-distribution tick (code 5). DELETE the typed HSA deduction box on IRA, student loan and other deductions (column dropped). The HSA screen STAYS under Incomes.
    (aa) IRA, student loan and other deductions, 2026-12-15: FIELD DELETES approved - line 24j housing box, the legacy line 12 total, the typed early-withdrawal penalty, the line 24f box (filled from Form W-2 code H), the typed IRA "amount to deduct" (line 20 worked out from the contribution). Jury pay given to the employer asked beside the jury pay on Other income. Keep Yes / No per part (no tick-list).
    (ab) Territory income (Form 4563 / Puerto Rico), 2026-12-15: NEW FIELDS approved - Puerto Rico 2-year question, excluded business gross income; NEW STATEMENT Form W-2CM; DELETE the total override and the unused day counts / employment dates; a full-year Guam / CNMI / USVI resident STOPS with "file with the territory".
    (ac) Installment sales (Form 6252, part of Sale of business or rental property), 2026-12-15: NEW FIELDS approved - note sold / cancelled / taken back; "used for" on other sales rows; interest on the note (carried to Schedule B); the AMT profit share. Last year's figures carry in and are shown with Change. Form 6252 line 19 carries SIX decimal places (owner, differs - I recommended 4).
    (ad) Interest income, 2026-12-15: NEW FIELDS approved - per-payer rows for interest with no form; borrower's name on a gift loan; adjustments tied to one statement; an other-adjustment row. DELETE six unread answers. Schedule B Part III STAYS on Interest income as explicit Yes / No.
    (ae) IRA distributions, 2026-12-15: KEEP two sidebar screens, rebuild per statement. DELETE the "entered every statement" keys, the "did you prepare the statement?" keys (statements shown instead), the year-end value / returned contributions asked twice (kept on IRA distributions), the three special-notation keys. NEW FIELDS approved - RMD waiver amount and reason; inherited IRA (spouse or not, year of death); HSA funding from a SEP / SIMPLE.
    (af) Like-kind exchanges (Form 8824), 2026-12-15: NEW FIELDS approved - exchange linked to its asset by id; land part of each side; value of each property received; disaster extension of the 45 / 180 days. An "Enter this as a sale" button (never automatic). The stops (blank value received, blank basis, missed deadline, unanswered intermediary) CANNOT be overridden; an overridden stop never drops the exchange.
    (ag) Form 2555 second review, 2026-12-15 (9 more figure / printed-line defects): NEW FIELDS approved - foreign pay on a Form W-2 and not on one as two amounts; line 13a / 13b answers. DELETE the unused "country of residence or presence" box. Revocation: warn with the 5-year rule and ask to confirm when last year had Form 2555. Settled by IRS text: no QBI deduction for a business carried on abroad.
    (ah) Form 8611 (low-income housing credit to pay back), 2026-12-15: the 2026-12-08 "do not change this screen" is REPLACED - the screen may change. NEW FIELDS approved - large-partnership Yes / No per K-1 building; an "already paid back" amount per building. DELETE the hidden legacy line 13 value and 13 dead columns. Forms 8586 / 8609-A (the credit itself): ADD NOW (owner, differs - I recommended later), as a build after the Form 8611 fixes.
    (ai) Lump-sum distributions (Form 4972), 2026-12-15: NEW FIELDS approved - a name on each participant's card; which excluded plan kind was ticked. DELETE four unused Form 1099-R copies. Show the tax each way (20% election / 10-year option / both), the user picks. List the screen only when relevant (saved answers or a non-IRA total-distribution Form 1099-R), with a link from the pension screen.
    (aj) Form 8828 (mortgage subsidy to pay back), 2026-12-15: no owner question was open; built from the IRS text - the sale is entered once on Sale of your home and read here; blank lines stop the return. FOR MORNING REVIEW: the dead column pf_line16_tax.schedule2_line13b_recapture_federal_mortgage_subsidy (field delete, not done).
    (ak) Medicaid waiver payments, 2026-12-15: NEW FIELDS approved - each row linked to its statement; "not taxed for another reason" per row. DELETE "Note to self", the row's copy of W-2 box 12 code II, the form-level "lived in your home" answer. The earned-income choice is shown both ways, the user picks.
    (al) IRA distributions build, 2026-12-15: the per-statement answers list (statementAnswers / pf_ira_income.statement_answers_json), added by the builder without prior approval, is APPROVED by the owner. Returned contributions are asked on the deductions screen (as built) and shown read-only on IRA distributions - owner confirmed.
    (am) Low-income housing credit (Forms 8586, 8609-A), 2026-12-15: BUILD EVERYTHING in slices (K-1 path, forms, owner screen, Form 8611 link). Form 8582-CR (passive credit limit): work it out AND print it now (owner, differs - I recommended printing in a later slice). NEW DATA approved: the sidebar screen "Low-income housing credit"; a shared building record; a building you own moves off the Form 8611 screen into it. The IRS PDFs were copied into docs/IRS-Forms/2026 and docs/books/2026 (owner approved).
    (an) Low-income housing credit build, 2026-12-15: all four slices built on branch screen-lihc (waiting to merge last). NOT BUILT, for the owner: Form 8582-CR for returns whose only passive credits are OTHER credits; Form 3800 Part V rows per entity; publicly traded partnerships; interests acquired before 1990; the credit for additions in years 11-15; the attached schedule for a fifth decreased building; worksheet rows and unused credits on the pay-back card filled from the records; the saved carry for other passive K-1 credits.
    (ao) Sweep 2026-12-15 after the Medicaid waiver merge (N-66 (m)): no other screen is fooled by a never-saved form coming back as {} - each decides first-visit from one key, not the whole record. Two small clean-ups, not defects today: (1) PersonalDataService.getPriorYearForm wraps last year's {} as "has data" (personal-data.service.ts ~393) - harmless now because every caller reads specific keys, but a latent trap; return null for {}. (2) Move neverSaved() from form-medicaid-waiver-taxpayer.component.ts to utils/ (or use utils/screen-relevance.ts holdsSavedAnswers) so new screens reuse it.
    (ap) Other earned income (line 1h), 2026-12-15: SPLIT the screen - Form 1099-R disability-pension and refunded-contribution questions move to Pensions per statement; a small screen keeps strike pay, foreign-employer pay and plan limits. NEW FIELDS approved - a dependent's own copy; sick or disability pay with no form; a part-year minimum retirement age amount; the loss on a refunded excess. DELETE the old Pensions disability Yes / No and confirmation, and the unused spouse-slot columns. Puerto Rico message reworded; foreign employer address waits for e-file.
    (aq) Other income (Schedule 1 Part I), 2026-12-15: DELETE the typed 8d / 8e / 8f / line 5 / 8p boxes, the "entered every form" blocker and statement Yes / No, 7 dead columns, and the typed line 24c box. NEW FIELD approved - "What is this?" per Form 1099-MISC box 3. NEW SCREEN approved - a dependent's own Other income.
    (ar) Other taxes (line 16 screen), 2026-12-15: return-level items asked ONCE on the Family Head's tab; education credit recapture MOVES to Education credits; the 22 Schedule 2 boxes become KIND + AMOUNT ROWS (owner, differs - I recommended a pick-list with no data change; new row list + delete of the 22 columns approved); DELETE 8 retired columns.
    (as) Pensions and annuities, 2026-12-15: ONE CARD PER FORM 1099-R (new per-statement rows; person-wide totals deleted); a dependent's own Pensions copy; the plan RMD waiver reason shared with the IRA one; DELETE the unread "before 59 1/2" and "not determined" questions and the statement flags; keep the line 5c write-in under Less common. N-71 (7) ANSWERED: the PSO exclusion reduces only line 5b / 1h, never a Form 4972 amount.
    (at) Rental property and royalties (Schedule E), 2026-12-15: blank participation STOPS the return with a loss (like farm rentals); IRS split method only; NEW FIELD approved - the QBI 250-hour safe harbor per property (with the statement); DELETE the "passive income not entered anywhere else" and "below fair rent" questions.
    (au) 2026-12-15: the old pso_* columns (unread since the PSO question moved to the Pensions cards) - DELETE approved, with the Pensions build. CORRECTION 2026-12-15: the open question was Schedule 2 LINE 13h (section 409A nonqualified deferred compensation), not line 17c - main session described the wrong line. Line 17c was already right (sum of W-2 box 12 codes A / B / M / N for both spouses, printed on 17c). Owner then chose the IRS way for 13h: 20% of every Form W-2 code Z / Form 1099-MISC box 15 amount for both spouses, worked out, PLUS a typed section 409A(a)(1)(B)(ii) interest amount (the part no form shows); the typed box asks only the interest.
    (av) Self-employment tax: special cases, 2026-12-15: farm at-risk carryover per farm only (typed total deleted); the Form 4361 question on each business SPLIT into ministry income / approved Form 4361 (new field); church employee income picked from the W-2 (new field, typed copy deleted); foreign-government pay as a Yes on the Other pay foreign-employer row (new field, typed amount deleted); the section 179 carryover as one box on Depreciable assets; two retired columns deleted.
    (aw) Social Security benefits, 2026-12-15: the lump-sum election is SHOWN BOTH WAYS and the user chooses (owner, differs - I recommended applying it automatically when lower); REMOVE the "entered every Form SSA-1099 / RRB-1099" question and its columns; DELETE three dead SSI columns, two retired manual overrides and the unread "notice shows each year" question; earlier-year income asked in one box.
    (ax) Social Security build follow-ups, 2026-12-15: a joint 2026 repayment after SEPARATE 2025 returns is refigured ONCE PER SPOUSE (each spouse's 2025 figures asked; no new field); box 2 (beneficiary SSN) on Forms SSA-1099 / RRB-1099 is REQUIRED - a blank stops the return with a message (no new field).
    (ay) MORNING-REVIEW ANSWERS 2026-12-15 (owner, in batches; full list in the scratchpad review_answers_2026-12-15.md, copied here):
        KEEP AS BUILT: N-55 (2), N-56 (a), N-57 (a), N-58 (a) and (f).
        TO BUILD: N-60 (a) stop a joint return when the territory-resident spouse has the larger AGI; N-62 (f) line 24f 25% of ALL the person's pay; N-62 (e) deduct an earlier excess absorbed by this year's room (Pub. 590-A); N-63 (i) NEW FIELD "more than one rollover in the 12 months before" + date; N-68 (i) a blank "both real property" stops; N-68 (e) the real section 121 tests inside an exchange; N-65 (2) the "outside the United States" answer required when Form 2555 uses the business; N-65 (7) the W-2 amount check counts line 1b household wages; N-70 (3) the share box on Sale of your home for every filing status; N-70 (4) "more than 9 years" (the anniversary day is inside); N-71 (1) ask a beneficiary line 5a as information; N-71 (3) the Form 4972 annuity value read-only from all combined statements; N-66 (d) taxable line 1d care pay is IRA compensation; N-66 (j) an unlinked W-2 / 1099 payment row stops; N-67 (4)/(15) Form 8582-CR for every passive credit and the disallowed part of every passive K-1 credit saved; N-67 (14) carried records get an owner; N-67 Q-3 Form 8582-CR uses line 16's tax method; N-67 Q-12 picking the building on a Form 8611 owner card required; (rvb follow-up, owner 2026-12-15) NEW FIELDS approved - the home-sale test answers (ownership / use dates, spouse use) on a like-kind exchange card when no Sale of your home row matches; DELETE the unread Form 4972 current_actuarial_value column; plus the "excluded gain on another home in the 2 years before?" answer on the swap card in the same case (NEW FIELD approved); N-72 (3) a dependent's jury pay given to an employer asked on the dependent's Other income; N-74 (4) NEW FIELD "Is this a 403(b)?" per card and 403(b) minimums combined; plus NEW SAVED AMOUNT "Of that balance, the part in 403(b) contracts" under "Employer plans that paid you nothing" so a 403(b) with no Form 1099-R joins the 403(b) group; N-73 (6) list Other taxes for a partnership / S-corp K-1 or a foreign-payer 1099-DIV; N-77 (5) Social Security rare sections in a closed Less common group; KEEP N-69 Q-8611-1 / Q-8611-2, N-71 (5), and the comparison panels stay separate (N-66 (k), owner, differs); DELETE pf_medicaid_waiver.notice_2014_7_home_sharing_exception_applies, the dead Form 8828 Schedule 2 column and bf_nonresident_statement_no_tax.
    (az) SECOND REVIEW ROUND ANSWERS 2026-12-15 evening (N-72 to N-80; detail in the scratchpad review2_answers.md):
        KEEP: N-73 Q2 (spouse leftover stop overridable), N-75 Q1 (safe-harbor grouping).
        TO BUILD: N-72 (4) business / farm cancelled debt per person; Other pay listed only on its own answers; the PSO exclusion limited to the plan it was picked for; line 24b asked beside 8l; N-73 Q5 each PFIC fund's 1291TAX shown on its card; N-74 (3) NEW FIELD a plan RMD waiver reason on the dependent's Pensions copy (owner, differs - I recommended leaving it); remove the old person-wide pension compute path; N-75 A14 a Form 1099-MISC rents / royalties notice; N-76 show EIC / ACTC / care credit / SE tax both ways before the optional-method choice; the CRP question only with K-1 code AQ; Q-rva-5 NEW FIELD split the workplace-plan rollover answer; N-80 (1) NEW FIELD the reduced-exclusion reason on a swapped home; N-80 (4) owners on the still-disallowed passive credit rows.
        CORRECTION: N-62 (f) line 24f is 25% of the pay FROM THE PLAN'S EMPLOYER (26 U.S.C. 219(b)(3)(B) -> 415(c)(3)(A)), not all pay - main session's question misstated the rule this morning; owner approved putting it back.
    (e) Found while checking: `line8-other-incomes.spec.ts` pinned 365 where the app gives 375 - a stale pin, not a defect: the shared e2e seed now saves filing status Single, so the $16,100 standard deduction leaves no taxable income and the NOL deduction (80% limit, Instructions for Form 172) is 0. Pins updated to 375; not run yet.
N-39. **Damaged or stolen business property - what waits after the screen review of 2026-12-14** (history 2026-12-14T02:00; N-38 (c), (d) BUILT).
    (a) One merged "Something was damaged or stolen" screen (event, then items, then use) replacing the casualty part of Standard or itemized deductions - changes where the personal figures are saved; both competitors use one topic. Recommendation: yes, as its own job, with the UI event block (cards grouped by event; today each card carries its event with a "same event" default).
    (b) Rental home also used personally - the help says answer Yes only above 14 days / 10% of rental days, the calculation splits by days for ANY personal days. Example: 300 rental / 10 personal days: under the help you answer No and the whole loss is in Section B; a Yes puts 96.77% in Section B and 3.23% in Section A. Pub. 527 is not on file; recommendation: fetch Pub. 527 into docs/books/2026 and follow it.
    (c) Section 1033 statement: replacement description / date are not asked (new fields). Recommendation: with the merged screen.
    (d) Mark the asset disposed of on the depreciation screen from here (writes another screen). Recommendation: no - the app already treats it as disposed at compute.
    (e) "Did you actively run it?" derived from a saved business link instead of asked. Recommendation: later (needs a saved link).
    (f) The situation label now covers thefts and business losses that are not disasters - say if you want the old label.
    (g) Seen on screen, not changed: on a rental building the "home also used personally" question and "Was this property also used personally?" both show until the first is answered. Recommendation: hide the second until the first is answered No.
N-40. **Form 8853 follow-ups after the two-screen split (2026-12-14; N-38 (a), (b) BUILT, history 2026-12-14T03:30).**
    (a) Last year's Form 8853 and the Form 5329 Archer excess carried in do not yet make the Archer screen relevant - needs a field on /api/prior-year-carryovers. Recommendation: add it.
    (b) Amounts that go to Schedule 1 line 8e outside the form (benefits from a contract that is not qualified; an MSA used as security for a loan) have no input, and a typed line 8e is replaced when Form 8853 is worked out. Recommendation: let a typed line 8e add to the worked-out amount.
    (c) An inherited MSA (value at death) has no input - a new field. Recommendation: add when a user needs it.
    (d) The duplicate Archer deduction box on "IRA, student loan and other deductions" (archerMsaDeductionLine23) - deleting it is a field delete; a message already covers a clash. Recommendation: delete it.
    (e) "Unextended due date" (draft form) vs "including extensions" (instructions): re-check when the final 2026 Form 8853 is out.
    (f) A "No" on one screen while the other part holds answers is not kept after reopening (no field). Recommendation: accept.
    (g) The joint shared limit covers the first insured / care period only, and takes the larger of the two reimbursement entries (not the sum). Recommendation: keep; the notice shows the figures used.
    (h) The sidebar is A-Z, so "Archer and Medicare Advantage accounts" is at the top of Incomes, not beside the HSA screen (the HSA screen links to it). Recommendation: keep.
N-41. **The dependent's tab - "About <name>" / "Add a dependent", and the new "Own tax return" and "Trump account" screens (screen review 2026-12-14; D1-D7 and N-36 (8) BUILT, history 2026-12-14T06:00; not committed; V750 added - needs a backend restart).** What waits for you, each with my recommendation:
    (a) **Six citizenship answers need one more saved value (D3 adapted).** The screen asks ONE question with four answers, because the saved fields are `citizenship` ('us' / 'canada_mexico' / 'other') and `usCitizenNationalOrQualifiedAlien` (Yes / No): a U.S. citizen, a U.S. national and a green card holder all save 'us' + Yes, so they are one answer ("A U.S. citizen, a U.S. national or a green card holder"), and "another U.S. resident alien" is 'us' + No / blank (a refugee answering the qualified-alien follow-up Yes reopens as the first answer - the same tax result). The six answers you chose need `dependent.citizenship` to carry 'us_citizen' / 'us_national' / 'lpr' / 'resident_alien' / 'canada_mexico' / 'other' (the column is varchar(16): no migration, only the saved values, DependentQualification, Form4547Compute and the screen; old 'us' rows re-asked - we are not in production). Recommendation: yes - it also fixes (b). Example: Mia, a green card holder born 2026, today gets the $1,000 pilot line 7 checked if you ask for it, because 'us' cannot tell her from a citizen.
    (b) **Form 4547 line 7 (pilot contribution) is "a U.S. citizen" only.** The app's test is citizenship 'us', which also covers U.S. nationals and resident aliens. Until (a), the screen asks "Do you want to ask for the government's $1,000 pilot program contribution ...? (only for a U.S. citizen child)", so the answer itself says the child is a citizen. Recommendation: do (a).
    (c) **A Trump account for a child who is not your dependent** (H&R Block allows it; Instructions for Form 4547: "you do not have to have claimed the child as your dependent"). Not built: the Trump account screen exists only on a dependent's tab. Recommendation: wait until a user asks - it needs a child record outside Dependents.
    (d) **"Does <name> need to file a tax return?" has no saved "No".** The answer is the existing own-return switch (D2: no new field), so the screen shows No whenever the app doesn't prepare the return - also before anyone answered. Recommendation: accept; a saved "No" would be one Boolean in own_return_json if you want "unanswered" shown.
    (e) **Filing limits worked out from the statements.** The screen gives the 2026 Chart B figures and says when the dependent has income statements on file; it does not add up wages / interest against $1,350 / $16,100. Recommendation: later, as a "you probably must file" line once the statements' totals per person are read in one place.
    (f) **The own-support "We assumed No" note** stays on screen after a Save (the Enter key in a date box saves the screen at once, so the note would otherwise vanish before it is read); reopening a saved record shows a plain answered No. Recommendation: keep.
    (g) **Less common situations holds the "Could someone else also claim <name>?" question for every age.** The review put it there; for a child of divorced parents it is common. Recommendation: keep it there (it opens by itself on a Yes) - the Form 8332 questions stay in "Living with you".
    (h) **The old toggle panel component** (components/dependent-own-toggle-panel.component.ts and its spec) is no longer used; deleting files was not allowed in this session. Recommendation: delete both.
    (i) **"Next for <name>" links** under About <name> open the Own tax return and Trump account screens (D7: one place to add a dependent, the top button - the other screens only link to it; nothing new added there). Recommendation: keep.
N-43. **Form 8814 - what waits after the screen review of 2026-12-14** (history 2026-12-14T14:00; N-38 (k) BUILT).
    (a) The other-spouse custodial exception reads your spouse's "paid more than half the cost of the home", which Marital and filing status asks your spouse only when your spouse chooses head of household; without it the higher-income test decides. Recommendation: leave (rare).
    (b) The yaml (yamls/child-interest-dividends.yaml) is stale: title, description (the entry is kept, electsForm8814 true / false), labels, and three missing fields (childNomineeAdjustmentLine2b, childK1PtepOrdinaryDividends, childK1PtepQualifiedDividends). TO-DO.
N-44. **Schedule C - what waits after the screen review of 2026-12-14** (history 2026-12-14T16:00; N-38 (h) BUILT).
    (a) Show statement amounts read-only with an "income not on a form" box instead of typed gross receipts? Recommendation: yes, later (example: Form 1099-NEC $6,000 shown + $1,500 cash typed = line 1 $7,500).
    (b) Form 4361 and the at-risk carryover are asked here (per business) and on Self-employment tax options (total); the calculation de-duplicates. Recommendation: per business here, the total read-only there.
    (c) Two or more businesses: the linked fill does not subtract the Form 1099-K personal-items amount (person-level). Recommendation: leave.
    (d) yamls for business-income (18 keys) and businessKey on the Form 1099-NEC / 1099-K yamls. TO-DO.
    (e) Form 4562-B (2026 amortization form) is not on disk; name it in the code 195 help once published.
    (f) The fishing question shows only for business code 114110. Recommendation: keep.
N-46. **Form 4797 and Sales of investments - what waits after the screen reviews of 2026-12-14** (history 2026-12-14T21:00; N-38 (i), (j), (x)).
    (a) Form 4797: Form 4797 follow-ups: (a) depreciation before May 7, 1997 not split out for the home sale exclusion (needs a field); (b) a "business-type Form 1099-S" trigger is impossible from the form; (c) yaml catch-up for business-property-sales-* and installment-sales-*; (d) only manual Form 8949 rows can be marked section 1244 (a Form 1099-B sale cannot); (e) 2026 line 27 qualified production property waits for the 2026 instructions (item 83).
    (b) **BUILT 2026-12-14 (V756, history 2026-12-15T01:30; what waits: N-53).** Investments: answered 2026-12-14 night in N-38 (x) - TO BUILD: typed home sale price with no Form 1099-S, the spouse's own earlier-sale date, depreciation before May 7, 1997, your own earlier-sale answer required with a gain, "Sale of your spouse's home" on separate returns, "every statement entered" check removed, the "I sold my home" situation mapped to Sale of your home. Kept: no saved tick for futures.
    (c) Tell the owner: V754 was used for the box A-L check (childcare's planned V754 renumbered at its merge); the Form 4797 installment_sale field was taken as implied by "fold installment sales in"; business_use_percent also serves equipment and vehicles.
N-47. **Sales of investments and property on a dependent's tab - what waits after the screen review of 2026-12-14** (history 2026-12-14T22:00:00Z).
    (a) The household component (form-capital-gain-loss) still has dependentId branches no tab uses now - remove them. TO-DO.
    (b) Sticky footer, reading column and relabels from the review page are not done. TO-DO.
    (c) yamls/7ab capital gain yaml lacks qofPriorDeferrals and involuntaryConversionIsLongTerm. TO-DO.
    (d) DONE at merge (owner 2026-12-14): a Form 1099-R with box 6 opens "Employer shares sold"; the closed "Less common situations" group is kept.
N-42. **"<name>'s children" on a dependent's tab - what waits after the screen review of 2026-12-14** (history 2026-12-14T22:30:00Z).
    (a) BUILT at merge (owner 2026-12-14): the household earned income credit takes a dependent's age from the full date of birth (January 1
        rule). LEFT: a typed child row on the Earned income credit screen saves only the year of birth, so a typed child born January 1
        is still a year too young. Recommendation: ask the full date on typed rows (a new field - your sign-off).
    (b) Schedule EIC "born after 2007" is printed from the year (the form's own wording) - leave.
    (c) A per-child result line on the screen is not built. TO-DO.
    (d) The gate question on Own tax return needs a new field - your call. The sidebar row is renamed "<first name>'s children" (done).
    (e) The student question stays hidden at 24+ (owner: keep).
N-48. **Child and dependent care (Form 2441) - what waits after the screen review of 2026-12-14** (history 2026-12-14T23:00:00Z; V762).
    (a) The D9 provider stop can be overridden. Recommendation: keep.
    (b) A "Someone else" row with no date of birth does not stop the return. Recommendation: make it a stop.
    (c) Worksheet A details missing is a notice, not a stop. Recommendation: keep.
    (d) A foreign provider's address: a country box only if you ask for one.
    (e) Move the screen out of Incomes (sidebar names) - your call.
    (f) Not traced: the joint merge of hasCareExpenses (an OR) may drop a Family Head No when the spouse's copy still holds data.
    (g) PriorYearCarryFill check / prefill the 2025 rows (Worksheet A). TO-DO.
    (h) Delete the "More than three" fields? Your call.
    (i) Typing a dependent's SSN in a "Someone else" row turns it into that dependent - fine?
    (j) yamls/1e childcare yaml is behind. TO-DO.
    (k) TELL OWNER: the LAFCP choice reads "A provider abroad with no U.S. number" (IRS wording, accepted N-38 (u)); the two new output
        columns keep the statement text.
N-49. **Jobs and wages (W-2) - what waits after the screen review of 2026-12-14** (history 2026-12-14T23:30:00Z).
    (a) yamls/1a-employment-income-taxpayer.yaml: add householdEmployers[], inmateWageW2Ids, inmateForm4852Indices, inmateWagesAmount,
        nqdcBlankBox11Amount; isMissingW2 required -> false; chapter 11 fields now asked on About you. TO-DO.
    (b) Pub. 926 (2026) is not on file - re-check the household employee thresholds when it is.
    (c) Owner answers applied: a dependent's chapter 11 on Own tax return; the employer-name match is kept.
    (d) e2e failing on main, not from this merge (seen 2026-12-14 at the merge): personal-per-person-forms - the dependent page object
        waits for an "About ..." heading but a new dependent's screen is "Add a dependent" (since the dependent's tab review, cd81008e),
        the UI-typed identity test never saves an address / digital asset answer (stops that cannot be overridden), and the Form 4852
        spouse 1099-R line 8a check; line1z-total-wages - two tests look for the old adoption finality radio (adoptionFinalByTaxYearEnd0)
        that the adoption screen review replaced. TO-DO (spec updates).
N-50. **Owner follow-ups of 2026-12-14 (adoption N9, Archer box, six citizenship answers, Trump account for a non-dependent, filing-need
    line) - what waits** (history 2026-12-15T00:00:00Z; V759).
    (a) Built closest to the IRS text - morning review: the sidebar name "Trump account for a child who isn't your dependent", always
        listed under Personal on the Family Head's tab.
    (b) The filing-need line reads Forms W-2, 1099-INT, 1099-DIV and 1099-B only (not self-employment Chart C $400, Form 1099-G, 1099-R,
        SSA-1099) - add when needed.
    (c) yamls/10-income-adjustments-{taxpayer,spouse}.yaml still list archerMsaDeductionLine23 - remove. TO-DO.
    (d) The relationship list follows the Instructions for Form 4547; a ward never gets line 7 (the screen says so).
    (e) Old saved 'us' citizenship values are asked again (not in production).
N-51. **Schedule C follow-ups - what waits** (history 2026-12-15T00:30:00Z; V760; answers N-44 (a) / (b)).
    (a) Built closest to the IRS text - morning review: V760 adds formsAmountNotBusinessIncome, which was not in the brief (IRS wins).
        Example: $25,000 Form 1099-K, $21,000 personal items sold at a loss, a $1,500 camera sold at a gain -> type $1,500; line 1 $2,500.
    (b) Form 4361 is still asked on Self-employment tax: special cases when no business says Yes - keep (IRS: it covers ministerial
        wages and the housing allowance too).
    (c) A carryover typed on one business stops last year's whole bridged total. DONE in part (add-on): last year's total is shown
        beside each business's box. Recommendation: keep as is.
    (d) yamls: grossReceiptsOrSales meaning, formsAmountNotBusinessIncome, drop priorYearBusinessAtRiskCarryforward. TO-DO.
    (e) Cleanup: SeCarryMfs (retired) lists the old key; GamblingBusinessW2g reads only the typed box. TO-DO.
N-52. **Depreciation - what waits after the screen review of 2026-12-14** (history 2026-12-15T01:00:00Z; V755). Built closest to the IRS text -
    morning review:
    (1) Assets placed in service before 09/28/2017: a blank special-allowance answer stays "not taken".
    (2) 50-year railroad grading: no special allowance and no section 179.
    (3) "Which business" with exactly ONE activity of that kind is filled in, not a stop (you said a blank stops - this differs
        literally; with two or more it stops).
    (4) The inside-improvement kind is straight line.
    (5) The result line shows section 179 before the business income limit.
    Left open: A-11 the joint mid-quarter test (Pub. 946 is not on disk); amortized costs behind their own Yes / No and a shared vehicle
    record need your decision; yaml catch-up; re-check the kinds and the 2026 rates when the 2026 Instructions for Form 4562 and Pub. 946
    are out.
    Wording (seen on the screen at merge): an asset's result line says "(bonus $3,000)" where the screen's questions say "special
    depreciation allowance" - use one word. TO-DO.
N-53. **Dividend income screen review and Sale of your home follow-ups - what waits** (history 2026-12-15T01:30:00Z; V756; N-38 (o), (x) and
    N-46 (b) are BUILT). Built closest to the IRS text - morning review:
    (1) ANSWERED and BUILT (add-on): restricted stock dividends - "Of that, qualified (in box 1b)".
    (2) The still-taxed gain from pre-1997 depreciation above the limit is not counted as unrecaptured section 1250 gain - check
        Pub. 523 when it is on file.
    (3) The spouse's earlier sale answered Yes with a blank date falls back to the row's date.
    (4) ESOP dividends over box 1a: a warning on the screen only.
    (5) A typed sale with no Form 1099-S asks the price only (the date and the property / services value already exist).
    Not done: one "Interest and dividends" sidebar group (your call); holding-period rows from Form 1099-B; a PFIC spouse nonexcess
    distribution under the Family Head (not traced). yaml catch-up for 3ab-dividend-income-* (incl.
    restrictedStockQualifiedDividendsInWages), capital-gain-loss and business-property-sales. TO-DO.
N-54. **Form 2555 screen review - what waits** (history 2026-12-15T02:00:00Z; V763). Built closest to the IRS text - morning review:
    (1) D5 - subtract line 50 too? Built: IRA compensation less line 45 only (Pub. 590-A: amounts you "exclude"; the housing deduction is
        a deduction). Example: self-employed 100,000 net, line 45 60,000, line 50 5,000 -> compensation 40,000 (not 35,000).
        Recommendation: keep.
    (2) D11 treaty list (Form2555Checks.TREATY_COUNTRIES) is from memory - Table 3 (IRS.gov/TreatyTables) and Notice 2026-25 are not on
        disk; put them in docs so the list and the locality figures can be checked (advisory only).
    (3) ANSWERED and BUILT (add-ons): the "Claiming Waiver" / line 15c statement text, its preview page, the mark and the page in the
        saved PDF.
    (4) The comparison works the whole return out twice (about 2x one work-out). Recommendation: keep it on the button only, as built.
    (5) Line 2b on separate returns is shown only on the Family Head's copy (16-tax-taxpayer is one value) - confirm how the spouse's
        separate return reads line 2b.
    (6) "Keep it taxable" also drops the housing exclusion in the comparison (no Form 2555 at all). Recommendation: keep - a
        housing-only Form 2555 can still be chosen on the screen.
    (7) BUILT 2026-12-15 (rva, V787, N-78): Built at merge, for your review: the stop FORM_2555_WAGES_NOT_IN_INCOME cannot be overridden and measures only Forms W-2 box 1,
        Form 4852 line 7a and the foreign-employer rows of Other pay that counts as wages. Pay that is in income through another entry
        (for example household wages with no Form W-2) would be stopped - the way out is to answer No only if it is in no entry. Say
        if another entry should count.
    Also: Form 2555 lines 2, 4a, 5a-e, 11, 21-22, 25 are still not asked (not approved); D5 was traced for the IRA deduction cap and
    IraExcessCompensation only - the saver's credit and Form 8606 are not traced; separate-return legs are not compared (household
    return only); Pub. 54 best-period text is not on disk (the suggestion follows Form 2555 line 16 and lines 31 / 38 only).
N-55. **Farm screens review - what waits** (history 2026-12-15T02:30:00Z; V758). Built closest to the IRS text - morning review:
    (1) ANSWERED and BUILT (add-on): "Which farm is this for?" on Form 1099-MISC box 9.
    (2) An unlinked farm statement stops the return but can be overridden (covers someone who typed the amount on the right farm by hand).
    (3) The Schedule J prefill splits the SE deduction by the share of farm profit in Schedule C + F profit. Example: $100,000 farm,
        $50,000 business, $7,065 deduction -> $95,290.
    (4) The former-passive-activity rule is also applied to Schedule C (the same Instructions for Form 8582 text).
    (5) D10: the farm rental's Form 4835 net before section 179 counts as business income for the Form 4562 line 11 limit (the crop-share
        lease is treated as a trade or business for section 179); its share follows the same proportional allocation as businesses and farms.
    Open items: (a) the return-level farm at-risk carryforward is not released against a fully at-risk farm; (b) the Schedule C line 31
    copy is not adjusted for the former-passive allowed loss (the line 3 total is); (c) Form 4835 gate split / read-only last-year
    carryovers not built; (d) Schedule J: derived worksheet questions; move the 2023 / 2024 answers when 2025 didn't use Schedule J; a
    farming K-1 listing; (e) yamls farm-income / farm-rental / farm-income-averaging need refreshing (cccLoansElection; vehicle leased /
    standardRateEntireLease / usedStandardRateFirstYear; baseYearNUsedScheduleJ; filedForm2555; drop baseYearNFiledForm2555; add the
    spouse yaml); (f) D10: a carryover-in (Form 4562 line 10) weighted onto a farm rental when it is the only section 179 participant
    shows the activity "schedule_f" on Form 4562 - check the printed form; (g) SCHEDULE_F_STATEMENTS_SEVERAL_FARMS_* is no longer raised
    (its UI rows are harmless leftovers - remove).
N-56. **Something was damaged or stolen - what waits after the merge** (history 2026-12-15T02:45:00Z; V761).
    (a) **IRS text over the owner answer N-39 (b) - morning review.** The answer (use the 14-day / 10% rule to decide whether a rental
        home's casualty is split) came from a question that wrongly tied that rule to the casualty split. The 2026 draft Form 4684
        Section B text on file says property "used partly in a trade or business and partly for personal purposes" is figured with "the
        personal part in Section A and the business part in Section B" - no day threshold - and Pub. 527 divides by days for any personal
        use. So the day split is KEPT and the help corrected. Example: a cottage rented 300 days and used personally 10 days, loss 30,000:
        300 / 310 = 96.77% -> 29,032 in Section B, 3.23% -> 968 in Section A (the 14-day rule would have put all 30,000 in Section B).
        Pub. 527 is not on file - fetch it into docs/books/2026.
    (b) The "gain elsewhere" check sees only this tab's items.
    (c) An item's stop names "item N" by its row on that tab; Section B's "property N" counts business rows only.
    (d) MixedUseSplit still seeds a spouse's mixed-use personal part on a non-joint primary return (older behaviour).
    (e) The repair-cost-for-decline shortcut has no box (values before / after only).
    (f) yamls (both business-casualties files): the event fields, usedIn "personal", collectible, replacement fields, ownedWithSpouse;
        the standard-deductions yaml drops the personal casualty fields. TO-DO.
N-57. **Combat pay screen review - what waits** (history 2026-12-15T03:00:00Z; V757, V765). The first three questions of the build were answered by
  the owner on 2026-12-15 and are built (the About you wording, no typed combat pay on Child and dependent care, the four pairs on a
  joint return).
  (a) **Qualified hazardous duty area - checked against P.L. 104-117 - confirm with Pub. 3 when on disk - morning review.** The owner
      answer said a code Q for a qualified hazardous duty area is a No on "Did you serve in a combat zone". Public Law 104-117 treats a
      qualified hazardous duty area as a combat zone for the section 112 exclusion and the section 7508 later dates, so the merge reworded
      the help and the pre-answer note: that service is a Yes; only direct support from outside a combat zone, in an area with no combat
      zone tax benefits, is a No. Example: an Army truck driver in a qualified hazardous duty area with code Q on the Form W-2 keeps the
      pre-answered Yes and the "Combat zone" box on Form 1040 (later dates to file and pay); a sailor supporting the zone from a port
      that gets no combat zone tax benefits changes it to No. Changes: the About you / About your spouse input screen (help and the line
      under the question); no statement or tax-return form changes.
  (b) **A warning when the earned income credit cannot apply either way** - built closest to the owner's words ("warn while code Q
      exists and no choice is saved"), so Your checklist warns even then. Recommendation: keep.
  (c) Pub. 3 and Pub. 596 (2026) are not on disk (docs/books/2026) - add them.
  (d) yamls not edited: earned-income-credit (add childDateOfBirth; childYearOfBirth follows the date), childcare (remove the typed
      combat pay amount), 1i-combat-pay (see the build notes).
N-58. **Nanny and other household employees (Schedule H) - what waits** (history 2026-12-15T03:15:00Z; no migration). Built closest to the IRS
  text - morning review:
  (a) **The EIN stop cannot be overridden.** The instructions say you need an EIN to file Schedule H. Example: a $30,000 nanny with the
      EIN blank stops the return until "12-3456789" is typed, or "Applied for" is ticked with 03/02/2026.
  (b) **The total is the last worked-out return's figure**, not an estimate in the browser. Example: before working out, "Work out your
      return to see it."; after, "$4,632 on the last worked-out return".
  (c) **"Who is the employer?" left blank, then Save**: the answers go to the Family Head's copy (the IRS rule for a jointly issued
      EIN). Example: Ana and Ben, joint return, Yes and nothing else -> saved on Ana's copy.
  (d) **Only family employees force line C to No**, even over an old saved Yes. Line C also counts 2025 quarters; someone paid only in
      2025 is listed with $0 wages to bring the question back. Example: a child under 21 paid $12,000 plus a 2025-only housekeeper ->
      add the housekeeper with 0.
  (e) **The pointer on Jobs and wages** says "Nanny and other household employees" (the names-table name), not "Household employees".
  (f) **A blank relationship is not a stop** (read as not related, the safe side); it is named in the Save line.
  (g) **Copying a provider from Child and dependent care copies the amount paid**; the screen says to check it is cash wages only.
  Owner decisions left: (h) move the screen out of Incomes into an "Other taxes you owe" group (it stays under Incomes for now);
  (i) federal income tax withheld per employee (a new saved field); (j) drop the retired pf_schedule_h columns total_cash_wages_* and
  is_credit_reduction_state; (k) a one-state California filer with line 12 No - check Worksheet 2 with a case; (l) "Same employees as
  2025?" carry-over; (m) whether Form 2441 adds the employer's share of employment taxes to care expenses (not traced); (n) Pub. 926
  (2026) is not on disk.
N-59. **Health savings account (Form 8889) screen review - what waits** (history 2026-12-15T03:30:00Z; V766). Built closest to the IRS text -
  morning review:
  (a) **A blank code 5 tick counts as deemed** (a blank is ON). IRS: "Any deemed distribution will not be treated as used to pay
      qualified medical expenses". Example: code 5 $1,000, medical costs $3,000 against $3,000 taken out -> $1,000 taxed + $200.
  (b) **An inherited HSA plus an own HSA give ONE Form 8889** with both (the IRS asks for a separate Form 8889 for each and a
      controlling one). Part I is kept when the person has own coverage or contributions. Rare; owner decision.
  (c) **A code 2 Form 1099-SA with no year answer stops the return**, even with no excess left this year (one click on the form fixes
      it; an override = an earlier year's money).
  (d) Married, last-month rule, self-only on December 1 after family months, 55 or older: line 7 counts the chart's family months only
      (family January-June + self-only December: line 3 4,825, line 7 500); an unmarried person in the same case gets 5,400.
  (e) "Death of HSA account beneficiary" across the top of Form 8889 is not printed (no layout change); the note says to write it on
      a paper return.
  (f) A typed "taken back out" amount and a "current" code 2 form are added together; a cross-check stop would be one more flag.
  (g) A disability / death amount and a code 5 amount on one return: the coded amount shelters only the part of line 16 that is not
      the deemed amount (the IRS text does not say how to order them).
  (h) Head of household "considered unmarried" counts as unmarried for the $9,750 chart amount.
  (i) The 2026 Instructions for Forms 8889 and 5329 on file are IRS drafts (July 21, 2026); Pub. 969 is the 2025 edition - re-check
      Form8889Limit, HsaPayouts and data/hsa-help.ts when the final texts are on file. HsaLastMonthRule.redetermined still uses the
      plain chart amounts. Line 4 does not include the other spouse's Archer MSA on a separate return.
  (j) yamls not edited: 8889-hsa (monthlyCoverage, inheritedHsa), 10-income-adjustments (delete hsaDeductionLine13), Form 1099-SA
      (excessContributionsYear, deemedDistribution).
N-60. **Income earned in a U.S. territory - what waits** (history 2026-12-15T03:45:00Z; V767). Built closest to the IRS text - morning review:
  (a) BUILT 2026-12-15 (rva, V787, N-78): **Joint return, one spouse a full-year resident of Guam / the Northern Mariana Islands / the U.S. Virgin Islands.** Built: a U.S.
      joint return on both incomes, the resident's territory Form W-2 on line 1a with its box 2 on Form 5074 / 8689, and a notice of the
      Pub. 570 ch. 3 rule ("file your return ... with the jurisdiction where the spouse who has the greater adjusted gross income ...
      would have to file if you were filing separately"). The app does not compare the two AGIs and does not stop when the resident
      spouse has the larger one. Example: Ana lives all year on Guam and earns $70,000; Ben lives in Ohio and earns $40,000 - by the rule
      they file with Guam, but the app works out a U.S. joint return and only says so. Decision: stop the return in that case, or keep.
  (b) Excluded capital gains or rents also entered on a Form 1099-B / 1099-S / the rental screen are still taxed with no notice (only
      wages, interest and dividends are compared with a statement).
  (c) Form W-2CM has no IRS PDF ("Forms OS-3710 and W-2CM are not IRS forms"): no export asset, no generated test statement, no upload
      test with a real image (mapping copied from Form W-2GU).
  (d) Puerto Rico has no employer list, so U.S. government pay typed as excluded Puerto Rico wages is not caught (American Samoa is).
  (e) Not prepared: Form 1040-SS, Form 8898, the territory's own return (the screen says so in a "do this yourself" box).
  (f) Pub. 570 for 2026 returns is not published: the help, the 2-year rule and the tax offices come from the edition for 2025 returns -
      re-read when the new edition is out.
  (g) A nonresident alien who is a bona fide resident of a territory (no standard deduction, no joint return) is not handled.
  (h) yamls: possession-residence-exclusion-taxpayer.yaml is stale and there is no spouse file (text in the build notes).
N-61. **Interest income screen review - what waits** (history 2026-12-15T04:00:00Z; V770). Built closest to the IRS text - morning review:
  (a) Form 1099-DIV got no statement-level adjustment (its only interest is box 12, tax-exempt). Example: a joint brokerage account with
      a sibling - the dividend share is still typed on Dividend income under "nominee".
  (b) "Tax-Exempt Interest" as the "other" row subtracts from line 2 only; the tax-exempt amount reaches line 2a only through a tax-exempt
      payer row (the help says so). Example: box 1 shows 1,000 of which 100 is municipal: row "Tax-Exempt Interest -100" and a
      tax-exempt payer row of 100.
  (c) Line 7b's country stops the return when FinCEN Form 114 is Yes and no country is typed; a dependent's own return has no country box
      (Kiddie income) - a new field later.
  (d) "Did the payer already reduce the interest" is one answer per return, so it also switches off a premium typed on one statement.
  (e) Subtractions larger than the interest: line 2 is 0 but the rows still show the full subtractions (they do not foot).
  (f) Part III required marks on the screen use what the screen knows (interest over $1,500, or a Yes); dividends over $1,500 alone do
      not light the mark - the return's stop still fires and names the answers.
  (g) The opening question stays even with statements on file (auto-answered, with the reason): a No is how someone says a statement
      on file is not theirs.
  (h) The gift loan's borrower name is not required (a blank prints "Below-market loan - borrower not entered").
  (i) Two people's nominee amounts print as one "Nominee Distribution" row (IRS: "show the total interest you received as a nominee").
  Not verified by the build: the section 7872 rate (3.82%), Pub. 550 / Pub. 1212 not on disk, the community-property split of the new
  statement amounts.
N-62. **IRA, student loan and other deductions from income - what waits** (history 2026-12-15T04:15:00Z; V768). Built closest to the IRS
  text - morning review:
  (a) **A Yes / No per part** (IRA, student loan, educator, alimony) has no saved field, so a "No" is not remembered (the part simply
      shows empty on reopening). Four booleans only if the owner wants each part closed until answered.
  (b) **A blank educator 900-hour answer stops the return** (can be overridden): the IRS makes it a condition. Example: $300 typed,
      question blank -> stopped until answered or overridden.
  (c) **A blank alimony recipient SSN can be overridden**, a blank agreement date cannot.
  (d) **A typed Form 8606 line 1 smaller than the phased-out part** stays as typed on this screen's own build (7,500 put in, 1,020
      allowed, 3,000 typed: line 1 3,000; the IRS figure is 6,480). IRA withdrawals (V771) settles it by the Form 8606 line 1 sentence.
  (e) BUILT 2026-12-15 (rva, V787, N-78): **An earlier excess absorbed by this year's unused room cannot be deducted** (Pub. 590-A allows it); the message says the return
      does not do it. Rare.
  (f) BUILT 2026-12-19 (rvd, N-82): BUILT 2026-12-15 (rva, V787, N-78): **Line 24f "25% of your compensation"** is read per Form W-2 (that employer's box 1). Example: W-2 A 10,000 with code H 4,000 and
      W-2 B 90,000 -> 2,500 today, 4,000 if read as all the person's pay.
  (g) Contributions to both a traditional and a Roth IRA on a joint return: the worksheet sends the filer to Pub. 590-A; the traditional
      deduction ignores the Roth amount except through the spousal compensation rule.
  (h) The line 20 result line on the screen is the return's total (both spouses), not each person's part.
  (i) The 2026 Instructions for Form 1040 on file are an IRS draft; Pub. 525 is the 2025 edition; Pub. 970 / Pub. 504 not on file
      (student loan MAGI for a Form 2555 filer not re-read). yamls/10-income-adjustments-*.yaml are stale (text in the build notes).
N-63. **IRA withdrawals - what waits** (history 2026-12-15T04:30:00Z; V771). Questions 1 and 2 of the build are answered by the owner
  (N-38 (al): statementAnswers approved; the returned contribution asked on the deductions screen and shown read-only here). Built
  closest to the IRS text - morning review:
  (a) **A waiver with no reason stops the return** (cannot be overridden); the IRS asks for "a statement of explanation". Example: 2,000
      asked to be waived, reason blank -> stopped.
  (b) **An HSA transfer with no coverage on the HSA screen stops the return** (cannot be overridden): without it neither the limit nor
      Form 8889 line 10 can be written.
  (c) With only a plan shortfall typed, Form 5329 shows line 52 = the shortfall and line 53 = 0 (shortfall 2,000 -> 52b 2,000, 53b 0,
      54b 500); the other choice is a stop until both amounts are entered.
  (d) The divorce-transfer statement lacks the former spouse's name and SSN (no field); the note asks the filer to add them.
  (e) Line 4c box 2 (QCD) stays checked when the offset uses up the whole exclusion (4b = 4a).
  (f) A QCD, a deduction and a phase-out in the same year: the QCD offset uses the first pass's final deduction; the phase-out is not
      run a third time (the IRS texts give no order; rare).
  (g) Roth cards ask "put back" and "HSA" only, not "to charity" (a QCD from a Roth IRA is legal but rare).
  (h) The Trump account "$5,000" on the card is typed in the template (no reference key); the Trump account card is still on this
      screen for a minor Family Head or spouse.
  (i) BUILT 2026-12-15 (rva, V787, N-78): "More than one rollover in the 12 months before" is not saved (no field): a Yes with the earlier date blank is blank again on
      reopening.
  (j) Old totals with no IRA statement are kept, shown in a note, and wiped only by a confirmed No to the opening question.
  (k) Not built: Form 8915-F and the three-year spread of a qualified disaster distribution; a beneficiary's own required minimum; Form
      8606 line 6 adjusted for a recharacterization after year end; a 60-day rollover check; a dependent's own return has no screen for
      an IRA Form 1099-R answer. The 2026 instructions on file are IRS drafts; Pub. 590-A / 590-B are the 2025 editions.
N-64. **Sales paid over several years (Form 6252) - what waits** (history 2026-12-15T04:45:00Z; V769). Built closest to the IRS text - morning
  review:
  (a) **"Note sold / cancelled / taken back" is four saved columns** (case, date, amount, costs), not one: Form 8949 needs the date,
      Pub. 537 the amount and costs.
  (b) **Form 6252 line 2a prints "INHERITED"** for inherited property (the Form 4797 instruction; the Form 6252 text is silent).
  (c) **Later years also stop on a blank "paid this year"** ("If you didn't receive any payments during this tax year, enter zero").
      Example: a carried lot with the box left blank used to show $0 income silently.
  (d) **Investment property's line 26 goes to Schedule D**, not Form 4797 line 4 (2025 Instructions for Form 4797) - recheck against the
      2026 instructions when published.
  (e) Section 1038 "payments received or considered received" uses Form 6252 lines 22 + 23 (Pub. 537 not read word for word).
  (f) The second gate question shows unanswered after reload when only one kind of row exists; a No on one gate question while the
      other is Yes leaves that kind's rows on the return with a note.
  Also waiting: an inherited property under "Other sales" has no "inherited" answer (a new field); real estate taken back - the three
  conditions are in the choice's wording, not asked one by one; the interest "same amount" rule; "Other sales" rows under two No
  answers are not kept while a linked sale is on the return; Amounts from earlier years does not name a sale still being paid;
  like-kind exchange notes keep their own record; a note disposition on Form 4797 is a synthesized amount (check how it prints);
  installment-sales yamls are stale.
N-68. **Property swaps (Form 8824) - what waits** (history 2026-12-15T05:00:00Z; V772). Built closest to the IRS text - morning review:
    (a) TELL OWNER: the link by id needed a fifth column, pf_depreciation_asset.asset_key (a row id for the asset list).
    (b) TELL OWNER: every stop that drops an exchange is now non-overrideable (26 codes), not only the four named.
    (c) "Enter this as a sale" is not offered for "held mainly to sell" and "only a personal home" (not Form 4797 property; the card
        links to the right screen). Keep?
    (d) The disaster answer: only the one-year outer limit is checked; the 120 days / the disaster's own extension period and "the
        due date of the return including extensions" are not. Reverse exchanges: Yes passes both dates with no limit check.
    (e) BUILT 2026-12-16 (rvb, N-80): Home-sale exclusion: $500,000 is used on every joint return (both spouses' use is not asked); no 2-of-5-year check and no
        check against Sale of your home. A home got in a like-kind exchange and sold within five years (section 121(d)(10)) is not checked.
    (f) Section 179 on improvement property given up is filled as depreciation above straight line (section 1250 rule on line 21);
        the section 1245 treatment of the section 179 part is not applied to an exchange.
    (g) Carried-over row when less than the whole old building carries (more land received): cost and depreciation taken are scaled;
        straight line then runs on the scaled cost, slightly off remaining basis / remaining period.
    (h) "It is not on that screen" saves no link, so FORM_8824_ASSET_NOT_LINKED (can be passed) can still appear for a same-named asset.
    (i) BUILT 2026-12-16 (rvb, N-80): A blank "both real property" Yes / No still passes (the screen lists it under Still to answer). Make it a stop?
    (j) "Actively run business" is still asked (not derived from the activity).
    (k) yaml catch-up: like-kind-exchanges-*.yaml lacks linkedAssetKey, landBasisGivenUp, landValueReceived, receivedProperties,
        deadlineExtendedByDisaster, receivedPropertyDepreciated, exchangeGroups, the value "personal"; the spouse yaml lacks every
        V405 / V544 field; title, gate label (literal years) and "required: true" on the gate are stale. depreciation-asset yaml: assetKey.
    (l) N4, the AMT adjusted basis of the property given up: not approved, not asked.
    (m) FORM_8824_BASIS_SPLIT_BY_VALUE has a row in flag-form-links.ts but is not raised - remove the row.
    (n) AMT, the 20% deduction's UBIA carry-over, state rules, the line 11c / multi-asset / election statements as attachments: not looked at.
N-65. **Form 2555 second review - what waits** (history 2026-12-15T05:15:00Z; V773). Built closest to the IRS text - morning review:
    (1) BUILT 2026-12-15 (rva, V787, N-78): `bf_nonresident_statement_no_tax` (the old combined line 13 answer) is no longer asked or read, but its column stays - its
        delete was not in the approved list. Recommendation: drop it (one changeset, entity field and two mapper lines).
    (2) BUILT 2026-12-15 (rva, V787, N-78): A3 - a business that Form 2555 uses but that is NOT marked "income from outside the United States" (the only business of a
        person, the question left blank) still gets the QBI deduction. Example: one unmarked design studio netting 110,000, Form 2555
        self-employed: Form 2555 takes its gross as line 20a, and Form 8995 still gives 20%. Recommendation: stop the return until the
        question is answered when Form 2555 uses the business (a required answer - no new field).
    (3) B1 - the revocation covers the foreign earned income exclusion only. Dropping a housing exclusion claimed in an earlier year is
        not treated as a revocation ("You must revoke separately a choice to exclude foreign earned income and a choice to exclude
        foreign housing amounts", Pub. 54 - not on disk). The screen has no "housing was claimed before" answer; it would need one.
        Recommendation: leave until Pub. 54 is on disk.
    (4) Community property on a separate return (review A5, "not verified"): the stop now measures the Form W-2 as entered, so the
        earner is no longer stopped, but Form 2555 uses no more than the wages that return holds after the split. Example: 90,000
        Form W-2, split 50 / 50: the earner's return excludes 45,000; the other 45,000 is taxed on the spouse's return. i2555: "The
        amount of the exclusion is not affected by the income-splitting provisions of community property laws." Recommendation: decide
        whether the earner's Form 2555 should exclude the whole 90,000 against a return that holds 45,000 (it would go negative) or
        the spouse's half should carry its share of the exclusion; until then the built rule never excludes pay that is not in income.
    (5) The screen no longer matches a Form W-2 to a person by NAME on this screen (owner rule 2026-11-05 was "SSN, then name"). The one
        rule the owner asked for is box a only, because the return matches by number only. Say if the return should learn name
        matching instead.
    (6) New stops that CAN be overridden: the tax home country, the housing costs, line 13b after a Yes on 13a. Say if any should not
        be overridable. The earlier decision "a worked-out total under 330 full days is a warning, not a failed test" is unchanged.
    (7) BUILT 2026-12-15 (rva, V787, N-78): N-54 (7) stays as recorded: pay that is in income through an entry the stop does not measure (household wages with no Form
        W-2, for example) is still stopped when entered as "already on a Form W-2", and would be in income twice if entered as "on no
        form". Recommendation: let the first amount also count line 1b household wages of that person.
    (8) The revocation statement's sentence is ours (the IRS prescribes no wording): "I revoke my choice to claim the foreign earned
        income exclusion (Form 2555, Foreign Earned Income), beginning with tax year 2026." Say if it should read differently.
    (9) Not on disk, not fetched: Pub. 54, Notice 2026-25 and the treaty table (N-54 (2) stands). No fix in this build rests on them.
    (10) Revocation trigger: built as "filed Form 2555 for an earlier year = Yes" (any earlier year), not only last year's return
        (the choice "remains in effect for that year and all future years unless it is revoked"). Example: Form 2555 in 2023, no
        foreign pay in 2024-2025, foreign pay kept taxable in 2026 -> a revocation now.
    (11) One trip with dates worth 40 full days and no typed total passes with a warning (the earlier decision). Keep, or stop
        when the user confirms the trips are complete.
    (12) FIXED AT THE MERGE (coordinator, 2026-12-15): Form 2555 line 1 holds the whole foreign address, but the preview box and the
        saved PDF cut a long one off at the box edge. Every filled box now fits its value without a layout change: printed smaller
        (not below 60 % in the preview, 6 pt in the PDF) and, if it still cannot fit, on two lines inside the same box
        (pure-pdf-preview fitFieldValue, pdf-acroform.utils fitFieldToBox). The 120-character Tokyo address prints whole at 7.1 pt
        on one line in the saved PDF; Karma field-fit.spec.ts pins the shrink, the two-line wrap and the address.
    Update to N-54: item (7) - see N-65 (7); "blank counts as a claim" in N-54 no longer holds (a blank choice stops the return).
N-69. **Form 8611 screen review - what waits** (history 2026-12-15T05:30:00Z; V774). Built closest to the IRS text - morning review. The
  2026-12-08 note Q-R26e-ui-5 ("do not change the Form 8611 screen") was REPLACED 2026-12-15 - the owner asked for the review.
  1. **Q-8611-1 - the formula for a building recaptured before (A-8).** The IRS gives the rule, no formula. Built: line 7 = (line 5
     - earlier line 7 amounts) x line 6. The other reading scales by the share not yet recaptured. Example: line 5 69,930, earlier
     recapture 17,982, line 6 .200 -> built 10,390; the other reading 69,930 x .700 x .200 = 9,790. Recommend keeping the built one
     (it subtracts "that amount", the words of the instruction) until an IRS example is found.
  2. **Q-8611-2 - line 15 this year or next (A-2).** Built: all of step 1 (line 9 + line 13) leaves this year's Form 3800 and line
     15 is next year's ("Carry forward ... to the next tax year"). The other reading lets line 15 be used on this year's Form 3800.
     Example: unused 50,000, line 15 16,700, tax 60,000 - built: Form 3800 uses none of it in 2026 and 16,700 carries to 2027; the
     other reading uses the 16,700 in 2026. Recommend the built one.
  3. **Q-8611-3 - Form 1041 box 13 code R.** It is a recapture of ANY credit. Built: it counts as this credit only when the screen
     has a K-1 building with a blank amount; a blank first question stops the return; a No leaves it out with a notice (the app has
     no other place that reads code R). Example: code R $900, first question No -> not on Form 8611, a notice tells the user to
     report it on the form the trust's statement names. Recommend: keep, and later add the other recapture forms (4255, 8834...).
  4. **Q-8611-4 - where "Section 42(j)(5)" is printed.** The form has no box left of line 11, and the layout may not change. Built:
     the line 11 box holds "Section 42(j)(5) -0-". Recommend the owner looks at the preview and the PDF export once: the box is 86
     points wide, and I could not render it.
  5. **Q-8611-5 - the left box of lines 4 and 6.** Built: "0" left of the printed point and "333" right (so 1.000 is "1" and
     "000"). The alternative is an empty left box for values under 1. Recommend the built one (no box looks skipped).
  6. **Q-8611-6 - the screen no longer listed for "rental property".** A direct owner now reaches it from Other taxes (rare
     cases), "Show all screens", or once it holds answers. Recommend adding a one-line link on the Rental property screen ("Did the
     building have a low-income housing credit that must be paid back?") when Forms 8586 / 8609-A are built - they will own the
     building list.
  7. **Q-8611-7 - the K-1 note on separate returns.** The screen is one per household, so its note shows both spouses' K-1 rows
     together; the return itself uses each spouse's own K-1s. Example: the spouse's K-1 has code G $4,000 and the building says
     "You" - both returns stop (the Family Head's for a missing amount, the spouse's for a missing building) until the owner is
     corrected. Recommend showing the K-1 owner's name in the note in a later pass.
N-70. **Form 8828 screen review - what waits** (history 2026-12-15T05:45:00Z; no migration). Built closest to the IRS text - morning review:
    (1) Lines 19 and 20 are required only when the form gets past line 17 (a gain and line 15 above line 16), not for every gain -
        the form says "If zero or less, stop here" at line 17. Example: gain 95,000, line 15 92,000, line 16 95,000 -> nothing owed,
        lines 19 / 20 may stay blank. Recommendation: keep.
    (2) A date of sale before the loan closed, or outside the tax year, STOPS the return (the investigation proposed a note).
        Example: sale typed 08/20/2025 on a 2026 return -> "is not in 2026 ... or answer No to the first question". Recommendation: keep.
    (3) BUILT 2026-12-16 (rvb, N-80): Unmarried co-owners: "Your share of this sale (%)" on Sale of your home is shown only on separate returns, so two unmarried
        owners at 50% each still report the whole Form 1099-S on Schedule D and on Form 8828 line 9. Showing the share box for every
        filing status needs no new field (the column exists, V668) but changes Sale of your home and Schedule D - your call.
        Example: box 2 420,000, 50% owner -> line 9 should be 210,000.
    (4) BUILT 2026-12-16 (rvb, N-80): Sale exactly on the 9th anniversary of the loan: built (review V50) as past the period; section 143(m)(2)(B) excepts "any
        disposition which is more than 9 years after the testing date", so the anniversary day itself is arguably still inside.
        One day; not changed. Recommendation: leave, or move the cut-off by one day.
    (5) A subsidized home given away in the same year another main home is sold: with one home sale on file the screen reads that
        sale. The user would have to answer for the gift on paper. Very rare; a "this is not the home I sold" choice would fix it
        (no new field if it clears the address). Recommendation: wait for a real case.
    (6) BUILT 2026-12-16 (rvb, N-80): FIELD DELETE (owner): the dead column `pf_line16_tax.schedule2_line13b_recapture_federal_mortgage_subsidy` (the typed
        "Other taxes" box retired 2026-11-07) and its dead read in TaxReturnComputeService - not deleted.
    (7) yaml catch-up for `yamls/8828-mortgage-subsidy-recapture.yaml`: the gate question as on the screen; `owner` (separate returns
        only); required: subsidyType, propertyAddress, closingDate, and - when no home sale exists - saleDate, line9SalesPrice,
        line12AdjustedBasis; line19 / line20 required past line 17; a note that saleDate / line 9 / 10 / 12 are read from Sale of
        your home when a main-home row exists; lines 2a / 2b; computedOutputs (lines 7, 11, 13, 14, 17, 18, 21-23).
    (8) Put section 143(m) and Pub. 523 in docs/books so the holding period table and the "file whether at a loss or a gain"
        sentence can be checked on disk (both were read on the web).
    Not done: the casualty screen sentence pointing here (branch screen-cas2); Form 8396 in the year of sale (no IRS sentence on file
    says the carryforward ends). TO-DO.
N-71. **Lump-sum retirement payout (Form 4972) - what waits** (history 2026-12-15T09:40:00Z; V775). Built closest to the IRS text - morning review:
  1. BUILT 2026-12-16 (rvb, N-80): **Line 5a on the printed form for a beneficiary.** We no longer ask a beneficiary about an earlier use for their own plan, so the printed line 5a is blank for them (the paper form asks everyone). Recommendation: ask it of a beneficiary as an information-only question that never refuses ("It doesn't affect this payout"), so the line prints. Example: Ann inherits her father's balance and once used the form for her own plan - today line 5a prints blank; with the question it prints Yes and the form is still used.
  2. **The earlier-use question for an alternate payee.** Neither line 5a ("your own plan") nor 5b ("as a beneficiary") names a spouse under a court order; the rule is "only once for each plan participant". Built: asked as "an earlier payout for this plan member", saved in the 5a answer, and a Yes refuses. Recommendation: keep. Example: a former wife who used the form in 2010 for an earlier payout from the same husband's plan is refused now.
  3. BUILT 2026-12-16 (rvb, N-80): **A typed annuity value with several Forms 1099-R for one plan member.** The box is filled from the FIRST statement's box 8a and a filled box wins over the statements, so a second combined statement's box 8a is not added. Recommendation: make the box read-only from the statements (or drop it) - it only repeats box 8a. Example: statement A box 8a 12,000 and statement B box 8a 3,000, both ticked: line 11 uses 12,000, not 15,000, unless the box is cleared.
  4. **The comparison on separate returns.** It works the household's (joint or Family Head's) return out; for a spouse filing separately it answers "worked out on the joint return only". Recommendation: accept for now. Example: married filing separately, the spouse's lump sum - no table, the two questions still work.
  5. **What "lowest" means.** I marked the smallest (amount owed - refund) on the whole return rather than the smallest Form 4972 tax, because the payout also moves taxable social security and credits. Recommendation: keep. Example (a), no other income: the special tax "both" is 24,180 but taxing 120,000 at ordinary rates plus 6,000 at 20% may owe less - the table shows which.
  6. **Early-distribution additional tax.** A code 1 / S statement on Form 4972 stays in the Form 5329 base (the Form 1040 instructions count the amount "on Form 4972"). Beside a Simplified Method annuity its share of the tax-free part is slightly off. It cannot arise for a real Form 4972 payout (the plan member is 90 or more, a beneficiary's code is 4). Recommendation: leave.
  7. **Found at the merge - the PSO exclusion beside a Form 4972 payout.** A retired public safety officer's $500 premium
     exclusion (section 402(l)) now comes off the early-distribution base in full when the statement is taxed on Form 4972 (no
     part of it is on lines 5a / 5b any more): line5abc test 10% tax 420 -> 380. Whether the exclusion reaches a Form 4972 amount
     at all is not settled by the texts on file; built as the code now does it.
  8. **Fixed at the merge:** two Forms 1099-R combined on one Form 4972 - the first one stayed on line 5b (30,000) because the
     combined pick replaced its id; every combined statement now stays named (unit test in OwnerApprovedFieldsW5Test).
  Also: the two 4972-lump-sum-distribution-*.yaml files are behind; lines/forms/4972.md is the 2025 text (box 8a / 8b for line 11);
  the help still cites Pub. 575 (2024).
N-66. **Pay for caring for someone at home (Medicaid waiver) - what waits** (history 2026-12-15T10:20:00Z; V777). Built closest to the IRS text -
  morning review:
  (a) BUILT 2026-12-15 (rva, V787, N-78): **The old screen-wide tick column** (pf_medicaid_waiver.notice_2014_7_home_sharing_exception_applies) is no longer asked or read.
      Recommend: delete it (a field delete). Example: a return saved last month with that tick and two payments answered No - both are
      taxed until the tick is put on the payment it belongs to.
  (b) **A part-year stay**: Yes + "only part of the year" + the pay for the time apart, which is taxed. Example: $15,000, moved in
      April 1, $4,000 for January-March -> $11,000 not taxed, $4,000 taxed.
  (c) **Form 1099-K is not a source** (the IRS text names Forms W-2, 1099-MISC and 1099-NEC only).
  (d) BUILT 2026-12-15 (rva, V787, N-78): **Taxable line 1d pay is not IRA compensation** today (nonW2Compensation has no line 1d term). Example: $9,000 on a Form
      1099-NEC for care outside the home, no other pay, a $5,000 contribution - today an excess. Recommend: count it.
  (e) **FIXED AT THE MERGE (coordinator, 2026-12-15): a blank "lived with you?" never excludes.** The builder's notes said pay with
      no form is taxed until answered, but the code taxed only an explicit No - a blank no-form payment was left out of income (a
      fail-open default; Notice 2014-7 excludes only care of someone who lived in the provider's home). Now a blank answer on pay
      with no form is taxed on line 1d with a notice saying what to answer (MEDICAID_WAIVER_HOME_ANSWER_NEEDED_*, not a stop); on a
      payment from a statement the blank still stops the return (MEDICAID_WAIVER_HOME_ANSWER_MISSING_*, cannot be overridden). Unit
      test aBlankHomeAnswerOnPayWithNoFormIsTaxedWithANotice (12,000 on no form, blank: line 1d 12,000, AGI 12,000; Yes: excluded).
      22 older unit fixtures that meant qualified pay now answer Yes on the row.
  (f) **First visit**: a Form W-2 with code II starts its payment and answers the opening question Yes with the reason shown (saved
      only by Save).
  (g) **With Yes the app still takes the larger earned income credit** (B18, unchanged). Example (c): Yes shows $4,427, not the
      worksheet's $2,211.
  (h) A dependent's comparison needs the dependent's own return to be set up (else "nothing to compare").
  (i) Section Clear buttons are kept on every section and payment (checklist item 15).
  (j) BUILT 2026-12-15 (rva, V787, N-78): Older rows with no link are still accepted from the API and held to their statement when one matches; later, make a Form W-2 /
      1099 row with no link a stop. MEDICAID_WAIVER_LINE1D_TAXABLE_OVERLAPS_W2_BOX1_* now applies only to such rows.
  (k) The three comparison panels (Combat pay, Form 2555, Medicaid waiver) are three implementations - fold into one.
  (l) yamls (1d-medicaid-waiver-payments-*) and lines/1d.md are out of date.
  (m) **FIXED AT THE MERGE: the first visit never started the code II payment.** GET /api/personal/{form} answers 200 with
      `data: {}` for a form never saved, so the screen took every visit as a later one: the Form W-2 was only offered behind "Add
      this pay". `neverSaved()` now treats {} as a first visit (Karma test; e2e R6). Other screens that test "saved === null" may
      have the same gap - not checked.
  (n) **Re-pinned at the merge:** the builder's comparison test assumed no credit either way; with Yes the $18,000 is earned
      income for the no-child credit (born 1990): 664 - 7.65% x (18,025 - 10,860) = 116, refund 416 (No: 300).
N-67. **Low-income housing credit (Forms 8586, 8609-A, 8582-CR) - what waits** (history 2026-12-15T11:30:00Z; V778, V779). Built closest to the IRS
  text - morning review. Open questions Q-LIHC-1 to Q-LIHC-13:
  1. *Where the earlier years' passive credit shows on Form 3800.* The draft instructions give Part IV columns (d) / (e) for
     "carryovers subject to the passive activity limits". Built: it joins this year's line 4d row in Part III column (d) (IRC
     469(b) treats a disallowed credit as a credit of the next year, and it has not started its 20-year clock). The Part II totals
     (lines 32, 33, 37, 38) are the same either way. Example: 102,000 carried in, no new credit - Part III line 4d shows (d)
     102,000, (g) 6,000; the other reading would show the same two numbers on Part IV line 4d columns (d), (e). Recommend keeping it
     unless the final 2026 instructions say otherwise.
  2. *A passive 4d row typed on the General business credit screen* is still limited by the tax on net passive income only (no
     special allowance) - the right home for such a credit is now this feature's line 3b. Recommend a notice pointing there (added
     with the screen, slice 3).
  3. BUILT 2026-12-16 (rvb, N-80): *Which tax method for line 35.* The worksheet says "the Tax Table, Tax Computation Worksheet, or other appropriate method you
     used". Built: the ordinary rate tax on taxable income, as the app already does for line 6. For a return taxed through the
     qualified dividends worksheet the true figure can differ. Example: taxable income 300,000 of which 100,000 is long-term gain -
     the last 25,000 of ordinary income may sit in a lower bracket than the ordinary-rate function assumes. Recommend one later
     change for line 6 and line 35 together.
  4. BUILT 2026-12-16 (rvb, N-80): *When Form 8582-CR is prepared.* Built: only when the return has a passive low-income housing credit (the brief's scope). The
     form is due for ANY passive credit; a return whose only passive credit is, say, a K-1 code K credit still gets none. Example:
     a passive K-1 disabled access credit of 2,000 with no housing credit - limited as before, no Form 8582-CR printed. Recommend
     printing it for every passive credit as a follow-up (the lines are already filled from the same figures).
  5. *Blank "enter the amount from line ..." lines.* Lines 16, 30 and 32 are left blank when Parts II / III are not completed
     (line 31 = line 7, line 33 = line 31). The other reading prints -0- on line 32. Recommend the owner looks at the preview once.
  6. *Worksheets 1-9* are "Keep for your records" - not printed. The unallowed credit per source (Worksheet 7 / 8 shares) is kept in
     the carry record instead.
  7. *The month of a sale.* "The owner who has owned the building for the longest period during the month ... If ... the same
     amount of time ... the seller." Built: the seller holds the building through the day of the change. Example: a 30-day month,
     sale on the 15th - seller 15 days, buyer 15: the seller's month; on the 14th the buyer's. The IRS example (May 25) fits either
     way of counting the sale day. Recommend keeping it.
  8. *Credit for additions after year 10* (and Part II in year 11). Not worked out: the form has no line that removes the original
     basis's credit after the tenth year, and the instructions give no example. Example: a 2015 building with units added in 2018 -
     2026 is year 12: the app files Part I only and shows no credit. Recommend leaving it until a filer needs it; say so in help.
  9. *Item E without last year's figures.* Built: compare with Form 8609 line 8a when last year's Form 8609-A figures are not typed
     or carried; with neither, No. Example: first year in the app, line 8a 1,200,000, this year 1,100,000 -> Yes. Recommend it.
  10. *A typed "credit not allowed in earlier years" on separate returns* goes on the Family Head's return only (it is one
      household amount). Recommend a "whose" picker later if anyone needs it.
  11. *Line 17* (decision 7): typed, 0 accepted - built as decided; the 0.8750 example of the instructions is still unreconciled.
  12. BUILT 2026-12-16 (rvb, N-80): *An older typed owner card.* Built: it still computes as typed. The strict reading ("every owner building must be picked")
      would stop such a return. Example: a seed with `fromK1: false` and its own address but no building on the credit screen - today
      Form 8611 is worked out; strictly it would say "choose it under Which building?". Recommend keeping the lenient rule until the
      old fixtures are rewritten, then making the pick required.
  13. *A building picked for pay-back needs a complete page on the credit screen*, or the return also stops for Form 8609-A
      (`FORM_8609A_ANSWERS_MISSING`). That follows the IRS rule (Form 8609-A every year of the 15-year compliance period) but is more
      typing than Form 8611 alone asked before. Example: a building sold in 2026 - its page needs items C and D, the basis and the
      disposal answers. Recommend keeping it.
  Decisions 4 and 6-11 as built:
  - 4: earlier years' credits stay typed on the pay-back card; each year's Form 8609-A figures are kept (`lihcBuildingYear`), and
    line 1 fills itself only once every earlier credit year is on record.
  - 6: each Schedule K-1's credit of the year is kept per entity (`lihcK1Year`); nothing reads it yet.
  - 7: line 17 is typed, 0 accepted, asked only in year 11.
  - 8: line 3 is held to Form 8609 line 3a whenever 3a is entered, with a notice.
  - 9: a building of both spouses on separate returns is half the share on each; a blank "Whose is it?" stops both.
  - 10: with the other business credits (Deductions), listed from a K-1 credit code, saved answers, an owner building on the
    pay-back screen or "show all"; one link line on Rental property.
  - 11: the lost carry of OTHER passive K-1 credits is not built - text for `outstanding.md` below.
  Found at the merge: (14) BUILT 2026-12-16 (rvb, N-80): a household going from a joint return to separate returns loses the unallowed passive credit and the
  building history (PriorReturnOfThisReturn.remap drops owner-less records when a separate return reads a joint prior year; both
  carries are owner-less) - give the records an owner or split them. (15) BUILT 2026-12-16 (rvb, N-80): Other passive K-1 credits: the part not allowed this year is
  announced but not saved (K1PartIIICredits.limit, K1VehicleCredits.limit, Form8911Business.limitPassive) - widen the
  lihcPassiveUnallowed record to them; Form 8582-CR is printed only with a passive low-income housing credit. (16) Not built: credit
  for additions in years 11-15; Form 3800 Part V per entity; publicly traded partnerships; interests acquired before 1990; the
  schedule for a fifth decreased building; the pay-back card's worksheet rows and unused credits from the records. Q-8611-6 is closed
  (the Rental property link is built).
  Fixed at the merge: (17) the Form 8609-A preview put every box about 46 pt left and 32 pt low (the 2008 form's MediaBox starts
  at -46.488, -31.968; the field rects were not moved by it) - generate-elements-from-csv.py now moves them, f8609a_elements.json
  regenerated, checked in the browser. (18) Save as PDF left Form 8609-A items C, D and E empty: each is ONE PDF field with two
  boxes ("Yes" / "no"), and "itemC_yes" named no field - fillAcroFormByLeaf now ticks the box of a pair by its on-state (Karma test
  on the real template; checked in a saved PDF: C Yes, D Yes, E No). (19) FOUND (2026-12-15T20:30:00Z): not a save bug - the
  spec read the answer to an earlier PUT. Enter in the date box saves partially before line 11 is typed (line 11 null in that PUT);
  the Save click's own PUT and the server hold 300 (the last PUT always carries the screen - QueuedSave). save() now waits for the
  PUT sent by the click (waitForRequest); 8 of 8 passed, 3 from a cold start. A dev-mode NG0100 on the screen was seen once
  (expression false -> true during a check) - harmless to the save; worth a look when the screen is next touched.
N-72. **Other pay that counts as wages (line 1h split) and Other income - what waits** (history 2026-12-15T15:40:00Z; V780, V781). Built closest to the IRS
  text - morning review. Open questions:
  1. Dependent's Form 1099-R cards: on the dependent's Other pay screen (built) vs a new dependent Pensions screen. Rec: keep - a dependent with a
     code-3 pension is rare; example: a disabled adult dependent's code-3 Form 1099-R card appears on "Other pay that counts as wages" on their tab.
  2. Delete `pso_taxpayer_eligible / _elects / _premiums` (unread). Rec: yes.
  3. BUILT 2026-12-15 (screen-rvc, N-79): A dependent's jury pay given to an employer (24a) is not asked on the dependent's Other income (the jury-pay helper writes only you/spouse
     adjustments). Rec: add later if wanted; example: a dependent with $300 jury pay all given back pays tax on $300.
  4. BUILT 2026-12-19 (rvd, N-82): Insolvency per person relies on per-person line 8c; with a business/farm 1099-C on a joint return the cap uses the business debt noted on that
     person's copy only (in-memory key) - a spouse's business debt with the other spouse insolvent may still be under-excluded. Rec: per-person
     business/farm COD split in CancelledDebtBusinessFarm.
  5. Pub. 4681 (2025, irs.gov) does not address insolvency on a JOINT return in words; built per person from Example 3 ("Your spouse completes a
     separate Insolvency Worksheet", separate returns) and i982 line 2 ("the excess of your liabilities"). Rec: keep (closest to the IRS text).
  6. Sick or disability pay with no form is not counted as IRA compensation (like a disability pension; Pub. 590-A silent). Rec: keep.
  7. Unemployment typed box is now a total (label changed); a user who typed only the "extra" amount now under-reports when it is below the
     forms - a notice says so. Rec: keep (same rule as 8b).
  Leftovers:
  - Owner: the three `pf_other_earned_income.pso_taxpayer_*` columns are no longer asked or read (PSO is asked on Pensions) - delete them? (rec. yes)
  - Owner: a dependent's code 3 / 8 / P Form 1099-R cards sit on the dependent's "Other pay that counts as wages" screen because there is no
    dependent Pensions screen (owner text said "the dependent's Pensions card") - keep, or add a dependent Pensions screen?
  - BUILT 2026-12-19 (rvd, N-82): A Pensions card save writes the other-earned-income form, so the Other pay screen counts as "holding saved answers" and is listed (rec.: count
    only strike/FEC/sick/limit keys as saved for listing).
  - BUILT 2026-12-19 (rvd, N-82): PSO plan pick (V660) pointing at a disability Form 1099-R wholly on line 1h: the line 5b remainder can still reduce another pension's 5b.
  - Other income build item 16 (line 24b beside 8l, no field) BUILT 2026-12-19 (rvd, N-82): asked under line 8l. Item 19 (summary-first layout / tick list) not built.
  - FEC record address (Pub. 4164 12.1.1) waits for e-file (owner).
  - Docs: yamls/1h-other-earned-income.yaml (V400 keys + the split + V780 fields), yamls other-incomes (deleted keys, box3Kind, dependent copy),
    lines/1h.md (2026: 8r tip, Trump TA, figures, FEC is a Pub. 4164 designation) not edited here (notes files).
N-73. **Other taxes (rare cases) screen review - what waits** (history 2026-12-15T16:20:00Z; V782). Built closest to the IRS text - morning review.
  Follow-ups:
  1. yamls/16-tax-taxpayer.yaml is stale (A6): header still says 962/1291TAX/8978/965INC are not computed; title "Other tax items";
     no Form 8978, 965(i), Form 1062 sale date / Schedule A, fund cards; Schedule 2 now rows (schedule2Lines); ECR moved to education
     credits. Refresh from the screen (agent may not edit yamls).
  3. Open: Form 8978 "raises / lowers" toggle over the signed box (UI only) - not built.
  4. BUILT 2026-12-19 (rve, N-81): Open: show each PFIC fund's worked-out 1291TAX on its card (as ECR now is) - not built.
  5. Open: Form 1062 on a joint return when both spouses elect with different answers - one Form 1062 is worked out; a No wins.
  6. BUILT 2026-12-15 (screen-rvc, N-79): Relevance: list Other taxes (rare cases) in production for a K-1 (1065 / 1120-S) or a foreign-payer 1099-DIV (investigation D).
  7. The spouse's College tuition credits screen on her own return shows no figured ECR (only the Family Head's return is read).
  8. The compute's internal Schedule 2 keys keep 2025 numbers (schedule2Line17h...); in memory only now - rename when convenient.
  Open questions:
  1. Line 13h on a joint return: SETTLED by the owner (20% worked out for both spouses plus the typed interest).
  2. **Spouse copy leftover stop - blocking but overrideable** - built so (a stale MFS leftover may be intentionally ignored).
     Recommend: keep; if the owner wants it non-overrideable, add it to NonOverrideableFlags (message already says where to go).
  3. **Form 8960 line 5c on a joint return** - one line 5c and one participation answer ("the owner"); the per-owner split is gone with
     "asked once". Example: Family Head participated (-30,000), spouse did not (-8,000): enter -30,000 only (help says so).
  4. **Form 1062 both spouses elect, different answers** - one Form 1062; any No wins. IRS text silent on two elections on one return.
  5. BUILT 2026-12-19 (rve, N-81): **1291TAX per fund on screen** (A5 second half) - not shown; recommend the same "worked out" note per card after a compute.
  Found at the merge: (a) FIXED 2026-12-15T17:10:00Z (with the Pensions merge): a return with no income had no line 16 at all
  (computeLine16 stopped when line 15 was blank), so an education credit to pay back, section 962 / 1291TAX / 8978 / 965(i)
  tax or a Form 8814 child tax was dropped; now line 16 is worked out from a taxable income of 0 (Line16TaxForms.anyBox3;
  TaxReturnComputeServiceTest.line16BoxThreeTaxIsOwedWithNoIncome: no wages, $1,500 ECR -> line 16 1,500, box 3 ECR;
  other-tax-items-screen e2e covers it with no income).
N-74. **Pensions, 401(k) and annuities - what waits** (history 2026-12-15T17:10:00Z; V783). Built closest to the IRS text - morning review.
  Open questions:
  1. Storage ADAPTED: worksheets stay in pf_pension_annuity_stream (one per statement) and the code 3 / 8 / P answers stay on the
     other-earned-income form - not new row keys. Rec: keep (no duplicate storage). Example: a code 3 card's "before the minimum age"
     answer is still saved under disabilityPensions.entries of other-earned-income.
  2. NUA "lump sum" read as box 2b "total distribution" (Pub. 575 speaks of a lump-sum distribution). Rec: keep; example: box 6 $20,000 on
     a partial payout - no choice offered, 5b = box 2a.
  3. BUILT 2026-12-19 (rvd, N-82): A dependent's plan RMD waiver: hidden (no IRA form to hold the shared reason). Rec: keep until a dependent IRA screen exists.
  4. BUILT 2026-12-15 (screen-rvc, N-79): 403(b) aggregation (i5329: 403(b)s may combine): not offered; each plan alone can only raise a shortfall. Rec: ask "Is this a 403(b)?"
     only if the owner wants it (would be a row key).
  5. FORM5329_REASON_MISSING for an IRA early distribution is no longer answered by a pension's "no exception" (more correct; an IRA
     seed with only pension answers now stops). Rec: keep.
  6. A Form 4972 statement's card still offers a rollover amount (it reduces that statement's 10% base); a rollover usually disqualifies
     Form 4972 - the Form 4972 screen owns that test. Rec: keep.
  Leftovers:
  - 403(b) contracts may aggregate their minimums (i5329 Part IX); the cards treat every plan on its own (conservative). Add a "403(b)"
    answer per card? (rec. later, owner).
  - The NUA choice is asked on a "total distribution" (box 2b) as the stand-in for a lump-sum distribution (Pub. 575 uses lump-sum).
  - BUILT 2026-12-19 (rvd, N-82): A dependent's plan RMD waiver is not offered (no IRA form for a dependent to hold the shared reason).
  - yamls/5abc-pension-annuity-income-*.yaml: replace the deleted keys with statementAnswers (the row keys above), annuityStreams (one per
    statement, method none/simplified/general), the dependent copy, the rmdPlanPriorYearEndBalance meaning (plans that paid nothing);
    lines_2026/5b.md / 5c.md: A-1 / A-3 notes. Not edited (notes files).
  - BUILT 2026-12-19 (rvd, N-82): The old person-wide compute path remains for forms without statementAnswers (only old unit tests); remove it when those tests are
    converted.
N-75. **Rental property and royalties - what waits** (history 2026-12-15T17:50:00Z; V784). Built closest to the IRS text - morning review.
  A14 BUILT 2026-12-19 (rve, N-81): Form 1099-MISC box 1 / 2 above the rents / royalties typed - advisory. Not built: REMIC under "Less common", per-property "Less
  common" disclosure with a rent-less-expenses result line and page total, collapsed saved properties, an address State list, whole-dollar
  money boxes, help texts under 80 words. Open (recommendations in the build report): (1) safe-harbor enterprises grouped per rental
  category - keep; (2) triple net lease has no answer of its own - keep the wording; (3) the active-participation required mark is a
  typed-costs heuristic - accept; (4) Worksheet 5-1 line 2d - FIXED at the merge (below); (5) installment sale: ratio release always applies with a Form 6252 match - keep. Also:
  the spouse's separate-return leg raises the new stops with the _TAXPAYER code (as Form 4835's).
  Open questions as built:
  1. Safe-harbor enterprises: built one enterprise per person per rental category (residential / commercial / other), the 250 hours
  counted per enterprise (the question says "with your other rentals of the same kind"). Rev. Proc. 2019-38 lets a filer treat each
  property as its own enterprise or group them (all residential together, all commercial together). Recommend keep the grouping (TurboTax
  "Yes, for an enterprise that includes ..."); a per-property enterprise choice would be a new field. Example: two houses with 150 hours
  each - grouped 300 hours qualifies; separate they don't.  2. A triple net lease has no answer of its own; the safe-harbor question says
  "Answer No for a triple net lease". Recommend keep (no field). If the owner wants it enforced, a "Is it a triple net lease?" Yes / No
  per property would be a new field.  3. Required mark for active participation is shown when typed costs exceed the rent (depreciation
  and a linked Form 1098 are not known on the screen), so a loss made only by depreciation stops the return without the mark beforehand.
  Recommend accept (the stop message names the property) - the farm rental screen does the same.  4. Pub. 527 Worksheet 5-1 line 2d
  expenses (advertising, rental agency fees, commissions) deducted in full before the rent limit - not built; recommend a small follow-up
  fix (figures change only for a home used personally with such expenses).  5. A7 year of sale: should the overall-gain / overall-loss
  test use the gain recognized this year (Form 6252 line 24) rather than the full Form 4797 gain? Built: with a Form 6252 match the ratio
  release always applies (469(g)(3) "losses allocable"), no overall-gain test. Recommend keep.
  Fixed at the merge: (4) Pub. 527 (2025) Worksheet 5-1 instructions, line 2d - "Enter the total of your rental expenses that are
  directly related only to the rental activity ... include rental agency fees, advertising, office supplies" - and line 2e - "You
  can deduct the amounts on lines 2a, 2b, 2c, and 2d as rental expenses even if your rental expenses are more than your rental
  income": advertising (line 5), commissions (line 8) and management fees (line 11) now come off the rent before the line 4 limit
  and print in full (RentalScreenReviewTest.worksheet51Line2dAdvertisingIsNotLimitedByTheRent: rent 3,000, interest 1,000,
  advertising 400 -> line 3 1,600; utilities 960 + repairs 640; advertising 400, was 333). Supplies (line 15) stay limited - the
  box does not say whether they are office supplies. FIXED 2026-12-15T18:30:00Z (with the special-cases merge): a home's net is no longer floored at 0 -
  only lines 4 and 6 are limited, so a line 2a-2d excess is a Schedule E loss (not passive); RentalScreenReviewTest.worksheet51Line2ExcessOverTheRentIsALoss
  (rent 3,000, interest + taxes 2,600, advertising + agency fees 900 -> (500); utilities 600 carried).
N-76. **Self-employment tax: special cases - what waits** (history 2026-12-15T18:30:00Z; V785). Built closest to the IRS text - morning review.
  Open questions:
  1. Section 179 carryover on a separate return: the spouse's own box shows on the spouse's depreciation copy only when filing status is
     married filing separately, and is not filled from last year there (the compute bridge on the leg uses the leg's own prior return).
     Rec: keep. Example: MFS, the spouse's 2025 separate return carried $3,000 - the return uses it; the box stays blank unless typed.
  2. U.S. citizenship for foreign-government pay: the IRS text applies to "a U.S. citizen"; the app does not test citizenship (the row's
     help says so). Rec: keep - a non-citizen with such pay is rare and is told in the help. Example: a resident alien embassy employee
     answering Yes would be charged SE tax; answer No.
  3. Foreign-government pay under the nonfarm optional method stays on line 2 (like the ministerial base); the form says "Skip line 2 if you
     use the nonfarm optional method" (IRS text ambiguous for wage-type line 2 amounts). Rec: keep (closest to the instructions' own list of
     what goes on line 2; the optional method replaces business profit only). CHECKED AT THE MERGE against the 2026 Instructions for
     Schedule SE: "Report income from this employment on Schedule SE, line 2" (U.S. Citizens Employed by Foreign Governments) and, for
     the nonfarm optional method, "you can't report less than your actual net earnings from nonfarm self-employment" and "Net nonfarm
     profits are the total of ... Schedule C, line 31; and ... box 14, code A" (the wages are not in it). Skipping line 2 would leave the
     wages with no SE tax, which the "can't report less" sentence forbids - kept on line 2. Example in SeSpecialCasesScreenReviewTest: line 2 30,000, 4b 3,333.
  4. A ministry business with "approved Form 4361?" blank: no answer (the special-cases answer stands; blank there = no exemption) - rather
     than a stop. Rec: keep - most ministers have no Form 4361, and a blank can't wrongly exempt anyone. Example: wedding fees $5,000, both
     blank -> taxed.
  5. Church employee income = box 1 of the picked W-2 (not box 1 + 403(b) deferrals). IRS: line 5a "Enter your church employee income
     from Form W-2"; Pub. 517 not re-read on deferrals. Rec: keep box 1 (as the minister's wages).
  Leftovers:
  - BUILT 2026-12-19 (rve, N-81): Show the SE tax and the EIC both ways before the farm / nonfarm optional-method choice (i1040sse "Figure the EIC, ACTC, and child and
    dependent care credit with and without using the optional methods") - needs a compute preview like the Medicaid-waiver build; not built.
  - yamls: se-tax-options-taxpayer.yaml / -spouse.yaml - drop churchEmployeeIncome, foreignGovernmentWages, priorYearFarmAtRiskCarryforward,
    priorYearSection179Carryover, priorYearUnreportedTips, groupTermLifeAdditions, priorYearBusinessAtRiskCarryforward; add churchW2EntryIds
    (list, Forms W-2 with boxes 3/5 blank); the spouse yaml lacks clergyHousingAmountUsed, clergyHomeFairRentalValue,
    clergyReasonablePayForServices, ministerialW2EntryIds, ministerUnreimbursedExpenses, notaryFeeIncome, receivingSsBenefitsWhenCrpPaid,
    totalizationExempt, totalizationCountry, metTwoOfThreePriorYearsSe400, nonfarmOptionalMethodPriorUses, clergyParsonageProvided,
    clergyMealsLodgingValue. business-income yaml: + form4361Approved (showIf ministerialIncome == true). depreciation yaml: +
    priorYearSection179Carryover (Family Head; spouse only on MFS). 1h-other-earned-income yaml: FEC row + foreignGovernmentEmployer.
  - BUILT 2026-12-19 (rve, N-81): CRP question shown whenever a partnership Schedule K-1 is on file (the UI does not read box 20 code AQ); refine to AQ only.
  - Older saves: a ministry business saved Yes under the old one-question wording has no approval answer now (blank) - the special-cases
    answer decides; not in production, no data copy (owner rule 2026-11-14).
  - Shell fallback label "Self-employment tax options" (shell.component.ts) and several e2e sidebar regexes still say "Self-employment tax
    options"; the generated name is "Self-employment tax: special cases".
N-77. **Social Security benefits - what waits** (history 2026-12-15T19:45:00Z; V786). Built closest to the IRS text - morning review.
  Open questions:
  1. Separate earlier returns for a joint repayment: BUILT by the owner's follow-up (per-spouse refigure, SsRepaymentSplit).
  2. **A blank year on a back-payment row now stops the election** (it decides Worksheet 2 vs 3 and which return's figures). Recommendation: keep.
  3. A Form SSA-1099 with no SSN: BUILT by the follow-up (box 2 required, a blank one stops the return; no Family Head fallback).
  4. **Dropping `has_uploaded_at_least_one_ssa_or_rrb_statement`** read as part of the approved "entered" columns - confirm.
  5. BUILT 2026-12-15 (screen-rvc, N-79): **"Less common situations" tick list (D-9)** not built - three rare sections stay visible; decide on the review page.
  Leftovers:
  - BUILT 2026-12-15 (screen-rvc, N-79): "Less common situations" tick list (D-9) not built; intro contrast (D-18) not measured.
  - yamls/6abcd-social-security-benefits-*.yaml: drop receivedSsa1099 / uploadedSsa1099 / receivedRrb1099 / uploadedRrb1099 /
    hasUploadedAtLeastOneSsaOrRrbStatement / confirmAllReceivedSsaRrbStatementsUploaded / the SSI keys / manualCapitalGainLossLine7a /
    manualOtherIncomeLine8 / hasLumpSumAllocationByYear / lumpSumDetails.owner (UI) / priorYearOtherIncomeForRecompute /
    priorYearAdjustmentsForRecompute; add lumpSumDetails.priorYearAgiForRecompute, ssRepaidPriorYearTaxExemptInterest,
    ssRepaidPriorYearLivedApartAllYear.
  - Re-check the 2026 Pub. 915 Worksheet 2 line 4 year list against the PDF when it is on disk (read through a page summary).
N-78. **Morning review fixes, rva - what waits** (history 2026-12-15T22:10:00Z; V787). Built closest to the IRS text - morning review.
  - Q-rva-1 (N-60 (a)): equal separate AGIs - the text says "greater"; built: no greater one -> the U.S. joint return (as before).
    Example: both $50,000 -> U.S. return with the notice. Recommendation: keep.
  - Q-rva-2 (N-60 (a)): "AGI as if filing separately" is the full separate-return work-out (MFS rules apply - e.g. Social Security base
    $0 when they lived together, the MFS IRA phase-out). If a separate view cannot be worked out, the return keeps the U.S. joint return
    and its notice (logged). Recommendation: keep.
  - Q-rva-3 (N-62 (f)): "your compensation" built as box 1 of all the person's Forms W-2 (the plan is an employer plan); self-employment
    earnings and pay with no Form W-2 are not counted. Example: W-2 $10,000 code H $4,000 + Schedule C $90,000 -> $2,500.
    Recommendation: keep unless the owner wants all IRA-type compensation.
  - Q-rva-4 (N-62 (e)): following the Form 5329 line 10 + Form 8606 line 1 texts literally, an absorbed excess that the income phase-out
    leaves undeducted lands on Form 8606 line 1 as a nondeductible contribution (worksheet line 11 less line 12). Example: covered by a
    plan, phased out to 0, 1,000 absorbed -> 8606 line 1 includes 1,000. Recommendation: keep (IRS text).
  - BUILT 2026-12-19 (rvd, N-82): Q-rva-5 (N-63 (i)): the "put into a 401(k) or another retirement plan at work" answer does not exempt the rollover from the one-per-
    year check (that question also means "completed next year"). Recommendation: split later if it matters.
  - Q-rva-6 (N-65 (2)): the screen's required mark appears for the only business even when its net is a loss (the return does not stop
    then - Form 2555 does not use a loss); and with line 20a typed no stop is raised although the QBI double benefit can still occur.
    Recommendation: keep; revisit with N-65 (2)'s QBI rule.
  - Q-rva-7 (N-65 (7)): on a community-property separate return the line 1b wages are counted as entered (not after the split), like the
    Forms W-2. Recommendation: keep.
  - Q-rva-8 (N-66 (d)): the taxed line 1d pay counts for BOTH the deductible and the contribution limit (it is in gross income).
    Recommendation: keep.
N-79. **Morning review batch 8 - what waits** (history 2026-12-15T23:20:00Z; V789). N-72 (3), N-74 (4), N-73 (6) and N-77 (5) are BUILT.
  Open questions:
  1. SETTLED 2026-12-15 (owner): the part in 403(b) contracts of the paid-nothing balance is asked and joins the 403(b) group (V789).
  2. "Foreign payer" read as: the Form 1099-DIV payer's address has lines but no U.S. state code and ZIP code. A U.S. fund that paid foreign
     tax (box 7 / box 8) does not list the screen (that is the foreign tax credit). Rec: keep. Example: "Maple Fund plc, Dublin 2,
     Ireland" lists it; "Intl Index Fund, Malvern, PA 19355" with $120 foreign tax does not.
  3. The 403(b) answer is asked only with a plan balance (the only thing it changes). Rec: keep (S: a question the return never reads is
     not asked).
  Leftovers: yamls/5abc-pension-annuity-income-*.yaml statementAnswers row + `is403b` + rmdPaidNothing403bBalance (showIf rmdPlanPriorYearEndBalance > 0); yamls other-incomes-dependent: the line 24a
  question (saved on income-adjustments-dependent); yamls/6abcd: the "Less common situations" group. Not edited (notes files).
N-80. **Morning review fixes, builder rvb - what waits** (history 2026-12-16T00:10:00Z; V788). Built closest to the IRS text:
  (1) BUILT 2026-12-19 (rve, N-81): N-68 (e): BUILT 2026-12-15 (V788): the dates lived there, the earlier-sale answer and the spouse's use are asked on the
      swap when no Sale of your home row matches. Open: a reduced exclusion (section 121(c) reason) for such a swapped home.
  (2) N-70 (3): with no Form 1099-S the typed price is your part; the share box is hidden then (non-separate). Dependent copy unchanged.
  (3) N-67 (14): an unasked building on a joint return is "both": half each of its unallowed credit, its history kept on each
      separate return; the earlier years' part split like this year's. Recommendation: keep.
  (4) BUILT 2026-12-19 (rve, N-81): N-67 (15): the carried passive credit is a passive Form 3800 Part IV row (and Form 8582-CR line 4b); what is still not allowed
      after that rides the Schedule 1 general business credit rows (no owner). Form 8834 stays typed.
  (5) N-67 Q-3: BUILT 2026-12-15 - every line 16 method (FEIT worksheet, Form 8615, Schedule J too).
  (6) N-71 (3): BUILT 2026-12-15 (V788) - pf_lump_sum_distribution.current_actuarial_value dropped.
  (7) N-68 (i): stop only in the year of the swap. Recommendation: keep.
  (8) FIXED 2026-12-15: a home on both Sale of your home and Property swaps was reported twice - now once, on Form 8824 (notice
      FORM_8824_HOME_SALE_REPORTED_ON_SWAP).
N-81. **Second review round, builder rve - what waits** (history 2026-12-19T02:07:58Z; V791). Built closest to the IRS text - morning review.
  Q1 N-80 (1): the days since the earlier excluded sale are not asked on the swap (no field beyond the one approved), so after a Yes to the
     earlier sale the reduced limit is not shortened by them (Sale of your home does the same with its date blank); a notice tells the user
     to lower the amount. Rec: add a date field if the owner wants it exact. Example: earlier sale 181 days before - the true limit is
     61,986, the app allows up to 250,000.
  Q3 N-75 A14: the Forms 1099-MISC rents / royalties notice is on the checklist (linked to Rental property and royalties), not on that
     screen itself. Rec: show it on the screen too, later (UI only).
  Q4 N-76 CRP / AQ: any partnership K-1 with box 20 code AQ shows the CRP question, whoever the K-1 belongs to. Rec: filter by owner
     (recipient TIN), like StatementRecipientMatch.
  Accepted at the merge (coordinator): Q2 - the output column out_form_1040.tac_form8621_fund_taxes_json (worked-out figures, not an answer).
  Gap: Form8611Carry adds "taken" passive rows without an owner.
N-82. **Second review round, builder rvd - what waits** (history 2026-12-19T03:17:01Z; V790). Built closest to the IRS text - morning review.
  1. Simplified Method prior-year bridge: filled only when the person has exactly one Simplified Method worksheet; with two or more nothing
     is imported (which worksheet last year's figure belongs to is unknown). Line 10 is output the same way.
  2. The line 24b notice on a dependent's return points to other-incomes-taxpayer (the flag form id knows only "your" / "your spouse's").
  3. Exception 08 on a plan card stays an advisory (the 10% remains, per Form 5329 line 2 "IRA distributions" only); no stop.
  4. Box 1 blank or negative with box 2a > 0: box 2a stands in for box 1 (avoids 5b > 5a); a statement with real box 1 data is unchanged.
  5. The household 24b cap in Schedule1Computations is now redundant but kept as a backstop.
N-92. **Deductions program D6 - owner decisions parked (2026-12-19)** (reports resume/deductions/; build list d6_decisions.md).
  (N-90 and N-91 are the follow-up lists of builds dd3 and dd4.)
  1. Self-employed health insurance and retirement plans: list the screen for partners with a K-1 and S corporation owners (today
     only with a business or farm tick, so a partner paying their own health insurance never sees it). Recommend YES.
  2. Same screen for a DEPENDENT who has their own Schedule C (new screen on the dependent's tab): today a dependent cannot claim
     Schedule 1 lines 16 / 17. Recommend YES (reuse the component like the other dependent business screens).
  3. Home office (Form 8829): read mortgage interest and real estate taxes from the Form 1098 and drop the "do you itemize?" question
     (H&R Block does this). Recommend YES.
  4. Home office: move the screen under Business income in the sidebar (TurboTax and H&R Block both ask it inside the business).
     Recommend NO for now - keep it listed, with a link from Business income.
  5. Business interest limit (Form 8990): list it only for a business with interest expense or a K-1 with box 13 code K, instead of
     every sole proprietor and farmer. Recommend YES.
N-89. **Deductions program D5 - owner decisions parked (2026-12-19)** (reports resume/deductions/; build list d5_decisions.md).
  ANSWERED 2026-12-19 (owner: go with the recommendations): 1-4 yes - built with D5 (V804).
  1. Home energy credits (Form 5695): rename the sidebar item "Home clean energy credit (carried over)" - for 2026 the form only
     carries the 2025 line 16 carryforward (both credits ended for costs after 2025). Recommend YES.
  2. Form 5695: delete about 60 saved columns for the 2025 Parts I / II that 2026 can never use. Recommend DELETE.
  3. Clean vehicle credit (Form 8936): on a joint return, show both spouses' vehicles on the Family Head's screen and make the
     spouse's item a pointer (no new field). The other way - a "whose name is on it" answer per vehicle - needs a new field.
     Recommend the first. Same question for Form 8911 equipment.
  4. Older electric vehicle credit (Form 8834): list it with the passive-loss carryover situation instead of the car-buyer
     situation (the 2026 car buyer should never land there), and add a row on "Amounts carried over from last year" (reverses an
     earlier "leave it out"). Recommend YES to both.
N-88. **Deductions program D2 - owner decisions parked (2026-12-19)** (reports resume/deductions/; build list d2_decisions.md).
  ANSWERED 2026-12-19 (owner: go with the recommendations): 1-5 yes - built with D2 (V803).
  1. Noncash charity (Form 8283): make the list of gifts the ONLY place to enter noncash gifts, deleting the 9 noncash boxes on the
     Standard or itemized deductions screen (both TurboTax and H&R Block do it this way). Field deletes. Recommend YES.
     Example: a $400 bag of clothes is entered as one gift card, not as a typed total on the deductions screen.
  2. Investment interest (Form 4952): one screen per joint return (one Form 4952 per return - IRS text); the spouse sidebar item
     goes away on a joint return and the spouse's saved values move to the one screen. Recommend YES.
  3. Suspended passive losses (Form 8582): list the screen only with a Schedule K-1 (drop the rental-only situations; add Schedule
     K-1 from Form 1041). Both competitors keep these questions with the K-1. Recommend YES.
  4. Form 8582: ask "actively participated" per rental K-1 instead of once (IRS text: the test is per activity) - a new saved field
     per K-1, the single answer moves. Recommend YES.
  5. Form 8582: rename the sidebar item to "Partnership and S corporation losses: carryovers and limits" - the screen also holds
     basis and at-risk amounts for businesses you run, so "...you own part of but do not run" is wrong. Recommend YES.
N-86. **Deductions program D4 - owner decisions parked (2026-12-19)** (reports resume/deductions/; build list d4_decisions.md).
  ANSWERED 2026-12-19 (owner: go with the recommendations): 1-5 yes (screen-dd4, V802), 6 not now, 7 no for now.
  1. Marketplace health insurance (Form 8962): delete the immigration-status question (taxpayer + spouse keys). The 2026 Form 8962
     instructions dropped the exception (it ended after 2025). Field delete. Recommend DELETE.
  2. Form 8962 shared-plan allocation: replace the three percentage boxes with one (the IRS requires the same percentage in
     allocation situations 1 and 4; situation 2 is a fixed 50%). Merges saved fields. Recommend YES.
  3. Tax paid to other countries (Form 1116): default to the simple election without Form 1116 (H&R Block applies it after one
     yes/no; TurboTax asks). Recommend H&R Block's way plus a "use the full form" link that warns carryovers are lost.
     Example: $180 of foreign tax on a fund's Form 1099-DIV - one Yes and no Form 1116.
  4. Sidebar - list these only when relevant: Tax paid to other countries (foreign tax on a statement or answer), minimum tax credit
     (Form 8801), mortgage credit certificate (Form 8396), D.C. homebuyer credit (Form 8859). Recommend YES for 1116 and 8396 (data
     shows it); keep 8801 and 8859 listed (no data can show them in 2026, the first year filed here).
  5. Sidebar - drop the spouse items on a joint return for Forms 8801, 8396 and 8859 (one form per joint return, IRS text); the
     spouse's own amount (e.g. the spouse's 2025 Form 2555 figure for 8801, the spouse's carryover for 8859 when 2025 returns were
     separate) is asked on the main screen. Recommend YES.
  6. Form 8396: a second opening question "carryforward from earlier years only (no current certificate)?" - new saved field.
     Recommend NOT NOW (the built split works without it if possible).
  7. Last-year upload reading Forms 6251 / 8801 / 8859 lines: a new extraction project. Recommend NO for now; use the
     "page was attached" signal to suggest the gate.
N-85. **Deductions screens program - owner decisions parked (2026-12-19)** (plan resume/deductions_plan.md; reports
  resume/deductions/). The build carries on without these; answer any time.
  ANSWERED 2026-12-19 (owner: "go with your recommendations"): 1 yes (V800, screen-dd1), 2 delete (V800), 3 second name (dd1),
  4 yes (screen-dd3, V801), 5 delete (V801), 6 yes - facts instead of the preference question (dd3), 7 not now, 8 delete (V801).
  1. Standard or itemized deductions: add a Schedule A line 8b box for home mortgage interest NOT reported on a Form 1098 (e.g. a
     loan from the seller - the 2026 Schedule A instructions put it on line 8b with the lender's name, SSN/EIN and address). New
     saved fields (amount + lender details). Recommend YES. Today the only box replaces the Form 1098 amounts, so the seller-loan
     case cannot be entered. Example: $6,000 paid to the seller who financed the house - today it can't go on line 8b.
  2. Standard or itemized deductions: the saved field `section250DeductionAmount` has no screen and nothing reads it. Recommend
     DELETE (not in production; a field delete needs your yes).
  3. Tips, overtime, car loan interest and senior deduction: when only the car loan part applies (e.g. the spouse on a separate
     return), the sidebar still says the full name. Recommend a second name "Car loan interest (Schedule 1-A)" for that case
     (sidebar name change needs your yes).
  4. College tuition credits (Form 8863): one student list per joint return instead of the spouse's add-on screen. The IRS (one
     Form 8863 per return) and both TurboTax and H&R Block do it this way; it moves saved fields. Recommend YES.
  5. Retirement savings credit (Form 8880): the saved field `hasSavingsCredit` is not read anywhere. Recommend DELETE.
  6. Credit for the elderly or disabled (Schedule R): drop the "Do you want to claim this credit?" question. IRS silent; TurboTax
     asks "see if you qualify", H&R Block asks the fact. Recommend: age 65+ is checked from the birth date with no question; under
     65 is asked "Did you retire because of a permanent and total disability?" Example: born 1958 - no question, the credit is
     tested automatically. Built meanwhile: the question stays as it is.
  7. Schedule R: one household question "Is anyone permanently disabled?" - a new saved field. Recommend NOT NOW.
  8. Schedule R: the saved field `confirmQualificationSupportReady` is not read anywhere. Recommend DELETE.
N-84. **Open after the Incomes section (2026-12-19)** (history 2026-12-19T08:00:00-05:00). All 37 Incomes screens on the review page
  (claude.ai artifact "TaxBeans Input Forms Review") are reviewed, built and merged. Still open:
  1. Social Security benefits - owner answers wanted on N-77 item 2 (a blank year on a back-payment row stops the election; recommend
     keep) and item 4 (confirm dropping `has_uploaded_at_least_one_ssa_or_rrb_statement`).
  2. Dependent-tab income screens on the review page not yet reviewed: Employment (employment-dependent), Tips (tips-dependent),
     Kiddie income (kiddie-income-dependent), Income adjustments (income-adjustments-dependent), Additional deductions
     (additional-deductions-dependent). IN PROGRESS 2026-12-19 (owner asked).
     Reviewed 2026-12-19; owner decisions in history 2026-12-19T10:30; N-15 (P1) answered "add the screens". Builds on screen-depc/d/e.
     DONE 2026-12-19: merged into main (be d9be18130 / 895820090 / b760da04f, ui 115f12e3 / 2cccefa0 / c5659b62; V798, V799;
     history 2026-12-19T09:46:33). Leftovers in items 4-6.
  3. Dependent-tab screens outside income, not yet reviewed: Estimated tax payments (estimated-tax-payments-dependent); Medicaid
     waiver payments and Uncollected Social Security on the dependent's tab are reached from the job-pay screen.
  4. (P3) Tips screen: collapsed employer cards (tips-dependent A15).
     Also: on the dependent's Paid as a contractor screen the Tips link still reads "Tips not counted in your W-2 pay" (fixed text in
     form-uncollected-ss-medicare-taxpayer) - should name the dependent.
  5. Dependent IRA contributions screen: the pay check reads only Form W-2 / 1099-NEC, not Form 5498; additional deductions:
     conditions-before-amounts order and a 'Form 1098-VLI first' card not built.
  6. Still left for a dependent's tab: last-year carry for the dependent's Form 4562 / 8829 / SE screens (typed by hand today); a
     dependent's K-1 self-employment and farm.
  7. Full e2e regression not run on the 2026-12-18/19 merges (screen-rve, screen-rvd, the seven Incomes screens, the three
     dependent-tab builds) - only the related specs ran (all green); deployed to production 2026-12-19 (db5a933 / c5659b6).
     Run it when the owner asks (never unasked).
  Open from N-83 as well: Form 8997 leftovers (items 3, 6, 7), treaty yaml (item 5), home-sale old reasons (item 8), the e2e
     Form 4797 path (item 9).
N-83. **Seven Incomes screens follow-ups (2026-12-18)** (history 2026-12-18T23:30:00-05:00; V794, V795, V796).
  1. Treaty claims carried forward from last year - deferred (owner).
  2. BUILT 2026-12-18 (merge, V796): Tips - Form 4137 line 10 '1.45% tips' write-in. The 2026 Form 4137 instructions settle it
     (Line 10: subtract the Medicare-only government tips from line 6 only to compare lines 6 and 9; "Enter '1.45% tips' and the
     amount you subtracted on the dotted line next to line 10"); shown in the preview and printed on the Save as PDF copy.
  3. Form 8997: f8997 PDF asset, special gain code and Section B (f)/(g), Part V - deferred.
  4. Home sale election out of the exclusion (section 121(f)) - deferred (owner).
  5. Treaty claims intake yaml missing: no C:/us-tax/yamls file covers the Tax treaty claims screen (Form 8833), so the two new
     answers `savingClauseException` and `claimsNonresidentUnderTreaty` (V794) are not documented there. Write the yaml (screening,
     per-claim section, the two new questions) from the screen's payload keys.
  6. Form 8997 Section B (f)/(g) wait on the 2026 Form 8997 instructions: which code applies to the 10% / 15% basis step-up
     (example: $40,000 deferred, $36,000 included - is (g) $4,000 with a code?). Left blank until the IRS text says.
  7. Form 8997 Part V (QOF investments held at the end of the year) needs fund holdings after 2026 - deferred with item 3.
  8. Home sale: old free-text reasons for a reduced exclusion show blank in the new pick list (no data migration - not in
     production). Re-pick the reason if an old return had one.
  9. e2e home-futures-qof-2026-12-18.spec.ts reads the Form 4797 output at a guessed path (`c.form4797`); it passed in the merge run
     but the path should be checked against the computed-return shape when the spec is next touched.
  Owner settled (2026-12-18, recommendations accepted): Tips keeps its own sidebar item; each tips card shows received - reported; an
  old joint Yes on "another person also got payments" now asks for the share; a blank saving-clause answer stops the return but is
  overrideable.
N-1. **DONE 2026-12-11 (be aef53ec7, ui b73563a).** ~~Messages and help text still use the old screen names (sidebar names, stage 2).~~ The sidebar was renamed on 2026-12-11
    (screen-names.data.ts); help text, screen notes and backend messages that say "on the Capital gain/loss screen" or "open
    Identification" still use the old names - about 1,200 mentions by a rough search (UI 420 in 178 files, backend 785 in 253 files,
    code comments included). Fix: every user-visible mention takes the screen's name from the table (the backend needs its own
    copy or sends the form id and lets the UI name it); tests that pin a message text change with it. Example: a blocking message
    says "enter it on the Other incomes screen" while the sidebar now says "Other income".
N-4. **Warnings: length and tax language** (2026-12-11: form titles at first mention and a citation reference line are now added where warnings are shown - a form with no title 70% -> 2%; line / box references 56% and length are NOT fixed). About 1,130 distinct warnings, a typical one about three lines; 84% name a form and
    58% a line or box (review counts from before 2026-12-11 - recount first). Every blocking message now gives a next step
    (BlockingFlagMessagesTest, be 8a360863). Still to do: a short first line (what is wrong, what to do) with the reason and the
    IRS reference behind a "Why?" link, and plain wording first with the form and line as a secondary reference - a before-and-
    after list for the owner before rewriting.
N-6. **Word rules (history 2026-12-11) still to apply in the backend**: messages say "taxpayer", "figured", "computed"; a few
    e2e pins quote a UI label inside a backend message (line6abcd-social-security-benefits.spec.ts:1048). Then a guard test for
    banned words in labels, and required marks for screens that treat no field as required today (decide per screen).
N-7. **Warnings, remaining 448 with line / box references** - same before-and-after form as the first 207; plus the two fragments
    (GamblingWinningsScheduleCOrE.describe, Form2441WorksheetA) and the unverified items the drafters found (Form 4797 line 28a vs
    26a; "$17,670" typed in; the childcare message that contradicts itself; "above line 9" with no form).
    (added 2026-12-12) The childcare message that contradicted itself is FIXED (`DEPENDENT_CARE_QUALIFYING_PERSON_NOT_RESIDENT_MORE_THAN_HALF_YEAR`, be bd6b6102) - not open any more. The other three, the counts and seven more unverified items are detailed in N-25.
N-5. **ANSWERED (owner 2026-12-12): one wording, "About your spouse" - in the sidebar, titles, links, the checklist and backend messages; done in the integration pass of 2026-12-13T05:30 (history.md). The original entry follows.** **Three wordings for the spouse's "About you" screen** (about 20 mentions: "the spouse's About you screen", 'the "About you"
    screen on the spouse's tab', "About you (spouse)"); and the sidebar itself says "About you" on the Spouse tab. Pick one.
N-2. **Full e2e regression not run on the 2026-12-11 changes** (sidebar names, forms-in-this-return list, Download all forms,
    Privacy / Terms, bell count). Only the related specs were run. Run it before the next deploy.
    (added 2026-12-12) The same holds for everything done on 2026-12-12 - see N-23 for the full state.
N-3. **Order of the renamed sections.** Incomes, Deductions, Applications and Personal are alphabetical on the new names (Personal
    now ends with "Your address", which Prev / Next follows - fixed 2026-12-12, ui 0b202ae; before that Next followed the old
    labels). Owner to choose: keep alphabetical, or order by flow with the navigation redesign.
N-8. **Filing status has no blocking check for a blank answer** (found 2026-12-11 while applying the required rule). The screen
    keeps its required mark because nothing sensible can be worked out without a filing status, yet no backend flag stops a
    return with none. Likely a missing check, not an optional field. To do: trace what compute does with a blank status and
    add a blocking flag naming the "Marital and filing status" screen. Same question for the address: no backend check stops
    a return with no address, so the address screens show no mark (owner to confirm that is wanted - a return cannot be filed
    without one).
    (added 2026-12-12 - what the return does today with no filing status; read from the code, not run) Nothing stops it and nothing
    fails. The status is simply empty (`TaxReturnComputeService.normalizeFilingStatus`, about line 47248). Then: no standard
    deduction at all (Form 1040 line 12e blank, so line 15 = line 11b; pinned by the test `line12eDeductionNullWhenNoFilingStatus`,
    `TaxReturnComputeServiceTest.java:22378`); the tax uses the Single rows (`TaxRateSchedules.tops2026`, lines 93-107);
    Additional Medicare Tax uses the Single threshold; the net investment income tax has no threshold; every "is it joint /
    separate?" test answers No. Example (worked by hand): $40,000 of wages and no status -> taxable income $40,000, tax about
    $4,552; as Single it would be $40,000 - $16,100 = $23,900 and about $2,620. TO-DO: add a stop that cannot be overridden,
    naming "Marital and filing status" (register it in `NonOverrideableFlags` and `flag-form-links.ts`); it reverses that pinned
    test. The same gap on your spouse's tab: no stop for a blank spouse status when you file separately. Address: no flag code
    contains ADDRESS, so a return with no address is worked out without a stop (not checked: whether any amount reads the
    address - state or territory rules might). OWNER DECISION: should a missing address stop the return? Recommended: yes.
N-9. **OWNER DECISION: should the "Still to answer" lists follow the required marks?** After Save, screens say "Saved. Still to
    answer: ..." and list every blank answer, marked or not (example: the Tips screen lists "employer name", which has no mark
    and no red error since 2026-12-11; Personal screens list First name, Occupation, Street address). Options: (a) keep - it is
    a reminder and stops nothing (recommended); (b) list only marked fields. Related: the green "Complete" badge on the
    adoption Children section still needs both child names.
    (added 2026-12-12) The same kind of list, ignoring the marks, is also on Health savings account (coverage type, month chart),
    Household employees, Credit for the elderly or disabled, Education credits and Medicaid waiver payments (payer name, source
    type; pinned by `save-partial.r26w-ss-6a.spec.ts`), plus the banner built by `utils/personal-requirements.ts`.
N-10. **Year names (review FN-6) - what was left for the owner** (rename of the confirmed families is in progress 2026-12-12):
    (D1) adoption credit `carryforwardFrom2020..2025` need a new field every year - making them relative slots is a logic
    change; (D2) 13 columns in computed-output tables (`out_form_2441`, `out_form_5329`, `out_form_5695`, `out_schedule_2`
    `*_2026`); (D3) four flag codes with a year, e.g. `FILING_STATUS_SPOUSE_DIED_IN_2025_STILL_MARRIED` (text right, code
    stale); (D4) the unused column `pf_person_schedule_1a.born_before_jan2_1961`, written NULL by
    `fn_pf_additional_deductions_decompose` (V456) - dropping it means redefining that function. Also to check against the
    IRS text: `UNDERPAYMENT_RATE_DEC_2025` is read for a 2026 return (same 7% today). Map: 205 spellings of 92 fields to
    rename, 238 PDF-box names / 108 legal years / 95 others kept.
    (added 2026-12-12 - state and details) The rename is DONE: 67 fields (133 spellings), 48 columns on 17 tables, migration V743
    (be 1b8ec49c). So "in progress" above and the "205 spellings of 92 fields" count are the plan, not the result. V743 has never
    run against a database - it was checked by reading only (see N-23). What is left for you:
    (D1) **OWNER DECISION - Adoption expenses, the "carried forward from" boxes.** Six columns on `pf_adoption_expenses`: `carryforward_from_2020` to `_2025` (fields `carryforwardFrom2020..2025`). The names are not wrong - each box holds that year's unused credit - but a new box and column are needed every January, and the 2020 box is already dead (the credit carries five years). Options: (a) boxes named by distance ("from last year" ... "from five years ago") and drop 2020 - a logic change: the screen's box builder, `AdoptionCarryforward.YEAR_KEYS` and the carry bridge must move each amount one box every year; (b) keep, and add one column a year. Recommended: (a), together with the 2027 roll-over. The guard test allows `carryforward_from_2022..2025`; it only looks at 2022-2027, so the 2020 and 2021 boxes are not guarded at all.
    (D2) **OWNER DECISION - 13 columns in worked-out result tables** (rewritten on every Compute return, so there is no data to keep): `out_form_2441.line14_forfeited_or_carried_to_2025` (two years stale; means "next year"); `out_form_5329.coverdell_line31_excess_for_2025` and `able_line50_excess_for_2025`; `out_form_5695.line1_carryforward_from_2025` and `line4_carryforward_to_2027`; eight on `out_schedule_2` ending `_2026` (`other_iras_5329_line5_2026`, `other_iras_5329_line18_2026`, `other_amt_se_line11_2026`, `other_amt_wages_line17b_2026`, `other_line15_total_2026`, `other_line17d_total_2026`, `other_line19c_total_2026`, `other_line20_total_2026` - the ending only marks the 2026 layout round). Options: rename (the map has the new names), or leave result tables alone. Recommended: rename. Take care: `line14_forfeited_or_carried_to_2025` is also the name of a box on the Form 2441 preview, and that must stay.
    (D3) **OWNER DECISION - four flag codes with a stale year** (the message is right, only the code is stale): `FILING_STATUS_JOINT_SPOUSE_DIED_BEFORE_2025`, `FILING_STATUS_SPOUSE_DIED_IN_2025_STILL_MARRIED`, `SCHEDULE_F_CROP_DEFERRED_TO_2026_*`, `ADOPTION_PRIOR_YEAR_EXCLUDED_BENEFITS_NO_2025_LINE`. They are matched as text in `flag-form-links.ts`, `NonOverrideableFlags`, unit tests and e2e. Recommended: rename in one sweep (no database change). Seen while checking, not in the map: `QOF_DEFERRAL_ENDS_2026`, `QOF_PRIOR_DEFERRAL_INCLUDED_2026`, `EMPOWERMENT_ZONE_CREDIT_ENDED_2025` - these look like years fixed by law; confirm before touching.
    (D4) as written above (the unused column `born_before_jan2_1961`).
    (name chosen without you) `prior2024Agi` became `priorYearAgi`. The same name already exists on the prior-year tax worksheet and on Refund and amount owed; nothing clashes. The other choice was `priorYearForm2441Agi`. Say if you prefer it.
    (POSSIBLE DEFECT, not verified - `UNDERPAYMENT_RATE_DEC_2025`, `Form6252Compute.java:49`) It is not a Form 2210 figure. It is the interest rate on deferred tax for large sales paid over several years (section 453A), meant to be the rate for the month the tax year ends. A 2026 return reads the 2025 row. Both rows are 7% today, so no figure changes now. Fix: call the existing `underpaymentRate(taxYear)`.
    (left on purpose - names inside PDF box maps) The Form 1040 box name `taxpayer_born_before_1961` is labelled "January 2, 1962"; Form 1040-NR has `line36_applied_to_2025_estimated_tax`. Box names follow the PDF maps and were out of scope.
    (possibly stale, not checked) the Form 8396 carryforward field names on Mortgage credit certificate credit (triage V23).
N-11. **Missing profile returns 404 on every page load** (accounts that skipped sign-up, e.g. the e2e account). The UI already
    treats it as "no profile yet"; only a browser-console line remains. Recommended: leave. Alternative: 204 from
    ProfileResource plus two UI lines.
N-13. **OWNER DECISIONS from the defect fixes of 2026-12-12** (each fixed as far as the code and the IRS text settle it; these parts wait):
    (a) **Remove spouse leaves the spouse's other screens and statements saved.** Since 2026-12-12 a Single / Head of household /
        Qualifying surviving spouse return ignores the spouse's screens (notice SPOUSE_FORMS_IGNORED_NOT_JOINT), but nothing is
        deleted. Example: Lee's $30 Interest screen and W-2 stay saved after Remove spouse, and the W-2 then blocks the return
        ("does not belong to the family") until deleted by hand. Options: keep the data and say so in the dialog (recommended), or
        delete everything of the spouse. With it: the dialog says "Delete the spouse?" (word rules: "Remove"), and should remind
        the user to check the filing status.
    (b) **DONE 2026-12-13 (owner: STOP the return until the SSN is entered - `JOINT_W2_MISSING_EMPLOYEE_SSN`, N-32 (11)).** **A W-2 with a blank SSN box on a joint return: whose is it?** Tips and Paid as a contractor count it on both spouses'
        tabs; Medicaid waiver fills it on the Family Head's tab only. Example: one W-2 with no SSN and $30,000 in box 3 shows
        on both Alex's and Robin's screens. Recommended: the Family Head's unless the name fits only the spouse; the backend
        readers must follow the same rule.
    (c) **IRA screen after No to the opening question:** the "less common situations" block still shows, but its answers are
        blanked on save except the divorce transfer. Recommended: keep a recharacterization with no money received, and move
        "contribution returned" under Yes.
    (d) **Mortgage points typed, interest box blank:** the Form 1098 interest (say $12,000) is then not used, only warned
        about. Recommended: fill each box from the statements on its own.
    (e) **Empowerment zone credit screen for 2026:** keep asking for wages at all (shown "Not counted for 2026" since
        2026-12-12)? Should a missing business still block for a $0 credit? Recommended: keep the screen for carryforwards,
        downgrade the block.
    (f) **Form 8990 spouse copy on a joint return** now shows the joint form's worked-out lines and result note. Confirm, or
        show them on the Family Head's copy only? Recommended: keep.
    (g) **Form 8839 preview shadow** is much heavier than every other return form (`rgba(0,0,0,0.5)` vs 0.18): a return-form
        appearance change, needs approval.
    (h) **Date out of range** on the 30 converted date fields shows a red border but no sentence. Recommended: add the message
        line (not a decision so much as a to-do; listed here so it is not lost).
        **DONE 2026-12-12:** the shared date field prints its own sentence under the box (`components/date-input.component.ts`,
        for example "February 2026 has 28 days, so there is no day 30."). Not committed or deployed yet (N-23). Statement
        date boxes are a different control and still show only a tooltip - N-17 (s).
N-14. **OWNER DECISIONS from the triage of the review's 381 possible defects (2026-12-12).** 89 were verified against the code (35 real, 44 not real, 4 already fixed, 6 need a decision); about 290 lower-ranked ones are NOT verified yet. The real ones that need no decision are being fixed; these wait (O4-O7 gate four figure fixes: combat pay cap, Form 8396 carryforward, medical miles, per-K-1 at-risk):
    (O1) **Additional deductions on a dependent's tab (Schedule 1-A car loan interest).** The same car (VIN) can be entered on your return and on a dependent's own return. Say something? Example: You enter VIN X with $3,000 interest; the same VIN X with $3,000 is entered for your son and "loan taken out by the buyer" is answered Yes. Both returns deduct $3,000. Recommended: Reword the dependent's question to name the dependent ("Did Sam take out this loan in their own name?") and show a message (not a block) when one VIN has interest on both returns - co-borrowers can each deduct what they paid.
    (O2) **Adoption expenses (Form 8839), joint return.** When the same child is on both spouses' screens the spouse's amounts only fill blanks. Add them instead? Example: You type $4,000 for the child, your spouse types another $3,000 for the same child: the return uses $4,000. Recommended: Keep (it prevents double entry) but show a message naming the figure that was not used.
    (O3) **Credit for the elderly or disabled (Schedule R), joint return.** You answer No, your spouse answers Yes. Whose answer counts? Example: Spouse retired on disability; you clicked No on your screen. Recommended: The Yes wins on a joint return (one Schedule R for the couple). Needed for V8.
    (O4) **Child and dependent care (Form 2441).** Hold typed combat pay to the W-2 box 12 code Q amount, or only warn? Example: W-2 shows code Q $2,000; $6,000 is typed. Recommended: Hold it to the W-2 amount when that person has a W-2 on file; otherwise accept and warn.
    (O5) **Standard or itemized deductions - medical miles.** The 2026 rate changes mid-year (20.5 cents to June 30, 23.5 cents after). Add a second box "miles after June 30"? Example: 1,000 miles in each half = $440; today the app gives $420. Recommended: Yes - same two-box pattern as moving miles. New field on the screen and in the database.
    (O6) **Mortgage interest credit (Form 8396).** Allow a carried-forward credit when there is no certificate / main home this year? Example: $600 unused from 2025; the home was sold in 2025. Today the $600 is wiped when "main home" is No. Recommended: Yes. IRS texts allow a 3-year carry and none found requires a certificate in the carry year; none says the opposite either, hence the question.
    (O7) **Suspended passive losses - amount at risk.** Ask the at-risk amount per K-1 instead of one box for all? Example: S corporation A: loss $20,000, $5,000 at risk. B: loss $10,000, $30,000 at risk. Right answer suspends $15,000; one box gives $0 or $25,000. Recommended: Yes (Form 6198 is one per activity). New field on each K-1 row.
    (O8) **Self-employed deductions - retirement plans.** The app caps the deduction at $70,000 (the 2025 limit). The 2026 IRS notice (Notice 2025-67) is not in the docs folder. Add it and move the cap? Also: allow age-50+ catch-up above the cap for a solo 401(k) (needs a field for employee deferrals)? Example: Net earnings $400,000, SEP contribution $72,000: the app deducts $70,000. Recommended: Save the notice into `docs/books/2026`, then set the cap from it. Catch-up: add the field later; say so in the help now.
    (O9) **Pension and annuity income.** Remove the single "disability pension before minimum retirement age" Yes/No, since Other earned income asks it per Form 1099-R and only that answer moves money? Example: Yes on Pensions + "I confirm" leaves a $12,000 disability pension on line 5b; same tax, but it is not counted as earned income for the earned income credit. Recommended: Remove it (a field removal) or, as a smaller step, add a message when it is Yes and nothing is on line 1h.
    (O10) **Form 4852.** Add a "which statement does this replace?" picker instead of matching by EIN / name? Example: Avoids the $98,000 case in V39 entirely. Recommended: Later; do the V39 fix now.
    (O11) **Social Security benefits - back payment rows.** Remove the owner picker from your tab so each person's back payments are entered only on their own tab? Example: The spouse's $6,000 entered on both tabs counts as $12,000. Recommended: Yes (a field removal); V41's backend guard either way.
    (O12) **Tax (line 16) - PFIC (Form 8621).** Make the PFIC block a list, one card per fund? Example: Two foreign funds with excess payouts: only one can be worked out; a typed figure for the second is overwritten by the first fund's result, so its tax is lost. Recommended: Yes (one Form 8621 per fund). Until then add the typed line 16e to the worked-out figure and say so.
    (O13) **Premium tax credit (Form 8962).** Remove the immigration question that no longer changes anything in 2026? Example: A filer under 100% of the poverty line gets the same "not eligible" result either way. Recommended: Remove it (field removal) and always print the "exception ended after 2025" sentence.
    (O14) **Foreign tax credit (Form 1116), joint return.** Paid or accrued is asked per person but the form has one box. Block when the two differ? Example: You say accrued, your spouse says paid: the form prints "Accrued" and only your foreign-currency amounts are converted at the yearly average rate. Recommended: Keep both questions; block when both have rows and the answers differ; show your answer on the spouse's copy.
    (O15) **Business interest limit (Form 8990).** Add "Are you a small business (not limited yourself)?" so partnership interest freed by excess taxable income is deducted in full? Example: $4,000 carried from 2025, K-1 shows $10,000 excess taxable income: IRS allows $4,000; the app's 30% test allows about $3,000 (figure not run). Recommended: Yes. New field.
    (O16) **Dependent tab.** Hide a dependent's own-return screens (job pay, tips, kiddie income, ...) until that return is started, or keep them with a banner? Example: Sidebar says "claimed on the parents' return" while 10 own-return screens are listed; answers there are used nowhere until the return is started. Recommended: Hide them; always keep "About" and "Child's interest and dividends" (those two feed your return). A dependent is not always a child, so wording stays "dependent".
    (details added 2026-12-12 - nothing above is changed; these complete the questions)
    (O4 more) The second half of the problem: the same pay typed both as "combat pay" and as "earned income not in box 1" counts twice (`Line1WageComputations.java:2455-2460`); the planned fix adds a message for that. Full example: W-2 box 1 $1,000, code Q $2,000, two children, $6,000 of care costs: the right credit is $600; typing $6,000 as combat pay gives $1,200. The amount box has no upper limit (`form-childcare-expenses.component.html:810-831`; `CombatPayCreditOnly.java`).
    (O6 where) `form-mortgage-interest-credit.component.ts:90, :199, :432`; `Form8396Rules.java:164-170`.
    (O7 with it) the wording fix for basis rows dropped on Save (N-19 (a)) was parked with O7 but needs no decision.
    (O8 where) `ReferenceData.java:68-72`, `SE_RETIREMENT_DOLLAR_CAP = 70000`. ~~The notice is still missing (N-20).~~ **DONE 2026-12-13:** the notice is at `docs/books/2026/n-25-67.pdf` and the cap is 72000 from it (N-32 (5)).
    (O9 smaller step) a message near `TaxReturnComputeService.java:21737` when the answer is Yes and line 1h is empty - see N-18 (e).
    (O10 example out of date) Since 2026-12-12 the $98,000 case is stopped, not counted twice: the same employer name with a different employer number stops the return (`FORM_4852_EIN_DIFFERS_FROM_STATEMENT`; you can override it, because two employers can share a name), and a Form 4852 that matches no statement gives the message `FORM_4852_REPLACES_NOTHING`. The picker is now only a convenience. Recommendation stays: later.
    (O11 example out of date) Since 2026-12-12 your spouse's $6,000 entered on both tabs counts once (messages `SS_LUMP_SUM_SPOUSE_ROW_ON_BOTH_TABS` / `SS_LUMP_SUM_SPOUSE_ROW_ON_SEPARATE_RETURN`). What O11 still settles: on separate returns a back payment of your spouse entered only on your tab is left off both returns; and the case in N-18 (b).
    (O12 interim step not found) "add the typed line 16e to the worked-out figure and say so" - no such message was found in the code. See N-18 (c).
    (O15 more) The side effect written in N-15 has two parts for a small business that answered No: its own Schedule C / Schedule F interest goes through the 30% test, and its own carryforward from last year is no longer released in full. The one-line way back, if wanted before O15 is answered: `Form8990K1Rows.java`, `if (ebie && !Boolean.TRUE.equals(answered))` back to `answered == null`, plus the note text.
N-15. **OWNER DECISIONS from the second triage (2026-12-12; the remaining 292 review items, read from code, nothing run).** 185 real + 17 new found nearby (6 can change a figure or lose data, 46 block or mislead, 150 wording / cosmetic), 48 not real, 32 already fixed, 13 need a rendered page to judge (pixel gaps, contrast, truncation). Fixes of the real ones are done in batches; these wait:
    (P1) **DONE 2026-12-19 (V798; owner: add the screens - history 2026-12-19T09:46:33).** **A dependent's tab - Jobs and wages, Paid as a contractor, Medicaid waiver payments, Capital gain or loss.** When a dependent files their own return and has (a) a job whose Form W-2 never arrived, (b) contractor work with costs, or (c) a sale of rental or business property, should the dependent's tab get those screens (Form 4852, business expenses, Business property sales / Installment sales), or should the app say plainly that it cannot prepare that part? Example: Ann earned $3,000 delivering food (Form 1099-NEC) and spent $900 on fuel. Today her return taxes the full $3,000 because there is nowhere to enter the $900, and her screens point to screens her tab does not have. Recommended: For now say so on the screens (the wording fixes in batch D / SH need no decision) and show a message when such a statement is entered for a dependent. Add the screens only if dependents' business returns are to be supported (new screens). A dependent is not always a child.
    (P2) **Social Security benefits - back payment for an earlier year, joint return.** Your spouse's tab asks about a back payment and takes the rows, but only YOUR tab asks "Do you want to work out that part using the earlier year's income?" - and only after you say YOU had a back payment. Where should the choice be asked when only your spouse had one? (a) the same question on your spouse's tab (the saved field already exists - no database change - but it is a new question on that screen), or (b) keep it on your tab only and show it there whenever either of you has a back payment. Example: Joint return; only your spouse got $12,000 for 2024, entered on the spouse tab. Nothing asks the question, so the $12,000 is taxed by 2026's figures; the earlier-year method could tax less of it. Recommended: (b) now - no new question anywhere, done in batch I without waiting. Say if you prefer (a).
    (P3) **Foreign earned income (Form 2555).** When you say you left a country early because of war or unrest, the IRS wants the words "Claiming Waiver" at the top of page 1 of Form 2555. Should the app print those words on its Form 2555? Example: 200 days abroad instead of 330, waiver Yes: the exclusion is given, but the Form 2555 shows nothing at the top and the screen tells you to write it by hand on a form you cannot write on. Recommended: Yes - print it in the top margin of page 1 when the answer is Yes (a small change to a Tax Return form, hence the question), and change the screen sentence to say the app prints it.
    (P4) **Get started - "Last year's return" and "Amounts carried over from last year".** Should these two steps show a tick once you opened them and pressed Next, or only when you did something on them? Example: Ann has no carryovers. She opens the step, reads it and presses Next. Today step 2 never gets a tick (step 1 only after an upload or Skip), so the row of steps always looks unfinished. Recommended: Tick after Next, remembered in the browser per user and tax year (no database change).
    (P5) **Your checklist - Notes.** Should you be able to hide a "Note" once you have read it? Example: "Note: your spouse's saved screens are not used on this return." It asks nothing of you but stays as long as the cause exists. Recommended: Leave it (it never stops "Everything is done"). If testers ask: a "Got it" button that hides it on this computer only. Not a saved setting (database change).
    (corrections to N-14) **O3 (Schedule R, you answer No, your spouse's screen says Yes):** the recommendation is now KEEP THE NO - the Schedule R instructions do not support "Yes wins" (the spouse's question is about facts, and a Yes may only mean a nontaxable pension); the spouse's screen says so since 2026-12-12; a BLANK answer of yours with a spouse Yes now works the credit out. **O15 (Form 8990 small-business question):** since 2026-12-12 a No on the opening question with a partner's excess business interest still works Form 8990 out (the interest was lost before); side effect until O15 is answered: the filer's own business interest then also goes through the 30% limit, wrong for a small business exempt from it.
    (not done, need more than a small fix) Form 8941: hiding the employee sections when SHOP = No would empty saved rows on the next save - needs a confirmation first; Home energy credit: the imported Form 5695 carryforward never reaches the screen (needs a backend read).
    (added 2026-12-12) **The 13 "need a rendered page" items are settled:** all 13 were looked at on 2026-12-12 at 1366x768 and 1920x1080 - 2 not real (the grey note text measures 4.76:1), 8 fixed, 3 left for you as N-21 (b), (c), (d). **P4 detail:** the "reviewed" marks on Amounts carried over from last year now survive leaving the page but not a reload (kept in memory, `service/carryover-review.service.ts`); whether they outlast a reload is decided with P4. **Gap in what the second triage covered:** "More time to file" (extension of time) was named in a verifier's task but had no item in its input, so nothing was checked on that screen (`defects/r2_out_G10.md`).
N-16. **From the round-3 fixes of 2026-12-12 (the second triage's real items; fixed where no decision was needed) - what waits:**
    (a) **OWNER: adoption, earlier-year employer benefits on an ordinary child.** A saved earlier-year amount with nothing paid
        this year still stops the return until cleared. Example: $3,000 paid in 2025, nothing in 2026; the old 3,000 stops the
        2026 return. Recommended: ignore it, except for a foreign child whose adoption is final. It reverses the pinned test
        `priorYearOffW2BenefitsAlsoBlockNonSpecialNeedsChild`, so the logic was left alone.
    (b) **OWNER: Social Security back payment on SEPARATE returns.** On a joint return the Family Head's screen now asks the
        earlier-year choice when only the spouse has a back payment (no new question on the spouse's screen; the spouse's
        screen must be saved first). On separate returns the spouse's own return still cannot make the choice. Example: the
        spouse got $12,000 for 2024; it is taxed at 2026 figures. Recommended: allow the question on the spouse's screen for
        separate returns only (P2 route a).
    (c) **OWNER: rename "Home energy credits" to "Home energy credit carried over"?** (an approved sidebar name would change;
        recommended yes). **Rename "Income earned in a US territory" to "U.S. territory"?** (same reason; recommended yes).
    (d) **OWNER: capital gain screen - "Return of capital" and "Less common situations" are always open** for anyone with a
        sale. Keep open (recommended) or open on request?
    (e) **POSSIBLE DEFECT TO CHECK: general business credit list vs the 2026 Form 3800.** The list still has lines the 2026
        draft marks "Reserved" (2k, 2n, 2v among them); names were added to the labels on 2026-12-12 but the values were not
        reviewed against the 2026 form.
    (f) **Spouse tab stays after Remove spouse on a married return** (since the Spouse tab now shows whenever the saved status
        is Married filing jointly / separately): the details are cleared, the empty tab stays until the status changes. Decide
        with N-13 (a).
    (g) **Not done - need a database rename:** two internal names (a business-credit key, a shell key) and the election
        campaign answer saved under two field names (nothing is lost).
    (h) **Not done - refactors:** merging the Family Head / spouse file pairs of two income screens and the two combat-pay
        files; a household-level rule for spouse copies of the fuel and Marketplace screens; the Dividends radios restyle.
    (i) **Seen, not verified:** the mortgage interest credit screen says the three carryforward boxes "are filled" from last
        year's Form 8396 (`form-mortgage-interest-credit.component.ts:204`) - check that they are; the separate-returns panel
        still says "MFS" and "AGI"; Farm income has a fixed "whether you materially participated" string on the spouse's copy.
    (j) **Open e2e observation:** on the Child Tax Credit questions screen the "reason" dropdown sometimes closes by itself
        right after a Save (about one run in two; cause not found; the test retries).
    (details and one correction added 2026-12-12)
    (e more) The 2026 draft's Part III also has no line 1ff. Dropping a value from the list needs a check of saved rows and of the backend line map (`CREDIT_LINES`, `form-general-business-credit.component.ts`).
    (f example) Alex (joint return) removes Pat: Pat's name and SSN are cleared, the tab reads "Spouse" and stays. Recommended: keep.
    (g names) (1) `line19BaseCreditAmount` on Bond credits (Form 8912) - a database column whose name carries an old line number; the label on the screen is right. (2) Names on Tax (line 16) with old Schedule 2 line numbers, for example `schedule2Line17h...` in `form-line16-tax.component.ts` - nothing you see. (3) Election campaign fund: saved as `presidentialElectionFundTaxpayer` on your screen and `spouseFundElection` on your spouse's; the return reads every spelling. Recommended: leave (3); do (1) and (2) with the next rename migration.
    (i correction) The third part is FIXED: Farm income now reads `whether ${this.who.subj} materially participated` (`form-farm-income.component.ts:728`). Still open: the mortgage boxes at `:204`, and the separate-returns panel title "File as married filing separately (MFS)?" (`persistent-mfs-toggle-panel.component.ts:36-40`).
N-17. **OWNER DECISIONS not recorded before (2026-12-11 and 2026-12-12).** (a)-(c) are wordings already in the app, chosen without you - confirm or change. The rest are open.
    (a) **"Continue anyway" (was "Compute anyway").** Top bar, after Compute return finds items to review: "Items to review ... Do you want to continue anyway?", other button "Review first" (`app.topbar.ts:284`, `scenario-warnings-dialog.component.ts:34`). Options: keep, or "Work out anyway". Recommended: keep.
    (b) **"Work out your return first".** Heading of the dialog shown when you open a Tax Return form before a return exists (`shell.component.ts:1891`). Its text still says "Choose Compute return at the top" - that is the button's real name. Options: keep; or rename the button too (a bigger change, the guard test allows "Compute return"). Recommended: keep.
    (c) **"Delete" for a statement and for last year's uploaded return.** Statement toolbar (`statement-entry-toolbar.component.ts:37`, confirmation at :137) and Last year's return (`form-prior-year-1040.component.ts:158`, :499-501, "Delete uploaded return?"). It follows the word rule (Delete = gone for good). Recommended: confirm. Small TO-DO with it: the statement confirmation still says "This will remove its data" and the handler is named `remove()`.
    (d) **"Add a Form 1099-..." links.** About 30 links on 15 screen files (Interest, Dividends, IRA, Pensions, Social Security benefits, Capital gain or loss, Other income, Other earned income - both copies; for example `form-interest-income-taxpayer.component.ts:262-264`, `form-other-earned-income.component.html:64, 236`). The word rule says Add + the thing, with no "a". But these are links that open a statement screen, not buttons that add a row. Options: (1) keep; (2) "Add Form 1099-INT"; (3) "Go to Form 1099-INT". Recommended: (2), one pattern everywhere; the e2e pins follow.
    (e) **The seller's SSN or EIN is shown in full.** Standard or itemized deductions, mortgage interest paid to the seller: the box `sellerFinancedLenderTin` is plain text (`standard-deductions/sd-interest.component.ts:97-99`). On Interest the buyer's SSN is hidden with a Show button (`form-interest-income-taxpayer.component.ts:772-773, 1646`). Options: hide it the same way (recommended), or leave.
    (f) **"You do not need to change anything."** It ends two Schedule 1-A notes: `SCHEDULE_1A_LINE4_MORE_THAN_FIVE_EMPLOYERS` and `SCHEDULE_1A_LINE28_MORE_THAN_TWO_VEHICLES` (`Schedule1AComputations.java:1066`, `:1094`). Example: tips from 6 employers; the form has 5 rows, the sixth goes on an extra Schedule 1-A and the total already includes it. Should a note that asks nothing of you be shown at all? Options: keep (recommended - it explains the extra page), or show it only on Your checklist as a Note. First check N-18 (s): the sentence is true only if the app really prints the extra Schedule 1-A.
    (g) **Two Social Security back-payment stops cannot be overridden.** `SOCIAL_SECURITY_LUMP_SUM_ALLOCATION_REQUIRED` (`TaxReturnComputeService.java:31648`): the earlier-year method is chosen but there are no earlier-year rows. `SOCIAL_SECURITY_LUMP_SUM_PRIOR_YEAR_REPORTED_REQUIRED` (`:32069`): a row has an amount but "taxable benefits previously reported" is blank; the message itself says "Without it the election saves no tax". Both are in `NonOverrideableFlags.java:284, 296`. Example: you got $12,000 for 2024 and left 2024's taxed benefits blank - the return is not worked out at all. Options: (1) keep both stops; (2) make the second a warning and tax the usual way; (3) read a blank as 0. Recommended: keep the first (nothing can be worked out), let the second be overridden. TO-DO either way: both link to the Family Head's Social Security benefits screen even when the row is your spouse's (`flag-form-links.ts:337, 344`), and both messages still quote the old labels 'Amount allocable to this prior year' and 'Prior-year taxable benefits previously reported' - check them against the screen.
    (h) **EV charger and fuelling equipment credit (Form 8911): blank "Date placed in service".** Since 2026-12-12 a property with no date earns $0 and the return only shows a message (`FORM_8911_PROPERTY_NO_CREDIT_<side>`, `Form8911Stops`). The screen lists the date under "Still to answer" (`form-alt-fuel-credit.component.ts:413`) but shows no required mark. Example: a $3,000 home charger with no date gives $0; dated 05/01/2026 it gives $900. Options: (1) keep the message; (2) stop the return and mark the date as required. Recommended: (2) - a silent $0 is easy to miss.
    (i) **What applies to you: the chip always says "Add spouse" / "Add a dependent"**, even when that person exists; it then just opens the person's tab. Options: leave; or "Open spouse" / "Open dependents" once they exist (recommended).
    (j) **A dependent's tab: the name "Tips, overtime, car loan interest and senior deduction".** A dependent's copy mostly takes car loan interest only, yet the heading and the sidebar show the full name (pinned at `additional-deductions-screen.spec.ts:48, 124`). Options: keep; or "Car loan interest" on a dependent's tab (names table, `screen-names.data.ts:111-112`, names.json + gen.py). Recommended: keep until O16 is decided.
    (k) **A worked-out value shown inside an empty box** ("Worked out: $..." as grey text; Mortgage subsidy recapture, Premium tax credit and at least two more screens). The review asked for a line under the box instead. Options: keep (the screen checklist, line 199, allows it - recommended), or one rule for all screens. Not a per-screen fix.
    (l) **"Your address" got Clear all; your spouse's address screen did not**, because its "Same as the Family Head's address" box already clears everything. Confirm, or add Clear all there too. Recommended: leave.
    (m) **EV charger and fuelling equipment credit: "Was it used mostly outside the United States?"** Yes means no credit (a warning shows at once). Turning the question round ("used mostly in the United States?") would flip saved answers and needs a migration. Recommended: leave.
    (n) **Two error texts that name the technical date format:** "Field 'x' must be ISO yyyy-MM-dd." (`personal/PayloadCoercion.java:132`) and "Dependent dates must be ISO yyyy-MM-dd." (`DependentService.java:343`). You would see them only if a screen sent a bad date, and the screens do not. Options: leave (recommended), or "Enter the date as month/day/year."
    (o) **Year-first dates in texts printed on Tax Return forms and attached statements** (left on purpose - they are not messages): the Form 8396 line 3 note, the casualty asset description (`CasualtyDisposedAssets`), the line 4a / 4c attachment texts. Changing them changes what a Tax Return form prints, so it needs your approval. Recommended: month/day/year there too. Not checked: which of them print a date today.
    (p) **Section titles inside a screen that keep the old word** although the sidebar name changed: "Filing status", "Pension withdrawals", "Income adjustments", "Digital assets", "Medicaid waiver payments". Options: keep where it titles one section of several (recommended), change where it is the only title on the screen; or match the sidebar names everywhere.
    (q) **"Dependents" as link text.** `form-ctc-actc-screening.component.ts:80` (Child Tax Credit questions), `form-earned-income-credit.component.ts:100` and `:179` ("Add child not on Dependents"), `form-form8862.component.ts:162, :170, :206` (Credits after disallowance). No sidebar row is called Dependents now; each dependent has an "About ..." row, and the link opens the list of dependents. A dependent is not always a child. Options: "your list of dependents" (recommended), "the dependent's tab", or keep.
    (r) **The word "you" on the Spouse tab.** The only "you" left on your spouse's copies is the link text and sidebar name "About you". If no "you" at all is wanted on the Spouse tab, that sidebar name changes (names.json). Decide with N-5.
    (s) **Statement date boxes show only a tooltip for an impossible date.** 17 date boxes on 7 statements (Forms 1095-A, 1095-B, 1095-C, 1098-VLI, 1099-B, 1099-LTC, W-2G): the box turns red and the reason shows only when the mouse rests on it (`directives/us-date.directive.ts:59-60`). Input screens print a sentence under the box. A sentence on a statement needs a place in each statement's layout - a change to how statements look, hence the question. Options: (1) keep the tooltip; (2) one message line under the statement toolbar (recommended - the grid of boxes does not move); (3) a sentence under each box.
    (checked, nothing to decide) "another taxpayer" -> "another person" is done in the screens and messages. The one hit left, "another taxpayer identification number" (`TaxReturnComputeService.java:18109`), is the IRS name of a number, not a person. The Tax Return form previews carry IRS text and were not searched.
N-18. **POSSIBLE DEFECTS - seen during the fixes and triage of 2026-12-12, NOT verified.** Each needs a read of the code or the IRS text (or one run) before anything is changed.
    (a) **Tips, overtime, car loan interest and senior deduction - the overtime note and the return pick Forms W-2 differently.** The screen matches a W-2 to a person by SSN or by name (`statementOwnedBy`, `form-additional-deductions.component.ts:370`); the return matches by SSN only. Example: your W-2 has a mistyped SSN and $3,000 under box 12 code TT; the screen says "$3,000 is used", the return may not use it. Fix one rule for both, with N-13 (b).
    (b) **Social Security back payment, a household that split into separate returns where the Family Head chose Head of household.** The 2026-12-12 guard leaves rows marked "your spouse" off a Married filing separately return only (`LowMediumG2.mergeSpouseLumpSum`). Example: your spouse's $6,000 for 2024 typed on your tab could still count on your Head of household return.
    (c) **Tax (line 16): a typed figure is dropped without a word** (triage V47). Section 962 inclusions win over a typed Section 962 tax, and the PFIC payout details overwrite a typed Form 8621 line 16e (`TaxReturnComputeService.java` about 11624-11655, 11695-11710). Example: you type $900 as the fund's tax and also fill payout details that work out to $650; the return uses $650 and says nothing about the $900. Fix: a message (not a stop) when both are filled. It also covers the interim step of O12.
    (d) **Public safety officer $3,000 insurance premium exclusion** (Other earned income + Pensions; V37). If the two screens hold different premiums the total excluded can be less than allowed. Example: $2,500 typed on each screen gives $2,500, not $3,000. Rare.
    (e) **Disability pension left on line 5b** (V38; the decision part is O9). The Pensions answer Yes plus "I confirm it is in wages" is never checked against line 1h. Example: a $12,000 disability pension stays on line 5b - same tax, but it is not counted as earned income for the earned income credit, the IRA limit or Form 2441. Smaller step: a message near `TaxReturnComputeService.java:21737`.
    (f) **A dependent's own return, the "your children" list** (V5). A listed child is dropped only when the SSN matches one of the household's dependents (`DependentOwnInputs.java` about :219-235). A child typed with a blank SSN was not traced; it may count on both returns for the earned income credit.
    (g) **A blank date of birth lets an age test pass** (V3 / V10). Form 8615 (kiddie tax): the age test is skipped with no date of birth. Form 4972 (lump-sum payout): a Yes to "born before January 2, 1936" stands with no date of birth (`Form4972Eligibility.bornBefore1936OrUnknown`). To check: the return normally stops on a missing date of birth anyway - confirm that stop covers both.
    (h) **Depreciation: the bonus rate for a 2026 asset** (V82). A blank "elect out" answer takes bonus depreciation, which is the IRS default. The rate applied was not checked against the 2026 Form 4562 instructions.
    (i) **Pensions, General Rule wording** (V46, fixed 2026-12-12). The date November 19, 1996 was taken from the quote in the code (`SimplifiedMethodRequired.java:9-16`), not re-read from the IRS PDF. Re-read it once.
    (j) **Carbon oxide sequestration credit (Form 8933): the figure shown on the screen** (V63). The return stops a blank or pre-2023 equipment date (`FORM_8933_EQUIPMENT_BEFORE_2023`). To check: whether the screen still shows a credit for a facility the return will stop.
    (k) **Noncash gifts (Form 8283), a mixed list with nothing typed on Standard or itemized deductions.** Example: clothing $600 + a donated car $4,000, no amounts typed: the $600 is deducted from the list, the car is not, and no `FORM_8283_LIST_NOT_DEDUCTED` message appears now (the screen note does say a vehicle is entered there). Also the screen's check ignores the two typed basis boxes (`charitablePfCapGainBasis`, `charitableUnrelatedUseTangibleBasis`): a basis typed with no value makes the screen say "worked out from this list" while the return does not (`Form8283Compute.java`, `utils/noncash-charity-screen.ts` `listIsDeducted`).
    (l) **Clean hydrogen production credit (Form 7210).** It has the same kind of "increased amount / wage rules / construction date" question that was wrong on Form 8933 (five times whatever the answer). Not checked against the Form 7210 instructions (`Form7210Compute.java`).
    (m) **Paid as a contractor but really an employee, your screen: the "Filing jointly?" link** opens your spouse's screen from your tab without switching tab (`openLinked`, `form-uncollected-ss-medicare-taxpayer.component.ts`). e2e covers it and it works today; a pattern to check.
    (n) **Capital gain or loss on a dependent's tab:** the property-type choices still read "(goes on Sale of business or rental property)" - a screen a dependent's tab does not have (`utils/capital-gain-loss-screen.ts:116-118`, one shared list). The warning under it explains. Ties to P1.
    (o) **Qualified business income: a typed 0 is read as blank** and filled from last year's loss (`QbiCarryforwardSeed.java`). Meant so, but you cannot say "no loss carried" by typing 0. Example: last year's loss $5,000, you type 0: 20% x ($40,000 - $5,000) = $7,000, not $8,000.
    (p) **What applies to you: a tick may stay on screen after a failed save.** A normal failed save unticks the box and shows the error (`service/tax-scenario.service.ts:42-48`). Not checked: a failure before the page redraws (sign-in refused). Cheap guard, no run needed: in the `catch` at `forms/form-tax-scenarios-select.component.ts:241` set the box back to the saved value. Low harm.
    (q) **A dependent's Jobs and wages: "wages earned while in prison".** Is the amount held to the dependent's own Form W-2 total? The screen side is fixed; what the return does with a saved amount larger than the pay was not traced (`TaxReturnComputeService.java` near :4016). Example: Ann's W-2 shows $2,000; an old save holds $7,000. Does line 1 subtract $7,000 or $2,000? If not capped, cap it at that person's wages.
    (r) **Amounts carried over from last year: checked by reading, not by a two-year run.** The automatic carry was confirmed in the bridge code only; whether the box shows the amount or stays empty is confirmed only for Form 8859 (stays empty). The 2026 Forms 8839, 8396, 5695 and 8859 used for the check are IRS drafts - re-check when final. The bond premium sentence could not be checked at all (N-20).
    (s) **Does the app print the additional Schedule 1-A** when there are more than five employers with tips or more than two vehicles? Two notes say "You do not need to change anything" (N-17 (f)); not checked.
    (t) **Social Security benefits, your spouse's tab on separate returns:** do the "lived with you" answer and your spouse's back-payment rows reach your spouse's own return? Not followed to the end (ties to N-16 (b)).
    (u) **General business credit - disabled access costs (Form 8826):** the message asks for two things but only the fixed-base percentage is tested; average gross receipts (line 7) is not.
    (v) **"More time to file"** was not covered by the second triage at all (see the note in N-15).
N-19. **TO-DOs from 2026-12-12 that need no decision - small fixes, wording, renames and refactors not done.**
    (a) **Suspended passive losses: a basis row with no partnership / S corporation chosen is dropped on Save without a word** (V25). Example: you type a beginning basis of $12,000 and pick no partnership; after Save the row is gone, and "Still to answer" names the row but not the lost $12,000. `form-passive-activity-carryforward.component.ts:635-642` (`normalizeForSave`). Options: keep the row and let the return ignore it (better), or say "rows with no partnership chosen were not saved" in the Saved message (smaller).
    (b) **Rental and royalty income: Clear on the first section, then Save, deletes every property without saying so** (V43). `normalizeForSave` saves `properties = []` unless the opening answer is Yes. Example: three rental properties entered; Clear on the first question; Save; all three are gone. Fix: the Clear question names the properties, as on More time to file.
    (c) **Refund and amount owed: the underpayment-penalty boxes show whenever an amount is owed** (V51). There is no Form 2210 when tax less withholding is under $1,000. Fix: hide the boxes only when the worked-out return has no Form 2210 (do not test the balance due - that is not the IRS test).
    (d) **EV charger and fuelling equipment credit: opening question** (V64). A Schedule K-1 code AO credit needs no property row; the opening question could add "or get this credit on a Schedule K-1 (code AO)". Check first whether it already says so (the K-1 box at `form-alt-fuel-credit.component.ts:77` does).
    (e) **Interest, help for the business-interest question:** add "Answer Yes and still enter personal interest below" (`data/interest-income-help.ts:90`; the screen note already says it).
    (f) **Schedule 1 Tax Return form: a 2025 leftover that never runs.** `form-tax-return-schedule1.component.ts:525` looks for the header year text '25'; the 2026 form prints "26". Removing it changes nothing you see, but it is in a Tax Return form file.
    (g) **Jobs and wages does not use the shared "whose W-2" helper** (`utils/own-w2s.ts`, used by Tips, Medicaid waiver payments and Paid as a contractor). The two copies can drift apart. Do it with N-13 (b): that fix is one line in `utils/own-w2s.ts`, and the name match already exists in `utils/statement-owner.ts`.
    (h) **Stale comments:** `Line1WageComputations.java:1323-1327` says the two public safety officer caps are independent, "known limitation" - the cap has been shared since D-1h-9; `entity/OutForm5695.java:9` gives Form 5695 its 2025 title "Residential Energy Credits".
    (i) **The list of statement boxes that can stop a return - promised to you, not written yet.** No such list exists. Starting points: `StatementBoxChecks.java:33-38` (`W2_WITHHOLDING_MORE_THAN_WAGES`, `W2_SOCIAL_SECURITY_TAX_MORE_THAN_RATE`, `W2_MEDICARE_TAX_MORE_THAN_RATE`, `W2G_WITHHOLDING_MORE_THAN_WINNINGS`, `FORM_1099R_TAXABLE_MORE_THAN_GROSS`, `FORM_1099DIV_QUALIFIED_MORE_THAN_ORDINARY` - whether each stops the return was not checked); `StatementWithoutScreen.java:23-24` (`FORM_1099_LTC_FORM_MISSING`, `W2_CODE_W_FORM_8889_MISSING`, both cannot be overridden); the SSN stops ("does not belong to the family"). Statement boxes carry no required marks today; the list is needed before any are added.
    (j) **1,051 labels on 11 forms are raw PDF paths** (they read "Page1 0 F1 01 0"; review FN-2, `ux-research/review-2026-12/findings/field_names.md:129`). Form 8853: 38, Form 8889: 27, Form 2555: 160, Form 4684: 162, Form 4797: 182, Form 6252: 49, Form 6781: 71, Form 8824: 63, Schedule K-1 (Form 1041): 74, K-1 (Form 1065): 111, K-1 (Form 1120-S): 114. The same number of help lines in `capital-statement-configs.ts` read `Enter the value printed for "Page1 0 F1 01 0" on Form 8853.` The review says Forms 8853 and 8889 can be reached; the reviewers disagreed on the rest. First step: establish which of the 11 you can actually open. Then write labels for those and delete the rest.
    (k) **Messages outside the rewritten batch still print "Taxpayer" / "Spouse" from code values** - about 50 backend files hold such a choice, by a rough search. Belongs with N-6.
    (l) **Help texts that say "your" on your spouse's copy:** Suspended passive losses help titles "Your basis in a partnership" / "Your stock basis in an S corporation" (`data/passive-losses-help.ts:104, 126`; the screen titles were fixed); the 21 rows of Amounts carried over from last year (fixed help; the 15 older rows also give bare form numbers with no IRS title). A help that knows whose copy it is on is a rewrite.
    (m) **Amounts carried over from last year, opening text** (`form-prior-year-carryovers.component.ts:56-57`): "Each amount is entered on its own form" - but most are brought in automatically. Reword.
    (n) **Mortgage credit certificate credit: link text "Deductions"** (`form-mortgage-interest-credit.component.ts:145, 147`); the sidebar name is "Standard or itemized deductions".
    (o) **Adoption expenses:** the help pop-up title still says "Adoption expenses and benefits" (`data/adoption-expenses-help.ts:42`; the heading is "Adoption expenses"); the earlier-year benefits box disappears the moment it is cleared (abrupt). The plain "Year the adoption became final" box is in N-21 (e).
    (p) **Count pills still red at 0** on Jobs and wages (`.employment-badge.empty`, `form-employment-taxpayer.component.ts:597`) and Medicaid waiver payments (`.tips-badge.empty`, `form-medicaid-waiver-taxpayer.component.ts:702`); they were made grey on Adoption, Childcare and Other earned income.
    (q) **Qualified business income:** show the amount filled from last year as grey text in the box (optional, not done).
    (r) **Refactors and renames already listed elsewhere, kept here only as pointers:** N-16 (g) names and (h) merges; N-15 "not done" (Form 8941 sections, Form 5695 carryforward on the screen); N-10 D1-D4.
    (s) **Tidy-up left by the required-marks round:** see N-24 (e).
    (t) **Blank filing status stop:** see N-8.
    (u) **Yes / No groups not named for screen readers:** see N-21 (f).
N-20. **Documents missing from the docs folder (TO-DO - the IRS texts are the only reference, so these block checks).**
    (a) **Pub. 550 (Investment Income and Expenses)** - not in `C:/us-tax/docs` in any edition. The bond premium carryforward sentence on Amounts carried over from last year could not be checked (`form-prior-year-carryovers.component.ts:194`, "For the rules, see Pub. 550 ..."). It does match the regulation the backend cites (Reg. 1.171-2(a)(4)(i)(C), `PriorYearCarryFill.java:25-26, 398`). `interest-income-help.ts` cites Pub. 550 too. To do: save the PDF into `docs/books`, then re-read both texts.
    (b) **`docs/books/2026/i2210.pdf` is the 2025 edition** (its first page reads "2025 Instructions for Form 2210"). Replace it when the IRS publishes the 2026 instructions, then re-check the four period rates of a 2026 return (April 2026 to April 2027; the rate for the first quarter of 2027 is not in the folder).
    (c) **DONE 2026-12-13** (the notice is at `docs/books/2026/n-25-67.pdf`; the cap is $72,000 from it, N-32 (5)). ~~**Notice 2025-67 (2026 retirement plan limits)** - not in the docs folder.~~ Was: It gates the self-employed retirement cap: the app still uses $70,000, the 2025 limit (`ReferenceData.java:68-72`). Example in N-14 O8. To do: save it into `docs/books/2026`, then set the cap from it.
    (d) **2026 forms used as IRS drafts:** Forms 8839, 8396, 5695, 8859 (N-18 (r)) and Form 3800 (N-16 (e)). Re-check when the final forms are out.
N-21. **Look and accessibility leftovers (2026-12-12; 20 screens were rendered at 1366x768 and 1920x1080).**
    (a) **OWNER DECISION (brand colour) - link green is too pale.** The green of links, "Add a Form ..." links and text buttons is `#10b981`: 2.54:1 against white and 2.33:1 on the blue note background; readable text needs 4.5:1. On every screen. Links take `var(--p-primary-color)` (`form-link.component.ts:26`, fallback `#3538cd`); `styles.scss:15` sets teal `#0ea5a4`, yet the page shows the theme's default green (`app.config.ts:22`) - three colours disagree and why the theme wins was not traced. Options: (1) a darker green for link text only (about `#047857`, 5.5:1) and the brand green for buttons (recommended); (2) indigo `#3538CD` from the 2026-Q2 design; (3) keep.
    (b) **OWNER DECISION (look, every screen) - boxes in one row are not level when one label takes two lines.** Seen at laptop width on 9 of the 20 screens, for example Foreign financial assets (Form 8938) and Bond credits. The box under a two-line label sits 17 px lower than its neighbours; up to 34 px on Sales paid over several years. Cause: one shared rule, `.form-view .row { align-items: start }` (`us-tax-ui/src/styles.scss:255-260`). Options: (1) leave; (2) line the boxes up at the bottom - one line, but it moves the hint text under a box and also reaches the statement screens; (3) shorten the long labels screen by screen. Recommended: (3) for the screens named; (2) only after looking at a statement screen with it.
    (c) **TO-DO (other screens not checked) - stacked rows touching:** 0 px between a box or Yes/No row and the label under it. Fixed on the 9 screens rendered (Other adjustments to income, Dividends, Pensions, Other income, Childcare - 15 places, Adoption - 10 places, the Chapter 11 section of Jobs and wages, and others). The shared style only spaces rows inside `.section-item`, so screens not rendered may still have it. Options: one shared rule (it also reaches statements, so it needs your yes), or fix per screen as each is reviewed (recommended; add it to the screen review checklist).
    (d) **OWNER DECISION (taste) - dropdowns are white with a border, text boxes are grey with none.** Seen on Self-employment tax options (the country list); the same on every screen (it comes from the PrimeNG theme). Options: leave (recommended), or restyle every dropdown.
    (e) **TO-DO (small) - Adoption expenses:** "Year the adoption became final" is a plain browser box, not the app's styled one (`form-adoption-expenses.component.html:365-369`), and that screen's help icons show "?" where every other screen shows "i".
    (f) **TO-DO - Yes / No groups not named for screen readers, on most screens.** The label points at a group, which a screen reader does not read out. Fixed (`id` + `aria-labelledby`) on about 12 screens; 76 of 97 screen files with such a group still have none - for example Noncash gifts (3 groups), Business property sales, Qualified business income, Investment interest, Business interest limit. One sweep; keep the `for` attribute (e2e selectors use it).
    (g) **OWNER DECISION (small) - "required" is still announced on boxes with no mark** (`aria-required` left on unmarked boxes; 25 screen files). Named by the reviewers: both address screens, Marital and filing status (married / nonresident alien), Election campaign fund, the Dividends opening question, Child and dependent care, Medicaid waiver payments, the Other income opening question, the Social Security back-payment row, the wages box on Paid as a contractor, and the dependent's "claimed by" list. Recommended: make it follow the mark.
    (h) **TO-DO (not seen on screen) - College tuition credits: "Remove" beside "School N"** (review R66). No school row came up in the visual run. Open the screen, add a school, look where the button sits.
    (i) Already listed elsewhere: Form 8839 preview shadow (N-13 (g)); statement date tooltip (N-17 (s)).
N-22. **Guard tests: what they let through; tests missing; tests written but not run (2026-12-12).** The four guard tests are in `us-tax-be/src/test/java/com/ustax/microservices/`. `FlagWordsGuardTest` and `ScreenNamesDriftTest` are new files, not committed yet (N-23).
    (a) **`FlagWordsGuardTest` (banned words in messages) - what it allows:** 12 names with "taxpayer" in them (Individual / Adoption / plain "Taxpayer Identification Number", each in two spellings; Taxpayer Advocate Service; Taxpayer Assistance Center; "Taxpayer (Donor) Statement"; "small business taxpayer"; "qualifying taxpayer"; "qualified farm-related taxpayer"); 2 button names ("Compute return", "Compute Return"); 5 kept messages (the election statement "the taxpayer elects not to deduct the special depreciation allowance"; "you must figure the penalty yourself" and "to figure your penalty" - quoted from Forms 2210 / 2210-F; "only if you are using it to figure" - Schedule J; "add them and figure the tax on the total amount" - Form 4972); 2 labels never printed ("the taxpayer", "the spouse"). The noun "figure(s)" (23 messages) passes by rule. Limits: it reads message text written in the code only (a date or id joined on at run time is not seen); wrappers two levels deep are not followed (for example the Form 8933 block); notes and API errors are not covered; it is slow (about 2 minutes). Not re-run after the last one-line rewording of `FILING_STATUS_QSS_NO_DEPENDENT_CHILD`.
    (b) **`ScreenNamesDriftTest`:** no allow-list. It compares the backend table (`ScreenNames.TABLE`, 183 rows) with `screen-names.data.ts`, and skips itself when the us-tax-ui folder is not beside us-tax-be.
    (c) **`YearFreeFieldNamesTest`:** allows 4 columns (`carryforward_from_2022..2025`) and 5 screen names (`carryforwardFrom2022..2025` = N-10 D1; `placedIn2025`, a helper on the depreciation screen whose year is fixed by the bonus depreciation law). It reads only the input-table columns and `forms/*.component.ts/.html`, years 2022-2027; N-10 D2, D3 and D4 are outside what it reads. The screen half skips without the UI folder.
    (d) **`RequiredFieldErrorsTest`:** no allow-list. It checks that a required box sits under a marked label. It does NOT check the reverse - a marked box with no red sentence (the list in N-24 (b)).
    (e) **Tests missing:** home office with no business taking it (`HomeOfficeUntaken`) has unit tests only - e2e step to add in `home-office-screen.spec.ts`; example to pin: office 200 of 1,000 sq ft, interest $10,000, no Form 8829 business -> Schedule A keeps $10,000, not $8,000. Casualty with the disaster question blank: the backend test `ScheduleAComputationsCasualtyEventTest` was asked for and not written (blank gives no deduction; Yes gives it). `FORM_8826_NOT_ELIGIBLE` (disabled access credit): no test at all. "Add spouse" link from What applies to you and Your checklist: unit tests only. Your checklist "Your return is worked out" + "Open Form 1040": unit tests only. The "Various dates" label fix on Noncash gifts / Foreign financial assets: no component test.
    (f) **Tests written but never run:** the first triage's new e2e tests in `line8853-msa-ltc`, `line8889-hsa`, `line1040sr-elderly-disabled-credit`, `line8814-child-interest-dividends`, `section121-home-sale-exclusion` (written from helpers; `line1a-form4852` was run and fixed; whether later runs covered the others was not checked). Two guesses to watch in them: the dependent seed field names in the Form 8814 test, and a second blocking flag changing the 409 reply. Also test "B2" in `stage1-statement-fills.spec.ts` (the selector `homeMortgagePointsType_full` may need a tweak) - check it was in the 67-spec run.
    (g) **e2e pins changed but not run** (messages round and visual round, the last work of 2026-12-12): `form2555-full-days-figured`, `mortgage-subsidy-screen`, `territory-income-screen`; `additional-deductions-screen`, `business-casualties-screen`, `business-property-sales-screen`, `like-kind-exchanges-screen`, `installment-sales-form-6252`, `lump-sum-screen`, `home-office-screen`. Worth running too (text or layout changed, no pin found): `dividend-income*`, `social-security-benefits-screen`, `childcare-screen`, `adoption-screen`, `digital-assets-screen`, and any spec that types a date into Jobs and wages, Interest, IRA or Pensions.
    (h) **Test notes:** `small-employer-plan-credit-screen.spec.ts` runs Compute return mid-way with other answers still blank (`overrideFlags: true`); if that proves fragile, drop the three lines from `const early` to the `expect(asked...)`. The e2e helper `seedRequiredDob` -> `seedSpousePriorYearTaxZero` (`e2e/helpers/seed-dob.ts`) writes your spouse's Refund and amount owed screen on EVERY return, also Single ones; the app now drops it silently (`NotJointSpouseForms.NOT_NAMED`) - the helper seeds a state no user reaches. Child Tax Credit questions dropdown closing after a Save: N-16 (j). Lesson from 2026-12-12: put the general return specs (`line16-tax`, `line13a-qbi-deduction`) in every related run.
N-23. **TO-DO before the next deploy: what is deployed, what is not, and the regression (state at 2026-12-12).**
    (a) **Production** runs backend 21dc9f73 and UI 5500913 (deployed 2026-12-11 about 16:55). Nothing done after that is live.
    (b) **Committed but not deployed:** 13 backend commits (30f33510 to f1181656) and 13 UI commits (214fef2 to 69b1b89) - sidebar names stage 2, word rules, required marks and dates, the defect fixes, the year-name rename, review rounds 1 and 2.
    (c) **NOW COMMITTED AND PUSHED (be f1181656, ui 69b1b89; history.md 2026-12-12T15:30) - not deployed. When this entry was written it was not committed:** the last work of 2026-12-12 (the messages round and the visual round). Backend: 311 changed files and 6 new ones (`FlagDates.java`, `ScreenNames.java`, `FlagWordsGuardTest.java`, `ScreenNamesDriftTest.java`, two e2e run records). UI: 56 changed files and 2 new ones (`date-input.component.spec.ts`, `UI-PRINCIPLES.md`). This includes the date sentence of N-13 (h). In `C:/us-tax` the `diagrams/*.drawio` files show as deleted and not committed - not looked into; check before committing.
    (d) **Migration V743** (`V743__year_free_column_names.sql`) is the only new migration. It only renames columns (with rollbacks); no data is moved; no function, trigger or view reads those columns. Besides the input tables it renames columns on `out_form_4868`, `out_form_8839_child` and `out_form_8863_student`. It has never run against a database - checked by reading only; local dev needs a full restart to apply it. It runs when the backend starts, and field names changed on both sides, so the backend and the UI must go out together.
    (e) **The FULL e2e regression has not been run on anything since 21dc9f73** (your rule: only on request). The last full run was on d41e3c4d: 2,841 passed, 1 failed, 1 flaky. Only related specs were run on each change: sidebar names stage 1 (27 + 17 + 85 of 86 tests), stage 2 (92 specs, 575 tests), word rules (50 specs, then 14), required marks and dates (403 tests), defect fixes (97 spec files, 271 tests), year names (43 spec files, 308 tests), round 1 (151 tests), round 2 (67 spec files, 364 tests). No e2e at all after the blocking-message rewording (be 8a360863) and after the last two rounds (N-22 (g)). It must run before the next deploy; this widens N-2 to 2026-12-12.
    (f) **Order for the next deploy:** commit (c); run the specs of N-22 (f) and (g); run the full regression when you ask for it; deploy backend and UI together; watch V743 apply. Production Postgres is yours to start and stop.
N-24. **Required marks - what the round of 2026-12-11/12 left as it was.** The rule: a box is marked required only when leaving it blank stops the return.
    (a) **OWNER DECISION / TO-DO - about 30 boxes that can stop a return for a reason their screen cannot see.** They depend on a statement, another screen or a worked-out figure, so they were left as they were (most unmarked, a few marked always). Options: (1) leave - the blocking message names the screen (recommended for now); (2) let the backend tell each screen which boxes are needed. Not re-checked one by one against today's screens.
        Depends on a statement: Sales of investments and property (both tabs) - "Value of property or services received", needed when Form 1099-S box 6 is ticked. Digital assets - the question is marked always on your tab and never on your spouse's (the two copies disagree until decided); the only stop is a Form 1099-DA with proceeds and a No or blank. Interest (both tabs) - opening question marked always; it stops only over $1,500 of interest or dividends. Child's interest and dividends - foreign account and trust questions, same $1,500 test. MSA and long-term care - per diem payments, with a Form 1099-LTC. Other income (both tabs) - ABLE costs (Form 1099-QA) and 529 / Coverdell costs (Form 1099-Q box 2). Farm income and Farm rental - agricultural program payments (Form 1099-G box 7 / 9). Premium tax credit - opening question, when a Form 1095-A shows advance payments. Tips (both tabs) - typed box 3 / box 7 wages. Pension lump sum - "after-tax contributions" is marked whenever box 2a is blank; the return also needs box 5 blank. Qualified business income - patron amounts stay marked with no Form 1099-PATR box 7.
        Depends on another screen: Your address - State, needed only when the sales tax tables are chosen on Standard or itemized deductions (`SALES_TAX_TABLE_STATE_MISSING`). Business casualties - "Which rental property". Noncash gifts (Form 8283) - the appraisal question and the list itself, when over $500 of noncash gifts is on Standard or itemized deductions. Home office - "also entered on Standard or itemized deductions?". Foreign tax credit - asset basis, with investment interest and over $5,000 of foreign income. Marital and filing status - "lived in the same home" (marked always) and the head-of-household qualifying person's name. Rental - "lived apart all year". About your spouse - date of birth is marked even on a separate return with a blank spouse. SSN on About you / About your spouse - marked always; it stops only with Forms 4137 / 8919. Small employer plan credit - your spouse's copy is marked on a return that is not joint.
        Depends on a worked-out figure: Child and dependent care - line 16 total costs, and the other spouse's earned income. About (a dependent) and About you / your spouse - the citizen / qualified alien question (Schedule 3-A). Depreciation asset - recovery period. Business interest limit (Form 8990) - opening question, when last year carried disallowed interest. Refund and amount owed - last year's tax. Rental - the 500-hours question (net investment income tax). IRA (both tabs) - December 31 value. Standard or itemized deductions - mortgage average balance; "what it is" on line 17 when only a K-1 brings it; the disability question when the costs come from Form 2106.
        Group rules with no single box to mark: Adoption - needs a child row when Form W-2 box 12 code T is present. Form 7207 - components (and the vessel New / Retrofitted pair has no label). Form 8933 - tons. Form 7210 - kilograms. Fuel tax credit - gallons. Form 6765 - research costs. Form 8941 - employees list. Estimated tax payments - the four withholding periods. Medicaid waiver payments - with the election, the mark shows on every row.
    (b) **TO-DO - marked boxes with no red sentence when left blank** (listed 2026-12-12, not changed). IRA (both tabs): "entered every Form 1099-R?"; date of the transfer to charity; December 31 value. Paid as a contractor but really an employee (both): the firm's federal ID (blue note only). About (a dependent): first name, last name, SSN, date of birth, relationship, the Yes / No questions. Dividends (both): "entered every Form 1099-DIV"; three holding-period boxes. Household employees: the $1,000-in-a-quarter question. Interest (both): four seller-financed boxes; the foreign account question. Child and dependent care: the earlier-year Form 2441 block (about ten boxes); the employer benefits question; the other spouse's earned income. Marital and filing status: community property question; "paid more than half the cost"; date your spouse died (format error only); spouse copy: "paid more than half". Medicaid waiver payments (both): qualified amount in W-2 box 1. Sales of investments and property (both): the opening questions. Refund and amount owed: routing number, account type, account number. Adoption: year the adoption became final. Earned income credit: "does the other parent claim the child?". Social Security benefits (both): "entered every SSA-1099"; lived with spouse; Canada / Germany and lived-abroad boxes; back-payment row boxes. Tips (both): employer EIN; substantiated tips (blue note only). Recommended: add the one-line sentence under each, as on the date fields; then teach `RequiredFieldErrorsTest` the reverse check.
    (c) **OWNER DECISION - the Dividends opening question has no mark; the same question on Interest is marked.** Pick one (both stop the return only over $1,500).
    (d) **OWNER DECISION (small) - "required" announced on unmarked boxes:** N-21 (g).
    (e) **TO-DO - tidy-up:** unused `isValid()` on Digital assets; `formDirty` on Jobs and wages (both tabs) is written and never read; an unreachable "Some required fields..." line on Adoption; Marital and filing status still shows "Answer whether..." errors and a banner for the unmarked "Married for the year" and "Nonresident alien spouse"; Jobs and wages keeps "Please answer this question - required to determine whether wages route through line 1a or 1b" (tax language, pinned by `w2-required-employment.spec.ts`); Medicaid waiver payments (both tabs): keep or drop the "no amounts entered" error, which now shows only with the earned-income choice Yes.
N-26. **Screen 1, "Last year's return" (2026-12-12; not committed, not deployed; no migration, no new saved field).** Your three answers are in: (1) Next with nothing chosen is recorded as "No, I'll type my details" and the answer can be changed in every state; (2) the upload adds the spouse and dependents and "Check what we filled in" walks you, your spouse and each dependent; (3) last year's amounts are kept and the screen says which screens use them. Everything else on the review page was acted on (history.md 2026-12-12T20:00:00Z). **P4 is settled for step 1 by answer (1); step 2 ("Amounts carried over from last year") still waits.**
    (tests) Backend: 58 tests in 12 classes green (the two new classes, the four prior-year classes, the five guard tests, ScreenNamesDriftTest); compile and test-compile clean. UI: 1,791 unit tests green; `ng build` clean. e2e, one spec at a time: prior-year-1040 8/8, prior-year-1040-spouse 4/4, get-started 7/7, personal-form-actions 3/3, personal-per-person-forms 7/7, dob-required 2/2, refund-and-amount-owed 14/14, refund-and-amount-owed-screen 2/2, line16-tax 25/25, prior-year-carryovers-onboarding 2/2; start-page 5/5 and personal-next-order 2/2 after two stale expectations were corrected (they still expected the Personal order from before the renaming of 2026-12-11: "Your address" is now last, and "Election campaign fund" follows "Crypto and other digital assets"). Not run: the full regression (N-2).
    (a) **OWNER - the Spouse tab's answer "Yes, together" is not remembered.** When you have no upload of your own, the Spouse tab asks "Did you and your spouse file one return together for 2025?". "Yes, together" shows where to upload, and Next ticks the step - but the answer itself has nowhere to be kept, so the question is open again the next time. Example: you answer Yes, leave, come back: neither answer is selected. Keeping it needs one new column (`pf_prior_year_1040.filed_jointly`, yes/no, on the spouse's row). Recommended: leave it - once you upload your joint return the screen is not listed on the Spouse tab at all.
    (b) **OWNER - year two fills the screens as soon as "Last year's return" opens.** When last year's return was prepared here, the screen copies address, filing status, your spouse's details and dependents into this year's EMPTY boxes without a click, then says "We carried over your details from your 2025 return". Example: Morgan opens 2027 for the first time: Your address already holds 7 Elm Rd. Recommended: keep (fills blanks only; every carried box is tagged "from your 2026 return" until you save its screen). The other choice is a button "Carry over my details".
    (c) **OWNER - year two: the tags and the list of what was carried are kept only while the app stays open.** After a reload the screen still says the details were carried over and still offers the check, but no longer lists which boxes, and the boxes lose their tag. Keeping them needs a place on the server (the upload's summary column could hold it; no new column, but a new use of the table). Recommended: leave until year two is used for real.
    (d) **OWNER - carryover rows set aside.** With a whole return uploaded (more than the two pages of Form 1040), "Amounts carried over from last year" moves a row under "Not on the 2025 return you uploaded" only when its form is one that must be filed in the year the amount is carried: Schedule D (capital loss), Form 8582 (the three passive-loss rows), Form 6251 (the two AMT rows). Charitable and foreign tax carryovers are never set aside (they can come from an earlier year). Example: a return with a Schedule D and no Form 8582: 16 rows asked, 5 at the end, still openable. Recommended: keep. Say if you would rather only mark rows and never move any.
    (e) **OWNER - last year's filing status is filled in before you confirm it.** As before, the upload fills "Marital and filing status" when it is empty (never "Married filing separately"), so the return is worked out with it even if you never open that screen; the screen now asks "Last year you filed as ...; is that still right?" until you save it. Example: divorced in 2026, upload shows "Married filing jointly": the status is wrong until you change it. The other choice - leave the status empty and only show last year's as a suggestion - makes the return stop for a missing status instead. Recommended: keep the fill with the question (a stop is worse than a visible question), unless you prefer the stop.
    (f) **OWNER (wording) - "when you file online".** The note you asked for says the IRS asks for last year's adjusted gross income "to confirm who you are when you file online"; the Privacy page says TaxBeans does not send the return to the IRS. Both are true, but together they may read oddly. Recommended: keep until there is a filing step; then show the amount there.
    (g) **OWNER - what Microsoft keeps.** The privacy line says Microsoft Azure reads the file and that you can delete the file here. It says nothing about how long Microsoft's reading service keeps its own copy of a result, because the code does not show it and the Privacy page does not state it. Worth one sentence on the Privacy page once checked with the Azure settings.
    (h) **TO-DO - sticky bottom bar and a shared in-form button.** The review asked for a sticky Back / Continue bar and shared buttons. The bar is the shared one (not sticky anywhere in the app); there is no shared in-form button (every screen styles its own), so this screen's buttons copy the bar's look. Both are app-wide choices for the design round.
    (i) **NOTE - "About you" is already shared between years.** A name, number and date of birth saved under 2025 show under 2026 without any carry-over (the address and the filing status do not). Not changed; found while testing year two. Worth a look when two real years exist: is that intended for a person whose name changed?
N-27. **Screen 2, "Amounts carried over from last year" (2026-12-12; not committed, not deployed; no migration, no new saved field).** Your four decisions are in: (1) the step sits just before Your checklist and is listed only when it matters to the person, otherwise Your checklist carries one line that opens it; (2) one question, only the matching rows with the reason, the rest behind "Other things that can carry over", "None of these apply to me" completes it; (3) nothing is typed there - each row shows the amount saved on its owning screen and links to it with "Back to Amounts carried over from last year"; (4) for a return prepared here last year it lists "Check what we carried over". Everything else on the review page was acted on (history.md 2026-12-12T23:30:00Z). **This also settles P4 (N-15) for step 2:** the step ticks from your answer or from a saved amount.
    (tests) Backend: compile and test-compile clean; 40 tests in 7 classes green (PriorYearCarryoverRowsTest 10 new, PriorYearAttachedFormsTest 9, PriorYear1040ReviewTest, ScreenNamesDriftTest, RequiredFieldErrorsTest, YearFreeFieldNamesTest, FlagWordsGuardTest). UI: 1,810 unit tests green; `ng build` clean. e2e, one spec at a time, all green: prior-year-carryovers-onboarding 4/4 (rewritten: a wage earner never sees the step and the checklist line opens it; a mocked upload with a Schedule D shows it as step 4 with the reason and "None of these apply to me" ticks it; a row shows the saved amount and its link returns; the Spouse tab), get-started 7/7, personal-form-actions 3/3, start-page 5/5, personal-next-order 2/2, tax-scenarios 5/5, statement-form-picker 2/2, line16-tax 25/25, prior-year-1040 4 of 8 by name (only the tests whose expectations changed; 2 paid document readings: the two-page return and the return with a Schedule D), prior-year-1040-spouse 1 of 4. NOT run: the other 4 tests of prior-year-1040 and 3 of prior-year-1040-spouse (each is a paid reading and none touches this screen), the full regression.
    (a) **OWNER - "None of these apply to me" is remembered on this computer only.** The answer is kept in the browser, for this user, tax year and person tab (as the Spouse tab pin is), because no new saved field was allowed. Example: Ann answers on her laptop; on her phone the step is not ticked and she is asked again (nothing is lost - no amount lives on this screen). An amount saved on an owning screen ticks the step everywhere. To remember the answer everywhere it needs exactly one saved yes/no per person and tax year (for example a `carryoversAnswered` flag kept with the Get started answers, beside the ticked cards). Recommended: leave as it is.
    (b) **OWNER - which answers list which rows.** Each row is listed only when something points to it; the map is in `us-tax-ui/src/app/data/carryover-rows.ts` and in the report of this work. Two choices to confirm. First, a business card ("I run a small business", "I freelance", "I farm", "My business lost money") lists four rows: an unused net operating loss, a loss over the amount invested, a business loss for the 20% deduction, and (only with their own cards) home office and equipment write-off. Second, bank interest alone does NOT list the bond premium row (almost everyone has bank interest; the row stays under "Other things that can carry over"), and the business interest limit and business credits rows are listed only when the uploaded return holds Form 8990 or Form 3800. Example: Sam ticks only "I freelance": he sees three rows he must read and probably dismiss. Recommended: keep; tighten after testers use it.
    (c) **OWNER - the list grew from 21 to 29 rows; four kinds of "amount from an earlier year" were left out on purpose.** Added (each has a box on a screen): the equipment write-off carried over, a passive loss of a business or farm you do not run, costs of a rented home you also used, soil and water conservation costs, the housing deduction of a self-employed person abroad, earlier losses on business property (this one raises tax), the tax credit bond credit, and the alternative minimum tax copy of investment interest. Left out because they are not an unused loss, deduction or credit: excess contributions to an IRA or HSA still in the account (Form 5329 - a yearly extra tax), the electric vehicle credit not allowed by the passive rules (Form 8834), payments still coming on an installment sale, and crop insurance income put off to this year. Example: Lee over-contributed $1,000 to an IRA in 2025; this screen says nothing, the IRA screen asks. Recommended: keep them out; say if you want any of them listed.
    (d) **OWNER - "Check what we carried over" is on the Family Head tab only.** Last year's return prepared here is one return for the household, so its amounts are listed on the Family Head tab, and the Spouse tab says so in one line. The amounts are last year's figures as stored; the page says they are brought in when the return is worked out unless an amount is typed or the screen's question is answered No, and never shows "entered" for an empty box. Example: a joint 2025 return left $5,000 of investment loss: the Family Head tab shows it; the Spouse tab says "is listed on the Family Head tab". Splitting it by spouse needs the per-spouse figures, which last year's return stores for some amounts only. Recommended: keep.
    (e) **TO-DO - reading the amounts themselves from an uploaded return.** The upload tells the screen which forms are among the pages (now 25 headings), not the amounts on them. Offering "We worked out $5,000 from your 2025 Schedule D - is that right?" needs the document reading to return Schedule D lines 16 and 21 and Form 1040 line 15 (the reading service types only Form 1040 today), a place to keep them with the upload, and paid readings to test. Not done.
    (f) **TO-DO - the owning screen does not point at the carryover box on arrival.** A link opens the right screen with the "Back to" bar, but the box can sit behind that screen's own first question. Example: "Enter it on Sales of investments and property" opens the screen at "Did you sell investments ...?"; the carryover question shows only after Yes. Opening the screen at the box needs a small change on each owning screen (scroll to and open a named section). Not done.
    (g) **NOTE - IRS texts not on file.** Publications 526 (charity), 527 (rental homes), 550 (investments), 925 (passive losses) and 536 are not in `docs/books`. Two rows could not be checked line by line (costs of a rented home you also used - Pub. 527; bond premium - Pub. 550) and their help says only what the owning screen asks. The help on "who takes an amount after a joint return" quotes the two rules that are on file (Schedule D instructions for investment losses, Form 172 instructions for a net operating loss) and points to the form's instructions for the rest. Adds to N-20.
    (h) **DONE 2026-12-12 (follow-up) for six rows; NOTE for the rest - the amount shown is what the return uses.** Where the owning screen has its own question for the amount and the return obeys it, an amount under a switched-off question shows as "$X saved but not used" with the reason, never as "$X entered", and does not tick the step: investment losses ("Was a capital loss carried over?" must be Yes; the screen's first question answered No), Schedule K-1 losses, business credits, the business loss and the REIT loss for the 20% deduction (each its own question), the D.C. homebuyer credit (Family Head's copy), tax credit bonds (an explicit No, Family Head's copy). Example: $1,200 typed, then "Was a capital loss carried over?" left unanswered: the row says "$1,200 saved but not used". The spouse's copies that keep an amount under a different name (Home energy credits, tax credit bonds, D.C. homebuyer, the 20% deduction) are read too - before the follow-up the Spouse tab showed "Not entered" for them. NOT gated (no cheap question to read, the plain sum of the saved boxes is shown): net operating loss, rental, farm-rental and business passive losses, at-risk, equipment write-off, charity, business interest, home office, rented home also used, conservation, investment interest, bond premium, housing deduction, earlier section 1231 losses, foreign tax, minimum tax credit, adoption, mortgage credit, home energy, the three AMT rows; and the spouse's copies of D.C. homebuyer and tax credit bonds.
    (i) **DONE 2026-12-12 (follow-up).** ~~Four cards on "What happened" still name this screen as one of their forms.~~ Removed from the four cards (a capital loss carried over, passive losses carried over, cash gifts, a business loss); `scenarioFormLinks` never returns it whatever a card lists, so Your checklist cannot show it under "Forms to fill in" and neither "Everything is done" nor the Compute return check waits on it. The four cards still list the step through the relevance rule (unit-tested).
    (j) **NOTE - found and fixed while here:** the Form 8990 row told a spouse "Entered once for the household, on the Family Head tab", but the spouse has had their own Form 8990 screen since 2026-11-08; the row links (plain navigation) never showed the "Back to" bar the code comments promised; the step had no case in the steps' done rule (review SH-11).
    (j) **NOTE - the document preview was not judged.** Headless Chromium does not draw a PDF inside the page, so the left pane is blank in the PDF screenshots; the image preview was seen.
N-28. **Screen 3, "Your tax statements" (2026-12-12; not committed, not deployed; no migration, no new saved field).** Your four decisions are in: (1) no multi-file upload and no automatic recognition - the screen only chooses statements, each is typed or uploaded on its own screen, reached by an "Enter or upload" link with a way back; (2) its own step 3: Statements you will need (with reasons) / Common statements / a closed, searchable Other statements / one line for a missing W-2 or 1099-R; (3) Form 1098-Q is not offered, one help line, saved entries kept; (4) the word is "Tax Statements" everywhere a user reads it. Details: history.md 2026-12-13T00:30.
    (a) **OWNER - the 51 plain names.** Every statement now reads plain words first, the form number second, from one table (`us-tax-ui/src/app/data/statement-forms.ts`). Example: "Wages from an employer (Form W-2)", "Unemployment pay, a state tax refund or another government payment (Form 1099-G)", "Money taken from a pension, annuity, IRA or 401(k) (Form 1099-R)". They show in the picker, the sidebar (plain name, the number on the second line), Your checklist, the entry list of each statement screen ("Wages from an employer (Form W-2) #1") and the delete questions. Please read the table once and change any name you do not like - one edit changes it everywhere. Recommendation: keep; shorten the entry list to the form number if "... #1" reads too long there.
    (b) **OWNER - which twelve are "common".** W-2, 1099-NEC, 1099-G, 1099-INT, 1099-DIV, 1099-B, 1099-R, SSA-1099, 1098, 1098-T, 1098-E, 1095-A (the review's list). Everything else is in the closed group. Example: someone with a Form 1099-K (PayPal, Etsy) opens "Show the other statements" or types 1099-K. Recommendation: keep; add 1099-K if you expect many sellers.
    (c) **OWNER - the sidebar is now sorted by the plain name.** The Tax Statements section sorts by the first line, so "Interest from a bank ..." comes before "Wages from an employer"; before, the form numbers sorted it (1099-INT before W-2). Recommendation: keep (it matches every other section).
    (d) **OWNER - unticking a statement deletes the whole household's entries of that kind.** The list is one per household, so unticking Form W-2 on your spouse's tab also deletes your own W-2s. The question now says so ("its 2 saved entries (1 of them entered for another person in your household)"). Making a tick belong to one person needs storage that does not exist: a per-person selection (today `pf_statement_selection` holds one list per user and tax year) - a migration. Recommendation: keep the shared list with the plain warning.
    (e) **OWNER - "Statements you will need" on the Spouse and dependent tabs.** The answers on What happened are the household's, so the Spouse tab shows the same reasons as yours, and a dependent's tab shows only what is already entered for that dependent. Recommendation: keep until the cards say whose situation they are.
    (f) **TO-DO - territory wage forms and the address.** They are listed when the territory card is ticked, when ticked or entered, and always found by the search. The review also wanted "address is in a territory"; the screen does not read the address. Small change (read `address-taxpayer` state) - not done to keep the screen free of another request. Say if you want it.
    (g) **TO-DO - suggestions from last year's return cover wages, interest, dividends and Social Security only.** Those are the lines the upload keeps (`PriorYear1040Parser` amounts). Pensions and IRA withdrawals (lines 4 and 5), capital gains (line 7) and Schedule 1 lines are not kept, so no "expect a Form 1099-R" suggestion. Needs: the parser to keep lines 4a/4b/5a/5b/7 in the same JSON (no migration), then four more rows in `utils/statements-picker.ts`.
    (h) **NOT DONE - "ask once" items that live on other screens.** The review's "forms read the statements list instead of asking 'have you entered it under Tax Statements?'" (the upload questions on Interest, Dividends, IRA, Pensions, Social Security, Other income, Sales of investments) and "Digital assets answered Yes when a Form 1099-DA is on file" change those screens' saved questions; they belong to those screens' turns.
    (i) **NOT DONE - a picture of each statement ("what does it look like?").** Needs image assets that do not exist. The official name is the hover text and the help says where the number is printed.
    (j) **NOT DONE - "other papers to have ready" worked out from the answers.** One help line names them (property tax bill, charity receipts, childcare provider details) and points to Your checklist, which already lists the screens. A list per answer needs a new map from each card to its papers.
    (k) **NOTE - the backend catalog's labels were left as they are.** `StatementFormCatalog` (form number + IRS title, its own grouping) is used for validation and logs, not shown to a user. If a backend message ever needs a statement's plain name, copy the table as `ScreenNames` copies the sidebar names, with a drift test.
    (l) **NOTE - `statement-1098-vli.spec.ts` pinned the loan date as typed ("03/01/2026") although dates are saved YYYY-MM-DD; the pin was corrected.** Its second test and the specs of other statements that pin a saved date were not checked.
    (m) **NOTE - a template type error does not fail the unit tests.** `$event.target.open` compiled in Karma and failed in the dev server, which kept serving the old bundle. `ng build` is the check (checklist item 28).
    (tests) UI unit 1,836 green; `ng build` clean; backend compile + 37 tests in 9 classes green; e2e run one at a time, all green (list in history.md). Changed by the wording rename but NOT run: the other tests of line2ab-interest-income, line3ab-dividend-income, line4abc-ira-income, line6abcd-social-security-benefits, line7ab-capital-gain-loss and line8-other-incomes (only the 10 tests that pin a renamed message were run), statement-1098-vli test 2. Unchanged specs that reach the section through the helper and were not run: w2-document-extraction (paid document reading), statement-entry-2026, statement-upload-2026, statement-every-box-saves, statement-2026-split-address, statement-w-2-pr, tips-railroad-w2-autofill, medicaid-waiver-screen, owner-answers-batch1207, unsaved-changes-entry-points, k1-1065 / k1-1120s roundtrips, k1-re-professional-niit-safe-harbor and the page objects under `pages/statement-forms`. Full regression and full Java suite not run.

N-30. **Personal screens - "Your address", "Crypto and other digital assets", "Election campaign fund ($3 choice)", "Someone who can talk to the IRS for you" - and their integration (2026-12-12; not committed, not deployed; no migration, no new field).** Your decisions are in (history.md 2026-12-13T05:30). What waits for you:
    (a) **"Holds old answers" on a joint return - is my reading right?** The spouse's pointer screen stays listed only for: a Yes, name, phone or number left in the spouse's copy of the person the IRS may call; and a digital asset Yes in the spouse's own form while the couple's question is unanswered or No. A leftover No is not listed (it changes nothing), and the $3 screen is never listed (on a joint return the spouse's form is where the choice asked on the Family Head's screen is saved). Example: Pat answered Yes on a separate return last month; now the return is joint and the couple has not answered - Pat's tab still lists "Crypto and other digital assets" with "This screen still holds the answer Yes from before" and Clear all. Recommendation: keep.
    (b) **A Form 1099-DA and the sidebar's per-tab statement list.** The statement summaries now know whose a Form 1099-DA is (fixed: the digital assets screen took the spouse's for the Family Head's). The same blind spot is in the list that decides on which tab a statement is shown (`getRecipientTinsByForm`): a Form 1099-DA has no owner there. I left it, because changing it moves where existing Forms 1099-DA are listed. Recommendation: fix it the same way and run the statement-tab specs.
    (c) **Other spouse-tab names with "your".** Only the three Personal names changed. "Tips not counted in your W-2 pay", "Your refund or amount you owe" and a few help texts ("the About you screen" in shared help of additional deductions, education credits, standard deductions) still say "you / your" on the spouse's tab. Recommendation: give them a spouse name the same way (`after_spouse`), one screen at a time as each is reviewed.
    (d) **"Your spouse Casey - About your spouse"** in the guided check repeats "your spouse". Recommendation: show "Your spouse Casey - About" + nothing more, or drop the person prefix for the spouse's rows; small.
    (e) **A State that does not fit the ZIP is saved without a word in the Save message** (the hint under State stays). Example: State MA with ZIP 00901 saves as "Saved". Recommendation: add "Check the State and the ZIP code" to the Save message - it belongs with the new blocking checks you parked.
    (f) **Reading column.** The two address screens now stop at 58rem; the other Personal screens ("About you", Marital and filing status) still stretch across a 1920 px window. Recommendation: one shared rule for every input screen (standard S2), as its own small task.
    (g) **On the digital assets screens the "* required" legend stands above the one-sentence purpose**, and the title block of the three short screens sits lower than on the address screens (shared `.form-header`). Cosmetic; left as built. Recommendation: settle with the shared page frame (S1).
    (h) **Not started, as you said:** ~~the blocking checks for blanks (filing status, the digital assets question, the mailing address, a designee Yes with empty boxes) and their required marks~~ (BUILT 2026-12-13, N-32 (12)); the shared two-button Yes / No control; full State names in the list; "US address" -> "U.S. address".
    (i) **Tests not run:** FlagWordsGuardTest, the full Java suite, the full e2e regression, prior-year-1040.spec.ts (paid document reading; one pin of the guided-check label was changed without a run), `ng build` (the code was checked with `ngc --noEmit`).

N-29. **Screen 4, "What happened in 2026" (2026-12-12; not committed, not deployed; no migration, no new column, no new saved input field).** Your five decisions are in: the page's findings are acted on with the present situations kept; 106 -> 102 situations with the rest layered common / less common; the production switch for the sidebar; one set of ticks on a joint return and one per spouse on separate returns; unticking removes an empty statement. What waits for you:
    (a) **OWNER - a dependent's own set of ticks is NOT built.** You agreed "a dependent with an own return has an own set limited to situations a dependent can have". Today the screen is not on a dependent's tab at all (an e2e test pins that), a dependent's tab has no Get started, and all of its about ten screens are always listed. Building it means: the screen on the dependent's tab (under Tax Statements, beside the statements picker, or a small Get started of its own), a list limited to what a dependent can have (a job, tips, interest, dividends, sales of investments, an IRA, a car loan, estimated payments - about 12 of the 102), and the dependent's screens listed by the same rule. Storage needs no new column: the same text column would hold `"dependents": {"<dependent id>": [...]}` beside "head" and "spouse". Example: Riley, 17, has a summer job and a savings account - Riley's tab would show two ticks and only Jobs and wages and the interest screen. Recommendation: build it when the dependent's tab gets its own Get started; until then nothing is hidden from a dependent's tab, so nothing is lost.
    (b) **OWNER - how separate ticks are stored: please confirm.** No column or table was added. The existing text column `pf_tax_scenarios.scenario_ids` held a JSON array; with separate returns it now holds `{"head": [...], "spouse": [...]}`. A reader that expects only an array (there is none outside `TaxScenariosResource`) would have to know both shapes. The cleaner alternative is a migration: `ALTER TABLE pf_tax_scenarios ADD COLUMN spouse_scenario_ids TEXT NULL` (V-next, one changeset; null = one shared set) and the resource reads / writes the two columns. Recommendation: keep the one column (no data to move, not in production yet); say so if you prefer the second column.
    (c) **OWNER - which twelve are "common", and which are "less common".** First list: employee, interest, dividends, sold shares, unemployment, Social Security, mortgage interest / property tax, childcare, tuition, student loan interest, Marketplace insurance, self-employed. 43 of the other 90 sit behind "Show less common" in their topic (`LESS_COMMON_SCENARIO_IDS` in `data/tax-scenarios.ts`) - for example K-1 income, inherited IRA, farm, foreclosure, AMT. Moving one is a one-word change.
    (d) **OWNER - the four merges, and the ones not made.** Merged (each was a sub-case of one screen and added no statement): "I had more than one job" into "I worked as an employee (one job or several)"; "I own a small business" into "I worked for myself: freelance, gig or contract work, or my own business"; "I cashed in U.S. savings bonds" into the interest row (its short line names them); "I gave to charity directly from my IRA" into "I took money out of a traditional IRA" (short line). NOT merged although they share a screen, because the merged row would show a statement to people who never get it: cancelled debt + foreclosure (Form 1099-A), clothing + vehicle donations (Form 1098-C), self-employed health insurance + retirement plan (Form 5498). NOT removed although the review asked: "may qualify for the 20% deduction" (its Form 1099-DIV part belongs to no other row), "rental or passive losses from past years" and "capital losses carried over" (they are what makes the carryovers step relevant). Example of the cost of one more merge: a person whose credit card debt was cancelled would be told to expect Form 1099-A, which only a foreclosure produces.
    (e) **OWNER - the production list: which screens are "always".** Always listed: Get started, the six Personal screens, Refund and amount owed. With nothing ticked and only the Form W-2 from the start, a new user in production sees one income screen (Jobs and wages) and no Deductions section until something is ticked, entered or saved. Standard or itemized deductions is listed only when a tick, a statement (Form 1098, W-2G, 1098-C), separate returns or saved answers point to it - the standard deduction needs no screen. One screen is switched on by nothing: District of Columbia homebuyer credit (Form 8859) - in production it is reached from its row on Amounts carried over from last year, through "Show all screens", or once it holds answers. The business credit screens (General business credit, research, disabled access, empowerment zone, small employer plans and health insurance, fuel tax, clean hydrogen, carbon oxide, advanced manufacturing, Business interest limit) are listed for anyone who ticks "I worked for myself" or the farm row, without becoming things to do on Your checklist (`SITUATION_SCREENS`). Say if any screen should be listed for more people, or fewer.
    (f) **OWNER - "Show all screens" lasts for the browser session.** Closing the tab goes back to the relevant screens. Say if it should be remembered per user instead.
    (g) **TO-DO - a screen opened from a tick still asks its own first question.** The review wanted "a form reached from a ticked situation opens already answered Yes". About 70 screens have their own gate with their own field; pre-answering them means either writing those fields from this screen (a tick would then save data on other screens) or each screen reading the ticks. Not done; each screen-by-screen pass can make its gate read `TaxScenarioService.idsFor(person)`.
    (h) **TO-DO - a household step before this screen.** "I'm married", "I have children under 17" and "I support a parent ..." are still rows (the present set is kept); with a spouse or a dependent added the row says "Already known: ..." and the top of the screen says so too. A step that asks who is in the household and creates the people before this screen is not built ("Add spouse" / "Add dependent" at the top do it today).
    (i) **TO-DO - rows not hidden by age or status.** The review suggested hiding retirement rows from people under about 59 and spouse rows from single people. Not done: a wrongly hidden row is the worse mistake (a 45-year-old can inherit an IRA; "My spouse died" applies to someone filing as single next year). They sit in closed topics, the rare ones behind "Show less common".
    (j) **TO-DO - "the tick added it" is remembered in the browser.** Which statements a tick put on the list is kept per user and tax year in this browser (as the carryovers answer is). In another browser an untick removes nothing and the row says the statement stays. Remembering it on the server would need a new saved value - not added.
    (k) **TO-DO - Your checklist still lists the pages of the finished return as "View" rows** (Form 8949, Schedule D). "You ticked" on this screen no longer does; the checklist is its own screen in this pass order.
    (l) **Found on the way.** `FlagWordsGuardTest` takes about 270 s, so it could not be run inside one 170 s command (no backend message changed in this pass). Another piece of work is open in the UI repo at the same time (`data/address-help.ts`, `forms/form-address-taxpayer.component.ts`, `utils/zip-state.ts`, `UI-PRINCIPLES.md`) - not touched here. The theme's global `.selected { box-shadow: ring }` rule (styles.scss) drew a green ring round every ticked card of the old screen; this screen switches it off for its rows, the rule itself is still there.
N-25. **Warnings: what is left, and what the drafters found (details for N-4 and N-7).**
    (state) 666 messages speak in line / box numbers. 218 were drafted (four batches); 207 were applied (be bd6b6102), 10 kept, 1 unsure (W-3). 448 are not drafted at all. The approved list is `ux-research/review-2026-12/warnings/warnings.json`. The typical length went UP (348 to 393 characters), so N-4's "short first line + Why?" is still fully open. Two fragments not reworded: `GamblingWinningsScheduleCOrE.describe()` and `Form2441WorksheetA.java:86-87` ("line 3", "line 6" in the list of what is missing).
    (W-1) **POSSIBLE DEFECT** `FORM_4797_POSSIBLE_SECTION_1250_REAL_PROPERTY`, `TaxReturnComputeService.java:3865`: says "(or enter 0 on Form 4797, line 28a)". Additional depreciation is line 26a on the printed form; 28a is the oil and gas line. It also tells you to type on a form line you cannot edit. Recommended: drop the bracket.
    (W-2) **POSSIBLE DEFECT (right today)** `ADOPTION_BENEFITS_SHARED_ADOPTION_CAP_SPLIT`, `Line1WageComputations.java:2036`, and `LowMediumG2.java:315`: "$17,670" is typed into the sentence instead of read from `ReferenceData.ADOPTION_MAX_EXCLUSION_PER_CHILD`. Wrong the first year the figure changes.
    (W-3) **POSSIBLE DEFECT** `TERRITORY_EXCLUSION_DEDUCTION_ALLOCATION_APPLIED`, `TaxReturnComputeService.java:14555-14561`: tells someone who itemizes to write "Standard deduction modified due to income excluded under section 931 ... or 933" "in the space above line 9", with no form named. Example: your deduction of $16,100 became $9,000 - which form, which line 9, and who writes it? Check Pub. 570 chapter 4; say whether the app prints the note itself.
    (W-4) **POSSIBLE DEFECT** `FORM_982_SPOUSE_INPUTS_DIFFER`, `TaxReturnComputeService.java:48013`: a missing space ("screen.A joint"), and the message types the form title itself, so the title may print twice.
    (W-5) **POSSIBLE DEFECT** `ADOPTION_BENEFITS_OFF_W2_NOT_SPECIAL_NEEDS_CHILD_n`, `Line1WageComputations.java` about 1907: the code lets a foreign child with a final adoption and a deferred earlier amount pass; the message does not say so. Ties to N-16 (a).
    (W-6) **POSSIBLE DEFECT** `PENSION_BASIS_RECOVERY_PER_ANNUITY_LIMITATION_*`, `TaxReturnComputeService.java:21992`: the code skips the stop when each annuity is on its own row, but the message never offers that way out.
    (W-7) **POSSIBLE DEFECT** `FORM_1116_COUNTRY_TAX_BREAKDOWN_DISAGREES_WITH_TOTAL`, `TaxReturnComputeService.java:50195-50204`: the total adds five amounts (including previously taxed earnings); the message says "columns (q) through (t)".
    (W-8) **POSSIBLE DEFECT** `FORM_8829_LINE9_STANDARD_DEDUCTION`, `TaxReturnComputeService.java:27248`: says "Form 8829, line 29". On earlier editions line 29 is depreciation and excess casualty losses are line 28. Check the 2026 form.
    (W-9) **POSSIBLE DEFECT** `SCHEDULE_A_QUALIFIED_DISASTER_LOSS`, `ScheduleAComputations.java:868`: "Schedule A, line 17b" was not checked against the 2026 form.
    (W-10) **POSSIBLE DEFECT** `W2_BOX14B_TIPS_NOT_QUALIFIED`, `Schedule1AStatementCodes.java:31`: the meaning of code 000 ("not on the list") was guessed, not read from the Form W-2 instructions.
    (W-11) **OWNER DECISION** the two Schedule 1-A notes "You do not need to change anything" - N-17 (f).
    (W-12) **OWNER DECISION (wording)** `HSA_EXCESS_EMPLOYER_CONTRIBUTIONS_INCOME`, `HsaMsaRules.java:117`: "ask the employer for a corrected W-2 or remove it there". Remove what, where?
    (W-13) **OWNER DECISION (wording)** `FORM_1099LS_INCOME_NOT_ENTERED`, `TaxReturnComputeService.java:11482` (stops the return): names no screen. The drafter guessed Other income and Sales of investments and property; confirm and add.
    (W-14) **OWNER DECISION (wording)** `QUALIFIED_DIVIDENDS_LIMITED_TO_ORDINARY_DIVIDENDS`, `TaxReturnComputeService.java:18428`: no next step. Suggested: "check boxes 1a and 1b on each Form 1099-DIV".
    (W-15) **OWNER DECISION (smaller wording points)** `SCHEDULE1_LINE12_*`: "business expenses" or "job expenses"? `PENSION_SIMPLIFIED_METHOD_INPUTS_MISSING_*`: confirm dropping the section 72(d) sentence. `PENSION_DISABILITY_ROUTING_CONFIRMATION_REQUIRED_SPOUSE`: the two checkbox labels differ between your message and your spouse's - check each against its screen. `SECTION199A_DIVIDENDS_EXCEED_ORDINARY_DIVIDENDS_*`: says "under Statements" - use the sidebar name of today. `OID_BOX2_*`: the quoted box label was not checked against the screen. "(unnamed)" is shown when a payer or firm has no name. `SCHEDULE_A_MORTGAGE_AVERAGE_BALANCE_NEEDED` keeps "home acquisition debt limit". `ADOPTION_CREDIT_SPECIAL_NEEDS_DEEMED_PRIOR_YEAR`: confirm the plain wording of "deemed maximum".
N-12. **Spouse tab on a joint return: pointer screens with no Prev / Next** (Premium tax credit, Fuel tax credit: the spouse
    copy only points to the Family Head's screen). Options: add a Prev / Next-only bar, drop them from the spouse sidebar on
    a joint return, or leave.

### 1F. 2026 documentation rebuild

Items found while rebuilding `lines_2026/`, `knowledge_2026/`, `flowcharts_2026/`, `mappings_2026/` line by line (owner request
2026-12-06; progress in `lines_2026/_progress.md`). Ids `D26-<line>-<n>` also appear in `knowledge_2026/<line>.md` section 8.

63. **DONE 4c4c2485 / a1a64b3 - D26-1a-1 - a Form W-2 box 1 NQDC distribution with a blank box 11 cannot reach Schedule 1 line 8t** (owner decision: new W-2
    field). 2026 i1040gi p.96, line 8t: "If you received such an amount but box 11 is blank, contact your employer or the payer for
    the amount received"; iw2w3 (2026) p.33 Examples 5, 7, 8 - box 11 is left blank when distributions and reportable deferrals fall
    in one year. The app takes box 11 off line 1a and onto 8t; with box 11 blank there is no input that does it (the Other incomes 8t
    field is for payments "not on a Form W-2" and adds to 8t without taking the amount off line 1a, so it double counts). Effect:
    line 1a / 1z too high and 8t too low by the same amount (total income right); EIC and Form 2441 earned income too high.
    Proposed: a W-2 screen amount "NQDC / nongovernmental 457 distribution included in box 1 (box 11 blank)", treated like box 11.
64. **DONE 7cb3acf6 / b3fee1a - D26-1a-2 - territory income tax withheld is not credited** (not supported; advisory). Pub. 570 (2025): Guam tax counts in
    total payments with Form 5074 (p.25), USVI tax through Form 8689 lines 40 / 45 on Form 1040 line 33 (p.27), American Samoa tax
    as a foreign tax credit (p.17). The app keeps W-2GU / W-2VI / W-2AS box 2 off line 25a (right), deducts it on Schedule A when
    chosen, and otherwise raises TERRITORY_W2_TAX_WITHHELD_NOT_CREDITED; Forms 5074 / 8689 are not produced and the tax is not put
    on Form 1116. Refund understated unless the user acts.
65. **DONE db5906c6 / a27eaab - D26-1b-1 - a household row paid on a Form 1099 is sent to Form 8919 by its total pay, without the $3,000 test's cash-only and
    family rules** (owner decision: new Employment-screen fields). 2026 i1040sh p.4 (line A: cash wages only; not wages from the
    employer who is the worker's spouse, the parent of a worker under 21, the worker's child (with exceptions), or for a worker
    under 18 who is a student) and p.5 ($3,000 test); f8919 (2026) p.1 - Form 8919 only when the firm "didn't withhold your share of
    social security and Medicare taxes". The app compares the row's single "Wages" amount (cash plus noncash) with $3,000
    (`contractorHouseholdRowGoesTo8919`), and does not know the worker's relationship to, or age with, the employer. Effect: a row
    of $3,000+ that owes no social security / Medicare (for example $2,500 cash + $800 meals, or a 17-year-old student) is taken off
    line 1b and the blocker asks for a Form 8919 row that would charge 7.65% not owed; line 1z is unchanged. Rare (it needs a 1099
    from a household employer). Proposed: per row "cash part of these wages" and "this employer is my parent / spouse / child, or I
    was under 18 and a student" - the same tests the Household employees (Schedule H) screen already asks the employer.
66. **DONE 9e3e1fc8 / b2895c1 - D26-1c-3 - tips from railroad (RRTA-covered) work are taxed on Form 4137** (owner decision: a per-row answer). f4137 (2026)
    p.2: "Don't use Form 4137 to report tips received for work covered by the RRTA. To get railroad retirement credit, you must report
    these tips to your employer"; i1040gi (2026 draft) p.116, Schedule 2 line 16a: "If you owe RRTA tax, contact your employer." The
    Tips screen row marked as a railroad employer (RRTA compensation, W-2 box 14a) still puts its unreported tips on Form 4137 lines
    1-13 at 6.2% + 1.45% (Schedule 2 line 16a). Line 1c is right. The RRTA amount on the row also feeds Form 4137 line 8, so the row
    alone does not say the tips themselves were railroad work. Proposed: per row "These tips are from railroad (RRTA) work" - Yes keeps
    the tips on line 1c, leaves them off Form 4137 and gives an advisory to report them to the employer. Rare.
67. **DONE d4a0d74d / 5948cfe - D26-1c-4 - Form 4137 preview: no continuation statement for more than five employers** (owner decision: preview structure).
    f4137 (2026) p.2, line 1: "If you had more than five employers in 2026, attach a statement that contains all of the information
    ... or complete and attach line 1 of additional Form(s) 4137." Lines 2-13 include every row (right); the preview
    (form-tax-return-4137.base.ts) prints rows A-E only and offers no statement. Proposed: a continuation page listing rows F onward
    (name, EIN, columns (c), (d)) on the Form 4137 preview and its PDF.
68. **DONE 344fb0e0 / a34ca10 - D26-1d-4 - the Medicaid waiver head-count limit is tested per person, not per foster home** (owner decision: a joint-return
    question). Notice 2014-7 p.2: "In the case of any foster home, difficulty of care payments are not excludable to the extent that
    the payments are for more than 10 qualified foster individuals who have not attained age 19 or 5 qualified foster individuals
    who have attained age 19"; p.7: qualified Medicaid waiver payments "are subject to these limits"; Pub. 525 (2025) p.33. The app
    asks the counts on each spouse's Medicaid waiver screen and tests each alone (`Line1WageComputations.computeMedicaidForPerson`),
    so two spouses caring for different people in one home (3 + 3 adults = 6) exclude everything where 1/6 is taxable. Adding the
    two counts would be wrong when both care for the same people. Rare (more than 5 adults or 10 children in one home). Proposed: on
    a joint return where both spouses report qualified payments, ask once "How many people under 19 / 19 or older were cared for in
    your home in total?" and apply the limit to the combined qualified amounts.

69. **DONE 2259ec42 / 390571d - D26-2441-4 - one combat-pay election serves both the Form 2441 credit and the dependent care benefits exclusion** (owner
    decision: a separate field). i2441 (2026 draft) p.4: "You can elect to include your nontaxable combat pay in earned income when
    figuring your credit, even if you elect not to include it in earned income for the earned income credit (EIC) or the exclusion
    or deduction for child and dependent care benefits"; p.6 the same for the exclusion (lines 18 / 19). The app takes combat pay
    only through the Child and dependent care screen's "earned income not in Form W-2 box 1" field, which feeds lines 4 / 5 and
    18 / 19 together. Electing for both is usually best, but with the 2026 50% credit rate a low-income filer with benefits can do
    better electing for the credit only. Rare (military filer with dependent care benefits and low other earned income). Proposed:
    a second amount "combat pay to include for the credit only" (or per-election Yes / No answers using W-2 box 12 code Q).
70. **DONE 52c91da9 / no UI change - D26-1f-2 - Form 8839 Exclusion of Prior Year Benefits Worksheet line 9 has no place on the return** (owner decision). i8839
    (2026 draft) p.6: worksheet line 9 "Prior year excluded benefits. Subtract line 8 of this worksheet from line 7. If zero or less,
    stop; you can't exclude any of your prior year benefits" - no line named; p.3: "If your employer makes adoption assistance payments
    in a year before the adoption of a foreign child is final, you must include the payments in your income in the year of the
    payment. Then, on your return for the year the adoption becomes final, you can make an adjustment to take the exclusion." The app
    keeps line 31 / line 1f at the worksheet line 6 amount (never negative, D-1f-10) and shows the line 9 amount only in the advisory
    ADOPTION_PRIOR_YEAR_EXCLUDED_BENEFITS_NO_2025_LINE (`HeldTriage3Fixes.priorYearBenefitsWorksheetLine31`; its text no longer
    suggests amended returns). Effect: a foreign adoption final in 2026 with employer benefits taxed in earlier years gets no
    exclusion for them on this return. Rare. Proposed: enter worksheet line 9 as a negative amount on line 1f (the form's line 31 "Yes"
    rule), or keep the advisory.
71. **CLOSED - no change, owner kept PYAB (Q71) - D26-1f-3 - the Form 1040 preview prints "PYAB" next to a negative line 1f** (owner decision: preview structure). Neither the 2026
    Form 1040 instructions (i1040gi p.27, line 1f) nor the 2026 Form 8839 instructions ask for a write-in; f8839 (2026) line 31 says
    only "Enter the result as a negative number. Also, enter the result on line 1f". The preview (`form-tax-return-1040.component.ts`
    PYAB overlay, 1f Gap #7) draws "PYAB" on the dotted line. Cosmetic. Proposed: remove the write-in.
72. **DONE 94a63c93 / no UI change - D26-2106-3 - the printed Form 2106 copy does not add up for a capped reservist** (deferred, low, preview only). i2106 (2026
    draft) p.3: "The amount of expenses you can deduct on Schedule 1 (Form 1040), line 12, is limited to the regular federal per diem
    rate ... and the standard mileage rate (for car expenses)" - the limit is on the Schedule 1 line 12 amount. The app applies the
    per diem cap (lines 3 / 5) and the vehicle cap (line 1, D26-2106-2) inside `form2106Line10`, while the copy prints lines 1-9 as
    entered (`AdjustmentFormFields.note2106`), so the printed line 10 is less than line 9 A + B. Schedule 1 line 12 is right. Proposed:
    print line 10 uncapped (the form's arithmetic) and apply both caps only to the Schedule 1 line 12 part (`Wave2FieldsW6.line12Part`).
73. **DONE 86b93b38 / no UI change - D26-1z-4 - Form 2441 earned income is still rebuilt per person from the W-2 list** (deferred, low). i2441 (2026 draft) p.4,
    lines 4 and 5: "The amount shown on Form 1040 ... line 1z, minus any amount" excluded on Form 2555 or also on Schedule SE. The
    per-person rebuild (`Line1WageComputations.java:2313-2366`) reads W-2 box 1 by SSN + Form 4852 - inmate wages + the per-person
    lines 1b-1h: the Form 2106 line 8 excess (in line 1a) and the wages of a chapter 11 bankruptcy estate (off line 1a) are kept only
    as return totals (`Form2106Excess.EXCESS`, `Wave2FieldsW0.CHAPTER11`), so they are not applied per person, and a W-2 with a blank
    box a counts only when no W-2 has an SSN. Proposed: keep both amounts per person and apply them in the rebuild. Rare (Form 2441
    with a chapter 11 case or a reservist / performing-artist reimbursement excess).
74. **DONE d7639f40 / no UI change - D26-1z-5 - community property: the copy of the other spouse's statutory-employee W-2 is treated as ordinary wages**
    (deferred; needs Pub. 555). i1040gi (2026 draft) p.28: a statutory employee's W-2 box 1 goes on Schedule C, not line 1a;
    p.26: community income is split on separate returns (Form 8958, Pub. 555). `CommunityProperty.withCommunityPropertySplit`
    copies only payer and amount keys onto the share of the other spouse's W-2 - not `statutoryEmployee` - so half of the other
    spouse's statutory pay lands on this return's line 1a, while the filer's own statutory W-2 (halved) goes to Schedule C. Proposed
    once Pub. 555 is in the sources: carry the statutory box onto the share so it follows the filer's own statutory pay (Schedule C).
75. **DONE db80f85d / no UI change - D26-8815-4 - Form 8815 line 9 step 6 ("dummy" Form 4952 for royalty interest) is not figured** (deferred, rare). 2026
    Instructions for Form 8815 (draft) p.2, line 9 step 6: with interest expense deductible on Schedule E for royalties, figure the
    deductible interest on a "dummy" Form 4952 that includes all series EE / I bond interest in net investment income, and use that
    net royalty income only for line 9. The app's line 9 starts from the return's AGI, so it uses the actual royalty income. Proposed:
    when Form 8815 is claimed and Form 4952 line 8 has a royalty part, refigure that part with the bond interest added to line 4a.
76. **DONE 54dbf736 / 5945fc1 - D26-sch-b-1 - joint return: Schedule B Part III asks the Family Head only about "you"** (owner decision; no field change).
    Schedule B (2026) Part III asks "did you have a financial interest in or signature authority over a financial account ... located
    in a foreign country?" and "did you receive a distribution from, or were you the grantor of, or transferor to, a foreign trust?"
    on the joint return; the 2026 Schedule B instructions do not say in words how a spouse's own account or trust is answered. The
    Family Head's Interest income screen asks about "you" (`form-interest-income-taxpayer.component.ts:1006`, `:1046`); the spouse's
    screen asks the questions only on a separate return; Form 8938 foreign accounts (either spouse) already answer line 7a Yes.
    Proposed: on a joint return word the two questions and their help "you or your spouse".
77. **DONE cb9e8643 / no UI change - D26-3a-3 - the Foreign Earned Income Tax Worksheet takes the "capital gain excess" off the qualified dividends first, and off the
    gain only through line 7a** (deferred, line 16 / Form 2555). i1040gi (2026 draft) p.40, footnote to the worksheet: "1. Reduce (but
    not below zero) the amount you would otherwise enter on line 3 of your Qualified Dividends and Capital Gain Tax Worksheet or line 9
    of your Schedule D Tax Worksheet by your capital gain excess. 2. Reduce ... line 2 of your Qualified Dividends and Capital Gain Tax
    Worksheet or line 6 of your Schedule D Tax Worksheet by any of your capital gain excess not used in (1) above. 3. Reduce ... your
    Schedule D, line 18, by your capital gain excess. 4. Include your capital gain excess as a loss on line 16 of your Unrecaptured
    Section 1250 Gain Worksheet." `ForeignEarnedIncomeWorksheet.withoutCapitalGainExcess` takes the excess off the qualified dividends
    first, then off the line 7a amount - which the QDCG and Schedule D Tax Worksheets ignore when Schedule D is filed (they read
    Schedule D lines 15 / 16), and Schedule D lines 18 / 19 are not reduced. Effect: when a Form 2555 filer's excess is larger than
    the qualified dividends and Schedule D is filed, too much stays at the 0 / 15 / 20% rates on FEITW line 4 (tax too low); with 28%
    or section 1250 gain the order also changes the result. Rare. Proposed: pass the worksheet a reduced copy of the Schedule D figures
    (gain first, then qualified dividends, then lines 18 / 19) when figuring FEITW line 4.

78. **DONE 6d59e1c4 / bce0c0a - D26-5b-6 - the public safety officer (PSO) $3,000 exclusion comes off the person's whole taxable pension** (owner decision: a
    pick on the pension screen). i1040gi (2026 draft) p.31: "The distribution must be from the plan maintained by the employer from which
    you retired as a public safety officer ... You can make this election only for amounts that would otherwise be included in your
    income." The app subtracts min(premiums, $3,000) from the person's total taxable pension; the plan answer is a yes/no with no link to
    a Form 1099-R, so an insurance annuity's taxable amount can absorb the exclusion when the city plan's own taxable part is smaller.
    Rare. Proposed: "which Form 1099-R is the PSO plan's distribution" pick; the exclusion is capped at that distribution's taxable amount.
79. **DONE 88d1c56f - D26-rrb-1099-r-3 - four Form RRB-1099-R inputs are not saved** (owner decision: four new columns). The RRB-1099-R prints the
    payer's identifying number, the recipient's name and address, box 10 rate of tax and box 11 country; the screen shows inputs for
    them (`form-rrb-1099-r.component.ts` payer_id, recipient_address, box10_rate, box11_country) but `se_rrb_1099_r` has no columns and
    `FormRrb1099RMapper` drops them, so they are lost on save and `PersonNameMatch` never matches the recipient name. Proposed: add the
    four columns (Liquibase, entity, mapper), or remove the four inputs from the screen.
80. **DONE 30d295da / 8ca4034 - D26-4972-7 - the Form 4972 preview has no "NUA" (lines 6, 8) or "MRD" (line 29) write-ins** (owner decision: new output fields
    and preview overlays). f4972 (2026) p.3-4: with the NUA included, write "NUA" and the amount next to lines 6 / 8; for a multiple
    recipient distribution write "MRD" on the dotted line next to line 29. The 2026 semantic field map has no such fields. Proposed: output
    fields for the line E / line F amounts and an MRD flag, drawn as text overlays on the preview and PDF.
81. **DONE 92e52551 / e219167 - D26-6a-1 - excess Social Security repayment (method 2): the earlier year is refigured without its tax-exempt interest and with a
    $0 base for every earlier separate return** (owner decision: two new Social Security screen fields). Pub. 17 (2025) p.68 - refigure
    the earlier year's taxable benefits "as if your total benefits for the year were reduced"; that year's worksheet line 4 is its tax-
    exempt interest (i1040gi 2026 p.35), and the base is "$25,000 if you are married filing separately and lived apart from your spouse
    for all of [the year]" (p17 p.65). `refigurePriorYearSocialSecurity` / `taxableSocialSecurityPub915` leave both out. Example: 2025
    single, benefits 20,000, other income 30,000, tax-exempt interest 5,000, repayment 4,000 -> part included 1,700, app 4,000. Rare
    (repayments over $3,000). Proposed: "2025 tax-exempt interest (Form 1040 line 2a)" (prefilled from last year's return) and, when 2025
    was married filing separately, "Did you live apart from your spouse all of 2025?" in "Benefits repaid for an earlier year".
82. **DONE bd7aef30 / d425c80 - D26-6b-1 - three hidden "imported return worksheet" fields still replace Social Security Benefits Worksheet lines 3, 4 and 7**
    (owner decision: drop fields). i1040gi (2026 draft) p.35: worksheet lines 3, 4 and 6 are the return's own Form 1040 / Schedule 1
    figures. `importedReturnWorksheetLine3IncomeTotal`, `...Line4TaxExemptInterest`, `...Line6AdjustmentsTotal` (columns on
    `pf_social_security_benefits`) replace them when present; no screen or import sets them (latent; only a direct API save). Proposed:
    stop reading them (advisory when a saved value exists) and drop the three columns.
83. **D26-4797-5 - 2026 Form 4797 line 27 (change in use of qualified production property) is not supported** (owner decision; waits
    for the 2026 Form 4797 instructions; see also item 58). f4797 (2026 draft) p.2: "Check the box if the disposition is a change in use
    of qualified production property"; i4562 (2025) p.8 - ceasing QPP use within 10 years recaptures "the entire allowance as ordinary
    income". The box is left blank and the allowance is not recaptured. Rare. Proposed: once the instructions are published, a "change in
    use of qualified production property" answer and the allowance amount on Business property sales, figuring lines 27 / 27a / 27b.
84. **DONE 04ab5d9b / 0958c28 - D26-4797-6 - a qualified opportunity fund (QOF) deferral of a section 1231 gain is not supported** (owner decision: a new field).
    i4797 (2025) p.4: "A taxpayer may elect to temporarily defer a qualified section 1231 gain ... on Form 4797, line 2 ... 'QOF investment
    to defer gain' ... as a (loss) in column (g)" (Form 8997). Business property sales has no QOF input. Low. Proposed: a per-sale QOF
    amount capped at the section 1231 part, giving a line 2 row and a Form 8997 row (as `Form8824Qof` does).
85. **DONE 527f654f / 3fe973c - D26-8824-4 - Form 8824 lines 25a-25c are blank when investment property is traded for a rental building** (owner decision: a
    yes/no question). f8824 (2026) p.2 Note: "Complete lines 25a, 25b, and 25c if property received in the exchange is like-kind section
    1250, 1245 ... property"; i8824 p.6. The app fills line 25a only when the property given up was business use. Display only this year.
    Proposed: "Will the property received be depreciated (a rental or business building)?" (default: the given-up property's use).
86. **DONE 6c837d7c / af17f6f - D26-4684-4 - the fraudulent-scheme operator's name, TIN and address are not asked or printed** (owner decision: new fields).
    i4684 (2025) p.10, line 19: "you must enter the name, taxpayer identification number (if known), and address (if known) of the
    individual or entity that conducted the fraudulent arrangement"; f4684 (2026) p.3 Section C Part II. No inputs exist; the
    `sectionc_part2_*` fields are never filled. Proposed: operator name / TIN / address (and Section C Part II's prior-return list) on the
    Theft from an investment questions (Liquibase), printed on Section B line 19 / Section C Part II.
87. **DONE 390091dd / eb2e28f - D26-4684-6 - the personal part of a mixed-use business casualty has no "State declared disaster" answer** (owner decision: a new
    yes/no). f4684 (2026) p.1: personal casualty losses are deductible only for a "federally declared or State declared disaster"; i4684
    p.7 (personal part in Section A). `MixedUseSplit` treats the personal part as a disaster only with a FEMA number. Low (workaround: enter
    the personal part on the deductions screen). Proposed: "State declared disaster?" on a partly personal Business casualties row, copied
    to `casualtyEventIsStateDeclaredDisaster`.
88. **DONE e4be6ae2 / 7d32c22 - D26-1099-s-1 - separate returns: a jointly owned sale reported on one spouse's Form 1099-S** (owner decision: a new field).
    i1099s (2026) p.3: "If the transferors were spouses who held the property as joint tenants ... treat them as a single transferor.
    Only one Form 1099-S showing either spouse as the transferor is required." On MFS the other spouse's 1099-S is dropped, so this
    spouse's row is held back (`PROPERTY_SALE_WITHOUT_1099S_PROCEEDS`), while the named spouse reports 100% of box 2a. Proposed: "Your
    share of this sale (%)" on the Home and land sales rows; on MFS match the other spouse's 1099-S and use box 2a (and box 4) x share.

89. **DONE 15b08805 / dc9e671 - D26-5b-5 - the Simplified-Method-required test is not checked** (deferred, low; advisory only). i1040gi (2026 draft) p.32: the
    Simplified Method must be used for a qualified plan annuity starting after November 18, 1996 when under 75 or fewer than 5 years
    are guaranteed; otherwise the General Rule. The user picks either method; the help states the rule. Proposed: an advisory when the
    General Rule is chosen, the starting date is after 1996-11-18, the Form 1099-R code is not D and the age at the start is under 75.
90. **DONE 89b195d5 / b4b5092 - D26-4972-3 - multiple recipients with a death benefit exclusion: one typed amount used for Death Benefit Worksheet line D and
    Form 4972 line 9** (deferred, rare). f4972 (2026) p.3 footnote and p.4 line 9 - line 9 is the full exclusion, the worksheet line D
    the recipient's share. `Wave2FieldsW5.deathBenefitWorksheet` uses the typed amount for both; the help says to type the share.
    Example: full 5,000, share 50%, box 2a 40,000, box 3 10,000, Parts II + III -> line 6 9,375 (app 8,750), line 9 3,750.
    Proposed: treat the typed amount as the full exclusion, D = full x share, pass the box 9a share in, reword the help.
91. **DONE c9f56919 / no UI change - D26-4797-3 - inherited livestock is always section 1231 property** (deferred, low). i4797 (2025) p.6: cattle and horses "held
    for 24 months or more from acquisition date", other livestock 12 months. `Form4797SalesCompute` stores "INHERITED" and drops the
    date the screen asks; `Wave2FieldsW4.livestockLongTerm` returns long for inherited. Proposed: keep the date for inherited
    `cattle_horses` / `livestock_other` in an internal key and use it for the holding period; column (b) stays "INHERITED".
92. **DONE 4e68a41a / no UI change - D26-4797-4 - Form 4797 line 20a (loss from income-producing property to Schedule A line 17d) is not figured** (deferred, rare).
    i4797 (2025) p.9 (2026 line 20a): with a casualty gain on line 3, a loss on line 12 and a Form 4684 line 35 column (b)(ii) loss,
    the smaller goes to Schedule A. The app's line 20b = line 19 and the whole loss goes to Schedule 1 line 4. Proposed: line 20a =
    min(|line 8|, Form 4684 (b)(ii) loss) moved to Schedule A line 17d; line 20b = line 19 - line 20a.
93. **DONE a0e228ee / no UI change - D26-6781-1 - Schedule D adds per-entry rounded 40% / 60% Form 6781 amounts; the printed form rounds once** (deferred, $1
    display). f6781 (2026) p.1 lines 8 / 9. Each source (1099-B per payer, K-1 code C, contracts without a 1099-B, line 4, carryback)
    is split and rounded on its own (`Form6781Compute`, `Wave2FieldsW3b`, `Form6781Extras`), so Schedule D lines 4 / 11 can differ
    by $1 from Form 6781 lines 8 / 9. Proposed: split the person's unrounded line 7 once (`Form6781Compute.scheduleDSplit`).
94. **DONE a2a379e4 / no UI change - D26-6781-2 - the Form 6781 box D carryback is not limited by the capital loss carryover** (deferred, rare). f6781 (2026) p.3,
    box D: the net section 1256 loss carried back is the smaller of the excess over gains plus $3,000 ($1,500 MFS) and the capital loss
    carryovers to 2027 figured as if line 6 were zero. Only the first test is applied (`Wave2FieldsW3b.java:89-112`; the advisory
    FORM_6781_LINE6_LIMITED asks the filer to check). Proposed: cap line 6 at the pass-1 carryover via a ThreadLocal and rerun.
95. **DONE bc33081d / no UI change - D26-8824-2 - a business section 1043 sale (Form 8824 Part IV) is printed on Form 4797 lines 5 / 17 instead of lines 2 / 11**
    (deferred, display; tax right). i8824 (2026) p.7: line 35 "on Form 4797, line 11 ... 'From Form 8824, line 35'"; line 36 for
    business property on Form 4797 line 2 or 11. Proposed: mark the 1043 entry and print line 2 / line 11 rows instead of lines 5 / 17.
96. **DONE cde3e6ec / b57377c - D26-3921-3 - a same-year sale of part of the ISO shares; line 2i advisory** (deferred, AMT, rare). i6251 (2026 draft) p.4 - no
    adjustment for the stock disposed of in the same year; the rest still counts. The "disqualifying disposition same year" box drops
    the whole Form 3921 from line 2i; without it all of box 5 counts. Proposed: when a Capital gain/loss form picks the Form 3921 and
    the exercise was this year, line 2i uses box 5 less the shares sold (`isoSharesSoldCount`), and the advisory names the box and pick.
97. **DONE 8c649192 / no UI change - D26-sch-c-1 - the Form 8990 section 163(j) disallowance reaches Schedule 1 line 3 only** (deferred, wrong amount, rare: a Schedule C
    filer that is not a small business taxpayer). i1040sc (2026) p.8: "figure the limit ... on Form 8990 before completing lines 16a,
    16b, and 16c ... report the reduced interest"; p.14 line 31 also to Schedule SE line 2. The adjustment (`Schedule1Computations`
    `form8990InterestIncomeAdjustment`) is added after Schedule SE, QBI and the attached Schedule C. Proposed: share it to the
    businesses / farms by their line 16 interest, reduce lines 16a-16c / 31 (and Schedule F line 21), and re-run Schedule SE and QBI
    (Form 8990 pass before Schedule SE, `Form8990TwoPass`), in a helper. Needs a careful re-ordering - too large for this step.
98. **DONE 1c71dbd4 / no UI change - D26-4562-3 - separate return: Form 4562 line 2 leaves out the other spouse's section 179 property** (deferred, rare: over $4,090,000
    of property). i4562 (2025 edition) p.4 line 2: include the spouse's section 179 property "even if you are filing a separate return".
    On MFS the spouse's depreciation form is not passed (`computeScheduleC`), and with community property its slot holds the share copies
    (`CommunityProperty.shareRentals`). Proposed: read the other spouse's own asset list for line 2 only.
99. **DONE a2eeb61a / no UI change - D26-sch-e-2 - Schedule E line 27 Yes / No, the "PYA" rows and columns (e) / (f) are never filled** (deferred, display). i1040se
    (2026 draft) p.12 line 27; p.10 columns (e) / (f). Proposed in `step28b_8-sch1-4to7.md`: a separate PYA row for the released prior
    at-risk / basis loss, line 27 Yes / No, column (e) for an S corporation loss, (f) for an at-risk-limited K-1.
100. **DONE b57e2a2d / 507a4ad - the S corporation part (box 16 code D over "Stock basis before this year's payouts", Form 7203 line 6) and the holding-period answer "Did you own this share for one year or less?" (Part I box C / Part II box F) for both, on Suspended passive losses (owner Q-D26-k1-3, V691). Earlier, PART DONE e4a3a1c6 / no UI change - partnership part: with a rolled basis (starting basis on Suspended passive losses), money distributed over the basis (box 19 A + F + a liabilities decrease) is a long-term Form 8949 Part II (box F) gain row, with an advisory (short-term / section 751 caveat). STILL OPEN: the S corporation part (box 16 code D) and a holding-period answer - owner question Q-D26-k1-3 in 2A-2.** D26-k1-1065-3 / D26-k1-1120s-3 - distributions over basis are not treated as gain (deferred, rare). i1065sk1 (2026) p.25 box 19
    code A "Gain"; i1120ssk p.15 box 16 code D. Basis is floored at zero (`PartnershipBasisRoll`, `SCorpBasisLimit`). Proposed: the excess
    as a capital gain on Form 8949 Part II (box F), holding period by advisory (a field may be wanted - owner).
101. **DONE e0ef8c3e / no UI change - D26-sch-f-2 - the 25% conservation limit leaves out gains from raised draft / breeding / dairy livestock** (deferred, low). Pub. 225
    (2025) p.32. The Form 4797 livestock gains are figured after the limit; proposed: add the farm's Form 4797 livestock gains to the
    `ConservationLimit` base (needs the Form 4797 pass first).
102. **DONE 1dbe50ca / no UI change - D26-sch-f-3 - Schedule F line 34 prints the net before the at-risk and passive limits** (deferred, display; Schedule 1 line 6 is
    right). i1040sf (2026) p.11 line 34: "don't enter your loss on line 34 until you have applied the at-risk rules and the passive
    activity loss rules"; "PAL" with prior losses. `ScheduleFFormFields.note` is called before the cap (`computeScheduleF`); the passive
    limit is applied in aggregate later. Proposed: a line 34 value per farm after both limits.
103. **DONE ad04a4b5 / no UI change - D26-7206-2 - Form 7206 line 12 (Form 2555 line 45 attributable to the business) is never subtracted** (deferred, rare: a
    self-employed Form 2555 filer with health insurance). f7206 (2026) line 12 / 13; i1040gi (2026) p.99. Proposed: Form 2555 line 45 x
    (this business's foreign earned income / total), capped at line 10 / 11, off the line 17 ceiling; `computeSeDeductions` must run after
    Form 2555.
104. **DONE 27b78517 / no UI change - D26-7206-3 - no Form 7206 preview for the S corporation path** (deferred, display). i7206 (2026) p.2 (required with LTC premiums or
    several sources). `computeSeDeductions` returns before `AdjustmentFormFields.note7206`. Proposed: an S corporation variant filling
    lines 1-3, 11, 13, 14.
105. **DONE 4ba05449 / no UI change - D26-10-1 (rest) - community-property separate return: the line 1g / 1c / 1b part of IRA compensation is still the split amount**
    (deferred, low). Form 8958 instructions (Rev. November 2023) p.3 - the IRA deduction is figured without community property laws. The
    W-2 part was fixed (be 8dd3a8f0); `nonW2Compensation` still reads the split per-person Form 8919 / tips / household amounts.
106. **DONE 2026-12-07 (be f7ffc81c, ui 0485795; V651)** ~~D26-8995-1 - Form 8995 preview line 1 (each business: name, TIN, QBI) is blank~~ (deferred, display). Left: a Schedule C without an EIN leaves 1(b) blank (i8995 p. 4 says enter your SSN). f8995 (2026) line 1 rows
    1i-1v, line 2 = their sum; i8995 (2026) p.4 (more than five: attach a statement). The rows exist in compute (`mergedActivities` in
    `computeLine13a`, label "name|TIN"). Proposed: a `line1Rows` list on `Form8995` persisted as JSON on `out_form_8995` (Liquibase,
    V644 pattern; needs a backend restart, so not done in the fix step), a remainder row for typed QBI, an advisory over five rows,
    and the preview filling `line1_row1..5`.
107. **DONE 2026-12-07 (be ed9b99da, ui de81595; V652)** ~~D26-sch-1a-1 - Schedule 1-A line 28 (VIN, columns (ii) / (iii), original-use and final-assembly boxes) is blank on the preview~~
    (deferred, display; the VIN is required on the return). i1040gi (2026) pp. 109, 111; f1040s1a (2026) p.3 lines 28a / 28b. The
    vehicles are entered (`carLoanVehicles`). Proposed: a `line28Vehicles` list built in `Schedule1AComputations` (VIN; (ii) interest
    deducted on Schedule C / E / F; (iii) the rest after the refinance share; the two answers), JSON column on `out_schedule_1a`, preview
    rows 28a / 28b, advisory over two vehicles; line 29 = sum of (iii).
108. **DONE cdc66f03 / 429ed10 (V697) rows 6a-6e - PART DONE 2026-12-07 (be a1461e83, ui 898c2f1; V653): rows 16a-16e / 18a-18e filled (line 18 columns (i) / (ii) blank - a Form 1099 isn't tied to a business). STILL OPEN: (rows 6a-6e DONE cdc66f03: one row per business from BusinessTipsLimit.trade, names / EINs from the screens, JSON V697) rows 6a-6e (business tips, 13 columns: the BusinessTipsLimit / Schedule1ATradeTipsLimit paths - typed limit, tips with no business named, sole-business fallback - don't break the amount down per business, and the business name / EIN aren't carried there; needs a per-business record in BusinessTipsLimit.trade plus a JSON column) and a Form 8919 firm's 1099 overtime moved from line 18 to line 16 (i1040gi 2026 p. 109 TIP; display only, lines 17 + 19 unchanged).** D26-sch-1a-2 - Schedule 1-A rows 6a-6e, 16a-16e and 18a-18e are blank on the preview (deferred, display; lines 7 / 17 / 19
    right). f1040s1a (2026) pp. 1-2; i1040gi (2026) pp. 107-109. Proposed: per-business / per-W-2 / per-1099 row lists (JSON columns,
    V644 pattern) from `BusinessTipsLimit` and `Schedule1AStatementCodes.withStatementOvertime`; Form 8919 firm overtime on line 16.
109. **DONE ede0afe0 / no UI change - D26-8615-2 - Form 8615 together with Form 2555 (child or parent) is not applied** (deferred, rare). i8615 (2026) p. 4 line 4
    (child files Form 2555: line 4 = FEITW line 3), line 6 (parent files Form 2555: FEITW line 3 as the parent's taxable income), p. 10
    line 10 (parent's FEITW line 4), p. 12 line 18 (the child's Form 8615 line 18 goes on FEITW line 4, not line 16). Today the FEITW
    uses only a typed `childFinalTaxLine18`; `computeForm8615` sets line 4 = line 15; the parent's line 6 / 10 are seeded from the parent's
    line 15. Proposed: a `Form8615Feitw` helper that figures Form 8615 with line 4 = FEITW line 3 and passes the figured line 18 into
    `computeForeignEarnedIncomeTaxWorksheet`; seed the parent's FEITW line 3 / line 4 when the parent's return used the FEITW.
110. **DONE 18e384ef / no UI change - D26-6251-2 - Form 6251 "Who Must File" statement 4 is tested with an approximate line 10** (deferred, display: Form 6251 attached
    or not, no tax change). i6251 (2026) p. 1 statement 4; f6251 line 10 (less Schedule 3 line 1 and a negative Form 8978, plus all of
    Schedule 2 line 1z). `computeLine17` tests `line16 + 8962 line 27 - Form 4972` before Form 1116 runs and never re-tests. Proposed:
    keep the "tentative minimum tax without lines 2c-3" on the stub and re-test in `correctLine17ForFtc` / `AmtLine10Schedule2.apply`
    with the final line 10, dropping the stub when no other trigger holds.
111. **DONE 2026-12-07 (be e212580d; V649)** ~~D26-16-1 (rest) - Form 1040 line 16 box 3 amounts for 962 / 1291TAX / Form 8978 / 965INC are not persisted~~ (deferred, display;
    needs migration + backend restart). i1040gi (2026) p. 39 ("enter the amount and '962'" etc.). The UI now prints "<code> <amount>"
    (ui 71d5506), but only `ecrBox3Tax` has a column on `out_form_1040`; `section962Box3Tax`, `form8621Box3Tax`, `form8978Box3Tax`,
    `section965iBox3Tax` are on the compute response only, so a reloaded return shows those codes without the amount. Proposed: four
    columns on `out_form_1040` (Liquibase V###, `Form1040OutputMapper` write / read).
112. **DONE 2026-12-07 (be a689bf78, ui fc6f521; V650 - EicLine27c, payments.eicLine27cChecked)** ~~D26-27abc-2 - Form 1040 line 27c is checked on every return without an EIC~~ (deferred, display; needs migration + backend restart).
    i1040gi (2026) p. 47, Line 27c: "Check the box ... if you do not want to claim the earned income credit or if you have been
    instructed to check the box in the instructions for line 27a" - the instruction is given only at Step 1 Q2 (no valid SSN, p. 44),
    Nonresident aliens (p. 48), Step 3 Q6 / Step 4 Q5 (could be a qualifying child of another person, pp. 45-46), Step 4 Q3 (main home
    not in the U.S., p. 46), Worksheet A line 2 = 0 (p. 50), Worksheet B line 4b zero or less / Part 4 line 5 No / line 7 = 0 (pp. 51-52).
    The other stops (AGI over the limit, Form 2555, investment income, MFS, age, dependent, ban) say only "You can't take the credit".
    Today `form-tax-return-1040.component.ts` sets `line27c_no_schedule_eic_claim = earnedIncomeCredit == null`; this reverses the
    2026-09-02 reading in `Line27cEicElectionTest` and the memory note on paired checkboxes. Proposed: an output Boolean
    `Payments.eicLine27cChecked` set in `computeLine27aEIC` at the instructed stops only (column on `out_form_1040`, Liquibase V###,
    `Form1040OutputMapper`), the preview reading it (old saved returns fall back to today's rule); correct the UI comment and rewrite
    `Line27cEicElectionTest` / `form-tax-return-1040.line27c.spec.ts` per stop.
113. **DONE 53f6c205 / no UI change; the section 1062 sale date DONE e477953b / 84610ca (owner Q-D26-2210-6, V694: the cut comes off every column whose period includes the sale) - D26-2210-5 (part) - Form 2210 Schedule AI: line 18 credits, line 14 preferential rates and the section 1062 reduction** (deferred,
    penalty may be overstated with the annualized method; the per-period inputs are owner question Q-D26-2210-5). f2210 (2026) p. 3
    Schedule AI lines 14 / 18; i2210 (2025 edition, no 2026 yet) pp. 8-10: line 14 "Figure your tax on the amount on line 13" (QDCG /
    Schedule D worksheets), line 14 section 1062: reduce the tax of each period that includes the farmland sale by 75% of the
    applicable net tax liability, line 18 the credits "because of events that occurred during the months shown". Today
    `computeScheduleAiRequiredInstallments` uses ordinary brackets, no credits and no section 1062 reduction. Proposed (a helper outside
    TaxReturnComputeService): subtract the Form 1040 line 21 credits and the Part I line 3 refundable credits per column, capped at the
    column's tax (credits tied to a later event left out when the event date is known); QDCG worksheet on the annualized taxable income
    with the qualified dividends / net capital gain annualized by the same factor; the 75% section 1062 reduction from the column whose
    period includes the Form 1062 sale date.
114. **DONE 43e0e490 / e8a7d07 - built from the IRS draft Schedule 3-A (2026, created 6/24/26): line 5 = line 3 (Form 1040 line 24a) less line 4 (Schedule 2 line 20); re-check when the final is posted.** **D26-32abc-3 - Schedule 3-A line 5 ("income tax liability") is taken as Form 1040 line 24a** (re-check when the IRS publishes the
    Schedule 3-A form - not in `docs/IRS-Forms/2026` yet). i1040gi (2026) p. 122: line 6 = the four credits less "your income tax
    liability (the amount shown on Schedule 3-A, line 5)"; lines 1-5 are not described. `Schedule3AFederalPublicBenefit.apply` uses
    line 24a (includes SE tax, Additional Medicare Tax, NIIT). Matters only when line 7 or line 8 is No. When the form is out, read line 5
    and change `line5` if needed.
115. **DONE d003afc7 / no UI change - Form 4952 line 4a filled from the statements kept the Series EE / I bond interest excluded on Form
    8815** (found by the 2026-12-07 batch). A blank line 4a is Forms 1099-INT box 1 + box 3 (Form4952StatementIncome), so the interest
    excluded on Form 8815 stayed in the investment income. Form 4952 (2026) line 4a is "Gross income from property held for investment"
    (excluded interest is not gross income, IRC 135(a)); Instructions for Form 8815 (2026 draft) p. 2, line 9 worksheet note 6: only a
    "dummy" Form 4952 includes the total EE / I bond interest - "After you figure this interest exclusion, use a separate Form 4952 to
    figure your actual deduction for investment interest expenses". Fixed: the Form 8815 line 14 exclusion comes off a statement-filled
    line 4a (`Form4952StatementIncome.withoutExcludedBondInterest`); a typed 4a is kept.
116. **DONE 053b99e9 / no UI change - Form 7206 line 12 missing on the more-than-2% S corporation path** (found by the 2026-12-07
    batch; 27b78517 filled the S corporation copy without it). Form 7206 (2026) line 12 "Enter any amount from Form 2555, line 45,
    attributable to the amount entered on line 4 or 11 above"; line 13 "Subtract line 12 from line 10 or 11, whichever applies". Fixed:
    line 12 = Form 2555 line 45 x (the S corporation wages, at most the line 19 foreign wages) / line 27, at most line 11
    (`Form7206Line12.sCorpLine13`); Schedule 1 line 17 is limited by line 13 and the preview fills lines 12 / 13.

---

## 2. Parked — waiting on the owner or something outside the app

### 2A. Owner decisions needed - 2026 documentation rebuild (questions)

Raised while rebuilding the 2026 docs line by line; the detail and IRS sources are in 1F under the same number. Answer each
with yes / no (or a different choice); nothing is built until then.

- **Q63 (line 1a, item 63).** **DONE 4c4c2485 / a1a64b3 - ANSWERED 2026-12-07: YES - build it (user input screen only).** A Form W-2 can include a nonqualified deferred compensation (NQDC) or nongovernmental section 457
  distribution in box 1 with box 11 left blank; the app then cannot move it from line 1a to Schedule 1 line 8t. **Add a W-2
  screen amount "NQDC / nongovernmental 457 distribution included in box 1 (box 11 blank)", treated like box 11?**
- **Q64 (line 1a, item 64).** **DONE 7cb3acf6 / b3fee1a - ANSWERED 2026-12-07: BUILD IT - new tax-return forms 5074 + 8689, new input questions; Form 1116 values only (American Samoa as a country).** Income tax withheld on Forms W-2GU / W-2VI / W-2AS is not credited (Forms 5074 / 8689 and the
  Form 1116 credit are not produced; an advisory says so). **Build that support, or keep it as an accepted limit?**
- **Q65 (line 1b, item 65).** **DONE db5906c6 / a27eaab - ANSWERED 2026-12-07: YES - build it (user input screen only).** A household worker paid on a Form 1099 is sent to Form 8919 by total pay, without the $3,000 test's
  cash-only and family exceptions. **Add per-row Employment-screen fields: the cash part of the pay, and whether the employer is
  the worker's spouse / parent (worker under 21) / child, or the worker was a student under 18?**
- **Q66 (line 1c, item 66).** **DONE 9e3e1fc8 / b2895c1 - ANSWERED 2026-12-07: YES - build it (user input screen only).** Tips from railroad (RRTA) work are taxed on Form 4137, which the IRS says not to use for them. **Add
  a per-row Tips-screen answer "These tips are from railroad (RRTA) work" - Yes keeps them on line 1c, off Form 4137, with an
  advisory to report them to the employer?**
- **Q67 (line 1c, item 67).** **DONE d4a0d74d / 5948cfe - ANSWERED 2026-12-07: YES - add the continuation page to the Form 4137 preview and PDF, with unit tests proving it works.** The Form 4137 preview prints employers A-E only. **Add a continuation page (employers F onward) to
  the Form 4137 preview and its PDF?**
- **Q68 (line 1d, item 68).** **DONE 344fb0e0 / a34ca10 - ANSWERED 2026-12-07: YES - one joint-return question on the Medicaid waiver screen.** The Medicaid waiver head-count limit (10 under 19 / 5 aged 19+ per foster home) is tested per
  spouse, not per home. **On a joint return where both spouses report qualified payments, ask once for the total number of
  people cared for in the home?**
- **Q69 (line 1e, item 69).** **DONE 2259ec42 / 390571d - ANSWERED 2026-12-07: YES - add "combat pay to count for the credit only" to the Child and dependent care screen.** The Child and dependent care screen has one field for nontaxable combat pay, used for both the
  credit (Form 2441 lines 4 / 5) and the benefits exclusion (lines 18 / 19); the IRS lets each be elected separately. **Add a
  separate "combat pay for the credit only" amount (or Yes / No per election from W-2 box 12 code Q)?**
- **Q70 (line 1f, item 70).** **DONE 52c91da9 / no UI change - ANSWERED 2026-12-07: YES - enter worksheet line 9 as a negative amount on line 1f.** For a foreign adoption final in 2026, the Form 8839 prior-year benefits worksheet line 9 (employer
  benefits taxed in earlier years that can now be excluded) is shown only in an advisory; the instructions say an "adjustment" can be
  made on the final-year return but name no line. **Enter worksheet line 9 as a negative amount on Form 1040 line 1f?**
- **Q71 (line 1f, item 71).** **CLOSED - no change, owner kept PYAB - ANSWERED 2026-12-07: NO - keep the PYAB write-in (no change; close item 71).** The Form 1040 preview writes "PYAB" next to a negative line 1f, which no 2026 IRS text asks for.
  **Remove the PYAB write-in from the preview?**
- **Q76 (line 2b, item 76).** **DONE 54dbf736 / 5945fc1 - ANSWERED 2026-12-07: YES - reword "you or your spouse" on a joint return.** On a joint return the Schedule B Part III questions (foreign account, foreign trust) on the Family
  Head's Interest income screen ask only about "you"; the spouse's screen asks them only on a separate return. **On a joint return,
  word both questions and their help "you or your spouse", so the joint Schedule B answers for both?**
- **Q78 (line 5b, item 78).** **DONE 6d59e1c4 / bce0c0a - ANSWERED 2026-12-07: YES - add the "which Form 1099-R is the PSO plan" pick.** The public safety officer $3,000 exclusion comes off the person's whole taxable pension. **Add a pick
  "which Form 1099-R is the PSO plan's distribution" to the PSO part of the pension screen, so the exclusion is limited to that
  distribution's taxable amount?**
- **Q79 (line 5a, item 79).** **DONE 88d1c56f / - (no UI change) - ANSWERED 2026-12-07: A - add the four columns so they save.** Four Form RRB-1099-R inputs on the screen (payer's identifying number, recipient name and address, box 10
  rate of tax, box 11 country) are dropped on save. **Add four columns to save them (or remove the four inputs from the screen)?**
- **Q80 (line 5b, item 80).** **DONE 30d295da / 8ca4034 - ANSWERED 2026-12-07: YES - print NUA / MRD on the Form 4972 preview and PDF.** The Form 4972 preview has no "NUA" (lines 6, 8) or "MRD" (line 29) write-ins. **Add them (new output
  fields and preview text overlays)?**
- **Q81 (line 6a, item 81).** **DONE 92e52551 / e219167 - ANSWERED 2026-12-07: YES - add both questions.** For Social Security repaid for an earlier year (over $3,000) the 2025 figures are refigured without
  that year's tax-exempt interest and with a $0 base for any separate return. **Add two questions to "Benefits repaid for an earlier
  year" - the 2025 tax-exempt interest (Form 1040 line 2a, prefilled from last year's return) and, when 2025 was filed separately,
  "Did you live apart from your spouse all of 2025?"**
- **Q82 (line 6b, item 82).** **DONE bd7aef30 / d425c80 - ANSWERED 2026-12-07: YES - stop using them and drop the three columns.** Three hidden "imported return worksheet" fields (Social Security worksheet lines 3, 4, 7) that no screen
  fills still replace the worksheet's own figures when present. **Stop using them and drop the three columns?**
- **Q83 (line 7a, item 83).** **ANSWERED 2026-12-07: YES - build once the 2026 Form 4797 instructions are published.** 2026 Form 4797 line 27 (change in use of qualified production property) is not supported. **When the
  2026 Form 4797 instructions are published, add that answer (and the allowance amount) to Business property sales so line 27 and its
  recapture are figured?**
- **Q84 (line 7a, item 84).** **DONE 04ab5d9b / 0958c28 - ANSWERED 2026-12-07: YES - per-sale QOF amount.** A section 1231 gain cannot be deferred by a qualified opportunity fund investment. **Add a QOF
  investment amount to each Business property sale (Form 4797 line 2 "QOF investment to defer gain", Form 8997)?**
- **Q85 (line 7a, item 85).** **DONE 527f654f / 3fe973c - ANSWERED 2026-12-07: YES - add the yes/no.** Form 8824 lines 25a-25c stay blank when investment property is traded for a rental building. **Add the
  yes/no "Will the property received be depreciated (a rental or business building)?" to the Like-kind exchanges screen?**
- **Q86 (line 7a, item 86).** **DONE 6c837d7c / af17f6f - ANSWERED 2026-12-07: YES - add operator name / TIN / address and the prior-return list.** The operator of a fraudulent investment scheme (name, TIN, address) is not asked or printed on Form
  4684. **Add those fields (and Section C Part II's prior-return list) to the Theft from an investment questions?**
- **Q87 (line 7a, item 87).** **DONE 390091dd / eb2e28f - ANSWERED 2026-12-07: YES - add State declared disaster yes/no.** The personal part of a partly personal business casualty counts as a disaster loss only with a FEMA
  number. **Add a "State declared disaster?" yes/no to such a Business casualties and thefts row?**
- **Q88 (line 7a, item 88).** **DONE e4be6ae2 / 7d32c22 - ANSWERED 2026-12-07: YES - add Your share of this sale (%).** On separate returns, a jointly owned property sold on one Form 1099-S naming one spouse leaves the other
  spouse's share unreported. **Add a "your share of this sale (%)" field to the Home and land sales (Form 1099-S) rows?**

#### 2A-2. More owner questions from the parallel analyses (2026-12-07)

Not blocking: the rebuild continues without these; each item stays unbuilt until answered. Detail, IRS source and proposed fix:
the findings file named in brackets (`C:/us-tax/lines_2026/_findings/`).

- **Q-D26-3b-3 (line 3b).** **DONE 98f339fc / e3f345d - ANSWERED 2026-12-07: YES - add the ESOP dividends amount.** Add a Dividend income screen field for ESOP (section 404(k)) dividends paid directly to you, so they stay
  out of investment income (Form 4952 line 4a) and get the Form 8960 line 7 adjustment? [step14-15_3bc.md]
- **Q-D26-8814-1 (Form 8814, optional).** **DONE c5c3b882 / 3d1fe00 - ANSWERED 2026-12-07: YES - add the qualified part of nominee dividends field.** Add a "qualified part of the nominee dividends" field for a child's Form 8814 line 2b? (The
  line 2b cap and help fix go ahead without it.) [step14-15_3bc.md]
- **Q-D26-8814-5 (Form 8814).** **DONE 0d85f09a / 9999de1 - ANSWERED 2026-12-07: YES - add Is this child blind? to the Dependent screen; $3,400 filing test for Form 8814.** Add a "blind" question to the Dependent screen, so Form 8814 is not used for a blind child who is not
  required to file (threshold $3,400)? [step14-15_3bc.md]
- **Q-D26-8814-8 (Form 8814).** **DONE c1590708 / eb5d696 - ANSWERED 2026-12-07: A - add a PTEP part amount to the Child's interest & dividends screen.** Add a PTEP question for a child's Schedule K-1 dividends (or a help sentence only)? [step14-15_3bc.md]
- **Q-D26-1099misc-1 (line 8 / Schedule C).** **DONE e7b07937 / 20674d7 - ANSWERED 2026-12-07: B - on the Business income screen, pick which Form 1099-MISC box 3 amounts belong to the business (no statement change).** Add a "box 3 is business income" answer to Form 1099-MISC so box 3 goes to Schedule C
  instead of Schedule 1 line 8z? [step28a_8-sch1-1to3.md]
- **Q-D26-1099g-1 (line 8).** **DONE c81a1846 / a96c323 - ANSWERED 2026-12-07: B - automatic, no new field: one business and no farm -> that business's Schedule C line 6; otherwise line 8z plus the advisory.** Add a "grant is for my business or farm" answer to Form 1099-G box 6, so the grant is not dropped
  whenever a business or farm exists? [step28a_8-sch1-1to3.md]
- **Q-D26-4562-4 (Form 4562).** **DONE 8ecaebe6 / 41085a7 - ANSWERED 2026-12-07: YES - add Your share of the section 179 limit (%) on separate returns.** Add an "allocation of the section 179 limit to you (%)" field for married filing separately (today
  always 50%)? [step28a_8-sch1-1to3.md]
- **Q-D26-8829-2 (Form 8829).** **DONE 0dbbb888 / 090d59d - ANSWERED 2026-12-07: YES - add the line 41 special-case questions to Home office.** Add the line 41 special-case questions (stopped using in 2026, placed in service before May 13, 1993 /
  1987, ...)? [step28a_8-sch1-1to3.md]
- **Q-D26-8829-5 (Form 8829).** **DONE cd244456 / 0124f4e - ANSWERED 2026-12-07: YES - add the simplified-method worksheet lines 1B / 1D amounts to Business income.** Add simplified-method gain / loss inputs (worksheet lines 1B and 1D) to Business income?
  [step28a_8-sch1-1to3.md]
- **Q-D26-8829-6 (Form 8829).** **CLOSED - no change (owner said No) - ANSWERED 2026-12-07: NO - leave one method per business (no change).** Allow a second home-office method per business (simplified for one home, Form 8829 for the other)?
  [step28a_8-sch1-1to3.md]
- **Q-D26-k1-gambling (K-1 1065 / 1120-S).** **CLOSED - no change (owner said No) - ANSWERED 2026-12-07: NO - keep treating K-1 gambling as personal gambling (no change).** Add a K-1 question "Was the partnership (S corporation) engaged in the trade or business
  of gambling?" so its code K goes to Schedule E line 28 instead of Schedule 1 line 8b / Schedule A? [step28b_8-sch1-4to7.md]
- **Q-D26-1099c-1 (line 8c).** **DONE 3203987c / 983cde8 - ANSWERED 2026-12-07: B - on the Business income and Farm income screens, tick which Forms 1099-C belong to that business / farm (no statement change).** Add a personal / farm / business question to the Form 1099-C screen so farm and business canceled debt
  goes to Schedule F line 8 / Schedule C line 6 instead of Schedule 1 line 8c? [step28c_8-sch1-8a-8z.md]
- **Q-D26-3903-1 (line 10, Form 3903).** **DONE b8769ae4 / ddeb729 - ANSWERED 2026-12-07: B - add Miles driven after June 30, 2026 to the moving section of Income adjustments (20.5 / 23.5 cents).** Add "Miles driven after June 30, 2026" to the moving section of Income adjustments so both
  2026 rates apply (20.5 / 23.5 cents)? If No, all miles use 20.5 cents with a note. [step30_10.md]
- (Existing item 58: the 2026 election to treat the SE-tax deduction as a passive deduction on Form 8582 - still open.)
- **Q-D26-sch-a-2 (line 12e, Schedule A line 8).** **DONE 39910aad / b0479fd - ANSWERED 2026-12-07: YES - ask whether all of the home loan was used to buy, build or improve the home, and the part not so used; check the Schedule A line 8 box.** Add a question "Was all of the home loan used to buy, build or improve the home?"
  (with the part not so used) so the line 8 box is checked and that part's interest is figured as the IRS says? [step32_11b-12e.md]
- **Q-D26-sch-a-3 (line 12e, Schedule A line 17a).** **ANSWERED 2026-12-07: YES - build once the 2026 Schedule A instructions are published (winnings on Schedule C / E question + amount, line 17a box).** **DONE 2026-12-09 (be 000321d2 V736, ui 0d27863) - per the 2026 DRAFT Schedule A instructions: Standard or itemized deductions asks the Schedule C / E winnings (Yes + amount) under gambling losses; line 17a = lesser of 90% of the losses or line 8b + those winnings; the line 17a box is checked.** Add a field for gambling winnings reported on Schedule C or E, used in the line
  17a limit and its checkbox? (Best decided once the 2026 Schedule A instructions are out.) [step32_11b-12e.md]
- **Q-D26-sch-1a-3 (line 13a, Schedule 1-A overtime).** **DONE 1414561f / 9fa8ab8 - ANSWERED 2026-12-07: YES - remove the total-overtime-pay and rate fields; a typed overtime amount counts only when no W-2 code TT / 1099 overtime exists for that person.** Remove the "total pay for the overtime hours" and "rate" fields from the
  Additional deductions screen, and let a typed overtime amount count only when no W-2 (code TT) / 1099 for that person is entered -
  the 2026 instructions allow only W-2 code TT (line 16) and 1099-NEC box 1d / 1099-MISC box 14 (line 18)? [step33_12f-15.md]
- **Q-D26-sch2-2 (line 17, Schedule 2 lines 1d-1f, 1y).** **DONE dde86085 / a050b42 - ANSWERED 2026-12-07: YES - add Schedule 2 lines 1d-1f and 1y amounts (with code) to Other tax items.** Add typed Schedule 2 lines 1d-1f and 1y (with their codes) to the Other
  tax items screen? [step34_16-18.md]
- **Q-D26-8621-1 (line 16, Form 8621).** **DONE a16ef7fa / 7835638 - ANSWERED 2026-12-07: YES - add optional First year the company was a PFIC.** Add an optional "first year the company was a PFIC" field so pre-PFIC years aren't taxed at
  the top rate? [step34_16-18.md]
- **Q-D26-8621-2 (line 16, Form 8621).** **DONE 2a23eb93 / 50f0453 - ANSWERED 2026-12-07: YES - add PFIC sale gain (line 15f) and excess-distribution foreign taxes (line 16d) to the PFIC section.** Add Form 8621 sale gain (line 15f) and foreign taxes (line 16d) fields? [step34_16-18.md]
- **Q-D26-19-1 (line 19, Schedule 8812 line 6).** **DONE a8c8d224 / (no UI change) - ANSWERED 2026-12-07: YES - follow the literal 2026 Schedule 8812 instructions: a filer without an SSN valid for employment gets the $500 ODC for each qualifying child under 17 (who has the required ID).** When the filer (on a joint return, both spouses) has no SSN valid for employment,
  should each qualifying child under 17 count for the $500 credit for other dependents? (Interpretation only - no field change; a
  literal reading of the 2026 Schedule 8812 instructions says yes, the app says no.) [step35_19-22.md]
- **Q-D26-1062-1 (line 24b, Form 1062).** **DONE 8e3246f7 / 267edc8 - ANSWERED 2026-12-07: YES - add the Form 1062 (and Schedule A (Form 1062)) preview once the IRS publishes the form.** When the IRS publishes Form 1062, may we add a Form 1062 tax-return preview (and Schedule A
  (Form 1062)) to the Tax Return section? [step36_23-24c.md]
- **Q-D26-23-3 (line 23, Schedule 2 line 12).** **DONE 50006d2e / 906ea59 - ANSWERED 2026-12-07: YES - add the Section 965 installment (Form 965-A) amount to Other tax items, printed on Schedule 2 line 12, not added to the total.** Add a "Section 965 net tax liability installment (Form 965-A)" amount to Other tax
  items, printed on Schedule 2 line 12 and not added to the total? [step36_23-24c.md]
- **Q-D26-23-4 (line 23, Schedule 2 line 13z).** **DONE 999859c3 / efcf8cb - ANSWERED 2026-12-07: YES - add a repeatable type-and-amount list for Schedule 2 line 13z to Other tax items.** Add a repeatable type-and-amount list for "Any other taxes" (e.g. Form 4255 PWA
  penalties) to Other tax items? [step36_23-24c.md]
- **Q-D26-5329-1 (line 23, Form 5329 Part X).** **DONE 2432cfe4 / f17e75a - ANSWERED 2026-12-07: YES - add Form 5329 Part X inputs (excess contributions, distributions of the excess, year-end value) so the 6% tax is figured.** Add Trump account inputs (excess contributions, distributions of the excess,
  year-end value) so the 6% tax is figured instead of only an advisory? [step36_23-24c.md]
- **Q-D26-32abc-2 (line 32b, Schedule 3-A line 8).** **DONE 3e83c36b / (no UI change) - ANSWERED 2026-12-07: YES - block the return (non-overrideable) when the question is unanswered and part of those credits would be refunded.** When the citizen / national / qualified-alien question is unanswered and part of
  the EIC / ACTC / AOTC / adoption credit would be refunded, should the return be blocked until it is answered? (Today: figured as
  "Yes" with a non-blocking note.) [step37_25-33.md]
- **Q-D26-sch-3a-1 (line 32b, Schedule 3-A).** **DONE 43e0e490 / e8a7d07 - built from the IRS draft; re-check when the final is posted. ANSWERED 2026-12-07: YES - add a Schedule 3-A preview once the IRS publishes it.** Once the IRS publishes Schedule 3-A, add a Schedule 3-A tax-return preview?
  [step37_25-33.md]
- **Q-D26-2210-4 (line 38, Form 2210).** **DONE 0e9fe363 / 2801fa8 - ANSWERED 2026-12-07: YES - add Will you file this return and pay all the tax by January 31, 2027? to Refund and amount owed.** Add a Yes/No question "Will you file this return and pay all the tax by January 31, 2027?"
  to Refund and amount owed, so the January 15 installment carries no penalty when Yes? [step38_34-38.md]
- **Q-D26-2210-5 (line 38, Form 2210 Schedule AI).** **DONE cb7f5f13 / a5eb3f7 - ANSWERED 2026-12-07: YES - add per-period itemized deductions and net self-employment earnings (periods ending March 31, May 31, August 31, 2026) so Schedule AI is exact.** Add per-period itemized deductions and per-period net self-employment earnings
  (periods ending March 31, May 31 and August 31, 2026) so the annualized method is figured exactly? [step38_34-38.md]
- **Q-D26-4797-qof-1 (line 7a, Form 4797 / Form 8949; found building Q84).** **DONE 78a9f734 / db45e46 - ANSWERED 2026-12-07: YES - add Fund's EIN and Date invested so the two Form 8949 rows are made automatically.** A business-property owner who invests part of a sale's
  section 1231 gain in a qualified opportunity fund now gets the Form 4797 line 2 "QOF investment to Form 8949" (loss) row, but the
  election itself is two Form 8949 Part II rows the Instructions for Form 8949 require ("QOF INVESTMENT FROM FORM 4797", code O,
  +amount; and the fund's EIN, the date invested, code Z, -amount) - today an advisory tells the filer to type them on Capital
  gain/loss. Example: land gain 100,000, 30,000 invested -> line 2 (30,000) is printed; the two 30,000 Form 8949 rows are not. **Add
  "Fund's EIN" and "Date invested" to that Business property sales part so the two Form 8949 rows are made for you?** (Changes:
  Business property sales screen, Form 8949 preview; no tax amount changes - the two rows net to zero.)

- **Q-D26-982-biz (Form 982, found building Q-D26-1099c-1).** A Form 1099-C debt ticked to a business or farm leaves Schedule 1
  line 8c, so the Form 982 exclusion questions (insolvency, qualified real property business debt, qualified farm debt) no longer reach it.
  **Let the existing Form 982 questions apply to ticked business / farm debts too (no new fields)?** **DONE 535ab48b / (no UI change) - ANSWERED 2026-12-07: YES - apply the
  Form 982 exclusions to the ticked business / farm debt (Schedule C line 6 / Schedule F line 8 reduced by the excluded part).**

- **Q-D26-k1-3 (line 7a, Schedule K-1 (Form 1120-S) / (Form 1065); found doing deferred item 1F 100).** **DONE b57e2a2d / 507a4ad - ANSWERED 2026-12-07: YES (both parts) - add Stock basis before this year's payouts to the S corporation basis input, and Did you own this share for one year or less? to the partnership and S corporation basis inputs (on the personal input screen where the basis is entered, NOT on the K-1 statement form); the gain goes on Form 8949 Part I or Part II.** S corporation
  shareholders whose distributions (K-1 box 16 code D) are more than their stock basis: the excess is a capital gain (Shareholder's
  Instructions for Schedule K-1 (Form 1120-S) (2026) p. 15; Form 7203 line 8). The one basis the app asks for an S corporation is the
  stock and debt basis AFTER distributions (Form 7203 lines 10 + 21), so it can't see the excess. Example: stock basis 10,000 before
  distributions, 25,000 distributed -> 15,000 capital gain on Form 8949, today nothing. **Add "Stock basis before distributions (Form
  7203 line 6)" to the S corporation K-1 basis entry, so the excess becomes a Form 8949 Part II row?** And for both partnerships and S
  corporations: **add "Held the interest / stock one year or less?" so the gain can go on Part I (short-term)?** Today the partnership
  gain row is always long-term with an advisory. (Changes: the K-1 basis entry on Suspended passive losses / the S corporation K-1;
  Form 8949 and Schedule D values only.) [step28b_8-sch1-4to7.md]

- **Q-58-8582 (outstanding item 58, Form 8582).** Offer the 2026 choice to treat the self-employment tax deduction from a passive
  activity as a passive deduction? **DONE 82760c04 / ff116e7 - ANSWERED 2026-12-07: YES - one yes/no per passive activity on its input screen; the app works out
  the amount (i8582 2026); Form 8582 layout unchanged.** (Business income and Farm income rows; the passive partnership K-1 case is
  new question Q-58-8582-k1 below.)
- **Q-58-8582-k1 (Form 8582, found doing Q-58-8582).** **DONE fea27ea7 / 5d112b9 - ANSWERED 2026-12-07: YES - add the same yes/no for each passive partnership with K-1 (Form 1065) box 14 code A earnings, on the Suspended passive losses screen (not the K-1 statement).** The new choice "treat the deduction for half of the self-employment tax as a
  passive deduction" is now asked for a business (Schedule C) or farm (Schedule F) you did not materially participate in. It can also
  apply to a partnership you are a general partner in but don't materially participate in: its Schedule K-1 (Form 1065) box 14 code A
  self-employment earnings are passive. Who it affects: a non-active general partner with passive losses from other activities.
  Example: box 14 code A 40,000 -> about 2,826 of the Schedule 1 line 15 deduction comes from that partnership; Yes lowers the passive
  income left for other passive losses by that much. The K-1 is a statement screen (no new boxes there), so the question would go on
  Suspended passive losses, one yes/no per passive partnership K-1. **Add "Treat the deduction for half of the self-employment tax from
  this partnership as a passive deduction?" per passive partnership on Suspended passive losses?** (Changes: Suspended passive losses
  screen; Schedule 1 line 3 / Form 8582 amounts only, no form layout change.)
- **Q-60-layouts (outstanding items 60 / 61).** Form 4868 boxes on the 2025 layout (values one row off); Forms 1040-SR / 1040-SS missing
  the HOH / QSS checkboxes and 1040-SS drawing Single / MFJ twice. **DONE (already in ui 701f7db, 2026-12-05; verified 2026-12-08, no change needed) / no backend change - ANSWERED 2026-12-07: YES - change these previews' layout ONLY to match
  the official 2026 IRS forms exactly (owner exception to the no-layout-change rule, limited to these three previews).**
- **Q-2B-1-2210-965 (section 2B item 1, Form 2210 line 8).** **DONE d4d70e1a / d917854 - ANSWERED 2026-12-07: YES - add "Section 965 tax included in last year's
  tax" to Refund and amount owed and leave it out of the prior-year tax for the 110% / 100% test.**
- **Q-D26-2210-6 (line 38, Form 2210 Schedule AI; found doing deferred item 1F 113).** **DONE e477953b / 84610ca - ANSWERED 2026-12-07: YES - add Date of the farmland sale next to the Form 1062 election on the Line 16 tax screen; the section 1062 cut comes off every Schedule AI column that includes the sale.** Who it affects: a filer who made the 2026
  farmland installment election (Form 1062) AND uses the annualized income method on Form 2210. The Form 2210 instructions (line 14)
  say to take 75% of the Form 1062 tax off the Schedule AI tax only for the periods whose income includes the farmland sale - e.g. a
  sale on April 20 counts in columns (b), (c) and (d) (periods ending May 31, August 31, December 31), not (a). The app does not ask
  the sale date, so it now takes the 75% off column (d) only (the full year always includes the sale) - for an early-year sale the
  columns (a)-(c) installments, and so the penalty, can be too high. Example: Form 1062 tax 8,000 -> 6,000 off each column that
  includes the sale; a sale in March lowers all four columns, today only column (d). **Add "Date of the farmland sale" next to the
  section 1062 election on the Line 16 tax screen ("Farmland sold to a farmer (Form 1062)"), so the 75% comes off every Schedule AI
  column that includes it?** (Changes: one date on the Line 16 tax input screen; Form 2210 Schedule AI values only, no layout change.)

- **Q-61-5695 (item 61).** Form 5695 attached statement on the 2025 layout. **DONE no be / no ui change - ANSWERED 2026-12-07: YES - rebuild it to match the 2026
  Form 5695 (4 carryforward lines); layout change only to copy the official form.** Checked 2026-12-07: the Form 5695 preview already
  is the 2026 form (four lines; every box within 0.01pt of the docs/IRS-Forms/2026/f5695.pdf widgets, ui 4f029f0 / 701f7db) and the old
  attached statement was retired on 2026-12-05 - the 2026 i5695 is one page and asks for no statement (the 2026 credit is only the
  carryforward), so there is nothing left to rebuild.
- **Q-61-schr-l37 (item 61).** Schedule R extra box part2_line2_spouse_first_names; Form 1040 line 37 box taller than printed.
  **DONE no be / e395bf2 - ANSWERED 2026-12-07: YES - remove the extra box and resize line 37 to match the 2026 IRS forms exactly (no value changes).**
  Schedule R: no box drawn; the spouse first names (i1040sr 2026: "in the space above the box on line 2") print as plain text there.
  Form 1040 line 37: already the 2026 box (ui 223ed93) - screenshot-compared with the IRS PDF, nothing to change.
- **Q-48-pmi (item 48).** **DONE 833f452c / 8782d6b - ANSWERED 2026-12-07: YES - add "Mortgage insurance premiums not on a Form 1098" to the mortgage input
  screen; deductible with mortgage interest per the 2026 rules; Schedule A layout unchanged.**
- **Q-60-address (item 60).** **DONE b09063a5 / b976aa1 - ANSWERED 2026-12-07: YES - retire the old combined statement address fields: read the 2026 split
  fields first, stop writing the combined ones; old data still shows; no statement layout change.**

#### 2A-3. Questions from the overnight 2026 review (2026-12-07 night) - details in `lines_2026/_findings/review26_*.md`

- **Q-R26-year (year box at the top).** **DONE - / 2e68142 - ANSWERED 2026-12-08: yes - the year box shows only 2026 (top bar only; old data stays saved).** The year box at the top of the app still offers 2023, 2024, 2025 and 2027, and on sign-in it
  reopens the last year the person used - for anyone who used the app before December 2, that is 2025, and their 2025 data is then
  figured with 2026 rules. (Fixed tonight without asking: the app now only reopens 2026.) **Should the year box show only 2026?**
  (Changes the top bar only; old years' data stays in the database.)
- **Q-R26-1098vli (car loan interest statement).** **DONE 6f9de71a / 80d73a6 - ANSWERED 2026-12-08: yes - add a Form 1098-VLI statement screen that fills the Schedule 1-A car-loan row automatically, AND update the Select statements screen accordingly (offer Form 1098-VLI there). Download the IRS PDF first; screen must match the official form.** 2026 has a new IRS statement, Form 1098-VLI, that lenders send for car loan
  interest (the new car-loan deduction). The app has no screen for it; people type the interest on Additional deductions. **Add a
  Form 1098-VLI statement screen that fills the car-loan row automatically?** (Adds a new statement form; the IRS PDF must be
  downloaded first.)
- **Q-R26-guam-2210 (late-payment penalty, Guam tax).** **DONE 1d9fb9d3 / - - ANSWERED 2026-12-08: yes - treat Guam / CNMI tax (Form 5074, line 13z) like Virgin Islands tax: withholding on Forms 2210 / 2210-F.** For the late-payment penalty, Virgin Islands tax is counted as tax
  withheld (fixed tonight, the IRS says so). For Guam / Northern Mariana Islands tax (Form 5074) the IRS doesn't say. Counting it
  as withheld spreads it evenly over the year and usually lowers the penalty. **Treat Guam tax like Virgin Islands tax for the
  penalty?** (No screen or form change.)
- **Q-R26-educator-17k (teachers' extra costs on Schedule A).** **ANSWERED 2026-12-08: yes, once the 2026 Schedule A instructions are published - add the amount box to Income adjustments then; until then no change (park).** **DONE 2026-12-09 (be 1a790281 V737, ui 64b4059) - per the 2026 DRAFT Schedule A instructions: Income adjustments asks each person's "educator expenses that count only if you itemize" (no dollar limit); Schedule A line 17k = the part over the $350 Schedule 1 line 11 limit + that amount (draft example 500 + 100 -> 350 / 250).** Teachers can take $350 of classroom costs off income; for 2026 an
  itemizer can also deduct more "educator" costs on Schedule A, and the IRS says the Schedule A list is slightly different (for
  example a coach's equipment). The app only moves the part over $350. **Once the 2026 Schedule A instructions are out, add an
  amount "educator costs that only qualify for Schedule A" to Income adjustments?** Example: a coach who itemizes and spent $600 on
  team equipment gets nothing today. (Input screen only.)
- **Q-R26-8844 (empowerment zone credit).** **DONE e637deb1 / 8c8c6fb - ANSWERED 2026-12-08: stop the credit for 2026 wages; keep carryforwards and partnership / K-1 amounts.** Businesses in certain poor areas get a credit for local employees' wages. The IRS
  instructions say this program ran only through December 31, 2025, and nothing in the 2026 IRS papers extends it. The app still
  gives the credit on 2026 wages (example: $20,000 of wages gives a $3,000 credit). **Stop the credit for 2026 wages (keep
  carryforwards and partnership amounts), or keep it until the IRS publishes a 2026 Form 8844?** (No layout change.)
- **Q-R26-qof-old (opportunity fund gains from 2018-2025).** **DONE 3e522557 / 9800e8e - ANSWERED 2026-12-08: yes - add the list to Capital gain/loss (fund EIN, date invested, gain still deferred, short/long term); app adds the 2026 code Y inclusion less the 10% basis step-up after 5 years.** People who put a capital gain into an opportunity fund in 2018-2025
  delayed the tax; that delay ends December 31, 2026, so the gain is taxed on the 2026 return. The app never asks, so it is taxed only
  if the person types the row themselves. **Add a small list to the Capital gain/loss screen (fund's ID number, date invested, the
  gain still delayed, short or long term) so the app adds the 2026 income itself, less the 10% reduction after 5 years?** Example:
  $30,000 put in a fund in June 2021 means about $27,000 taxed in 2026. (Input screen; Form 8949 gets rows, layout unchanged.)
- **Q-R26-qof-value (opportunity fund worth less at the end of 2026).** **DONE 3e522557 / 9800e8e - ANSWERED 2026-12-08: yes - add the optional 'value of the fund share on December 31, 2026' box (Capital gain/loss and Business property sales); app uses the smaller amount.** Since tonight's fix (R26-income-1, be 2f87abfc), a gain put
  into an opportunity fund during 2026 is taxed on the 2026 return anyway (the delay ends December 31, 2026), and the app adds that
  income for each deferral itself. The law taxes less when the fund share is worth less than the gain put in on December 31, 2026
  (only the value, not the whole gain). Example: $40,000 of gain put in, the share worth $30,000 at year end - $30,000 is taxed, not
  $40,000. Today the person has to type that smaller row on Capital gain/loss. **Add an optional box "value of the fund share on
  December 31, 2026" next to the fund investment (Capital gain/loss and Business property sales) so the app uses the smaller
  amount?** (Input screens only; Form 8949 layout unchanged.)
- **Q-R26-medical-miles (medical driving rate).** **ANSWERED 2026-12-08: yes - split medical miles into January-June (20.5 cents) and July-December (23.5 cents) on Standard or itemized deductions and the Form 5329 medical exception, like moving miles.** **NOT DONE (batch L, 2026-12-08): no 2026 IRS text in our docs states the medical rate - docs/books/2026/i1040sca.pdf is still the 2025 edition ("21 cents a mile", p. 2) and the 2026 Instructions for Form 3903 give only the moving rate (20.5 / 23.5 cents); Pub. 502 (2026) and Notice 2026-10 are not in docs. Build it when the 2026 Schedule A instructions or Pub. 502 arrive.** Driving to the doctor is deductible at a rate per mile. The app uses 21 cents
  (2025). The 2026 IRS papers point to 20.5 cents before July 1 and 23.5 cents after June 30 (the same as moving). **Split the
  medical-miles box into January-June and July-December miles** (Standard or itemized deductions screen and the Form 5329 medical
  exception), as was done for moving miles? Until then the app keeps 21 cents. (Input screens only.)
- **Q-R26b-hh-3 (main home in the U.S. asked twice).** **DONE d436e9a3 / 3e5b8ca - ANSWERED 2026-12-08: yes - remove the question from the Earned income credit screen; use only the Address answer.** Low-paid workers without a child can get the earned income credit only if
  their home (and, on a joint return, the spouse's) was in the U.S. for more than half of 2026. The Address screen already asks this
  for each person, and since tonight it also ticks the new "2026 Residency" box on page 1 of Form 1040. The Earned income credit
  screen asks the same question a second time. Example: someone answers Yes on Address and No on the credit screen - Form 1040 says
  "lived in the U.S." while the credit is refused. (Tonight's fix R26b-hh-1: when the credit screen's answer is blank the Address
  answer is used, and when the two differ a note names both screens; the credit screen's answer still wins.) **Remove the question
  from the Earned income credit screen and use only the Address answer?** Recommended: yes. (Input screen: Earned income credit
  loses one question; no statement or tax-return form change.)
- **Q-R26b-hh-4 (Trump account for a newborn, Form 4547).** **DONE - / 74e8d4a (part a; part b waits for the IRS Form 4547) - ANSWERED 2026-12-08: (a) now - a Form 4547 Trump account reminder on the Dependent screen for a U.S.-citizen child born 2025-2028; (b) the Form 4547 tax-return form later, once the IRS form and instructions are in docs.** **DONE 2026-12-09 (part b: be 4dce277b, ui b011c1b + a15117a, migration V738)** Parents of a child born in 2025-2028 who is a U.S. citizen can open a
  government-seeded "Trump account" (a $1,000 deposit from the Treasury) by filing Form 4547 with their 2026 return or online. The
  app says nothing about it. Example: a couple whose baby was born in May 2026 would miss the $1,000. **Add (a) a reminder on the
  Dependent screen for such a child, or (b) a Form 4547 tax-return form filled from the dependent's name, SSN and date of birth?**
  Recommended: (a) now; (b) once the IRS Form 4547 and its instructions are in our docs folder (they are not yet). (Input screen:
  Dependent, a note only; option (b) adds a new tax-return form.)
- **Q-R26b-hh-4c (Form 4547 county box).** **ANSWERED 2026-12-09: add County - one optional County box on the Address screen and on the child's address on the Dependent screen; Form 4547 fills its county lines.** **DONE 2026-12-09 (be 832c265e, ui 11a9b26; migration V739)** Form 4547 (Trump Account Election(s)) asks for the county in Part I (the person making the election) and on line 5d (the child's address when it isn't yours). The app has no county question, so both stay blank on the form the app now prepares. Who: parents making the Trump account election for a child (Dependent screen). Example: Ann lives in Boston - should the form say "Suffolk"? Choice: (a) leave the county blank (today); (b) add a "County" box to the Address screen (Family Head / spouse) and to the child's address on the Dependent screen's Trump account section. Changes: Address screen, Dependent screen, Form 4547 preview. (From Q-R26b-hh-4 part b, 2026-12-09.)
- **Q-R26ah-sec-4 (sign-in strength).** **ANSWERED 2026-12-10: require both** - the server accepts only tokens from a password + text-message second step (`sign_in_second_factor`); the account screen updates the enrolled second-step phone when the phone changes. **DONE 2026-12-10 (00b14435)** (server side; the account-screen phone update and the new 403 code are UI work still to do). UI done (e7e2589). From `lines_2026/_findings/review26ah_sec.md` R26ah-sec-4.
- **Q-R26ah-sec-13 (one calculation at a time across server copies).** **ANSWERED 2026-12-10: lock in the database** - a Postgres advisory lock per account so the rule holds across up to 5 replicas. **DONE 2026-12-10 (3585d554)** R26ah-sec-13.
- **Q-R26ah-sec-6 (long household compute past 240 s).** **ANSWERED 2026-12-10: start, then check back** - compute runs in the background; the screen polls and shows the result when done. **DONE 2026-12-10 (be 024bd363 + e2e 2d8e34c4, ui 27c5632; migration V740 compute_job - backend restart needed)** R26ah-sec-6.
- **Q-R26ah-sec-2 (Firebase down).** **ANSWERED 2026-12-10: always refuse** - no serve-stale; keep the 503 'try again' (timeouts added in R26ah-sec-2).
- **Q-R26ah-fm-3 (Schedule A line 17a, gambling business on Schedule C).** **ANSWERED 2026-12-10: count them automatically** - the Schedule C gambling business the app already has counts in the line 17a limit and ticks the box; the question covers only winnings the app can't see. Example: 40,000 receipts, 12,000 losses, question blank -> 17a 10,800. R26ah-fm-3.
- **Q-R26ah-fm-5 (line 17k and leftover reimbursements).** **ANSWERED 2026-12-10: reduce** - reimbursements left after line 11 lower the itemize-only educator amount. Example 300 / 400 / 500 -> 17k 400. R26ah-fm-5.
- **Q-R26ah-ui-7 (refresh / close the tab with unsaved edits).** **ANSWERED 2026-12-10: show the browser's warning** - only when the open screen really has unsaved edits. R26ah-ui-7.
- **Q-R26ai-5 (profile request and the text-message sign-in).** **ANSWERED 2026-12-10: yes, for finished accounts** - only an account still setting up its phone may use /profiles/me without the text-message sign-in. `lines_2026/_findings/review26ai.md` R26ai-5. **DONE 2026-12-10 (0e70748d)**
- **Q-R26ai-11 (Compute return -> Leave with unsaved edits).** **ANSWERED 2026-12-10: keep edits on screen** - compute from saved data, keep the typing (today's behavior); no change. R26ai-11.
- **Q-R26ai-14 (joint 529, both spouses typed the same student's costs).** **ANSWERED 2026-12-10: each spouse separately** - today's behavior after dae49b13; no change. R26ai-14.
- **Q-R26b-pk-1 (rental property address on Schedule E).** **DONE 34c58cdd / 18d726c - ANSWERED 2026-12-08: (A) - add Apt., City, State and ZIP boxes to each rental property on Rental & royalty income; fill Schedule E line 1a's five boxes.** The 2026 Schedule E asks for each rental property's address in five
  separate boxes (number and street, apartment, city, state, ZIP), not one line. The Rental & royalty income screen has one "Address"
  box, and the app prints all of it in the street box, leaving city / state / ZIP empty. Example: "12 Oak St, Austin, TX 78701"
  lands under "Number and street". **Should we (A) add Apt., City, State and ZIP boxes to each rental property on the Rental &
  royalty income screen, or (B) keep the one box and let the app split it into the five boxes when it has the usual shape?**
  Recommended: (A) - typed boxes are always right; (B) can guess wrong on unusual addresses. Either way only the Schedule E
  display changes, not the tax. ((A) changes the Rental & royalty income input screen; (B) changes nothing on screen.)
- **Q-R26b-se-1 (capitalized business interest, Form 8990 line 2).** **DONE 5d955713 / 934a19e - ANSWERED 2026-12-08: yes - add 'Capitalizable business interest (Form 8990 line 2)' to the Business interest screen.** The 2026 business-interest form (Form 8990) has a new line 2
  for interest a business adds to the cost of something it builds or produces instead of deducting it. From 2026 that interest also
  uses up the yearly business-interest limit. It only matters for a very large business (average sales over $32 million a year, or a
  tax shelter) that capitalizes interest. Example: $100,000 of ordinary interest + $50,000 capitalized, limit $90,000 -> only $40,000
  is deductible, not $90,000 as the app figures today. **Add one amount box "Capitalizable business interest (Form 8990 line 2)" to
  the Business interest input screen?** Recommended: yes (the app already figures lines 32-35 from it; only the input is missing).
  (Input screen: Business interest gets one box; the Form 8990 tax-return form already has the line.)
- **Q-R26c-io-1 (gifts to charity on the foreign tax credit form, Form 1116 line 3b).** **DONE 51d4d49c / - - ANSWERED 2026-12-08: yes - count gifts to charity (Schedule A and line 12f) as Form 1116 line 3b deductions.** [review26c_international_other.md] Who:
  people who claim the foreign tax credit on Form 1116 and also give to charity - either the new 2026 charity deduction for people
  who don't itemize ($1,000, or $2,000 on a joint return, Form 1040 line 12f) or gifts listed on Schedule A. Form 1116 asks to spread
  "other deductions that don't relate to any income" between foreign and U.S. income (line 3b); today the app leaves charity out, so
  the foreign income looks a little bigger and the credit can be a little too high. Example: $20,000 of foreign dividends out of
  $100,000 total income and a $1,000 gift -> $200 of the gift should come off the foreign income, which lowers the credit by about
  $44. The 2026 Form 1116 instructions don't name either charity amount (they say "any other deductions that don't definitely relate
  to any specific type of income"), and IRS Publication 514 for 2026 is not in our docs folder yet. **Count gifts to charity (Schedule
  A and the new line 12f) as line 3b deductions on Form 1116?** Recommended: yes - a gift to charity relates to no income, which is
  exactly what line 3b describes. (Only the Form 1116 tax-return form's numbers change; no input screen or statement changes.)
- **Q-R26c-ret-1 (first minimum IRA withdrawal put off to April 1).** **DONE 82824c5a / 61ce584 - ANSWERED 2026-12-08: yes - add the deferred-first-RMD yes/no + amount to IRA income and Pension / annuity income, shown only to a person who turned 73 last year.** [review26c_retirement.md] Who: people who turned 73 in 2025
  (born in 1952) and took their first required minimum withdrawal for 2025 in January-March 2026, as the law allows. They must still
  take the 2026 withdrawal by December 31, 2026 - two withdrawals in one year. Today the app knows only the 2026 one and counts the
  early-2026 payment toward it, so a missed withdrawal goes unnoticed and its 25% penalty (Form 5329 Part IX) is never shown.
  Example: IRA worth $200,000 at the end of 2025; $7,170 taken in March 2026 for 2025 and nothing else; the 2026 minimum is $7,843.
  The app says "nothing short"; the IRS says about $7,000 is short and about $1,750 is owed. **Add to the IRA income screen (and the
  Pension withdrawals screen for employer plans), shown only to a person who turned 73 last year: "Did you put off last year's first
  minimum withdrawal into this year? How much was it?"** Recommended: yes. (Input screens: IRA income and Pension / annuity income
  each get one yes/no and one amount; the Form 5329 tax-return form's Part IX numbers change, its layout does not; no statement
  changes.)
- **Q-R26c-ret-2 (disaster withdrawals and the 10% early-withdrawal penalty).** **DONE 036513a1 / 550062f - ANSWERED 2026-12-08: yes - show the qualified disaster distribution box to everyone with an early IRA withdrawal and add it to Pension / annuity income; leave the 10% penalty off that part.** [review26c_retirement.md] Who: people under 59 1/2
  who took money from an IRA or a 401(k)-type plan after a federally declared disaster (a "qualified disaster recovery distribution",
  up to $22,000 per disaster). The law says no 10% penalty on it, but the payer still prints code 1 ("early, no known exception") on
  Form 1099-R, so the app charges the penalty. Today the only "disaster" box is on the IRA income screen and is shown only to people
  who have after-tax money in an IRA; the Pension screen has none. Example: $20,000 taken from an IRA after a declared hurricane ->
  the app adds a $2,000 penalty (Schedule 2 line 5) that is not owed. **Show "Part of your IRA withdrawals that is a qualified
  disaster distribution" to everyone with an early IRA withdrawal, and add the same box to the Pension withdrawals screen, so the
  penalty is left off that part?** The income itself stays taxed in full this year, as today (spreading it over 3 years on Form
  8915-F stays something the filer does on their own). Recommended: yes. (Input screens: IRA income - an existing box moves out of
  the after-tax block; Pension / annuity income - one new amount box. The Form 5329 tax-return form's numbers change, not its layout.)
- **Q-R26d-st-1 (mortgage insurance paid ahead at closing, Form 1098 box 5).** **DONE 300a6284 / a6a7d28 - ANSWERED 2026-12-08: yes - add 'Part of box 5 paid ahead for later years' to Standard or itemized deductions (VA / RHS fees not spread); take it off box 5 before Schedule A line 8d.** [review26d_stmt_1099.md] Who: people who itemize and
  whose lender put a one-time mortgage insurance payment made at closing (common on FHA loans - the upfront premium) into box 5 of
  Form 1098 together with the monthly premiums. The IRS says box 5 includes prepaid premiums (Instructions for Form 1098 (Rev.
  December 2026), box 5), and a prepaid premium is deducted over the years it covers, not all at once (same instructions, "Prepaid
  Mortgage Insurance"; a VA funding fee or Rural Housing Service guarantee fee is the exception - deducted in the year paid). Today
  the app deducts the whole box 5. Example: box 5 shows $6,750, of which $4,625 is the closing payment covering later years - only
  $2,125 belongs on the 2026 Schedule A line 8d, but the app puts $6,750 there. **May we add one question, "Part of box 5 paid ahead
  for later years", on the Standard or itemized deductions input screen next to the existing "Mortgage insurance premiums not on a
  Form 1098" box (one amount, help: VA / RHS fees are not spread), and take it off box 5 before Schedule A line 8d?** Recommended:
  yes. (Input screen: Standard or itemized deductions gets one amount box; the Form 1098 statement screen does not change; the
  Schedule A tax-return form's line 8d number changes, not its layout.)
- **Q-R26e-ui-5 (second Save click on the Form 8611 screen).** **DONE - / 73d2d63 - ANSWERED 2026-12-08: (a) yes - add the queued-save code to the Form 8611 screen (code only, no layout change). Owner permits this one Form 8611 edit.** [review26e_ui_diffs.md] Who: people who recapture a low-income
  housing credit (Form 8611, Recapture of Low-Income Housing Credit). The Save button at the bottom of every input screen now stays
  clickable while a save is still going, and a second click is saved right after the first. You asked us not to change the Form 8611
  screen, so it was left out - on that one screen a second click during a save is now silently ignored (before, the button was
  greyed out). Example: you type 1,200 on line 13, press Save, change it to 1,500 and press Save again within a second - the
  screen says "Saved" but the return keeps 1,200 until you save once more. **May we add the same three-line "save again right after"
  code to the Form 8611 screen?** (a) yes - nothing on the screen looks different, the second click is simply saved; (b) leave it as
  it is. Recommended: (a). (Input screen: Form 8611 code only, no layout change; no tax-return form or statement changes.)
- **Q-1062-add-1 (Form 1062 lines 2 and 10, found building Q-D26-1062-1).** **ANSWERED 2026-12-08: leave lines 2 and 10 blank for now - wait until the IRS says which Schedule 2 taxes count.** Who: farmers who make the section 1062 election (pay the
  tax on a farmland sale to a farmer in 4 yearly parts). Form 1062 line 2 asks for "additions to regular tax ... the taxes from
  Schedule 2", and line 10 asks for the same taxes figured again without the farmland gain. The instructions don't say which
  Schedule 2 taxes; the closest are Schedule 2 lines 1a-1y (for example paying back extra advance premium tax credit, which can grow
  with the gain). Today lines 2 and 10 are left blank, so only the line 16 tax counts. Example: 2,000 of premium tax credit paid back
  with the sale, 500 without it - counting them would defer 1,500 more (375 less due this year). **Should Schedule 2 lines 1a-1y go
  on line 2, refigured without the gain on line 10?** (a) yes; (b) leave lines 2 and 10 blank until the IRS explains them.
  Recommended: (b). (Changes the numbers on the Form 1062 tax-return form, Schedule 3 line 13e and Form 1040 line 24b; no input
  screen or layout change.)
- **Q-1062-sa-1 (Schedule A (Form 1062) inputs, found building Q-D26-1062-1).** **DONE cb3f7fe8 / d9154c8 - ANSWERED 2026-12-08: yes - add the Schedule A (Form 1062) inputs (K-1 entity name and EIN, description, sale type, lines 5 and 8, lines 9-12 sale price and basis) to Other tax items next to the farmland election; Schedule A (Form 1062) layout unchanged.** Who: the same farmers. Schedule A (Form 1062) asks
  for things the app has no box for: line A / B (the gain came on a partnership or S corporation Schedule K-1 - which form, the
  entity's EIN and name), line 1 (description of the land), line 2 (exchange / installment sale / sale), line 5 (is it US real
  property), line 8 (is a copy of the covenant attached), lines 9-12 (gross and net sales price, unadjusted and adjusted basis).
  Today those lines print blank; the date, the Yes answers on lines 4, 6, 7 and the line 13 gain are filled. Example: 400 acres
  sold for 1,200,000 (1,150,000 after fees), basis 300,000 -> lines 9-12 would show 1,200,000 / 1,150,000 / 300,000 / 300,000.
  **Add these questions to the "Farmland sold to a farmer (Form 1062)" part of Other tax items (and a No on line 5 or 8 stops the
  election, as Schedule A says)?** (a) yes; (b) leave them blank for the filer to complete on paper. Recommended: (a). (Input
  screen: Other tax items gets about ten more boxes; the Schedule A (Form 1062) tax-return form fills them; no layout change.)

- **Q-R26f-pv-2 (Form 4868 box 10, deadline put off by a disaster).** **DONE 6169e781 / 5078e1f (V711) - ANSWERED 2026-12-08: (a) yes - add the Yes / No disaster question to the Extension of time screen and tick Form 4868 box 10 when Yes.** [review26f_previews2.md] Who: people who ask for more time
  to file (Form 4868, Application for Automatic Extension of Time To File U.S. Individual Income Tax Return) and live or do
  business in an area hit by a state or federally declared disaster. The 2026 Form 4868 has a new box 10: "Check here if you
  were affected by a state or federally declared disaster". Example: a hurricane county where the IRS moved the April 15, 2027
  deadline to a later date - the filer ticks box 10 so the IRS applies the later date. Today the app never asks this, so box 10 on
  the Form 4868 preview is always empty (lines 1-8 are now filled from the computed extension). **Add one Yes / No question to the
  Extension of time screen ('Was your filing deadline postponed because of a state or federally declared disaster?') and tick
  box 10 on the Form 4868 preview when the answer is Yes?** (a) yes; (b) leave box 10 for the filer to tick on paper.
  Recommended: (a). (Input screen: Extension of time gets one Yes / No question; the Form 4868 tax-return form ticks its existing
  box 10; no tax amount and no layout change.)

- **Q-R26f-sc-5 (tips deduction on a dependent's own return).** **DONE b5d30950 / - - ANSWERED 2026-12-08: (a) - take a dependent's qualified tips straight from the W-2 (box 12 code TP when box 14b shows a listed tipped-occupation code); no new screen.** [review26f_status_combos.md] Who: a child or other dependent who
  files their own Form 1040 and earned tips at a job (Form W-2 (Wage and Tax Statement) box 12 code TP). The 2026 no-tax-on-tips
  deduction (Schedule 1-A, Additional Deductions, Part II) has no bar for someone who can be claimed as a dependent, but the
  dependent's tab has no Additional deductions screen, so the app never takes it there (overtime and the senior deduction already
  work). Example: a 17-year-old server, wages 20,000, box 12 code TP 6,000, box 14b a listed tipped-occupation code (102, wait
  staff) - today the child's taxable income is 3,900 and tax about $390; with the deduction it is 0 and tax 0. **How should the app
  take a dependent's tips?** (a) take them straight from the W-2: code TP amount, when box 14b shows a code on the IRS list (no
  new screen); (b) add the tips questions (and the $1,000 cash-gift line 12f) to the dependent's tab. Recommended: (a) - the 2026
  Instructions for Schedule 1-A say an employee's qualified tips "should be included in the amount of cash tips reported to you
  on Form W-2, box 12, with code TP", that only tips in a listed occupation (the box 14b Treasury Tipped Occupation Code) count, and
  that until final rules a listed occupation is treated as not a specified service business (Notice 2025-69) - so the W-2 alone
  carries what Part II line 4 needs. (a) does not add line 12f for a dependent (that would still need (b)). (Changes: the
  dependent's own Form 1040 line 13a and Schedule 1-A Part II; for (b) a new input section on the dependent's tab; no layout change.)
- **Q-R26f-sc-6 (cash gifts line 12f when your spouse itemizes on a separate return).** **DONE a7bcbea9 / 1d4e801 - ANSWERED 2026-12-08: (a) yes - bar line 12f when line 12b is checked (that filer itemizes); re-check when the 2026 Schedule A instructions / Pub. 526 are published.** [review26f_status_combos.md] Who: a
  married person filing separately whose spouse itemizes (Form 1040 line 12b checked), with no separate-returns pair in the app.
  Their standard deduction is $0, and the IRS says such a filer "should itemize"; the 2026 line 12f (up to $1,000 of cash gifts to
  charity) is for people who "elect not to itemize". The IRS text does not say whether a line 12b filer may take line 12f instead of
  itemizing. Example: AGI 100,000, the only deduction is 900 of cash gifts - today the app takes line 12e 0 and line 12f 900; the
  strict reading itemizes 400 (900 less the 0.5%-of-AGI floor of 500). **Should the app bar line 12f when line 12b is checked?**
  (a) yes - such a filer itemizes; (b) keep allowing line 12f. Recommended: (a) - line 12b makes the standard deduction zero
  because the spouse itemizes, and line 12f is a non-itemizer deduction; re-check when the 2026 Schedule A instructions / Pub. 526
  are published. (Changes Form 1040 lines 12e / 12f on that married-filing-separately return; no input screen or layout change.)

- **Q-R26g-dr-3 (taxable scholarship on a dependent's own return).** [review26g_dependent_return.md] **DONE 16b12210 / no UI change - ANSWERED 2026-12-08: work it out from the student's Form 1098-T entered on the parents' side (no new field on the dependent's tab); the taxable part (scholarship box 5 over qualified expenses box 1, as the IRS rule says) goes on the student's own Schedule 1 line 8r.** A student's room-and-board scholarship is taxable but the dependent's tab can't report it. Example: 22-year-old, $15,000 room-and-board scholarship + $4,000 wages -> about $291 tax, not $0.
- **Q-R26g-dr-4-5 (estimated payments and IRA deduction on a dependent's own return).** [review26g_dependent_return.md] **DONE 1a8b16b1 / 31ee2c8 (V712) - ANSWERED 2026-12-08: yes, add both - the Estimated tax payments screen and the IRA deduction questions from Income adjustments on the dependent's tab.** Examples: $1,500 paid -> owes $196, not $1,696; $3,000 IRA -> $0 tax, not $191.
- **Q-R26g-dr-6 (car loan interest on a dependent's own return).** [review26g_dependent_return.md] **DONE b29272bc / 7ac9921 (V712) - ANSWERED 2026-12-08: yes - add the car-loan part of Additional deductions (and Form 1098-VLI on the dependent's statements) to the dependent's tab.** Example: 19-year-old, $30,000 wages, $2,000 new-car loan interest -> $1,193, not $1,423.
- **Q-R26g-dr-7 (earned income credit for a dependent with a child of their own).** [review26g_dependent_return.md] **DONE 483b4468 / c11ca4b (V712) - ANSWERED 2026-12-08: build it - add "your own children" to the dependent's tab and figure the credit when the dependent is not anyone's qualifying child (i1040gi 2026 pp. 45-46).** Example: 26-year-old daughter (a qualifying relative of her parents), $5,000 earned, her own son -> about $1,700.
- **Q-R26g-dr-7b (a dependent's earned income credit waits on a citizenship question the dependent's tab doesn't ask).** **DONE 0571a672 / be7a5a3 - ANSWERED 2026-12-08: (b) - add one Yes / No to the Dependent screen for every dependent: U.S. citizen, U.S. national or qualified alien (Schedule 3-A line 8); the dependent's own return reads it.** [review26g_dependent_return.md, found while building Q-R26g-dr-7] Who: a dependent who files their own return and now gets the earned income credit with a child of their own. Since 2026, Schedule 3-A (Federal Public Benefit) pays the refunded part of the credit only to a U.S. citizen, U.S. national or qualified alien (Schedule 3-A line 8), and the app blocks the return until that is answered. The Family Head answers it on Identification, but the dependent's tab has no such question - the Dependent screen's "U.S. citizen, U.S. national or U.S. resident alien" answer is not the same (a resident alien is not always a qualified alien). Example: 26-year-old daughter, $5,000 earned, her son -> EIC $1,709, all of it refunded; today her return stops on "Answer that question on the Identification form", which she can't reach. **Add the question "Is <name> a U.S. citizen, U.S. national or qualified alien?" to the dependent's Own children screen (or the Dependent screen)?** (a) yes, on Own children (asked only when children are listed); (b) yes, on the Dependent screen; (c) treat the Dependent screen's "U.S. citizen, national or resident alien" as Yes. Recommended: (a). (Changes: one new Yes/No input on the dependent's tab; the dependent's Schedule 3-A line 8 and Form 1040 lines 32b / 32c; no layout change.)

- **Q-R26g-ms-3b (education credits on the spouse's head-of-household return).** [review26g_mfs_split.md] **DONE e2ca6a84 / 3d24840 - ANSWERED 2026-12-08: yes - the spouse's Education credits screen shows the full set of questions (Form 1098-T, student eligibility) on her own head-of-household return.** Example: her dependent, a college freshman -> up to $2,500 American opportunity credit on her return, not $0.
- **Q-R26g-ms-1 (carryovers after a 2025 joint return).** [review26g_mfs_split.md] **DONE 1b7645ec / eb89268 - ANSWERED 2026-12-08: yes, including divorce - hold the imported joint 2025 carryovers (charity, section 179, investment interest, foreign tax credit, business interest, at-risk, home office, general business credit, QBI loss, adoption / energy / mortgage interest credit carryforwards, etc.) when 2026 is married filing separately, Single or head of household after a joint 2025 return, with a note asking for the person's own share - the same pattern as the NOL / capital loss / Form 8859 imports.**
- **Q-R26h-tt-2 (Schedule 1-A tips / overtime rows after a Puerto Rico or American Samoa exclusion).** **DONE be ec3662a1 / ui - - ANSWERED 2026-12-08: (a) - show $6,000 (after the territory exclusion) on the employer row and line 5 so the printed Schedule 1-A lines add up.** [review26h_totals.md] Who: a bona fide resident of Puerto Rico or American Samoa who excludes part of their tips or overtime pay as territory income (the amount typed on Additional deductions). Only the tips / overtime you did not exclude count for the deduction (Pub. 570), and the app already figures the deduction on the smaller amount. But Schedule 1-A has no line for the excluded part, so the printed lines do not add up. Example: $10,000 of W-2 tips from one employer, $4,000 excluded as Puerto Rico income -> today the employer row (line 4a) and line 5 show $10,000, while line 8 ("Add lines 5 and 7") and the deduction show $6,000. Overtime is the same (lines 16a-16e / 17 vs line 20). **Should the employer row and line 5 (and the overtime rows and line 17) show the amount after the exclusion ($6,000)?** (a) yes - show $6,000 on the row and line 5, so the printed lines add up; (b) no - keep the W-2 amount ($10,000) on the row and line 5 and add a note that line 8 is after the exclusion. Recommended: (a) - the IRS texts say only tips not excluded qualify and give no line for the excluded part, and (a) keeps the form's own arithmetic (5 + 7 = 8, 17 + 19 = 20). With more than one employer the excluded amount would be taken off the employee rows first, then the business rows. (Changes: the Schedule 1-A tax-return preview only - rows 4a-4e / 16a-16e and lines 5, 7, 17, 19; the deduction is the same; no input screen changes; no layout change.)

- **Q-R26h-va-1 (qualifying surviving spouse - paid over half the cost of the home).** [review26h_validations.md] **DONE be 3a1e3fe2 / ui a282199 - ANSWERED 2026-12-08: yes - when qualifying surviving spouse is chosen, the Filing status screen asks "Did you pay more than half the cost of keeping up your home?" (as for head of household) and blocks that status on a No.**
- **Q-R26h-up-1 (uploading Form 1098-VLI / 499R-2 / W-2PR).** [review26h_upload_2026.md] **DONE a50c1933 / - - ANSWERED 2026-12-08: teach the upload to read the Form 1098-VLI boxes 1-7 (general document reader / field-mappings.json); test with a sample built from the official 2026 PDF.** Today every upload on that screen fails with "Document extraction is not supported".

- **Q-R26i-pdf-3 (a fifth and later dependent on Form 1040).** **DONE - / 15b3044 - ANSWERED 2026-12-08: yes - add the 'Form 1040 (2026) - Dependents (continued)' page after page 2 (preview and Save as PDF) listing dependent 5 onward.** [review26i_pdf_export.md] Who: a family claiming five or more
  dependents. Form 1040 has four dependent rows. Today the app ticks "more than four dependents" but prints dependent 5 onward
  nowhere - not in the Form 1040 preview, not in Save as PDF - although Schedule 8812 line 4 counts them. Example: five children
  -> rows 1-4 filled, the box ticked, the fifth child (name, SSN, relationship, months, child tax credit / other dependents credit
  boxes) missing. **Shall we add a "Form 1040 (2026) - Dependents (continued)" page after Form 1040 page 2 (preview and Save as
  PDF) listing dependent 5 onward with the same columns, plus your name and SSN at the top?** Recommended: yes - the 2026
  Instructions for Form 1040 (i1040gi p. 20) require it: "If you have more than four dependents, check the box under Dependents on
  page 1 of Form 1040 or 1040-SR and include a statement showing the information requested in the Dependents section." (Changes:
  one added statement page on the Form 1040 preview / PDF, same pattern as the Form 4137 continuation page; no input screen.)
- **Q-R26i-pdf-4 (Form 8863 page 2 for each student).** **DONE - / 3c43f3e - ANSWERED 2026-12-08: yes - one Form 8863 page 2 (Part III) per student on the preview and PDF.** [review26i_pdf_export.md] Who: parents claiming an education credit
  for two or more students. Form 8863 page 2 (Part III) is filled for one student. Today the app prints page 2 for the first
  student only, while line 1 / line 10 add up all students. Example: two students, each with a $1,000 American opportunity credit
  on line 30 -> line 1 shows 2,000, the only page 2 shows student A; student B (name, SSN, school, Form 1098-T answers, lines
  23-31) is missing. **Shall the Form 8863 preview and its PDF show one page 2 per student (student A, student B ...)?**
  Recommended: yes - the 2026 Form 8863 says on page 1 "Complete a separate Part III on page 2 for each student for whom you're
  claiming either credit" and on page 2 "Use additional copies of page 2 as needed for each student." (Changes: extra page 2s
  on the Form 8863 preview / PDF; no input screen.)
- **Q-R26i-pdf-5 (Schedule E with four or more rental / royalty properties).** **DONE 4bb933d4 / c307efd - ANSWERED 2026-12-08: yes - an extra Schedule E page 1 for every further three properties (D-F, G-I ...), lines 23a-26 on the first Schedule E only.** [review26i_pdf_export.md] Who: a landlord with
  four or more rental or royalty properties. Schedule E page 1 has three columns (A, B, C). Today property D onward is counted in
  the totals (lines 23a-26) but printed nowhere. Example: four rentals with $10,000 rent each -> line 23a 40,000, columns A-C show
  30,000; property D (address, type, days, lines 3-22) is missing. **Shall the Schedule E preview and PDF add an extra page 1 for
  every further three properties (D-F, G-I ...), with lines 23a-26 filled on the first Schedule E only?** Recommended: yes - the
  2026 Instructions for Schedule E (i1040se p. 5, draft) say: "If you have more than three rental real estate or royalty
  properties, complete and attach as many Schedules E as you need to list them. But answer lines A and B and fill in lines 23a
  through 26 on only one Schedule E." (Changes: extra Schedule E page 1s on the preview / PDF; the backend sends the extra
  columns; no input screen.)
- **Q-R26i-pdf-6 (Form 2441 with four or more care providers or children in care).** **DONE c0641b12 / 7bffcb6 - ANSWERED 2026-12-08: yes - a 'Form 2441 (2026) - continuation' statement page listing providers 4+ and qualifying persons 4+, with name and SSN.** [review26i_pdf_export.md] Who: a family
  paying four or more care providers, or with four or more qualifying persons. Form 2441 line 1 and line 2 have three rows each.
  Today the app ticks the "more than 3" box but prints the fourth one nowhere. Example: four children in day care -> line 2 rows
  1-3, the box ticked, child 4 (name, SSN, expenses) missing. **Shall the Form 2441 preview and PDF add a "Form 2441 (2026) -
  continuation" statement page listing providers 4+ (name, address, identifying number, amount paid) and persons 4+ (columns
  (a)-(d)), with your name and SSN at the top?** Recommended: yes - the 2026 Instructions for Form 2441 (i2441 p. 3) require it:
  "If you have more than three care providers, check the box at the top of Part I and attach a statement to your return with the
  required information. Be sure to put your name and social security number (SSN) on the statement", and the same for "more than
  three qualifying persons" on line 2. (Changes: one added statement page on the Form 2441 preview / PDF; no input screen.)

- **Q-R26j-re-3 (blank "paid by" when the Family Head files head of household while married and living apart).** [review26j_reachability.md] **DONE 7ab838c1 / 2d8c7b5 - ANSWERED 2026-12-08: keep 50/50 for a blank; show the existing "who paid it" question on that household (no decision needed for showing it).**
- **Q-R26j-re-7 (Trump account excess on the child's own return).** [review26j_reachability.md] **DONE a8c3f022 / 9ace9d3 - ANSWERED 2026-12-08: yes - add a Trump account part to the dependent's tab (excess put in, excess taken out, year-end value) and file the child's own Form 5329 Parts X / XI on the dependent's own return.**

- **Q-R26k-sd-2 (sharing a bill unevenly on separate returns).** **ANSWERED 2026-12-08: yes - add a Family Head share % box next to Who paid it on the Deductions (Schedule A) screen, shown only when both is picked; blank stays 50%; each separate return deducts that share.** **DONE e0d5f45c (be, V716) / 8e66526 (ui) -** [review26k_scenarios_d.md] Who: a married couple filing separate returns (or each filing as head of household) who paid a shared bill, such as mortgage interest or property tax, in unequal parts. Today the Deductions (Schedule A) screen's "Who paid it" offers only the Family Head, the spouse, or both, and "both" always splits 50/50. Example: of $20,000 mortgage interest the husband paid $12,000 and the wife $8,000 - each return should deduct what that person paid, but the app gives $10,000 each (his tax $4,531 instead of $4,291; hers $3,115 instead of $3,355). **Add a "Family Head's share %" box next to "Who paid it", shown only when "both" is picked (blank stays 50%)?** Recommended: yes - the IRS rule is that each spouse deducts what they actually paid. (Input screen: Deductions (Schedule A) gets one percentage box; no tax-return form layout change.)

- **Q-R26k-sf-2 (partner's half-SE-tax deduction and the 20% business-income deduction).** [review26k_scenarios_f.md] **DONE 01cfef4b / - - ANSWERED 2026-12-08: yes - subtract only the share of the half-SE-tax deduction that comes from the business profit (K-1 box 1), not the part from guaranteed payments (Reg. 1.199A-3 proportional rule).** Example: box 1 120,000, guaranteed payments 30,000, half SE tax 10,597 -> QBI 111,522, deduction 22,304 (was 21,881).
- **Q-R26k-cy1-1 (child care credit for last year's bills, when BOTH spouses claimed it on separate returns last year).** **ANSWERED 2026-12-09: yes, per person - the Child care screen asks whose 2025 bill was paid; each uses their own 2025 Form 2441 worksheet; added on Form 2441 line 9b.** **DONE 2026-12-09 (be 4195c264 (V732 after renumbering), ui bd3de3c - Child care: "Whose 2025 care bill was it?" (Family Head / Spouse) on a joint return; PriorYearCarryFill.form2441Source picks that person's own 2025 return; test Form2441WorksheetAWhoseBillTest (hers -> line 9b 0, his -> 162). Narrowest reading: one prior-year amount and one answer - a household that paid BOTH spouses' 2025 bills would need a second amount (not added))** **DONE 2026-12-09 follow-up (be fd152c18, ui 14e14d3, V735): the "whose bill" question is replaced by a second amount - on a joint return the Child care screen takes the Family Head's 2025 bill paid in 2026 (the existing field) and the spouse's, with the spouse's own 2025 Form 2441 figures; Worksheet A runs once per person (Form2441WorksheetA) and the two are added on line 9b; the prior-year fill reads each person's own separate return. Test Form2441WorksheetAWhoseBillTest: his $1,000 / hers $3,000, $200 of his + $600 of hers paid -> 54 + 0 = 54 (her line 6 $2,000 -> 54 + 270 = 324). With one joint 2025 return the whole amount goes in the first box.** [review26k_carry_to_2027.md, cy-1b] Who: a couple who filed two separate returns last year (for example both as head of household, each with a child) and BOTH claimed the child and dependent care credit, then file jointly this year and pay some of last year's child care bills this year. The IRS worksheet for "last year's expenses paid this year" (Instructions for Form 2441, Worksheet A) asks for "your 2025 Form 2441" lines 3 and 6 and last year's income, but says nothing about having two Forms 2441. Example: his 2025 Form 2441 line 3 $1,000, hers $3,000, and $600 of her 2025 daycare bill paid in January 2026: the app fills the worksheet from HIS form only. When only one of them claimed the credit the app now uses that one's form (no question there). **Should the worksheet use, for each person, their own 2025 Form 2441 (two worksheets, the credit added on Form 2441 line 9b)?** Recommended: yes - each bill belongs to the person who claimed that child's care last year. (Changes: the tax-return Form 2441 line 9b; the Child care input screen would need to say whose bill was paid; no new form.)
- **Q-R26l-si-1 (selling your main home after claiming home-office or rental depreciation on it).** **ANSWERED 2026-12-09: yes - add 'Depreciation claimed after May 6, 1997 (home office or rental use)' to each home sale on Capital gain/loss; taxed as unrecaptured section 1250 gain.** **DONE 2026-12-09 (be 982bf2c1 (V733 after renumbering), ui 7ffc850 - HomeSaleDepreciation: basis lowered, min(depreciation, gain) not excluded, Schedule D line 19; test Review26lScenarioITest I2 (8949 (e) 288,000 (g) (220,000) (h) 12,000; line 19 12,000; tax 20,414))** [review26l_scenarios_i.md] Who:
  people who sell their main home and, in earlier years, claimed depreciation on part of it - a home office (Form 8829) or a time
  when it (or a room) was rented out. The tax law lets most of the home-sale gain go untaxed, but NOT the part equal to the
  depreciation claimed after May 6, 1997 - that part is taxed (at most 25%) (Instructions for Form 4797 p.3-4, "you cannot exclude
  gain to the extent of that depreciation"; Schedule D instructions, Unrecaptured Section 1250 Gain Worksheet line 12). Example:
  $12,000 of home-office depreciation and a $202,000 gain on the sale - $12,000 should be taxable (Schedule D line 19 12,000, about
  $2,844 more tax at a $120,000 salary); today the app taxes $0, and there is no place on the Capital gain/loss screen to say the
  home was depreciated. **Add a "Depreciation claimed after May 6, 1997 (home office or rental use)" amount to each home sale on the
  Capital gain/loss screen?** Recommended: yes - it is the IRS rule, and only filers who type an amount are affected. (Changes: the
  Capital gain/loss input screen gets one amount per home sale; the tax-return Form 8949 row (basis, column (g) exclusion, column
  (h) gain) and Schedule D line 19 then show it - existing boxes, no layout change; no statement changes.)
- **Q-R26k-cy1-2 (prior-year minimum tax credit, when BOTH spouses paid AMT on separate returns last year).** **ANSWERED 2026-12-09: yes - figure Form 8801 Part I once per spouse from each one's 2025 Form 6251 and add the two credits.** **DONE 2026-12-09 (be 9d2e9d01 - Form8801PriorYearLines.withSecond / addSecond: the other spouse's Part I figured on its own and added line by line; test Form8801TwoSpousesTest (4,000 + 2,500 = 6,500))** [review26k_carry_to_2027.md, cy-1b] Who: a couple who filed separate returns last year, both paying alternative minimum tax, and now file jointly. Form 8801 Part I refigures last year's AMT using last year's Form 6251 lines; the IRS instructions don't say how to do that from two separate returns. Example: his 2025 AMT $4,000, hers $2,500: the app fills Form 8801 lines 1, 2, 14 and 16 from HIS Form 6251 only, so her $2,500 never becomes a credit (the carryforward on line 26 is already added from both). When only one of them paid AMT the app now uses that one's return (no question there). **Should the app figure Part I once per spouse (each with their own 2025 Form 6251 and married-filing-separately amounts) and add the two credits on the joint Form 8801?** Recommended: yes - each credit comes from that person's own AMT. (Changes: the tax-return Form 8801 lines 1-25; no input screen change.)
- **Q-R26l-sj-f1 (a repayment or an education refund that belongs to one spouse, when the household switches between joint and separate returns).** **ANSWERED 2026-12-09: (1) yes - add 'Whose income was repaid: Family Head / Spouse' to the claim-of-right repayment; (2) the whole education recapture goes on the return of the person who now gets the Form 1098-T.** **DONE 2026-12-09 (be 92a4ae8e, ui 01c5420 - (1) "Whose income was repaid" V729; (2) separate return after a joint year takes the joint ECR record, only the return with the Form 1098-T reports it).** [review26l_scenarios_j.md, sj-f1] Who:
  couples who filed separate returns last year and joint this year (or the other way round) and this year (a) repay income under a
  claim of right (Pub. 525, over $3,000), or (b) get a Form 1098-T box 4 refund for tuition a credit was claimed on last year. The IRS
  refigures "your tax for the earlier year" / "your education credit" on the return that had the income or the credit, but the
  instructions don't say how to split a JOINT return's figure when the couple now files separately, and the claim-of-right screen
  doesn't say whose income was repaid. Today: (a) joint after two separate - the app no longer fills last year's taxable income (it
  used to take the Family Head's even when the income was the spouse's), so the filer types it; (b) separate after joint - no
  automatic education recapture is figured on either separate return (the filer types it on Other tax items). Example: his 2025
  separate taxable income $40,000, hers $90,000; she repays $5,000 of 2025 income in 2026 on a joint return - the refigure must use
  her $90,000 (and her 2025 status), not his. **(1) Add a "Whose income was repaid: Family Head / Spouse" choice to the claim-of-right
  repayment on Standard or itemized deductions, so the app fills that person's last-year figures?** Recommended: yes. **(2) On
  separate returns after a joint year, put the whole education recapture on the return of the person who now gets the Form 1098-T
  (the student's parent who claims the student)?** Recommended: yes - the refund follows the student. (Changes: one choice on the
  Standard or itemized deductions input screen; no tax-return form or statement layout change.)
- **IRS text applied 2026-12-10 (430d68f4)**: the released child is now off the Form 1040 Dependents section (and the tax family / education students) and named on the HOH line; HOH / EIC / Form 2441 keep it - R26ah-tx-6. **Q-R26m-sl-1 (a divorced or separated parent whose child lives with her, and who signed the child tax credit over to the other parent).** **ANSWERED 2026-12-09: yes - Yes/No on the Dependent screen 'Did you sign Form 8332 releasing this child to the other parent?'; Yes removes CTC/ODC for that child, HOH/EIC stay.** **DONE 2026-12-09 (be aaa69089 (V734 after renumbering), ui afcb7f8 - Dependent screen asks it for a parent's child who lived with you 7+ months; DependentQualification.releasedByMe -> no CTC / ODC, child stays (HOH, EIC); tests Review26mScenarioLTest L2a (line 19 0, refund 2,029), DependentReleasedToOtherParentTest, UI dependent-released-to-other-parent.spec)** [review26m_scenarios_l.md, sl-1] Who:
  a custodial parent (the child lives with her more than half the year) who signed Form 8332 (Release/Revocation of Release of Claim
  to Exemption for Child by Custodial Parent) so the other parent can claim the child for the child tax credit. The IRS rule
  (Instructions for Form 1040 2026, Children of divorced or separated parents): only the other parent then gets the child tax credit
  or the credit for other dependents for that child; she still counts the child for head of household and the earned income credit.
  Today, if she lists the child on our Dependents screen (the natural thing to do), the app still gives her the $2,200 child tax
  credit - both parents end up claiming it, and the IRS will take one back with a notice. Example: Dana, child lives with her all
  year, she signed the release: her refund shows $4,229 instead of $2,029. **(a) Add a yes/no question on the Dependents screen,
  "You released your claim to this child to the other parent for 2026 (Form 8332)" - Yes: no child tax credit / credit for other
  dependents for her for that child, but the child still counts for head of household and the earned income credit; or (b) only
  add a note telling her not to list the child and to name the child on the Filing status screen (and the earned income credit
  screen) instead?** Recommended: (a) - it matches how people enter a child who lives with them, and the app can then do the rest.
  (Changes: (a) the Dependents input screen gets one yes/no question; the tax-return Form 1040 Dependents row (7) child tax credit
  box and Schedule 8812 then leave that child out - existing boxes, no layout change; no statement changes. (b) help text only.)
- **Q-R26n-sn-2 (married couple filing separate returns; the mortgage statement is in one spouse's name but both paid it).** **ANSWERED 2026-12-09: follow 'Who paid' for Form 1098 interest on separate returns (Both / blank = 50/50).** **DONE 2026-12-09 (be 3ae3fbf0, ad615d82, 505d01f9 - separate-return legs share the household Forms 1098 by "Who paid" (box 1 / 5 / 2 by the interest answer, box 6 by the points answer); a blank-borrower 1098 stays the Family Head's (R26g-ms-5); test Review26nScenarioNTest N6 (12,000 / 12,000; Hal 10,338, Ida 4,675) + N6c)** [review26n_scenarios_n.md, sn-2] Who: a
  married couple filing separately who both itemize, where the Form 1098 (Mortgage Interest Statement) names only one of them as the
  borrower but the mortgage was paid from their joint account. Today the app puts ALL the Form 1098 interest on the named borrower's
  return and none on the other spouse's, even though the "Who paid - separate returns" question on the Standard or itemized
  deductions screen says that when you both paid (or leave it blank) the amount is split 50/50 - and a mortgage amount TYPED on that
  screen is split 50/50. The IRS rule (2026 Form 1098, borrower copy): "Each borrower is entitled to deduct only the amount each
  borrower paid" - each spouse deducts what they actually paid. Example: Ida's Form 1098 shows $24,000; they paid it from the joint
  account and left "Who paid" at "Both of us". Today Ida deducts $24,000 and Hal $0, so Hal pays about $2,640 more tax (Ida about
  $1,440 less). **(a) Follow the "Who paid" answer for the Form 1098 too (default 50/50 -> $12,000 on each return); or (b) keep the
  whole Form 1098 on the named borrower's return and change the "Who paid" text to say a Form 1098 goes to the borrower named on it
  unless the amount is typed?** Recommended: (a) - the IRS rule is that each spouse deducts what they actually paid. (Changes: (a)
  the compute of Schedule A line 8a (and 8d / mortgage insurance) on separate returns - existing boxes, no layout change, no new
  input field; (b) only the "Who paid - separate returns" help text on the Standard or itemized deductions input screen. No
  statement changes either way.)
- **Q-R26o-az-3 (limits on reading uploaded documents).** **ANSWERED 2026-12-09: (a) 50 document readings a day and 300 a month per account, free or paid.** **DONE 2026-12-09 (be 4efcaa63 - 50 readings a day / 300 a month (last 24 hours / 30 days), counted per upload sent to Azure, on the prior-year Form 1040 and statement uploads)** [review26o_authz.md, az-3] Who: anyone who uploads last year's Form 1040
  (Personal > Last year's Form 1040) or a statement photo / PDF (the "read it for me" button on a statement screen). Each upload is
  sent to Microsoft Azure Document Intelligence, which the app pays for per page. Today any signed-in account - including one that
  has not paid - can do this as often as it likes. Example: a script with one new free account uploads 5,000 pages in a day; the
  app pays for all 5,000. (The separate risk of one huge image crashing the app was fixed tonight without asking, be 9a615f5b: an
  image larger than 50 megapixels is refused before it is opened.) **(a) Allow each account up to 50 document readings a day and
  300 a month, free or paid; (b) the same limits, but only accounts that have paid (an access code) may use document reading at
  all - free accounts type their figures; (c) no limit.** Recommended: (a) - a real household rarely needs more than 20-30 pages,
  and keeping reading free helps people try the app. (Changes: no input screen or form changes; over the limit the upload shows
  "You have reached today's limit for reading documents - you can still type the figures.")
- **Q-R26o-az-4 (free preview of the tax result).** **ANSWERED 2026-12-09: (a) keep both free as a preview.** **DONE 2026-12-09 (no change)** [review26o_authz.md, az-4] Who: accounts that have not paid. The paid-access
  check runs only on "Compute return". Two other places run the full calculation without it: the joint-vs-separate comparison
  (which returns the total tax for a joint return and for each spouse filing separately, and the savings) and the list of blocking
  questions shown before computing. Example: a free account on the Filing status screen asks "joint or separate?" and sees "Joint:
  $8,412 total tax; separate: $9,950 - joint saves $1,538" - the main paid answer. **(a) Keep both free as a preview; (b) keep the
  blocking-questions list free, but the comparison shows totals only after paying (free accounts see "joint saves money" / "separate
  saves money" without the dollar figures); (c) both require paid access.** Recommended: (b) - the questions list helps people
  finish their data entry, and the recommendation alone still helps, while the dollar totals are the paid result. (Changes: the
  joint-vs-separate result on the Filing status screen; no tax-return form or statement changes.)
- **Q-R26o-az-5 (second sign-in step enforced by the server).** **ANSWERED 2026-12-09: (a) the server requires a verified email and the text-message step for every account (except finishing sign-up).** **DONE 2026-12-09 (be 062b4375 - VerifiedAccountFilter: verified email + enrolled phone factor read from the Firebase account; /profiles/me exempt; e2e shared account checked (verified + phone factor))** [review26o_authz.md, az-5] Who: every account. The app makes people
  verify their email and set up a text-message (SMS) code as a second sign-in step, but only the web pages check this; the server
  accepts any valid sign-in with just the password. Someone who calls the server directly can skip the text-message step, and a
  staff (admin) account without the second step set up would be open to anyone with its password. Example: a script signs up 200
  accounts with made-up email addresses and never verifies a phone. **(a) The server refuses every request (except finishing
  sign-up) from an account without a verified email and the text-message step; (b) the server requires both only for staff
  (admin) pages, filers stay as today; (c) no change.** Recommended: (a) - it is what the web pages already require of every
  real user, so honest users notice nothing. (Changes: no screens or forms; existing accounts that never finished the text-message
  step would be sent to finish it, which the sign-in pages already do.)
- **Q-R26o-az-10 (old "support" staff role).** **ANSWERED 2026-12-09: (b) keep the 'support' role.** **DONE 2026-12-09 (no change)** [review26o_authz.md, az-10] Who: staff accounts. The old role name "support" still
  gives full admin powers (set roles, give paid access, disable accounts, export access codes); all such roles were renamed to
  "admin" in an earlier update (V131). Example: if anyone ever adds the role "support" by hand in the database, that person becomes
  a full admin without anyone noticing. **(a) Remove the old "support" name so only "admin" counts (after checking no account still
  has it); (b) keep it.** Recommended: (a). (Changes: none for users; the admin pages work the same for "admin" accounts.)
- **Q-R26p-sr-1 (a professional gambler who also has a Form W-2G from a hobby win).** **ANSWERED 2026-12-09: ask on Business income (no new statement box): the gambling business row asks 'Which Forms W-2G are from this business?' (pick from the list); unpicked W-2Gs stay on Schedule 1 line 8b.** **DONE 2026-12-09 (be a3ec39aa / ui fc69c22 - Business income gambling business row "Which Forms W-2G are from this business?" (V722 w2gEntryIds); unpicked W-2Gs stay on Schedule 1 line 8b)** [review26p_scenarios_r.md, sr-1] Who: someone
  who gambles for a living (their Business income screen has "gambling business" Yes) and also has a Form W-2G (Certain Gambling
  Winnings). Before tonight the app put every W-2G on the "other income" line (Schedule 1 line 8b) AND the same winnings were in the
  business's receipts on Schedule C, so they were taxed twice (example: a poker player with a $30,000 W-2G paid about $4,658 too
  much). Fixed tonight without asking (be 03c06a6f): every W-2G of a person who has a gambling business is now treated as business
  winnings - it stays off line 8b, its withholding is still credited, and a note on the checklist names the W-2G. The open choice:
  a professional poker player who ALSO wins $5,000 on a state lottery ticket as a pastime would, under the IRS rule (line 8b is
  "gambling winnings not attributable to a trade or business"), report the lottery win on line 8b, not in the business. Today the
  app has no way to tell the two apart. **Should each Form W-2G statement screen get one Yes / No question "Won in your gambling
  business?" (pre-set to Yes when the person has a gambling business, otherwise No), so a hobby win can be kept on the other-income
  line?** Recommended: yes. (Changes: one new Yes / No box on the Form W-2G statement screen; Schedule 1 line 8b and Schedule C use
  it - no tax-return form layout change. Without it, a pro's hobby win stays in the business, where it is taxed the same but can
  absorb business losses it should not.) New fact (review26r su-5, 2026-12-09): a pro who correctly leaves the hobby win OUT of
  the business's receipts loses it from the return entirely when the receipts are still at least the total of all the W-2Gs (e.g.
  receipts $60,000, W-2Gs $10,000 + a $5,000 lottery win: the $5,000 is on no line, with only a checklist note) - the same new box
  fixes it.
- **Q-R26q-ss-4 (money moved from a 529 college account into a Roth IRA).** **ANSWERED 2026-12-09: (b) also tax the part over the yearly / lifetime limit (earnings share on Schedule 1 line 8z + 10% on Form 5329).** **DONE 2026-12-09 (be e67ac8da (V731 after renumbering), ui e2a5fa7 - QtpToRothExcess: over = moved - min(yearly IRA room, 35,000 - earlier moves), all of it when the account was not open 15 years; earnings share to line 8z + Form 5329 Part II; Other incomes: two questions shown with a box 4b Form 1099-Q; tests Review26qScenarioSTest S2b (13,000 / 1,300) + S2c, UI other-incomes-qtp-roth.spec. Form 5329 Part IV (6% excess Roth contribution) not added - narrowest reading)** **DONE 2026-12-09 follow-up (be ad351df3, ui d82ad2f - Part IV added: the amount over the limit is also an excess Roth IRA contribution, Form 5329 lines 23 / 24, 6% on line 25 (40,000 moved -> 32,500 -> 1,950), carried to 2027 line 18; the Income adjustments "taken back out by the due date" answers now show for a Form 1099-Q box 4b move and take it off; tests OwnerAnswers1209LoTest ss4*, UI income-adjustments-qtp-roth.spec)** [review26q_scenarios_s.md, ss-4] Who: someone whose
  Form 1099-Q (Payments From Qualified Education Programs) has box 4b checked - money moved from a 529 college savings account
  straight into the student's Roth retirement account. The law allows only up to the yearly retirement-account limit ($7,500 in
  2026, less anything else the person put into an IRA) and $35,000 over a lifetime, and only from a 529 account open more than 15
  years. Today the app leaves the move out of income completely; since tonight (be 94a0b2c7) it shows a warning on the checklist
  when the move is over the yearly or lifetime limit. Example: $40,000 moved in one year - $32,500 is over the limit and should be
  taxed like a non-school withdrawal (its share of the account's earnings, $13,000 when the earnings are $16,000, on Schedule 1
  line 8z, plus a 10% extra tax of $1,300 on Form 5329). **Should the app (a) only warn (as now), or (b) also tax the part over the
  yearly limit (Schedule 1 line 8z + 10% on Form 5329), which needs two new questions on the Other incomes screen (how much was
  moved in earlier years; has the account been open 15 years)?** Recommended: (b). (Changes: Form 1099-Q statement - none; Other
  incomes screen - two new questions under (b); tax-return forms Schedule 1 line 8z and Form 5329 Part II / Part IV get the
  amounts - no layout change.)
- **Q-R26q-st-3 (a couple who married in 2026, each with their own Marketplace policy before the wedding).** **ANSWERED 2026-12-09: yes - ask every married couple with a Form 1095-A 'Did you marry in 2026? In which month?' on the Premium tax credit screen.** **DONE 2026-12-09 (be 00354a51, ui ac38a92 - "Did you marry in 2026? In which month?" V728; column (b) uses the month without Part V).** [review26q_scenarios_t.md,
  st-3] Who: a married couple with a Form 1095-A (Health Insurance Marketplace Statement) who married during 2026 and each had their
  own Marketplace policy before the wedding. For those months the premium tax credit must be figured on both policies' "benchmark
  plan" amounts added together (Form 8962 column (b)). Today the app drops one when the two amounts happen to be equal - e.g. both
  $450 a month: January-June is figured on $450 instead of $900. In our example (married in June, $40,000 income) the couple gets
  $276 of credit instead of $2,976. Since tonight (be 071d8705) the app adds both whenever it knows the month of the wedding - but it
  asks the month only when the couple answers Yes to "unmarried on January 1, married on December 31, with advance payments before
  the wedding". **Should the Premium tax credit screen ask every married couple with a Form 1095-A "Did you marry in 2026? In which
  month?"** Recommended: yes. (Changes: one new question on the Premium tax credit (Form 8962) input screen; Form 8962 lines 12-23
  column (b) get the right amounts - no tax-return form layout change.)
- **Q-R26r-df-1 (a gambling business whose Schedule C receipts don't include its Forms W-2G).** **ANSWERED 2026-12-09: same as Q-R26p-sr-1 - picked W-2Gs belong to the business (Schedule C receipts), unpicked stay on line 8b.** **DONE 2026-12-09 (be a3ec39aa / ui fc69c22 - same pick list as Q-R26p-sr-1; picked W-2Gs come off line 8b up to the business receipts (existing rule), unpicked stay)** [review26r_diffs.md, df-1] Who:
  someone who gambles for a living (Business income screen: "gambling business" Yes) and has a Form W-2G (Certain Gambling
  Winnings). Since review26p the app keeps that person's W-2Gs off the "other income" line (Schedule 1 line 8b), because the
  business's winnings belong in its receipts on Schedule C line 1. But if the person left the receipts blank (or lower than the
  W-2Gs), the winnings were on no line at all. Fixed for now without asking (be 7b6f7c81): the W-2Gs come off line 8b only up to the
  business's receipts; anything above stays on line 8b, and a checklist note says which W-2Gs stayed and why. Example: W-2G $30,000,
  receipts blank -> $30,000 stays on line 8b (taxed once); receipts $30,000 -> nothing on line 8b. **Which rule should the app keep?
  (a) Add the W-2G amounts into the business's Schedule C receipts automatically when they are higher; (b) stop the return with a
  blocking message until the receipts cover the W-2Gs; (c) ask on each Form W-2G statement "Is this from your gambling business?"
  (Yes / No, new box) and use the answer.** Recommended: (c) - it is the same new box Q-R26p-sr-1 already asks for (a hobby win of a
  professional stays on line 8b), so one answer settles both. (Changes: (a) Schedule C line 1 amount; (b) a new blocking message;
  (c) one new Yes / No box on the Form W-2G statement screen. No tax-return form layout change in any case.)
- **Q-R26r-df-2 (both spouses have a 529 / Coverdell form for the same child).** **ANSWERED 2026-12-09: yes - combine both spouses' 529 forms for the same child into one test; split the taxable part by payout; help text says enter the child's total once.** **DONE 2026-12-09 (be 732a3407, ui 57d4fe0 - Wave2FieldsW7.qtpJointTaxableEarnings (joint return, both spouses with a Form 1099-Q, neither spouse a student; rows matched by name, typed amounts taken once - the larger); help text; test Review26qScenarioSTest S11 (1,200 = 600 + 600))** [review26r_diffs.md, df-2] Who: a married couple
  filing jointly where each spouse has their own Form 1099-Q (Payments From Qualified Education Programs) for the same child. Today
  the app tests each spouse's form on its own, and each test uses the child's whole college costs, scholarship and credit expenses -
  so they are counted twice (or, if each spouse types only half the costs, the scholarship is subtracted twice). Example: child's
  tuition $20,000, scholarship $6,000; mom's and dad's 529 forms each pay $10,000 with $2,000 of earnings. IRS answer (Pub. 970):
  $1,200 of the earnings is taxable ($600 each). The app gives $0 when each types $20,000 of costs, or $2,400 when each types
  $10,000. **Should the app combine the two spouses' forms for the same child into one test (costs, scholarship and credit expenses
  counted once) and split the taxable part between them by how much each form paid out?** Recommended: yes. (Changes: Other incomes
  screen - the help for the college-costs box says to enter the child's total once; Schedule 1 line 8z and each spouse's Form 5329
  Part II get the right amounts - no tax-return form layout change.)
- **Q-R26r-su-1 (a married couple living apart, two head of household returns, one Form W-2 with no SSN).** **ANSWERED 2026-12-09: (a) keep stopping until the SSN is entered.** **DONE 2026-12-09 (no change - still a stop, and since Q-R26ab-msg-4 it cannot be overridden)** [review26r_scenarios_u.md,
  su-1] Who: a married couple who lived apart all year and each file as head of household (the separate-returns split), where one
  Form W-2 (Wage and Tax Statement) has box a (the employee's SSN) blank but the employee's name printed on it. Each separate return
  includes only the W-2s issued to that spouse, so the app can't tell which return this W-2 belongs on. Before tonight its wages
  counted on NEITHER return while its tip deduction (box 12 code TP) counted on BOTH (example: Ivy's $46,000 W-2 with $3,000 of tips -
  $46,000 of wages and $2,500 of withholding missing, the $3,000 tip deduction taken twice, about $330 of tax and her $890 earned
  income credit wrong). Fixed for now without asking (be e90a2b38): both returns stop with the message already used for married
  filing separately - "enter the employee's social security number (box a) on <employer> (box 1 46000, employee Ivy Ames)" - and the
  W-2's tips and overtime are on neither return until the SSN is entered. **Should the app (a) keep stopping the return until the
  SSN is entered (as now), or (b) give the W-2 to the spouse whose name is printed on it without asking?** Recommended: (a) - a
  misspelled name would quietly move wages to the wrong return. (Changes: none for (a); for (b) the W-2's wages, withholding and
  tips go on the named spouse's return. No new field, no tax-return form layout change.)
- **Q-R26s-fb-2 (a Form 1099-NEC for a one-time job or a hobby, not a business).** **ANSWERED 2026-12-09: owner: 'If 1099-NEC is a statement then it cannot be modified' - no change to the Form 1099-NEC statement; keep the current stop + override.** **DONE 2026-12-09 (no change - the Form 1099-NEC statement is not modified).** [review26s_false_blockers.md, fb-2] Who:
  someone who got a Form 1099-NEC (Nonemployee Compensation) for a one-time job or a hobby and has no business. The 2026 Form
  1099-NEC instructions for the recipient say such money (a sporadic activity or a hobby) goes on Schedule 1 "Other income", not on a
  business schedule. Today the app stops that return ("Form 1099-NEC without a business") and the only way on is "override" - even
  when the person already typed the amount as other income on the Other incomes screen. Example: a $1,200 fee for judging a contest,
  W-2 wages $55,000. **Should the Other incomes screen get one more amount box, "Form 1099-NEC money that is not from a business
  (hobby or one-time job)", which is reported on Schedule 1 line 8 and removes the stop (as the Form 1099-K "personal items" box
  already does)?** Recommended: yes. (Changes: one new amount box on the Other incomes input screen; the stop's message stops naming
  Form 1099-MISC boxes it never checks. No statement or tax-return form layout change.)
- **Q-R26s-fb-3 (early retirement-plan withdrawal with an exception to the 10% penalty).** **ANSWERED 2026-12-09: reword to 'Does an exception apply?' on Pension withdrawals and IRA income.** **DONE 2026-12-09 (be 1fb5e4d1 / ui f017512)** - both screens, both copies ask "Does an exception to the 10% additional tax apply?" (Yes: the exception number; No: the full 10%, replacing the "Full additional tax" tick); any answer, or an exception number alone, no longer stops the return. Example: born 1970, left the job at 56, $20,000 code 1 - Yes + 01: Form 5329 line 2 $20,000, no additional tax. [review26s_false_blockers.md, fb-3] Who:
  someone under 59 1/2 who took money from a work retirement plan (Form 1099-R code 1) but has an exception to the 10% additional
  tax - for example, left the job in or after the year they turned 55. The 2026 Form 5329 instructions say a code-1 distribution
  with an exception must be shown on Form 5329 line 2. The screen asks "Do you owe the 10% early withdrawal penalty on these
  distributions?"; the person honestly answers "No" - and the app stops the return, telling them to answer "Yes" and then type the
  exception number (the exception box shows only after "Yes"). Example: born 1970, left the job at 56, 401(k) payout $20,000 code 1:
  answering No stops the return; answering Yes with exception 01 gives Form 5329 line 2 $20,000 and no penalty. **Should the question
  be reworded to "Does an exception to the 10% additional tax apply?" (Yes -> pick the exception; No -> the full 10%), or should the
  exception box show after "No" instead of stopping the return?** Recommended: reword to "Does an exception apply?". (Changes: the
  wording / order of two questions on the Pension withdrawals and IRA income input screens; no statement or tax-return form change.)
- **IRS text applied 2026-12-10 (136f03cc)**: with the tick, box A or E still files page 1 of Form 2210 (line 38 blank); box B / C / D (Form 2210-F box A / B) figures the penalty as usual - R26ah-tx-7. **Q-R26s-fb-6 (owes $1,000 or more but doesn't have last year's tax for the underpayment penalty).** **ANSWERED 2026-12-09: yes - offer 'Let the IRS figure my penalty' on Refund and amount owed (line 38 blank, no Form 2210, no stop).** **DONE 2026-12-09 (be d03ab08d V721 / ui d4cfa04, 2517bb2)** - a tick box "Let the IRS figure my penalty" when the return owes: line 38 blank, no Form 2210 or 2210-F, no stop for last year's tax (a note instead); the waiver / annualized-income questions are hidden then. [review26s_false_blockers.md,
  fb-6] Who: someone who owes $1,000 or more when filing and doesn't have last year's return at hand. The app works out the
  late-estimated-tax penalty (Form 2210) and needs last year's total tax for it; without it the return cannot be finished (a stop
  that can't be overridden). The IRS also allows leaving the penalty line (Form 1040 line 38) empty and letting the IRS figure the
  penalty and send a bill (Instructions for Form 2210: "If you want us to figure the penalty for you, complete your return as usual.
  Leave the penalty line on your return blank; don't file Form 2210."). Example: owes $2,141, never kept last year's return.
  **Should the Refund and amount owed screen offer "I don't know last year's tax - let the IRS figure any penalty", which leaves
  line 38 blank and turns the stop into a note?** Recommended: yes. (Changes: one new choice on the Refund and amount owed input
  screen; Form 1040 line 38 may stay blank. No tax-return form layout change.)
- **Q-R26s-oc-7 (which Form 4255 line an "excessive payment" on Schedule 2 lines 1e / 1f came from).** **ANSWERED 2026-12-09: yes - 'From Form 4255 line: 1a / 1c / 1d / 2a' choice (multiple allowed) next to Schedule 2 lines 1e / 1f amounts on Other tax items; the boxes get ticked.** **DONE 2026-12-09 (be e3630fc7, ui bb70b90 - Form 4255 line choices V730; Schedule 2 boxes ticked and kept on out_schedule_2).** [review26s_output_contract.md,
  oc-7] Who: someone who got an elective (direct-pay) payment for a clean-energy credit, where the IRS Form 4255 shows part of it
  was an "excessive payment" - rare, mostly business owners. Today the Other tax items screen asks only the amount for Schedule 2
  line 1e (and line 1f); the 2026 Schedule 2 also has four small boxes next to each, saying which Form 4255 line the amount came from
  (line 1a, 1c, 1d or 2a), and the app never ticks them (i1040gi 2026 p. 113: "check the applicable box and enter the amount").
  Example: $4,000 from Form 4255 line 1c -> Schedule 2 line 1e shows 4,000 with no box ticked; the form wants box (ii) ticked.
  **Add a "From Form 4255 line: 1a / 1c / 1d / 2a" choice (more than one allowed) next to each of the two amounts on Other tax
  items, so the boxes get ticked?** Recommended: yes. (Changes: the Other tax items input screen gets two choices; the tax-return
  Schedule 2 boxes already exist; no new form, no layout change.)

- **Q-R26t-df-2b (capital-gain "have you entered every Form 1099-B?" check on a joint return).** **ANSWERED 2026-12-09: (a) per person - the capital 1099-B / 1099-DA gate checks the person's own statements.** **DONE 2026-12-09 (be 4bad5035 - per-person Form 1099-B / 1099-DA gate (message names whose); test CapitalBOrDaGatePerPersonTest)** [review26t_diffs.md df-2 follow-up]
  Who: a married couple filing jointly where one spouse sold stock. Today the capital-gains screen's "I received a Form 1099-B / 1099-DA" answer is checked for the whole return (owner choice 2026-11-06, item 22), so if the taxpayer says "I got one" but only the SPOUSE's 1099-B is entered, the app does not stop - the taxpayer's own sale could be missing from Schedule D. Example: Ann says Yes, only Bob's 1099-B (sale gain 2,000) is entered; Ann's 5,000 sale never reaches line 7a. The social security, pension, dividend and other-income checks were changed today to look only at statements in that person's name.
  Choice: (a) make the capital check per person too (stop until Ann's own 1099-B is entered) - recommended, same as the other checks; (b) keep it return-level as decided on 2026-11-06. Screen affected: Capital gain/loss (message wording only); no form changes.

- **Q-R26t-sv-3 (an S corporation loss that was too big for the owner's basis last year).** **ANSWERED 2026-12-09: yes - add 'Loss not allowed in earlier years because of basis (Form 7203)' per S corporation row on Suspended passive losses, filled from last year's return when available; counts in QBI.** **DONE 2026-12-09 (be 40261885 / ui 244321d - S corporation row priorYearBasisSuspendedLoss (JSON, no migration): Schedule E PYA line, Form 8995 line 3, unallowed part carried to next year (PriorYearCarryFill SCORP_BASIS); V2b now the IRS figures)** [review26t_scenarios_v.md, sv-3] Who: an
  owner of an S corporation whose share of a loss was larger than their investment in the company ("basis", Form 7203) in an earlier
  year. The IRS lets the leftover loss be deducted in a later year when there is basis again (i1040se 2026 p.10 and p.12, line 27
  "PYA"), and it then counts against the business's qualified business income too (i8995 2026 p.3). Today the app says the leftover
  "carries to 2027" but has no box to enter it, so it is never deducted. Example: 25,000 of 2025 loss left over; in 2026 the company
  earns 40,000 - only 15,000 should be taxed (tax 11,416 instead of 15,816), and the QBI deduction is 3,000 instead of 8,000.
  **Add one amount, "Loss not allowed in earlier years because of basis (Form 7203)", to each S corporation row on the Suspended
  passive losses (Form 8582) screen (it already has the S corporation basis rows), filled automatically from last year's return?**
  Recommended: yes - partnerships already have the same box. (Changes: one new amount on the Suspended passive losses input screen;
  Schedule E prints the existing "PYA" line for it; Form 8995 line 3 takes the allowed part. No tax-return form layout change.)
- **Q-R26t-sv-6 (a real estate professional who treats all rentals as one activity).** **ANSWERED 2026-12-09: yes - one Yes/No on Rental and royalty income for the section 469(c)(7)(A) election; hours asked once when Yes; first-year statement reminder.** **DONE 2026-12-09 (be 40261885 / ui 1c764d8 - V723 rentalRealEstateOneActivityElection + grouped material participation / 500-hour answers; statement reminder RENTAL_ONE_ACTIVITY_ELECTION_STATEMENT)** [review26t_scenarios_v.md, sv-6] Who: a
  full-time real estate professional with several rentals. The IRS lets them elect to treat all their rentals as ONE activity, so the
  "worked enough hours" (material participation) test is passed on the total (i1040se 2026 p.4, section 469(c)(7)(A); a statement is
  attached the first year). The app asks the hours question separately for each property, so someone with 800 hours over three houses
  (300 / 300 / 200 - none above 500) answers No three times and their rental losses become passive (often suspended). **Add one
  Yes/No question to the Rental and royalty income screen - "Do you treat all your rental real estate as one activity (section
  469(c)(7)(A) election)?" - and when Yes ask the hours question once for all the rentals, with a reminder to attach the election
  statement in the first year?** Recommended: yes. (Changes: one new question on the Rental and royalty income input screen; when
  Yes the per-property hours question is answered once. No statement or tax-return form layout change.)
- **Q-R26t-sv-7 (trading one rental for another: how the new building is depreciated).** **ANSWERED 2026-12-09: add the option now - 'carried-over basis keeps its old schedule' on Depreciable assets (normal rule), start-over stays as the election with its statement reminder.** **DONE 2026-12-09 (be 40261885 / ui 7abedc5 - V724 likeKindCarryoverBasis on Depreciable assets; start-over gets FORM_8824_START_OVER_ELECTION_STATEMENT ("Election made under section 1.168(i)-6(i)"))** **DONE 2026-12-09 follow-up (be c299059f - Form 4562 shows the carried-over row in Part III Section B (line 19 row of its class: month received, basis carried over, old period / convention / method) in the year of the exchange, line 17 in later years, per i4562 Section B; tests OwnerAnswers1209LoTest sv7*)** [review26t_scenarios_v.md, sv-7] Who: a
  landlord who traded one rental for another (like-kind exchange, Form 8824). The IRS's normal rule keeps depreciating the old
  building's leftover value on its old schedule and treats only the extra value as a new building; the landlord may instead elect
  to start everything over as a new building, and must then attach a short statement ("Election made under section
  1.168(i)-6(i)") (i4562, Section B). The app supports only starting over, and its reminder never mentions the statement. Example:
  old building with 154,000 left on its schedule traded for a 380,000 one - normal rule: 154,000 keeps the old schedule and only
  the rest starts new; the app starts all of it new. **(a) Add an option on the Depreciable assets screen, "This is the carried-over
  part of a property I traded (keep the old schedule)", or (b) keep only the start-over method and just add the statement sentence
  to the existing reminder?** Recommended: (b) now (no new field; the start-over method is always allowed), (a) later if wanted.
  (Changes: (b) wording of two existing reminders only; (a) one new option on the Depreciable assets input screen. No tax-return
  form layout change.)
- **Q-R26t-sv-note (does an S corporation owner's health insurance deduction reduce the company's qualified business income?).** **ANSWERED 2026-12-09: no - keep as is (S corporation owner's health deduction does not reduce the company's QBI).** **DONE 2026-12-09 (no change)**
  [review26t_scenarios_v.md, note] Who: an owner of more than 2% of an S corporation who deducts health insurance on Schedule 1 line
  17 and also gets the QBI deduction (Form 8995 / 8995-A) for the company. i8995a (2026) p.3 lists the self-employed health insurance
  deduction among items that reduce QBI; but for an S corporation owner the deduction is limited by the S corporation WAGES, which
  are not QBI, so whether it belongs to the company's QBI is not settled by the instructions. Today the app does not reduce the S
  corporation's QBI. Example: QBI 100,000, health deduction 15,000, below the threshold - QBI deduction 20,000 today; 17,000 if it
  reduces QBI. **Should the health insurance deduction of an S corporation owner reduce that company's QBI?** Recommended: no (keep
  today's treatment) until the IRS says so - the deduction is tied to wages, not to QBI. (Changes: none for no; for yes, Form 8995 /
  8995-A QBI of that company only - no screen or layout change.)
- **Q-R26u-sw-2 (a missed yearly withdrawal from an inherited IRA, for someone under 73).** **ANSWERED 2026-12-09: (a) show the existing required/taken question on Pension withdrawals to anyone with a code 4 Form 1099-R.** **DONE 2026-12-09 (ui e1d8eb6 - the RMD step shows for a code 4 Form 1099-R at any age, with inherited-account help; no backend change).** [review26u_scenarios_w.md, sw-2] Who:
  someone who inherited an IRA from a parent who was already taking required withdrawals. The beneficiary must then take a minimum
  every year (Pub. 590-B 2025 p.9, own life expectancy, Table I), and what is missed is taxed at 25% (Form 5329 Part IX, i5329 2026).
  Today only people 73 and older see the "required minimum withdrawal" question, and only on the Pension withdrawals screen - the IRA
  income screen, where an inherited IRA's Form 1099-R (code 4) is entered, has no such question. Example: a 45-year-old daughter who
  inherited her father's IRA had to take $12,195 in 2026 and took $8,000 - she can't enter that, so the $1,049 penalty (25% of
  $4,195) is missing from her return. **(a) Also show the existing "required minimum withdrawal" question (required / taken) on
  Pension withdrawals to anyone with an inherited-account Form 1099-R (code 4), whatever their age, with help for an inherited
  account; or (b) add a "required this year / taken" pair to the IRA income screen?** Recommended: (a) - it reuses the existing
  question and the compute already handles it. (Changes: (a) when the question shows on the Pension withdrawals input screen, plus
  its help; (b) two new amounts on the IRA income input screen. Form 5329 Part IX and Schedule 2 line 8 then fill; no tax-return
  form layout change.)
- **Q-R26v-sx-8833 (a tax treaty claim on a foreign pension: add Form 8833?).** **ANSWERED 2026-12-09: add it now - Form 8833 as a new tax-return form with a small input screen (treaty country, article, amount).** **DONE 2026-12-09 (be 4d64836a, ui 9aadc80)** **DONE 2026-12-09 (be 686bf20b, ui b400ae0) - lines 4 (limitation on benefits) and 5 (Regulations 301.6114-1(b) Yes / No and subsection) now asked and printed; no migration.** - new Tax treaty positions (Form 8833) input screen (Incomes, each person; V720) and the Form 8833 preview (one copy per position); only a foreign-pension position answered "take it off line 5b" lowers line 5b. Lines 4 (limitation on benefits) and 5 (Regulations 301.6114-1(b) reporting) are not asked and stay blank (narrowest reading). Note: the Form 8833 instructions waive the form for an individual's treaty position on pensions (Regulations 301.6114-1(c)); the help says so, and the form is still produced when a position is entered. [review26v_scenarios_x.md, "Not tested"] Who: someone
  living in the U.S. who gets a pension from another country and claims that a tax treaty makes part or all of it tax-free here. A
  person who takes a position like that must usually attach Form 8833 (Treaty-Based Return Position Disclosure) to the return. The app
  has no Form 8833 and no screen for it, so such a person can't attach it (only the social security treaty note says it is not needed
  there). Example: a retiree with a 24,000 pension from a country whose treaty taxes it only there would leave it off line 5b and must
  file Form 8833 saying which treaty article applies. **Add Form 8833 as a new tax-return form (with a small input screen for the
  treaty country, article and amount)?** Recommended: later - few filers need it, and a treaty exemption on a pension is uncommon.
  (Changes for yes: a new input screen and a new tax-return form, Form 8833; nothing else changes.)
- **Q-R26v-sx-reverse (reverse mortgage: interest added to the loan is not deductible until paid).** **ANSWERED 2026-12-09: yes - 'this is a reverse mortgage' checkbox on the mortgage interest input screen (personal deductions screen); only interest actually paid is deducted.** **DONE 2026-12-09 (be e3eb599e, ui 4f59d95 - checkbox V727; the interest box asks for interest actually paid; Schedule A note).** [review26v_scenarios_x.md, "Not
  tested"] Who: an older homeowner with a reverse mortgage who itemizes. The interest on a reverse mortgage is usually added to the
  loan balance each year instead of being paid; it can be deducted only when it is actually paid, normally when the loan is paid
  off (Pub. 936). The app has no way to know a loan is a reverse mortgage, so someone who types the interest that was added to the
  balance this year would get it deducted on Schedule A line 8. Example: 9,000 of interest added to a reverse mortgage in 2026 and
  nothing paid - deductible 0, but typed in it would cut taxable income by 9,000. **Add a "this is a reverse mortgage" checkbox on the
  mortgage interest input screen, so that only interest actually paid this year is deducted (with a short help text)?** Recommended:
  yes. (Changes: one new checkbox and help text on the mortgage interest input screen; Schedule A line 8 then leaves out the unpaid
  interest - no tax-return form layout change.)
- **Q-R26w-ss-5 (leaving an input screen without clicking Save).** **ANSWERED 2026-12-09: (b) ask 'Leave without saving?' (Save / Leave / Stay) when there are unsaved changes on Next, Prev or the sidebar.** **DONE 2026-12-09 (ui 491d826)** **DONE 2026-12-09 (ui 8c2938f, be d3f67b0a e2e) - completed: the person tabs, Add spouse / Add dependent, "Back to ...", a form link that doesn't save first, and every statement screen (sidebar, tabs, its Entry list and Add another) ask too.** - Prev, Next and the left menu ask "Leave without saving?" (Save / Leave / Stay) on every personal input screen with the shared bar when its boxes read differently from when it was first touched or last saved; never when nothing changed. Save presses the screen's own Save and leaves once it is saved. Not covered: the person tabs and the "Back to ..." links; statement screens (they have their own toolbar). [review26w_screen_state.md, ss-5] Who: anyone who types on an
  input screen and then clicks Next, Prev or another screen in the left menu without clicking Save first. Today what was typed is
  thrown away with no warning. Example: on Interest income someone types $2,400 of interest that has no Form 1099 and clicks Next;
  coming back the box is empty and Form 1040 line 2b is $2,400 too low, with no message anywhere. (The links inside a screen already
  save first.) **Choose: (a) save automatically when leaving the screen - the same way the links inside a screen already do (a
  partial save never blocks, and the screen still says what is left to answer); or (b) ask "You have unsaved changes - leave
  anyway?".** Recommended: (a) - your rule is "always save partial, then warn", and (a) never loses typing. (Changes: the Prev /
  Save / Next bar and the left menu on every input screen; no tax-return form or statement changes.)
- **Q-R26w-df-2 (a partnership loss held back in an earlier year because the partner's basis ran out, and allowed now).** **ANSWERED 2026-12-09: yes - optional 'qualified part' amount per partnership on Suspended passive losses; blank = allowed amount.** **DONE 2026-12-09 (be 40261885 / ui 244321d - partnership row priorYearBasisLossQualifiedPart (JSON): replaces the basis part of the allowed line 3 amount, capped at it)**
  [review26w_diffs.md, df-2] Who: a partner whose share of a partnership loss could not be deducted in an earlier year because
  their basis (their investment in the partnership) ran out, and who can deduct it this year. The 20% business-income deduction
  (Form 8995 / 8995-A) must then subtract the loss on line 3 - but only its "qualified" part (Instructions for Form 8995, 2026,
  p.3): the business's status and the percentage are fixed in the year the loss arose, and a loss from before 2018 or a
  capital-type loss does not count. Example: a partner in a professional-services partnership (say a law firm) who earned well
  over the limit in 2024 had $10,000 of 2024 loss held back; that loss should not reduce this year's business income, but the app
  cannot tell and subtracts the whole $10,000 (20% deduction $2,000 lower). Since today's fix the app already subtracts only the
  part actually allowed in taxable income this year. **Add one optional amount, "qualified part of last year's held-back loss",
  per partnership on the Suspended passive losses (Form 8582) screen, which Form 8995 / 8995-A line 3 would use when entered
  (blank = the whole allowed amount, as today)?** Recommended: yes - most people leave it blank, and the rare partner whose old loss
  was not qualified gets the right deduction. (Changes: one optional box per partnership on the Suspended passive losses input
  screen; no tax-return form layout change - Form 8995 line 3 / Form 8995-A line 4 just get a different amount.)
- **Q-R26x-sec-2 (a limit on how often one account can press Compute, and on the number of dependents).** **ANSWERED 2026-12-09: one compute at a time per account only (no hourly cap, no dependents cap).** **DONE 2026-12-09 (be 703c3e3a / ui f8538bc - one calculation at a time per account: a second concurrent Compute / messages list / joint-vs-separate request gets a 429 "A calculation is already running - please wait a moment."; the page queues its own calculation requests)**
  [review26x_security.md, sec-2] Who: every account - but in practice only someone trying to slow the site down would notice. Today
  nothing limits how often one account can run Compute, open the warnings list or use the "joint or separate?" comparison, or how
  many of them it runs at the same time, and nothing limits how many dependents one return can list. One compute is already a
  chain of several full passes, and it is repeated for each dependent. Example: one account with 200 dependents opening the
  warnings list over and over from a few browser tabs could keep the server busy for everyone, so other people's screens would
  wait or time out. **Add (a) a "one compute at a time" limit per account (a second compute that arrives while the first is still
  running waits for a message instead of running), (b) an hourly limit per account, and (c) a limit of 30 dependents per
  return?** Recommended: yes - (a) now, (b) generous, about 120 computes an hour (the review's example of 30 an hour is too tight
  for a family that edits and re-computes all evening), and (c) 30 dependents (the printed Form 1040 has 4 rows plus a
  continuation statement, so real households stay far below). The app already has a per-account limit for support requests
  (`PerUserRateLimiter`), which could be reused. What the user sees: normally nothing; at the limit, a short "please wait a moment
  and try again" message instead of the result, and the Dependents input screen refusing a 31st dependent with a plain message.
  (Changes: the Compute button / warnings list message and the Dependents input screen only; no tax-return form or statement
  changes.)
- **Q-R26x-df-2 (two mortgage statements that may be one loan moved to a new company, or two loans).** **ANSWERED 2026-12-09: owner: 'you cannot add a checkbox to a statement. find another way to address this issue.' - no field on the Form 1098 statement; resolve it from the data already on the statements and personal screens (not the statement).** **DONE 2026-12-09 (be 9fad8e0a - no statement field; the pair is settled from the same lender, last year's Forms 1098 or the December 31 balance; otherwise the average-balance question stays (see history.md)).**
  [review26x_diffs.md, df-2] Who: a homeowner with two mortgage statements (Form 1098) that show the same loan start date (box 3),
  where one of them also shows a 2026 "acquired" date (box 11) and a lower balance (box 2). That happens in two very different
  cases: (1) one mortgage moved to a new company during the year after a big extra payment - the same debt counted once; and (2) a
  first mortgage and a home equity line opened the same day, where only the home equity line moved - two debts. The balances
  can't tell them apart. Example: a 600,000 loan from 2019; 100,000 paid early in February; moved to a new company in May, whose
  statement shows 497,000. Counted as two loans the debt is 1,097,000 (over the 750,000 limit, so part of the interest looks
  non-deductible); as one loan it is at most 600,000 and all the interest is deductible. Until you decide, the app adds both
  balances and asks for the average mortgage balance, with a note naming both lenders that says to count the loan only once if it
  is the same loan (nothing is decided silently). **Add a Yes/No question "Is this the same loan as <lender>, moved to a new
  company?" on the Standard or itemized deductions input screen, once for each such extra Form 1098, and use the answer instead
  of guessing from the balances?** Recommended: yes - one click settles it, and the average-balance question then appears only
  when the debt really is over the limit. (Changes: one Yes/No per such pair on the Standard or itemized deductions input screen;
  no tax-return form or statement layout change - Schedule A line 8a just gets the right amount.)
- **Q-R26ab-msg-4 (a W-2 with no employee SSN on separate returns: allow "Compute anyway" or not?).** **ANSWERED 2026-12-09: (b) hard stop - MFS_W2_MISSING_EMPLOYEE_SSN becomes non-overrideable until box a is typed.** **DONE 2026-12-09 (be 519a9a32 - MFS_W2_MISSING_EMPLOYEE_SSN in NonOverrideableFlags)**
  [review26ab msg-4] Who: a married couple filing separate returns (or separate head of household returns) where one Form W-2
  has box a (the employee's social security number) blank. Today the return stops with a message asking for box a, but - your
  earlier choice - the message can be overridden with "Compute anyway". If it is overridden, the app can't tell whose W-2 it
  is, so that W-2's wages and withholding go on NEITHER separate return and both returns under-report. Example: a $50,000 W-2
  with box a blank; both spouses press "Compute anyway" -> $50,000 of wages (and its withholding) are on no return. Options:
  (a) keep it overrideable (current); (b) make it a hard stop until the SSN is typed on the Form W-2 screen. **Make it a hard
  stop?** Recommended: (b) - the fix is one field the filer can read off the W-2, and an override files two wrong returns. A
  review agent changed it to (b) on 2026-12-09 (be d55bbb35) without asking; that part was undone (be 5a7d5487) and waits for
  you. (Changes: no screen, statement or tax-return form changes - only whether "Compute anyway" is offered for this message.)
- **Q-R26ac-df-3 (separate returns that split joint estimated tax by each return's tax: refigure the other spouse's return too?).** **ANSWERED 2026-12-09: refigure both - computing one spouse's separate return also refigures and saves the other's.** **DONE 2026-12-09 (be e79ed66b / ui b8fab4d)** - when joint estimated tax is divided by tax (no agreed share, MFS or head-of-household split), computing one spouse's separate return also computes and saves the other's (one extra compute; not saved if a stop that can't be overridden blocks it). Compute return still computes each return once; only when one spouse's return is refused is the other computed again to refigure it.
  [review26ac df-3] Who: a married couple filing separate returns who paid estimated tax together and did not type an agreed
  share, so the app divides the payments by the tax on each separate return (Pub. 505). Each spouse's return is computed and
  saved on its own, from that spouse's Tax Return tab. Example: $10,000 paid together. The Family Head's return is computed
  when his tax is $12,000 and hers $3,000, so his return keeps $8,000. Then a W-2 is added for the spouse (her tax becomes
  $12,000) and only her tab is computed: her return keeps $5,000. The two saved returns now claim $13,000 of the $10,000 paid,
  and nothing says the Family Head's return is out of date. Options: (a) computing one spouse's separate return also refigures
  and saves the other spouse's return whenever joint payments are divided by tax; (b) at minimum, a warning on the other tab
  ("your share of the joint estimated tax changed - compute this return again") that blocks e-filing until it is recomputed.
  **Refigure the other return automatically?** Recommended: (a) - the two shares must always add up to what was paid, and the
  filer should not have to remember the other tab; (b) if (a) is too slow. (Changes: no input screen, statement or tax-return
  form layout change - Form 1040 line 26 of both separate returns stays right; with (b), one new message on the Tax Return tab.)
- **Q-R26ac-df-5 (community-property separate return: may a spouse who did no crypto transactions answer No to the digital
  asset question?).** **ANSWERED 2026-12-09: require Yes - keep the hard stop for a community-property share of a Form 1099-DA.** **DONE 2026-12-09 (no change - the hard stop is kept).** [review26ac df-5] Who: a married couple filing separate returns in a community-property state (for
  example California) who entered a community share. Only the spouse sold crypto, but half of the sale is reported on the other
  spouse's return (Pub. 555). Today the app will not figure the other spouse's return until the digital asset question on page
  1 of Form 1040 is answered Yes, because a Form 1099-DA share is on that return. Example: the spouse sells $20,000 of crypto
  (Form 1099-DA box 1f); $10,000 is on your return; you answered No - the return is stopped. The 2026 Form 1040 instructions
  ask whether "at any time during 2026, you (a) received (as a reward, award, or payment for property or services); or (b)
  sold, exchanged, or otherwise disposed of a digital asset (or any financial interest in any digital asset)". The filer did
  none of these himself; the instructions also count "an ownership stake in an account that holds one or more digital assets"
  as a financial interest, which is why this is not clear-cut. **Let the No answer stand for a spouse who did no transactions,
  even with a community share on the return?** Recommended: yes - the question asks what you did, the sale was the other
  spouse's (who answers Yes on their own return), and the half reported here is a community-property income split, not a
  disposal by you; the app would then skip the community-share copies of Forms 1099-DA in this check. (Changes: no input
  screen, statement or tax-return form change - only whether this message stops the return on the Digital assets screen.)

- **Q-R26ad-law-1 (alternative minimum tax and the 2026 "2/37" trim of itemized deductions).** **ANSWERED 2026-12-09: (a) add the 2/37 trim back on Form 6251 as an other adjustment (line 3) now.** **DONE 2026-12-09 (be 8de06501 - Form 6251 line 3 = -(Schedule A line 18 cut); test AmtSection68Test (5,405 -> line 4 1,010,000, AMT 23,953), Review26oScenarioOTest O2 re-pinned)** [review26ad_law_changes.md law-1]
  Who: very high-income people who itemize and also owe alternative minimum tax (AMT). For 2026 the law trims their itemized deductions a little (Schedule A line 18, the "2/37" rule) - about $5,400 on $100,000 of deductions. The tax law (IRC 56(b)(1)(F)) says that trim does not apply when figuring AMT, but the IRS's 2026 draft Form 6251 and its instructions print no line for adding it back.
  Example: single, $900,000 wages, $100,000 itemized, $200,000 stock-option (ISO) spread. The trim is $5,405; the app's AMT comes out about $1,513 too high because the trim is not added back.
  Choice: (a) add the trim back on Form 6251 as an "other adjustment" (line 3) now - recommended, it follows the law; (b) follow the draft form literally until the final IRS instructions come out. Only the Form 6251 tax-return form changes; no input screen changes.

- **Q-R26ae-st-2 (Form 1099-DA screen: add "Form 8949 correction code(s)" and "Correction amount", as on Form 1099-B?).** **ANSWERED 2026-12-09: yes - add 'Form 8949 correction code(s)' and 'Correction amount' below the Form 1099-DA boxes, as on Form 1099-B.** **DONE 2026-12-09 (be ca327d10, ui da41a83 - Form 1099-DA screen has the two correction fields; saved V725).**
  [review26ae_statements.md st-2] Who: anyone with a 2026 Form 1099-DA (crypto broker statement) whose cost basis (box 1g) or
  term is wrong - often for coins moved in from another wallet or broker. From 2026 crypto brokers report your cost; when it is
  wrong, the IRS says to keep the broker's figure on Form 8949 and add a correction code and amount (Form 8949 instructions, code
  B). The Form 1099-B (stock) screen already has "Form 8949 correction code(s)" and "Correction amount" below the boxes; the
  Form 1099-DA screen has nothing, so a user either reports too much gain or types over the broker's box. Example: coins bought
  for $6,000 and sold for $9,000, broker shows $0 cost - tax on $9,000 instead of $3,000. **Add the same two fields below the
  boxes on the Form 1099-DA statement screen?** Recommended: yes - add the two fields like Form 1099-B (the compute already reads
  them; Form 8949 then shows code B and the adjustment, and the correction amount is split on community-property separate
  returns). (Changes: only the Form 1099-DA statement screen gets two fields; Form 8949 shows the code and amount.)
- **Q-R26ae-st-3 (community-property separate returns: split Form 1099-G box 10 paid family leave like unemployment?).** **ANSWERED 2026-12-09: split Form 1099-G box 10 paid family leave like unemployment on community-property separate returns, with a note that state law decides.** **DONE 2026-12-09 (be 8ed05209, ui f051b62 - box 10 split like unemployment, Form 8958 line 12 row, state-law note).**
  [review26ae_statements.md st-3] Who: a married couple in a community-property state (for example California) filing separate
  returns, where one spouse got paid family leave from a state program. The app already splits one spouse's unemployment benefits
  half and half between the two returns. From 2026 Form 1099-G also has box 10, paid family leave benefits - today the app puts
  all of it on the spouse who received it. Example: wife's Form 1099-G box 10 $12,000 -> today $12,000 on her Schedule 1 line 8z
  and $0 on his; split -> $6,000 on each return's line 8z, shown on Form 8958. **Split it half and half like unemployment, or keep
  it with the recipient?** Recommended: split, like unemployment, unless the state's law says otherwise. Note: the 2026 IRS texts
  in docs are silent on this (Pub. 555 is not in docs); whether these benefits are community income is a state-law question, and
  the app treats unemployment the same way today. (Changes: no input screen; the two returns' Schedule 1 line 8z and Form 8958.)
- **Q-R26ae-st-4 (Form 1098-VLI: make "For calendar year" an entry cell?).** **ANSWERED 2026-12-09: yes - make Form 1098-VLI 'For calendar year' an entry cell (wrong-year warning).** **DONE 2026-12-09 (be cc4b5ce1, ui 8826f98 - Form 1098-VLI "For calendar year" entry cell, saved V726 and read on upload).** [review26ae_statements.md st-4] Who: anyone with a
  Form 1098-VLI (car loan interest for the new 2026 deduction). The lender keeps using the same form year after year and writes
  the year in a box at the top. Our screen shows "2026" there as fixed text, so if someone types in next year's Form 1098-VLI by
  mistake, the app can't warn them - the interest is deducted on Schedule 1-A with no note. Example: a 2027 Form 1098-VLI with
  $1,800 interest typed into the 2026 return is deducted with no warning. **Make that box an entry cell (as on Form 1099-NEC and
  Form 1099-K), so the existing "statement is for a different year" warning works for it?** Recommended: yes - make it an entry
  cell. (Changes: only the Form 1098-VLI statement screen - the printed year becomes a 4-digit entry cell.)
- **Q-R26ak-ui-2 (a married person filing head of household: should the joint-vs-separate box run on its own after Compute return?).** **ANSWERED 2026-12-10: don't run it automatically - after Compute return it runs on its own only when the return is married filing jointly or married filing separately; head-of-household and single households press "Compare filing options" (the box itself is unchanged).** **DONE 2026-12-10 (ui 9dbdbd0)** [review26ak_ui.md, R26ak-ui-2] Example: head of household $3,000, joint $3,600, separate $5,000 - before, Compute return opened the box saying "file jointly" ($600 more than the filer's own return); now nothing opens unless the filer asks for the comparison. Changes: only when the comparison box on the Form 1040 tax-return page appears.
- **Q-R26ak-ui-4 (a phone change left half-done: ask which phone to keep, or always keep the newer phone?).** **ANSWERED 2026-12-10: keep the newest phone and explain - Profile settings says plainly what will happen, naming both numbers by their last 4 digits; no choice, no sign-in change.** **DONE 2026-12-10 (ui 3683ed2)** [review26ak_ui.md, R26ak-ui-4] Example: old ***1111, new ***2222 - Profile settings now opens with "You were changing your phone to ***2222. We'll finish that and remove ***1111." and a "Finish phone change" button, instead of an error message the user did not just cause. Changes: the Profile settings dialog only (the sign-in code page already names the phone the code goes to, R26ak-ui-1).
- **Q-efile-1 (line up the database with the IRS 2026 e-file model: add an e-file layer, restructure the output tables, or plan only?).** **ANSWERED 2026-12-10: plan only for now - write the mapping plan (which table feeds which IRS e-file document, what is missing) and change nothing structural until the 2026 XML schema arrives from the IRS e-Services mailbox.** [lines_2026/efile/efile_mapping_plan.md, efile_document_map.csv] Example: each Schedule C is today saved only as preview field values; the plan lists that as a gap to close once the schema gives the real field names.
- **Q-efile-2 (rename columns whose line number is wrong for 2026?).** **ANSWERED 2026-12-10: yes - rename to the 2026 line numbers (no data copy; the app is not in production); tax results unchanged.** [lines_2026/efile/db_inventory.md] Example: out_form_1040.deductions_qbi_13a holds the QBI deduction, which is line 13b on the 2026 Form 1040.

- **Q-forms-1 (Tax Return list: which reading for six forms).** OPEN 2026-12-11. The list now shows only the forms in the return. For these the rule used is the WIDER one (the form is listed), awaiting the owner: (a) Form 2210 - listed whenever a penalty is figured or a Part II box is ticked; the IRS wants it attached only when a box applies. (b) Form 2210-F - same question (boxes A / B only?). (c) Form 5074 - listed for any Guam / Northern Mariana Islands income; the IRS requires it only at AGI of $50,000 or more with $5,000 or more from the territory. (d) Form 4868 - listed when the user fills it, though it is filed separately and is not part of the return. (e) Form 6251 - listed whenever the engine builds it, which includes returns with no AMT. (f) Form 8844 - the zones ended in 2025; a 2026 copy can still appear from a Schedule K-1 credit. Example: a filer with a $40 underpayment penalty and no box ticked sees Form 2210 in the list today. [us-tax-be ReturnFormList.java]
- **Q-forms-2 (forms the engine never builds though the IRS wants them filed).** MOVED 2026-12-11 to section 1C, items F2-a to F2-h - they are defects to fix, not owner decisions.
- **Q-legal-1 (Privacy Policy and Terms: facts only the owner knows).** OPEN 2026-12-11. The pages at /privacy and /terms were written by the assistant, not by a lawyer. Before real customers rely on them: (a) the legal name and state of the company behind TaxBeans (the Terms now say "the state where TaxBeans is established"); (b) a contact email or postal address (the pages now point only to Support inside the app, which a visitor without an account cannot reach); (c) the price and the refund rule (the Terms say only that the price is shown before paying); (d) whether to promise anything about accuracy (TurboTax and H&R Block pay penalties caused by their calculation errors; the Terms now promise nothing); (e) arbitration or courts for disputes (none chosen); (f) a lawyer's review, including IRC section 7216 and the FTC Safeguards Rule. Example: a visitor in California asks who holds their data - today the page cannot name the company. [us-tax-ui/src/app/legal/legal-content.ts]
- **Q-ux-1 (UI/UX review: owner's direction).** **ANSWERED 2026-12-10:** analysis only for now, no implementation. Laptop only (no phone layout). The navigation model may change. Brand and colours may change; the name stays (domain). Main customer undecided - design for ordinary filers who do not know tax language or form numbers. Statement screens and tax return forms keep their layout. Production: the Tax Return section shows only the forms that are part of this return, in the order Form 1040, schedules, other forms; "Show all fields" is a debugging aid and is hidden; add one action that zips and downloads all return forms. Also to be thought through (not built yet): the online filing flow, how input issues are shown, and the interface to correct or override them. [ux-research/review-2026-12/]

### 2B. Other parked items
- **PRE-DEPLOY CHECK (V714, 2026-12-08) - HANDLED (review26k df-1, be bfdcdc8f):** V714.2 adds partial unique indexes (uid, owner_role, tax_year) WHERE dependent_id IS NULL on 9 personal-form tables. The new changeset 714.2a (placed before 714.2) now deletes any older duplicate taxpayer / spouse row (keeps the highest id; child rows cascade) in those 9 tables, so a duplicate no longer stops startup. Optional: count duplicates in prod first (`SELECT uid, owner_role, tax_year, count(*) ... WHERE dependent_id IS NULL GROUP BY 1,2,3 HAVING count(*) > 1`, read-only) to know whether rows will be removed.

1. **Optional section 965 exclusion on Form 2210 line 8** (Refund and amount owed) - **DONE 2026-12-08 (be d4d70e1a, ui d917854, V693; owner Q-2B-1-2210-965)**: "Section 965 tax included in last year's tax" asked and left out of the Form 2210 line 8 / Form 2210-F line 10 prior-year tax (i2210 (2026) p. 4; i2210f (2026) p. 3). Was: Owner 2026-11-15 "skipped for now"; the 110% AGI test after separate 2024 returns uses the Family Head's AGI pending IRS clarity. (hist L15-18)
2. **No Form 8615 preview or PDF** - **DONE 2026-11-27** (owner-approved, staged), see Part 4.
3. **Section 1062 farmland installment election (Form 1062)** - **DONE 2026-12-03** (V629; intake on the line 16 tax screen, 1040 24b / 24c, Schedule 3 13e); re-check against the published form (1A #48).
4. **Class-wide elections, GAA, aircraft, 5% owner, Section C** (Depreciable assets (4562)) - **DONE 2026-11-26** (owner-approved option a, V583), see Part 4.
5. **Clergy parsonage, Form 2031, community income, chapter 11** (Self-employment tax options) - **DONE 2026-11-26** (owner-approved option a, V584), see Part 4.
6. **EIN and QJV election not asked** (Farm rental (4835)) - **DONE 2026-11-26** (owner-approved option b, V585), see Part 4.
7. **EIN, weather livestock election, Schedule J, NOL carryback** (Farm income (Sch F)) - **DONE 2026-11-26** (owner-approved option b): part 1 V586 (line D EIN, weather-related livestock sales; be 0d7f7d50, UI 168f91a); NOL carryback already done (V389); Schedule J Stages A-C done (V587, be 846c68aa + cad977f3, UI 8051afe + 769efc5; `schedule-j-plan.md`). Stage D DONE 2026-11-26 (owner-approved option b, V588: 27 new fields, 3 changed) - the base years' Qualified Dividends and Capital Gain, Schedule D and Foreign Earned Income Tax Worksheets, an elected net capital gain on lines 2b/2c, and a 2025 return on the Schedule D Tax Worksheet. Stage E DONE 2026-11-26 (owner-approved option b, no new fields; be 3ad683b9): line 4 on the 2025 Foreign Earned Income Tax Worksheet, and a child's Form 8615 lines 9 / 10 from the parent's Schedule J (they ignored it before). A Schedule J election on a Form 8615 return stays blocked as a guard - a dependent's return has no farm screens.
8. **Line 1 explanation, notary, meals, mileage, Part V** (Business income (Sch C)) - **DONE 2026-11-26** (owner-approved option a, V581), see Part 4.
9. **Schedule E Part I lines A/B, address, codes, QJV, line 43** (Rental & royalty income) - **DONE 2026-11-26** (owner-approved option a, V582), see Part 4.
10. **Spouse's own 2024 Form 1040 upload** - **DONE 2026-11-28** (owner-approved), see Part 4.
11. **Keep, remove or label Form 1040-X preview** - **DONE 2026-11-27** (owner: "remove it from the sidebar"), see Part 4.
12. **2025 Schedule SE template** - **DONE 2026-11-27** (owner-approved exception to the no-form-change rule), see Part 4.
13. ~~VOID and CORRECTED checkboxes still shown on statement screens~~ - **DONE 2026-12-02** with the 2026 statement screens: removed from every IRS statement screen, CORRECTED columns dropped (V614-V618; VOID already V559). RRB-1099 keeps its CORRECTED box (non-IRS statements unchanged, owner).
14. **H&R Block tester: confirm screen routes** for the round-2 QA scenarios (27 entries: route guesses for sc_00161-00390, Forms-mode routes, beneficiary-age and medical-exception screens, returned excess IRA contribution, K-1 box 14/20 field ids) - waits on the tester; each scenario md already gives a fallback. (hist L2561-2587)
15. **Suite-shape questions from sc_00001 never answered** (Round-2 QA E housekeeping) - **DONE 2026-11-26** (owner answered): (1) round-2 scenarios reuse round 1's facts; (2) the Form 8621 / 8978 / 8986 scenarios are kept, those forms marked "can't compare in H&R Block". Both match the suite as built - no scenario changes. (hist L2629)
16. **Canada/Germany treaty Social Security has no input** - **DONE 2026-11-26**, see Part 4. (hist L2993)
17. **Active-business disposition gains only removable by override** - **DONE 2026-11-26**, see Part 4. (hist L3010)
18. **Form 2210 underpayment interest rate - yearly refresh** - 7% is right for TY2025; refresh with the TY2026 rates (owner 2026-07-14). (hist L3646-3664, hist L7245-7266)
19. **OCR-content fallback for other statement types** (OCR extraction) - The text says to wait for user reports; still W-2 only (OcrContentFallback.extractMissingW2Fields); statements area on hold. (hist L4984-4998)
20. **Spatial OCR using word polygons** (OCR extraction) - Build only if the current fallback fails on real W-2s; none reported. (hist L5000-5014)
21. **Account phone-change save e2e** (Header dialogs e2e) - Blocked from outside the code: needs a second Firebase test phone. (hist L5066)
22. **Real card processor for the payment dialog** (Payments) - Waits for monetization go-live (the text says "High once monetization goes live; Low today"); still a demo UI. (hist L5115-5127)
23. **Visual check of statement PDF overlay alignment** - **OBSOLETE 2026-11-27, moved to Part 3** (owner: the statements are pure HTML/CSS). The April 2026 note described image overlays; today every statement screen draws the form in HTML/CSS (e.g. 1099-INT `irs-statement form-1099int-html`, K-1 `k1-html-statement`) with real inputs in the cells - no picture behind them, so nothing can be misaligned. The old `<img>` overlay markup survives only inside `*ngIf="false"` blocks (SSA-1099, 5498, 3921, 8606) and in the 2026-04-29 `.bak` copies; never rendered. (hist L5669-5686)
24. **Shared FE/BE statement catalog** (Deep-pass) - Owner deferred: the Statements section is under active development; drift-guard pins added. (hist L6454)
25. **PDF vs PNG extraction differences in 18 fixtures** (Statement render differences) - Owner parked 2026-10-05 (statement upload feature on hold). (hist L7970-8039)
26. **K-1 foreign taxes on Form 1116** (statement sweep 2026-12-01) - Schedule K-1 (1065) box 21 and (1120-S) box 16 code F are read into Form 1116 as one passive-category row (design of 2026-11-16); the 2025 instructions for both say "Don't use this amount to complete your Form 1116 ... See Schedule K-3". **DONE 2026-12-01 (owner: "always follow IRS instructions")** - no longer read into Form 1116; notice FORM_1116_K1_FOREIGN_TAXES_USE_K3 asks for the K-3 amounts. K-1 (1041) box 14 code B kept.

---

## 3. No action — decisions, accepted limits, out of scope, obsolete

- **P23 Visual check of statement PDF overlay alignment** (moved from Part 2, 2026-11-27) - obsolete: the statement screens are pure HTML/CSS, not image overlays; the overlay code left in `*ngIf="false"` blocks and `.bak` files is never rendered.
Kept so the reasoning isn't lost; nothing to build. Grouped by the old file's section.

**Closed since the reorganization**

- 1A-2 Kiddie-tax child AMT exemption limit (old §59(j)) - not a 2025 rule: the 2025 Instructions for Form 6251 (line 5 Exemption
  Worksheet: $88,100 / $137,000 / $68,500, phase-out above $626,350) and Instructions for Form 8615 (AMT paragraph) give no child limit,
  so a child's own return correctly uses the normal exemption. Closed 2026-11-23 (owner). (hist L2844)
- 1A-10 Form 5695 "other doors" $250-per-door cap - not a defect: the 2025 Form 5695 line 19 caps only the most expensive door
  (19c, $250) and the total (19h, $500); line 19e (all other doors, one amount) takes 30% with no per-door cap, as the app does.
  The result always equals §25C(b)(2)'s $250 per door / $500 total: if the top door is under the $250 cap every other door is too,
  and if it reaches $250 the $500 total leaves at most $250 for the rest. Closed 2026-11-23 (owner). (hist L2858)
- 1A-16 Refund under $1 - cannot occur: the app rounds to whole dollars (roundMoney, WHOLE_DOLLAR), so line 34 =
  roundMoney(line 33 - line 24) and line 35a = roundMoney(line 34 - line 36) is $0 (no refund) or at least $1; the 2025 i1040 states
  no sub-$1 rule. Closed 2026-11-23 (owner). (hist L6611, L6695)


**Credits after disallowance (8862)**

- Lines 14-16 exception answer - Checked 2026-11-16 against i8862: not a gap. (hist L71-73)

**Estimated tax payments**

- Old uploads lack 2024 refund applied - Closed 2026-11-16 by owner: only test uploads, no change. (hist L82-84)

**Schedule R**

- Workers' comp in line 13a - CLOSED 2026-11-17, no change needed (Pub. 915). (hist L365-370)

**Homebuyer credit repayment (5405)**

- Form 5405 not produced - CLOSED 2026-11-18: 2024 was the last year to file it. (hist L433-434)
- Joint 2024 spouse halves - CLOSED 2026-11-18 with the above (Form5405Repayment.LAST_YEAR). (hist L435-440)

**Kiddie income (8615)**

- Child required to file check - Checked 2026-11-13: always met when Form 8615 applies; legacy household copy note only. (hist L603-607)

**Additional deductions (Sch 1-A)**

- Statements confirmation on Family Head only - Design note: covers both spouses. (hist L629)

**Household employees (Sch H)**

- Quarter test, fiscal year, W-2, states - Owner closed 2026-11-20, no change. (hist L644-645)
- Schedule H preview drawing differences - Schedule H is done; minor drawing differences left as drawn. (hist L646-648)
- Worksheet 2 rates and credit reduction states - Explanation of current behavior. (hist L656)

**Foreign income (2555)**

- Notice 2025-16 figures checked - Verification record; all match. (hist L725-727)

**Archer MSA / LTC (8853)**

- Line 6a / 10 override - Owner closed 2026-11-19, no change. (hist L739-740)

**HSA (8889)**

- Line 14b code 2 amounts - Owner closed 2026-11-19: no double count. (hist L756-759)

**Self-employment tax options**

- Carryovers are a household total - Documented behavior; MFS legs use SeCarryMfs since 2026-11-13. (hist L999-1002)

**Business income (Sch C)**

- No-business advisory blank TIN - Documented behavior; separate-return SSN excluded since 2026-11-11. (hist L1052-1053)

**IRS deviations header**

- Section status, method and severity explanation - explanation only; status line says all fixed or closed except the held items listed separately (hist L1207-1224)

**IRS dev high-severity follow-ups**

- 1098-T / 1095-A / 1099-Q not person-filtered - by design: ReturnStatementOwners.java:40-45 documents why these families are excluded (hist L1259)

**IRS dev mappings 1099-B/DA/S**

- D-1099-s-4: 1099-S screen uses Rev. Dec 2026 box numbering - HELD as no change needed: values are correct, renumbering would change a statement form's structure (hist L2122)

**IRS dev mappings 1098 family**

- QLAC dollar limit ($210,000 vs $200,000 indexed) not used - CLAUDE.md records Form 1098-Q / QLAC cap as out of scope (issuer enforces the cap); the app only leaves the QLAC value out of the RMD base (TRCS:37937) (hist L2261-2262)

**Round-2 QA B**

- B8: Schedule SE rounds line 4a to whole dollars before the line‑4c - decision record: DECIDED 2026-10-18: keep (hist L2439)
- B11: Schedule SE line 12 rounding: the engine rounds every line (H&R - decision record: DECIDED 2026-10-18: keep (hist L2442)
- B13: Form 2210 per‑column rounding: each penalty slice is rounded to cents - decision record: DECIDED 2026-10-18: keep (hist L2444)
- B19: Allocated tips as qualified tips: Schedule 1-A takes Form 4137 line - decision record: DECIDED 2026-10-18: keep (hist L2450)

**Round-2 QA D H&R Block findings**

- Form 4972: H&R Block prints line 5a although Part III is used - H&R Block's own behaviour, not an app bug; recorded so the tester expects it (hist L2591)
- QCD $108,000 cap not applied by H&R Block (sc_00062, as round-1 sc_00264). - H&R Block's own behaviour, not an app bug; recorded so the tester expects it (hist L2592)
- Below-fair-rent rental to a relative: H&R Block allowed a 5,400 loss in - H&R Block's own behaviour, not an app bug; recorded so the tester expects it (hist L2593)
- Charitable: H&R Block deducted market value where basis applies (sc_00113 B, sc_00114 - H&R Block's own behaviour, not an app bug; recorded so the tester expects it (hist L2594)
- sc_00058: graded 4a blank; if H&R Block prints 25,000 that row fails. - H&R Block's own behaviour, not an app bug; recorded so the tester expects it (hist L2595)
- §30D MSRP cap: H&R Block never asks the MSRP — sc_00175 Runs - H&R Block's own behaviour, not an app bug; recorded so the tester expects it (hist L2596)
- MFS Social Security lived apart all year: guided mode cannot express it - H&R Block's own behaviour, not an app bug; recorded so the tester expects it (hist L2597)
- H&R Block grants head of household from the status radio alone (run - H&R Block's own behaviour, not an app bug; recorded so the tester expects it (hist L2598)
- Schedule R box 2 (under 65, disabled): round 1 found the guided - H&R Block's own behaviour, not an app bug; recorded so the tester expects it (hist L2599)
- Part II-B of Schedule 8812 (3+ children) and Form 8582 aggregation across - H&R Block's own behaviour, not an app bug; recorded so the tester expects it (hist L2600)
- H&R Block 2025 has no Form 8834, 8911 or 8912 - H&R Block limitation; scenarios sc_00201-00203 reworked 2026-10-15 so those rows are ungraded (hist L2601)
- Expected H&R Block deviations for sc_00211-00220 - H&R Block's own behaviour, not an app bug; recorded so the tester expects it (hist L2602)
- Expected H&R Block deviations for sc_00221-00230 - H&R Block's own behaviour, not an app bug; recorded so the tester expects it (hist L2603)
- Expected H&R Block deviations for sc_00231-00240 - H&R Block's own behaviour, not an app bug; recorded so the tester expects it (hist L2604)
- Expected H&R Block deviations for sc_00241-00250 - H&R Block's own behaviour, not an app bug; recorded so the tester expects it (hist L2605)
- Expected H&R Block deviations for sc_00251-00260 - H&R Block's own behaviour, not an app bug; recorded so the tester expects it (hist L2606)
- Expected H&R Block deviations for sc_00261-00270 - H&R Block's own behaviour, not an app bug; recorded so the tester expects it (hist L2607)
- Expected H&R Block deviations for sc_00271-00280 - H&R Block's own behaviour, not an app bug; recorded so the tester expects it (hist L2608)
- Expected H&R Block deviations for sc_00281-00290 - H&R Block's own behaviour, not an app bug; recorded so the tester expects it (hist L2609)
- Expected H&R Block deviations for sc_00291-00300 - H&R Block's own behaviour, not an app bug; recorded so the tester expects it (hist L2610)
- Expected H&R Block deviations for sc_00301-00310 - H&R Block's own behaviour, not an app bug; recorded so the tester expects it (hist L2611)
- Expected H&R Block deviations for sc_00311-00320 - H&R Block's own behaviour, not an app bug; recorded so the tester expects it (hist L2612)
- Expected H&R Block deviations for sc_00321-00330 - H&R Block's own behaviour, not an app bug; recorded so the tester expects it (hist L2613)
- Expected H&R Block deviations for sc_00331-00340 - H&R Block's own behaviour, not an app bug; recorded so the tester expects it (hist L2614)
- Expected H&R Block deviations for sc_00341-00350 - H&R Block's own behaviour, not an app bug; recorded so the tester expects it (hist L2615)
- Expected H&R Block deviations for sc_00351-00360 - H&R Block's own behaviour, not an app bug; recorded so the tester expects it (hist L2616)
- Expected H&R Block deviations for sc_00361-00370 - H&R Block's own behaviour, not an app bug; recorded so the tester expects it (hist L2617)
- Expected H&R Block deviations for sc_00371-00380 - H&R Block's own behaviour, not an app bug; recorded so the tester expects it (hist L2618)
- Expected H&R Block deviations for sc_00381-00390 - H&R Block's own behaviour, not an app bug; recorded so the tester expects it (hist L2619)
- Round 1's H&R Block run of sc_00210 showed no EIC (owed 1,695) - H&R Block's own behaviour, not an app bug; recorded so the tester expects it (hist L2620)
- MFS rental special allowance: if H&R Block never asks at any time - H&R Block's own behaviour, not an app bug; recorded so the tester expects it (hist L2621-2622)

**Round-2 QA E housekeeping**

- GitHub collaborator invite for us-tax-hrb2025 - owner skipped the invite 2026-10-22 (hist L2630-2631)
- Scenario commit messages state wrong check counts - record only; spreadsheets are right and history.md records each slip (hist L2632)
- sc_00213-00217 check count and Lasser section slips - record only; corrected in d960e8d (hist L2634)
- sc_00223 commit message check count wrong - record only (hist L2635)
- sc_00242 commit message check count wrong - record only; empty correction commit 3f15ba8 (hist L2636)
- sc_00253 commit message check count wrong - record only; correction commit 3697d71 (hist L2637)
- sc_00265 commit message check count wrong - record only; correction commit 2acf984 (hist L2638)
- sc_00274 check count and memory-quoted citations - record only; correction commits dbae606 / e0b47d1 / 96dd742 (hist L2639)
- Stale bug claims in us-tax-hrb _repro_progress.md - file in another repo with no remote, deliberately not edited; claims superseded (hist L2640)
- sc_00282 check count; 2025 texts not added as PDFs - record only; docs/IRS-Forms now also holds f1040sh.pdf / i1040sh.pdf (hist L2643)
- sc_00297 check count and memory-quoted IRC 1031(b) - record only; replaced in b16472c (hist L2645)
- irs_text f3800.txt was the 2024 form - already replaced with the 2025 form by sc_00293 (50f5651); line numbers unchanged (hist L2646)
- sc_00302 check count and memory-cited statutes - record only; fixed in 56fb3a0 (hist L2647)
- sc_00314 check count and memory-quoted citations - record only; replaced in 2c4ac1e (hist L2648)
- sc_00329 check count and IRS publication typos - record only; correction commit 8186254 (hist L2649)
- sc_00333 check count and round-1 Lasser citations - record only; correction commit 4d55517 (hist L2650)
- Round-1 Lasser citations corrected by sc_00341-00350 - record only; its 'still untracked PDFs' remark is obsolete (committed 2026-10-23, line 2642) (hist L2651)
- Round-1 Lasser citations corrected by sc_00351-00360 - record only (hist L2652)
- sc_00366 check count and Lasser citations - record only; noted in sc_00367 commit 5c7571c (hist L2658)
- sc_00371-00380 citations; line5abc spec changed not run - record only; line5abc-pension-withdrawals.spec.ts has since been run green (history.md:156, :5095) (hist L2659)
- sc_00381-00390 Lasser citations and ungraded conventions - record only (hist L2660-2661)

**MAGI audit LOW**

- Form 8863 spouse-side PR/4563 add-backs - Verified non-issue: household-total fields on the taxpayer form by design. (hist L2791-2794)
- Historical LOW list (#8-#10) - Marked superseded; all three resolved above. (hist L2796-2804)

**Verification sweep: correct-as-is**

- AMT NOL / ATNOLD line 2f - Correct as-is; separate AMT NOL track is an accepted narrow edge. (hist L2827)
- Form 8606 nondeductible advisory text - Compute complete; only a trivial text nudge, accepted. (hist L2828)
- 461(l) carryforward and negative Form 8978 - Confirmed correct earlier. (hist L2829)

**Verification sweep: needs field**

- Form 4972 Part III page-3 worksheets - No effect on the filed return; recommended won't-do. (hist L2838)

**Capital gains audit**

- Special-rate gain auto-extraction findings #6/#10-#12 - Closed: already covered by designation fields; the extraction is a convenience only. (hist L2866)

**QBI audit**

- De-minimis SSTB safe harbor not automated - Accepted for self-filing: the user answers the SSTB question. (hist L2870)

**QBI audit 2026-08-01**

- Null W-2 wages above threshold treated as $0 - Deliberate and IRS-correct; at most an optional advisory. (hist L2875)
- F-E duplicate of SSTB dilution - Duplicate of #6 (now done). (hist L2877)

**Form 8959 audit**

- Whole-dollar rounding of the 0.9% lines - Ambiguous, left as-is; lines 13/17 are now rounded per line anyway. (hist L2884)

**Line 16 audit**

- 16.md stale bits and LOW notes - MFS typo fixed; the rest are unreachable or doc-only notes. (hist L2893)

**PTC audit**

- Stale-item correction note - Explanation that the neighbouring items were already fixed. (hist L2899-2907)

**EIC audit**

- LOW edges (relationships, Medicaid waiver, etc.) - Documented and accepted limitations. (hist L2985)

**Social Security re-audit**

- MFS residence flag scoping - Verified false positive. (hist L2994)

**NIIT audit**

- Lines 1/2 business carve-out and line 3 default - Documented as defensible; overrides are available. (hist L3014)

**SE plan, Form 4797**

- Activate the Form 6252 statement mapper - Superseded: installment sales now come from personal forms through Form6252Compute.sales(); the statement mapper is left dormant on purpose (Form6252Mapper.formIds returns an empty set). (hist L3045)

**SE plan, SE health**

- Pub. 974 remaining simplifications (MFS, months ratio, split) - Documented, accepted simplifications. (hist L3046)

**SE plan, decisions**

- Owner scope and sequencing decisions of 2026-07-19 - Decision record; C4 depreciation engine marked COMPLETE. (hist L3050-3078)

**SE plan, §G**

- Registry hazards checklist - Reference checklist, not a work item. (hist L3318-3326)

**SE plan, §H**

- SQA acceptance targets with stale numbers - Reference only; coverage handled in C7d. (hist L3328-3343)

**SE plan, §I**

- Still out of scope after the plan - Out of scope by design. (hist L3345-3351)

**§199A rental QBI**

- Optional read-only display of the auto-included rental QBI - Optional enhancement; the double-entry residual is accepted. (hist L3486-3491)

**Form 5329**

- No default cap at the year-end account value - Intended conservative default; the IRS cap applies whenever the value is entered. (hist L3514-3516)

**MFS spouse forms**

- Form 4868 #46 spouse standalone extension edge case - Noted rare edge; the MFJ path is unchanged and no gap is named. (hist L3666)

**Dependent-own returns**

- Auto-offered core statement list and dependent_id on rows - Left out by owner choice; SSN matching works. (hist L3670-3697)

**Line 6d**

- Duplicate entry; optional radio-group UI polish - Superseded by the blocker; the radio group is optional polish, not a gap. (hist L3892-3933)

**Tips**

- Adequate-records options considered but skipped - Decision record; marked CLOSED with no action. (hist L4892-4913)

**Extraction UI**

- Show the missing-fields list after extraction - Owner does not want it; the review-before-save banner already exists; confidence bars are not possible today. (hist L5016-5037)

**Line 5**

- Pension wizard implementation plan (archived) - Archived plan for work marked Implemented at 5386. (hist L5392-5489)

**Line 1z**

- Single 8-way sub-line e2e test - Explicitly left open as a low-value nice-to-have; the 5-way test covers the sum. (hist L5569-5579)

**Header**

- Timestamp and Form 4852 note; 1040-X trigger out of scope - Timestamp and decision note only. (hist L5620-5621)

**Identification**

- Spouse identification live e2e pending credentials - Obsolete environment note; e2e runs routinely with shared credentials. (hist L5694-5696)

**Remaining work**

- Priority list intro narrative - Narrative only; the items are listed below. (hist L5700-5704)

**Priority 6**

- Schedule 8812 sidebar always visible - Deliberate section-wide TEMP toggle (shell.component.ts:1682+ `if (true /* ... */)`); a decision record. (hist L5907)

**Form 8888**

- IRA/HSA account types - Form 8888 only asks checking or savings; an IRA/HSA is a checking/savings-type account (i1040 lines 35a-d), so no change needed. (hist L5950)
- Routing number Mod-10 check - Decision record; the IRS does not validate it at filing. (hist L5951)

**Form 8862**

- EIC ban-period check - The IRS enforces bans administratively; accepted limit. (hist L5967)
- LLC not affected - Explanation only. (hist L5968)

**Schedule R**

- Physician / VA statement records - Records kept by the filer, not filed with the return; out of scope. (hist L6125)

**Line 26**

- MFS spouse form isolation - Explanation only; no code change needed. (hist L6137)
- Form 1040-ES voucher PDF - Next-year vouchers are not filed with the return (IRS-attachment scope rule). (hist L6139)

**Form 4868**

- Combat zone automatic extension - Out of scope; no form is filed. (hist L6150)

**Form 8911**

- Census-tract GIS lookup - Needs an outside lookup service; the user confirms eligibility (Form8911Stops). (hist L6258)

**Form 8912**

- Treasury credit-rate lookup - Outside data; the user enters the rate and the base credit is computed (Form8912DirectBondEntry). (hist L6270)
- CREB/QZAB unused-credit deduction - Decision record: no 2025 Form 1040 line for it; advisory FORM_8912_UNUSED_CREB_QZAB_CREDIT_DEDUCTIBLE. (hist L6271)

**Form 2555**

- Yearly update of high-cost housing limits - Recurring yearly maintenance note, not 2025 work. (hist L6304)

**Form 8839**

- G8 semantic field mapping check - Documentation only; no tax effect, and the pure-HTML preview replaced the PDF fill. (hist L6322)

**Output wiring / Line 5**

- Attach 1099-R with withholding - Paper attachment rule; the app is electronic self-filing only. (hist L6368)

**Output wiring / Line 8**

- Topic-hub UI for other incomes - Superseded by the screen-review rebuild (sectioned screen with less-common toggle and Clear). (hist L6394)

**Dependent return**

- Dependent return generation (cancelled) - Cancelled 2026-06-04; later superseded by the dependent_own multi-return build. (hist L6425-6432)

**Deep-pass**

- More frontend tests - Open-ended goal; 114 UI spec files now exist. (hist L6453)

**Line 31 gaps**

- G13 uncertain f1_29 PDF field for line 13d - Obsolete: Schedule 3 preview is now pure-HTML keyed by semantic names (form-tax-return-schedule3.component.ts:304-309 maps line13c/line13d by name), so the AcroForm short-name question no longer applies. (hist L6511)

**Refund deferred items**

- Form 8888 IRA/HSA/ESA/MSA account types - Premise wrong: the 2025 Form 8888 type box is only Checking/Savings (f8888_field_map_semantic.csv lines 1c/2c/3c), which matches the UI accountTypes at form-refund-and-amount-owed.component.ts:342. (hist L6693)

**Statement family check**

- RRB-1099 claim numbers not SSN-checked - Owner-approved deliberate skip (B94, 2026-10-20): StatementSsnRules.STATEMENT_SSN_RULE_SKIPS lists rrb-1099/rrb-1099-r with a guard test. (hist L6711)
- Form 8606 not SSN-checked - Out of scope by design (ownerRole, not recipient SSN). (hist L6715)
- Transactional schedules not SSN-checked - Out of scope by design (no recipient SSN field). (hist L6717)
- Child interest/dividends not SSN-checked - Out of scope by design (dependent-scoped storage). (hist L6719-6721)

**Form 8889/8853/4797 compute**

- Old user-fill stub write-up and effort table - Superseded history; all three forms are now computed. (hist L6761-6789)

**Pure-HTML view gaps**

- Gap 5 Schedule D placeholder fields - Blank by IRS design; documented as no action. (hist L6992-7000)

**Preserved legacy components**

- Keep four legacy refund screens (DO NOT DELETE) - Obsolete: the four components (form-direct-deposit, form-refund-allocation, form-apply-next-year, form-prior-year-tax) no longer exist and shell.component.ts mounts only form-refund-and-amount-owed (removed 2026-11-14, V478); the entry should be deleted. (hist L7004-7048)

**Form 4972 view gaps**

- 4972-3 page 3 worksheets - Recommended won't-do: three unbuilt records-only worksheets, never filed, zero return impact. (hist L7123-7136)

**Form 4972/8863 view gaps**

- Cumulative summary table - Stale summary of the gaps above, all now closed or won't-do. (hist L7226-7241)

**Multi-return items**

- Cross-request duplicate prepare() runs - Within-request fix done; the cross-request case is a decision to leave as-is (caching would risk stale results). (hist L7303)
- Line 20/31/32/33 test coverage - Verified essentially closed; no gap remaining. (hist L7305)

**Schedule A mortgage**

- Home-equity loan use-of-proceeds tracing - Decision record: user judgment, deliberately not computed. (hist L7307-7309)

**Schedule A charitable**

- Quid pro quo, donated car, appraisal cases - Pass-through by design (user enters net deductible amount). (hist L7316)

**SQA Tier B2**

- Intake-completeness flags not converted - Excluded by design (no IRS outcome to grade). (hist L7426-7430)
- Families already covered elsewhere - Already covered by existing scenarios. (hist L7432-7435)

**Section 465 at-risk**

- Pre-V225 carryforward provenance transition - Accepted, bounded and self-healing limitation; revisit only if it becomes material. (hist L7449-7473)

**Territory exclusions**

- Form 1116 reduction for excluded territory income - Advisory by design (TERRITORY_EXCLUSION_FOREIGN_TAX_CREDIT_REDUCTION_REQUIRED, TaxReturnComputeService.java:7575); the inputs it needs are not on a U.S. return. (hist L7619-7621)

---

## 4. Completed

One line per finished entry, with the evidence (class, migration, date). Grouped by the old file's section.

**Finished since the reorganization**

- P6 Farm rental EIN and QJV (2026-11-26, owner-approved option b, V585; be 3705ec69, UI 1fabc04): the EIN per farm rental (Form 4835
  "Employer ID number (EIN), if any", printed at the top); on a joint return the Family Head's farm rental asks whether it is the
  spouses' qualified joint venture and the Family Head's share (blank 50/50) - FarmRentalQjv divides every amount before the compute, so
  each spouse gets a Form 4835 (Form 4835 instructions, Qualified joint ventures) and Schedule E line 40 / Form 8582 are unchanged in
  total; the spouse's screen names the QJV farm rental. FarmRentalQjv (5 unit tests), e2e form4835-ein-qjv.spec.ts; 14 farm rental
  specs 55/55.
- P5 Schedule SE special situations on Self-employment tax options (2026-11-26, owner-approved option a, V584; be aa9a4949, UI d874c43):
  "Does the church provide the home itself (a parsonage)?" (Yes adds the home's fair rental value to Schedule SE line 2) and the value of
  meals and lodging for the employer's convenience (line 2) - 2025 Schedule SE instructions, Ministers; both left off with Form 4361, like
  the allowance. Form 2031: help only (an earlier election can't be revoked - answer No to Form 4361). Community income was already done
  (CommunityProperty). Chapter 11: a debtor with Schedule C / F income gets the blocking CHAPTER11_BUSINESS_INCOME_NOT_SUPPORTED_* (the
  estate's share of the business isn't split). ClergySeLine2 (5 unit tests), e2e schedule-se-clergy-line2.spec.ts; 29 SE specs 98/98.
- P4 Form 4562 elections on Depreciable assets (2026-11-26, owner-approved option a, V583; be 287ea8e0, UI e9b3a9c): line 18 general asset
  accounts (one answer per person, asked with a 2025 asset; ticks line 18 on each Form 4562 with an eligible 2025 MACRS asset; an asset
  placed in service and disposed of the same year stays out - Reg. 1.168(i)-1(c)(1)(i); a records advisory), the part of a listed asset's
  use that is leasing or pay to a more-than-5% owner or related person (a percent, not the planned Yes / No - the 50% test needs the
  amount) taken out of qualified business use for the more-than-50% test only, with the aircraft exception (Pub. 946 ch. 5; "Is it an
  aircraft?" - the 25% is figured, not asked), a class-wide method election advisory (IRC 168(b)(2)(D), (b)(5), (g)(7); bonus already
  had one), a note that Part V Section C (employer-provided vehicles) isn't supported. DepreciationElections (9 unit tests), e2e
  form-4562-elections.spec.ts; 49 depreciation specs 152/152. Later: selling an asset out of a general asset account (TY2026+).
- P9 Schedule E gaps on Rental & royalty income (2026-11-26, owner-approved option a, V582; be 8d2ddb79, UI 3bf9df5): lines A / B
  (Forms 1099; one answer per return - a joint return's line A is Yes when either spouse's is, line B No when either's is; No ->
  advisory SCHEDULE_E_FORMS_1099_NOT_FILED), line 1b type of property (1 single-family, 2 multi-family, 3 vacation / short-term,
  4 commercial, 8 other with its description -> advisory SCHEDULE_E_OTHER_PROPERTY_STATEMENT; land 5 and self-rental 7 keep priority),
  line 2 QJV box (joint return), line 43 now adds the K-1 box 2 rental real estate of a materially participating real estate
  professional (K1PassiveClasses repBox2). The address needed nothing (one line 1a box). ScheduleEQuestionsTest (10), e2e
  schedule-e-questions.spec.ts; 46 rental / Schedule E specs 143/143. Not included on line 43: Form 1041 K-1 rental real estate.
- P8 Schedule C gaps on Business income (2026-11-26, owner-approved option a, V581; be e9634db1, UI 4ae2e7f): 11 new questions,
  each shown only when it applies - line 1 Forms 1099-NEC explanation (box 1 > receipts; listed as the statement to attach), line 6 /
  Part V accounting-method change + section 481(a) adjustment (signed), line 24b fully deductible meals, line 9 five-or-more vehicles
  and per-vehicle leased / whole-lease / first-year standard mileage (No -> blocking SCHEDULE_C_STANDARD_MILEAGE_NOT_ALLOWED_*),
  Part V de minimis safe harbor ($2,500, $5,000 with an AFS; 2025 assets moved off Form 4562), line 31 prior-year unallowed
  passive loss (Form 8582, via PassiveBusinessLimit). Helper ScheduleCElections (19 unit tests), e2e schedule-c-elections.spec.ts;
  120 Business-income specs 404/404. Not added: notary income (already on Self-employment tax options), startup costs (already on
  Depreciable assets -> Amortization code 195; a note now says so), the section 174A research-costs rule.
- P10 Spouse's own 2024 Form 1040 upload (2026-11-28, owner-approved, V580; be 7c5ce228, UI 879c042): Last year 1040 on the Spouse
  tab - "How did your spouse file for 2024?" (jointly: a note + link to the Family Head's upload; their own return: the upload,
  filling only the spouse's blanks); the spouse's 2024 tax feeds Form 2210 line 8 (joint 2025: both added, JointPriorYearTax).
- 1E-49 Separate return previews after a reload (2026-11-27, owner-approved; be d9e868b1, UI 37742bc): GET /api/tax-return/{id}
  reads a dependent's own / MFS / HOH-split return's saved rows; the page loads it the first time a preview asks. Read-only.
- P2 Form 8615 preview (2026-11-27, owner-approved Stage A / B; be 698f0462, UI 4f70cf8): pure HTML/CSS from the 2025 IRS PDF, on the
  child's own return (the dependent's tab), filled by Form8615Fields - header incl. the parent's name / SSN / filing status, lines
  1-18 (12a / 12b only with line 7), the worksheet boxes. Note: multi-return-full-household runs near its 240 s limit (3.4 min alone).
- P11 Form 1040-X preview (2026-11-27, owner decision; UI 7d09f6c): removed from the Tax Return sidebar - the app doesn't
  amend filed returns (owner 2026-11-02). The blank preview component is kept unchanged, just not listed.
- Statement-screen cleanup (2026-11-27, owner-approved; UI 9f96342): 24 unused .bak copies (21,727 lines) and the never-shown
  *ngIf="false" overlay blocks (628 lines in 8606, 5498, 3921, RRB-1099-R, SSA-1099) removed; nothing on screen changed.
- P12 2025 Schedule SE template (2026-11-27, owner-approved exception; be 08aa7174, UI f70780d): the preview is drawn on the 2025
  IRS printing (docs/IRS-Forms/Schedule SE 2025.pdf) - only printed text changed (2025, $176,100, $7,240, $10,860 / $7,840); same
  fields and boxes; the 2024-text note removed. Owner reviewed the Stage A screenshots.
- 1D-48 Unreliable e2e tests (2026-11-27; be 8bd27fed): only D-6198-6 was flaky - the Form 8859 preview and
  withheld-income-not-reported never failed (the full regression's summary had no flaky count; their "(retries)" progress lines were
  misread). D-6198-6 failed in setup as the first test after a Maven build (dev-mode restart); reproduced; fixed in the helpers
  (globalSetup waits for /q/health/ready, clearUserData retries after waiting). 30/30 with no retries.
- 1A-47 Real estate professional 500-hour NIIT safe harbor for K-1 box 2 and Form 4835 farm rentals (2026-11-27, owner-approved
  option a, V579; be dedaa475, UI 4461ae1): the question inside the K-1 (1065 / 1120-S) material participation box and on the farm
  rental; without Yes the nonpassive box 2 / farm rental stays in NII; a rental K-1's section 1231 gain needs it for line 5b too.
  Not covered: K-1 (Form 1041).
- 1A-46 Form 8960 line 5b for installment sales, like-kind exchanges and business casualties (2026-11-27, owner-approved option a,
  V578; be 9f95c730, UI 7e0de60): one business-use question per item; the recognized gain or loss of an actively run business's
  (or a safe-harbor rental's) property comes off line 5b. Form8960OtherDispositions. Not covered: the section 1043 sale.
- K-1 blank material participation is passive (2026-11-27, owner-approved option a, follows 1A-6; be 7946c1eb): one rule,
  K1ParticipationBlank.passive (passive unless Yes), in isPassiveK1, K1PassThroughAmounts, K1Passive1231, Form8911Business; the 1A-6
  blocking flag stays.
- Real estate professional rentals (2026-11-27, owner-approved option a, V577; be cdf34905, UI 0c7b784): material participation
  must be answered Yes (a blank counted as Yes); NIIT excludes a nonpassive professional's rental only with the 500-hour safe harbor
  (new per-property question); a safe-harbor rental's sale comes off Form 8960 line 5b. RentalReProNiit. Not covered: K-1 rental
  real estate, Form 4835 farm rentals, the §1.469-9(g) grouping election.
- P17 Form 8960 active-business sales (2026-11-26, owner-approved option a; be 5bb387e3, UI 7ad3e5a): line 5a = Form 1040 line
  7a + Schedule 1 line 4 (the Form 4797 ordinary part was missing); line 5b backs out a Business property sale used in a materially
  participated Schedule C business or farm (with the 1A-7 K-1 amount). Not covered (typed line 5b): Form 6252 / 8824 / 4684
  dispositions of business property; rentals (the real estate professional fix, next). Form8960Line5bBusinessSales.
- P16 Social Security tax treaties (2026-11-26, owner-approved option b, V576; be 5937e059, UI 1f6e269): both Pub. 915 rules -
  Canadian / German social security of a U.S. resident is added to line 6a (Worksheet 1 line 1); a U.S. citizen living in Canada,
  Egypt, Germany, Ireland, Israel, Italy (also Italian), Romania or the UK has their benefits left out of lines 6a / 6b (all year, or
  the part received there). No Form 8833 (waived for social security). SocialSecurityTreaty; lines/6abcd.md §2.5.
- 1B-26 Territory filers' itemized deductions tied to one kind of income (2026-11-25, owner-approved option b, V569): per Schedule A
  line, the part tied to the excluded income isn't deducted, the part tied to U.S.-taxed income is in full, the rest is prorated
  (Pub. 570). TerritoryRelatedDeductions.
- 1B-25 Form 4972 for a beneficiary of more than one participant (2026-11-24, owner-approved option a, V568): one Form 4972 per
  participant's distribution, the taxes added on line 16 box 2; the screen switches between participants, the preview between copies.
  Form4972Participants.
- 1B-23 Form 8396 with more than one mortgage credit certificate (2026-11-24, owner-approved, V567): each other certificate figured
  on its own and added into the one Form 8396's lines 1 and 3 with the attached statement (Pub. 530). Form8396Rules.additional.
- 1B-22 K-1 at-risk suspended loss carried to next year automatically (2026-11-24, owner-approved option b, no form field):
  each partnership K-1's loss over its amount at risk is recorded and fills that K-1's blank box next year; the Suspended passive
  losses screen shows last year's amount read-only. K1AtRiskCarry.
- 1B-20 Foreign tax credit one-year carryback (2026-11-24, owner-approved option b, V566): this year's unused foreign tax goes to
  last year's excess limit first (typed, else last year's return here) and out of the carryforward, with a Form 1040-X advisory.
  Form1116Carryback.
- 1C-28 Form 1040 line 27b is ticked for clergy filing Schedule SE whose line 2 includes ministerial W-2 wages or a housing allowance
  over the limit (both also on line 1z); not under an approved Form 4361 (ClergyLine27b, V564; 2026-11-24). (hist L3086, L5979)
- 1B-24 Form 8859: when last year was a joint return and this year is married filing separately, last year's joint line 4 is no longer
  imported onto one return (the instructions give no split); advisory FORM_8859_JOINT_CARRYFORWARD_SPLIT on both returns asks each
  spouse to enter their own share (Form8859Rules.bridged / flag; 2026-11-24). (hist L6237)
- 1B-27 Foreign Earned Income Tax Worksheet line 2b is asked on the Foreign income screen (Family Head's copy, when the exclusion is
  claimed) and saved on Other tax items (feitwLine2bDisallowedDeductions, no new field; 2026-11-24). (hist L660)
- 1A-1 AMT: Form 6251 line 10 now adds all of Schedule 2 line 1z - the clean vehicle credit repayments (lines 1b/1c) figured after
  the AMT join line 10 and lower the AMT, line 17 and line 18 (AmtLine10Schedule2; 2026-11-22). (hist L2842)
- 1A-3 EIC investment income: the royalty tier (royalties + rental of personal property, Schedule 1 line 8l - 24b) and the
  passive tier are floored at $0 separately per Pub. 596 Worksheet 1 lines 10 / 13 (EicInvestmentIncomeTiers; 2026-11-23). (hist L2982)
- 1A-4 MFS blank recipient SSN: on a married-filing-separately return a one-person statement with no recipient SSN (and no name that
  settles its owner) is now a BLOCKING, overrideable STATEMENT_RECIPIENT_SSN_BLANK; other returns keep the advisory; each statement is
  counted once (ReturnStatementOwners; 2026-11-23). (hist L2876, L3016)
- 1A-5 Form 8959 blank filer SSN: on a return that is not joint, lines 1 / 14 / 19 leave out W-2s carrying another household
  person's SSN (the MFS list still holds the spouse's) and still count W-2s with no SSN (Form8959OwnW2s; 2026-11-23). (hist L2887)
- 1A-6 K-1 participation blank: a 1065 / 1120-S / 1041 K-1 with Part III amounts and no "materially participate" answer is a
  BLOCKING, overrideable K1_<form>_MATERIAL_PARTICIPATION_BLANK; an overridden blank stays nonpassive (K1ParticipationBlank;
  2026-11-23). (hist L3013)
- 1A-7 Form 8960 line 5b: with nothing typed, line 5b = -(the net section 1231 gains on K-1s answered "materially participated: Yes",
  1065 box 10 / 1120-S box 9, PTPs and other people's K-1s skipped), capped at Schedule D line 11 and line 7a (Form8960Line5bK1;
  2026-11-23). Known limit: a trading partnership's gain is backed out too - the help text tells the user to type line 5b. (hist L1255)
- 1A-8 Pub. 974 SE health / PTC solver: reads the same earned income as line 17 (Schedule C/F + K-1 SE earnings, Form 7206
  adjusted; SeDeductionsResult.earnedIncome), so a K-1-only partner with a Marketplace plan is coordinated (2026-11-23). (hist L1256)
- 1A-9 Form 8936: the new clean vehicle tentative credit is capped at $7,500 per vehicle with advisory
  FORM_8936_NEW_VEHICLE_CREDIT_OVER_7500 (NewCleanVehicleCap; 2026-11-23). (hist L2857)
- 1A-11 QBI §461(l) (option b): the disallowed excess business loss is added back on the QBI-loss activities pro rata (i8995 p.5),
  and carried into next year's QBI loss carryforward from last year's Form 172 (QbiExcessBusinessLoss; the Form 172 loader now
  loads excessBusinessLoss461lThisYear; 2026-11-23). Approximation: all of it enters next year's QBI. (hist L2872)
- 1A-12 Form 8962: each month is figured from its printed whole-dollar (a) / (b), and lines 24 / 25 add the printed (e) / (f)
  (2026-11-23). (hist L2977)
- 1A-13 Form 8615 line 9: the other children's 28%-rate / section 1250 gain on line 7 is taxed at 28% / 25% (each sibling's line 5
  split recorded by Form8615SiblingSlices, read by KiddieTaxParentReader; 2026-11-23). (hist L5855)
- 46 Royalty kind (V561, owner-approved field): automatic 15% percentage depletion for oil and gas only; other minerals typed (advisory);
  book / music / copyright / patent / other royalties get no depletion (a typed amount is left off, advisory); unanswered = none
  with ROYALTY_KIND_UNANSWERED (RoyaltyKind; 2026-11-23).
- 47 Form 8995 in a year with no income: a QBI loss carrying in now makes the form (taxable income before QBI null -> $0), so the
  loss carries on (2026-11-23).
- 1A-15 Form 2441 MFS: the spouse's earned income left blank with no spouse W-2 now blocks (overrideable)
  DEPENDENT_CARE_MFS_SPOUSE_EARNED_INCOME_LIMIT; 0 = nothing excluded (2026-11-23). (hist L3004)
- 1A-14 Oil and gas percentage depletion: 65% of taxable income limit (IRC 613A(d)(1)) with a re-run, the excess and each royalty
  property's year-end mineral basis carried to next year on Schedule 1 (V562; RoyaltyDepletionLimit / RoyaltyDepletionBridge;
  2026-11-23). (hist L2490)
- 1A-17 Territory filers: the tips / overtime excluded as Puerto Rico or American Samoa income come off before the Schedule 1-A caps
  (V563, asked only of territory excluders; TerritoryTipsOvertime; 2026-11-23). (hist L7609)


**Refund and amount owed**

- 2024 tax for Form 2210 line 8 asked as worksheet - V481, PriorYearTaxWorksheet; dependent copy prior-year-tax-dependent. (hist L5-10)
- Box E joint 2025 after separate 2024 returns - Both spouses' worksheets added since 2026-11-15 - JointPriorYearTax. (hist L11-14)
- Four legacy refund/prior-year screens removed - V478 removed components, shell entries, form ids and YAMLs. (hist L19-22)

**Dependent**

- Joint-return test for a married dependent - V479, DependentQualification.flagMarried with blocking flags. (hist L26-33)

**Foreign assets (8938)**

- Part III interest/dividends from Forms 1099-INT/DIV - Form8938Statements since 2026-11-13; other assets' items stay typed by design. (hist L37-40)
- Line 18 number of Forms 8621 typed - V482 forms8621Count, Form8938Parts.line18. (hist L41-43)

**Schedule 3 Part II**

- Line 13c Form 3800 elective payments - Explicit DONE 2026-11-15 (V487, Forms 7210/8933/7207); the remaining rare sub-cases block on purpose. (hist L53-57)
- Section 1341 advisories cleanup - Threshold flag removed and both-claimed made advisory 2026-11-12. (hist L58-60)

**Credits after disallowance (8862)**

- Line 8 child date of death printed - V488, DEPENDENT_DATE_OF_DEATH_INVALID. (hist L64-66)
- More people than form rows go on a statement page - "Form 8862 statement" page with FORM_8862_STATEMENT since 2026-11-16. (hist L67-70)

**Estimated tax payments**

- Legacy Prior Year Tax & Estimated Payments screen removed - V478. (hist L77-78)
- More than one payment per period - V489 pf_estimated_tax_extra_payment, EstimatedTaxPaymentDates.extras. (hist L79-81)

**Form 4852**

- Replaced W-2/1099-R matched by EIN or name - Form4852Replaces since 2026-11-12. (hist L88-89)

**Earned income credit**

- SSN valid for work checked - V490, SsnForWork. (hist L93-97)
- Married child rule for typed children - V480, EicInputs.marriedChildBarred. (hist L98-101)

**Retirement savings credit (8880)**

- Line 4 military pay and inherited IRA exclusions - V491, Form8880Inputs.excluded. (hist L105-108)
- Line 2 non-governmental 457(b) excluded - V492, Form8880Inputs.nonGovernmental457b. (hist L109-112)
- ABLE contributions stay typed with 5498-QA guide - Screen lists Forms 5498-QA and warns since 2026-11-16; typed by design. (hist L113-115)

**Foreign tax credit (1116)**

- Mutual fund foreign-source share of box 1a - V493, Form1116Inputs.withForeignSource. (hist L119-122)
- K-1 1120-S and 1041 foreign taxes read - Form1116Inputs.statementSources since 2026-11-16; K-1/K-3 income by category stays typed. (hist L123-126)
- AMT foreign tax credit without 59(a)(4) election - Form6251AmtFtc (V475) with carryover by year; other AMT adjustments to foreign income are a documented simplification. (hist L127-133)
- Line 3e uses gross business/rental income - Form1116Inputs.netToGross since 2026-11-12. (hist L134-135)
- Line 16 adjustments, loss accounts, lump-sum worksheet - V472 ForeignSourceBusinessLoss, Form1116LossAllocation, carryovers kind ftcloss, Form1116LumpSum; 904(f)(3) not asked (documented limit). (hist L136-151)
- Carryover kept in a deduction year - Form1116DeductionYear, FORM_1116_CARRYOVER_IN_DEDUCTION_YEAR since 2026-11-12/14. (hist L157-165)

**Additional deductions (13b)**

- 1099 tips amount asked - V494, Tips1099.withTipAmounts. (hist L169-172)
- Line 4c tips by employer worksheet - TipsByEmployer since 2026-11-12. (hist L173-174)
- W-2 box 14 tips and overtime - V495, W2Box14Answers. (hist L175-179)
- Business tips limit per business - V496, BusinessTipsLimit. (hist L180-183)

**Standard or itemized (Sch A)**

- Medical lodging for up to 4 travellers - MedicalLodgingLimit.MAX_PEOPLE. (hist L187-188)
- Territory W-2 tax deducted on Schedule A - V497, TerritoryW2s.deductOnScheduleA; split between separate returns not checked (minor). (hist L189-193)
- Part employer-paid coverage excess reimbursement share - V476, MedicalExcessShare. (hist L194-197)
- Private-foundation 30% limit capital gain property - Fixed 2026-11-12 (Pub. 526 Worksheet 2 line 20). (hist L198)
- Points through Pub. 936 Table 1 ratio - Fixed 2026-11-12. (hist L199-200)
- Mortgage over-limit question for blank average balance - V498, SCHEDULE_A_MORTGAGE_AVERAGE_BALANCE_NEEDED. (hist L201-204)
- MFS split of gambling losses and line 16 items - V477, MfsScheduleAAllocator. (hist L205-208)

**QBI deduction (13a)**

- Aggregation for farms and safe-harbor rentals - Cards with farm/rental keys since 2026-11-16. (hist L212-214)

**Premium tax credit (8962)**

- Line 2b from dependents' own returns - DependentOwnMagi since 2026-11-13; dependent without a return stays typed by design. (hist L218-222)
- Spouse's separate-return dependents MAGI - spousePtcDependentMagiEntries since 2026-11-16. (hist L223-227)

**Mortgage interest credit (8396)**

- Certificate reissued at a different rate - V499, Form8396Rules.reissue. (hist L231-234)
- Recapture on home sale via Form 8828 - FORM_8828_MCC_HOME_SOLD since 2026-11-12. (hist L235-237)

**Electric vehicle credit (8834)**

- Line 1 credit released from prior-year carryover - V500, FORM_8834_RELEASED_FROM_CARRYOVER; full Form 8582-CR sharing with other passive credits remains a documented simplification. (hist L241-245)

**Credit for tax credit bonds (8912)**

- Unused CREB/QZAB credit deduction - Warning only by owner decision - Form8912Carryforward. (hist L249-252)
- Pass-through CREB limit - V501, Form8912PassThrough. (hist L253-257)
- Form 1097-BTC monthly boxes - Form8912Statements.withMonthTotals. (hist L258-261)
- Old typed 1097-BTC rows removed - V502. (hist L262-264)

**Refueling credit (8911)**

- Line 3 business part to Form 3800 line 1s - Form8911Business since 2026-11-17. (hist L268-273)
- K-1 code AO passive credit limit - Form8911Business.limitPassive; prior-year disallowed passive credit has no entry (would need a new field, owner sign-off). (hist L274-278)
- Owner name/TIN and coordinates - V503, Form8911Business.ownerAndCoordinates. (hist L279-281)
- Basis reduction reaches depreciation - CreditBasisReduction, AssetCostCarry. (hist L282-286)

**Clean vehicle credit (8936)**

- Business-use part to Form 3800 line 1y - Form8936Business since 2026-11-17. (hist L290-292)
- Commercial clean vehicle credit - V504, Form8936Commercial. (hist L293-296)
- K-1 codes AY/AZ clean vehicle credits - K1VehicleCredits since 2026-11-17. (hist L297-301)
- 2024 MAGI from 2024 return here - Since 2026-11-11. (hist L302-303)
- 2024 MAGI tested against 2024 status - CleanVehicleRules.PRIOR_STATUS. (hist L304-305)
- Line 13g from household dependent answer - V505, CleanVehicleRules.withHouseholdDependent. (hist L306-308)
- Basis reduction reaches depreciation - CreditBasisReduction, AssetCostCarry. (hist L309-313)

**Prior-year minimum tax credit (8801)**

- Lines 1, 2, 14, 16 from last year's return - V474, Form8801PriorYearLines; depletion line 2m stays typed (documented). (hist L317-322)
- Part III and MTFTCE from last year - Form8801PriorYearLines, Form8801Mtftce. (hist L323-327)
- 2024 Form 1040-NR real property gain floor - V506, Form8801Rules.line10NrFloor. (hist L328-329)
- Bridge reads each return's own prior return - Since 2026-11-11. (hist L330-331)

**Investment interest (4952)**

- Lines 4a/4b from 1099-INT/DIV - FIXED 2026-11-17, Form4952StatementIncome. (hist L335-339)
- Investment interest asked on two screens - Closed 2026-11-17; V455 dropped the duplicate. (hist L340-344)
- AMT Form 4952 and line 4e election - CLOSED 2026-11-17: V507 Form4952Amt; 4e not supported by decision. (hist L345-352)
- Line 8 parts carried to activities - FIXED 2026-11-17, V508 Form4952ActivityInterest. (hist L353-358)

**Schedule R**

- Blank claim answer by age - ScheduleRByAge since 2026-11-12. (hist L362-364)
- Spouse first names on Part II line 2 - FIXED V509, ScheduleRSpouseNames. (hist L371-374)
- out_schedule_r keeps physician answers - FIXED V510, ScheduleRRowFields. (hist L375-378)

**General business credit (3800)**

- Carryforward per credit and year - FIXED V511, Form3800Carryforward. (hist L397-403)
- Line 7 exclusions - Form3800Line7 since 2026-11-12. (hist L404-405)

**Suspended passive losses (8582)**

- Per-K-1 disposition and typed carryovers - V471, K1PerActivity, V512 K1TypedCarryovers. (hist L409-422)
- Part V share per activity on full sale - FIXED 2026-11-18, PassiveCarryforwardByActivity.seed. (hist L423-429)

**Home energy credits (5695)**

- Joint occupants allocation - FIXED V513, Form5695JointOccupancy. (hist L444-451)
- Line 17e new-home construction - FIXED 2026-11-18, EnergyCreditInputs.withoutNewHomeConstruction. (hist L452-458)
- Form 5695 statement page - FIXED 2026-11-18, Form5695Statement. (hist L459-466)

**Education credits (8863)**

- No Form 1098-T exception for spouse's student - FIXED 2026-11-18, EducationCreditComputations.spouseStudentHas1098T. (hist L470-475)
- Screening fields shown again - FIXED 2026-11-18, EducationCreditsInputs.withNonresidentStatus. (hist L476-482)
- Third and later schools - FIXED V514; extra page 2 in preview not printed by owner decision. (hist L483-488)

**Business interest limit (8990)**

- Lines 6 and 10 two-pass; exempt release - Form8990TwoPass, Form8990Compute.releasedWhenExempt. (hist L492-496)
- Schedules A/B; gross receipts test - Schedules FIXED V515 (Form8990Schedules); gross receipts / excepted allocation CLOSED by owner. (hist L497-506)

**Mortgage subsidy recapture (8828)**

- Sale details from Form 1099-S - FORM_8828_FILLED_FROM_1099S since 2026-11-12. (hist L510-512)
- QSML adjustment; one home per year - QSML FIXED V516; one home CLOSED by owner. (hist L513-520)

**Low-income housing recapture (8611)**

- Line 2 worksheet; line 11 interest - Line 2 FIXED V517 Form8611Line2Worksheet; line 11 CLOSED (typed) by owner. (hist L524-531)

**Foreign assets (8938)**

- Parts III and IV not filled - Stale: Form8938Parts fills Part III and Part IV (V463, V482). (hist L535-536)
- Specified individual / NRA spouse joint asset - Form8938Compute handles a nonresident spouse (full value) since 2026-11-12; a nonresident filer doesn't use Form 1040. (hist L537-539)
- Additional page 2 and several issuers - FIXED V518, Form8938Parties. (hist L540-545)
- Any-time one-day total - FIXED V519, pf_form_8938.any_time_one_day_total. (hist L546-551)

**Injured spouse (8379)**

- "Injured Spouse" written on Form 1040 - FIXED 2026-11-19, notice FORM_8379_WRITE_INJURED_SPOUSE. (hist L555-557)
- Line 13b other income types listed - FIXED 2026-11-19, Form8379Notes. (hist L558-561)

**Noncash charity (8283)**

- Private foundation and related use - FIXED V520, Form8283Deduction. (hist L565-575)
- Section B Part II - FIXED V521, Form8283PartII. (hist L576-580)
- Conservation contributions on the list - FIXED 2026-11-19. (hist L581-584)
- Part III items $500 or less - FIXED 2026-11-19. (hist L585-587)
- Art appraisal and vehicle 1098-C match - FIXED 2026-11-19 (struck); certified historic structure not asked (minor). (hist L588-593)

**Kiddie income (8615)**

- 30% rule and qualified disability trust - FIXED V522, Form8615Line1.withEarnedIncomeRules. (hist L598-602)

**Additional deductions (Sch 1-A)**

- Tips SSN, specified service, TTOC, multi-business - V490, V523, V496; TTOC closed (no box). (hist L611-620)
- Overtime FLSA and W-2 box 14 - Out of date note; V495. (hist L621-623)
- Car loan obligor at death, lemon law - V456, V524; lemon law handled by help. (hist L624-628)

**Child's int. & dividends (8814)**

- A No to the election is saved - FIXED V525, Form8814Declined. (hist L633-636)
- 1099-OID, K-1, Alaska PFD, not-required-to-file - Since 2026-11-12, Form8814Required. (hist L637-640)

**Household employees (Sch H)**

- State disability payments; Puerto Rico - FIXED V526 and 2026-11-20; rest closed per 644. (hist L649-655)

**Other tax items**

- Section 962 election asked three times - FIXED V527, Section962Answer. (hist L662-666)
- PFIC joint Part V and section 453A interest - FIXED 2026-11-20 Form8621Spouses; Section453ALaterYear. (hist L667-676)
- Form 8960 5c messages and line 17h - Since 2026-11-12, Form8960Owners, Misc1099Income.applyLine17h. (hist L677-678)

**Lump-sum distributions (4972)**

- 403(b)/457 distributions listed - FIXED V528, Form4972NotQualified. (hist L682-685)
- Earlier rollover, 5% owner rules - FIXED 2026-11-20 in V528. (hist L686-687)

**US territory income (4563)**

- Ordinary W-2 for territory work - FORM_4563_EXCLUDED_WAGES_ALSO_ON_W2 since 2026-11-12. (hist L693-694)
- US government pay and 10-year rule - FIXED 2026-11-20, TerritoryExclusion.flagUsGovernmentWages. (hist L695-699)
- Line 6 more than four absences - FIXED 2026-11-20, TerritoryExclusion.flagExtraAbsences. (hist L700-702)
- Duplicate exclusion boxes on Additional deductions - Out of date; AdditionalDeductionsInputs.withFiguredExclusions. (hist L703-705)

**Foreign income (2555)**

- MFS spouse-leg messages and housing rule - Fixed 2026-11-11/12, SpouseLegFlags. (hist L709-711)
- Line 18 trips and housing locality - FIXED V529, Form2555Trips, Form2555Locality. (hist L712-720)
- Foreign SE net profit fill - ForeignSeNetProfit since 2026-11-12. (hist L721-724)

**Archer MSA / LTC (8853)**

- Spouse deductible and joint family limit - HsaMsaRules.forArcherRules, jointArcherFamilyLimit. (hist L731-734)
- Medicare Advantage MSA partial exception - FIXED V530, MaMsaException. (hist L735-738)
- Line 2 from 5498-SA; Medicare age check - Form5498SaChecks, MedicareAgeCheck. (hist L741-744)

**HSA (8889)**

- Line 6 on separate returns - MfsFormScoper.OTHER_SPOUSE_HSA_KEY. (hist L748-750)
- Line 3 rule 4 coverage change - FIXED V531. (hist L751-755)
- Line 18 last-month rule testing period - HsaLastMonthRule since 2026-11-13. (hist L760-762)
- Contributions vs 5498-SA; Medicare age - Form5498SaChecks, MedicareAgeCheck. (hist L763-767)

**Income adjustments (Sch 1 II)**

- Unread MFS lived-apart column - FIXED V532. (hist L771-773)
- Spouse-copy links on notes - Since 2026-11-11/12. (hist L774-776)
- Less common adjustments answer saved - FIXED V533. (hist L777-779)
- Old SE line 15-17 columns - FIXED V534. (hist L780-782)
- Line 24z rows - FIXED V535. (hist L783-785)

**Business casualties (4684 B)**

- Home used personally section 280A(c)(5) - FIXED V536, HomeUsedPersonally. (hist L789-794)
- Passive activity property - FIXED V537 (recurring case blocks by design). (hist L795-799)
- Mixed-use property split - FIXED V538, MixedUseSplit. (hist L800-804)
- Destroyed asset stops depreciation - CasualtyDisposedAssets, AssetCostCarry. (hist L805-814)
- Section 1033 postponement - FIXED V539, Section1033Postponement. (hist L815-821)

**Like-kind exchanges (8824)**

- Section 1245 parts given up - FIXED V540, Section1245PartsGain. (hist L825-828)
- Section 1252/1254/1255 property - FIXED V541. (hist L829-833)
- Intangible real property line 25c - FIXED V542. (hist L834-836)
- QI, default, reverse exchanges - FIXED V543, ExchangeMethod. (hist L837-841)
- Part IV section 1043 permitted property - FIXED V544. (hist L842-847)
- Incidental personal property - DONE 2026-11-20, question withdrawn; ExchangeMethod.incidental. (hist L848-854)
- Recourse vs nonrecourse debt - FIXED 2026-11-19 via help text. (hist L855-858)
- QOF deferral of exchange gain - FIXED 2026-11-19, Form8824Qof. (hist L866-870)
- Add property received to Depreciable assets - FIXED 2026-11-19, button on screen. (hist L871-878)
- Installment-note path recapture - Checked/fixed 2026-11-12 (Form 6252 line 9). (hist L879-881)
- Held for sale / personal home choices - FIXED 2026-11-19. (hist L882-885)

**Business property sales (4797)**

- At-risk widening and sale loss limit - AtRiskSaleLoss since 2026-11-12/14. (hist L889-896)
- MFS lookback replay - Fixed 2026-11-12. (hist L897-898)
- Disposed asset not reported; depreciation fill - DisposedAssetCheck, DepreciationAllowedFill. (hist L899-903)
- Section 1254 property - FIXED V545. (hist L904-910)
- Section 1239 related-party sales - FIXED V546. (hist L911-916)
- Timber section 631 - FIXED V547. (hist L917-922)
- Unharvested crops - FIXED 2026-11-19, UnharvestedCrop. (hist L923-927)
- K-1 section 1231 amounts, passive and at-risk - FIXED 2026-11-19/20, K1Passive1231, K1AtRisk.passiveCap, Form8582Notes.k1Gross. (hist L928-952)
- Condemnation section 1033 path - FIXED V548, Form4797Condemnation; two edge rules in help only. (hist L953-960)
- Line 1a 1099-S reconciliation - FIXED 2026-11-20, Form4797Fields.line1a; 1099-B proceeds for business property not in line 1a (minor gap). (hist L961-965)
- Section 1245 real property types - FIXED V549, Section1245RealProperty; rarer line 25 adjustments not asked. (hist L966-972)

**Depreciable assets (4562)**

- Depreciation engine follows return year - ReferenceData.computeYear(), section179Max. (hist L976-979)
- Other fixed-2025 tests follow return year - ComputeYearChecksTest since 2026-11-12. (hist L980-981)
- Earlier depreciation/amortization from last year - V473, DepreciationPriorYear. (hist L985-991)
- Amortization not on an activity reported - FORM_4562_AMORTIZATION_NOT_ON_AN_ACTIVITY since 2026-11-11. (hist L992)

**Self-employment tax options**

- Typed 0 honored by carry bridges - Fixed 2026-11-13. (hist L1003-1004)

**Farm rental (4835)**

- Farm rental depreciable asset type - FIXED 2026-11-20, FarmRentalAssets; amortization/AMT depreciation for farm rental left. (hist L1015-1022)
- Conservation carryover and 1099-G check - Since 2026-11-12. (hist L1023-1024)

**Farm income (Sch F)**

- QJV spouse material participation - FIXED V553, Wave2FieldsW4.markFarmQjv. (hist L1030-1035)
- Statement matching by SSN - Since 2026-11-11. (hist L1036-1037)
- Conservation excess carry - ConservationCarryBridge since 2026-11-13. (hist L1038-1044)

**Rental & royalty income**

- At-risk and passive carryover per property - V470, AtRiskCarryforwardByActivity, PassiveCarryforwardByActivity. (hist L1061-1069)

**Capital gain/loss**

- Unused 1099-DIV box 2a column - FIXED V551. (hist L1073-1075)
- Form 2439 in STATEMENT_PERSON_TIN - Since 2026-11-12. (hist L1076-1077)
- Reduced home sale exclusion per spouse - FIXED V554, JointHomeSaleMaximum. (hist L1078-1086)

**Screens with own Save button**

- form-dependents and dead components - DONE 2026-11-20 (dependents list, dead files removed). (hist L1091-1099)
- Filing status UI spec passes - Fixed 2026-11-12. (hist L1100-1102)

**Interest income spouse copy**

- Spouse copy missing four fields - DONE 2026-11-20 (struck heading). (hist L1104-1113)

**Sort sidebar sections**

- Alphabetical sidebar sort - DONE 2026-11-14, ShellComponent.sortByLabel. (hist L1115-1138)

**Date of birth / death logic**

- Revise DOB/DOD rules in UI and backend - Items 1-5 done 2026-11-12 (PersonDates, IdNumbers, IdentificationMapper); Deceased box FIXED V550. (hist L1160-1195)

**IRS dev shared root causes**

- Seven shared root causes behind many deviation ids - every id listed is marked FIXED in the tables below (person filter ReturnStatementOwners 2026-10-25, D-ui-1 parser, required forms produced) (hist L1225-1250)

**IRS dev highest severity**

- 36 high-severity deviation ids and duplicate/overlap list - all 36 FIXED 2026-10-25 (history.md); person-filter ids re-verified by mutation per their table rows (hist L1252-1283)

**IRS dev 1a**

- 9 deviation rows for 1a - every row marked FIXED/CLOSED 2026-10-25..28 (history.md) (hist L1287-1299)

**IRS dev 1c**

- 5 deviation rows for 1c - every row marked FIXED/CLOSED 2026-10-25..28 (history.md) (hist L1301-1309)

**1c**

- UI says employer EIN optional; compute blocks without it (MISSING_EMPLOYER_EIN_FORM_4137_) — form-tip-income-taxpayer.component.ts:1230 - closed marker: CLOSED 2026-11-20 (hist L1311-1314)

**IRS dev 1b**

- 7 deviation rows for 1b - every row marked FIXED/CLOSED 2026-10-25..28 (history.md) (hist L1315-1325)

**IRS dev 1e**

- 11 deviation rows for 1e - every row marked FIXED/CLOSED 2026-10-25..28 (history.md) (hist L1327-1341)

**IRS dev 1d**

- 7 deviation rows for 1d - every row marked FIXED/CLOSED 2026-10-25..28 (history.md) (hist L1343-1353)

**1d**

- se-tax-options.medicaidWaiverIncludeInSe adds whole 1d to Sch SE line 2 (TRCS:29210-29212) — not - closed marker: FIXED 2026-11-20 (hist L1355-1359)

**IRS dev 1f**

- 10 deviation rows for 1f - every row marked FIXED/CLOSED 2026-10-25..28 (history.md) (hist L1360-1373)

**IRS dev 1g**

- 9 deviation rows for 1g - every row marked FIXED/CLOSED 2026-10-25..28 (history.md) (hist L1375-1387)

**1g**

- 8919 screening + IRS-letter confirmation have no backend column (not persisted); code - closed marker: FIXED 2026-11-20 (hist L1389-1394)

**IRS dev 1h**

- 15 deviation rows for 1h - every row marked FIXED/CLOSED 2026-10-25..28 (history.md) (hist L1395-1413)

**IRS dev 1i**

- 3 deviation rows for 1i - every row marked FIXED/CLOSED 2026-10-25..28 (history.md) (hist L1415-1421)

**IRS dev 1z**

- 5 deviation rows for 1z - every row marked FIXED/CLOSED 2026-10-25..28 (history.md) (hist L1423-1431)

**IRS dev 2a**

- 4 deviation rows for 2a - every row marked FIXED/CLOSED 2026-10-25..28 (history.md) (hist L1433-1440)

**2a**

- Form 8814 line 1b added to parent's 2a — no 2025 source - closed marker: FIXED 2026-11-20 (hist L1442-1449)

**IRS dev 2b**

- 8 deviation rows for 2b - every row marked FIXED/CLOSED 2026-10-25..28 (history.md) (hist L1450-1461)

**2b**

- Sch 1 line 18 early-withdrawal penalty sums box 2 of every 1099-INT/OID - closed marker: FIXED 2026-11-20 (hist L1463-1469)

**IRS dev 3a/3b/3c (3a: no own deviation**

- 8 deviation rows for 3a/3b/3c (3a: no own deviation - every row marked FIXED/CLOSED 2026-10-25..28 (history.md) (hist L1470-1481)

**3a/3b/3c (3a: no own deviations)**

- child's 1099-DIV box 4 withholding may be credited on parent's 25b on - closed marker: CLOSED 2026-11-20 (hist L1483-1486)
- stale comment TRCS:19924 says legacy mode ignores recipient TIN; code filters - closed marker: FIXED 2026-11-20 (hist L1487-1489)

**IRS dev 4a/4b/4c**

- 18 deviation rows for 4a/4b/4c - every row marked FIXED/CLOSED 2026-10-25..28 (history.md) (hist L1490-1511)

**IRS dev 5a/5b/5c**

- 21 deviation rows for 5a/5b/5c - every row marked FIXED/CLOSED 2026-10-25..28 (history.md) (hist L1513-1537)

**5a/5b/5c**

- code D annuity income never reaches 8960 line 3 except typed override - closed marker: CLOSED 2026-11-20 (hist L1539-1542)

**IRS dev 6a/6b/6c/6d**

- 14 deviation rows for 6a/6b/6c/6d - every row marked FIXED/CLOSED 2026-10-25..28 (history.md) (hist L1543-1560)

**IRS dev 7a/7b (7b: none of its own)**

- 10 deviation rows for 7a/7b (7b: none of its own) - every row marked FIXED/CLOSED 2026-10-25..28 (history.md) (hist L1562-1575)

**7a/7b (7b: none of its own)**

- compute reads imported1099DivBox2aCapitalGainDistributionsTotal, mapper stores imported1099divBox2a…; importedPriorYearCapitalLossCarryoverTotal never written - closed marker: FIXED 2026-11-20 (hist L1577-1580)

**IRS dev 8 (Schedule 1 Part I)**

- 14 deviation rows for 8 (Schedule 1 Part I) - every row marked FIXED/CLOSED 2026-10-25..28 (history.md) (hist L1581-1598)

**IRS dev 9 / 11a**

- 10 deviation rows for 9 / 11a - every row marked FIXED/CLOSED 2026-10-25..28 (history.md) (hist L1600-1613)

**9 / 11a**

- Note: D-9-1: DUPLICATE of D-8-9 (manualOtherIncomeLine8) - closed marker: CLOSED 2026-11-20 (hist L1615-1617)
- KiddieTaxParentReader.java:285-290 uses another return's line 9 as "gross income" for qualifying-relative test - closed marker: FIXED 2026-11-20 (hist L1618-1624)

**IRS dev 10 (Schedule 1 Part II)**

- 16 deviation rows for 10 (Schedule 1 Part II) - every row marked FIXED/CLOSED 2026-10-25..28 (history.md) (hist L1625-1644)

**10 (Schedule 1 Part II)**

- INCOME_ADJUSTMENTS_MISSING_UPLOADED_ flags never fire (mapper doesn't save answers); 3 imported… keys never - closed marker: CLOSED 2026-11-20 (hist L1646-1649)

**IRS dev Schedule D / 8949**

- 14 deviation rows for Schedule D / 8949 - every row marked FIXED/CLOSED 2026-10-25..28 (history.md) (hist L1650-1667)

**IRS dev Schedule B / 8815**

- 11 deviation rows for Schedule B / 8815 - every row marked FIXED/CLOSED 2026-10-25..28 (history.md) (hist L1669-1683)

**IRS dev Schedule C / 8829 / 4562**

- 38 deviation rows for Schedule C / 8829 / 4562 - every row marked FIXED/CLOSED 2026-10-25..28 (history.md) (hist L1685-1726)

**IRS dev 4835**

- 10 deviation rows for 4835 - every row marked FIXED/CLOSED 2026-10-25..28 (history.md) (hist L1728-1741)

**4835**

- RENTAL_MFS_LIVED_APART_ALL_YEAR_UNANSWERED checks only rental properties, not farm rental - closed marker: CLOSED 2026-11-20 (hist L1743-1745)
- Sch E line 41 excludes K-1 royalties while Sch 1 line 5 - closed marker: CLOSED 2026-11-20 (hist L1746-1748)

**IRS dev 6252 (statement mapper Form625**

- 7 deviation rows for 6252 (statement mapper Form625 - every row marked FIXED/CLOSED 2026-10-25..28 (history.md) (hist L1749-1759)

**IRS dev 6781 (Form6781Mapper and Form4**

- 9 deviation rows for 6781 (Form6781Mapper and Form4 - every row marked FIXED/CLOSED 2026-10-25..28 (history.md) (hist L1761-1773)

**IRS dev 4684**

- 12 deviation rows for 4684 - every row marked FIXED/CLOSED 2026-10-25..28 (history.md) (hist L1775-1790)

**IRS dev 4797 (Form4797Mapper active bu**

- 16 deviation rows for 4797 (Form4797Mapper active bu - every row marked FIXED/CLOSED 2026-10-25..28 (history.md) (hist L1792-1811)

**IRS dev Schedule F / Schedule SE**

- 18 deviation rows for Schedule F / Schedule SE - every row marked FIXED/CLOSED 2026-10-25..28 (history.md); except D-sch-se-7 (HELD, own line) (hist L1813-1834)

**IRS dev Schedule E / 8582 / 6198**

- 30 deviation rows for Schedule E / 8582 / 6198 - every row marked FIXED/CLOSED 2026-10-25..28 (history.md) (hist L1836-1869)

**IRS dev 8606**

- 10 deviation rows for 8606 - every row marked FIXED/CLOSED 2026-10-25..28 (history.md) (hist L1871-1884)

**8606**

- e2e open-questions-b3-b33-b38.spec.ts 118 reads f8606?.line7 — wrong key, assertion can never fail - closed marker: FIXED 2026-11-20 (hist L1886-1889)
- sidebar lists Form 8606 taxpayer + spouse for every return incl. Single - closed marker: CLOSED 2026-11-20 (hist L1890-1894)

**IRS dev 4972**

- 9 deviation rows for 4972 - every row marked FIXED/CLOSED 2026-10-25..28 (history.md) (hist L1895-1907)

**IRS dev 2555**

- 14 deviation rows for 2555 - every row marked FIXED/CLOSED 2026-10-25..28 (history.md) (hist L1909-1926)

**IRS dev 2441 (credit side)**

- 9 deviation rows for 2441 (credit side) - every row marked FIXED/CLOSED 2026-10-25..28 (history.md) (hist L1928-1940)

**2441 (credit side)**

- Sc00384SqaScenarioTest / Hrb2025Sc00384Test seed personSsn/personName but compute reads qualifyingSSN — family check - closed marker: FIXED 2026-11-20 (hist L1942-1946)

**IRS dev 8839 (credit side)**

- 10 deviation rows for 8839 (credit side) - every row marked FIXED/CLOSED 2026-10-25..28 (history.md) (hist L1947-1960)

**IRS dev 8814**

- 5 deviation rows for 8814 - every row marked FIXED/CLOSED 2026-10-25..28 (history.md) (hist L1962-1970)

**IRS dev 461**

- 4 deviation rows for 461 - every row marked FIXED/CLOSED 2026-10-25..28 (history.md) (hist L1972-1979)

**IRS dev 172**

- 8 deviation rows for 172 - every row marked FIXED/CLOSED 2026-10-25..28 (history.md) (hist L1981-1992)

**IRS dev 982**

- 5 deviation rows for 982 - every row marked FIXED/CLOSED 2026-10-25..28 (history.md) (hist L1994-2002)

**IRS dev 8889**

- 10 deviation rows for 8889 - every row marked FIXED/CLOSED 2026-10-25..28 (history.md) (hist L2004-2017)

**IRS dev 8853**

- 8 deviation rows for 8853 - every row marked FIXED/CLOSED 2026-10-25..28 (history.md) (hist L2019-2030)

**IRS dev 2106 / 3903 / 7206**

- 18 deviation rows for 2106 / 3903 / 7206 - every row marked FIXED/CLOSED 2026-10-25..28 (history.md) (hist L2032-2053)

**IRS dev mappings: W-2 family**

- 9 deviation rows for mappings: W-2 family - every row marked FIXED/CLOSED 2026-10-25..28 (history.md) (hist L2055-2067)

**mappings: W-2 family**

- D-1a-3 extended: territory W-2 boxes never read (wages, box 2 tax, excess - closed marker: CLOSED 2026-11-20 (hist L2069-2071)

**IRS dev mappings: 1099-INT / OID / DIV**

- 6 deviation rows for mappings: 1099-INT / OID / DIV - every row marked FIXED/CLOSED 2026-10-25..28 (history.md) (hist L2072-2081)

**mappings: 1099-INT / OID / DIV**

- D-2b-3 narrower: TIN belonging to nobody in household → blocking STATEMENT_DOES_NOT_BELONG_TO_FAMILY (TRCS:13891-13910); - closed marker: CLOSED 2026-11-20 (hist L2083-2086)

**IRS dev mappings 1099-INT/OID/DIV**

- VOID, corrected-copy, box 9/13 and negative OID box 8 note - CLOSED 2026-11-22 owner decision (every statement is the latest copy; V559 drops void columns); box 9/13 fixed V557 (PrivateActivityBondPremium), negative OID box 8 fixed V558 (TipsDeflation) (hist L2087-2105)

**IRS dev mappings: 1099-B / DA / S**

- 14 deviation rows for mappings: 1099-B / DA / S - every row marked FIXED/CLOSED 2026-10-25..28 (history.md); except D-1099-s-4 (HELD, own line) (hist L2106-2123)

**IRS dev mappings: SSA-1099 / RRB-1099**

- 4 deviation rows for mappings: SSA-1099 / RRB-1099 - every row marked FIXED/CLOSED 2026-10-25..28 (history.md) (hist L2125-2132)

**mappings: SSA-1099 / RRB-1099**

- D-6a-3 reachable: SSA box 2 not required (form-ssa-1099.component.ts:228) - closed marker: CLOSED 2026-11-20 (hist L2134-2137)
- Medicare premiums never carried from SSA-1099/RRB-1099 box 11 (user must retype); blank - closed marker: CLOSED 2026-11-22 (hist L2138-2152)

**IRS dev CROSS-CUTTING (coordinator)**

- 1 deviation rows for CROSS-CUTTING (coordinator) - every row marked FIXED/CLOSED 2026-10-25..28 (history.md) (hist L2153-2157)

**IRS dev mappings: 1099-MISC / NEC / K**

- 28 deviation rows for mappings: 1099-MISC / NEC / K - every row marked FIXED/CLOSED 2026-10-25..28 (history.md) except D-sch-se-7b and D-k1-1041-11b-cp (own lines) (hist L2159-2190)

**IRS dev mappings 1099-MISC/NEC/K**

- D-k1-1041-11b-cp: community-property split vs full box 11B breakdown - fixed 2026-11-13: K1Form1041Items.java:272-296 uses the community factor for the check (history.md:2837); outstanding row is stale (hist L2188)

**mappings: 1099-MISC / NEC / K**

- box 4 of 1099-MISC/NEC/K → 25b, person-filtered only on MFS/dependent-own; credited even - closed marker: CLOSED 2026-11-22 (hist L2192-2198)
- 1099-MISC box 10 attorney proceeds / box 11 fish purchases not read - closed marker: CLOSED 2026-11-22 (hist L2199-2206)

**IRS dev mappings: 1099-R / RRB-1099-R**

- 11 deviation rows for mappings: 1099-R / RRB-1099-R - every row marked FIXED/CLOSED 2026-10-25..28 (history.md) (hist L2207-2221)

**IRS dev mappings 1099-R/RRB-1099-R**

- 1099-R box 4 and RRB-1099-R box 9 withholding person filter - ReturnStatementOwners.java:50 owns 1099-r by recipientTIN and rrb-1099-r by recipientIdNumber, so withholding follows the person filter; D-rrb-1099-r-1 FIXED 2026-10-26 (hist L2223-2224)

**IRS dev mappings: 1099-G / C / A / LTC**

- 15 deviation rows for mappings: 1099-G / C / A / LTC - every row marked FIXED/CLOSED 2026-10-25..28 (history.md) (hist L2225-2243)

**IRS dev mappings: 1098 family (1098-T**

- 11 deviation rows for mappings: 1098 family (1098-T - every row marked FIXED/CLOSED 2026-10-25..28 (history.md) (hist L2245-2259)

**IRS dev mappings: 1095-A / B / C (only**

- 13 deviation rows for mappings: 1095-A / B / C (only - every row marked FIXED/CLOSED 2026-10-25..28 (history.md) (hist L2263-2279)

**IRS dev mappings: Schedule K-1s (K-1 s**

- 17 deviation rows for mappings: Schedule K-1s (K-1 s - every row marked FIXED/CLOSED 2026-10-25..28 (history.md) (hist L2281-2301)

**IRS dev mappings: other statements (10**

- 15 deviation rows for mappings: other statements (10 - every row marked FIXED/CLOSED 2026-10-25..28 (history.md) (hist L2303-2321)

**YAML drift**

- 5329 contribution section and rental-income YAML missing - RESOLVED 2026-10-28: yamls/rental-income-taxpayer/spouse.yaml exist and 10-income-adjustments-taxpayer.yaml has the Form 5329 section (hist L2328-2329)

**Round-2 QA A**

- A1: Rental expenses are entered as the rental share; no annual totals - closed marker: DONE 2026-10-16 (owner-approved field). (hist L2340)
- A2: No lease-bonus field for oil & gas royalties - closed marker: DONE 2026-10-16 (owner-approved field). (hist L2341)
- A3: No QCD distribution date - closed marker: DONE 2026-10-16 (owner-approved field). (hist L2342)
- A4: Rental per-property material-participation control offers only "Yes" - closed marker: DONE 2026-10-16 (owner-approved). (hist L2343)
- A5: Same control lets a non-professional make a long-term rental nonpassive - closed marker: DONE 2026-10-16 (owner-approved field). (hist L2344)
- A6: No related-buyer question on a rental disposition - closed marker: DONE 2026-10-16 (owner-approved field). (hist L2345)
- A7: No input for a moving reimbursement exceeding costs - closed marker: DONE 2026-10-17 (owner-approved, no new field). (hist L2346)
- A8: Schedule 1 line 12: no category and no eligibility gates - closed marker: DONE 2026-10-17 (owner-approved fields, V294). (hist L2347)
- A9: Form 8853 line 1 not read from W-2 box 12 code - closed marker: DONE 2026-10-16. (hist L2348)
- A10: No Form 5329 Part VI (Archer MSA excess contribution 6%) - closed marker: DONE 2026-10-16 (owner-approved fields). (hist L2349)
- A11: Schedule A: no medical-reimbursement input and no line 5a breakdown - closed marker: DONE 2026-10-17 (owner-approved fields, V295). (hist L2350)
- A12: Mortgage points: one entry only - closed marker: DONE 2026-10-18 (owner-approved fields, V296). (hist L2351)
- A13: No sales-tax table, no real-estate day split, no mortgage date - closed marker: DONE 2026-10-18 (owner-approved fields, V297). (hist L2352)
- A14: Qualified disaster, line 38b and the 30%/50% bucket typed - closed marker: DONE 2026-10-18 (owner-approved fields, V298). (hist L2353)
- A15: Claim of right: deduction vs credit not compared - closed marker: DONE 2026-10-18 (owner-approved). (hist L2354)
- A16: No field to refuse an ineligible impairment-related item - closed marker: DONE 2026-10-18 (owner-approved fields, V299). (hist L2355)
- A17: Bond premium excess not limited to the bond's earlier interest - closed marker: DONE 2026-10-18 (owner-approved). (hist L2356)
- A18: Section 691(c) deduction is typed, not computed - closed marker: DONE 2026-10-18 (owner-approved). (hist L2357)
- A19: Form 8615: no age / support test - closed marker: DONE 2026-10-18 (owner-approved). (hist L2358)
- A20: Form 5695 Part I: no input for a utility subsidy that - closed marker: DONE 2026-10-18 (owner-approved). (hist L2359)
- A21: Unemployment: no input for a repayment of benefits received in an - closed marker: DONE 2026-10-16 (owner-approved field). (hist L2360)
- A22: Form 5329 exception 01 (age 55) accepted as entered - closed marker: DONE 2026-10-16 (owner-approved fields). (hist L2361)
- A23: No medical-mileage input - closed marker: DONE 2026-10-16 (owner-approved field). (hist L2362)
- A24: Interest with no Form 1099 still demands an upload - closed marker: DONE 2026-10-18 (owner-approved). (hist L2363)
- A25: MFS lived-with-spouse fact asked on several forms - closed marker: DONE 2026-10-18 (owner-approved). (hist L2364)
- A26: No spouse date of death: filing status after a death is - closed marker: DONE 2026-10-18 (owner-approved). (hist L2365)
- A27: No community-property allocation on MFS returns - closed marker: DONE 2026-10-19 (owner-approved). (hist L2366)
- A28: MFS lived-apart-all-year fact for the IRA ranges - closed marker: DONE 2026-10-18 (owner-approved). (hist L2367)
- A29: The pension form has no per-annuity (stream) inputs - closed marker: (hist L2368)
- A30: A line-1h disability pension is not carried into EIC earned income - closed marker: DONE 2026-10-16 (owner-approved; no new field). (hist L2369)
- A31: Form 8853 line 24 is a typed field only - closed marker: DONE 2026-10-17 (owner-approved; no new field). (hist L2370)
- A32: Schedule C meals have only the 50% rate - closed marker: DONE 2026-10-18 (owner-approved). (hist L2371)
- A33: SE long-term-care premiums: one age limit for everyone covered - closed marker: DONE 2026-10-19 (owner-approved). (hist L2372)
- A34: No car-loan interest in the Schedule C vehicle section - closed marker: DONE 2026-10-18 (owner-approved). (hist L2373)
- A35: Form 2210 penalty assumes every payment was made on its due - closed marker: DONE 2026-10-18 (owner-approved). (hist L2374)
- A36: QBI W-2 wages only from line 26 - closed marker: DONE 2026-10-18 (owner-approved). (hist L2375)
- A37: EIC after a disallowance: no reason / ban period - closed marker: DONE 2026-10-18 (owner-approved). (hist L2376)
- A38: Alimony: no input for a post-2018 modification adopting the TCJA - closed marker: DONE 2026-10-18 (owner-approved). (hist L2377)
- A39: IRA excess contributions: no "withdrawn by the due date" input - closed marker: DONE 2026-10-17 (owner-approved fields, V284). (hist L2378)
- A40: Section 962 deemed-paid credit has no section 78 gross-up / 80% - closed marker: DONE 2026-10-18 (owner-approved). (hist L2379)
- A41: General Rule annuity: expected return typed, no earlier-years recovery - closed marker: DONE 2026-10-17 (owner-approved fields, V285). (hist L2380)
- A42: Form 5329 line 2 exception limits need facts the form does - closed marker: DONE 2026-10-17 (owner-approved fields, V286). (hist L2381)
- A43: Form 1098 box 4 recovery capped at interest deducted - DONE 2026-10-18 V305 prior_year_mortgage_interest_deducted; residual split listed as its own TODO line (hist L2382)
- A44: One item per casualty event - closed marker: DONE 2026-10-18 (owner-approved). (hist L2383)
- A45: Medicaid waiver: one home-sharing answer for all care recipients - closed marker: DONE 2026-10-18 (owner-approved). (hist L2384)
- A46: NUA: no election, no sale split - closed marker: DONE 2026-10-17 (owner-approved fields, V287). (hist L2385)
- A47: Dividends with no Form 1099-DIV still demand an upload - closed marker: DONE 2026-10-18 (owner-approved). (hist L2386)
- A48: Seller-financed mortgage - no line 8b split, no seller identity, seller - closed marker: DONE 2026-10-18 (owner-approved). (hist L2387)
- A49: Rental §465 prior-year carryover is one form-level amount - closed marker: DONE 2026-10-16 (owner-approved field). (hist L2388)
- A50: Clergy housing allowance - no limit, excess never taxed - closed marker: DONE 2026-10-18 (owner-approved). (hist L2389)
- A51: CRP exclusion applied to anyone with a 2025 SSA-1099 - closed marker: DONE 2026-10-18 (owner-approved). (hist L2390)
- A52: Schedule H lines typed as totals - the $2,800 test and - closed marker: DONE 2026-10-19 (owner-approved). (hist L2391)
- A53: home office mortgage/taxes vs Schedule A double count - DONE 2026-10-18 V309; its 'STILL OPEN' line 17 split was later fixed by D-8829-4 (Form8829Line11Worksheet, TRCS:27084) (hist L2392)
- A54: HSA: no "excess withdrawn by the due date" input - closed marker: DONE 2026-10-17 (owner-approved fields, V288). (hist L2393)
- A55: Bonus depreciation keyed to the placed-in-service date - closed marker: DONE 2026-10-18 (owner-approved). (hist L2394)
- A56: Form 8283 rows have no property category - closed marker: DONE 2026-10-18 (owner-approved). (hist L2395)
- A57: Form 8938 has no year-end value - closed marker: DONE 2026-10-18 (owner-approved). (hist L2396)
- A58: Form 1099-Q taxable earnings derived and sent to Form 5329 - DONE 2026-10-17 V289 computeQtpTaxableEarnings adds to Form 5329 Part II line 5; the 'STILL OPEN ESA/QTP line 5' cross-reference is superseded (hist L2397)
- A59: Section 121 reduced exclusion typed as a cap - closed marker: DONE 2026-10-19 (owner-approved). (hist L2398)
- A60: Forms 1099-A / 1099-CAP / 1099-LS / 1099-SB derive nothing - closed marker: DONE 2026-10-19 (owner-approved). (hist L2399)
- A61: RMD not computed - closed marker: DONE 2026-10-17 (owner-approved fields, V290). (hist L2400)
- A62: Form 1099-PATR distributions not carried to Schedule F - closed marker: DONE 2026-10-19 (owner-approved). (hist L2401)
- A63: SS net repayment over $3,000: whole box 5 deducted, no method - closed marker: DONE 2026-10-17 (owner-approved fields, V291). (hist L2402)
- A64: Decedent's age 65 measured at December 31 instead of at death - closed marker: DONE 2026-10-18 (owner-approved). (hist L2403)
- A65: Schedule C line 36 is one typed net figure - closed marker: DONE 2026-10-18 (owner-approved). (hist L2404)
- A66: Section 1202 percentage typed separately from the code-Q row - closed marker: DONE 2026-10-18 (owner-approved). (hist L2405)
- A67: Section 1259 constructive sale: exception and term not applied - closed marker: DONE 2026-10-18 (owner-approved). (hist L2406)
- A68: ISO shares sold: AMT basis / line 2k typed by hand - closed marker: DONE 2026-10-19 (owner-approved). (hist L2407)
- A69: Roth conversion history: no year / taxable part - closed marker: DONE 2026-10-17 (owner-approved list, V292). (hist L2408)
- A70: Form 5329 exception 02 on an employer plan before separation - closed marker: DONE 2026-10-17 (owner-approved, no new field). (hist L2409)
- A71: IRA rollovers: no dates, one-per-year limit not applied - closed marker: DONE 2026-10-17 (owner-approved fields, V293). (hist L2410)
- A72: Foreign earned income: no way to keep it taxable without the - closed marker: DONE 2026-10-18 (owner-approved). (hist L2411)
- A73: Form 4797 Part IV recapture typed by hand - closed marker: DONE 2026-10-19 (owner-approved). (hist L2412)
- A74: Form 982 line 10a (basis of property) not computed - closed marker: DONE 2026-10-18 (owner-approved). (hist L2413)
- A75: QPRI ordering rule applied by hand - closed marker: DONE 2026-10-18 (owner-approved). (hist L2414)
- A76: Below-market gift loan interest (section 7872) typed by hand - closed marker: DONE 2026-10-18 (owner-approved). (hist L2415)
- A77: No bargain-sale-to-charity flow - closed marker: DONE 2026-10-18 (owner-approved). (hist L2416)
- A78: No worksheet for medical home improvements - closed marker: DONE 2026-10-18 (owner-approved). (hist L2417)
- A79: Mortgage debt of two vintages cannot be entered - closed marker: DONE 2026-10-18 (owner-approved). (hist L2418)
- A80: Form 8960 line 5c is taken without checking material participation - closed marker: DONE 2026-10-18 (owner-approved). (hist L2419)
- A81: Schedule 1-A line 4a: no Forms 4070 total in place of - closed marker: DONE 2026-10-18 (owner-approved). (hist L2420)
- A82: Schedule 1-A overtime: no way to separate the qualified half from - closed marker: DONE 2026-10-18 (owner-approved). (hist L2421)
- A83: RRB-1099-R box 3 not read; annuity starting date not used - closed marker: DONE 2026-10-17 (owner-approved behaviour, no new fields). (hist L2422)
- A84: Head of household not barred for a multiple-support-agreement dependent - closed marker: DONE 2026-10-18 (owner-approved). (hist L2423)
- A85: Qualifying-child tiebreaker taken as entered - closed marker: DONE 2026-10-18 (owner-approved). (hist L2424)
- A86: Form 8621 Part V figured by hand - closed marker: DONE 2026-10-19 (owner-approved). (hist L2425)
- A87: No per-month employer-plan eligibility for SE health insurance - closed marker: DONE 2026-10-18 (owner-approved). (hist L2426)

**Round-2 QA B**

- B1: Mortgage-limit proration uses an exact ratio; Pub. 936 Table 1 (optional) - closed marker: DONE 2026-10-18 (owner-approved, no new fields). (hist L2432)
- B2: §280A depreciation carryover figures are not pinned by any test (fill-if-shown - closed marker: DONE 2026-10-18 (owner-approved, test only). (hist L2433)
- B3: Archer MSA waiver of a missed RMD (Form 5329 Part IX - closed marker: DONE 2026-10-18 (owner-approved field, V348). (hist L2434)
- B4: Saver's credit "born after January 1, 2008" is a yes/no answer, - closed marker: DONE 2026-10-18 (owner-approved, no new field). (hist L2435)
- B5: §469(i)(5) allowance with no all-year answer now defaults to $0 (conservative, - closed marker: DONE 2026-10-18 (owner-approved). (hist L2436)
- B6: DONE 2026-10-21 (owner-approved). Form 2210 box D: optional withholding-timing section on - closed marker: DONE 2026-10-21 (owner-approved). (hist L2437)
- B7: Round-1 Sc00200SqaScenarioTest still pins the round-1 routing (code-3 pension on 5b, - closed marker: DONE 2026-10-18 (owner-approved, test only). (hist L2438)
- B9: DONE 2026-10-21 (owner-approved). Form 8912 carryforward to next year (V373; CREB - closed marker: DONE 2026-10-21 (owner-approved). (hist L2440)
- B10: section 179 carryover persisted and imported as next year's line 10 - DONE 2026-10-18 V345/V346 (importedPriorYearSection179Carryover); residual listed as its own TODO line (hist L2441)
- B12: EIC under the nonfarm optional method (fix 609d0c8d): the optional amount - closed marker: CLOSED 2026-10-18 - already done by fa03a3b4. (hist L2443)
- B14: Form 6252: the engine routes the filer's line 24 to Schedule - closed marker: DONE 2026-10-18 as a warning (owner-approved). (hist L2445)
- B15: §1341 credit (Schedule 3 line 13b) is a typed figure — - closed marker: DONE 2026-10-18 - already built by A15. (hist L2446)
- B16: §221(c) "allowable" vs the Form 1040 instructions' "aren't claimed": the engine - closed marker: DONE 2026-10-18 (owner-approved fields, V347). (hist L2447)
- B17: EIC earned income is assembled from W-2 box 1 + typed - closed marker: DONE 2026-10-18 (owner-approved). (hist L2448)
- B18: Medicaid waiver: one election field (includeQualifiedPaymentsInEarnedIncomeForEIC_ACTC) covers both credits. EIC Worksheet - closed marker: DONE 2026-10-18 as a calculated choice (owner-approved, no new field). (hist L2449)
- B20: Form 1098 box 4 with the prior-year itemizing question unanswered: the - closed marker: DONE 2026-10-18 (owner-approved). (hist L2451)
- B21: Should the statement‑upload gates exempt amounts that by nature have no - closed marker: CLOSED 2026-10-18. (hist L2452)
- B22: Rental §465 carryover when the property's amount at risk is blank - closed marker: DONE 2026-10-16 with A49: (hist L2453)
- B23: DONE 2026-10-18 (owner-approved). Property placed in service after 2015 (bonus-eligible, bonus - closed marker: DONE 2026-10-18 (owner-approved). (hist L2454)
- B24: DONE 2026-10-21 (owner-approved). Not another pass: with AUTO, the 8829 / - closed marker: DONE 2026-10-21 (owner-approved). (hist L2455)
- B25: DONE 2026-10-21 (owner-approved). FORM8814_LINE12_FOR_EIC saved/restored in prepare() with the B69/B80/B106 thread-locals; - closed marker: DONE 2026-10-21 (owner-approved). (hist L2456)
- B26: Forms 8824 and 6781 are transcription statements: Part III lines 17–25 - closed marker: DONE 2026-10-18 as a warning (owner-approved). (hist L2457)
- B27: DONE 2026-10-21 (owner-approved). Column (b) figured when blank on 13a (W-2 - closed marker: DONE 2026-10-21 (owner-approved). (hist L2458)
- B28: DONE 2026-10-22 (owner-approved). Line 4 looked up when blank from the - closed marker: DONE 2026-10-22 (owner-approved). (hist L2459)
- B29: HSA fix 0e471afe also subtracts Form 5329 line 44 (taxable distributions) - closed marker: DONE 2026-10-18 (test only). (hist L2460)
- B30: DONE 2026-10-22 (owner-approved). Line 5 Worksheets #1/#2/#3 in Form8615Line5Worksheets (old proportional - closed marker: DONE 2026-10-22 (owner-approved). (hist L2461)
- B31: Form 8828 line 15 (modified AGI) is typed (line15ModifiedAgi), not derived - closed marker: DONE 2026-10-18 (owner-approved, no new fields). (hist L2462)
- B32: DONE 2026-10-18 (owner-approved). Advisories QOF_DEFERRAL_MORE_THAN_GAIN and QOF_INVESTMENT_OUTSIDE_180_DAYS from the Form 8949 - closed marker: DONE 2026-10-18 (owner-approved). (hist L2463)
- B33: Form 8880 line 4 auto‑imports 1099‑R distributions but not 1099‑QA (ABLE) - closed marker: DONE 2026-10-18 (owner-approved). (hist L2464)
- B34: SS net repayment over $3,000 with itemized deductions: the engine takes - closed marker: CLOSED 2026-10-18 - already done by A63 (V291). (hist L2465)
- B35: DONE 2026-10-18 (owner-approved). macrsPercentages builds any Pub. 946 table (DB on - closed marker: DONE 2026-10-18 (owner-approved). (hist L2466)
- B36: DONE 2026-10-18 (owner-approved). Advisory RENTAL_UNDER_15_DAYS_INTEREST_AND_TAXES_NOT_DEDUCTED names the dropped mortgage interest and - closed marker: DONE 2026-10-18 (owner-approved). (hist L2467)
- B37: DONE 2026-10-22 (owner-approved). Linked by description + dates (both forms' own - closed marker: DONE 2026-10-22 (owner-approved). (hist L2468)
- B38: A code‑G IRA Form 1099‑R (direct rollover to an employer plan) - closed marker: DONE 2026-10-18 (owner-approved). (hist L2469)
- B39: DONE 2026-10-18 (owner-approved). Form1116QdAdjustment: foreign qualified dividends (1099-DIV box 1b where - closed marker: DONE 2026-10-18 (owner-approved). (hist L2470)
- B40: DONE 2026-10-18 (owner-approved). The full Notice 2025-16 Section 3 table (136 - closed marker: DONE 2026-10-18 (owner-approved). (hist L2471)
- B41: DONE 2026-10-18 (owner-approved). The high-tax kickout nets the apportioned deduction (line - closed marker: DONE 2026-10-18 (owner-approved). (hist L2472)
- B42: State refund worksheet: a blank priorYearStandardDeductionAvailable is read as 0, so - closed marker: DONE 2026-10-18 (owner-approved, no new field). (hist L2473)
- B43: The sc_00356 fix (880103b4) excludes church‑employee income's share of the ½‑SE - closed marker: DONE 2026-10-18 (owner-approved). (hist L2474)
- B44: The AOTC refundable bar (Form 8863 line 7) is decided from - closed marker: DONE 2026-10-18 (owner-approved, no new field). (hist L2475)
- B45: Form 4952 line 4e defaults to line 4d when netCapitalGainFromDispositionOfInvestmentPropertyLimit is - closed marker: DONE 2026-10-18 (owner-approved). (hist L2476)
- B46: DONE 2026-10-18 (owner-approved). K-1 dividends (1065 6a/6b, 1120-S 5a/5b, 1041 2a/2b) - closed marker: DONE 2026-10-18 (owner-approved). (hist L2477)
- B47: Pub. 936 Table 1 line 14 is rounded to three places; - closed marker: DONE 2026-10-18 with B1. (hist L2478)
- B48: Form 8960 line 9b is the filer's figure with no gate - closed marker: DONE 2026-10-18 (owner-approved). (hist L2479)
- B49: RRB‑1099‑R: the Simplified Method runs on the person's whole pension gross - closed marker: DONE 2026-10-18 (owner-approved). (hist L2480)
- B50: Part IV vehicle that fails a condition (used, no U.S. final - closed marker: DONE 2026-10-18 (owner-approved). (hist L2481)
- B51: DONE 2026-10-18 (with B40). Qatar - Doha 45,888 and Oman - - closed marker: DONE 2026-10-18 (with B40). (hist L2482)
- B52: Form 8621 1291TAX applies 37% to the user's total prior‑year allocation - closed marker: DONE 2026-10-21 under B74: (hist L2483)
- B53: DONE 2026-10-22 (owner-approved). Both Negative Form 8978 Adjustment Worksheets: 6l at - closed marker: DONE 2026-10-22 (owner-approved). (hist L2484)
- B54: SEHI ↔ PTC coordination is gated on marketplacePlan, whose UI label - closed marker: DONE 2026-10-18 (owner-approved). (hist L2485)
- B55: DONE 2026-10-19 (owner-approved: values, not structure). Lines 1 and 2a-2d are - closed marker: DONE 2026-10-19 (owner-approved: values, not structure). (hist L2486)
- B56: DONE 2026-10-19 (owner-approved). Settled: the engine's limit is right - the - closed marker: DONE 2026-10-19 (owner-approved). (hist L2487)
- B57: DONE 2026-10-19 (owner-approved, with B58). A standard-deduction filer's rental share of - closed marker: DONE 2026-10-19 (owner-approved, with B58). (hist L2488)
- B58: DONE 2026-10-19 (owner-approved fields, V350). Per-home inputs for the 2024 Worksheet - closed marker: DONE 2026-10-19 (owner-approved fields, V350). (hist L2489)
- B59: lease bonus cost depletion and recapture - DONE 2026-10-16 V275 (RoyaltyCostDepletionTest); residual gap listed as its own TODO line (hist L2490)
- B60: DONE 2026-10-19 (owner-approved fields, V351). Prior-year itemizing answers ignored / unreachable: - closed marker: DONE 2026-10-19 (owner-approved fields, V351). (hist L2491)
- B61: DONE 2026-10-19 (owner-approved). Form 8829 casualty losses moved from the operating - closed marker: DONE 2026-10-19 (owner-approved). (hist L2492)
- B62: DONE 2026-10-19 (owner-approved). New input form "Household employees (Schedule H)" (Incomes, - closed marker: DONE 2026-10-19 (owner-approved). (hist L2493)
- B63: DONE 2026-10-19 (owner-approved). Line 25 = 0 on the line C - closed marker: DONE 2026-10-19 (owner-approved). (hist L2494)
- B64: DONE 2026-10-19 (owner-approved). Schedule SE line 1b now also subtracts Schedule - closed marker: DONE 2026-10-19 (owner-approved). (hist L2495)
- B65: DONE 2026-10-19 (owner-approved). The Schedule SE line 1b benefits check (personReceivesSocialSecurityBenefits - closed marker: DONE 2026-10-19 (owner-approved). (hist L2496)
- B66: CLOSED 2026-10-19 (owner-approved, not modelled). Pub. 517's fourth cap on the - closed marker: CLOSED 2026-10-19 (owner-approved, not modelled). (hist L2497)
- B67: DONE 2026-10-19 (owner-approved). Schedule C line 24b (meals x 50% / - closed marker: DONE 2026-10-19 (owner-approved). (hist L2498)
- B68: DONE 2026-10-19 (owner-approved field, V352 pf_business_vehicle.vin). Schedule 1-A Part IV: a - closed marker: DONE 2026-10-19 (owner-approved field, V352 pf_business_vehicle.vin). (hist L2499)
- B69: DONE 2026-10-19 (owner-approved). 2025 i7206: premiums not deductible on Schedule 1 - closed marker: DONE 2026-10-19 (owner-approved). (hist L2500)
- B70: DONE 2026-10-19 (owner-approved field, V353 pf_farm_activity.farm_w2_wages). A farm's QBI W-2 wages - closed marker: DONE 2026-10-19 (owner-approved field, V353 pf_farm_activity.farm_w2_wages). (hist L2501)
- B71: DONE 2026-10-19 (owner-approved). computeIsoAmtAdjustmentLine2i skips a Form 3921 whose box 2 - closed marker: DONE 2026-10-19 (owner-approved). (hist L2502)
- B72: DONE 2026-10-19 (owner-approved). mergeLine16TaxForms (joint return, both Other tax items forms) - closed marker: DONE 2026-10-19 (owner-approved). (hist L2503)
- B73: DONE 2026-10-19 (owner-approved). mergeLine16TaxForms (joint return): Form 8960 lines 5b, 6, - closed marker: DONE 2026-10-19 (owner-approved). (hist L2504)
- B74: DONE 2026-10-19 (owner-approved). ReferenceData.section1291TopRate(year) (IRC 1291(c)(2): 37% 2018+, 39.6% 2013-17, 35% - closed marker: DONE 2026-10-19 (owner-approved). (hist L2505)
- B75: DONE 2026-10-19 (owner-approved). ReferenceData.bonusRateForPlacedInService(date) (IRC 168(k): 50% before 9/28/2017, 100% to - closed marker: DONE 2026-10-19 (owner-approved). (hist L2506)
- B76: DONE 2026-10-19 (owner-approved). Form 4562 line 14 = the bonus assetDepreciationSection179AndBonus - closed marker: DONE 2026-10-19 (owner-approved). (hist L2507)
- B77: DONE 2026-10-19 (owner-approved). No new field - A73 priorYearBusinessUsePercent already existed. - closed marker: DONE 2026-10-19 (owner-approved). (hist L2508)
- B78: DONE 2026-10-19 (owner-approved, field added). adsRecoveryPeriod(asset, flags): typed adsRecoveryPeriodYears (V354) -> - closed marker: DONE 2026-10-19 (owner-approved, field added). (hist L2509)
- B79: DONE 2026-10-19 (owner-approved). form-depreciation-asset: the four single radios are native checkboxes - closed marker: DONE 2026-10-19 (owner-approved). (hist L2510)
- B80: DONE 2026-10-19 (owner-approved). withDerivedForm4797PartIv covers schedule_c / schedule_f / rental (rental - closed marker: DONE 2026-10-19 (owner-approved). (hist L2511)
- B81: DONE 2026-10-19 (owner-approved). mergeForm982Inputs(tp, sp, flags) feeds applySection108AttributeReduction and the line - closed marker: DONE 2026-10-19 (owner-approved). (hist L2512)
- B82: DONE 2026-10-19 (owner-approved). foreignEarnedIncomeBareKeys (un-prefix when spouseHadForeignEarnedIncome is present) at the - closed marker: DONE 2026-10-19 (owner-approved). (hist L2513)
- B83: DONE 2026-10-19 (owner-approved). Wording only: the home-sharing violation message is built - closed marker: DONE 2026-10-19 (owner-approved). (hist L2514)
- B84: DONE 2026-10-19 (owner-approved). Gates: uploadedAtLeastOne = statements on file OR either - closed marker: DONE 2026-10-19 (owner-approved). (hist L2515)
- B85: DONE 2026-10-19 (owner-approved). No IRS code exists for line 1h (2025 - closed marker: DONE 2026-10-19 (owner-approved). (hist L2516)
- B86: DONE 2026-10-19 (owner-approved). Q1: manual 1099 tips moved from line 4c - closed marker: DONE 2026-10-19 (owner-approved). (hist L2517)
- B87: DONE 2026-10-19 (owner-approved fields). manualTaxableInterestPayers / manualOrdinaryDividendPayers (V357, entities, mappers, 4 - closed marker: DONE 2026-10-19 (owner-approved fields). (hist L2518)
- B88: DONE 2026-10-19 (owner-approved). 1099-S description fallback reads propertyAddressOrLegalDescription (then the old - closed marker: DONE 2026-10-19 (owner-approved). (hist L2519)
- B89: DONE 2026-10-19 (owner-approved). buildPrincipalResidenceTransaction(disp, dateSold, ...) - the resolved sale date - closed marker: DONE 2026-10-19 (owner-approved). (hist L2520)
- B90: DONE 2026-10-19 (owner-approved). UI only: dispositionSection121Cap / dispositionExclusionApplied mirror buildPrincipalResidenceTransaction (override - closed marker: DONE 2026-10-19 (owner-approved). (hist L2521)
- B91: DONE 2026-10-19 (owner-approved). buildPrincipalResidenceTransaction (now takes flags): eligible -> full; !eligible - closed marker: DONE 2026-10-19 (owner-approved). (hist L2522)
- B92: DONE 2026-10-19 (owner-approved). adjustmentCodeOptions rewritten from the 2025 i8949 code table - closed marker: DONE 2026-10-19 (owner-approved). (hist L2523)
- B93: DONE 2026-10-19 (owner-approved). Spouse capital-gain form: 28% field label/help/screening help reworded - closed marker: DONE 2026-10-19 (owner-approved). (hist L2524)
- B94: DONE 2026-10-20 (owner-approved). STATEMENT_SSN_RULES now covers 1099-LS (paymentRecipientTIN), 1099-SB (sellerTIN) and - closed marker: DONE 2026-10-20 (owner-approved). (hist L2525)
- B95: DONE 2026-10-20 (owner-approved). Schedule 1 line 2b and 19b/19c come from - closed marker: DONE 2026-10-20 (owner-approved). (hist L2526)
- B96: DONE 2026-10-20 (owner-approved). Form 8938 header: name -> name_shown_on_return, SSN -> - closed marker: DONE 2026-10-20 (owner-approved). (hist L2527)
- B97: DONE 2026-10-20 (owner-approved). Form 2210 column (b) stays 06/15/25 / 304 - closed marker: DONE 2026-10-20 (owner-approved). (hist L2528)
- B98: DONE 2026-10-20 (owner-approved). dependent_own kiddie form gets the dependent's isFullTimeStudent and - closed marker: DONE 2026-10-20 (owner-approved). (hist L2529)
- B99: DONE 2026-10-20 (owner-approved). us-tax-ui ageAtEndOfTaxYear (no UTC shift, day-before-birthday rule) used - closed marker: DONE 2026-10-20 (owner-approved). (hist L2530)
- B100: DONE 2026-10-20 (owner-approved). Claim-of-right fields moved to their own Standard or - closed marker: DONE 2026-10-20 (owner-approved). (hist L2531)
- B101: DONE 2026-10-20 (owner-approved field). V358 pf_filing_status.qss_spouse_date_of_death (Filing status form, QSS only); - closed marker: DONE 2026-10-20 (owner-approved field). (hist L2532)
- B102: DONE 2026-10-20 (owner-approved). iraDeductionMfsLivedApartLine20 removed from both income-adjustments forms and the - closed marker: DONE 2026-10-20 (owner-approved). (hist L2533)
- B103: DONE 2026-10-20 (owner-approved). Unanswered MFS residence = lived together for every - closed marker: DONE 2026-10-20 (owner-approved). (hist L2534)
- B104: DONE 2026-10-20 (owner-approved). validateUnmarriedHoh: HOH_HOME_COST_NOT_MET (headKeptUpOwnHome not Yes) and HOH_NO_QUALIFYING_PERSON (no - closed marker: DONE 2026-10-20 (owner-approved). (hist L2535)
- B105: DONE 2026-10-20 (owner-approved fields). V359 why/when fields for the CTC (CTC - closed marker: DONE 2026-10-20 (owner-approved fields). (hist L2536)
- B106: DONE 2026-10-20 (owner-approved). EIC child count drops a child whose dependent - closed marker: DONE 2026-10-20 (owner-approved). (hist L2537)
- B107: DONE 2026-10-20 (owner-approved). withPatrOnScheduleF also fills accrual lines 38a/38b (one farm, - closed marker: DONE 2026-10-20 (owner-approved). (hist L2538)
- B108: DONE 2026-10-20 (owner-approved). Form 8958 computed and previewed (pure HTML/CSS, Form - closed marker: DONE 2026-10-20 (owner-approved). (hist L2539)
- B109: DONE 2026-10-20 (owner-approved). 2024 gross farming/fishing income and 2024 total gross - closed marker: DONE 2026-10-20 (owner-approved). (hist L2540)
- B110: DONE 2026-10-20 (owner-approved). Form 8829 line 9: home-office form asks "federally - closed marker: DONE 2026-10-20 (owner-approved). (hist L2541)
- B111: DONE 2026-10-20 (owner-approved). Form 8829 line 35 (allowed casualty part) off - closed marker: DONE 2026-10-20 (owner-approved). (hist L2542)
- B112: DONE 2026-10-20 (owner-approved). Listed property on Form 4562 Part V Section - closed marker: DONE 2026-10-20 (owner-approved). (hist L2543)
- B113: DONE 2026-10-21 (owner-approved). Rental listed property = investment use (Pub. 946 - closed marker: DONE 2026-10-21 (owner-approved). (hist L2544)
- B114: DONE 2026-10-21 (owner-approved). Earlier Form 4797 Part IV recapture on the - closed marker: DONE 2026-10-21 (owner-approved). (hist L2545)
- B115: DONE 2026-10-21 (owner-approved). Schedule D required whenever line 7 Exception 1 - closed marker: DONE 2026-10-21 (owner-approved). (hist L2546)
- B116: DONE 2026-10-21 (owner-approved). Form 2210-F "file and pay by March 2, - closed marker: DONE 2026-10-21 (owner-approved). (hist L2547)
- B117: DONE 2026-10-21 (owner-approved). IRA forms QCD age warning: under 70½ = - closed marker: DONE 2026-10-21 (owner-approved). (hist L2548)
- B118: DONE 2026-10-21 (owner-approved). Community property MFS: Schedule C / F net - closed marker: DONE 2026-10-21 (owner-approved). (hist L2549)
- B119: DONE 2026-10-21 (owner-approved). Community property MFS: 1099-R (not IRA) / RRB-1099-R - closed marker: DONE 2026-10-21 (owner-approved). (hist L2550)
- B120: DONE 2026-10-21 (owner-approved). Schedule A already split by "paid by" (Pub. - closed marker: DONE 2026-10-21 (owner-approved). (hist L2551)
- B121: DONE 2026-10-21 (owner-approved). Form 2210-F test: fishing business mark (V369; code - closed marker: DONE 2026-10-21 (owner-approved). (hist L2552)
- B122: DONE 2026-10-21 (owner-approved). Form 4562 Part V line 24a / 24b - closed marker: DONE 2026-10-21 (owner-approved). (hist L2553)
- B123: DONE 2026-10-21 (owner-approved). Rental / royalty properties and Form 4835 farm - closed marker: DONE 2026-10-21 (owner-approved). (hist L2554)
- B124: DONE 2026-10-21 (owner-approved). Primary MFS return: filing-status stamped with both SSNs - closed marker: DONE 2026-10-21 (owner-approved). (hist L2555)
- ENG: TaxReturnComputeService constant pool headroom - DONE 2026-10-23 (helper classes, TaxReturnComputeServiceConstantPoolTest); splitting prepareReturn explicitly not needed (hist L2557)

**E0. Found while fixing A4 (2026-10-16)**

- Seven more personal forms load saved data without re-rendering - closed marker: DONE 2026-10-16 (owner-approved). (hist L2625-2626)

**E. Housekeeping**

- us-tax-be/context.md has not been updated by the round-2 batches. - closed marker: DONE 2026-10-23: (hist L2633)
- Hrb2025Sc00250Test seeded the 1099-R taxable amount under a non-canonical key (taxableAmount; the - closed marker: DONE 2026-10-23: (hist L2641)
- Downloaded IRS instruction PDFs left untracked in docs/IRS-Forms/_dl_i1040sr (Schedule R) and docs/IRS-Forms/_dl_i172 - closed marker: DONE 2026-10-23: (hist L2642)
- e2e se-home-office-280a-tiers.spec.ts was changed by fix 9f4d39d8 (−1000 → 0 for a - closed marker: DONE 2026-10-23: (hist L2644)
- e2e line28-actc-schedule8812.spec.ts (the removed‑T30 comment) labels Form 4137 → Schedule 2 line - closed marker: DONE 2026-10-23: (hist L2654)
- sc_00201–00203 graded credit rows H&R Block cannot enter (expected FAILs) - closed marker: RESOLVED 2026-10-15 (hist L2655-2656)

**LTC premium cap**

- Long-term-care premium age-band cap on Schedule A medical - Status marker DONE 2026-10-23 (V382, LtcPremiumCap, LtcPremiumCapTest); related mileage/offset/lodging also derived (V283/V302/V383). (hist L2662-2711)

**LTC premium cap (sub-gap)**

- Optional State/Local Sales Tax Table derived - Status marker DONE 2026-10-23 (V383, OptionalSalesTax + sales-tax CSVs, OptionalSalesTaxTest); tables need annual refresh. (hist L2712-2750)

**MAGI audit batch 1**

- Senior deduction phaseout applied per person - Marked FIXED + committed 2026-07-30 (history.md). (hist L2760-2762)
- NIIT MAGI drops foreign housing exclusion add-back - Marked FIXED + committed 2026-07-30. (hist L2763-2764)
- Saver's credit AGI adds 911/931/933 exclusions - Marked FIXED + committed 2026-07-30. (hist L2765)
- Roth MAGI adds Form 8815 and 8839 add-backs - Marked FIXED; TRCS ~6215-6242 excMagi includes excForm8815/excForm8839. (hist L2766)
- Schedule 8812 MAGI adds Puerto Rico and Form 4563 - Marked FIXED + committed 2026-07-30. (hist L2767)

**MAGI audit LOW**

- Adoption credit MAGI worksheet re-derived - Struck and marked FIXED 2026-07-30 (Form 8839 line 30 excluded benefits). (hist L2770-2778)
- Form 8880 testing period includes early-2026 distributions - Struck and marked FIXED 2026-07-30 (V205). (hist L2779-2782)
- IRA deduction MFS spouse-covered phaseout range - Struck and marked FIXED (applyPub590aIraPhaseout MFS branch). (hist L2785-2787)
- Form 8815 default MAGI adds foreign exclusions - Struck and marked FIXED (foreignExclusionAddback in computeForm8815). (hist L2788-2790)

**Verification sweep: stale**

- Form 8815 savings-bond exclusion computed - Sweep confirmed implemented (computeForm8815). (hist L2813)
- Form 8615 parent-rate and sibling aggregation - Sweep confirmed implemented. (hist L2814)
- Form 6251 line 2k AMT disposition - Sweep confirmed implemented (V197). (hist L2815)
- Schedule SE flows to Schedule 2 line 4 - Sweep confirmed computeScheduleSE wired. (hist L2816)
- Schedule E per-property output - Sweep confirmed computeScheduleEOutput; REMIC Part IV since added (Wave2FieldsW4 D-sch-e-6). (hist L2817)
- Form 4972 Q6 eligibility gate - Resolved 2026-07-11 per sweep. (hist L2818)
- Line 27c EIC checkbox auto-derived - Sweep confirmed wired and tested. (hist L2819)
- Student-loan interest dependent guard - Sweep confirmed implemented. (hist L2820)
- Olympic medal AGI ceiling and flag - Sweep confirmed implemented. (hist L2821)
- Form 8839 foreign-child finality exclusion - Sweep confirmed implemented. (hist L2822)
- Form 2441 Worksheet A tighter cap - Resolved 2026-07-09 (V95). (hist L2823)
- Form 5695 Part II and Form 8936 credits computed - Sweep confirmed computed; many 8936/5695 e2e specs added since (history.md 1587-1660). (hist L2824)

**Verification sweep: compute-only**

- EIC investment income includes passive rental/royalty - Struck and marked FIXED 2026-07-29 (computeInvestmentIncomeForEic). (hist L2832)
- Roth MAGI subtracts conversion income - Struck and marked FIXED 2026-07-29 (TRCS ~6243 excMagi). (hist L2833)

**Verification sweep: needs field**

- K-1 oil and gas IDC to Form 6251 line 2t - Struck and marked DONE 2026-07-29 (V203). (hist L2836)
- Form 1116 foreign tax carryforward ledger - Struck and marked DONE (V202); carryback needs an amended return and stays out of scope. (hist L2837)

**AMT audit deferred**

- MFS AMTI add-back above $900,350 - Implemented at TRCS:33995-34002 (25% of the excess, capped at $68,500). (hist L2841)
- Form 2555 filer with capital gains uses Part III - The FEITW path passes hasQdcgOrCapGains and stacks Part III (TRCS:34225-34230). (hist L2843)
- Form 8801 line 22 excludes Form 8912 credit - Excluded on purpose in sumSchedule3NonrefundableCreditsForForm8801Line22 (TRCS:~40250). (hist L2845)
- MFS 20% QDCG floor $300,000 - Fixed 2026-07-30 (see line 2865, ReferenceData). (hist L2846)
- Form 6251 line 2a includes Schedule A line 6 - Line 2a = deductible taxes + deductible foreign taxes (TRCS:33873). (hist L2847)
- Section 1202 exclusion fields have no UI - Fields now in form-capital-gain-loss-taxpayer/-spouse components; code-Q percentage derived (history 2026-10-18 A66). (hist L2848)

**Credits-stack audit**

- EIC uses the table midpoint method - eicTableLookup snaps to the $50 midpoint (TRCS:~45671). (hist L2851)
- Education/saver CLWs read the elderly credit too early - Schedule R now runs first (TRCS:7660) before Form 8863 (7670) and 8880 (7683). (hist L2852)
- Form 2441 CLW uses an over-broad helper - Replaced; TRCS:39250 comment, line 10 = FTC + 6l (deferred-gap closure 2026-08). (hist L2853)
- Schedule 3 line 6l set too late for CLWs - Form8978NegativeAdjustment.setLine6l runs at TRCS:7183, before the credits. (hist L2854)
- CTC under-17 and SSN not enforced - DependentQualification.java:115 checks age < 17 and a work-valid SSN. (hist L2855)
- EIC Rule 10 (filer is someone's qualifying child) - Question asked and enforced (V459, TRCS ~45264). (hist L2856)
- Unverified CLW lists (8801, 8936, 8396) - Verified per-form CLW lists recorded in rules.md (deferred-gap closure 2026-08-02/03); Form 8801 audit 2026-08-05. (hist L2859)

**Capital gains audit**

- Schedule D Tax Worksheet stacking reversed - Struck and marked FIXED (commit 6d033e4). (hist L2862)
- Form 4952 line 4g election ignored - Struck and marked FIXED (commit e7a6771). (hist L2863)
- Capital-loss carryover taxable-income limit - Struck and marked FIXED (commit e7a6771). (hist L2864)
- MFS 20% floor $300,000 - Struck and marked FIXED (commit e7a6771). (hist L2865)

**QBI audit**

- Above-threshold SSTB dilutes loss apportionment - Includible view zeroes such SSTBs before netting (TRCS:16279-16303). (hist L2869)
- Elective aggregation not offered - Aggregation groups implemented (TRCS:16306-16327, 2026-08-04). (hist L2871)

**Form 8863 audit**

- Schedule R credit ordering - Schedule R moved ahead of the credits (TRCS:7660 vs 7670/7683; deferred-gap closure). (hist L2880)

**Form 8959 audit**

- Output stores lines 7/13/17/18 unrounded - Lines 13/17 now roundMoney on compute (TRCS ~38863-38880). (hist L2885)
- Line 22 subtracts unrounded line 21 - Line 22 now = rounded 19 - rounded 21 (TRCS ~38905). (hist L2886)
- Legacy computeAdditionalMedicareTax dead code - The method no longer exists in the backend (grep finds only a comment). (hist L2888)

**Line 16 audit**

- Schedule D line 19 not reduced by losses - line19Amount = raw - line19Reduction (CapitalGainLossComputations:561). (hist L2892)

**PTC audit**

- Shared-policy allocation applied to columns A/B/F - Marked stale at line 2899 (fixed 2026-08-03/04); Form8962Computations:388-399. (hist L2896)
- No corrected-SLCSP path - Column B is user-editable on the 1095-A, with advisory PTC_1095A_SLCSP_MISSING (Form1095ARules:69), plus a substitute SLCSP for shared policies. (hist L2897)
- Line 11 annual shown for partial-year coverage - Line 10 election uses line 11 only for 12 uniform months (Form8962Computations:~641-646). (hist L2898)
- AMT FTC simplified limitation election - Built 2026-09-13 (V253); original entry struck. (hist L2909-2925)
- Section 1202 QSBS fields have no UI - Fields now in the capital-gain-loss components; code-Q percentage derived (history 2026-10-18). (hist L2927-2935)
- Form 8962 Part V year-of-marriage alternative - Built 2026-09-11 (V251); original entry struck. (hist L2937-2968)
- 300-400% applicable figure rounded down - Marked fixed at line 2905 (HALF_UP linear segment). (hist L2976)
- Immigrant exception and dependents required to file - Immigrant answer read (history 2026-11-10); dependents' own returns via DependentOwnMagi (Form8962Computations:239). (hist L2978)
- QSEHRA reduction and LOW nominal notes - QSEHRA applied (PtcQsehra.reduceMonthly, Form8962Computations:586); the rest are label-only. (hist L2979)

**EIC audit**

- EIC table FLOOR versus rounding - Now HALF_UP, checked against the printed table (TRCS:~45684-45697). (hist L2983)
- EIC Form 2555 bar uses self-attestation - Eic2555Bar marks it from the computed Form 2555 objects (TRCS:6205). (hist L2984)

**Social Security audit**

- IRA coordination re-runs lump-sum election - Marked FIXED 2026-08-01. (hist L2988)

**Form 8880 audit**

- 1099-R line 4 excludes only G/H - ROLLOVER_DISTRIBUTION_CODES now G,H,L,8,P,N,R (TRCS:149) plus Form8880Inputs.excluded (D/E, military, inherited IRA). (hist L2997)

**Form 5695 audit**

- Fuel-cell joint-occupancy proration - Form5695JointOccupancy computes it from the occupants' totals; the door sub-cap is tracked at line 2858. (hist L3000)

**Form 2441 audit**

- Disqualified care providers not checked - Wave2FieldsW0.ineligibleProviderPayments (D-1e-9) checks the provider against the filer and dependents. (hist L3003)
- Deemed income per month, not annual - Per-month deemed months and their earnings (Wave2FieldsW0.deemedEarned, V400; Line1WageComputations:2328-2372). (hist L3005)
- MFS considered-unmarried field differs from filing status - FilingStatusConsistency.java:75-76 derives it from the filing-status lived-apart answer. (hist L3006)

**NIIT audit**

- Line 5b sign convention - Line 5d now adds 5a + 5b + 5c, signed (TRCS:38341). (hist L3009)
- Real-estate pro makes every rental nonpassive - nonpassive = reProApplies && material participation not No (TRCS:29372). (hist L3011)
- No self-rental recharacterization - rentedToYourOwnBusiness input + Wave2FieldsW4.recharacterizedNonpassive (D-8582-13). (hist L3012)
- Spouse Form 2555 leaks into MFS Roth MAGI - Roth MAGI uses form2555SpouseOwn (MFS-guarded, TRCS:6183/6227); other MAGI consumers guarded (6553/6664). (hist L3015)

**Out-of-scope list**

- Schedule H household employment tax - Struck and marked BUILT 2026-07-30 (V204). (hist L3019)
- Form 8814 versus child's own return - Struck and marked DONE 2026-07-29. (hist L3020)

**SE plan, status banner**

- SE program C1-C7 and three audit gap fixes - Marked "NO KNOWN GAPS" 2026-07-21; gap fixes cited by commit (270ae57, 5a6d1af, 735845c, b3fb2ee, b5f69d0, 8a2f0fc) and migrations V152-V158. (hist L3024-3034)

**SE plan, simplifications**

- Form 8829 home-office carryforward bridge - Struck and RESOLVED 2026-07-29 (V194); the §461(l) loss already flows into the Form 172 NOL bridge. (hist L3036)
- §179(b)(2) phaseout uses elected cost, not cost placed - Fixed by D-4562-13: Section179Limit.line2() now totals the cost of all section 179 property placed in service, and line5() applies the phaseout before the MFS halving. (hist L3037)
- §199A UBIA drop-off and optional-method gates - Both struck and RESOLVED 2026-07-29 (assetDepreciablePeriodEndedBeforeYearClose; V195). (hist L3038-3039)

**SE plan, QBI**

- Negative QBI netting, 8995-A loss apportionment, QBI loss carryforward - Struck and RESOLVED 2026-07-27, with e2e qbi-negative-netting and qbi-loss-carryforward-bridge. (hist L3042)

**SE plan, Form 4797**

- Form 4797 recapture engine, Phases 1-5 - "PHASE 5 COMPLETE" (V185-V188); the AMT disposition gap was later built as Form 6251 line 2k (V197). (hist L3045)
- Property-type routing for §1250 real property - The FORM_4797_POSSIBLE_SECTION_1250_REAL_PROPERTY advisory (TaxReturnComputeService.java:3967) now points to the "Building or other real property" choice on Business property sales. (hist L3045)
- Stale StatementFormCatalogTest pin - Refreshed in commit 728a2c3d (42 to 56 forms). (hist L3045)

**SE plan, SE health**

- Pub. 974 SE-health and premium tax credit circular calculation - Struck and RESOLVED 2026-07-28; both spouses covered in V192. (hist L3046)

**SE plan, deferrals**

- Form 2210-F safe harbor and Form 172 NOL tracking - Both "NOW BUILT" (V190 out_form_2210f; V175 out_form_172 plus the bridge). (hist L3048)

**SE plan, new gaps**

- Household-work SE blocker and IRA compensation from SE - Retired in C7c (now an advisory); SE earnings added to the §219 compensation in the C2 add-on. (hist L3080-3085)

**SE plan, line table**

- Line-by-line SE gap table (Sch 1 L3/L6/L15-17, Sch 2 L4/L11, 13a, 27a, 8960, 461) - Every row except L27b is marked DONE; statutory-employee and Medicaid-waiver Schedule C routing are live (StatutoryEmployeeScheduleC.java; NonOverrideableFlags.java:86 D-1d-4). (hist L3089-3109)

**SE plan, Stage 1**

- All eight SE input forms (V141-V148) - Marked "COMPLETE 2026-07-20"; the F7 Form 1098 hook was done in V385, and 1099-MISC rents with no property raise FORM_1099_MISC_RENTS_ROYALTIES_NOT_ON_SCHEDULE_E (Misc1099Income.java). (hist L3113-3123)

**SE plan, Stage 2**

- Compute phases C1-C7 - C1-C7 are each marked DONE; dependent-own SE scoping is listed as completed at line 3033. (hist L3124-3141)

**SE plan, C7d**

- SQA-to-e2e coverage for SE scenarios - "C7d COMPLETE" (schedule-c-1099k-cogs, schedule-c-qjv); the sc_00225 hobby case is pinned in schedule-c-compute.spec.ts:85. (hist L3143-3168)

**SE plan, §A**

- Retire the SE out-of-scope blocker flags - The flags are retired in NonOverrideableFlags.java:437-439; only comments mention them now. (hist L3172-3197)
- Absorbed dormant items (K-1 rework, SE tax, Schedule E) - K-1 semantic rework done 2026-07-18; the others were absorbed into SE phases that are now done. (hist L3202-3212)

**SE plan, §B**

- Statement routing S1-S8 - S1 done (V385); 1099-NEC/K go to Schedule C (ScheduleCStatements) with the personal-items path; 1099-PATR and 1099-G box 7 go to Schedule F (ScheduleFIncomeFill); 1099-MISC boxes are wired (Misc1099Income); K-1 box 14A done. (hist L3214-3239)

**SE plan, §C**

- New SE personal input forms U1-U7 - Built in Stage 1 (V141-V148, V151 QJV). (hist L3241-3254)

**SE plan, §D**

- SE output previews T1-T9, T11, T12 - Previews for Schedule C/E/F/SE and Forms 4562/8829/7206/4835/461 read attachedForms lists from compute (for example form-tax-return-4835.component.ts:41, V387). (hist L3256-3274)

**SE plan, §E**

- Phase SE-1 Schedule C core - C1 marked DONE 2026-07-20. (hist L3278-3282)
- Phase SE-2 Schedule SE and downstream - C2 DONE; K-1 box 14A done (270ae57). (hist L3283-3286)
- Phase SE-3 SE deductions and QBI - C3a/C3b marked DONE. (hist L3287-3290)
- Phase SE-4 depreciation engine, Forms 4562 and 8829 - "C4 COMPLETE". (hist L3291-3294)
- Phase SE-5 Schedule F and Form 4835 - C5 DONE; Form 4835 compute (3dacaf0); Form 2210-F built. (hist L3295-3297)
- Phase SE-6 Schedule E and investment-income closure - Schedule E V152/V153; royalty depletion (ReferenceData ROYALTY_PERCENTAGE_DEPLETION_RATE); Form 8960 line 4 (C6b); K-1 passthrough boxes wired. (hist L3298-3302)
- Phase SE-7 cross-cutting closure - C7a-C7d DONE; Form 461 (C6c). (hist L3303-3306)

**SE plan, §F**

- Reconcile 2025 SE constants with OBBBA - ReferenceData.java:108-110 holds the OBBBA §179 values ($2,500,000 / $4,000,000). (hist L3308-3316)

**Admin SWA**

- GitHub Actions deploy workflow for the admin app - Struck and RESOLVED 2026-07-18 (admin repo commit 70909dd). (hist L3358-3431)

**Save-as-PDF**

- Blank-field FQN sweep plus Form 8863 address split - Struck and RESOLVED 2026-07-13 (fillAcroFormByLeaf; V127; assets regenerated in b2b0079). (hist L3433-3477)

**§199A rental QBI**

- Safe-harbor rental auto-feeds the QBI deduction - Struck and RESOLVED 2026-07-26; losses now count too (safeHarborRentalNetForQbi is SIGNED, TaxReturnComputeService.java:10520). (hist L3479-3491)

**Form 5329**

- Excess-contribution 6% excise simplifications - Verified 2026-10-23 and fixed 2026-10-24 (Roth MAGI, combined cap, lines 10-12/19-20, V385). (hist L3493-3516)

**Line 5b §72(t)**

- Early-distribution penalty base: basis, PSO, box 5, blank 2a - "Both FIXED 2026-10-24" (PensionEarlyDistributionBase); rollover, PSO and box 5 netted 2026-07-28. (hist L3518-3552)

**Form 6251 AMT**

- AMT adjustments 2d/2e/2f/2k/2l/2m and Form 8582 AMT - "COMPLETE"; the leftover pieces are built too: ATNOL input atnolCarryforwardAmount, K-1 code B to 2k, IDC 2t, code F to line 3 (TaxReturnComputeService.java:4900-4935); the "line 2k STILL DEFERRED" paragraph is superseded by V197. (hist L3554-3644)

**MFS spouse forms**

- MFS spouse-forms migration #12-#50 - "COMPLETE"; the four residuals were resolved 2026-07-13 (V126). (hist L3666)

**Dependent-own returns**

- Dependent statements, EIC advisory, picker curation - Verified 2026-10-23: limitations 1 and 2 done; the picker excludes parent-claimed types (statement-selection.service.ts:133). (hist L3668-3699)

**Save-as-PDF**

- Follow-ups after the semantic-name migration - "ALL RESOLVED" (generator, e2e, V93). (hist L3701-3710)

**Multi-return**

- Pattern-C mappers missing loadByTaxReturnId - Struck and RESOLVED 2026-07-01. (hist L3711-3736)

**MFS childcare**

- Return-level Form 2441 blocks the spouse's MFS leg - Struck and RESOLVED 2026-06-21 (V82). (hist L3738-3776)

**Line 4abc**

- QCD $108,000 and split-interest $54,000 caps - Completed 2026-06-03 (ReferenceData constants and flags). (hist L3778-3782)

**Line 5b**

- Basis recovery per annuity stream - Struck and RESOLVED (computePensionTaxableViaPerStream). (hist L3784-3834)

**Line 6b**

- Prior-year accuracy of the lump-sum election - Struck and RESOLVED (V48). (hist L3836-3882)

**Line 6d**

- Lived-apart and lived-with flags must be mutually exclusive - Closed 2026-06-06 (blocker SOCIAL_SECURITY_LINE6D_MFS_RESIDENCE_INCONSISTENT). (hist L3884-3891)

**Lines 2a/2b**

- Seller-financed mortgage interest triggers Schedule B - RESOLVED 2026-06-02 (V39). (hist L3935-3979)

**Line 2b**

- Form 8815 line-by-line exclusion reduces line 2b - Struck and RESOLVED 2026-07-07 (two-pass prepare). (hist L3981-4036)

**Line 3a**

- Field for non-treaty foreign corporation dividends - RESOLVED 2026-06-03 (V42); the older entry is superseded. (hist L4038-4078)

**Cross-line audit**

- 0-vs-null compliance audit, lines 1a-38 - Struck, COMPLETE 2026-07-08. (hist L4080-4152)

**Refactor**

- addNonNullVarargs helper migration - Struck and RESOLVED 2026-07-09. (hist L4153-4216)

**Form 1040 header**

- Combat-zone checkbox - Struck and RESOLVED 2026-07-07. (hist L4217-4263)

**Line 1i**

- Combat pay counts as IRA compensation - Struck and RESOLVED 2026-07-09 (computeIraCompensation). (hist L4264-4297)

**Helper**

- sumW2Box12ByCodes null-SSN handling - Struck and RESOLVED 2026-07-07. (hist L4298-4329)

**Line 28**

- CTC per-child amount documentation drift - Struck and CLOSED 2026-07-09. (hist L4330-4362)

**Line 27c**

- EIC opt-out checkbox auto-fill - Struck, ALREADY RESOLVED (verified 2026-07-07). (hist L4363-4403)

**Line 27a**

- Deprecate the legacy electNontaxableCombatPay fields - Struck and RESOLVED 2026-07-07. (hist L4404-4434)

**Line 1h**

- Advisory for corrective distribution with box 2a missing - Struck and RESOLVED 2026-07-07 (LINE1H_CORRECTIVE_BOX2A_MISSING). (hist L4435-4474)
- Advisory for code-P-only 1099-R - Struck and RESOLVED 2026-07-07 (LINE1H_CODE_P_PRIOR_YEAR_INFO). (hist L4475-4518)

**Schedule 2 line 13**

- Uncollected SS/Medicare from W-2 codes A/B/M/N - Struck and RESOLVED 2026-07-07. (hist L4519-4559)

**Form 8839**

- Special-needs adoption off-W-2 Part III - Struck and RESOLVED 2026-05-23. (hist L4560-4580)
- §137(d) same-expense auto-subtraction - Struck and RESOLVED 2026-05-23. (hist L4581-4600)
- §1372 over-2% S corporation owner disallowance - Struck and RESOLVED 2026-05-23. (hist L4601-4618)
- Shared adoption line 19 split with a non-spouse - Struck and RESOLVED 2026-05-23. (hist L4619-4639)
- Cross-check manual MAGI against the worksheet - Struck and RESOLVED 2026-07-07. (hist L4640-4661)
- Retroactive exclusion in a foreign child's finality year - Struck and RESOLVED 2026-05-24; the older entry is superseded. (hist L4662-4709)

**Notice 2014-7**

- Home-sharing advisory raised to a blocker - Struck and RESOLVED 2026-07-09. (hist L4710-4743)

**Medicaid waiver**

- UI check for duplicate entries - Struck and RESOLVED 2026-07-09. (hist L4744-4770)
- §131(c) per-person cap - Struck and CLOSED 2026-07-09. (hist L4771-4785)

**Form 2441**

- Full Pub 503 Worksheet A for line 9b - Struck and RESOLVED 2026-07-09 (V95). (hist L4786-4822)

**Docs**

- Sweep source line numbers in knowledge files - Struck and RESOLVED 2026-07-07. (hist L4823-4841)

**Tips**

- Store an adequate-records audit trail - Struck and RESOLVED 2026-07-09 (V96). (hist L4842-4867)
- Hide SS wage-base fallback fields when a W-2 exists - Struck and RESOLVED 2026-07-07. (hist L4868-4891)

**Line 1c**

- buildTipEntriesFromW2 null-SSN double count - RESOLVED 2026-07-07 with a lock-in unit test. (hist L4914-4965)

**Diagrams**

- Line 1b diagram refresh - Struck and RESOLVED 2026-07-09. (hist L4966-4983)

**W-2 UI**

- Structured-form alternate view - Struck and RESOLVED 2026-10-30 (deleted). (hist L5039-5050)

**Header dialogs e2e**

- e2e for Account, Payment, Support, Messages - header-dialogs.spec.ts (9/9); Support submit and Messages residuals closed 2026-07-14. (hist L5052-5070)

**Admin tooling**

- Admin message creation backend and compose UI - Backend V98 plus POST /api/admin/messages; the "admin UI still deferred" residual is built: reply-to-inbox in the support dashboard and broadcast to selected users in us-tax-admin-ui/src/app/screens/notifications.component.ts. (hist L5077-5092)

**Support dashboard**

- Support-request dashboard backend, route, guard and UI - Backend V99; /admin/support plus supportRoleGuard built 2026-07-14; the "remain PARKED" note is superseded; us-tax-admin-ui has support.component.ts. (hist L5094-5113)

**Payments**

- Backend redemption of payment codes - Struck and RESOLVED 2026-07-09 (V97); production code minting is built too (AdminAccessCodeResource plus us-tax-admin-ui screens/codes.component.ts). (hist L5129-5146)

**Line 13a/13b**

- Taxable income before QBI subtracts line 13b - Marked Implemented 2026-04-17; second-pass computeLine13a with unit test. (hist L5147-5149)

**Line 13a**

- QBI taxable-income limit capital gain proxy - Resolved 2026-04-17; the formula was confirmed correct. (hist L5153-5155)

**Line 13b**

- Tips from 1099-NEC auto-imported - Implemented 2026-04-17 (sum1099NecTipsForSsn + unit test). (hist L5159-5161)
- Net income cap for trade tips - Implemented 2026-04-17 (trade tips net income cap fields + unit test). (hist L5165-5167)

**Line 13a**

- SSTB above-threshold path computed - Implemented 2026-04-17 (phase-in scaling + unit test). (hist L5171-5173)
- Cooperative patron path blocked - Implemented 2026-04-17 (LINE13A_COOPERATIVE_PATRON_UNSUPPORTED flag). (hist L5177-5179)

**Line 13b**

- Car loan interest from Schedule C/F excluded - Implemented 2026-04-17 (exclusions summed in vehicle loop + unit test). (hist L5183-5185)
- Car loan refinancing limit - Implemented 2026-04-17 (proportional interest + unit test). (hist L5189-5191)
- Multiple-employer tip worksheet - Resolved 2026-04-17; the combined total is identical, info panel added. (hist L5195-5197)

**Line 13a**

- REIT/PTP loss carryforward - Implemented 2026-04-17; also auto-imported now (importedPriorYearReitPtpLossCarryforward). (hist L5201-5203)

**Line 13b**

- E2E test for tips phaseout - Implemented 2026-04-17 (Scenario 8 in line13b spec). (hist L5207-5209)

**Line 10 / 21**

- Student loan interest cap, phaseout and dependent guard - Implemented 2026-04-16; dependent guard now in Schedule1Computations.java:1194 (SCHEDULE1_LINE21_STUDENT_LOAN_INTEREST_DEPENDENT_DISALLOWED). (hist L5213-5217)

**Line 10 / 19a**

- Alimony post-2018 guard - Implemented 2026-04-16 (blocking flag + tests). (hist L5221-5225)

**Line 10 / 11**

- Educator expenses $300 cap - Implemented 2026-04-16 (EDUCATOR_EXPENSES_CAP_PER_PERSON). (hist L5229-5233)

**Line 10 / 20**

- IRA deduction phaseout and nondeductible advisory - Implemented 2026-04-16; the Form 8606 residual is done in IraNondeductible.java (IRA_NONDEDUCTIBLE_CONTRIBUTION_NOT_ON_FORM_8606_*). (hist L5237-5243)

**Line 10 / 18, 21**

- Statement auto-import tests - Implemented 2026-04-17 (4 unit + 2 e2e tests). (hist L5247-5259)

**Line 10 / 24k**

- K-1 (1041) box 11 excess deductions parsed - Implemented 2026-04-16. (hist L5263-5267)

**Lines 6c/6d**

- PDF checkboxes mapped - Implemented 2026-04-15. (hist L5271-5277)

**Line 6b**

- SS worksheet line 5 exclusions - Implemented; Form 8815, adoption and possession exclusions are now in worksheetLine5 / line 3 (TaxReturnComputeService.java:31241-31300). (hist L5281-5283)
- SS worksheet line 6 uses Schedule 1 adjustments - Implemented 2026-04-15 and later refined to the Pub. 915 subset. (hist L5287-5289)
- Lump-sum election full Pub. 915 worksheet - Implemented 2026-04-16. (hist L5293-5301)
- Adoption, Form 8815 and Samoa/PR on SS worksheet - Residuals done: adoptionExclusion, form8815ExclusionAppliedThisPass and computePossessionExclusionForSsWorksheet all feed the worksheet. (hist L5305-5312)
- Pub. 590-A IRA and SS coordination - Done (runPub590aCoordination, Worksheet 1 fix 2026-07-29, e2e ira-ss-coordination-pub590a.spec.ts). (hist L5316-5322)
- Special cases: negative benefits, IRA coordination - Negative-benefit advisory added 2026-04-15; IRA coordination done (see above). (hist L5326-5329)

**Line 6**

- E2E tests rewritten to API style - Implemented 2026-04-15. (hist L5333-5337)

**Line 5c**

- PDF checkboxes mapped - Implemented 2026-04-15. (hist L5341-5343)

**Line 5**

- PSO field label - Implemented 2026-04-15. (hist L5347-5349)
- RRB-1099-R taxable amount read - Implemented 2026-04-15. (hist L5353-5355)
- Rollover base starts from box 1 - Implemented 2026-04-15. (hist L5359-5361)
- Simplified Method prior-year recovery - Implemented 2026-04-15. (hist L5365-5367)
- Pension E2E coverage - Verified 2026-04-16 (10 e2e passing). (hist L5371-5375)
- Box 2b taxable-not-determined test - Resolved 2026-07-08 (unit + e2e). (hist L5381)
- Spouse pension upload gate - Fixed 2026-10-30 (PensionSpouseUploadGate). (hist L5382)
- Pension UI wizard screens - Implemented 2026-04-15. (hist L5386-5388)

**Form 8814**

- Statement-driven child income - Implemented 2026-04-14 (7 unit + 4 e2e tests). (hist L5493-5497)

**Line 2a**

- Box 9 double-counted - Resolved 2026-04-13 and re-verified; subtractNonNegative(box8, box13). (hist L5501-5523)

**Line 2**

- FBAR flag separate from foreign account - Resolved (hasFbarRequirement is a separate field). (hist L5527-5529)
- Nominee interest triggers Schedule B - Resolved (hasNomineeInterest in scheduleBRequired). (hist L5533-5535)

**Line 3**

- Schedule B dividend payer detail - Resolved (scheduleBDividendItems). (hist L5539-5541)

**Line 3c**

- Child dividend checkbox - Closed 2026-04-14 and verified 2026-07-09. (hist L5545-5553)

**Line 2b / 8815**

- Form 8815 compute and line 2b two-pass - Closed 2026-06-02; the Gap 7 residual is done by the two-pass at TaxReturnComputeService.java:238-263. (hist L5557-5565)

**Line 1d**

- IRC 131(c) per-person cap - Resolved 2026-05-31 (placeholder pointing to the canonical entry). (hist L5584-5586)

**Line 1c**

- E2E coverage gaps - Resolved 2026-07-07. (hist L5590-5600)

**Line 1b**

- Dead household-employee YAML - Resolved 2026-05-10 (file deleted). (hist L5604-5610)
- Form 8919 collision guard - Resolved 2026-04-09. (hist L5614-5616)

**Form 8839**

- Part II adoption credit notice and hint - Resolved 2026-04-18; the adoption screen no longer has an out-of-scope note. (hist L5625-5629)

**Line 1g / 1i**

- Boolean fields use radio buttons - Resolved (both fields, verified 2026-07-09). (hist L5633-5639)

**Line 1i**

- Combat pay compute-both-ways guidance - Fixed 2026-04-13. (hist L5643-5645)
- ACTC earned income includes combat pay - Fixed 2026-04-13 with 2 unit tests. (hist L5649-5653)

**Line 1g**

- E2E page.fill bug - Fixed 2026-04-12. (hist L5657)
- Form 8919 E2E coverage - Fixed 2026-04-12 (4 tests). (hist L5661-5667)

**Priority 1**

- Schedule 8812 Part II-B line 24 order - Fixed 2026-04-18. (hist L5708-5716)

**Priority 2**

- Form 4952 preview and AMT line 2c - Complete 2026-07-13 (form-tax-return-4952.component.ts, computeAmtInvestmentInterestAdjustment). (hist L5720-5745)

**Line 20 G2**

- Form 8978 negative to Schedule 3 line 6l - Resolved 2026-07-08 and 2026-07-29 (applyForm8978NegativeToSchedule3). (hist L5754-5779)

**Line 20 G3**

- Form 4136 fuel tax credit - Fixed 2026-04-18. (hist L5783-5785)

**Line 20 G5**

- Section 965(i) to Schedule 3 line 13d - Fixed 2026-04-18. (hist L5789-5791)

**Line 20 G6**

- Schedule 3 line 7 total - Fixed 2026-04-18. (hist L5795-5797)

**Line 21**

- Unit tests and retries - Fixed 2026-04-19. (hist L5821-5834)

**Line 22**

- Spec retries - Fixed 2026-04-19. (hist L5838-5845)

**Priority 3**

- Form 8839 line 18 nonrefundable credit - Fixed 2026-04-18. (hist L5849-5851)

**Priority 5**

- Dependent own return - Resolved 2026-07-10; self-claim residual done (DEPENDENT_OWN_RETURN_EIC_AND_SELF_CLAIM_DISALLOWED, TaxReturnComputeService.java:4114); 2-child e2e in dependent-own-kiddie-tax.spec.ts. (hist L5887-5898)

**Priority 6**

- electsNoActc control - Resolved (stale) 2026-07-08. (hist L5906)
- Line 36 cap in UI - Resolved (stale) 2026-07-08. (hist L5908)

**Priority 7**

- PDF fill-export backlog - Resolved 2026-07-10 (pure-HTML previews for all 11 forms). (hist L5912-5933)

**Lines 33-38**

- Routing check and line 36 ceiling - Fully implemented 2026-03-29. (hist L5937-5943)

**Form 8888**

- No split refund with Form 8379 - The UI blocks it (form-refund-and-amount-owed.component.ts:67,129 "A split refund isn't offered with Form 8379"), per i1040 line 35. (hist L5949)
- Form 8888 PDF fill/export - Superseded by the pure-HTML preview form-tax-return-8888.component.ts. (hist L5952)

**Form 8862**

- Semantic PDF assets - Generated 2026-03-28. (hist L5966)
- More than 3 EIC / 4 CTC children statement - Form8862.statement continuation (model/output/Form8862.java:86-98, 2026-11-16). (hist L5969)

**Line 27a**

- Form 8862, student path, MFS exception, SE earned income, Part II-B - Fixed; SE earnings feed EIC (scheduleSE.taxpayerEicSeAdjustment, TaxReturnComputeService.java:45444). (hist L5981-5986)
- G1-G6 gaps incl. Schedule E investment income - Fixed; computeInvestmentIncomeForEic takes netPassiveRentalRoyaltyForEic (TaxReturnComputeService.java:45470). (hist L5989-5994)

**Lines 25a-25d**

- 1099-DA, 8959, NEC withholding; K-1/1042-S - Fixed 2026-04-19; 1042-S and K-1 withholding now wired (Withholding1042S, K1Form1041Items at TaxReturnComputeService.java:8222). (hist L5998-6003)

**Line 24**

- Form 2210 line 1 and line 24 spec - Fixed 2026-04-19. (hist L6007-6010)

**Lines 20-38**

- 5329 wiring, line 26, EIC, 8863 MAGI - Fixed or resolved (struck). (hist L6014-6021)

**Form 8863**

- Dependent student cross-check - A dependent's own return is barred (EducationCreditComputations.java:396, dependentOwnReturn flag). (hist L6022)
- PDF, unit tests, e2e - Implemented 2026-03-28. (hist L6023-6025)
- 1098-T statement import - 1098-T is in StatementFormCatalog with Form1098TMapper. (hist L6026)
- Prior-year AOTC recapture - ECR recapture on line 16 (hasEcrRecapture) with the 1098-T box 4 advisory (Form1098TPriorYear.java). (hist L6027)
- Second institution and institution EIN - Form8863Student has institution1Ein and institution2* fields. (hist L6028-6029)

**Line 29**

- G1-G24 Form 8863 gaps - Fixed 2026-04-20; G4 under-24 sub-conditions now asked (EducationCreditComputations.java:868-870). (hist L6030-6048)

**Line 15**

- Taxable income gaps - All resolved 2026-04-17. (hist L6052-6056)

**Lines 11a/11b**

- AGI gaps - All resolved 2026-04-17. (hist L6060-6064)

**Line 12e**

- Schedule A / standard deduction gaps - All resolved; Form 4684 is now computed (model/output/Form4684.java). (hist L6068-6096)

**Form 8396**

- Line 20 wiring - Resolved 2026-03-26. (hist L6102)
- Schedule A reduction and PDF - Resolved 2026-04-17; PDF superseded by pure-HTML preview. (hist L6104-6105)
- Prior-year carryforward import - 20th carryforward bridge (Form8396Rules.withPriorYearCarryforwards, 2026-11-09). (hist L6106)

**Form 8936**

- Line 20, commercial/business, Form 3800, recapture, PDF, MFS MAGI - Done: Part V commercial (V504), Form 3800 lines 1y/1aa, Schedule 2 repayment (CleanVehicleRules.java:130), form-tax-return-8936sa, V126. (hist L6112-6117)

**Schedule R**

- Line 20 and PDF - Resolved; PDF superseded by pure-HTML preview. (hist L6123-6124)

**Line 26**

- Form 2210 and MFJ gaps G1-G5 - Fixed; Schedule AI box C and box D now computed (TaxReturnComputeService.java:44552,44583), 2210-F computed. (hist L6131-6136)
- Prior-year overpayment auto-import - The estimated tax screen fills last year's line 36 (form-estimated-tax-payments.component.ts:413). (hist L6138)
- Farmers and fishermen 2210-F - Now in scope (computeForm2210F, CLAUDE.md 2026-09-10). (hist L6140)
- Community property split of joint payments - JointEstimatedPayments.java (B120) and CommunityProperty.java. (hist L6141)

**Form 4868**

- Line 26 and PDF - Resolved; PDF superseded by pure-HTML preview. (hist L6147-6148)
- Name and address auto-fill - computeForm4868 sets names and address (TaxReturnComputeService.java:41603-41606). (hist L6149)

**Form 5695**

- Line 20 and PDF - Resolved; PDF superseded by pure-HTML preview. (hist L6156-6157)

**Form 8880**

- Line 20 wiring - Resolved 2026-03-26. (hist L6163)

**Form 1116**

- Line 20 wiring and AMT FTC - Done 2026-03-26 and 2026-07-13. (hist L6169-6170)
- Carryover ledger - Carryover vintages auto-imported (importedPriorYearFtcCarryover, TaxReturnComputeService.java:1293). (hist L6171)
- High-tax kickout - Done 2026-07-13. (hist L6172)
- Part IV consolidation - Part IV sums every category's credit, capped at US tax (TaxReturnComputeService.java:50496-50510). (hist L6173)
- Audit deferrals (QDCG, line 3g, FEIE, de-minimis, 1099 full path, 4972, MFS) - Built later: 0.4054/0.5405 (50126), line 3g apportionment (50432), section 911(d)(6) (49987), hardened election tests and statement tax added automatically (50300-50340), Form 4972 on line 20 (50397). (hist L6174-6181)
- MFS spouse simplified exception - Resolved 2026-06-23. (hist L6182)

**Line 17**

- MFS AMTI add-back - Implemented (TaxReturnComputeService.java:34007, 34052). (hist L6188)
- Form 6251 line 2c - Done 2026-07-13. (hist L6189)
- Line 2f ATNOLD - Computed (setLine2fAtnold, TaxReturnComputeService.java:34284). (hist L6190)
- Line 2i ISO - Computed (setLine2iIsoExercise, TaxReturnComputeService.java:34281). (hist L6191)
- Line 2m passive activity - Computed with the AMT 469 bridge (TaxReturnComputeService.java:4918, V200). (hist L6192)
- Line 8 AMT FTC - Done 2026-07-13. (hist L6193)
- Schedule 2 Part I credit recapture - Schedule2Tax has clean vehicle repayment and Form 4255 lines, set by CleanVehicleRules. (hist L6194)
- Additional gaps G1-G-new-4 - All fixed 2026-04-18. (hist L6196-6206)

**Line 18**

- Uses Schedule 2 line 3 - Fixed 2026-04-18. (hist L6210-6212)

**Form 8962**

- MFS spouse standalone leg and refinements - Done 2026-07-13; both copies now share the questions incl. alternative calculation and dependent MAGI (form-premium-tax-credit.component.ts:25,29,413,582). (hist L6214-6218)

**Form 8801**

- Line 20 and line 12 decision - Resolved; line 12 won't-implement decision recorded. (hist L6224-6225)
- PDF fill-export - Superseded by pure-HTML preview. (hist L6226)
- Part III MFS path - Form8801Rules.java:18 handles the MFS line 4 add-back. (hist L6227)
- Prior-year import - 19th carryforward bridge (Form8801Rules.withPriorYearCarryforward). (hist L6228)

**Form 8859**

- Line 20 and PDF - Resolved; PDF superseded by pure-HTML preview. (hist L6234-6235)
- Prior-year line 4 import - 21st carryforward bridge (Form8859Rules.java). (hist L6236)
- CLW-B automation and spouse override - CLW-B line 14 computed (TaxReturnComputeService.java:49947); spouse override done 2026-07-13. (hist L6238-6239)

**Form 8834**

- Line 20 and PDF - Resolved; PDF superseded by pure-HTML preview. (hist L6245-6246)
- Form 8582-CR release automation - The carried credit is released against tax on net passive income (V500, FORM_8834_RELEASED_FROM_CARRYOVER). (hist L6247)
- MFS spouse confirm field - Done 2026-07-13. (hist L6248)

**Form 8911**

- Line 20, Form 3800, PDF - Resolved 2026-11-17 and by the preview. (hist L6254-6257)
- Pass-through-only path - Resolved 2026-11-17. (hist L6259-6260)

**Form 8912**

- Line 20, 54A(f) gross-up, PDF - Resolved. (hist L6266-6268)
- Form 1097-BTC intake - 1097-btc in StatementFormCatalog.java:39. (hist L6269)

**Line 16 box 3**

- 962, 1291TAX, 8978, 965INC - Done or won't-implement with reasons 2026-07-13. (hist L6275-6280)

**Line 16**

- Additional gaps G2-G6 - FEITW housing deduction now in Form2555 (line50HousingDeduction, feitwHousingDeduction); e2e has SCHEDULE_D_TAX_WORKSHEET and box1Form8814Tax. (hist L6282-6288)

**Form 8615**

- Parent-rate tentative tax - Superseded by Priority 4 (computed 2026-07-10/11). (hist L6292-6295)

**Form 2555**

- Housing deduction, Schedule 1-A wiring, housing cap - Done (line50HousingDeduction; 2026-04-17; V123 2026-07-13). (hist L6301-6303)

**Form 8839**

- Nonrefundable credit, MAGI, MFS, PDF, CLW-B - Resolved 2026-04-11 to 2026-04-20. (hist L6310-6320)
- G7 Schedule 8812 CLW-B substitute - Full CLW-B line 14 formula implemented (TaxReturnComputeService.java:49910-49947). (hist L6321)

**Form 4972**

- NUA election - Done 2026-07-13 (V121). (hist L6328)
- QDRO alternate payee - Done 2026-07-13 (V121). (hist L6330)

**Schedule 8812**

- Parts I/II, CLW-A, ITIN, PR, G1-G11 - Fixed or implemented (struck). (hist L6336-6353)
- G3 line 22 SE tax - Line 22 uses Schedule 1 line 15 half SE tax (TaxReturnComputeService.java ~49845). (hist L6354)
- Lines 22-26 not fillable on PDF - The pure-HTML preview shows them (form-tax-return-schedule8812.component.ts:557-558). (hist L6355)

**Output wiring / Line 4**

- IRA attachments, code Q, QCD, fallback, tests - Fixed 2026-04-14/15. (hist L6362-6367)

**Output wiring / Line 7**

- Capital attachment forms, 8997, carryover, UI fixes - Implemented 2026-04-16. (hist L6369-6385)

**Output wiring / Line 8**

- Schedule C and F output - Self-employment now in scope (Schedule C/F computed 2026-07-20). (hist L6386)
- 1099-K space, 8m, 962 gate, 1099-G - Fixed 2026-04-16. (hist L6387-6390)
- State refund tax-benefit worksheet - D-8-7 State and Local Income Tax Refund Worksheet (LowIrsFixesChunk1.java:631). (hist L6391)
- Unemployment repayment over $3,000 - Section 1341 claim-of-right handled (ClaimOfRightTax.java). (hist L6392)

**Output wiring / Line 8d**

- Form 2555 exclusion auto-wired - Resolved stale duplicate. (hist L6393)

**Output wiring / Line 8**

- 1099-G note without dollar amount - The screen lists each statement with its detail (form-other-incomes-taxpayer.component.ts:96-100). (hist L6395)
- 8d, 1099-C, alimony date, spouse 962, help text - Fixed 2026-04-16. (hist L6396-6402)

**Output wiring / Form 4952**

- AMT recompute and Tax Return UI - Done 2026-07-13 (form-tax-return-4952 preview). (hist L6403-6404)

**Line 9**

- Test coverage gaps - All fixed 2026-04-16. (hist L6408-6421)

**Cross-cutting**

- Form 8959 and Form 8839 Part II - Implemented. (hist L6438-6439)
- Form 2441 earned income from 1g/1h - Per-person 1g and 1h now added (Line1WageComputations.java:2286-2304). (hist L6440)
- Form 8919 multi-page - Resolved 2026-04-09. (hist L6441)
- Semantic PDF fill-export, general - Superseded by pure-HTML previews (Priority 7). (hist L6442)
- Capital forms e2e coverage - Many specs now cover 4684/4797/6781/8824/K-1 (e.g. form4797-*.spec.ts, form6781-section1256-from-1099b.spec.ts). (hist L6443)

**Deep-pass**

- Auth user state and admin endpoints - Moot: AuthService/AuthResource deleted 2026-04-28. (hist L6449-6450)
- Inactivity timeout policy - Resolved 2026-07-08 (1 hour in app.settings.ts). (hist L6452)

**Line 23 G1**

- Self-employment tax - Schedule SE computed (ot.setSelfEmploymentTax, TaxReturnComputeService.java:38714). (hist L6460)

**Line 23 G2**

- Household employment taxes (Schedule H) - Computed (setHouseholdEmploymentTaxes, TaxReturnComputeService.java:6456, 38138; PfScheduleH). (hist L6461)

**Line 23 G3-G7**

- RRTA, NIIT, finalize pass, spec, Form 2210 - Fixed or resolved. (hist L6462-6466)

**Line 23 G8**

- W-2 box 12 A/B to Schedule 2 line 13 - Set at TaxReturnComputeService.java:37813; e2e added 2026-07-07 (line1c spec). (hist L6467)

**Line 31 gaps**

- G1 other-payments boolean dropdowns replaced by radios - Struck "Fixed 2026-04-21" marker. (hist L6477)
- G2 help modal added to other-payments form - Struck "Fixed 2026-04-21" marker. (hist L6479)
- G3 Form 8689 documented as line 13z source - Struck "Fixed 2026-04-21" marker. (hist L6481)
- G4 multi-credit Schedule 3 integration e2e test - Struck "Fixed 2026-04-21"; test in line31-other-payments.spec.ts. (hist L6483)
- G5 Form 3800 net elective payment on line 13c - Form 3800 is now computed: TaxReturnComputeService.java:8090/8184 feeds netElectivePayment via Form7210Compute.withNetEpe (Form3800*.java classes exist), so the "out of scope" premise is stale. (hist L6485)
- G6 e2e for Section 965(i) deferred tax - Struck "Fixed 2026-04-21" marker. (hist L6487)
- V1/NV1-NV4 IRS line references removed from labels and titles - All five bullets struck "Fixed 2026-04-21". (hist L6489-6497)
- G7/G8 screening-gate guard on stale amounts plus unit test - Struck "Fixed 2026-04-21"; test line31_gateFalse_staleAmountsNotApplied. (hist L6499-6501)
- G9-G12 line 13z items and Schedule 3 PDF field mappings - All four bullets struck "Fixed 2026-04-21". (hist L6503-6509)

**Form 8962 UI**

- Premium Tax Credit form UI violations - Section struck "Fixed 2026-04-21". (hist L6515-6528)

**Form 4868 UI**

- Extension-of-time form UI violations - Section struck "Fixed 2026-04-21". (hist L6530-6543)

**Form 2441 UI**

- Child-care expenses form UI violations - Section struck "Fixed 2026-04-11". (hist L6545-6549)

**Line 32 audit**

- G1-G4 line 30 mapping and line 32 contribution tests - All four bullets marked FIXED 2026-04-21. (hist L6555-6561)

**Line 32 UI audit**

- First-pass UI audit, 23 violations - Section struck and "CLOSED (verified done 2026-07-09)". (hist L6567-6585)
- Second-pass UI audit, 8863 and others - Section struck and "CLOSED (verified done 2026-07-09)". (hist L6587-6601)

**Line 33 audit**

- G1/G2 e2e for line 36 and direct deposit - Both bullets struck "Fixed 2026-04-21". (hist L6607-6609)

**Line 33 UI audit**

- Second-pass UI audit of refund-related forms - Section struck and "CLOSED (verified done 2026-07-09)". (hist L6613-6619)

**Line 33 gaps**

- Third-pass gap closure tests - Section struck and "CLOSED (verified done 2026-07-09)". (hist L6621-6643)
- Fourth-pass gap closure tests - Section struck and "CLOSED (verified done 2026-07-09)". (hist L6645-6659)

**Unified refund UI audit**

- R34/R33/R8/R10/R22/R43 refund form fixes - All six bullets struck "Fixed 2026-04-22". (hist L6665-6675)
- R18/R2/R12/TurboTax label and help fixes - All four bullets struck "Fixed 2026-04-22". (hist L6679-6685)

**Refund deferred items**

- Form 8888 PDF export - Struck "STALE - RESOLVED 2026-07-13"; form-tax-return-8888.component.ts has saveAsPdf. (hist L6691)
- Form 2210 Schedule AI annualized method - Now computed: computeScheduleAiRequiredInstallments (TaxReturnComputeService.java:44550/44846), Form2210.boxCAnnualizedIncome. (hist L6697)
- Form 2210 Box D actual withholding dates - Now computed: setBoxDActualDates(TRUE) at TaxReturnComputeService.java:44583, persisted as OutForm2210.actualWithholdingDatesUsed. (hist L6699)
- Form 2210-F farmers and fishermen - Superseded: computeForm2210F in scope since 2026-09-10 (CLAUDE.md, outstanding 7687 V259). (hist L6701)

**Form 1040 PDF-to-HTML cleanup**

- Delete served f1040 CSV and dead preview component - Marked "RESOLVED 2026-07-07", all follow-ups done. (hist L6703-6705)

**Statement family check**

- 1098-E borrower SSN check - StatementSsnRules.java:90 has the 1098-e/borrowerTIN rule. (hist L6713)

**Schedule 2 preview**

- Schedule 2 PDF field-position drift - Section struck "RESOLVED - superseded by pure-HTML preview (verified 2026-07-07)". (hist L6723-6731)

**Form 8889/8853 compute**

- HSA and Archer MSA/LTC standalone compute - Marked COMPLETE 2026-07-11 with e2e line8889-hsa.spec.ts and line8853-msa-ltc.spec.ts. (hist L6736-6759)

**Form 4797 compute**

- Form 4797 sales of business property - Built since SE went in scope: Form4797SalesCompute, Form4797PartIvBasis, Form4797Condemnation, Form4797RecaptureOutputMapper; the 4797 advisory is gone from TaxReturnComputeService. (hist L6738)

**Prior-year data**

- Steps 1-2 prior-year storage and state refund worksheet - Marked DONE 2026-07-11 (V112), e2e prior-year-state-refund-worksheet.spec.ts. (hist L6795-6796)
- Step 3 unemployment repayment (claim of right) - Done by later work: repayment routes to Schedule 1 line 24e (outstanding 7893, FIXED 2026-09-11) and the over-$3,000 section 1341 credit is computed via ClaimOfRightTax (TaxReturnComputeService.java:5803-5816). (hist L6797)

**Schedule 1 PDF render**

- Schedule 1 Save-as-PDF lock-in and field-map audit - schedule1-pdf-render.spec.ts un-skipped 2026-07-08 (spec line 87) and passing 2/2 (history.md:9717); FQN sweep resolved and the 8801/1-A/Sch D assets regenerated (outstanding 3433, b2b0079). (hist L6799-6834)

**Kiddie income**

- Form 8615 compute, auto-detect, parent pull, form simplification - Body marks #1-#4 DONE 2026-07-10 and deferred e2e DONE 2026-07-12 (header still says "in progress", which is stale). (hist L6836-6879)

**Schedule 1 Part II**

- Line 21 phaseout, 24c ceiling, 24h/24i caps - Section struck "RESOLVED 2026-07-07 (all 5 sub-items)". (hist L6881-6918)

**Pure-HTML view gaps**

- Gap 1 Schedule 1-A worksheet intermediates - Struck "RESOLVED 2026-07-10" (V106). (hist L6931-6937)
- Gap 2 Form 6251 sub-adjustments 2c-2t - Struck "RESOLVED"; the re-tracked 2c/2f compute now exists (Form6251.line2cInvestmentInterest, line2fAtnold). (hist L6939-6948)
- Gap 3 Form 8814 ratios and Part II checkboxes - Struck "RESOLVED 2026-07-10" (V105). (hist L6950-6964)
- Gap 4 Form 8606 filer address, preparer, signature - Struck "RESOLVED 2026-07-10"; preparer/signature out of scope by product design. (hist L6966-6990)

**Form 4972 view gaps**

- 4972-1 Part I questions 2-6 - Struck "FULLY RESOLVED" (Q2-Q5 V100, Q6 V113.1/V113.2). (hist L7060-7065)
- Older copy of 4972-1 with Q6 deferred - Superseded by the 7060 entry (Q6 resolved 2026-07-11). (hist L7066-7085)
- 4972-2 Part II intermediate lines - Struck "RESOLVED 2026-07-09" (V101). (hist L7086-7122)

**Form 8863 view gaps**

- 8863-1 1098-T disclosure checkboxes - Struck "RESOLVED 2026-07-09" (V100). (hist L7139-7155)
- 8863-2 institution EIN and structured address - EIN resolved 2026-07-10 (V102), structured address resolved 2026-07-13 (V127); attendance dates were a misread. (hist L7156-7178)
- 8863-3 second institution line 22b - Resolved 2026-07-10 plus the V127 address work. (hist L7179-7195)
- 8863-4 line 7 under-24 checkbox - Struck "RESOLVED 2026-07-10" (V103). (hist L7196-7209)
- 8863-5 AOTC lines 27-29 - Struck "RESOLVED 2026-07-10" (V104). (hist L7210-7225)

**Separate-filing optimizer**

- HOH/HOH and HOH/MFS splits - Section struck "RESOLVED 2026-06-20 (verified 2026-07-10)". (hist L7270-7298)

**Multi-return items**

- HoH leg stored as MFS - Struck "FIXED 2026-07-14" (syncLegFilingStatus). (hist L7302)
- Front-end tests for multi-return/optimizer UI - Struck "CLOSED 2026-07-14" (46 tests). (hist L7304)

**Schedule A charitable**

- Combined 50% ceiling and ordering - Marked RESOLVED 2026-07-12. (hist L7314)
- Charitable carryover character and 5-year expiry - Residue now built: per-category carryover fields and origin year (PfStandardDeductions.java:496+), vintage aging and SCHEDULE_A_CHARITY_CARRYOVER_EXPIRED (ScheduleAComputations.java:612-655). (hist L7315)

**Schedule A casualty**

- Multi-event 4684, 1033 conversion, 165(h)(5)(B) gain offset - Heading struck "BOTH VERIFIED DONE"; the mixed-path gain offset is now done by Form4684SectionA (lines 13-18 incl. 165(h)(5)(B) netting from the guided inputs), with the filed 4684 taking precedence. (hist L7318-7379)

**Schedule E deferred**

- $0-net carryforward, MFS trigger, Schedule E preview, 8582/6198 - All four bullets struck: FIXED V260, DONE V130, STALE (preview exists), BUILT V128. (hist L7385-7388)

**K-1 parked items**

- Passive vs nonpassive K-1 and section 469 - Struck "DONE 2026-07-14 (V129)". (hist L7393)
- K-1 statement semantic rework - Struck "DONE 2026-07-18"; the leftover parseAmount note is minor clean-up. (hist L7394-7399)
- K-1 MFS attribution, incl. Schedule D - Struck DONE 2026-07-14; the Schedule D residue is covered too, since all K-1 lists are now MFS-filtered up front (TaxReturnComputeService.java:4400-4416). (hist L7400)
- Other K-1 boxes (rental, guaranteed payments, 179) - Rental routed 2026-09-16; the parked items are now built too: guaranteed payments to Schedule E line 28 (TaxReturnComputeService.java:30032) and K1Section179.java feeding ScheduleEParts. (hist L7401)
- Schedule E Part II preview - form-tax-return-schedule-e.component.ts renders Part II nonpassive K-1 lines 29/32. (hist L7402)

**SQA Tier B2**

- Portable blocking families as scenarios - Marked AUTHORED 2026-07-12 (sc_00241-sc_00251). (hist L7408-7424)

**Form 8814 vs 8615**

- Suppress parent Form 8814 for a dependent_own child - Built: section 1(g)(7) mutual exclusion at TaxReturnComputeService.java:4121-4152 and KiddieTaxParentReader.java:247. (hist L7437-7447)

**Rental depreciation**

- Rental-tagged depreciation assets computed - Heading "BUILT 2026-09-02" (phases 1-3, V247). (hist L7475-7499)

**Passive K-1 at-risk**

- Passive K-1 losses through section 465 gate - Struck "FIXED 2026-09-15 (V258)". (hist L7501-7522)

**Form 8283 appraisal**

- Qualified-appraisal gate for gifts over $5,000 - Struck "FIXED 2026-09-15 (V257)". (hist L7524-7549)

**Territory exclusions**

- Pub. 570 deduction allocation for 931/933 - Struck "FIXED 2026-09-10". (hist L7556-7587)
- SE-tax deduction proration - Struck "FIXED 2026-09-16" (territorySelfEmploymentFraction). (hist L7605-7608)
- IRA deduction MAGI add-backs - Struck "VERIFIED CORRECT 2026-09-16". (hist L7615-7618)
- Form 4563 line 15 MAGI add-backs, plus Puerto Rico - Struck FIXED 2026-09-10; the Puerto Rico residue is now computed-first too (puertoRicoFigured in AdditionalDeductionsInputs.java:41 and EducationCreditsInputs.java:51). (hist L7623-7647)

**Form 8828**

- Holding-period percentage worksheet - Struck "BUILT 2026-09-11 (V248)". (hist L7649-7685)

**Form 2210-F**

- Prior-year alternative and gross non-farm income - Struck "FIXED 2026-09-16 (V259)". (hist L7687-7720)

**Section 163(j)**

- Two-way 163(j) income adjustment - Struck "FIXED 2026-09-10 (sc_00305)"; only an optional e2e re-run was suggested. (hist L7722-7768)

**Enhanced senior deduction**

- Senior deduction without opt-in - Struck "FIXED 2026-09-10"; the date-of-death limit is now handled too (age65AtDeath, Schedule1AComputations.java:877/883, A64). (hist L7770-7809)

**Form 8997**

- QOF blocker keyed on deferral codes Y/Z - Struck "FIXED 2026-09-11 (sc_00315)". (hist L7811-7844)

**ABLE 1099-QA**

- ABLE taxability and Form 5329 Part II - Struck "BUILT 2026-09-11 (V249)"; the ESA/QTP residue is marked DONE 2026-10-17 (A58). (hist L7846-7891)

**Unemployment repayment**

- Cross-year repayment to Schedule 1 line 24e - Struck "FIXED 2026-09-11". (hist L7893-7932)

**Unpersisted carryforwards**

- Rental passive loss and investment interest bridges - Struck "BOTH FIXED 2026-09-16 (V261)"; V261__rental_passive_and_investment_interest_bridges.sql. (hist L7935-7966)
