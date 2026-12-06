# Findings - steps 19-21: Form 1040 lines 5a, 5b, 5c (+ Form 4972, Form RRB-1099-R)

Parallel analysis step, 2026-12-06. No code changed, no tests run. Paths relative to `C:/us-tax`. `TRCS` =
`us-tax-be/src/main/java/com/ustax/microservices/TaxReturnComputeService.java`; `MS` = `us-tax-be/src/main/java/com/ustax/microservices/`.
Line numbers as of 2026-12-06.

Files written: `lines_2026/5a.md`, `5b.md`, `5c.md`, `lines_2026/forms/4972.md`; `knowledge_2026/5a.md`, `5b.md`, `5c.md`,
`knowledge_2026/forms/4972.md`; `flowcharts_2026/5a.md`, `5b.md`, `5c.md`, `forms/4972.md` (+ `.drawio` each);
`mappings_2026/rrb-1099-r.md`.

All 2025 deviations for these lines (D-5a-1..5, D-5b-1..14, D-5c-1..2, D-4972-1..9, D-rrb-1099-r-1) are fixed in the code and still hold.
Line 5c: no new finding.

---

## D26-5a-1 - MFS: the other spouse's Form RRB-1099-R is counted on this filer's lines 5a / 5b

- Severity: **wrong tax amount**.
- IRS: `docs/books/p17.pdf` (2025) p. 25: "If you file a separate return, you generally report only your own income, credits, and
  deductions." `docs/books/p525.pdf` p. 35: railroad tier 2 / NSSEB / vested dual benefits are the recipient's pension income.
- Code now: `TRCS:3633` loads RRB-1099-Rs with `ownEntriesBeforeSplit` -> `ReturnStatementOwners.applyBeforeSplit`, which keeps the MFS
  other spouse's statements (`MS/ReturnStatementOwners.java:233-236`, `keepMfsSpouses`). `computePensionAnnuities` sets `spouseSsn = null`
  on MFS (`TRCS:20664`) and calls `belongsToPersonRrb1099R` -> `RrbRecipient.belongs` (`MS/RrbRecipient.java:18-40`): a 9-digit id that
  equals neither filer, and whose last four digits match no filer, falls through to the blank-number rule `!spouseHad || taxpayerHad` ->
  true for the taxpayer pass. So the other spouse's annuity is added to lines 5a / 5b. Its box 9 withholding is dropped
  (`filterWithholdingEntriesForScopedFiler`, `TRCS:46094`). With a community-property split, the other spouse's original statement is
  counted in full next to the share copy. The 1099-R test does not have this problem (`belongsToPersonByTinAndFallback`, `TRCS:33701-33707`,
  rejects a TIN that is not the filer's).
- Fix: give `RrbRecipient.belongs` the other spouse's SSN on MFS (the `spouse` map's `ssn` / `filingStatus.mfsOtherSpouseSsn`, the same
  value `ReturnStatementOwners.Scope.mfsSpouses` holds) and return false when the id equals it, or when its last four digits match only
  that SSN. Simplest: in `computePensionAnnuities` replace `rrbEntries` by `PensionSpouseUploadGate.ownOnMfs("rrb-1099-r", rrbEntries)`
  (it already does exactly this filter, `MS/PensionSpouseUploadGate.java:78-100`) for the per-person loop and for
  `withSimplifiedMethodRrbCostAndAge` / `emitRrbTaxFreePartNotFiguredFlag` - but keep the community-property share copies (their
  `recipientIdNumber` is rewritten to the filer, `CommunityProperty.java:738`, so they pass). Check that the MFS spouse leg (scoped filer =
  spouse) is symmetric. Note the same `RrbRecipient` is used for Form RRB-1099 (line 6a) - tell the line 6a step.
- Test: MFS, taxpayer 000-00-0001, spouse 000-00-0002 (no community property). RRB-1099-R box 2 "000000002", box 4 $12,000, box 7
  $12,000. Expected taxpayer return line 5a null, line 5b null (today $12,000). Variant: box 2 "XXX-XX-0002" -> same.
- Owner decision needed: no.

## D26-5b-1 - Simplified Method: a survivor's age is replaced by the survivor's own age

- Severity: **wrong tax amount**.
- IRS: `docs/books/2026/i1040gi.pdf` p. 32, Age (or Combined Ages) at Annuity Starting Date: "If you are the retiree, use your age on the
  annuity starting date. If you are the survivor of a retiree, use the retiree's age on their annuity starting date."
- Code now: `withSimplifiedMethodRrbCostAndAge` (`TRCS:22093-22106`) figures the age from **this person's** date of birth and the starting
  date and overwrites any different typed age (advisory `PENSION_SIMPLIFIED_METHOD_AGE_FROM_STARTING_DATE_*`). Per stream,
  `PensionSurvivorAge.apply` fills a blank stream age from the person's DOB too (`MS/PensionSurvivorAge.java:41-50`, only when blank).
  The help already says "a survivor uses the retiree's age" (`us-tax-ui/src/app/data/pension-income-help.ts:151`), so a survivor who
  follows the help is overruled.
- Fix (no field): in `withSimplifiedMethodRrbCostAndAge`, do not replace a typed age (> 0) that differs - keep it and emit an advisory
  ("the age you entered is used; it differs from your age on the starting date - correct when you are the retiree"); fill only a blank age.
  Alternatively keep the typed age only when one of the person's non-IRA Forms 1099-R carries code 4 (death). Better (owner): a question
  "Are you receiving this as the survivor of a retiree?" + the retiree's DOB.
- Test: single filer born 1960-06-01; pension form Simplified Method, starting date 2010-01-01, typed age 66, cost $21,000, 12 months, no
  prior recovery; Form 1099-R box 1 $18,000, box 2a blank, code 4. Expected line 5b $16,800 (21,000 / 210 x 12 = 1,200 tax free); today
  $17,300 (age 49 -> 360 -> 700).
- Owner decision needed: no for the "typed age wins" fix; yes only for the new-question variant (Q: "Add a question 'receiving as the
  survivor of a retiree' with the retiree's date of birth to the pension screen and each annuity stream?").

## D26-5b-2 - Form 1099-R box 9b used as the cost at the starting date

- Severity: **wrong tax amount**.
- IRS: `i1040gi.pdf` p. 33 worksheet line 2 "Enter your cost in the plan at the annuity starting date", line 6 "amount ... recovered tax
  free in years after 1986"; `docs/books/2026/i1099r.pdf` p. 17, Box 9b: "If you choose to report the total employee contributions ...
  do not include any amounts recovered tax free in prior years."
- Code now: a blank cost is filled from box 9b - person level `PensionCostFromStatements.withBox9bCost` (`MS/PensionCostFromStatements.java:19-48`),
  streams `PensionStreams.resolve` (`MS/PensionStreams.java:46-53`, Simplified and General Rule). The worksheet then divides that box 9b by
  the table number and also caps at box 9b - prior recovery (`TRCS:21538-21556`, `:21621-21640`; General Rule `capGeneralRuleExclusionAtUnrecoveredCost`).
  Prior recovery is taken off twice and line 4 is too small after the first year.
- Fix: when the cost comes from box 9b and a prior-year recovery is entered (or carried in by `PriorYearCarryC`), use box 9b + prior
  recovery as line 2 (and say so in the `PENSION_SIMPLIFIED_METHOD_COST_FROM_1099R_BOX9B_*` advisory); same in `PensionStreams.resolve`
  with `streamPriorYearTaxFreeRecovery`. A typed cost stays as typed. (RRB box 3 is total contributions - unchanged.)
- Test: single, age 62 on 2020-07-01, Simplified Method, cost blank, prior recovery $7,920, 12 months; Form 1099-R box 1 $24,000, box 2a
  blank, box 9b $23,280. Expected line 5b $22,560 (31,200 / 260 x 12 = 1,440); today $22,926.
- Owner decision needed: no.

## D26-5b-3 - an annuity stream with missing worksheet inputs is silently fully taxable

- Severity: **wrong tax amount** (overstatement).
- IRS: `i1040gi.pdf` p. 31-33 - a partially taxable pension's taxable part is figured with the worksheet; the person-level path already
  blocks on missing inputs.
- Code now: `computePerStreamSimplifiedTaxable` returns the stream gross when the cost or payment count is missing (`TRCS:21613-21620`),
  `computePerStreamGeneralRuleTaxable` likewise (`:21648-21650`); `emitSimplifiedMethodInputsMissingFlag` returns early for streams
  (`TRCS:22127-22129`); `PensionCostFromStatements.withPaymentCount` skips streams (`:57-60`).
- Fix: (a) fill a blank `streamPaymentsReceived` from the stream's `annuityStartingDate` like `withPaymentCount` (12, or 13 - start month
  in the start year) with the same notice; (b) emit `PENSION_SIMPLIFIED_METHOD_INPUTS_MISSING_*` (non-overridable, naming the stream
  label) when a stream with method simplified / general still lacks cost or count / expected return. New logic in a helper class.
- Test: stream method simplified, gross $12,000, cost blank, no box 9b, count blank -> expect the blocking flag. Stream with cost $26,000,
  start 2019-03-01, age 60, count blank -> expect count 12, tax free 26,000 / 310 x 12 = $1,006.45, line 5b $10,994 (today $12,000).
- Owner decision needed: no.

## D26-5b-4 - code D annuity with box 2a blank adds nothing to Form 8960 line 3

- Severity: wrong tax amount (NIIT, MAGI over the threshold only).
- IRS: `docs/books/2026/i8960.pdf` p. 8, Line 3: "If code D is shown in box 7a of Form 1099-R, enter the taxable amount reported in box 2a
  ... However, if the payor checks box 2b indicating the taxable amount can't be determined, you may need to figure the taxable portion".
- Code now: `MS/Form8960Defaults.java:33-37` adds only a positive box 2a of code D statements; a blank box 2a contributes 0 while line 5b
  taxes box 1 (or the worksheet result).
- Fix: for a code D statement with blank box 2a, use the taxable amount line 5b used for it: the per-stream taxable of the stream that
  picked it (`form1099RId`), else box 1 less box 5 when box 2b is checked (as `computePensionForPerson` does), with an advisory. A typed
  `form8960Line3AnnuitiesOverride` still wins. (May be left to the Form 8960 step.)
- Test: MFJ MAGI $400,000; Form 1099-R code D box 1 $30,000, box 2a blank, box 2b checked, box 5 $10,000. Expected Form 8960 line 3
  $20,000 (today 0).
- Owner decision needed: no.

## D26-5b-5 - the Simplified-Method-required test is not checked (Not supported)

- Severity: text only / user choice.
- IRS: `i1040gi.pdf` p. 32: must use the Simplified Method after November 18, 1996 for a qualified plan when under 75 or fewer than 5
  years guaranteed; else the General Rule.
- Code now: the user ticks either method; nothing checks plan type / age / guarantee (`TRCS:21218-21219`). Help states the rule
  (`pension-income-help.ts:136-142`).
- Fix (optional): advisory when the General Rule is chosen, the starting date is after 1996-11-18, the 1099-R code is not D and the age on
  the starting date is under 75. No field.
- Test: General Rule chosen, start 2015, age 65, code 7 -> advisory.
- Owner decision needed: no.

## D26-5b-6 - PSO exclusion taken off the person's whole taxable pension

- Severity: wrong tax amount (rare).
- IRS: `i1040gi.pdf` p. 31: "The distribution must be from the plan maintained by the employer from which you retired as a public safety
  officer ... You can make this election only for amounts that would otherwise be included in your income."
- Code now: `TRCS:21362-21366` subtracts min(premiums, $3,000) from the person's total taxable pension. The plan question
  (`psoFromRetiringEmployerGovPlan`) is yes/no for "this distribution" - there is no link to a Form 1099-R.
- Fix: cap the exclusion at the taxable amount of the eligible plan's distribution. Needs to know which Form 1099-R it is - e.g. a pick
  of the Form 1099-R (like the stream's `form1099RId`). Without a field: cap at the taxable amount of the person's non-IRA 1099-Rs that are
  not code D and not from a stream marked otherwise - still approximate.
- Test: PSO, premiums $3,000; 1099-R A (city plan) box 1 $12,000, Simplified Method leaves $1,000 taxable; 1099-R B (insurance annuity)
  $20,000 fully taxable. Expected line 5b $20,000 (today $18,000).
- Owner decision needed: **yes**. Q: "Add a pick 'which Form 1099-R is the PSO plan's distribution' to the PSO part of the pension
  screen, so the $3,000 exclusion is limited to that distribution's taxable amount?"

## D26-rrb-1099-r-2 - MFS: the other spouse's RRB-1099-R box 12 Medicare premiums join this filer's Schedule A

- Severity: wrong tax amount (MFS itemizers).
- IRS: `p17.pdf` (2025) p. 25: "If you file a separate return, you generally report only your own income, credits, and deductions."
- Code now: `TRCS:5378-5379` passes `rrb1099REntriesAsEntered` (MFS: other spouse's kept) to `MedicarePremiumsFromStatements.apply`, which
  adds every box 12 with no person test (`MS/MedicarePremiumsFromStatements.java:35-50, 63-76`). (Same check advised for the Form RRB-1099
  list `formRrb1099Entries` - line 6a step.)
- Fix: pass `PensionSpouseUploadGate.ownOnMfs("rrb-1099-r", rrb1099REntriesAsEntered)` (and the RRB-1099 equivalent).
- Test: MFS; other spouse's RRB-1099-R box 2 = spouse SSN, box 12 $2,000; filer itemizes. Expected Schedule A line 1 without the $2,000.
- Owner decision needed: no.

## D26-rrb-1099-r-3 - four RRB-1099-R inputs are not saved

- Severity: wrong form display / lost input (no tax effect except the name match).
- Source: the RRB sample `docs/IRS-Forms/1099rrb.pdf` (2016) prints the payer's identifying number, the recipient's name and address,
  box 10 rate of tax and box 11 country.
- Code now: the screen shows inputs `payer_id`, `recipient_address`, `box10_rate`, `box11_country` (`us-tax-ui/src/app/forms/form-rrb-1099-r.component.ts:38, 44, 111, 115`),
  synced to `payerFederalId`, `recipientNameAddress`, `rateOfTax`, `country` (`:594-628`); `se_rrb_1099_r` has no such columns and
  `FormRrb1099RMapper` drops them (`MS/statement/FormRrb1099RMapper.java:101-123`). `PersonNameMatch` reads `recipientNameAddress` for this
  form (`MS/PersonNameMatch.java:39`) and so never matches.
- Fix: either add the four columns (Liquibase V###, entity, mapper) or remove the inputs from the screen.
- Test: save an RRB-1099-R with name "Jane Example", reopen -> name still shown; a blank box 2 statement with the spouse's name goes to
  the spouse on a joint return.
- Owner decision needed: **yes**. Q: "Save the RRB-1099-R payer's identifying number, recipient name and address, box 10 rate of tax and
  box 11 country (four new columns), instead of dropping what is typed?"

---

## Form 4972 (written by a sub-agent of this step; details in `knowledge_2026/forms/4972.md`)

The constants match the 2026 form (Tax Rate Schedule, $10,000 / $20,000 / 20% minimum distribution allowance, $70,000, 20% capital gain,
$5,000 death benefit, January 2, 1936); the tax goes to Form 1040 line 16 box 2 and comes off Form 6251 line 10. Form 4972 is figured
before line 9 (`TRCS:4495-4522`, `MS/LowIrsFixesChunk1.java:363-398`, `TRCS:46138`), so AGI and every AGI-based figure exclude the lump
sum. Part II only leaves box 2a - box 3 on both lines 5a and 5b (matches `f4972.pdf p. 2`).

### D26-4972-1 - box 2a blank: line 5b keeps the cost and NUA that Form 4972 left out
- Severity: wrong tax amount. IRS `f4972.pdf` p. 2 ("If you use Part III ... don't include any part of the distribution on ... lines 5a and 5b").
- Code: line 5b takes box 1 (box 1 - box 5 with box 2b) (`TRCS:21064-21072, 21325-21327`); `Form4972Nua.figuredBox2a`
  (`MS/Form4972Nua.java:115-130`) figures box 1 - cost - box 6; `form4972Removed` (`MS/LowIrsFixesChunk1.java:372-378`) removes only that.
- Fix: carry on `Form4972` (transient) the amount line 5b took for its 1099-Rs (box 2a, else box 1 less box 5 if 2b, plus elected NUA);
  `form4972Removed` removes it (Part III all; Part II only: it - (box 2a - box 3)).
- Test: box 1 100,000, box 2a blank, box 5 10,000, box 6 20,000, 2b unchecked, Part III only -> line 8 70,000, line 5b 0 (today 30,000).
- Owner decision: no.

### D26-4972-2 - NUA election asked twice (pension screen and lump-sum screen); differing answers tax NUA nowhere
- Severity: wrong tax amount. IRS `f4972.pdf` p. 3-4 (NUA election; line 8 instructions).
- Code: lines 6 / 8 follow `electToIncludeNuaInTaxableAmount` (`TRCS:13131-13133, 13156-13158`); line 5b follows `electToIncludeNuaInIncome`
  (`TRCS:21077-21082, 4518-4521`; `LowIrsFixesChunk1.java:373, 379-381`).
- Fix: for a 1099-R on a Form 4972 use the lump-sum screen's election only; `form4972Removed` removes box 6 under Part III only if line
  5b holds it; Part II only with NUA leaves (box 2a - box 3) + line F on line 5b; advisory when the answers differ. No field.
- Tests: box 1 150,000, 2a 100,000, box 6 50,000: Part III, pension Yes / lump-sum No -> line 8 150,000, 5b 0 (or a message); box 3 20,000,
  Part II only, lump-sum Yes / pension No -> line 6 30,000, line 5b 120,000 (today 80,000).
- Owner decision: no.

### D26-4972-3 - multiple recipients + death benefit: one typed exclusion used for worksheet line D and line 9
- Severity: wrong tax amount (rare). IRS `f4972.pdf` p. 3 footnote, p. 4 line 9.
- Code: `Wave2FieldsW5.deathBenefitWorksheet` (`MS/Wave2FieldsW5.java:243-274`); help `lump-sum-help.ts:151` says type the share.
- Fix: with a box 9a share, treat the typed amount as the full exclusion: D = full x share, line 6 = A - D x C, line 9 = full - full x C
  (no Part II: full); pass the share in; reword help.
- Test: full 5,000, share 50%, box 2a 40,000, box 3 10,000, Parts II + III -> line 6 9,375 (today 8,750), line 9 3,750.
- Owner decision: no.

### D26-4972-4 - Form 1116 lump-sum worksheet leaves out the other participants' Forms 4972
- Severity: wrong tax amount (rare). IRS `docs/books/2026/i1116.pdf` p. 8, Worksheet for Lump-Sum Distributions.
- Code: `TRCS:7829` `Form1116LumpSum.figures(form4972Taxpayer, form4972Spouse)` only.
- Fix: also pass `Form4972Participants.forms()`.
- Test: taxpayer copy line 30 1,000 / line 12 10,000; other copy 500 / 5,000 -> FORM_4972 = [15,000, 1,500] (today [10,000, 1,000]).
- Owner decision: no.

### D26-4972-5 - preview fills lines the form says to skip; line 11 blank instead of -0-
- Severity: wrong form display. IRS `f4972.pdf` p. 1 lines 11, 12, 25.
- Code: `TRCS:13166, 13172-13181, 13197, 13231, 13236-13237`.
- Fix: line 12 >= 70,000 -> lines 13-16 null (MDA 0 for the arithmetic); line 28 null when line 11 = 0; line 11 = 0 when blank.
- Test: box 2a 100,000, Part III only -> lines 13-16 null, line 17 100,000, line 11 0, line 28 null, line 29 unchanged.
- Owner decision: no.

### D26-4972-6 - joint return: the taxpayer's Form 4972 header shows both names
- Severity: wrong form display. IRS `f4972.pdf` p. 3 ("name and identifying number of the recipient").
- Code: `TRCS:7356, 7358` use `buildScheduleHeader` (`TRCS:46636-46656`).
- Fix: filer-only header for the taxpayer's copies (and `Form4972Participants.finish`).
- Test: MFJ, taxpayer elects -> `form4972Taxpayer.header.name` = filer only.
- Owner decision: no.

### D26-4972-7 - "NUA" (lines 6, 8) and "MRD" (line 29) write-ins not shown
- Severity: wrong form display. IRS `f4972.pdf` p. 3-4.
- Code: no field in `pdfs/2026/f4972_field_map_semantic.csv`; `form-tax-return-4972.component.ts:340-411` fills none.
- Fix: output fields (NUA line E / line F amounts, MRD flag) + text overlays.
- Test: Part II + III with NUA, box 9a 50% -> "NUA 10,000" by line 6, "NUA 40,000" by line 8, "MRD" by line 29.
- Owner decision: **yes**. Q: "Add 'NUA <amount>' and 'MRD' write-ins (new output fields and preview text overlays) to the Form 4972
  preview?"

### D26-4972-8 - stale 2025 / box texts
- Severity: text only. Form 4972 (2026) is final; `i1099r.pdf` p. 20 puts code A in box 7a.
- Code: `lump-sum-help.ts:48` cites "Instructions for Form 4972 (2025)"; `lump-sum-help.ts:1-6`, `ReferenceData.java:640` say 2025; MDA
  comments say "Line 14"; `FORM4972_BIRTH_CUTOFF_DATE` (`ReferenceData.java:642`) unused (`Form4972Eligibility.java:30` hard-codes it);
  `form-lump-sum-distribution.component.ts:141` says "box 7"; `form-tax-return-4972.component.ts:347-349` comment says question 6 not collected.
- Fix: `${TAX_YEAR}`, "box 7a", use the constant, fix comments. Test: help contains "Form 4972 (2026)" and "box 7a".
- Owner decision: no.

Form 4972 test gap (no deviation): no test pins multiple-recipient arithmetic - box 2a 50,000, box 9a 50%, Part III -> line 8 100,000,
line 24 1,447, line 25 14,470, line 29 7,235.

---

## Notes for other steps (not findings of this step)

- **Schedule 2 numbering (2026):** the early-distribution additional tax is **Schedule 2 line 5** in the 2026 instructions
  (`i1040gi.pdf p. 114`; 2025: line 8). Code comments still say "Schedule 2 line 8" (`TRCS:20841`, `:38341`, `:38496-38516`) - check the
  output line at the Schedule 2 step.
- **Line 6a step:** `RrbRecipient` is shared with Form RRB-1099 - the MFS leak of D26-5a-1 may apply to line 6a too; also the Form RRB-1099
  Medicare premiums list (`formRrb1099Entries`) in `MedicarePremiumsFromStatements`.
- **Form 1099-R mapping (line 4a step):** 2026 Form 1099-R layout is box 7a codes / 7b IRA-SEP-SIMPLE / 7c Trump account / 7d earnings on
  excess contributions / 8a other / 8b percentage (`f1099r.pdf p. 2`); the recipient instructions (`f1099r.pdf p. 5`) say a rollover to a
  designated Roth account or Roth IRA puts "the amount shown in this box plus the amount in box 6" on the taxable line - the app adds box 6
  only under the NUA election (edge case, not raised as a finding).

## Not settled from the IRS texts (Pub. 575 / 939 / 721 not in the sources)

RRB-1099-R box 6 (supplemental annuity) and box 8 (repayments) treatment; beneficiary-of-an-employee age rules; "guaranteed payments";
Civil Service alternative annuity; in-plan Roth rollover (IRR) on line 5c; Form 4972 with box 2a blank (box 1 - cost - box 6 formula),
Part II-only remaining death benefit / estate tax, community property on Form 4972; Form 4972 whole-dollar rounding of lines 23-24 (up to
$5).
