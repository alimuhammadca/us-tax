# Retirement savings credit, Form 8880 (`savings-credit-taxpayer`) - read-only investigation (2026-12-19)

Sources: review page `taxpayer__savings-credit-taxpayer.md`; `us-tax-ui/src/app/forms/form-savings-credit.component.ts` (538 lines, last
substantive changes R10/R11/R34 on 2026-12-12), `data/savings-credit-help.ts`; backend `entity/PfSavingsCredit*.java`,
`personal/SavingsCreditMapper.java`, `TaxReturnComputeService` ~46486-46704; yaml `yamls/savings-credit-taxpayer.yaml`. IRS: **2026 Form 8880
with instructions** (`docs/IRS-Forms/2026/f8880.pdf`). Spouse copy `savings-credit-spouse`: same component, spouse-prefixed keys,
"your spouse" wording; the two "Did you and your spouse file a joint return for 2024 / 2025?" questions only on the Family Head's copy of a
joint return; each copy enters only its own distributions (the other spouse's are added in compute).

## A. Possible defects

| # | Item | Verdict | Evidence |
|---|---|---|---|
| A1 | Inputs stay open when `cantTake` (under age, dependent, student) | REAL | amber line :72, sections `#sec-contributions` / `#sec-distributions` have no `*ngIf`. |
| A2 | No income check on the page | ALREADY FIXED (partly) | R34: `agiLimitLine` (:75, always shown) and `agiOverLimit` warning from the last computed return (:76, `readAgiOverLimit`). Still: inputs stay open when over the limit (same as A1). |
| A3 | "In 2027, before the return is filed" | ALREADY FIXED | R11 `nextYearLabel` = "In 2027, up to the due date of the return (with extensions)" (:276-278) = Form 8880 line 4 "before the due date (including extensions)". |
| A4 | No route for a 2026 withdrawal without a statement | ALREADY FIXED | R10 `#noDistributionStatements` with "add the Form 1099-R" link (:135-139). Only shown when NO statement is on file - with one 1099-R on file there is no "missing another?" link (minor). |
| A5 | Field names a year behind (Distributions2023 = 2024 ...) | ALREADY FIXED | keys now `DistributionsTwoYearsPrior / PriorYear / NextYearThroughDueDate`, `filedJointlyTwoYearsPrior / PriorYear` (:321-322; entity columns match). |
| A6 | Spouse copy "Counted for you:" | ALREADY FIXED | `Counted for {{ who.obj }}` (:84) -> "Counted for your spouse". |
| A7 | Spouse copy "themselves" | REAL (wording) | `ableWarning` :483 "...your spouse contributed themselves". |
| A8 | Date of birth shown raw ISO "Born 1990-01-01" | REAL | `ageLine` :267-268; owner rule MM/DD/YYYY everywhere. |
| A9 | "Not claimed as a dependent" shown when the dependent answer is BLANK | REAL | `dependentLine` :271-272 has no null branch; `claimedAsDependent` null when `someoneCanClaimYou` unanswered (std-ded clears `someoneIsClaimingYou` unless can-claim = true, form-standard-deductions.component.ts:437). EIC screen has the "isn't answered yet" branch - inconsistent. |
| A10 | AGI line says "Form 1040 line 11a"; IRS requires refiguring 11a for foreign earned income / housing / Puerto Rico / American Samoa exclusions | NOTE (not verified in compute) | Form 8880 Caution: "You'll need to refigure the amount on Form 1040 ... line 11a, if you're claiming any exclusion or deduction for foreign earned income ...". Compute ~46486 compares `agi`; whether it adds back exclusions was not traced. |
| A11 | AGI limits hard-coded twice (UI `SAVINGS_CREDIT_AGI_LIMITS` help.ts:31; compute literals 40250/80500 at TaxReturnComputeService:46486-46704) | REAL (maintainability) | CLAUDE.md: ReferenceDataService "avoids hardcoding thresholds in UI". Values match 2026 Form 8880 ($40,250 / $60,375 / $80,500). |
| A12 | Dead saved field `hasSavingsCredit` (yaml + column `has_savings_credit` + mapper) - opening question removed | REAL (dead field) | mapper :68/:143 only; no compute reader; screen never sends it. Delete needs the owner. |
| A13 | Local CSS (unused `.radio-group`, `.radio-option`; `sc-row` 3 columns; `.field.stack 0.85rem` < S19 20-24 px) | REAL (consistency) | styles at end of template. |
| A14 | Yes/no `label for` + no `aria-labelledby` on this screen's yes/no (EIC / education pass it) | REAL (a11y, small) | `#yesno` / `#distYesno` templates pass no `aria-labelledby` to `<app-yes-no>`. |

Tax wording to verify:
- Student test: help says "during some part of each of 5 calendar months" = IRS "during any part of 5 calendar months of 2026". Label
  "during part of 5 or more months" - fine; page's rewrite OK.
- Age: IRS "born after January 1, 2009" -> `tooYoung = dob > '2009-01-01'` (:263) - exact.
- Distribution look-back and the exclusions list: help `distributions` matches the 2026 list (rollover/transfer, in-plan Roth rollover,
  Roth conversion, loans, excess deferrals, returned IRA contributions, 404(k) dividends, military retirement other than TSP, non-spousal
  inherited IRA).
- Joint-return exception: IRS "Don't include your spouse's distributions with yours ... if you and your spouse didn't file a joint return for
  the year the distribution was received" - the two joint-year questions are needed; keep.
- $2,000 cap per person (line 6) and ABLE contributions by the designated beneficiary: both on the 2026 form (P.L. 119-21 made the ABLE part
  permanent).
- 457(b): governmental only (IRS line 2) - help/label right; the employer-type rewrite keeps the split.
- New for planning (not 2026): 2026 instructions say the saver's credit becomes a "saver's match" from 2027 returns, Form 8880 then for ABLE only.

## B. Not-checked items (from code)
- W-2 box 12 rows: listed with link, amount, note; code G adds the 457(b) yes/no; a No appends "not a government plan, not counted".
- 1099-R rows: `d.ask` adds "Is this military retirement pay (not the Thrift Savings Plan)?" and, for an inherited IRA (code 4 + IRA box),
  "Did you inherit this IRA from your spouse?" (hidden when military = Yes).
- 5498-QA: listed with "contributed by everyone - enter only your own" and the amber `ableWarning` until an ABLE amount is typed.
- Joint return: two joint-year yes/no on the Family Head copy only.
- `missingAnswers`: only DOB and the student question - nothing about the joint-year answers (blank = treated how? compute not traced).

Field comparison:

| yaml | screen key | column | compute |
|---|---|---|---|
| hasSavingsCredit | not sent | has_savings_credit | none (dead) |
| isFullTimeStudent | yes | is_full_time_student | yes |
| ableContributions, employerPlanDeferrals | yes | yes | yes |
| distributionsTwoYearsPrior / PriorYear / NextYearThroughDueDate | yes | yes | yes |
| filedJointlyTwoYearsPrior / PriorYear | taxpayer copy only | yes (no spouse_ columns - correct) | yes |
| deferralAnswers[] (entryId, governmental457b) | yes | pf_savings_credit_deferral | yes |
| distributionAnswers[] (entryId, militaryRetirement, inheritedFromSpouse) | yes | pf_savings_credit_distribution | yes |
| w2ElectiveDeferrals, distributions1099R, form8880Line12 (imported/computed) | read-only, not saved | - | - |

Help vs IRS: no wrong sentence. One unclear phrase: `distributions` "distributions rolled over or converted to a Roth IRA (also counted
for you from the IRA and pension screens)" - reads as if they are counted; reword "(the IRA and pension screens already leave these out)".

## C. Owner questions

1. **Hide / one sentence when the computed income is over the limit; before the first compute show the form?** IRS: "you can't take the
   credit if ... line 11a is more than $40,250 ($60,375 HOH; $80,500 MFJ)". TurboTax: "You do not qualify for the Retirement Savings
   Contributions Credit because your income is too high." (static fdi1871) - the topic ends there. H&R Block: help "Why don't I qualify for
   the Saver's Credit?" (F8880KB.cxml). Verdict: **IRS SILENT on UI, BOTH COMPETITORS AGREE (state the verdict, ask nothing)**. Recommend:
   after a compute over the limit, one sentence + link to recompute; before any compute show the form (income unknown). Example: AGI
   $150,000 single -> "No retirement savings credit: your income ($150,000) is over $40,250."
2. **Limits in reference data.** IRS gives the numbers; where they live is a project rule (CLAUDE.md ReferenceDataService). Verdict:
   **SETTLED by project rule** - DO: add the three limits to `/api/reference-data` and read them in UI + compute.
3. **"In 2027, before the return is filed" intended?** ALREADY FIXED (A3) - SETTLED BY IRS TEXT (due date incl. extensions). Close.
4. **Estimated credit on the input screen or only after compute?** IRS silent. TurboTax "You qualify for a Retirement Savings Contributions
   Credit of {value}." (fdi1877); H&R explains the percentage ("As you approach the maximum eligible AGI, your credit percentage is only
   10%"). Verdict: **IRS SILENT, BOTH COMPETITORS AGREE (show it)**. Recommend: show line 12 from the last computed return, labelled "when
   the return was last worked out"; no live estimate (the EIC precedent removed an incomplete live estimate).

## D. Build list

| Item | Call |
|---|---|
| Knock-out (age, dependent, student, over limit) -> reason + change link, hide the rest | DO |
| Result line: counted contributions, rate, credit (from last compute) | DO (C4) |
| Eligibility facts as a checklist in body text; DOB as MM/DD/YYYY or "You are 18 or older" | DO (A8) |
| Dependent line: "not answered yet - answer it" when blank | DO (A9) |
| "themselves" -> "how much your spouse paid in" | DO (A7) |
| ABLE + other-plan boxes behind "Did you put money into any other retirement or ABLE account not listed above?" (auto-open when a 5498-QA is on file) | DO (no field change) |
| "Distributions" -> "Money you took out of retirement or ABLE accounts"; earlier-year boxes behind one yes/no; hide the section when nothing is counted | DO |
| "Missing a 2026 withdrawal? Add its Form 1099-R" also when statements exist | DO |
| Joint-year questions only when an earlier-year amount is entered (either spouse) | ADAPT - the spouse's amounts are on the spouse copy; the Family Head copy must read both copies before hiding |
| Prefill 2024/2025 from earlier returns done here / uploaded 2025 1040 | NEEDS OWNER (prior-year bridge; the uploaded 1040 does not show per-person distributions - would be a partial fill) |
| Limits to reference data (C2) | DO |
| Drop `hasSavingsCredit` column/mapper/yaml | NEEDS OWNER (field delete) |
| Shared CSS, S19 spacing, `aria-labelledby` on yes/no | DO |
| Student status asked once per adult in Personal | NEEDS OWNER (moves a saved field; tests differ: 8880 full-time 5 months vs AOTC half-time vs EIC child) |
| Sidebar: hide over-limit in production relevance | DO via screen-relevance fact (computed AGI) |
| Standard: "verdict from known facts" block; knock-out hides inputs; income-limited credits state the limit | DO (propose) |

Competitors better: TurboTax states "You qualify for ... of $X" or the one reason, and ends the topic.

Tests pinning today: UI `form-savings-credit.component.spec.ts`; e2e `savings-credit-screen.spec.ts`, `form8880-savings-credit.spec.ts`,
`mfs-spouse-savings-credit.spec.ts`, `savings-credit-line4-answers.spec.ts`, `open-questions-b3-b33-b38.spec.ts`,
`open-questions-b4-b17-b44.spec.ts`, `schedule3-credits-sum-line20.spec.ts`, `stage2-prior-year-carries.spec.ts`. Hiding sections on knock-out
breaks screen-spec pins that fill boxes after a Yes student answer (check).

## E. Not verified
Compute's AGI refigure for exclusions (A10); compute treatment of blank joint-year answers; live rendering; Pub 590-A (not on disk).
