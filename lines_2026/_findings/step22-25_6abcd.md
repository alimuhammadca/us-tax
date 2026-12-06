# Findings - steps 22-25, Form 1040 lines 6a, 6b, 6c, 6d (tax year 2026)

Analysis only (parallel step): no code, test or shared file was changed. Documents written: `lines_2026/6a-6d.md`,
`knowledge_2026/6a-6d.md`, `flowcharts_2026/6a-6d.md` (+ `.drawio`), `mappings_2026/ssa-1099.md`, `mappings_2026/rrb-1099.md`.
`TRCS` = `us-tax-be/src/main/java/com/ustax/microservices/TaxReturnComputeService.java`; `MS` = `us-tax-be/src/main/java/com/ustax/microservices/`.
Line numbers as of 2026-12-06.

All 2025 deviations of these lines (D-6a-1 ... D-6a-6, D-6b-1 ... D-6b-4, D-6c-1 ... D-6c-3, D-6d-1, D-ssa-1099-1/-2, D-rrb-1099-1/-2)
were checked in the current code: all fixed and still holding.

## Points left by earlier steps - answered

1. **Form 8815 and the Social Security Benefits Worksheet.** The 2026 worksheet itself (`docs/books/2026/i1040gi.pdf` p. 35) has no
   Form 8815 instruction at all; the Exception on p. 34 says: "You file Form 2555, 4563, or 8815, or you exclude employer-provided adoption
   benefits or income from sources within Puerto Rico. Instead, use the worksheet in Pub. 915." Pub. 915 is not in the sources. Pub. 17
   (2025) p. 67 reproduces Pub. 915 Worksheet 1's "Before you begin": "If you are filing Form 8815 ... don't include the amount from line
   2b of Form 1040 or 1040-SR on line 3 of this worksheet. Instead, include the amount from Schedule B (Form 1040), line 2" (Example 3,
   p. 67-68, works it: $38,000 + $2,500 = $40,500). The app's add-back (`TRCS:31719-31728`, exclusion applied this pass added to line 2b
   = Schedule B line 2) matches that. **Keep it.** Re-check when a 2026 Pub. 915 / Pub. 17 is published.
2. **Worksheet line 3 / MAGI rebuild after step 1 (`Line1aW2s`).** Confirmed against the 2026 worksheet line 3 ("lines 1z, 2b, 3b, 4b, 5b,
   7a, and 8", `i1040gi.pdf` p. 35): the rebuilt line 1z (`TRCS:31689-31695`) uses the same W-2 list as line 1a
   (`Line1aW2s.ofThisReturn`, after the community-property split at `TRCS:3601`), the same carve-outs (statutory employee, box 11, Form
   4852, Form 2106 excess, inmate wages, chapter 11 estate wages - `TRCS:36678-36707` vs `buildIncome` `TRCS:17088-17143`) and the printed
   lines 1b-1h, each rounded then added (as `TRCS:17272-17273`); line 1i is correctly not in it. Line 8 already includes Form 8814 line 12
   (`TRCS:5512` before the worksheet call at `:5559`), and nothing changes lines 1z-8 after the worksheet runs. The no-benefits Pub. 590-A
   MAGI rebuild (`TRCS:5660-5664`) uses the same pieces. **No change needed.**

## D26-6a-1 - Excess repayment, method 2: the earlier year is refigured without its tax-exempt interest, and every earlier separate return gets the $0 base

- **Severity:** wrong tax amount (the method-2 credit and the method-1 "part included" deduction; rare - repayments over $3,000).
- **IRS source:** `docs/books/p17.pdf` (Pub. 17, 2025 - no 2026 edition) p. 68: "For each year after 1983 for which part of the negative
  figure represents a repayment of benefits, refigure your taxable benefits as if your total benefits for the year were reduced by that
  part of the negative figure. Then refigure the tax for that year." Refiguring the taxable benefits means that year's worksheet, whose
  line 4 is the tax-exempt interest ("4. Enter the amount, if any, from Form 1040 or 1040-SR, line 2a", `i1040gi.pdf` p. 35) and whose
  base amount is "$25,000 if you are married filing separately and lived apart from your spouse for all of [the year]" (`p17.pdf` p. 65).
  The 2026 instructions point to Pub. 915 for the remedy (`i1040gi.pdf` p. 34).
- **Code:** `refigurePriorYearSocialSecurity` `TRCS:15126-15144`: other income = 2025 AGI - 2025 taxable benefits; no tax-exempt
  interest. `taxableSocialSecurityPub915` `TRCS:15148-15166`: `separate` -> base1 = base2 = 0 for every "Married filing separately"
  status. The Social Security screen asks only 2025 benefits, taxable benefits, taxable income and filing status
  (`us-tax-ui/src/app/forms/form-social-security-benefits-taxpayer.component.ts:727-730`).
- **Example 1 (tax-exempt interest):** 2025 single, benefits $20,000, other income (AGI - taxable benefits) $30,000, tax-exempt interest
  $5,000 -> reported taxable benefits $13,850. 2026 excess repayment $4,000. Correct refigure with $16,000: provisional $8,000 + $30,000 +
  $5,000 = $43,000 -> $4,500 + 85% x $9,000 = $12,150; part included = $13,850 - $12,150 = **$1,700**. App (no $5,000): provisional
  $38,000 -> $7,900; part included = min($5,950, $4,000) = **$4,000** (deduction overstated; credit overstated).
- **Example 2 (MFS lived apart):** 2025 MFS lived apart all year, benefits $20,000, other income $30,000 -> reported $9,600. Repayment
  $4,000: correct refigure on $16,000 at the $25,000 base: $38,000 -> $7,900; part included **$1,700**. App: $0 base -> 85% path ->
  $13,600; part included = max(0, $9,600 - $13,600) = **$0** (deduction and credit lost).
- **Proposed fix:** (a) add the earlier year's tax-exempt interest to provisional income in `refigurePriorYearSocialSecurity`
  (`otherIncome = agi - taxableBenefits + priorYearTaxExemptInterest`); (b) give `taxableSocialSecurityPub915` a `boolean livedApart`
  parameter: separate and lived apart -> 25,000 / 34,000. The two figures need inputs: new fields `ssRepaidPriorYearTaxExemptInterest`
  (amount, 2025 Form 1040 line 2a) and `ssRepaidPriorYearMfsLivedApart` (Yes/No, shown only when the 2025 status is married filing
  separately) on the Social Security screen's "Benefits repaid for an earlier year" section (both copies), new columns on
  `pf_social_security_benefits` (Liquibase), mapper `MS/personal/SocialSecurityBenefitsMapper.java`, prefill of line 2a from
  `GET /api/social-security/prior-year` (`MS/prior1040/SocialSecurityPriorYearResource.java` already reads line 2a for the lump-sum rows).
  Keep the new logic outside TRCS (constant-pool limit) - e.g. a small `SocialSecurityRepaymentRefigure` helper taking over
  `taxableSocialSecurityPub915`.
- **Test that would pin it:** a unit test on the helper with Example 1 -> part included 1,700 (and the credit = tax(TI) - tax(TI - 1,700));
  Example 2 -> 1,700. Extend `ss-repayment-1341-refigure-ui.spec.ts` with the tax-exempt interest field.
- **Owner decision needed: yes** (two new fields on a personal form).
  **Question:** "Social Security benefits repaid for an earlier year (over $3,000): may we add two questions to 'Benefits repaid for an
  earlier year' - the 2025 tax-exempt interest (Form 1040 line 2a, prefilled from last year's return) and, when 2025 was filed
  separately, 'Did you live apart from your spouse all of 2025?' - so the refigured 2025 benefits follow the Pub. 915 worksheet (yes/no)?"

## D26-6a-2 - Excess-repayment messages say line 6a is $0 "per IRS reporting rules"

- **Severity:** text only.
- **IRS source:** no IRS text says what to print on line 6a when box 5 totals are negative: "none of your benefits will be taxable. Don't
  use a worksheet in this case" (`p17.pdf` p. 68); "None of your benefits are taxable for 2026" (`i1040gi.pdf` p. 34).
- **Code:** `TRCS:32230` (`SOCIAL_SECURITY_EXCESS_REPAYMENT_NO_IN_RETURN_REMEDY`) and `TRCS:32244`
  (`SOCIAL_SECURITY_EXCESS_REPAYMENT_REQUIRES_MANUAL_HANDLING`): "Line 6a has been set to $0 (per IRS reporting rules)." The blocking
  message also says the credit is "typically a substantial federal tax credit equal to the prior-year tax paid" and refers to the "Pub.
  525 §1341 worksheet" and "Schedule A line 17 'Other Itemized Deductions'"; the 2026 line is 17h and the app itself figures the method-2
  credit when the 2025 figures are typed (`TRCS:6011-6024`).
- **Proposed fix:** reword both: "Line 6a shows $0: the repayments are more than the benefits, so none of them are taxable (Form 1040
  instructions, lines 6a and 6b)." In the blocking message, replace the external-worksheet advice with "enter the 2025 figures under
  'Benefits repaid for an earlier year' on the Social Security benefits screen so the credit is figured, or itemize (Schedule A line
  17h)", and drop "typically a substantial ...". TRCS is near the constant-pool limit - shorten, or move the two messages into
  `MS/SocialSecurityAdvisories.java`.
- **Test:** assert the new message text in the existing excess-repayment tests of `line6abcd-social-security-benefits.spec.ts` (search
  the two codes).
- **Owner decision needed: no.**

## D26-6b-1 - Backend-only "imported return" fields still replace Social Security worksheet lines 3, 4 and 7

- **Severity:** wrong tax amount when set (latent - no screen and no import writes them; only a direct API save).
- **IRS source:** `i1040gi.pdf` p. 35, worksheet line 3 "Combine the amounts from Form 1040 or 1040-SR, lines 1z, 2b, 3b, 4b, 5b, 7a, and
  8", line 4 "Enter the amount, if any, from Form 1040 or 1040-SR, line 2a", line 6 "Enter the total of the amounts from Schedule 1, lines
  11 through 20, and 23 and 25" - the return's own figures.
- **Code:** `TRCS:31730-31733` (`importedReturnWorksheetLine3IncomeTotal` replaces line 3), `:31734-31737`
  (`importedReturnWorksheetLine4TaxExemptInterest`), `:31786-31813` (`importedReturnWorksheetLine6AdjustmentsTotal` replaces line 7, with
  an advisory). Columns `imported_return_worksheet_line3_income_total`, `..._line4_tax_exempt_interest`, `..._line6_adjustments_total` on
  `pf_social_security_benefits`; mapper `MS/personal/SocialSecurityBenefitsMapper.java`. Nothing in us-tax-ui or the import code sets them.
  Same family as the retired manual line 7a / 8 overrides (D-6b-4, `MS/HeldTriage3Fixes.java`).
- **Proposed fix:** stop reading the three keys (use `worksheetLine3FromIncome`, rounded line 2a and `line10FromSchedule1Pub915Subset`
  only); if a saved value exists, add it to `HeldTriage3Fixes.flagRetiredSsWorksheetOverrides` as an advisory ("not used"); remove the
  `SOCIAL_SECURITY_WORKSHEET_LINE6_OVERRIDE_DISAGREES_WITH_AUTO_COMPUTED` block. Optionally drop the three columns (Liquibase; app not in
  production - no data copy).
- **Test:** unit test: single, benefits 12,000, a return whose real worksheet line 3 is 15,000 (provisional 21,000, under $25,000) and a
  saved `importedReturnWorksheetLine3IncomeTotal` = 100,000 -> line 6b 0 (today: provisional 106,000 -> 10,200, the 85% cap).
- **Owner decision needed: yes** (removes fields from a personal form, even though they have no screen).
  **Question:** "The Social Security benefits form still has three hidden 'imported return worksheet' fields (lines 3, 4 and 7) that no
  screen fills; when present they replace the worksheet's own figures. May we stop using them and drop them (yes/no)?"

## D26-6c-1 - "Election not beneficial" advisory misstates the rule

- **Severity:** text only.
- **IRS source:** `p17.pdf` (2025) p. 66: "You can elect this method if it lowers your taxable benefits." `i1040gi.pdf` p. 34: "you may be
  able to reduce the taxable amount with the lump-sum election."
- **Code:** `TRCS:31933-31946` (`SOCIAL_SECURITY_LUMP_SUM_ELECTION_NOT_BENEFICIAL`): "Following the convention used by major United States
  consumer tax-preparation software, the election was silently dropped ... Under a strict reading of Internal Revenue Code §86(e), the
  checkbox should reflect the taxpayer's election regardless of whether the election produces a lower amount." The behaviour (box blank,
  normal figure) matches the IRS text; the message says the IRS text would require the opposite.
- **Proposed fix:** "The lump-sum election would not lower your taxable benefits ($X with the election, $Y without), so line 6c is left
  unchecked and line 6b is $Y. The election is only made when it lowers the taxable benefits (Pub. 915)." Move the text to
  `MS/SocialSecurityAdvisories.java` (constant pool).
- **Test:** existing e2e / unit test that triggers the code (search `SOCIAL_SECURITY_LUMP_SUM_ELECTION_NOT_BENEFICIAL` in
  `line6abcd-social-security-benefits.spec.ts`) - assert the new wording.
- **Owner decision needed: no.**

## D26-rrb-1099-1 - Form RRB-1099 box 2 placeholder in EIN layout

- **Severity:** text only (UI).
- **IRS source:** the benefits belong to the recipient (`p17.pdf` p. 65); the recipient number is an SSN, a truncated SSN or an RRB claim
  number - never an EIN (owner rule: an SSN is shown ###-##-####, never ##-#######).
- **Code:** `us-tax-ui/src/app/forms/form-rrb-1099.component.ts:63` - `placeholder="e.g. 12-3456789"`.
- **Proposed fix:** `placeholder="e.g. 123-45-6789"` (or the claim-number form) - no field change.
- **Test:** none needed (cosmetic); a screen spec could check the placeholder.
- **Owner decision needed: no.**

## Could not be settled from the IRS texts

- **Pub. 915 is not in the sources.** The lump-sum election worksheets (2, 3, 4), the repayment methods' worksheet detail, the RRB-1099 box
  explanations and the treaty rules (`MS/SocialSecurityTreaty.java`, P16) were checked only against Pub. 17 (2025) or not at all
  (marked "unverified" in the documents).
- **SSDI for terrorist-attack / military-action injuries:** the 2026 rule sentence says "don't include them in the amount you enter on
  line 6b"; its example says "You must report the remaining $12,000 on line 6a" (`i1040gi.pdf` p. 34). The app leaves the amount out of line
  6a (and so the whole worksheet), as the example does; `MS/Wave2FieldsW1.java:288-292` carries a "RE-CHECK" note. No change proposed.
- **Line 6a when box 5 totals are negative:** no IRS text says 0 or blank; the app prints 0.
- **Forms SSA-1099 / RRB-1099 2026 copies:** not available (older copies kept by the owner); captions are from the 2019 SSA draft and the
  app's RRB replica.

## Notes for other steps

- 2026 Schedule 1 line 20 has a new "married filing separately and lived apart ... check here" box (`f1040s1.pdf` p. 2; `i1040gi.pdf`
  p. 100) - the app has it (`MS/LowIrsFixesChunk2.java:193`, `out_schedule_1.adj_line20_mfs_lived_apart_all_year`); check at line 10.
- The excess Social Security repayment over $3,000 is shown on the 2026 Schedule A line 17h (claim of right) via `MS/ScheduleALine17.java`;
  several code comments still say "Schedule A line 16" (comments only).
