# Self-employed health insurance and retirement plans (`se-deductions-taxpayer`) - read-only investigation (2026-12-19)

Sources: review page `taxpayer__se-deductions-taxpayer.md`; UI `forms/form-se-deductions.component.ts` (507 lines), `data/se-deductions-help.ts`,
`utils/screen-relevance.ts:110-120`; backend `TaxReturnComputeService.computeSeDeductions` 25283-25433, `withLtcCoveredPersonAges` 25228-25262,
call site 4919-4948, `SeHealthEmployerMonths.java`, `SCorpHealthInsurance.java`, `W2Picks.java` (sCorpWages = W-2 box 5, else box 1),
`MedicarePremiumsFromStatements.java`, `ReferenceData` 74/103-115/272; mapper `personal/SeDeductionsMapper.java`; yamls
`se-deductions-taxpayer.yaml` / `-spouse.yaml`. IRS: **2026 draft Instructions for Form 7206** (`docs/books/2026/i7206.pdf`, May 26 2026 draft,
general instructions only), **2026 Form 7206** (`docs/IRS-Forms/2026/f7206.pdf`), 2026 draft i1040gi (Schedule 1 lines 16-17, p. 98). Pub. 560
**not on file**. Competitors: TurboTax `ux-research/turbotax-2024/static/screens.jsonl` (fdi10103981, fdi4435, fdi5553, fdi3220); H&R Block
`SEHealth.cxml` (installed 2025 program), `H&RBlock2025.md` (SEHealth / KeoghSEP under Adjustments).

Spouse copy `se-deductions-spouse`: same component; "your spouse" wording; links to the spouse's Business income / Farm income; LTC "other person"
= the Family Head; on separate returns the spouse copy is not read (`isMfsReturn ? null`). No dependent copy - see D14.

## A. Possible defects

| # | Item | Verdict | Evidence / example |
|---|---|---|---|
| A1 | **S corporation "Yes" drops the person's Schedule C / K-1 retirement deduction (line 16) and Schedule C health path** | **REAL (figure)** | `computeSeDeductions` :25313-25321 - `if (SCorpHealthInsurance.applies(f)) {...; continue;}` skips the whole self-employed branch for that person, so `sepIraContribution` / `simpleIraContribution` / `qualifiedPlanContribution` are never read. i7206 "More than one health plan and business ... you must use a separate Form 7206" - the S corporation case limits only line 17. Example: Form W-2 from own S corporation (box 5 $60,000, premiums $8,000 in wages) plus a Schedule C side business net profit $40,000, SEP $7,000. Correct: line 17 $8,000; line 16 $7,000 (cap 20% x (40,000 - 2,826) = $7,435). App: line 17 $8,000, **line 16 $0**. Fix: run the retirement part for every person; only line 17's limit switches to the S corporation wages. |
| A2 | Help says the S corporation's **box 1** wages limit the deduction; the form and compute use **box 5 Medicare wages** | REAL (help) | help `sCorpMoreThan2PctShareholder` "limited to those wages (Form 7206 line 11)" and `sCorpW2EntryId` "Its box 1 wages ... limit the deduction (Form 7206 line 11)". 2026 Form 7206 line 11: "Enter your Medicare wages (box 5 of Form W-2) from an S corporation in which you are a more-than-2% shareholder". `W2Picks.apply` already uses box 5. |
| A3 | Solo 401(k) / other qualified plan capped only by $72,000 and earned income (no deferral + 20% employer split) | REAL (validation, low) | :25350 `qualified.min(SE_RETIREMENT_DOLLAR_CAP)` then `.min(ceiling)`. Example: net profit $100,000, 1/2 SE $7,065, ceiling $92,935; a typed $60,000 is deducted in full, legal maximum about $24,500 + 20% x 92,935 = $43,087 (deferral figure from general knowledge, not verified - Pub. 560 not on file). Help promises "limited to ... the annual additions limit" only, so it is consistent, but an excess contribution is deducted silently. Suggest a warning, not a silent cap (the app does not capture the deferral/employer split). |
| A4 | Age-50 catch-up not added on top of the $72,000 for a qualified plan | REAL (figure, rare; disclosed in help) | help `retirement`: "the return does not add a catch-up contribution for age 50 or older on top of it". Catch-up contributions are outside the section 415(c) limit (general knowledge, $8,000 for 2026 - Notice 2025-67 not on file). Only binds above $72,000. |
| A5 | Joint return: one person's long-term care age limit can be used twice | REAL (figure, low) | i7206: "the total of the amounts entered for each person on line 2 of all Form(s) 7206 can't be more than the appropriate limit shown on line 2 for that person". The spouse's own LTC on the spouse copy and the same spouse as a "covered person" row on the Family Head copy are each capped separately (`eligibleLtcPremiums`, `withLtcCoveredPersonAges`) - no cross-copy cap. Example: spouse age 55, limit $1,860; $1,860 on each copy -> $3,720 counted. |
| A6 | Marketplace "share for this business" box shown when there is no spouse or the spouse has no self-employment | REAL (UI, low) | template :152-160 shows it on `marketplacePlan === true`; label switches (`marketplaceShareLabel`) but the box stays; compute: "a null split defaults to 100% (single side)". |
| A7 | Not listed in production for a partner with K-1 box 14 code A or a more-than-2% S corporation shareholder (only `freelance-gig` / `farm` list it) | REAL (relevance) | `SITUATION_SCREENS['partnership-s-corp-k1']` = general business credit, form-8990 only; `STATEMENT_SCREENS['schedule-k1-1065']` lacks it. i7206 "Additional information" lists the partner and the S corporation shareholder as qualifying. |
| A8 | Spouse yaml lacks 8 fields the screen saves (PSO part, 3 month lists, same-each-month, allowed-months amount, ...); `seLtcOtherCoveredPersons` is in neither yaml's field list (header comment only) | REAL (docs drift) | diff of the two yamls (taxpayer lines 40-45, 72-113 have no spouse twin). Mapper and compute read all 19 keys. |
| A9 | "spouse" fallback in LTC label / spouse offered with no spouse | ALREADY FIXED | `noSpouse` :315-323, :379-382 (spec `form-se-deductions.no-spouse.spec.ts`). |
| A10 | Retirement help "$70,000 (2025 figure)" | ALREADY FIXED | help now "$72,000 for 2026, IRS Notice 2025-67"; `ReferenceData.SE_RETIREMENT_DOLLAR_CAP = 72000` (SeRetirementCap2026Test). |
| A11 | Return label "Self-employed deductions" on the W-2 link | ALREADY FIXED | all three `returnLabel` = full name (:99, :100, :121). First card title is still "Self-employed deductions" (consistency, D-list). |
| A12 | LTC heading `<label>` without target | ALREADY FIXED | now `<span class="group-label">` + `role=group aria-labelledby` :131-133. |
| A13 | Unused local CSS `.radio-group` / `.radio-option`, local `.section-remove` / `.toolbar-button` copies | REAL (consistency) | styles :246-256. |
| A14 | Title carries the person's name "(E2E)" | REAL (S1, owner rule: name on its own line) | :84. |

Tax wording to verify (page list):
- "Could have joined" = IRS "eligible to participate ... at any time during that month, even if you didn't actually participate" (i7206 Other
  coverage) - keep "could have joined", never "had".
- Contributions "for 2026" made up to the filing deadline - Pub. 560 not on file; i1040gi line 16 only says "See Pub. 560". Keep "for 2026" without
  "in 2026" (from general knowledge, not verified).
- SEP "about 18.6%" example - the app's own rate is 20% of (net profit - 1/2 SE tax) (`SEP_SELF_EMPLOYED_MAX_RATE`), i.e. 20% of $46,467 = $9,293 on
  $50,000 profit (SE tax $7,065). Use the app's figure if an example is shown.
- S corporation: premiums must be in the W-2 wages (i7206: "report the premium amounts in box 1 of Form W-2 as wages"), but the LIMIT is box 5
  (A2). Keep "added to your Form W-2 pay".

## B. Not checked on the page

States: gate blank / No -> only the gate (No clears all other keys on save, `normalizeForSave`). Yes -> Health (S corporation Yes/No; Yes adds the
W-2 picker, with "Enter the S corporation's Form W-2 under Tax Statements first" when the person has none), premiums, PSO box only with the pension
election (`psoElection`), LTC rows (spouse option only with a spouse), Marketplace Yes -> share box; Months (3 grids always); "Was the medical premium
the same every month?" only when 1-11 medical/dependent months are ticked, No -> "premiums for the months not ticked"; Retirement (3 boxes).
Compute: months -> medical and Medicare prorated by allowed months (or the typed allowed-month premium), LTC prorated by its own grid
(`SeHealthEmployerMonths`); all 12 ticked -> 0. The premiums line 17 did not take go to Schedule A medical automatically (B69, call site 4939-4947;
not when a Marketplace / PTC plan is involved - advisory instead), and SSA-1099 / RRB-1099 Medicare premiums go to Schedule A less those typed here
(`MedicarePremiumsFromStatements.apply`) - so the review page's "Not checked: medical expenses double count" is handled in compute; the screen
never says so (D9).

Yaml vs payload vs columns vs compute: 18 scalar keys + `seLtcOtherCoveredPersons[coveredPerson, premiumsPaid]` - payload = mapper (both
directions) = compute reads. Mismatch only in the yamls (A8). `sCorpWages` / `coveredPersonAge` are compute-time keys, not saved (correct).

Help vs IRS 2026: wrong sentences = A2 (box 1 vs box 5). Correct: LTC age limits $500 / $930 / $1,860 / $4,960 / $6,200 (match i7206 2026 draft);
child under 27; policy name rules per business type; PSO $3,000; Medicare "voluntarily pay to obtain insurance in your name"; employer-plan months
incl. dependent's / under-27 child's employer and the separate LTC test; Marketplace -> Pub. 974. Missing from help: the IRS sentence "any medical
insurance payments not deductible on Schedule 1, line 17, can be included as medical expenses on Schedule A" (the app does it - say so, D9).

## C. Owner questions

**Q1. Make this the last step of Business income / Farm income instead of a Deductions item?**
- IRS: silent on interview order. Form 7206 is per plan / per business ("separate Form 7206 to figure each plan's net earnings limit").
- TurboTax: inside each business - fdi5553 "Self-employed health insurance must be entered under each corresponding business, farm, partnership
  or S corporation K-1 topic"; Schedule C "Less Common Business Situations" lists "Self-employed Health Insurance" and "Self-employed Retirement Plan"
  (fdi10103981); fdi4435 "These deductions are figured as part of your Form 1040, not as part of Schedule C."
- H&R Block: separate items under Adjustments (`SEHealth`, `KeoghSEP` in `H&RBlock2025.md` line 154; summary "Self-employed health insurance ...
  Keogh, SEP, SIMPLE contributions" on the adjustments list).
- Verdict: **OPEN** (competitors differ). Recommendation: keep the one person-level screen in Deductions (it spans Schedule C, F, K-1 and S
  corporation sources; per-business entry would need new per-business fields) but list it whenever the person has any of those sources (fix A7) and
  link "Next: your health insurance and retirement plan" from Business income / Farm income. Sidebar move = owner.

**Q2. Reduce the three month grids to one by default?**
- IRS: three tests exist (own/spouse's employer; dependent's / under-27 child's employer; LTC plans "applied separately") - i7206 Other coverage.
  It does not prescribe a month grid; it says don't include those months' premiums.
- TurboTax: no month question found (fdi4435 asks only the premium total, allocated per business).
- H&R Block: no grid - `SEHealth.cxml`: "Don't include: If you were eligible for an employer health plan for all or part of any month in 2025,
  amounts paid for health insurance that month."
- Verdict: **IRS SILENT ON THE UI, BOTH COMPETITORS AGREE** (no grids: the user leaves those months out). Recommendation: keep the tested months
  (they work) but behind one Yes/No "In any month of 2026 could you (or your spouse) have joined a health plan paid partly by an employer -
  yours, your spouse's, or a dependent's / child under 27's?"; Yes opens the own/spouse grid with an "All year" tick; the dependent grid only when
  the return has a dependent (or the user ticks "a dependent's or child's employer"); the LTC grid only when an LTC premium is entered. No saved
  field changes. Example: a sole proprietor with no employer anywhere answers one No instead of reading 36 boxes.

## D. Build list

| # | Item | Call |
|---|---|---|
| D1 | Fix A1: retirement (and the self-employed health path for a second business) run even when the S corporation answer is Yes | DO (compute; unit test: S corp + Schedule C SEP) |
| D2 | Fix A2 help: "limited to the Medicare wages (box 5) on that Form W-2" | DO |
| D3 | List the screen for `partnership-s-corp-k1` and `schedule-k1-1065` / `-1120s` (A7) | DO (relevance rule; not a sidebar-name change) |
| D4 | Q2 pattern: "any month?" Yes/No (UI-only, derived from the month lists being non-empty - no new saved field), "All year" tick, dependent grid only with a dependent, LTC grid only with LTC premiums | DO (UI-only state) |
| D5 | Premium boxes first; S corporation question after them (only when the person has a Form W-2 - `ownW2s.length`), or under "Less common" | DO |
| D6 | Two ticks instead of the combined gate | ADAPT - needs one more Yes/No per topic = new saved fields -> NEEDS OWNER; interim: reword gate to "Did you pay for your own health insurance or put money into a self-employed retirement plan for 2026?" and order retirement section first when only retirement boxes hold values (no) - simplest: keep one gate, reword |
| D7 | Marketplace share box only when the spouse also has self-employment (A6) | DO |
| D8 | Months note moved next to the premium box, shortened ("Enter the full year. We leave out the months you could have joined an employer's plan.") | DO |
| D9 | Note under premiums: "Anything not deducted here is counted as a medical expense on Standard or itemized deductions - don't enter it there again." (B69 + i7206 sentence) | DO |
| D10 | Result line "Deduction so far: health insurance $..., retirement $..." from the computed return (Form 7206 line 14 / Schedule 1 lines 16-17 per person already in output) | DO (read-only) |
| D11 | Business profit context line ("Your business profit so far: $...") | DO when a computed return exists; else link only |
| D12 | Marketplace answered from a Form 1095-A on file; Medicare offered from SSA-1099 | ADAPT - compute already infers Marketplace from 1095-A (B54) and adds SSA-1099 Medicare to Schedule A; show "We see a Form 1095-A" note, no auto-fill of saved answers |
| D13 | Title name on its own line; card title = form name; plain label rewrites from the page (word rules: "you", "work out") | DO |
| D14 | Dependent copy: a dependent with Schedule C (business-income-dependent, se-tax-options-dependent exist) cannot claim lines 16-17 | NEEDS OWNER (new dependent screen + envelope, sidebar change) |
| D15 | A5 cross-copy LTC cap per person (MFJ) | DO (compute; cap per person across both copies) |
| D16 | A3 warning when a qualified-plan amount is above deferral + 20% (needs the split) | NEEDS OWNER (would need a split field); interim: help sentence |
| D17 | A4 catch-up on top of $72,000 | DO only with Pub. 560 / Notice 2025-67 on file (fetch); age already known |
| D18 | A8 yaml sync; drop unused CSS (A13); title (A14) | DO |
| D19 | Standard suggestions: month-picker rule; "limited by another form's amount - show it" rule; combined-gate rule | DO (standard) |

Competitors do better: TurboTax allocates the premium to the business it belongs to (supports A1-type mixes); H&R Block shows a worked
"Your Self-Employed Health Insurance Deduction" result page (lines 1-5 incl. PTC) - matches D10.

Pinned today: e2e `se-deductions-screen.spec.ts`, `se-deductions-save-load.spec.ts`, `se-retirement-deduction-limits.spec.ts`,
`se-simple-117-deferral-limit.spec.ts`, `open-questions-b69-se-premiums-schedule-a.spec.ts`, `pub974-*.spec.ts` (3), `batch-133-52-11-33`,
`batch-135-96-53-68-42`, `owner-approved-fields-w6`, `low-medium-g3`, `open-questions-batch47`, `open-questions-batch-1018-ui`,
`personal-forms-show-saved-data`, `schedule-c-qbi`; unit `SeDeductionsEarnedIncomeTest`, `SeRetirementCap2026Test`, `SeSimpleCatchupTest`,
`OwnerApprovedFieldsV388Test`, `Batch135_96_53_68_42Test`, `Deferred1FBatch10Test`, `LowMediumG3Test`, `Line8to11Rebuild2026Test`; Karma
`form-se-deductions.no-spouse.spec.ts`, `review26-help-texts.spec.ts`. A1 fix will need a new unit case; D4/D5 will move selectors in
`se-deductions-screen.spec.ts`.

## E. Not verified
Not run live (no screenshots opened for the spouse copy). Pub. 560 and Notice 2025-67 not on file (A3/A4 figures from general knowledge). The
2026 Form 7206 line-by-line instructions are not in the May 2026 draft. Pub. 974 coordination code not re-audited. Schedule A screen wording
about SE premiums not checked.
