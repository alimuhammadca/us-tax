# standard-deductions-taxpayer - investigation (read-only, 2026-12-19)

Code (UI = us-tax-ui/src/app): `forms/form-standard-deductions.component.ts` (SD), `forms/standard-deductions/sd-*.ts`, `data/standard-deductions-help.ts` (H),
`utils/screen-relevance.ts`, `shell/screen-names.data.ts:190`. Backend: `PfStandardDeductions`, `StandardDeductionsMapper`, `ScheduleAComputations`,
`Form1098RentalLink`, `MfsFormScoper`, `MfsLine12b`. IRS: 2026 i1040gi (IRS draft), **2026 Instructions for Schedule A (IRS draft, books/2026/i1040sca--dft.pdf)**
(`i1040sca.pdf` in the same folder is the 2025 edition). Since the review capture, V744 (miles), V761 (casualties moved to "Something was damaged or stolen"),
R2/R5/R200 and S-1/S-2 defect fixes landed - several page items are already fixed.

Spouse copy `standard-deductions-spouse` (same component, `isSpouse`): blind / can claim / is claiming the spouse; on MFS "Does your spouse itemize..." and
"Did your spouse have no gross income, not file a return...", plus the K-1 (Form 1041) code B box when the spouse owns it; no Schedule A parts; subtitle sends the user
to "the Family Head's screen" (word rule). No dependent copy (dependent's own return sets "can be claimed" itself - DependentOwnFormScoper:221).

## A. Possible defects
| # | Item | Verdict | Evidence / example |
|---|---|---|---|
| 1 | Home-loan follow-ups keyed on typed amounts only | ALREADY FIXED | sd-interest:163 `hasMortgageInterest` = typed OR Form 1098 box 1 (S-1); points from box 6 (R5, :172) |
| 2 | Typed "Mortgage interest (Form 1098 box 1)" replaces the interest of ALL Forms 1098 | REAL (figure risk, mitigated by a note) | SD:242, note sd-interest:181-186; Form1098RentalLink. Two loans, 1098 A $8,000 + B $4,000, user types $8,000 (A) -> line 8a $8,000 not $12,000. 2026 Sch A: line 8a = interest "reported to you on Form 1098" (larger amount allowed "if you paid more ... than is shown", with an explanation); line 8b = "a recipient who didn't provide you a Form 1098". The screen has no 8b box except seller-financed, so a bank with no Form 1098 is typed into the 8a box and silently replaces every statement |
| 3 | "Theft from an investment" money box open to every filer | REAL (relevance) | sd-casualty:39-42, outside any gate |
| 4 | Pre-ticked "federally declared" on Add casualty | ALREADY FIXED (moved) | V761: casualty lists left this screen (SD:34) |
| 5 | Private-foundation cost box above its question | ALREADY FIXED | R200, sd-charity:304-308 |
| 6 | Dual-status Yes vs "Auto" - two messages | ALREADY FIXED | R2 `dualStatusNote` words per choice (sd-standard:296-301); i1040gi line 12c ($0 standard) |
| 7 | "Deduction" dropdown text cut off | ALREADY FIXED (code; not seen live) | SD_STYLES `.p-select-label { white-space: normal }` sd-fields:42 |
| 8 | Help icons focusable, click only | REAL (a11y, app-wide pattern) | sd-fields:65,104,139,170 `<i role=button tabindex=0 (click)>` |
| 9 | Enter in any box saves | REAL (low, app-wide) | SD:85 `(ngSubmit)`, comment SD:575 |
| 10 | Casualty items numbered from 2 | ALREADY FIXED (moved) | V761 |
| 11 | Miles help "21 cents, the 2025 rate" | ALREADY FIXED | V744: two boxes, H:84 "20.5 / 23.5 cents" = 2026 Sch A draft "20.5 cents ... through June 30, 2026, and 23.5 cents ... from July 1" |
| 12 | **"Can someone else claim you" can go unanswered in production** | REAL (High, figure) | The answer lives only here; production lists this screen only for a tick, a 1098 / W-2G / 1098-C statement or separate returns (screen-relevance:165-239); no situation "someone can claim me" exists (tax-scenarios.ts). Blank = No in compute (no flag: EicInputs:101, Form1040OutputMapper:150). Example: student, $3,000 wages + $8,000 interest, parent can claim: dependent worksheet $3,450 (i1040gi: "$1,350, or earned income ... plus $450") -> taxable $7,550; app gives $16,100 -> $0. Also feeds Form 1040 checkbox, EIC, education credits, clean vehicle, HSA |
| 13 | Claim-of-right radio "Family Head / Spouse" | REAL (word rule) | sd-other:180,184 |
| 14 | "Family Head" in user text | REAL (word rule) | spouse subtitle H:34; help `paidBy` / `headShare` H:339-344 |
| 15 | Casualty pointer sends "investment property ... stolen" to the other screen while investment fraud is entered right below | REAL (low, wording conflict) | sd-casualty:31-35 vs :39; the other screen says fraud goes here (form-business-casualties:494). 2026 Sch A line 17d: "losses of income-producing property (including losses from financial scams) from Form 4684, lines 32 and 38b" |
| 16 | Gambling Schedule C / E question is 40 words with form titles | REAL (language) | sd-other:127-128 |
| 17 | Help cites "2025 Instructions for Schedule A" | REAL (low) | H:10 `ISA`; the 2026 draft is on file and agrees on the figures checked (SALT $40,400 / $505,000, 12f $1,000 / $2,000, gambling 90%, LTC $500 / $930, miles) |
| 18 | Spouse MFS "Does your spouse itemize ... on their separate return?" has no effect on the MFS legs | REAL (from code, not run) | MfsFormScoper:1334 "the single-return spouseItemizesSeparateReturn attestation is intentionally NOT carried"; MfsLine12b sets it from the coordinated election. The answer is asked and ignored |
| 19 | Orphan saved column `section250DeductionAmount` (pf_standard_deductions) | REAL (dead field) | StandardDeductionsMapper:189/402; no screen writes it, no compute reads it (Section962Tax reads `section962ClaimSection250Deduction`); yaml:601 still lists it |
| 20 | Intake yaml drift | REAL (docs) | see B |
| 21 | Side note (other screen): situation "I gave money to charity" says "deductible if you itemize" | NOTE | tax-scenarios.ts:389 ignores 2026 line 12f ($1,000 / $2,000 without itemizing) - fix with the What happened screen |

REAL: 13 (#2, 3, 8, 9, 12, 13, 14, 15, 16, 17, 18, 19, 20).

## B. Not checked -> checked
- **States.** Election AUTO default (SD:217). `showScheduleA` = not STANDARD, or dual-status and not joint (SD:167). STANDARD keeps only the line 12f cash boxes (SD:446, sd-charity:255).
  Gates are not saved; they come from saved amounts (SD:262). A Form 1098 opens the mortgage part (SD:237). The over-limit box stays after a No when box 2 is over
  $750,000 / $375,000 (SD:239). Points need "how were the points paid" (missing list SD:532). The qualified-disaster question shows only with a personal qualified-disaster
  item on the other screen (SD:226, sd-casualty:36). Claim of right is always shown (credit needs no itemizing). Territory part: bona fide AS / PR resident who itemizes.
  Paid-by: MFS or HOH-lived-apart, itemizing.
- **yaml vs payload** (`yamls/12abcde-standard-deductions-taxpayer.yaml`):
  | Direction | Keys |
  |---|---|
  | Saved by the screen, missing from the yaml | medicalPremiumsEmployerPaid, medicalPremiumsYouPaidAfterTax, mortgageProceedsAllForHome, mortgageProceedsNotForHomePercent, mortgageInsurancePremiumsNotOn1098, mortgageInsurancePrepaidForLaterYears, isReverseMortgage, investmentTheftOperatorName / Tin / Address, ponziPriorReturnsFiled, claimOfRightWhoseIncome, the 6 PaidBy keys added after V716 (impairment, IRD, claim of right, gambling, other, investment theft), all 17 *HeadShare keys |
  | In the yaml, no longer on the screen | 19 casualty* fields (moved to business-casualties, V761), section250DeductionAmount, allocateEachScheduleAItemBetweenSpousesMFS; section names taxpayerIndicators / scheduleAInputs / k1Form1041Box11CodeB are fine |
- **Help vs IRS** (read: standard, age65, blind, someoneCan/IsClaiming, medical, miles, LTC, gambling, mortgage). All agree with the 2026 texts on disk. Wrong sentence: only the source
  label "2025 Instructions for Schedule A" (#17). Not read in full: charity, territory, paid-by popups.

## C. Owner questions on the page
1. **Result band from the last calculation.** IRS: silent. TurboTax: fdi7387 "Standard Deduction or Itemized Deductions / We've Chosen Itemized Deductions for You ... This deduction
   of {STD} will save you the most money"; fdi856825053 "Right now, the Standard Deduction saves you the most on taxes." H&R Block ItemElec: "Your standard deduction is $X, and your
   itemized deductions are $Y. Since your itemized deductions are greater, we'll use them." **IRS SILENT, BOTH COMPETITORS AGREE.** Recommend DO: repeat the last calculation's
   Form 1040 line 12e / Schedule A line 17z with "as of the last calculation"; never a second formula (the removed preview disagreed).
2. **Move "could someone claim you" (and "blind") off this screen.** IRS: Form 1040 header checkboxes. TurboTax: module PICANBECLAIMEDASDEPENDENT (personal info) "Can Another Taxpayer
   Claim You as a Dependent on Their Tax Return?". H&R Block NameFS (name / filing status): "Is someone else actually claiming you as their dependent?". Blind: TurboTax asks it in
   deductions (fdi5616 "Increased Standard Deduction? ... Over 65 / Blind"); H&R Block not found. **IRS SILENT, BOTH COMPETITORS AGREE for "can claim"** - and #12 makes it urgent.
   Recommend: ask both "can claim" and "blind" on About you (beside the date of birth), saved to the same keys; show read-only here. NEEDS OWNER (moves a question between screens).
3. **End the form after "None of these".** TurboTax: fdi_donations_softstop "You may not need to enter Donations ... You're already getting your biggest deduction with the {value}
   Standard Deduction". H&R Block: ItemElec "Bunching ... your itemized deductions are less than your standard deduction". IRS silent. **BOTH AGREE (skip when standard wins).**
   ADAPT to checklist section 29: the topics come from the "What happened in 2026" ticks (`TaxScenarioService.idsFor`), not a list kept on this screen; show only ticked parts
   plus parts with statements or saved data, and an "Add another kind of deduction" link.
4. **Medical threshold in dollars.** H&R Block Med: "More than 7.5% of your AGI ... Since your AGI is $X, your expenses must be more than $Y." TurboTax: not found. IRS: Schedule A line 3
   (7.5% of line 11). **IRS SILENT, H&R Block does it.** Recommend DO with "about", from the last calculation's line 11; plain rule when none.
5. **Reverse mortgage only at 62+.** IRS: Pub. 936 not on file; nothing in the 2026 Sch A draft ties it to age. Competitors: not found. **OPEN.** Recommend: no age gate (the 62 floor is a
   HUD loan rule, not a tax rule - general knowledge, not verified); put it in the "anything unusual about this loan" list instead.
6. **Typed interest adds to or replaces the Form 1098.** Owner N-13 (d) / N-32 (8) (2026-12-12/13) chose "each box replaces on its own". IRS (above, #2) separates line 8a (Form 1098,
   or a larger amount with an explanation) and line 8b (no Form 1098). **SETTLED BY IRS TEXT on where each amount goes; the box needs the owner.** Recommend: keep "replace", but per
   Form 1098 (a row per statement with its own box), and add "Interest paid to a lender that sent no Form 1098" -> line 8b (new saved field: NEEDS OWNER).

## D. Build list
| Item | Call |
|---|---|
| #12 "can claim" reachable for every filer (Q2) - interim: list this screen when no answer is saved and the person is under 24 or a student (fact), or a blocking "answer whether someone can claim you" | NEEDS OWNER (Q2); interim DO |
| Result band from the last calculation (Q1) | DO |
| Parts from the What happened ticks + statements + saved data; "Add another kind" link (Q3) | ADAPT (checklist 29) |
| Section titles without line ranges: Medical bills / State, local and property taxes / Home loan interest / Gifts to charity / Disaster and theft losses / Other deductions / Money you had to pay back | DO |
| Theft from an investment behind a Yes/No ("Did you lose money in an investment fraud or Ponzi scheme?") | DO |
| Casualty pointer: "... enter it on Something was damaged or stolen. Money lost in an investment fraud is entered below." | DO |
| Claim-of-right radio and paid-by help use the people's names; spouse subtitle "Your spouse's own answers. Itemized amounts for both of you are entered on {head}'s screen." | DO |
| Medical question with the 7.5% figure (Q4) | DO |
| Mortgage: Form 1098 rows read-only with "change on the statement"; per-statement correction; 8b box (Q6) | NEEDS OWNER (field) |
| Reverse mortgage into a closed "anything unusual about this loan" list; investment-interest pointer to the end of the part | DO |
| Gambling question: "Did you report other gambling winnings as business or rental income (Schedule C or E)?" - help holds the rest | DO |
| Labels: rewrites of the page's table that keep IRS conditions (12f excludes donor-advised funds; "more than $3,000 ... included in income in an earlier year") | DO |
| Legacy "(an older entry ...)" labels -> "An amount saved earlier - move it to the list above" | DO |
| Help source label 2026 draft | DO |
| Help icons as real buttons (Enter / Space), Enter not submitting | DO (shared component; app-wide) |
| Merge the spouse copy into a "Your spouse" group | NEEDS OWNER (removes a sidebar item; MFS spouse tab needs its own copy) |
| Drop the spouse MFS "Does your spouse itemize..." (#18) after a compute check | DO after verifying no single-return MFS path reads it |
| Paid-by under each entered amount, only categories with an amount | DO (no field change) |
| "Standard or itemized deductions" first in Deductions | NEEDS OWNER (sections are A-Z by owner rule, shell:1975) |
| Merge gifts of property with Noncash charity; foreign tax choice on the credit screen | NEEDS OWNER (bigger) |
| Delete `section250DeductionAmount`; sync the yaml (add 30 keys, drop 21) | NEEDS OWNER (field delete) / DO (yaml) |
| Reverse-mortgage tick box -> shared Yes / No | ADAPT (standard: every Yes / No is app-yes-no) |
| What happened "cash-donations" text mentions 12f | DO (other screen) |
| Competitors do better: both show the standard vs itemized result; H&R Block states the medical floor in dollars; both ask "claimed as a dependent" in personal info. |
| Suggestions for the standard (page list) | add "result from the last calculation, timed"; "follow-ups on statement + typed amount" (already the code's rule); "a box ignored by compute is not shown"; first repeated item is a card |

Pinning: e2e line12e-standard-deductions, standard-deductions-screen, charitable-carryover-bridge, charitable-private-foundation, ltc-premiums-schedule-a,
medical-excess-reimbursement-employer-share, medical-mileage-ui, mfs-schedule-a-allocator, mfs-schedule-a-line16-paid-by, mfs-standard-deduction-coordination,
line8396-mortgage-interest-credit, mortgage-interest-credit-screen, noncash-charity-screen, sidebar-relevant-screens (82 specs mention the id). Unit:
form-standard-deductions.component.spec, sd-interest.prepaid.spec, sd-medical.miles.spec, sd-other.claim.spec, sd-review-wording.spec; backend
TaxLine15TaxableIncomeTest, MfsScheduleAAllocatorLine16PaidByTest, MedicalExcessShareTest.

## E. Not verified
Nothing run (no browser, no compute). #18 and the single-return MFS path, #12's real reach in production (which ticks a student would make), the date control's display
format, charity / territory / paid-by help text, Pub. 936 (not on file), contrast. TurboTax studies are TY2024; H&R Block is TY2025.
