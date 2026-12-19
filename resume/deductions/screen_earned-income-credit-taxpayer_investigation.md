# Earned income credit (`earned-income-credit-taxpayer`) - read-only investigation (2026-12-19)

Sources: review page `ux-research/review-2026-12/forms/md/taxpayer__earned-income-credit-taxpayer.md`; code
`us-tax-ui/src/app/forms/form-earned-income-credit.component.ts` (679 lines, last touched a3a0d872 2026-12-14), `data/earned-income-credit-help.ts`,
`utils/eic-child.ts`; backend `entity/PfEarnedIncomeCredit.java`, `PfEicQualifyingChild.java`, `EicInputs`, `EicLine27c`, `Form8862Facts`,
`CreditBanYearMissing`; yaml `yamls/27a-earned-income-credit-taxpayer.yaml`. IRS: 2026 i1040gi (draft) pp.44-47 lines 27a-27c, 2026 i8862 (draft).
Pub 596 is NOT on disk (not checked). Spouse copy `earned-income-credit-spouse`: same component; on a joint return a single sentence +
link to the Family Head's copy, no Reset; off a joint return a full copy with "your spouse" wording and `spouse`-prefixed keys.

## A. Possible defects

| # | Item | Verdict | Evidence |
|---|---|---|---|
| A1 | No gap under the child card's box row / under "Why was it reduced or denied?" | REAL (partly fixed) | R64 added `margin-bottom: 0.85rem` (13.6 px) to `.row.eic-row` and `.field.stack` (:287-289); standard S19 says 20-24 px field-to-next-question. Still short. |
| A2 | With "qualifying child of another person" = Yes, "Still to answer" still asks the denied-before answer | ALREADY FIXED | `missingAnswers()` :621 skips it when `barredAsQualifyingChild` (V83). |
| A3 | Dependents bullet reads "<Name> ->: counted" (icon + colon) | NOT REAL now | template :106-108 is a text button then ":" - no arrow icon. Wording "counted / not counted - reason" is still poor (D list). |
| A4 | Spouse capture shows the full copy although a spouse exists | NOT REAL | `jointSpouseCopy = isSpouse && isMfj` (:376); full copy is right off a joint return. |
| A5 | "Shell lists the form for everyone" (review finding) | ALREADY FIXED in production | `utils/screen-relevance.ts`: listed only when the EIC / combat-pay situation is ticked (`tax-scenarios.ts:96, :679`) or the screen holds answers; dev build lists all. |
| A6 | Required "denied before" for everyone | NOT A COMPUTE DEFECT, UX only | Compute treats a blank as No: `Form8862Facts:62` / `EicLine27c:93,102` act only on `TRUE`. Only the UI status line chases it (:621). |
| A7 | Age test boundaries | NOT REAL | i1040gi Step 4 q2: "born after December 31, 1961, and before January 2, 2002"; code `dob > 1961-12-31 && dob < 2002-01-02` (:406). |
| A8 | Childless bar for MFS / married HOH | NOT REAL | Step 4 q1 "married taxpayer whose filing status is married filing separately or head of household? Yes. STOP"; `childlessBarred` :387. |
| A9 | "Younger than you" uses the filer's birth YEAR only (`filerAge` :395 via `yearOf`) while the child uses the full date | REAL (edge, UI verdict only) | A filer born 03/2008 (age 18 by year) and a typed sibling born 11/2008 (age 18): child is younger, but `age >= filerAge` (eic-child.ts) says "not younger than you". Compute side not traced (EicInputs younger-than test not found by grep) - verify. |
| A10 | Typed child: married / joint-return asked for a 6-year-old | REAL (UX) | :172-175 unconditional. |
| A11 | yaml drift | REAL (doc) | yaml lacks `childDateOfBirth` (V765, saved column `child_date_of_birth` exists); still lists `mainHomeInUsMoreThanHalfYear` (moved to Address, V700, screen deletes it :590); `eicPriorDeterminationYear` label "Year of the IRS final decision" contradicts the screen/IRS ("tax year of the denied claim", i8862 example); `eicAllowedSinceForm8862` showIf misses "not after a math error". |
| A12 | Local CSS on the screen (`.radio-group`, `.radio-option` unused since `<app-yes-no>`; own `.toolbar-button`, `.row-card`, `.section-remove`) | REAL (consistency) | :285-310; memory rule "form-view wrapper, no local CSS". |
| A13 | Spouse copy off a joint return never shows the spouse's dual-status line | POSSIBLE | `dualStatus = !isSpouse && ...` :513; whether a spouse dual-status answer exists was not traced. |

Tax wording to verify (page list):
- Plain rewrite of "qualifying child of another person": IRS q5/q6 adds "(Check 'No' if the other person isn't required to file, and isn't
  filing, a 2026 tax return or is filing ... only to claim a refund ...)". The proposed plain question ("did you live with a parent or other
  relative...") drops that and also misses that the other person must be someone of whom you are the son/daughter/sibling/descendant
  (parent, grandparent, older sibling, aunt/uncle; also foster parent). Keep the refund-only exception in help; the age gate is safe:
  a qualifying child must be under 19, under 24 and a student, or disabled - a filer 24+ and not disabled can never be one.
- Skip "disabled" for a typed child under 19: safe for the age test, but disabled also lifts the "younger than you" test - keep asking
  it when the filer's age is not more than the child's.
- Default "denied before" to No: compute already does (A6); the cost is the IRS rejecting the e-file / 8862 missing (i8862: "we will reject
  an e-filed return that attempts to claim a credit during a ban period").
- 2026 limits are in the help and match i1040gi p.44 ($19,540 / $51,593 / $58,629 / $62,974; MFJ $26,820 / $58,863 / $65,899 / $70,244;
  investment income $12,200). ReferenceData figures not re-checked.
- "Other parent claims the child": help (:childReleasedToOtherParent) names Form 8332 - fine.

## B. Not-checked items

States (from code):
- Joint spouse copy: only `#sec-joint` sentence + link; save writes `{...m, spouseEicQualifyingChildren}` unchanged.
- MFS: `#sec-separated` note (Filing status decides via `qualifiesForMfsSeparatedSpouseEicException`, written by
  `FilingStatusConsistency:87` - apart last 6 months OR legally separated at year end = i1040gi Step 3 q4/q5). Dependents filtered by
  `claimedByMfs`. Childless block replaced by the barred sentence.
- Dual-status (taxpayer, not MFJ): amber line "so the credit is available only on a joint return".
- Childless block (no counted child, not barred): age line, dependent line (hidden on MFJ - correct, Step 4 q4 "joint return? Yes. Skip
  questions 5 and 6"), main-home line (Address).

Field comparison:

| yaml id | screen key | saved column | compute reads |
|---|---|---|---|
| couldBeQualifyingChildOfAnother | yes (nulled on MFJ) | could_be_qualifying_child_of_another | EicLine27c, Form8862Facts line 4 |
| qualifyingChildren[] (10 ids) | `eicQualifyingChildren[]` 12 keys incl. `childDateOfBirth` | pf_eic_qualifying_child (all 12) | EicInputs |
| childDateOfBirth | MISSING in yaml | child_date_of_birth | EicInputs.childAgeAtYearEnd |
| mainHomeInUsMoreThanHalfYear | deleted on save (:590) | none on this table | Address |
| eicPreviouslyDenied / Reason / DeterminationYear / AllowedSinceForm8862 | yes | 4 columns | Form8862Facts, CreditBanYearMissing, JointPriorDisallowance |
| qualifiesForMfsSeparatedSpouseEicException (imported) | kept, not shown | column | EicLine27c:92 |

Help vs IRS: no wrong sentence found. Checked whoCanTake (limits, $12,200), couldBeQualifyingChildOfAnother (refund-only exception
present), childless (birth-date window), separatedSpouses, eicPriorDeterminationYear (matches the i8862 example: 2025 claim denied
December 2026 -> no EIC for 2026 and 2027), eicPreviouslyDenied (both i1040gi "don't file Form 8862" exceptions present). Minor: help
cites "Pub. 596" for the DHS-card sentence - Pub 596 not on disk, not verified.

## C. Owner questions

1. **Closed "less common" block, untouched = No for "Has the IRS ever reduced or denied your EIC?"**
   IRS: i1040gi line 27a "If your EIC for a year after 1996 was reduced or disallowed, see Form 8862, who must file" - a condition, no
   instruction on how software asks. TurboTax: asks at the end, only when the credit is otherwise allowed: "Just one last thing... Have
   you received a letter or notice from the IRS stating you must file Form 8862 in order to claim the {THISCREDIT}?" (static
   fdi856824964), then exceptions (fdi4888). H&R Block: a "Check any that apply" list with "My EIC was reduced or disallowed in any previous
   year." (SchEIC.cxml) - unticked = No. Verdict: **IRS SILENT, BOTH COMPETITORS AGREE (opt-in)**. Recommend: DO - closed block, blank = No
   (compute already treats it so); auto-open when Form 8862 screen has data. Example: a first-time filer never sees it.
2. **Show the computed credit / reason for none.** IRS silent. H&R Block shows "Your EIC is $ 0" and "Since your earned income is $ 0, you
   can't claim the EIC. You can claim the EIC if your earned income is less than $61,555" (SchEIC.cxml); TurboTax "Once you complete it,
   you'll get your {THISCREDIT} of {DOLLARAMOUNT}" (fdi856824993). Verdict: **IRS SILENT, BOTH COMPETITORS AGREE (show it)**. Recommend:
   show line 27a from the last computed return + reason; "worked out when you compute" before. Needs: does the computed return expose a
   reason? (not verified).
3. **Age below which a typed child skips married / joint-return.** IRS gives no age. Verdict: **OPEN FOR THE OWNER**, but avoidable:
   recommend no age gate - ask "married at the end of 2026?" first and ask the joint-return question only when Yes (a joint return needs a
   spouse; edge: a child widowed in 2026 - keep the help sentence). Example: 6-year-old -> one No click instead of two.

## D. Build list

| Item | Call |
|---|---|
| Result line at top from last computed return (amount or reason); none before compute | DO (C2) |
| Over-limit (AGI / earned income / investment income) -> result sentence only, no "Still to answer" | DO |
| "Qualifying child of another person": ask only when not MFJ AND (filer age at year end < 24 OR disabled/unknown age); plain label + refund-only exception in help | DO |
| Denied-before into a closed "Less common situations" block; blank = No; drop from `missingAnswers` | DO (C1) |
| Shared "credit denied before" owner (EIC + AOTC + CTC on Form 8862 screen) | NEEDS OWNER (moves saved fields: "no field delete without the owner") |
| Status lines as a checklist with normal contrast and action links | DO |
| Field gap 0.85rem -> standard 20-24 px; drop local CSS, use shared classes | DO |
| Collapse the page after "Yes" to q1 | DO |
| Typed child: married first, joint-return only if married | DO (C3) |
| Typed child: disabled question hidden under 19 only when the filer is clearly older | DO |
| Children stored on Dependents ("not claimed") instead of typed here | NEEDS OWNER (new saved records / migration) |
| Labels (page table): "for a year after 1996" -> "ever"; reason options second person ("The IRS decided a child did not count"); "Add a child not on Dependents" -> "Add a child who lives with you but isn't your dependent"; "Qualifying children" -> "Children who count for this credit"; "Months lived with you..." as a question incl. newborn note | DO (word rules: "you") |
| Empty state "No dependents are entered." -> "No children entered. Add a child on Dependents" | DO |
| Sidebar group "Credits for families and workers" | ADAPT - names / grouping come from `screen-names.data.ts` (names.json + gen.py); owner rule |
| Hide spouse copy on a joint return in the sidebar | DO (production relevance already hides unless saved; dev lists all) |
| yaml refresh (A11) | DO (doc) |
| A9 younger-than by full date for filer | DO (after checking EicInputs) |
| Standard suggestions: "facts we used" checklist pattern; auto-worked forms open with their result; rare disqualifier asked only when not ruled out | DO (propose to _standard.md) |

Competitors better: both show the amount; both put prior disallowance behind an opt-in; H&R puts the rare situations in one "Check any
that apply" list.

Tests that pin today: UI `forms/form-earned-income-credit.component.spec.ts` (208 lines); e2e `earned-income-credit-screen.spec.ts`,
`line27a-earned-income-credit.spec.ts`, `eic-married-child.spec.ts`, `form8862-credits-after-disallowance.spec.ts`,
`eic-investment-income-tiers.spec.ts`, `eic-investment-income-passive-rental.spec.ts`, `eic-line1h-disability-pension.spec.ts`,
`dependent-own-eic-ineligible.spec.ts`, `combat-pay-screen.spec.ts`, `filing-status-household-facts.spec.ts`, `dependents-list-links.spec.ts`,
`line28-actc-schedule8812.spec.ts`. Moving denied-before into a closed block / dropping it from "Still to answer" will break the screen spec text pins.

## E. Not verified
Pub 596 (not on disk); screens not rendered (no e2e/dev run); EicInputs' younger-than test; whether the computed return carries a
"no EIC because" reason; spouse dual-status key; help popups' rendering; ReferenceData 2026 EIC figures.
