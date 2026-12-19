# Merge brief: screen-dd1 (Standard or itemized deductions + Schedule 1-A), 2026-12-19

Branch screen-dd1: backend C:/us-tax/us-tax-be-dd1 at 05f819f86, UI C:/us-tax/us-tax-ui-dd1 at 959a077e (one wip commit each on main db5a93308 / c5659b62).
Merge into main (both repos), push with "[skip ci]" in EVERY pushed commit message (deploy-on-push is ON). No deploy. Never touch prod Postgres.

## Must-knows from the builder
- Migration V800__schedule_a_line_8b_drop_section_250.sql (registered): 800.1 redefines fn_pf_standard_deductions_decompose()
  (last V527) to stop reading section_250_deduction_amount; 800.2 adds pf_standard_deductions.mortgage_interest_no_form_1098_paid,
  out_schedule_a.home_mortgage_interest_not_on_1098_8b, out_schedule_a.line8b_payee; drops section_250_deduction_amount.
  Check: Liquibase starts cleanly on a fresh Dev Services DB AND the decompose trigger works on a save (save the Standard or itemized
  deductions screen once in the e2e run).
- Files outside the worktrees ALREADY EDITED (uncommitted, docs repo C:/us-tax): ux-research/review-2026-12/names/names.json
  ("after_car_loan_only": "Car loan interest" on the Schedule 1-A row) and gen.py (NAMES_UI_ROOT / NAMES_BE_ROOT env overrides, new
  CAR_LOAN_ONLY_NAMES export). After merging, rerun gen.py against the MAIN trees and confirm the generated files equal the merged
  ones; commit names.json + gen.py in the docs repo (stage by name only).
- ScreenNamesDriftTest reads the main UI tree - must pass after the merge.
- IRS text overrode owner rule Q-D26-sch-1a-3: with a W-2 on file only code TT counts as overtime; 4 unit + 7 e2e specs re-pinned
  with code TT on their W-2s.
- New risk to check in e2e: tips pre-answer (W-2 code TP + listed box 14b occupation) now also runs on ordinary returns (blank answers only).

## e2e to run after the merge (one lane; your own ports: backend 8081, Dev Services DB 5433, UI 4300 - never touch the owner's 4200/8080/5432)
New: screen-dd1-deductions. Changed: line12e-standard-deductions, open-questions-b16-b18, additional-deductions-screen,
figure-fixes-n32-b, schedule-a-disaster-theft-short-held-ui, line13b-additional-deductions, line14-total-deductions,
line15-taxable-income, qbi-8995a-carryforward-and-integrity, schedule1a-territory-excluded-tips-overtime (helpers/api-flow.ts
seedW2StatementApi gains overtimeTt).
Related: standard-deductions-screen, charitable-carryover-bridge, charitable-private-foundation, ltc-premiums-schedule-a,
medical-excess-reimbursement-employer-share, medical-mileage-ui, mfs-schedule-a-allocator, mfs-schedule-a-line16-paid-by,
mfs-standard-deduction-coordination, line8396-mortgage-interest-credit, mortgage-interest-credit-screen, noncash-charity-screen,
sidebar-relevant-screens, additional-deductions-1099-tips-part, additional-deductions-w2-tips-part, additional-deductions-tips-per-business,
mfs-spouse-additional-deductions, open-questions-b68-car-loan-business-share, open-questions-b86-schedule1a-tips-lines,
open-questions-batch47, owner-answers-batch1207, owner-answers-d26-batch5, statement-1098-vli, dependent-own-inputs,
ty2026-ui-dependent-tab, and the About you / identification specs (grep e2e/tests for about-you / identification).
Also check in the browser (screenshots): About you shows blind / can be claimed; Standard deductions shows #aboutAnswers link;
a spouse on MFS sees "Car loan interest" in the sidebar.

## Suites: full backend once (alphabetical chunks < 170 s, surefire reports cleared first), Karma full once, ngc.

## Notes to write (docs repo C:/us-tax; stage only your files, by name; the repo has ~500 uncommitted owner changes)
history.md top entry:
"2026-12-19 - Screen build dd1 merged (V800). Standard or itemized deductions: result line from the last worked-out return; blind /
can be claimed / is claimed asked on About you and About your spouse (same saved keys, merged onto a fresh read); parts follow the
What happened ticks with 'Add another kind of deduction'; medical 7.5% floor in dollars; Form 1098s listed read-only, typed interest
box only without a Form 1098; 'Anything unusual about this loan?' (reverse mortgage Yes/No, no age gate); NEW Schedule A line 8b box
(mortgageInterestNoForm1098Paid; line 8b = seller + no-1098 interest at its share of the debt limit; preview fills 8b and the payee
text; owner N-85 1); investment fraud behind its own Yes/No; MFS 'spouse itemizes' answer now forces itemizing on the leg (i1040gi
line 12b); section250DeductionAmount dropped (N-85 2). Tips, overtime, car loan interest and senior deduction: with a Form W-2 on file
only box 12 code TT counts as overtime (2026 i1040gi Schedule 1-A line 16; supersedes Q-D26-sch-1a-3); W-2 code TP + listed occupation
pre-answers tips (Family Head and spouse); Form 1098-VLI vehicles as cards; conditions before amounts; VIN hint only; 'you' wording;
senior part silent under 65; foreign-income note and Sch C/E/F boxes only when relevant; result lines; sidebar name 'Car loan
interest' when only that part applies (N-85 3). The 'I gave money to charity' tick mentions line 12f." + commits, test counts, e2e.
rules.md:
"- Overtime (Schedule 1-A line 16): when the person has a Form W-2 on file, only box 12 code TT counts; a typed W-2 overtime amount is
  dropped with an advisory. With no W-2, the typed amount counts (advisory). (2026 i1040gi; dd1.)
- Blind / can be claimed / is claimed are asked on About you / About your spouse and saved on standard-deductions-taxpayer / -spouse;
  both screens merge their own keys onto a fresh read.
- Schedule A line 8b = seller-financed interest + interest paid to a lender that sent no Form 1098, at their share of the limited
  interest; line 8a keeps the Form 1098 interest; the Form 8396 reduction comes off line 8a (i1040sca) (ScheduleALine8b, V800)."
outstanding.md: mark N-85 items 1-3 "DONE 2026-12-19 in screen-dd1 (V800)". New entry N-87 (index line too):
"N-87 dd1 leftovers (2026-12-19): (1) 'paid by' under each Schedule A amount not built - the one paid-by block stays (recommended:
keep; 12 amounts would add 12 choices on an MFS screen); (2) Schedule 1-A: SSTB tick list, pre-open parts from the What happened
ticks, one shared VIN control (not built); (3) not verified by e2e if any listed spec could not run."
Also update N-84 item 5: the conditions-before-amounts order and the Form 1098-VLI cards are DONE (dd1).
screen-review-checklist.md items: "Two screens saving one form: each merges only its own keys onto a fresh read; the other screen's
Clear all leaves them (dd1)." / "A typed box that replaces statement amounts shows only without a statement, or while it holds an
amount saved earlier, with a note (dd1, Form 1098)." / "Enter in a text box never submits the screen (dd1)." and rows for
standard-deductions-taxpayer / additional-deductions-taxpayer reviewed and built 2026-12-19.
yamls: 12abcde-standard-deductions-taxpayer.yaml - remove section250DeductionAmount, allocateEachScheduleAItemBetweenSpousesMFS and the
19 casualty* / casualtyEvent* fields (moved to business-casualties V761); add numbers medicalPremiumsEmployerPaid,
medicalPremiumsYouPaidAfterTax, mortgageProceedsNotForHomePercent, mortgageInsurancePremiumsNotOn1098, mortgageInsurancePrepaidForLaterYears,
mortgageInterestNoForm1098Paid ("Interest paid to a lender that sent no Form 1098 (not the seller)", Schedule A line 8b, V800);
booleans mortgageProceedsAllForHome, isReverseMortgage, ponziPriorReturnsFiled; strings investmentTheftOperatorName / Tin / Address,
claimOfRightWhoseIncome; paid-by enums impairmentRelatedWorkExpensesPaidBy, estateTaxOnIrdDeductionPaidBy,
claimOfRightRepaymentDeductionPaidBy, gamblingLossesDeductionPaidBy, otherAllowedItemizedDeductionsPaidBy, investmentTheftLossAmountPaidBy;
the 17 *HeadShare numbers (medicalDentalExpenses, stateLocalIncomeTaxes, stateLocalSalesTaxes, realEstateTaxes, personalPropertyTaxes,
foreignTaxes, homeMortgageInterest, homeMortgagePoints, charitableCashContributions, charitableNonCashContributions,
personalCasualtyAndTheftLoss, impairmentRelatedWorkExpenses, estateTaxOnIrdDeduction, claimOfRightRepaymentDeduction,
gamblingLossesDeduction, otherAllowedItemizedDeductions, investmentTheftLossAmount); a note that youAreBlind / someoneCanClaimYou /
someoneIsClaimingYou (and spouse keys) are asked on About you. 13b-additional-deductions-taxpayer.yaml importedStatementFields
(readOnly): w2TipAmounts, tip1099PartAmounts (V647).
resume/deductions_plan.md: D1 row Merged = date + commits.

## Cleanup: stop your servers / Dev Services container, remove both dd1 worktrees (UI node_modules is a JUNCTION: remove it with
PowerShell [System.IO.Directory]::Delete(path,$false) first, never recursively) and the local screen-dd1 branches.
Another build (screen-dd3) runs in its own worktrees - leave it alone. Do not run the full e2e regression.
Final report: commits, test counts, e2e results (fixes made), leftovers.
