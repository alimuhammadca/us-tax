# Findings - steps 14-15: Form 1040 lines 3b, 3c and Form 8814 (tax year 2026)

Parallel analysis step; no code changed. Paths relative to `C:/us-tax`. `TRCS` = `us-tax-be/src/main/java/com/ustax/microservices/TaxReturnComputeService.java`,
`MS` = `us-tax-be/src/main/java/com/ustax/microservices/`. Line numbers as of 2026-12-06. IRS texts: `docs/books/2026/` and
`docs/IRS-Forms/2026/` (page = PDF page). Docs written: `lines_2026/3b.md`, `3c.md`, `forms/8814.md`; `knowledge_2026/3b.md`, `3c.md`,
`forms/8814.md`; `flowcharts_2026/3b.md`, `3c.md`, `forms/8814.md` (+ `.drawio`).

Owner decisions needed: **D26-3b-3**, **D26-8814-5**, **D26-8814-8** (and an optional part of **D26-8814-1**).

---

## D26-3b-1 - A Form 1099-DIV with a last-four TIN is dropped when the person's Dividend income screen is not Yes

- **Severity:** wrong tax amount (line 3b / 3a understated); also a wrong advisory.
- **IRS:** `IRS-Forms/2026/f1099div.pdf p. 5`, Instructions for Recipient: "For your protection, this form may show only the last four
  digits of your TIN (SSN, ITIN, ATIN, or EIN)." `i1040gi.pdf p. 29`: "Enter your total ordinary dividends on line 3b."
- **Code now:** `TRCS:18797-18800` (`computeDividendForPerson`, D-3b-2 path) decides whether a person whose `hadDividendIncome` is not
  true still has statements with `own.equals(normalizeSsn(getString(e, "recipientTIN")))` - full-SSN equality. A TIN typed / extracted
  as `XXX-XX-1111` normalizes to `1111`, fails, and the method returns all-null: the statement is silently left off (even though
  `belongsToPerson`, `TRCS:33721`, would resolve the last four through `LowIrsFixesChunk1.resolveTruncatedTin`). The same exact compare
  counts statements for `MISSING_DIVIDEND_STATEMENTS_TAXPAYER/_SPOUSE` (`TRCS:18678-18683`), which then fires wrongly for a Yes person
  whose only statement shows the last four digits.
- **Fix:** in both places compare `LowIrsFixesChunk1.resolveTruncatedTin(normalizeSsn(tin), taxpayerSsn, spouseSsn)` with the person's
  SSN (as `belongsToPerson` does). Simplest: a small helper in `LowIrsFixesChunk1` (constant pool) `static boolean tinIs(String tin,
  String personSsn, String taxpayerSsn, String spouseSsn)` used by both.
- **Test:** joint return, taxpayer 000-00-1111, spouse 000-00-2222. Taxpayer screen saved with `hadDividendIncome=false`; spouse screen
  Yes. 1099-DIV A: recipientTIN `XXX-XX-1111`, box 1a 800, box 1b 500. 1099-DIV B: recipientTIN 000-00-2222, box 1a 300. Expected line 3b
  1,100, line 3a 500, advisory `DIVIDEND_STATEMENTS_WITHOUT_DIVIDEND_ANSWER_TAXPAYER` (now 300 / null / no advisory). Second test: taxpayer
  Yes with only statement A -> no `MISSING_DIVIDEND_STATEMENTS_TAXPAYER`.
- **Owner decision needed:** no.

## D26-3b-2 - PFIC excess distribution off line 3b: no Schedule B row, and always off the taxpayer's dividends

- **Severity:** wrong form display (Schedule B Part II line 5 does not foot to line 6); rare wrong amount (b).
- **IRS:** Instructions for Form 8621 (December 2025 edition, `docs/books/i8621.pdf p. 14` - no 2026 edition in the sources): only the
  nonexcess part goes "on Form 1040, line 3b (and, if applicable, on Schedule B (Form 1040), line 5)". `i1040sb.pdf p. 2`: line 5 lists
  the box 1a amounts, a subtotal, then the subtractions, "and enter the result on line 6".
- **Code now:** (a) `TRCS:18852-18853` subtracts `pficExcessDistributionIncluded` from `ordinary` with no `addScheduleBItem`, while the
  payer row shows the full box 1a; `LowIrsFixesChunk2.withSubtotal` (`MS/LowIrsFixesChunk2.java:368`) only moves negative rows below
  the subtotal. (b) `TRCS:3244-3245` puts the combined (both spouses, `Form8621Spouses.combined`) excess amount into the **taxpayer's**
  dividend screen only; when the excess is on the spouse's 1099-DIV and the taxpayer's own dividends are smaller, `subtractNonNegative`
  floors at 0 and line 3b keeps the rest.
- **Fix:** (a) after the subtraction add `addScheduleBItem(scheduleBDividendItems, personLabel + " PFIC excess distribution (Form
  8621)", negateIfPresent(min(pficExcessIncluded, ordinary before)))`; `irsReductionName` passes the label through. (b) put each
  spouse's own Part V line-[3] amount on that spouse's screen (`computeForm8621PartV` per spouse copy as `Form8621Spouses` already
  splits), or subtract the excess at the return level after adding both persons.
- **Test:** (a) taxpayer 1099-DIV box 1a 5,000; Form 8621 Part V excess distribution 1,200 included on the 1099-DIV -> line 3b 3,800;
  Schedule B dividend items: payer 5,000, Subtotal 5,000, PFIC row -1,200, line 6 3,800 (rows now sum to 5,000). (b) joint: taxpayer
  1099-DIV 500, spouse 1099-DIV 4,000 with the spouse's PFIC excess 1,200 -> line 3b 3,300 (now 4,000).
- **Owner decision needed:** no.
- **Side note for the line 8 step (text only):** `TRCS:5359` labels the Schedule 1 line 8z row "Form 8621 line 16b - PFIC excess
  distribution allocated to 2025" on a 2026 return - should name the return year.

## D26-3b-3 - ESOP (section 404(k)) dividends paid directly are counted as investment income

- **Severity:** wrong tax amount (Form 4952 deduction too high; NIIT too high) - only for filers with such dividends who file Form 4952
  or owe NIIT.
- **IRS:** `f1099div.pdf p. 5`: "The amount shown may be dividends a corporation paid directly to you as a participant ... in an
  employee stock ownership plan (ESOP). Report it as a dividend on your Form 1040 or 1040-SR but treat it as a plan distribution, not as
  investment income, for any other purpose." `i1099div.pdf p. 2`: 404(k) dividends go in box 1a. `i8960.pdf p. 8`: "If line 2 includes
  dividends from employer securities held in an employee stock ownership plan (ESOP) that are deductible under section 404(k) ...
  include those amounts as negative modifications on line 7."
- **Code now:** no field anywhere. Form 4952 blank line 4a = box 1a + screen amounts (`MS/Form4952StatementIncome.java:63-80`); Form 8960
  line 2 = line 3b (`TRCS:38839`) and line 7 has no ESOP modification (`MS/Form8960Defaults.java`).
- **Fix (needs a field):** add `esopSection404kDividends` (amount, "Of your Form 1099-DIV box 1a, dividends paid directly to you from an
  employee stock ownership plan (ESOP)") to the Dividend income screen (`pf_dividend_income`, new V### column, mapper
  `MS/personal/DividendIncomeMapper.java`, UI both copies). Then `Form4952StatementIncome.screenOrdinary` subtracts it, and
  `Form8960Defaults.withDefaults` adds it as a negative to line 7 (combined with the Form 8814 amount; typed override still wins).
- **Test:** box 1a 3,000 of which ESOP 1,000; Form 4952 needed, blank 4a -> 4a 2,000 (now 3,000); Form 8960 line 7 -1,000.
- **Owner decision needed: yes.** Question: "Add a Dividend income screen field for ESOP (section 404(k)) dividends paid directly to
  you, so they stay on line 3b but are left out of Form 4952 investment income and taken off Form 8960 on line 7?"

## D26-8814-1 - Form 8814 line 2b is the raw box 1b: not reduced for the nominee qualified part or the line 3a exceptions, not capped at line 2a

- **Severity:** wrong tax amount (Form 8814 line 9 -> parent's lines 3a / 3b too high; line 12 too low).
- **IRS:** `i8814.pdf p. 3`: "Line 2b. Enter all qualified dividends your child received in 2026. Qualified dividends are those dividends
  normally reported on Form 1040, 1040-SR, or 1040-NR, line 3a." Line 2a nominee: "Do not include amounts received as a nominee in the
  total for line 2a." `f8814.pdf p. 1`: "2b Enter your child's qualified dividends included on line 2a". The line 3a exceptions
  (nominee, 61-of-121 days, ...) are `i1040gi.pdf p. 29`.
- **Code now:** statement path `TRCS:22797-22801` sums box 1b (+ K-1 qualified `TRCS:22808`); `applyChildNomineeAdjustment` is applied to
  1a, 2a and 3 only (`TRCS:22860-22862`); `buildForm8814` (`TRCS:23089-23093`) uses 2b as given, so line 2b can exceed line 2a and line
  9 can exceed line 6 (line 12 is then floored to 0 at `TRCS:23113`). The screen has only a typed-2b override and a 2b > 2a warning
  (`form-child-interest-dividends.component.ts:259`). The help says "line 2b, the qualified part: box 1b"
  (`us-tax-ui/src/app/data/child-interest-dividends-help.ts:56`).
- **Fix (no field):** in `buildForm8814` (or before the call, both paths) cap line 2b at line 2a after the nominee subtraction:
  `line2b = min(line2b, line2a)` (null-safe), and keep line 2b + line 3 within line 4 by construction. UI help `statements` / `nominee`:
  say line 2b is box 1b less the qualified part of nominee dividends and of dividends that aren't qualified (stock held under 61 days,
  etc. - Form 1040 line 3a rules), and that the parent types line 2b when that applies.
- **Optional (field):** a `childNomineeAdjustmentLine2b` ("Of the nominee dividends, qualified") subtracted from 2b.
- **Test:** child 1099-DIV box 1a 4,000, box 1b 4,000; nominee ordinary 1,000 (`childNomineeAdjustmentLine2a`); no other income. IRS:
  2a 3,000, 2b 3,000, line 4 3,000, line 6 300, line 7 1.000, line 9 300, line 12 0. App now: 2b 4,000, line 9 400. Expected after fix:
  line 2b 3,000, line 9 300, parent's 3a / 3b + 300.
- **Owner decision needed:** no for the cap and help; **yes** for the optional field. Question: "Add a 'qualified part of the nominee
  dividends' field to the Child's int. & dividends screen (Form 8814 line 2b), instead of asking the parent to type line 2b?"

## D26-8814-2 - Form 8960 line 7 takes the whole Form 8814 line 12, Alaska Permanent Fund part included

- **Severity:** wrong tax amount (NIIT overstated when the child had Alaska PFD and the parents owe NIIT).
- **IRS:** `i8960.pdf p. 13`: "include on Form 8960, line 7, the amount from Form 8814, line 12, excluding Alaska Permanent Fund
  dividends." `i8814.pdf p. 2`: "All net investment income included on line 12 (except for Alaska Permanent Fund dividends)".
- **Code now:** `MS/Form8960Defaults.java:41-46` puts `FORM8814_LINE12_FOR_EIC` (sum of line 12, `TRCS:4358-4361`) on line 7 unchanged.
  The APF amount per child is known during the build (`childAlaskaPermanentFundDividendsPortion`, `ChildInterest8814.alaskaFromMisc`,
  `TRCS:22740`, `:22827-22828`, `:22905`) but not kept.
- **Fix:** keep each child's APF amount on the `Form8814` object (transient, not persisted/rendered - e.g. a `@JsonIgnore` field or a
  ThreadLocal in `ChildInterest8814`); APF part of line 12 = line 6 x APF / line 4 (the form spreads the $2,700 base pro rata, `i8814.pdf
  p. 3`); pass `sum(line 12 - APF part)` to `Form8960Defaults` (keep the full line 12 for the EIC and Schedule 1).
  **Not fully settled from the IRS text:** the instructions say "excluding Alaska Permanent Fund dividends" without a method; pro rata
  is the reading consistent with the form. Alternative reading: line 12 minus the full APF amount, floored at 0.
- **Test:** elected child: interest 3,000 (1a), APF 1,000 (2a), no 2b / 3. Line 4 4,000, line 6 1,300, line 12 1,300. Parents' Form
  8960 line 7 = 1,300 - 1,300 x 1,000 / 4,000 = 975 (now 1,300).
- **Owner decision needed:** no (no form field changes).

## D26-8814-3 - Form 4952 line 4a leaves out the child's Form 8814 income

- **Severity:** wrong tax amount (investment interest deduction too low / carried forward) for parents with Form 4952 and an elected
  child.
- **IRS:** `i8814.pdf p. 2`: "Your child's income (other than qualified dividends, Alaska Permanent Fund dividends, and capital gain
  distributions) that you report on your return is considered to be your investment income for purposes of figuring your investment
  interest expense deduction. If your child received qualified dividends, Alaska Permanent Fund dividends, or capital gain
  distributions, see Pub. 550". `f4952.pdf p. 3` (line 4a): "If you are filing Form 8814 ... part or all of your child's income may be
  included on line 4a."
- **Code now:** the blank-4a fill (`MS/Form4952StatementIncome.java:63-80`, called from TRCS for each screen and `afterK1`) reads only
  the filer's own statements / screens; nothing from `form8814List`.
- **Fix:** add to a blank line 4a (once per return - the taxpayer's copy on a joint return) the Form 8814 line 12 total less the APF part
  (same per-child figure as D26-8814-2). Mark `FILLED_4A`. Line 4b unchanged (line 9 qualified dividends stay out unless the 4g
  election). **Not fully settled:** Pub. 550 (not in the sources) governs the child-with-QD/APF/CGD case; the line-12-less-APF figure is
  exactly "the child's income other than QD, APF and CGD that you report".
- **Test:** parent with Form 4952 needed, investment interest 2,000, no own investment income, blank 4a; child: interest 5,000 only ->
  line 4 5,000, line 12 2,300 -> parent's 4a 2,300 (now 0; deduction 2,000 instead of 0).
- **Owner decision needed:** no.

## D26-8814-4 - Lines 9 / 10 figured from 10-decimal ratios; the preview prints lines 7 / 8 to 4 decimals

- **Severity:** wrong form display ($1 difference: printed line 9 is not line 6 x printed line 7).
- **IRS:** `f8814.pdf p. 1`: line 7 "Divide line 2b by line 4. Enter the result as a decimal (rounded to at least three places)"; line 9
  "Multiply line 6 by line 7". At least three places is a floor; the printed value must reproduce line 9.
- **Code now:** `TRCS:23089-23095` - `divide(line4, 10, HALF_UP)` then `roundMoney(line6 x ratio)`; preview
  `us-tax-ui/src/app/forms/form-tax-return-8814.component.ts:185-195` prints `toFixed(4)`.
- **Fix:** round the ratios to 4 places (`setScale(4, HALF_UP)`) before multiplying in `buildForm8814` (compliant, and matches what is
  printed). (Alternative: print all 10 decimals - not preferred.)
- **Test:** line 1a 11,100, line 2a = line 2b 1,000, line 3 0 -> line 4 12,100, line 6 9,400, line 7 0.0826, line 9 776 (now 777),
  line 12 8,624 (now 8,623).
- **Owner decision needed:** no.

## D26-8814-5 - A blind child's filing requirement is not checked ($3,400, not $1,350)

- **Severity:** wrong tax amount (election made for a child who is not required to file - up to $135 tax plus income added).
- **IRS:** `i8814.pdf p. 1`: "The child is required to file a 2026 return." `i1040gi.pdf p. 13`, Chart B, single dependents 65 or older
  or blind: "Your unearned income was over $3,400 ($5,450 if 65 or older and blind)"; married dependents blind: $3,000.
- **Code now:** `MS/Form8814Required.java` uses `FORM8814_UNTAXED_AMOUNT` ($1,350) for every child; `DependentRecord`
  (`MS/PersonalDataService.java:239-275`) has no blindness field.
- **Fix (needs a field):** add `isBlind` to the dependent (`dependents` table V###, Dependent screen), pass it to `Form8814Required`, use
  $3,400 for a blind child (constant in `ReferenceData`, 2026 Chart B). The same field could serve the dependent standard deduction.
- **Test:** blind child age 10, interest 2,500 only, elected -> no Form 8814, `FORM8814_CHILD_NOT_REQUIRED_TO_FILE` (now a form with
  line 15 = 115).
- **Owner decision needed: yes.** Question: "Add a 'blind' question to the Dependent screen, so Form 8814 is not used for a blind child
  with $3,400 or less of interest and dividends (who is not required to file)?"

## D26-8814-6 - A child's statement with a last-four TIN is not found for Form 8814

- **Severity:** wrong tax amount (the child's income reaches neither return; no advisory).
- **IRS:** `f1099div.pdf p. 5` (and the same note on Forms 1099-INT / 1099-OID): the form "may show only the last four digits of your
  TIN".
- **Code now:** `TRCS:22723-22733` filter the household 1099-INT / 1099-DIV by `depSsn.equals(normalizeSsn(recipientTIN))`;
  `ChildInterest8814.forChild` / `k1sForChild` (`MS/ChildInterest8814.java:43-74`) the same. `ReturnStatementOwners` (`:262-267`) treats a
  last-four match with a household member who is not an owner as that member's and drops it from the parent's lists, so it is on no
  return. With the child entry elected and no matched statement, `buildForm8814` gets nulls and builds nothing; no
  `FORM8814_CHILD_STATEMENTS_NOT_ELECTED` either.
- **Fix:** a helper `ChildInterest8814.isChilds(String tin, String childSsn, Set<String> householdSsns)` - exact match, or a 4-digit TIN
  that ends only the child's SSN among the household SSNs - used in the TRCS filters and in `forChild` / `k1sForChild`.
- **Test:** dependent 000-00-3333 (household also 000-00-1111, 000-00-2222), child entry elected; 1099-DIV recipientTIN `XXX-XX-3333`, box
  1a 5,000, box 1b 5,000 -> Form 8814 line 2a 5,000, line 9 2,300 (now no form).
- **Owner decision needed:** no.

## D26-8814-7 - Child's int. & dividends help text: 2024 overpayment and older lists

- **Severity:** text only.
- **IRS:** `i8814.pdf p. 1`: "(including any overpayment of tax from his or her 2025 return applied to 2026 estimated tax)"; `p. 2`:
  reduced deductions now include "qualified tips", "qualified overtime compensation", "Deduction for seniors", "qualified passenger
  vehicle loan interest"; blind child's lost additional standard deduction "$2,050".
- **Code now:** `us-tax-ui/src/app/data/child-interest-dividends-help.ts:43` "(no 2024 overpayment applied either)", `:73` "an
  overpayment from ${w.poss} 2024 return"; header comment `:2-5` says 2025 instructions; `elects` text lists the older deductions only.
- **Fix:** use the prior year from `tax-year.ts` (`TAX_YEAR - 1`) in both places; add the four 2026 deductions to the list and mention
  the blind child's additional standard deduction; update the header comment to the 2026 draft. Also D26-8814-1's help wording for line
  2b.
- **Test:** UI build; the help popup shows "2025 return" for tax year 2026.
- **Owner decision needed:** no.

## D26-8814-8 - PTEP part of a child's K-1 dividends not taken off line 2a / 2b

- **Severity:** wrong tax amount (rare).
- **IRS:** `i1065sk1.pdf p. 15` / `i1120ssk.pdf p. 7`: the PTEP part of box 6a / 5a (6b / 5b) is not dividend income; `i8814.pdf p. 3`
  line 2a includes K-1 ordinary dividends.
- **Code now:** `ChildInterest8814.k1Dividends` (`MS/ChildInterest8814.java:105-126`) adds the full boxes; the parent's own K-1s use
  `Wave2FieldsW1.lessPtep` with `k1PtepOrdinaryDividendsExcluded` / `k1PtepQualifiedDividendsExcluded` from the Dividend income screen.
- **Fix (needs a field):** `childK1PtepDividendsExcluded` (ordinary and qualified) on the child entry, subtracted in the statement path.
  Alternatively the parent types lines 2a / 2b (works today) - then only a help sentence.
- **Test:** child K-1 (1065) 6a 4,000 / 6b 4,000, PTEP 1,000 -> line 2a 3,000, 2b 3,000.
- **Owner decision needed: yes.** Question: "Add a PTEP question for a child's Schedule K-1 dividends on the Child's int. & dividends
  screen, or is the typed line 2a / 2b override enough (help text only)?"

---

## Step-13 points checked

- ESOP dividends: D26-3b-3 (owner decision).
- Child's line 2a / 2b raw box 1a / 1b: line 2a already takes the nominee amount off (`childNomineeAdjustmentLine2a`); line 2b does not,
  and the line 3a exceptions are not applied - D26-8814-1.
- Child's income as the parent's investment income: D26-8814-3 (Form 4952) and, related, D26-8814-2 (Form 8960 APF).

## 1099-DIV mapping (`mappings_2026/1099-div.md`, not edited)

- Box 1a row: line 3b rechecked - Match, except a last-four recipient TIN with the screen not Yes (D26-3b-1) and ESOP dividends
  (D26-3b-3, replaces the "Noted for the line 3b step" row).
- A child's 1099-DIV: boxes 1a / 1b / 2a / 12 / 13 / 4 read for Form 8814 (`TRCS:22797-22803`, `:22840-22843`); box 1b -> line 2b raw
  (D26-8814-1); last-four TIN missed (D26-8814-6).

## Could not settle from the IRS texts

- The method for "excluding Alaska Permanent Fund dividends" from Form 8814 line 12 (D26-8814-2 / -3): pro rata assumed; Pub. 550 is
  not in the sources.
- Form 4952 with a child's qualified dividends / APF / capital gain distributions: "see Pub. 550" (not in the sources).
- PFIC rules use the December 2025 Instructions for Form 8621 (no 2026 edition in the sources).
