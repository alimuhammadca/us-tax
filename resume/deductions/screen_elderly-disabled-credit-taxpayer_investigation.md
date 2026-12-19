# Credit for age 65 or older, or disabled - Schedule R (`elderly-disabled-credit-taxpayer`) - read-only investigation (2026-12-19)

Sources: review page `taxpayer__elderly-disabled-credit-taxpayer.md`; `us-tax-ui/src/app/forms/form-elderly-disabled-credit.component.ts`
(469 lines), `data/elderly-disabled-credit-help.ts`; backend `ScheduleRByAge.java`, `personal/ElderlyDisabledCreditMapper.java`,
`entity/PfElderlyDisabledCredit.java`, `multireturn/MfsFormScoper.java:1395`; yaml `yamls/1040sr-elderly-disabled-credit-taxpayer.yaml`. IRS:
**2026 Instructions for Schedule R** (`docs/books/2026/i1040sr.pdf`), 2026 Schedule R. Sidebar/heading today: "Credit for age 65 or older,
or disabled" / "Schedule R" (`screen-names.data.ts:150`) - the page's "Credit for the elderly or disabled (Schedule R)" is stale.
Spouse copy `elderly-disabled-credit-spouse`: card "Your spouse on the joint return" with a FACT gate ("Did your spouse retire on permanent and
total disability, or get a nontaxable pension, annuity or disability benefit in 2026?"); on a separate return "Your spouse's own return" with
"Does your spouse want to claim ... on their own return?" (MfsFormScoper maps it to the spouse leg's claim).

## A. Possible defects

| # | Item | Verdict | Evidence |
|---|---|---|---|
| A1 | Joint: spouse's answers ignored unless the Family Head's gate is Yes | ALREADY FIXED (blank) / BY DESIGN (No) | `ScheduleRByAge.claimForSpouse` (V8, 2026-12-12): a BLANK head answer + spouse Yes = claim, with advisory flag. An explicit head No still wins; UI note `#headAnsweredNo` says so. Which wins is owner question O3 (outstanding.md). |
| A2 | Age line / Social Security note low contrast | REAL | `.section-instructions` grey (review measured rgb 148,163,184 ~2.6:1); S22. |
| A3 | No guidance when the physician-statement answer is No | ALREADY FIXED | R41 `.physician-note` (:139-141): "Have a physician complete the Physician's Statement ... or use VA Form 21-0172, and keep it with your records. It isn't sent with the return." = i1040sr Part II "You don't have to file this statement ... you must keep it". |
| A4 | MFS and lived together: "can't be taken" but the disability + nontaxable sections stay open and are chased | REAL | sentence :93-95; `showDisability = gateYes && !senior` and `#sec-nontaxable *ngIf="gateYes"` ignore `livedWithSpouse`. IRS: "if you lived with your spouse at any time during 2026, you can't take the credit (unless you ... file jointly)". |
| A5 | DOB in ISO "Born 1990-01-01" | REAL | :60; owner rule MM/DD/YYYY. |
| A6 | "Offered to everyone" | ALREADY FIXED in production | production lists it only via the "elderly-disabled-credit" situation (less-common, `tax-scenarios.ts:314-317, :733`) or saved answers; compute claims by age anyway (`ScheduleRByAge.claim` + advisory `SCHEDULE_R_CLAIMED_BY_AGE`). Gap: a 65+ filer is not shown the screen unless ticked - only the advisory flag leads there (line 13b nontaxable pensions are asked only here). |
| A7 | "(signed on line B)" said to refer to paper Schedule R | NOT REAL as stated | Line B is on the PHYSICIAN'S STATEMENT (i1040sr Part II "your physician signed on line B of the statement"); H&R uses the same words. Still jargon -> reword. |
| A8 | Gate asks a preference ("Do you want to claim...") | REAL (UX) | `gateQuestion` :258-262; auto-Yes at 65+ with "Change it if you don't want the credit worked out." |
| A9 | Under 65, retired on disability, "taxable disability income" = No -> no credit, but no verdict | REAL (UX) | IRS: under-65 qualified individual needs taxable disability income; initial amount "can't be more than your taxable disability income". Screen goes on to the physician question. |
| A10 | No income verdict / result | REAL (UX) | 2026 Table 1 unchanged: AGI $17,500 (single/HOH/QSS), $20,000 (MFJ one qualifies), $25,000 (both), $12,500 (MFS apart); nontaxable $5,000 / $7,500 / $3,750. |
| A11 | Dead saved field `confirmQualificationSupportReady` (column `confirm_qualification_support_ready`, mapper :60/:96) - question removed 2026-11-09 | REAL (dead field) | no compute reader. Delete needs the owner. |
| A12 | Help/source cites "Instructions for Schedule R (2025)" | REAL (citation) | help header :3; 2026 edition now on disk; figures unchanged. |
| A13 | Local CSS (`.radio-group`, `.radio-option` unused; `.field.stack 0.85rem` < S19) | REAL (consistency) | styles. |

Tax wording to verify:
- P&T disability: help `retired` = IRS ("can't engage in any substantial gainful activity because of a physical or mental condition" AND
  "lasted or can be expected to last continuously for at least a year, or can lead to death"). Any plain rewrite must keep both parts.
- Income limits: verified above against 2026 Table 1 (page quoted them from memory - correct).
- Physician statement: IRS - no new statement if filed for 1983 or earlier, or got one for a later year signed on line B; else this year's
  statement on the date you retired; keep, don't file; VA Form 21-0172 alternative. Screen + note match.
- Died in 2026: "considered 65" rule - `isSeniorAt(dob, dod)` and the age line "at death (date)" (:60). Not re-derived against the IRS
  "age 65 at death" sentence (not grepped).
- Form 2555 filers / nonresident aliens can't take it (i1040sr TIP / Reminder) - not on the screen; compute not traced.

## B. Not-checked items (from code)
- 65+: gate auto-Yes (`autoAnswered`), disability section hidden, only nontaxable box.
- MFS: lived-apart answer from Filing status (owner 2026-11-03 "asked once"); asked here only when Filing status hasn't answered
  (`showLivedApart`). Lived together -> sentence only (but see A4).
- Joint spouse tab: notes `#headAnsweredNo` / `#headNotAnswered` point to the Family Head screen.
- `missingAnswers`: disability chain only when retired = Yes.

Field comparison:

| yaml | screen key | column | compute |
|---|---|---|---|
| claimsElderlyDisabledCredit | Family Head gate | claims_elderly_disabled_credit | ScheduleRByAge, Schedule R |
| (none) | spouseHasElderlyDisabledCreditInputs (spouse gate) | spouse_has_elderly_disabled_credit_inputs | claimForSpouse, MfsFormScoper |
| mfsLivedApartAllYear | yes | yes | yes |
| taxpayer* disability (5) + NontaxablePensionBenefits | taxpayer*/spouse* keys | unprefixed columns per owner_role row | yes |
| (none) | - | confirm_qualification_support_ready | dead |
| part2SpouseFirstNames (computed) | - | - | Schedule R output |
Mismatch: yaml lacks the spouse gate field; column for a removed question.

Help vs IRS: no wrong sentence. Line 61-64 (15% of $5,000 / $7,500 / $3,750, less nontaxable and half of AGI over $7,500 / $10,000 /
$5,000; limits) match the 2026 instructions.

## C. Owner questions

1. **Decide silently whether to claim (no "Do you want to claim" question).** IRS: "You may be able to take this credit" - no election,
   nonrefundable, no downside to figuring it; compute already claims by age when blank (`ScheduleRByAge.claim`). TurboTax still asks "Do
   you want to see if you qualify for the elderly or disabled credit?" (static fdi7164) but ends with "Your Elderly or Disabled Credit / $0"
   and the reason ("your income exceeds the maximum", fdi5058; "you did not live apart", fdi5056). H&R Block asks the fact: "Did YouOrSp
   turn 65 on or before January 1, 2026, or were YouOrSp under 65 and retired on permanent and total disability ...? If so, you may be
   eligible" (FElder.cxml). Verdict: **IRS SILENT, COMPETITORS DIFFER** -> OPEN FOR THE OWNER. Recommend: no preference question; 65+ ->
   "We check this credit for you"; under 65 -> the fact question "Did you retire because of a permanent and total disability?"; keep a
   small "Don't figure this credit" opt-out only if the owner wants one (the saved `claimsElderlyDisabledCredit` stays, set by the facts).
   Example: 70-year-old single, AGI $14,000 -> no question, result "Credit: $x".
2. **One household question "Is anyone permanently disabled?"** IRS: the same §22(e)(3) wording is used for Schedule R and for the EIC
   qualifying child "permanently and totally disabled", but Schedule R also needs "retired on" disability + taxable disability income; the
   standard deduction uses blindness, not disability. Competitors: not found in the studies. Verdict: **OPEN FOR THE OWNER** (new saved field).
   Recommend: not now - keep per-screen questions; at most read Dependents' existing disabled flag where a dependent is concerned.

## D. Build list

| Item | Call |
|---|---|
| Replace preference gate with facts (C1) | NEEDS OWNER (C1) - wording change alone ("Did you retire on permanent and total disability, or are you 65+") is DO |
| MFS + lived together: hide all sections, stop chasing (A4) | DO (IRS-settled) |
| Under 65 + no taxable disability income -> verdict "No credit: ..." and stop (A9) | DO |
| Result line from computed Schedule R (credit or reason: income / nontaxable over limit) | DO (TurboTax pattern) |
| Age line normal contrast, MM/DD/YYYY or "You were 65 or older at the end of 2026" + change link | DO |
| Physician question plain: "Has a doctor signed a statement that your disability won't improve (line B of the Physician's Statement)?" | DO |
| Taxable disability income: offer the amount from Forms 1099-R (code 3) / W-2 on file, editable | DO (suggestion, user confirms) |
| Fold the one-box nontaxable card and the one-question claim card into one flow (S10) | DO |
| One screen per joint return with a block per spouse | NEEDS OWNER (moves the spouse gate field; ties to O3) |
| Production relevance: list when someone on the return is 65+ (fact) | DO (screen-relevance fact; today only the advisory flag leads there) |
| Drop `confirmQualificationSupportReady` | NEEDS OWNER (field delete) |
| Help source to 2026 edition; yaml add spouse gate | DO (doc) |
| Local CSS -> shared; S19 spacing | DO |
| Standard: model "what we know, from where, change" age line; outcome line once computed; never "Do you want to claim" | DO (propose) |

Competitors better: TurboTax summary "Your Elderly or Disabled Credit $0" + reason; H&R fact-based screener.

Tests pinning today: UI `form-elderly-disabled-credit.component.spec.ts`; e2e `elderly-disabled-credit-screen.spec.ts`,
`line1040sr-elderly-disabled-credit.spec.ts`, `mfs-spouse-elderly-disabled-credit.spec.ts`, `review26j-reachability.spec.ts`,
`schedule-r-box3-and-section1341.spec.ts`, `schedule-r-part2-spouse-first-name.spec.ts`, `schedule-r-saved-copy-preview.spec.ts`. Gate
rewording breaks label pins in the screen spec; hiding on MFS-lived-together may break `mfs-spouse-elderly-disabled-credit.spec.ts`.

## E. Not verified
Compute of the 2555/nonresident bar; the died-in-year age rule against IRS text; where the spouse's line 13b nontaxable amount is read on a
joint return (advisory says "only asked there" = Family Head screen, but the spouse copy also shows the box); live rendering / contrast.
