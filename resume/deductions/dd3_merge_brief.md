# Merge brief: screen-dd3 (Earned income credit, Retirement savings credit, Schedule R, College tuition credits), 2026-12-19

Branch screen-dd3: backend C:/us-tax/us-tax-be-dd3 (bd7fc0a18, f675e839b, 867dbf334, 7da319694, 68a8ba216), UI C:/us-tax/us-tax-ui-dd3
(7a77a9d4, d74aac93, 1fca6854, 5c4a3ca2). Base: main db5a93308 / c5659b62. screen-dd1 (V800, Schedule A / About you / Schedule 1-A)
is merged into main BEFORE this - resolve conflicts keeping both.
Push with "[skip ci]" in every pushed commit message. No deploy. Never touch Azure / prod Postgres.

## Must-knows
- Migration V801__credit_screens_drop_claim_answers.sql (registered): drops pf_savings_credit.has_savings_credit,
  spouse_has_savings_credit; pf_elderly_disabled_credit.claims_elderly_disabled_credit, spouse_has_elderly_disabled_credit_inputs,
  confirm_qualification_support_ready; pf_education_credits.spouse_has_additional_students (owner N-85 4, 5, 6, 8). Order after V800.
  Full restart; stale entity .class files may need mvn clean.
- Schedule R decides from facts (ScheduleRByAge.applies: 65+ by birth date, or Yes to "retired on permanent and total disability";
  spouse's Yes only on a joint return). SCHEDULE_R_CLAIMED_FROM_SPOUSE_ANSWERS deleted (flag-form-links entry removed);
  SCHEDULE_R_CLAIMED_BY_AGE reworded (fires only when the Family Head's screen was never saved).
- One Form 8863 student list per joint return (taxpayerEducationCreditStudents); spouse copy = pointer, stays listed.
- Outside files: TaxReturnComputeService (one-line call sites), MfsFormScoper, Form5329MedicalEducation, Form8862Facts,
  EducationLegStudents, EducationCreditComputations, ReferenceData (EIC + SaversCreditLimits), entities/mappers; UI
  form-form8862.component.ts, data/flag-form-links.ts, utils/credit-result.ts (new), utils/eic-child.ts.
  dd1 also touched MfsFormScoper (MfsLine12b) and flag-form-links / reference data maybe - merge carefully.

## e2e after the merge (one lane; ports backend 8081, Dev Services DB 5433, UI 4300; never the owner's 4200/8080/5432)
Changed: earned-income-credit-screen, eic-married-child, savings-credit-screen, elderly-disabled-credit-screen,
line1040sr-elderly-disabled-credit, mfs-spouse-elderly-disabled-credit, review26j-reachability, schedule-r-box3-and-section1341,
schedule-r-part2-spouse-first-name, schedule-r-saved-copy-preview, education-credits-screen, line8863-education-credits.
Related: line27a-earned-income-credit, form8862-credits-after-disallowance, eic-investment-income-tiers, eic-line1h-disability-pension,
dependent-own-eic-ineligible, combat-pay-screen, filing-status-household-facts, dependents-list-links, line28-actc-schedule8812,
tax-return-schedule-eic-preview, open-questions-b106-eic-tiebreaker, form8880-savings-credit, mfs-spouse-savings-credit,
savings-credit-line4-answers, open-questions-b3-b33-b38, open-questions-b4-b17-b44, schedule3-credits-sum-line20,
stage2-prior-year-carries, mfs-education-credit-blocked, education-credit-recapture-screen, form4972-8863-preview-render,
form-checkbox-reload-persistence, batch-88-1-followups, line20-nonrefundable-credits, line21-total-credits,
line32-total-other-payments, form5329-exception-05-08-figured, form5329-parts-ii-vi-vii-ix-persistence,
open-questions-b105-ctc-aotc-disallowance. Not verified by the builder: Schedule R line20 = 637.5 pin (box 1, AGI $9,000).
Screenshots: the four screens (result lines), spouse College tuition credits pointer on a joint return.

## Suites: full backend once (chunks < 170 s, surefire reports cleared first), Karma full once, ngc.

## Notes (docs repo C:/us-tax; stage only your files by name)
history.md top entry: "2026-12-19 - Screen build dd3 merged (V801): Earned income credit, Retirement savings credit, Credit for the
elderly or disabled, College tuition credits. V801 drops has_savings_credit / spouse_has_savings_credit, the Schedule R claim answers
(claims_elderly_disabled_credit, spouse_has_elderly_disabled_credit_inputs), confirm_qualification_support_ready and
pf_education_credits.spouse_has_additional_students (owner N-85 4, 5, 6, 8). Schedule R is worked out from facts: 65 or older from the
date of birth, or a Yes to 'Did you retire because of a permanent and total disability?' (either spouse on a joint return); verdicts
for a separate return with the spouses living together and for an under-65 person ruled out by Figure A. One Form 8863 student list
per joint return on the Family Head's copy; the spouse copy points to it. 'Credit denied before' only with an American opportunity
credit student. EIC: denied-before under Less common (blank = No); typed child asked 'married' first; 'younger than you' by full
birth date (EicYoungerThan - the calculation had compared Dec 31 age with the child's Jan 1 age). EIC and Form 8880 limits in
reference data (SaversCreditLimits). Result lines on all four screens; statement amounts offered with a Use button.
SCHEDULE_R_CLAIMED_FROM_SPOUSE_ANSWERS deleted." + commits, counts, e2e.
rules.md: "Credit screens show the result of the last worked-out return (utils/credit-result.ts) and close inputs only on an IRS
verdict. Income limits shown on a screen come from /api/reference-data, never typed in the UI. Schedule R has no claim question:
ScheduleRByAge.applies (65+ or retired on disability) decides. A joint return has one Form 8863 student list
(taxpayerEducationCreditStudents); never read spouseEducationCreditStudents on a joint return."
outstanding.md: mark N-85 items 4, 5, 6, 8 "DONE 2026-12-19 in screen-dd3 (V801)". New entry N-90 + index line
"N-90 dd3 credit screens follow-ups (1098-T fill, 8863 auto-choice, EIC investment reason, Schedule R relevance)":
 (1) Education1098TFill still fills blank student expenses from Form 1098-T box 1 at work-out time (owner-approved 2026-11-30) while
 the screen now offers box 1 / 5 with a Use button. Recommend DROP the quiet fill so only confirmed amounts count (example: box 1
 $9,500 but $8,000 actually paid in 2026). OWNER APPROVED 2026-12-19: drop it - to be built with D2 (V803).
 (2) Form 8863: the app choosing American opportunity vs lifetime learning per student needs a saved "you chose" marker
 (creditTypeChosenByUser, new boolean per student). OWNER APPROVED 2026-12-19 - to be built with D2 (V803).
 (3) EIC: the investment-income reason is not in the calculation output (needs a migration) - build with the next EIC touch.
 (4) Schedule R production relevance for a 65+ filer (screen-relevance fact) - not built (shared file).
 (5) Not built from the investigation: Form 8863 school picker, result per student, one "Add school", fewer help icons, local CSS.
screen-review-checklist.md items: "A result line from the last worked-out return; 'Work out your return to see it' while stale." /
"An IRS verdict ends the questions below it and clears their saved answers." / "Statement amounts are offered with a Use button,
never copied." / "A Yes to 'entered every statement' with none on file says what to do." + rows for the four screens (2026-12-19).
Standard (_standard.md) new S rules: offer, don't copy (statement amounts); a verdict closes and clears the dependent questions;
no 'Do you want to claim' gate where IRS facts decide.
yamls: 1040sr-elderly-disabled-credit-taxpayer/-spouse - remove claimsElderlyDisabledCredit, spouseHasElderlyDisabledCreditInputs,
confirmQualificationSupportReady; first question taxpayerRetiredOnPermanentTotalDisability (spouse...) "Did you (your spouse) retire
because of a permanent and total disability?" showIf under 65. savings-credit-taxpayer/-spouse - remove hasSavingsCredit /
spouseHasSavingsCredit. 8863-education-credits-spouse - remove spouseHasAdditionalEducationCreditStudents; header "On a joint return
every student (you, your spouse or a dependent) is entered on the Family Head's form; this form is used only for the spouse's own
head of household return." resume/deductions_plan.md D3 row Merged.

## Cleanup: stop your servers/containers; remove both dd3 worktrees (UI node_modules JUNCTION first via
[System.IO.Directory]::Delete(path,$false), never recursively) and the local screen-dd3 branches. Other builds (screen-dd4 ...) run
in their own worktrees - leave them. Never the full e2e regression. Final report dense.
