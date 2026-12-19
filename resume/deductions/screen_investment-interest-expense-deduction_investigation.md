# Interest on money borrowed to invest, Form 4952 (`investment-interest-expense-deduction`) - read-only investigation (2026-12-19)

Sources: review page `taxpayer__investment-interest-expense-deduction.md`; UI `forms/form-interest-expense.component.ts` (445 lines),
`data/investment-interest-help.ts`, `data/carryover-rows.ts:172-180`; backend `TaxReturnComputeService` 5895-5925 (assembly), 35302-35330
(`mergeForm4952Inputs`), 35350-35420 (`computeForm4952`), `Form4952StatementIncome.java`, `Form4952Line4dFill.java`, `Form4952Line4g`,
`Form4952Line8Parts`, `Form4952Amt`, `K1CodedItems.withForm4952`, `personal/InvestmentInterestExpenseMapper.java`; yaml
`yamls/4952-investment-interest-expense-deduction.yaml`. IRS: **2026 Form 4952 with its instructions** (`docs/IRS-Forms/2026/f4952.pdf`, final 2026 form).
Spouse copy `investment-interest-expense-deduction-spouse`: same component, "your spouse" wording, the spouse's own statements (recipient TIN =
spouse SSN); on a joint return both copies are SUMMED field by field into one Form 4952 (`mergeForm4952Inputs`); on separate returns each is its
own. Heading already "Interest on money borrowed to invest" (names table applied). No dependent copy.

## A. Possible defects

| # | Item | Verdict | Evidence / example |
|---|---|---|---|
| A1 | **Joint return: the spouse's Forms 1099-INT / 1099-DIV are left out of line 4a when only the Family Head's copy says Yes** | **REAL (figure, High)** | :5899-5902 - the Family Head's `fill` takes only statements NOT owned by the spouse SSN; the spouse's `fill` returns unchanged unless the spouse copy has `needsForm4952 = true` (`Form4952StatementIncome.fill` first line); `afterK1` returns early because the Family Head screen said Yes. Form 4952 is one per joint return and the limit is "your net investment income" (combined, IRC 163(d), code comment :5893). Example: Family Head margin interest $3,000 and Form 1099-INT $500; spouse Form 1099-DIV $4,000 ordinary, $0 qualified; only the Family Head answers Yes. Correct: line 4a $4,500, line 6 $4,500, line 8 $3,000. App: line 4a $500, line 8 $500, $2,500 carried to 2027. Fix: on a joint return fill a blank 4a/4b from BOTH spouses' statements when either copy says Yes (or with B-Q3 below, one household screen). |
| A2 | **Blank line 4a leaves out Form 1099-OID interest and interest typed on the Interest income screen** | **REAL (figure)** | `Form4952StatementIncome.fill` sums only `1099-int` boxes 1 + 3 and `1099-div` (+ dividend screens); no 1099-OID, no Interest income screen rows (seller-financed note, no-statement interest), no nominee / accrued-interest / bond-premium changes (the dividend side was fixed by D26-3a-1, the interest side was not). IRS line 4a: "income ... from interest, ordinary dividends ..., annuities, and royalties". Example: Form 1099-OID box 1 $2,000 only, margin interest $1,500: correct line 8 $1,500; app line 4a $0 -> line 8 $0, $1,500 carried. Fix: use the person's Form 1040 line 2b part (taxable interest) the way 3b is used. |
| A3 | Save message "Still to answer: the gross investment income" when line 4a is blank, although a blank 4a is filled from the statements | REAL | `missingAnswers` :375 has no statements check; `statementInterest`/`statementDividends` already loaded. Say it only when no statement and no K-1 is on file. |
| A4 | Line 4d (net gain) is filled from Schedule D when blank (Form4952Line4dFill, 2026-11-28) but the screen and help never say so; help says "If the losses are more than the gains, leave it blank" | REAL (help stale; users will type) | `incomeFields[2]` :285 no placeholder/line; help `netGainFromDispositionOfInvestmentPropertyLine4d`. |
| A5 | Line 5 help: miscellaneous itemized deductions "aren't allowed for 2018 through 2025" | REAL (help wrong for 2026) | 2026 Form 4952 line 5: "Don't include any miscellaneous itemized deductions, which aren't allowed deductions in tax years beginning after 2017." |
| A6 | Line 4b help "If you leave this box blank, box 1b ... is used" | REAL (help, small) | since D26-3a-1 a blank 4b = the person's Form 1040 line 3a part (box 1b + screen qualified, less nominee / holding-period exceptions). |
| A7 | Imported 2025 line 7 carryover not shown | REAL (page finding) | compute imports when line 2 blank (:35360); the screen shows an empty box; the "Amounts carried over from last year" screen has the row (`carryover-rows.ts:172`). |
| A8 | Both K-1 notes shown with no K-1 on file | REAL (relevance) | template :85, :95 unconditional. |
| A9 | `pointer-note` unstyled / screen names not links | ALREADY FIXED | R56 style :178; `form-link` links :141-147. Remaining: "or enter the part there yourself" wording now reads "this part still comes off Schedule A, and you deduct it on that screen yourself" - OK. |
| A10 | Key names carry 2024 | ALREADY FIXED | keys now `...FromPriorYearLine2`, `amtDisallowedInvestmentInterestFromPriorYear` (:31-32; yaml and mapper match). |
| A11 | Gate Clear clears only the gate answer | NOT REAL | `normalizeForSave` :392-396 nulls every other key when the gate is not Yes. |
| A12 | Joint return: a joint margin loan can be typed on both copies (doubled) | REAL (design; see Q3) | `mergeForm4952Inputs` sums line 1, 2, 4a, 4b, 4d, 4e, 4g, 5 and the parts. |
| A13 | Local CSS (`.radio-group`, `.radio-option` unused; own grid) and Yes/No groups without `aria-labelledby` | REAL (consistency; aria already parked outstanding.md 1750 (f)) | styles :172-180; `#yesNo` template. |
| A14 | Placeholders carry information ("Same as carried over", "Worked out from Schedule D", "From your statements: ...") | REAL (S21) | :279, :286, :343-346. |

Tax wording to verify (page list) - all checked against the 2026 Form 4952 instructions:
- Line 4a includes qualified dividends, line 4b takes them out ("Enter the portion of ordinary dividends included on line 4a that are qualified
  dividends") - a plain label must say "all dividends (box 1a)", not "dividends net of qualified".
- Line 4d/4e are investment-property only ("from the disposition of property held for investment"; 4d "include capital gain distributions ...
  and capital loss carryovers") - compute already backs out Schedule D lines 4/11 and a main home (Form4952Line4dFill); keep "change".
- Line 5 "most people: 0" - SETTLED: miscellaneous itemized deductions are not allowed (after 2017); only allowed deductions (depreciation /
  depletion on investment assets, K-1 amounts) - the hint is right.
- Line 4g election is the taxpayer's: "You should consider the tax effect ... before making this election. Once made ... can be revoked only
  with IRS consent"; "must make this election on a timely filed return, including extensions" - the app may suggest, never decide.
- Standard-deduction filers: keep the form - the carryforward (line 7) still arises ("figure the amount ... you can carry forward"); H&R Block
  help: "If you're taking the standard deduction, you won't be able to deduct investment interest."
- "An activity where you cannot lose your own money" - too loose; IRS term is "an activity for which you aren't at risk" (Form 6198). Keep the
  IRS term with a short example (non-recourse loan).

## B. Not checked on the page

States: gate blank / No -> only the gate (No with a 2025 carryover still makes the form: compute `carryOnly` :35352 - except an explicit No,
which `!Boolean.FALSE` blocks - see A15 below). Yes -> four sections; election amount only
on Yes; each part's amount + pick list on its Yes; pick list "None entered yet" with links when the person has no rental / business / farm.

| # | Extra | Verdict |
|---|---|---|
| A15 | Gate answered **No** while a 2025 line 7 carryover exists: `carryOnly = carryover > 0 && !FALSE(needsForm4952)` -> no Form 4952 | UNCERTAIN (not counted) | `computeForm4952` :35351 comment "unless the screen says No" = deliberate; the Schedule A path also receives the carryover (:5981-5983) - not traced whether it still reaches line 9 / carries to 2027. IRS line 2: "Enter the amount from your 2025 Form 4952, line 7" - the carryover continues whatever the answer. Safer UI fix either way: skip the gate when a carryover is known (page finding). |

Yaml vs payload vs columns vs compute: all 19 keys of `KEYS` are in the yaml and `InvestmentInterestExpenseMapper` (both directions) and read by
compute (`mergeForm4952Inputs` sum list + `Form4952Line8Parts` + `Form4952Amt`). No mismatch.

Help vs IRS (wrong sentences): A4, A5, A6. Line 1 exclusions (personal / passive / capitalized / tax-exempt / life-insurance after June 8, 1997),
the working-interest exception, the 4952 not-needed exception, the election timing (section 301.9100-2) and the parts routing (royalties ->
Schedule E, business -> its schedule, at-risk -> Form 6198 line 4) match the 2026 instructions.

## C. Owner questions

**Q1. The election: should the app suggest an amount, or only explain?**
- IRS: "You should consider the tax effect of using the qualified dividends and capital gains tax rates before making this election. Once made,
  the net capital gain election can be revoked only with IRS consent." (2026 Form 4952, line 4g). No rule on software.
- TurboTax: "Make a Capital Gain Election - Your return shows qualified dividends or capital gains income of {value}. You may increase your
  investment interest deduction by electing to treat as much as {MAXELECTION} of your capital gain income as investment income. If you don't make
  the election, you can carry over the unused investment interest" (fdi10102569 / fdi10102572 "...If you make this election you will maximize
  your investment interest deduction"), field "Capital Gain Election Amount" - suggests the maximum useful amount.
- H&R Block: "Capital Gain / Qualified Dividend Election - Your investment interest is $ more than your investment income. You can elect to treat
  some or all of your $ qualifying dividends and net capital gains as ordinary income ... they will be taxed at a higher rate. Enter the portion"
  (F4952KB `ElectionToIncludeCapGains`) - figures shown, no suggested amount.
- Verdict: **IRS SILENT, COMPETITORS DIFFER (TurboTax names the maximum, H&R Block only the figures) - OPEN for the owner.** Recommendation: ask
  only when line 3 > line 6 and there are qualified dividends / net capital gain; show "up to $X would let you deduct all your interest now"
  (X = min(line 3 - line 6, line 4b + line 4e)) as a hint, box blank, default No. No new field. Example: $800 left over, $2,000 qualified
  dividends -> hint $800; electing taxes $800 at 22% instead of 15% (+$56) and deducts $800 now (-$176 at 22%) instead of next year.

**Q2. May the gain and dividend boxes become read-only lines fed by the statements and Schedule D, editable through "change"?**
- IRS: lines 4a-4e are figures of the return (interest, dividends, Schedule D gains), adjusted only for non-investment property.
- TurboTax: reads them - "You are reporting net capital gains of {..}. Did any of the gains result from the sale or disposition of non-investment
  property?" then only the non-investment amounts (fdi10102566-68); "Other Investment Income ... re-enter the type and amount here" only for
  annuities / nondepreciable rental / equity-financed lending (fdi10102565).
- H&R Block: "We've already included these income items for you: Interest, Dividends, Capital gains distributions, Gains from the disposition of
  investment property, [K-1 boxes], Form 8814"; asks only "annuity or royalty income ... These are uncommon" (F4952KB `OtherInvestmentIncome`).
- Verdict: **IRS SILENT, BOTH COMPETITORS AGREE - YES.** Read-only lines with "change" revealing today's boxes (typed wins, as now). No new
  field. Prerequisite: A1, A2 fixed so the read-only figure is right.

**Q3 (new). One screen per joint return?** IRS: one Form 4952 per return ("Name(s) shown on return"; limit = the return's net investment
income). TurboTax (fdi10102561) and H&R Block (F4952KB1) ask it once per return, no "whose". Verdict **SETTLED BY IRS TEXT + COMPETITORS
AGREE**; needs the owner only because it hides the spouse copy on a joint return (sidebar change) and folds saved spouse values into the
Family Head's (same pattern as N-85 item 4, Form 8863, answered YES). Example: joint $3,000 margin interest typed on both tabs today = $6,000.

## D. Build list

| Item | Decision |
|---|---|
| A1 joint-return statement fill from both spouses + unit test (example above) | DO |
| A2 line 4a = taxable interest incl. Form 1099-OID and the Interest income screen (line 2b part) + test | DO |
| A15 skip the gate when a carryover is known; confirm the No path in compute | DO (UI) / VERIFY (compute) |
| A3 missing-answers check; A4/A5/A6 help; A8 K-1 notes only with a K-1; A13 CSS / aria; A14 placeholder text to lines under fields | DO |
| A7 show the carried amount "Carried over from your 2025 return: $x - change" | DO (read the bridge / last year's line 7; no new field) |
| Q2 read-only income lines with "change" | DO (after A1/A2) |
| Q1 election only when it can help, with figures | DO (asking rule) / hint amount NEEDS OWNER (Q1) |
| Result line "Deductible this year $x - carried to next year $y" from the last calculation; standard-deduction sentence | DO |
| "Less common" closed block: three parts + AMT carryover box; royalties part only with a royalty property, business part only with a business/farm | DO (no field change) |
| Label rewrites (page table) | DO, except "cannot lose your own money" -> ADAPT ("an activity you are not at risk in (for example one financed by a loan you are not personally liable for)") and 4a label -> ADAPT ("all dividends, box 1a") |
| Gate split into two questions (interest paid / carryover) | ADAPT: one question "Did you pay interest in 2026 on money you borrowed to invest, for example a margin loan?"; carryover shown as a fact (A7/A15); no new field |
| One screen per joint return (Q3) | NEEDS OWNER (sidebar + moving saved spouse values) |
| Standard: no information in placeholders; elections only when they can change the result, with the consequence; "From your statements: $x - change" | suggestions for the standard |

Competitors do better: both read income from the return and ask only "other investment income"; H&R Block states the carryover "We've included
this amount"; TurboTax computes the maximum election.

Tests pinning today: e2e `investment-interest-screen.spec.ts`, `mfs-spouse-investment-interest-expense.spec.ts`, `line4952-interest-expense.spec.ts`,
`form4952-line4a-from-statements.spec.ts`, `form4952-line8-parts-to-activities.spec.ts`, `form4952-amt-carryforward.spec.ts`,
`form4952-preview-render.spec.ts`, `form8815-parts-and-4952-guide-ui.spec.ts`; backend tests on `Form4952StatementIncome`, `Form4952Line4dFill`,
`Form4952Line4g`, `Form4952Amt` (grep `Form4952` under src/test - not listed one by one).

## E. Not verified
- A15: whether the prior-year bridge (`importedPriorYearInvestmentInterestCarryforward`) also reaches Schedule A some other way when the gate is No
  (the comment at :5908 says it reached "only the Standard or itemized deductions path" before) - read, not run.
- A2: the exact Interest income screen keys for no-statement interest (named from the screen's purpose, not traced).
- Rendered screen not seen; help popups read from code.
