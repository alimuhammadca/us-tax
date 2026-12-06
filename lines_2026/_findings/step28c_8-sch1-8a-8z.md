# Step 28c - Form 1040 line 8, part C: Schedule 1 lines 8a-8z and line 9 - findings

Analysis only (parallel brief): no code changed, no tests run. Paths relative to `C:/us-tax`. `TRCS` =
`us-tax-be/src/main/java/com/ustax/microservices/TaxReturnComputeService.java`; `MS` = `us-tax-be/src/main/java/com/ustax/microservices/`;
`S1C` = `MS/Schedule1Computations.java`. Line numbers as of 2026-12-06.

Files written: `lines_2026/forms/{172,461,982,8853,8889,2555}.md`, `knowledge_2026/forms/{same}.md`, `flowcharts_2026/forms/{same}.md` +
`.drawio`; `mappings_2026/{1099-c,1099-a,1099-ltc,1099-sa,1099-q,1099-qa,1099-ls,1099-sb,1099-ptr,w-2g,1042-s,5498-sa,5498-esa,5498-qa}.md`.

---

## 0. 2026 Schedule 1 lines 8a-8z and 9 - numbering and code check

**Numbering.** The 2026 Schedule 1 (`IRS-Forms/2026/f1040s1.pdf p. 1`, IRS final, created 4/24/26) has the **same** sublines as 2025:
8a NOL, 8b gambling, 8c cancellation of debt, 8d Form 2555 exclusion, 8e Form 8853, 8f Form 8889, 8g Alaska PFD, 8h jury duty, 8i prizes
and awards, 8j not-for-profit activity, 8k stock options, 8l rental of personal property, 8m Olympic / Paralympic, 8n section 951(a), 8o
section 951A(a), 8p section 461(l), 8q ABLE, 8r scholarships not on W-2, 8s nontaxable Medicaid waiver (negative), 8t NQDC / nongovernmental
457, 8u incarcerated wages, 8v digital assets not reported elsewhere, 8z other; line 9 = 8a through 8z. No letter was added or moved (8v
already existed in 2025). Line 22 stays "Reserved for future use". New at the top of page 1: the Form 1099-K "included in error or for
personal items sold at a loss" entry (part A's line). The code's 23 operands (`S1C:682-685`) match.

**Per line (2026 i1040gi draft, p. 95-97) vs code (`S1C:479-685`):**

| Line | 2026 IRS rule | Code | Result |
|---|---|---|---|
| 8a | NOL deduction, negative; Instructions for Form 172 | 80% limit via rerun (`S1C:486-491`) | Match (carryover: D26-172-1) |
| 8b | Gambling winnings; 2026 losses limited to 90% on Schedule A | W-2G boxes 1 + 7 seed (`MS/Schedule1StatementDefaults.java:65-90`); 90% in `MS/ScheduleAComputations.java:920` | Match (help text D26-w2g-1) |
| 8c | Canceled debt, 1099-C box 2; Pub. 4681 exclusions | Form 982 breakdown (`S1C:496-515`) | Match (D26-982-1..3, D26-1099c-1) |
| 8d | Form 2555 **line 45**, negative | Line 45 (`TRCS:33561-33565`); comment at `S1C:516` wrongly says "line 45 + line 50" (comment only) | Match |
| 8e | Form 8853 lines 8, 12, 26 | `S1C:539`, `TRCS:11058` | Match |
| 8f | Form 8889 lines 16, 20 | `S1C:540`, `TRCS:10814` | Match |
| 8g, 8h, 8i, 8k, 8l, 8n, 8o, 8r, 8v | Typed amounts | Typed (`S1C:541-656`) | Match |
| 8j | Not-for-profit income | Typed + hobby Schedule C gross | Match |
| 8m | Olympic medals / USOC money; excluded on 24c when AGI <= $1,000,000 ($500,000 MFS) | Ceilings `MS/ReferenceData.java:903-904`; line 24c filled (D-8-10) | Match |
| 8p | Form 461 line 16 | `S1C:606-608` | Match (D26-461-1, -2) |
| 8q | ABLE taxable distributions (Pub. 907) | Computed ratio (`TRCS:5287-5305`) | Match (text D26-8z-2) |
| 8s | Nontaxable Medicaid waiver on line 1a / 1d, negative | `S1C:617` | Match (line 1d step) |
| 8t | NQDC / nongovernmental 457 incl. W-2 box 11 | `S1C:623` | Match (D26-1a-1 already open) |
| 8u | Wages while incarcerated | `S1C:630` | Match |
| 8z | Other taxable income (list type and amount); Coverdell / QTP taxable part; foreign gifts not income | Items list; QTP item; PFIC item | **D26-8z-1** (text), **D26-8c-1** (help) |
| 9 | 8a through 8z | 23 operands | Match |

---

## Findings

### D26-982-1 - farm-debt advisory names the wrong 3 years
- Severity: text only.
- IRS: `docs/books/2026/i982.pdf p. 2` (Line 1c): "50% or more of your aggregate gross receipts for the 3 tax years preceding the tax year in
  which the discharge ... occurs must be from the trade or business of farming" - for a 2026 discharge, 2023-2025.
- Code: `MS/QualifiedFarmDebt.java:28` - flag `COD_FARM_DEBT_NOT_QUALIFIED` text "for 2022-2024" (hard-coded; also the javadoc `:9-10` says
  2025). The UI label is right (`us-tax-ui/src/app/utils/other-incomes-screen.ts:136`, `TAX_YEAR-3`..`TAX_YEAR-1`).
- Fix: build the years from `ReferenceData.computeYear()` (`(y-3) + "-" + (y-1)`).
- Test: unit - `QualifiedFarmDebt.allowed` with `codFarmGrossReceiptsTest=false`, flags list -> message contains "2023-2025".
- Owner decision needed: no.

### D26-982-2 - joint return: the QPRI $750,000 limit is applied per spouse's screen
- Severity: wrong tax amount (rare: canceled main-home debt over $750,000 entered on both screens, with a pre-2026 written arrangement).
- IRS: `i982.pdf p. 1` What's New: "The maximum amount you can treat as qualified principal residence indebtedness is $750,000 ($375,000 if
  married filing separately)"; `p. 3` repeats it - one limit per return.
- Code: `TRCS:30969` adds `CodQpri.exclusion(form, filingStatus)` for each spouse's screen; each is capped at $750,000
  (`MS/CodQpri.java:30-41`, `:90-93`), so a joint return can exclude up to $1,500,000.
- Fix: in `computeCodExclusionBreakdown`, after the loop, cap `qpriElected` at `CodQpri.limit(filingStatus)` (make `limit` package-visible).
- Test: MFJ, taxpayer screen QPRI $600,000, spouse screen QPRI $400,000 (no loan details), gross COD $1,000,000 -> QPRI exclusion
  $750,000, line 8c $250,000 (today $1,000,000 excluded, line 8c $0).
- Owner decision needed: no.

### D26-982-3 - qualified farm debt cap: none when nothing is entered; only the NOL counts as an attribute
- Severity: wrong tax amount (rare).
- IRS: `i982.pdf p. 2` (Line 1c): "You can't exclude more than the total of your (a) tax attributes (determined under section 108(g)(3)(B)),
  and (b) basis of property used or held for use in a trade or business or for the production of income. Any excess is included in
  income."
- Code: `MS/QualifiedFarmDebt.java:34-45` - cap = farm bases + the typed line 8a NOL; applied only `if (cap.signum() > 0 ...)`, so with no
  basis / NOL entered the whole elected amount is excluded; GBC / MTC / capital loss / passive / FTC carryovers are ignored.
- Fix: cap = farm bases (11a-c) + NOL carried in + capital loss carryover + passive loss carryover + 3 x (GBC + MTC + FTC carryovers)
  (the section 108(g)(3)(B) "adjusted tax attributes"), applied also when 0 (with an advisory asking for the bases when all are blank).
- Test: farm debt $50,000 elected, tests Yes, no bases / attributes -> exclusion $0, line 8c $50,000, advisory; with land basis $30,000 ->
  exclusion $30,000.
- Owner decision needed: no.

### D26-1099c-1 - a canceled farm or business debt goes to Schedule 1 line 8c
- Severity: wrong form display (AGI the same); possibly wrong tax (SE tax / QBI on Schedule F / C - not settled from the sources).
- IRS: `docs/books/2026/i1040sf.pdf p. 6` (Schedule F line 8, other income): "Income from cancellation of debt ... it should send you a Form
  1099-C". (Pub. 4681 / Pub. 334 / Pub. 225 not in the sources.)
- Code: `MS/Schedule1StatementDefaults.java:92-117` seeds every Form 1099-C box 2 into `otherIncomeCancellationOfDebt8c`; no question
  marks a debt as farm or business.
- Fix: a per-1099-C answer "This debt was: personal / my farm / my business (which)", routing farm debt to Schedule F line 8 and business
  debt to Schedule C line 6 instead of line 8c (exclusions unchanged).
- Test: 1099-C box 2 $5,000 marked farm, one farm -> Schedule F line 8 +$5,000, Schedule 1 line 8c blank.
- Owner decision needed: **yes** (new statement field). Question: "Add a question on the Form 1099-C screen saying whether the canceled
  debt was personal, a farm debt or a business debt, so a farm / business debt goes to Schedule F line 8 / Schedule C line 6 instead of
  Schedule 1 line 8c? (yes/no)"

### D26-1099a-1 - forfeited CCC loan recognised by lender name, not by "CCC" in box 6
- Severity: wrong tax amount (Schedule F line 5 left blank when the filer did not type it).
- IRS: `IRS-Forms/2026/f1099a.pdf p. 4` Box 6: "If 'CCC' is shown, the form indicates the amount of any Commodity Credit Corporation loan
  outstanding when you forfeited your commodity."
- Code: `MS/ScheduleFIncomeFill.java:45` + `:197-200` count a 1099-A only when `lenderNameAddress` contains "commodity credit";
  `descriptionOfProperty` (box 6) is not read.
- Fix: in `sum` (CCC case) also accept `descriptionOfProperty` matching `(?i)\bCCC\b`.
- Test: one farm, 1099-A lender "USDA FARM SERVICE AGENCY", box 6 "CCC", box 2 $8,000 -> Schedule F line 5 (CCC forfeited) $8,000.
- Owner decision needed: no.

### D26-172-1 - NOL carryover to 2027 is "carried in minus allowed", not Part II line 1 minus line 9
- Severity: wrong tax amount (next year's NOL deduction overstated).
- IRS: `docs/books/2026/i172.pdf p. 6`: "Line 9 - Modified Taxable Income. Combine lines 2 through 8 ... Line 9 must be modified so that NOLs
  unused due to the 80% limitation may be carried forward. • Start with the amount on line 2. • Add back any NOL deduction already taken. •
  Add any deduction taken under section 250 or section 199A. • Subtract the amount of any pre-2018 NOLs. • Multiply this total amount by
  20% and subtract this number from the amount you would have input on line 9 ... Line 10 - NOL Carryover ... subtract line 9 from line 1."
  Lines 3-8 add back the capital loss deduction (line 3), section 1202 exclusion (4) and the AGI-based refigured items.
- Code: `TRCS:8993-8994` - `remaining = nolAvailable - nolApplied; carryforward = remaining + ebl461 + currentYearNol`.
- Fix: in the section 172 block compute Part II line 9 = max(0, TI without this NOL + capital loss deduction (Schedule D line 21 /
  Form 1040 line 7a loss) + section 1202 exclusion + AGI-based refigure + ...) - 20% x (TI without NOL + QBI/250 - pre-2018); carryover
  = max(0, nolAvailable - line 9) (post-2017 part; pre-2018 part tracked as now) + EBL + current-year NOL. Put it in `Form172Rules`.
- Test (`lines_2026/forms/172.md` section 11): single, wages $66,100, net capital loss $5,000 ($3,000 deducted), NOL carried in $100,000
  post-2017, standard deduction -> line 8a ($37,600), carryover to 2027 $59,400 (today $62,400).
- Owner decision needed: no.

### D26-461-1 - excess business loss advisory says "carries forward ... to 2026"
- Severity: text only.
- IRS: `docs/books/2026/i461.pdf p. 1`; `i172.pdf p. 4` - the 2026 excess business loss is an NOL carryover to 2027.
- Code: `S1C:446-449` flag `SECTION_461L_EXCESS_BUSINESS_LOSS_CARRYFORWARD` - "carries forward as a net operating loss to 2026".
- Fix: `"... to " + (ReferenceData.computeYear() + 1)`.
- Test: Schedule C loss $400,000, single -> line 8p $144,000, message contains "to 2027".
- Owner decision needed: no.

### D26-461-2 - Form 461 not produced for a single-line loss over $128,000 when there is no excess loss
- Severity: wrong form display (required form missing).
- IRS: `i461.pdf p. 1` Who Must File: "File Form 461 if ... either (i) your net losses from all of your trades or businesses are more than
  $256,000 ($512,000 ...), or (ii) you would report a loss of more than $128,000 on any one of Form 461, lines 1 through 8."
- Code: `MS/AdjustmentFormFields.java:134-136` - `note461` returns unless `excess > 0`.
- Fix: also note the form when any of line 3 (Sch C), line 4, line 5, line 6, capital line is below -$128,000 (single threshold for all
  statuses per the text); line 16 then printed as the positive / zero sum and line 8p 0.
- Test: single, Schedule C loss $150,000, wages $200,000 -> Form 461 attached with line 2 ($150,000), line 16 $106,000, Schedule 1 line 8p 0.
- Owner decision needed: no.

### D26-8853-1 - LTC help says the per diem limit is $420 for 2026
- Severity: text only (compute uses $430).
- IRS: `docs/books/2026/i8853.pdf p. 10`: "*$430 is the 2026 per diem limit for periodic payments".
- Code: `us-tax-ui/src/app/data/msa-ltc-help.ts:120` ("Each day allows $420 tax-free for ${TAX_YEAR}"), `:123`, header `:4`; javadoc of
  `computeForm8853FromInputs` (`TRCS:10155-10163`) "$420/day", "Schedule 2 line 17e / 17f" (2026: 13e / 13f).
- Fix: $430 (better: read `LTC_PER_DIEM_LIMIT` from reference data); fix the javadoc.
- Test: UI unit / e2e on the LTC help text contains "$430".
- Owner decision needed: no.

### D26-1099sa-1 - Form 1099-SA code 6: the date-of-death FMV taxed on this year's return
- Severity: wrong tax amount.
- IRS: `IRS-Forms/2026/f1099sa.pdf p. 3`: code 6 "Death distribution after year of death to a nonspouse beneficiary"; "Nonspouse beneficiary
  ... Report the FMV on your tax return for the year the account owner died even if you received the distribution from the account in a
  later year ... Any earnings on the account after the date of death (box 1 minus box 4 of Form 1099-SA) are taxable. Include the earnings
  on the 'Other income' line". (`i8889.pdf p. 3` - FMV on line 14a - is for the year of death, code 4.)
- Code: `MS/HsaMsaRules.java:134-139` (`line14aAmount`) - code 6 -> box 4 as Form 8889 line 14a of the 2026 return; box 1 - box 4 not
  reported.
- Fix: code 6 entries contribute 0 to line 14a (and do not trigger the Part I skip on their own); add max(0, box 1 - box 4) as a Schedule 1
  line 8z item "HSA earnings after the account holder's death"; advisory that the FMV belonged on the year-of-death return.
- Test: 1099-SA HSA code 6, box 1 $10,500, box 4 $10,000, no other HSA -> Form 8889 line 14a 0 (or no form), Schedule 1 line 8z item $500;
  today line 14a $10,000 / line 16 $10,000.
- Owner decision needed: no.

### D26-w2g-1 - line 8b help: 2025 W-2G thresholds, no 90% loss limit
- Severity: text only.
- IRS: `docs/books/2026/iw2g.pdf p. 1`: "The minimum threshold amount for payments made in calendar year 2026 is $2,000"; `fw2g.pdf p. 5`:
  "You can deduct 90% of your gambling losses ... cannot be more than the amount of your winnings"; `i1040gi.pdf p. 95` same.
- Code: `us-tax-ui/src/app/data/other-incomes-help.ts:176-182` ($1,200 / $1,500 / $600 thresholds; losses "up to the winnings"), header
  comment `:14-16`.
- Fix: "A Form W-2G comes for winnings of $2,000 or more (poker tournaments over $5,000) ... Losses are an itemized deduction on Schedule A:
  90% of them, up to the winnings."
- Test: help text contains "90%" and "$2,000".
- Owner decision needed: no.

### D26-8z-1 - Schedule 1 line 8z item text "allocated to 2025" on a 2026 return
- Severity: text only (printed Schedule 1 line 8z description).
- IRS: `IRS-Forms/2026/f1040s1.pdf p. 1` line 8z "List type and amount"; Form 8621 line 16b is the excess distribution allocated to the
  **current** (2026) year.
- Code: `TRCS:5359` - `"Form 8621 line 16b - PFIC excess distribution allocated to 2025"`.
- Fix: `"... allocated to " + ReferenceData.computeYear()` (reported by the line 3b step).
- Test: PFIC excess distribution with a current-year slice $1,000 -> line 8z item description ends "allocated to 2026".
- Owner decision needed: no.

### D26-8z-2 - ABLE advisory cites the 2025 i1040gi page
- Severity: text only.
- IRS: Schedule 1 line 8q is on `i1040gi.pdf p. 96` (2026 draft).
- Code: `TRCS:5303` flag `ABLE_QUALIFIED_EXPENSES_NOT_ENTERED` "(i1040gi p.92)".
- Fix: name the instruction without a page ("Instructions for Form 1040, Schedule 1 line 8q").
- Test: none needed beyond message text.
- Owner decision needed: no.

### D26-8c-1 - 1099-C help says most student loans forgiven in 2026 aren't taxable
- Severity: text only (help; no automatic exclusion exists).
- IRS: `docs/books/2026/i1099ac.pdf p. 1` What's New: "Mortgage and student loan forgiveness relief expires in 2025. The exclusion from
  income of discharged ... qualified student loan debt under section 108(f)(5) expires on December 31, 2025."
- Code: `us-tax-ui/src/app/data/other-incomes-help.ts:71-72` - "(most student loans forgiven in ${TAX_YEAR} aren't taxable)"; header
  comment `:11-12` (2021-2025).
- Fix: "a student loan forgiven in 2026 is income unless an exclusion applies (for example death or disability, or certain work-based
  programs) - see Pub. 4681 / Pub. 525".
- Test: help text no longer says forgiven student loans aren't taxable.
- Owner decision needed: no.

---

## Not settled from the IRS texts (sources missing)

- Insolvency on a joint return (both spouses' insolvency pooled against the joint canceled debt, `TRCS:30998-31003`) - Pub. 4681 not in the
  sources.
- Form 2555 high-cost locality limits (`Form2555HighCostLocalities.FORM2555_HIGH_COST_HOUSING_LIMITS_2026`) - Notice 2026-25 not in the
  sources.
- Form 1099-Q / 1099-QA box 6 (recipient not the designated beneficiary) - Pub. 970 / Pub. 907 not in the sources; the boxes are stored, not
  used.
- Form 1099-LS / 1099-SB ordinary / capital split - Rev. Ruls. 2009-13 / 2020-05 not in the sources (advisory only in the app).
- Whether a canceled farm / business debt on Schedule F / C is self-employment income (D26-1099c-1) - Pubs. 225 / 334 / 4681 not in the
  sources.
- ABLE 2026 annual contribution limit ($20,000 in `MS/Wave2FieldsW7.java:50`, from the 2026 i5329 draft) - the i5329 was not re-read in this
  step (line 4a / Form 5329 step).
