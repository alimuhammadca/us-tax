# Findings - steps 16-18 (Form 1040 lines 4a, 4b, 4c; Form 8606; Forms 1099-R and 5498)

Parallel analysis step, 2026-12-06. No code changed. Paths relative to `C:/us-tax`. `TRCS` =
`us-tax-be/src/main/java/com/ustax/microservices/TaxReturnComputeService.java`; `MS` = `us-tax-be/src/main/java/com/ustax/microservices/`.
Sources: `docs/books/2026/` and `docs/IRS-Forms/2026/` (page = PDF page). All 2025 ids (D-4a-*, D-4b-*, D-4c-*, D-8606-*, D-1099-r-*)
were re-checked and are fixed. 2026 amounts already in code: QCD $111,000 / SIE $55,000 (`MS/ReferenceData.java:609`, `:618`), HSA
$4,400 / $8,750 (`:715-716`).

Order of priority: D26-4b-3, D26-5498-1, D26-1099-r-1, D26-4c-1, D26-4b-2, D26-4b-1, D26-4b-4, D26-8606-1, D26-4c-2.

---

## D26-4b-3 - Roth excess contribution returned with earnings (codes 8 + J) is taxed in full through Form 8606 line 19

- **Severity:** wrong tax amount (over-statement).
- **IRS:** `books/2026/i8606.pdf p. 14`, Line 19: "Don't include on line 19 any of the following ... 3. Distributions that are a return
  of contributions under Return of IRA Contributions, earlier." `p. 7`: returned 2026 contributions - "Don't report the contribution or
  distribution on Form 8606 ... include the amount of the distribution ... on line 4a. Also include the related earnings on ... line
  4b." `IRS-Forms/2026/f1099r.pdf p. 5`: "Roth IRAs ... An amount shown in box 2a may be taxable earnings on an excess contribution."
  Code 8 is used with J (`i1099r.pdf p. 20`).
- **Code:** `TRCS:19892-19915` (`computeIraForPerson`) - any entry with code J adds its box 1 to `rothCodeJGross` and counts in
  `rothCodeJOrTCount` (so `hasException2` fires, `TRCS:19991`); with Form 8606 line 19 blank, `TRCS:20087-20090` sets line 19 = J + T
  gross. The returned contribution (box 1 - box 2a) lands on line 19 and, with no Roth basis typed, on line 25c. The code-8 earnings
  add-back (`LowIrsFixesChunk1.returnedContributionEarnings`, `TRCS:20103`) only works for a typed traditional `returnOfContributionAmount`.
- **Fix:** in `computeIraForPerson`, treat an entry whose codes contain both "8" and "J" as a returned Roth contribution: do not add it
  to `rothCodeCount` / `rothCodeJOrTCount` / `rothCodeJGross`; keep its box 2a in `taxableBox2a`; collect it in a new local
  `rothReturnedBox2a`, and after the Form 8606 override (`TRCS:20098-20104`) add `rothReturnedBox2a` to `taxableAmount` (the override
  otherwise discards box 2a). Its box 1 stays in `grossIra` (line 4a). Keep the code-8 base for the Form 5329 10% on earnings as is.
  Put the logic in a helper (e.g. `IraDistributionRouting.isReturnedRothContribution(codes)`) - constant-pool limit.
- **Test:** single, age 40; Form 1099-R box 1 5,000, box 2a 300, box 7a "8J" (and also "8, J"), box 7b unchecked; IRA screen
  `hadIraDistributions` Yes, `hasRothIraDistributions` Yes, line 19 blank, no basis -> line 4a 5,000, line 4b 300, no Form 8606 Part III
  amount (currently 4b 5,000).
- **Owner decision needed:** no.

## D26-5498-1 - RMD prior-year balance never filled from last year's Form 5498

- **Severity:** wrong tax amount (no RMD / Form 5329 Part IX excise when the balance is left blank because the screen relies on the
  fill).
- **IRS:** Pub. 590-B (2025) - the RMD uses "your account balance at the end of" the prior year; `IRS-Forms/2026/f5498.pdf p. 4` box 5
  "Shows the FMV of all investments in your account at year end".
- **Code:** `MS/PriorYearCarryC.java:316` queries `SeForm5498 ... "uid = ?1 and taxYear = ?2", uid, year - 1`. `taxYear` is the
  printed-year payload field (`MS/statement/Form5498Mapper.java:104`; entity comment `us-tax-be/src/main/java/com/ustax/entity/SeForm5498.java:24`)
  that the UI never sends (grep of `us-tax-ui/src/app` finds no `taxYear` in statement payloads); statements are scoped by
  `returnTaxYear` (`Form5498Mapper.java:44`, `:74`). The fill (`PriorYearCarryFill.java:164`) therefore never finds a row. Same query
  shape for Form 5498-SA at `PriorYearCarryC.java:349`.
- **Fix:** query `"uid = ?1 and returnTaxYear = ?2"` in both places (keep `year - 1`).
- **Test:** e2e (two-year, like `stage2c-ira-pension-carries.spec.ts`): 2025 return with a Form 5498 (participant = taxpayer, IRA box,
  box 5 100,000); 2026 return, taxpayer age 75, IRA screen RMD balance blank -> `rmdPriorYearEndIraBalance` filled 100,000 and the RMD
  computed (advisory naming "box 5 of the 2025 Forms 5498"). A unit test can extract the row filter into a static method over a list.
- **Owner decision needed:** no.

## D26-1099-r-1 - a Roth IRA Form 1099-R with two box 7a codes typed together goes to lines 5a / 5b

- **Severity:** wrong line (4a / 4b vs 5a / 5b); total income usually the same, but Form 8606 / Form 5329 treatment and line 4c differ.
- **IRS:** `books/2026/i1099r.pdf p. 16`: "When applicable, enter a numeric and an alpha code"; `p. 17`: box 7b - "Do not check the box
  for a distribution from a Trump account, from a Roth IRA that is not a Roth SIMPLE IRA, or for an IRA recharacterization"; Table 1
  (`p. 20-21`): J used with 8, P, S.
- **Code:** `MS/IraDistributionRouting.java:67-79` (`codes`) splits only on non-alphanumerics, so "J8", "8J", "PJ", "JS" is one token and
  `hasIraOnlyCode` is false; with box 7b blank the statement is skipped by the IRA path and taken by the pension path (`TRCS:21025`).
  `TaxReturnComputeService.parseDistributionCodes` (`TRCS:37754-37775`) already splits two-character tokens (D-1099-r-9).
- **Fix:** make `IraDistributionRouting.codes` return `TaxReturnComputeService.parseDistributionCodes(getString(entry, "distributionCodes"))`.
- **Test:** Form 1099-R box 1 5,000, box 2a 300, box 7a "J8", box 7b unchecked -> line 5a null and line 4a 5,000 (with D26-4b-3, line
  4b 300). Unit test: `IraDistributionRouting.isIra` true for "J8", "8J", "JS".
- **Owner decision needed:** no.

## D26-4c-1 - the SIE notation is counted as a second exception, so a QCD to a split-interest entity demands the breakout statement

- **Severity:** wrong form display / a blocking (overridable) flag that the IRS rule does not require.
- **IRS:** `books/2026/i1040gi.pdf p. 31`, Line 4c: "If more than one exception applies, check a box for each exception and include a
  statement showing the amount of each exception"; box 3 also carries "a word or code" another publication requires. "SIE" belongs to
  Exception 3 (Pub. 590-B (2025) p. 14; `i1040gi.pdf p. 30`, Exception 3 "This includes any amount (up to $55,000) of a one-time QCD to a
  split-interest entity").
- **Code:** `TRCS:20276` sets the person's box-3 flag from `hasHfd || hasOtherLine4cWriteIn || LowIrsFixesChunk1.hasSie(iraForm)`;
  `TRCS:19069`, `:19080-19086` count box 3 as a category; QCD + SIE -> 2 categories -> `LINE4_EXCEPTION_BREAKOUT_STATEMENT_REQUIRED`
  (`TRCS:19110-19137`).
- **Fix:** keep box 3 checked for SIE, but count box 3 as an exception category only when an HFD or another write-in applies. Add a
  boolean to `IraPersonComputation` (e.g. `hasBox3Exception = hasHfd || hasOtherLine4cWriteIn`) and use it for
  `line4ExceptionCategoryCount` / `nonException2Count`; keep `line4cBox3` for the output.
- **Test:** age 72, IRA Form 1099-R box 1 = box 2a 20,000, code 7; QCD 20,000, `hasOneTimeQcdToSplitInterestEntity` Yes, SIE 20,000 ->
  line 4c box 2 and box 3 true, text "SIE", no `LINE4_EXCEPTION_BREAKOUT_STATEMENT_REQUIRED` (still `IRA_QCD_SIE_ATTACHMENT_REVIEW`).
- **Owner decision needed:** no.

## D26-4b-2 - IRA screens warn at the 2025 QCD limits ($108,000 / $54,000)

- **Severity:** wrong form display (warnings and the "taxable part of a QCD as a charitable gift" question shown or not shown at the
  wrong amounts; compute uses the right limits).
- **IRS:** `books/2026/i1040gi.pdf p. 30`: "Generally, your total QCDs for the year can't be more than $111,000. This includes any amount
  (up to $55,000) of a one-time QCD to a split-interest entity (SIE)."
- **Code:** `us-tax-ui/src/app/forms/form-ira-income-taxpayer.component.ts:394`, `:405` (`amountExceeds('totalQcdAmount', 108000)` with
  text "$111,000"), `:492`, `:506-511` (54000 / "$54,000"), `:2158-2163` (`qcdHasTaxablePart` 108000); spouse copy
  `form-ira-income-spouse.component.ts:357`, `:368`, `:456`, `:470-475`, `:1930-1935`; help `us-tax-ui/src/app/data/ira-income-help.ts:6`,
  `:152`, `:158` ("$54,000").
- **Fix:** 108000 -> 111000 and 54000 / "$54,000" -> 55000 / "$55,000" in both screens and the help (or read them from a reference-data
  value if one is added for the UI).
- **Test:** UI e2e (extend `ira-income-screen.spec.ts`): QCD 110,000 -> no over-limit banner; 112,000 -> banner; SIE 54,500 -> no banner.
- **Owner decision needed:** no (text / thresholds only).

## D26-4b-1 - spouse screen asks about a Roth contribution "for 2020 or an earlier year"

- **Severity:** wrong form display (question text); a spouse with a 2021 Roth contribution may answer No, which builds Form 8606 Part III
  for a code T distribution the IRS sets to -0-.
- **IRS:** `books/2026/i1040gi.pdf p. 30`, Exception 2 (2)(a): "Distribution code T is shown in box 7a of Form 1099-R and you made a
  contribution (including a conversion) to a Roth IRA for 2021 or an earlier year."
- **Code:** `us-tax-ui/src/app/forms/form-ira-income-spouse.component.ts:1035` hard-codes "2020"; the taxpayer copy uses
  `{{ currentTaxYear - 5 }}` (`form-ira-income-taxpayer.component.ts:1071`). Comments at `:1032`, `:1711`, taxpayer `:1068`, `:1820` and
  `us-tax-be/src/main/java/com/ustax/entity/PfIraIncome.java:285` also say 2020.
- **Fix:** spouse label -> `Did your spouse make a Roth IRA contribution (including a conversion) for {{ currentTaxYear - 5 }} or an
  earlier year?`; update the comments. Also "box 7" -> "box 7a" in the spouse help line `:1038`.
- **Test:** UI e2e: spouse tab with a code T Roth Form 1099-R shows "for 2021 or an earlier year".
- **Owner decision needed:** no.

## D26-4b-4 - mixed code J and code T year: code T amount stays on Form 8606 line 19

- **Severity:** wrong tax amount (rare: a person who turned 59 1/2 during the year with two Roth distributions).
- **IRS:** `books/2026/i8606.pdf p. 14`, Line 19 - don't include "4. Distributions made on or after age 59 1/2 if you made a contribution
  (including a conversion or a rollover from a qualified retirement plan) for any year from 1998 through 2021" and "7. Distributions made
  upon death or due to disability if a contribution was made ... for any year from 1998 through 2021" (code T = 59 1/2, death or
  disability, `i1099r.pdf p. 21`).
- **Code:** `MS/Wave2FieldsW1.java` `codeTTreatedAsQualified` requires `rothCodeJGross == null`; with a code J statement present the code T
  gross stays in the line 19 default (`TRCS:19966-19971`, `:20087-20090`).
- **Fix:** when `rothContributionFiveYearsEarlier` is Yes, always take the code T box 1 / box 2a out (line 19 default and `taxableBox2a`),
  and drop `rothCodeJOrTCount` only for the T entries; keep the J entries on Form 8606.
- **Test:** code J box 1 2,000 + code T box 1 3,000, answer Yes, line 19 blank, Roth basis 0 -> Form 8606 line 19 = 2,000; line 4b 2,000
  (currently 5,000).
- **Owner decision needed:** no.

## D26-8606-1 - a blank Form 8606 is produced for a recharacterization alone

- **Severity:** wrong form display (an empty Form 8606 in the return and preview).
- **IRS:** `books/2026/i8606.pdf p. 6-7`: whole contribution recharacterized - "don't report the contribution on Form 8606"; both examples
  "You don't file a 2026 Form 8606"; Form 8606 only for a nondeductible traditional part.
- **Code:** `Wave2FieldsW1.returnOrRecharacterizationNeeds8606` makes a recharacterization a trigger (`TRCS:19990`); `buildForm8606` +
  `Form8606Rules.apply` (`TRCS:20447`) blank lines 6-18; the object is still returned (`TRCS:20091`) and output (`TRCS:6411`).
- **Fix:** after building, drop the form (set `form8606 = null` when no override value and no line is filled - lines 1, 2, 14, 16, 19 all
  null / 0) - e.g. a `Form8606Rules.isEmpty(form)` helper used at `TRCS:20091-20104`.
- **Test:** Roth contribution 4,000 recharacterized to traditional in 2026 (Form 1099-R box 1 4,200, code N), deducted; answers
  `hadRecharacterization` Yes -> `form8606Taxpayer` null, line 4a 4,200, line 4b 0.
- **Owner decision needed:** no.

## D26-4c-2 - breakout statement shows the QCD without the $111,000 limit

- **Severity:** text only (attached statement).
- **IRS:** `books/2026/i1040gi.pdf p. 31`: "include a statement showing the amount of each exception".
- **Code:** `TRCS:19260-19271` - QCD amount = typed QCD less the post-70 1/2 offset; no `QCD_ANNUAL_CAP_PER_PERSON` limit (compute applies
  the limit first, `TRCS:20015-20025`).
- **Fix:** per person `min(QCD, ReferenceData.QCD_ANNUAL_CAP_PER_PERSON)` then less the offset (same as `computeIraForPerson`); better,
  carry the person's excludable QCD in `IraPersonComputation` and use it.
- **Test:** QCD 120,000, rollover 5,000, no offset -> statement "Rollover $5,000; QCD $111,000".
- **Owner decision needed:** no.

---

## Not settled from the IRS texts (no id)

- Employer contributions to a Roth SEP / Roth SIMPLE IRA reported on Form 1099-R (code 2 or 7, box 7b checked, `i1099r.pdf p. 17`): the
  2026 Form 1040 instructions do not say which line; the app treats them as a traditional IRA distribution (Form 8606 line 7 if basis).
- A post-growth-period Trump account Form 5498 has no box of its own; whether its box 5 belongs in the Form 8606 line 6 fill is not said.
- Pub. 590-A / 590-B have no 2026 edition; the QCD worksheet order and Roth ordering are taken from the 2025 editions.
- The i8606 draft p. 10 prints "January 1, 2027, through April 15, 2026" for line 4 (form face: April 15, 2027) - evident IRS typo.
