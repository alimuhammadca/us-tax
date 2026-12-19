# College tuition credits / Education credits (`education-credits-taxpayer`) - read-only investigation (2026-12-19)

Sources: review page `taxpayer__education-credits-taxpayer.md`; `us-tax-ui/src/app/forms/form-education-credits.component.ts` (1,109 lines,
last touched 6278a215 2026-12-15 - added "Paying back an education credit" (ECR) section), `data/education-credits-help.ts`,
`utils/education-credits-screen.ts`; yaml `yamls/8863-education-credits-taxpayer.yaml`. IRS: **2026 draft** Instructions for Form 8863
(`docs/books/2026/i8863--dft.pdf`, Sep 11 2026; NOTE `books/2026/i8863.pdf` is actually the 2025 edition), 2026 i8862 draft. Pub 970 not on disk.
Sidebar name today: "College tuition credits" / "Form 8863" (`shell/screen-names.data.ts:140`) - the page's "Education credits" heading
is stale. Spouse copy `education-credits-spouse`: joint return -> "supplement" (gate "Did your spouse pay for students in 2026 that aren't
on <name>'s College tuition credits screen?" + student cards only); spouse on a separate return -> one amber MFS line; spouse on her own
HOH return -> full copy (`ownReturn`).

## A. Possible defects

| # | Item | Verdict | Evidence |
|---|---|---|---|
| A1 | "School 3" Remove pill on its own line | ALREADY FIXED | `.school-head` now styled flex/space-between (:500-501). |
| A2 | "Have you entered every Form 1098-T" accepts Yes with 0 on file | REAL (minor) | :148-152 - no warning for Yes + `forms1098T.length === 0`. |
| A3 | Yes/no label `for` points at a div | NOT REAL (shared control) | shared `<app-yes-no>` with `aria-labelledby` (:466); same on all screens since 46fe39f7. |
| A4 | Stale comment "2024 form / 2025 one" | ALREADY FIXED | :887 now "last year's form ... this year's". |
| A5 | Key `...Before2025Line25` | ALREADY FIXED | key is `studentCompletedFirstFourYearsBeforeTaxYearLine25` (:61). |
| A6 | "Credit denied before" asked and chased for lifetime-learning-only claims | REAL | i8863 (2026 dft) Reminders: "If your **American opportunity credit** was denied or reduced ... you must attach ... Form 8862"; section shown whenever gate=Yes (:392) and `creditAnswers()` :987 pushes "whether the American opportunity credit was denied before" with no AOTC check. Example: one grad student, LLC only -> "Saved. Still to answer: whether the American opportunity credit was denied before". |
| A7 | Denied-before wording on a joint return says "your" | REAL (minor) | :397 fixed "your"; IRS 8862 is filed for the return; EIC screen uses "your (or your spouse's)". |
| A8 | Gate asks a decision ("Are you claiming...") | REAL (UX) | :635. |
| A9 | Help cites "2025 Instructions for Form 8863" in the header comment; content matches the 2026 draft | NOT REAL (comment only) | help :2-9; 2026 SSN rule present (:51). |
| A10 | yaml drift | REAL (doc) | yaml has one `institution1AddressLine22` (screen has street/city/state/ZIP/foreign 3 boxes); yaml lacks `aotcPriorDeterminationYear`, `aotcAllowedSinceForm8862`, the ECR section; `importedStatementFields` / `computedOutputs` names (imported1098T*, computedForm8863*) exist nowhere in the backend. Header says "If the spouse tab is used, enter each student on exactly one of the two forms" - still the design. |
| A11 | Local CSS (`ec-row`, `pointer-note`, `auto-answer-note`, `field-warning`, `toolbar-button`) | REAL (consistency) | styles :~486-520; standard "no local CSS". |
| A12 | 9 help icons per school, all `institution` | REAL (UX/a11y) | :242-282. |
| A13 | Two ways to add a school (yes/no for #2, button for #3+) | REAL (UX) | :285, :336. |

Tax wording to verify:
- Box 1 is not the amount: i8863 2026 "The amount of qualified tuition and related expenses reported on Form 1098-T may not reflect the
  total amount ... paid during the year" - prefill only as a confirmed suggestion. Confirmed.
- Auto-choice: i8863 Tip "If you can choose between ... the American opportunity credit will always be greater than the lifetime learning
  credit." Keep an override (a filer may save an AOTC year - IRS silent, the override covers it).
- Scholarship taxable election: help `taxFreeEducationAssistanceReductionAmount` already says an includible scholarship isn't tax-free
  assistance - keep.
- No-1098-T exceptions: i8863 2026: school not required to furnish, OR required but not received before filing (and requested after
  January 31 - help :76) "if you otherwise qualify, can demonstrate ... enrolled ... and can substantiate the payment". The page's one-line
  rewrite must keep "you can show enrollment and payment".
- SSN rule 2026: i8863 What's New "Beginning in tax year 2026, you must have a valid SSN to claim the American opportunity credit or the
  lifetime learning credit. If you are filing a joint return, only one spouse must have a valid SSN. When the student ... is your
  dependent, the student must also have a valid SSN". Screen (:169-171, :206-208) and help match. Tip: a spouse-student without an SSN on a
  joint return still qualifies - the screen asks that student's ITIN-by-due-date question (:209-211); IRS 2026 text does not state that
  test for a spouse-student (not verified whether still required).
- Felony label (:345) already has "felony for possessing or distributing a controlled substance before the end of 2026" = IRS Table 1.
- MAGI: help "$90,000 or more ($180,000 or more on a joint return)" = 2026 i8863 Reminders.

## B. Not-checked items (from code)
- MFS (taxpayer): only `#sec-mfs` amber note + link; save clears students (`on && !isMfs`). IRS "Who cannot claim ... 2. Your filing status
  is married filing separately" - correct.
- Dependent filer (`askClaimed` from Standard deduction `someoneCanClaimYou`): "Will that person claim you...?" Yes -> amber "You can't
  claim". IRS: "only that person can claim an education credit for the student. If a student isn't claimed as a dependent on another
  person's tax return, only the student can claim" - correct.
- ITIN: taxpayer ITIN off a joint return -> "No education credit is allowed" line; on a joint return with an SSN spouse -> ITIN-by-due-date
  question.
- No-1098-T: lists names, one yes/no for all students (`usingAlternativeEnrollmentDocumentationForAnyStudent`), No -> amber line.
- Refundable part (`line7.show`: an AOTC student, not joint, filer under 24 from DOB): asks only the age-relevant support / student /
  parent questions; IRS line 7 conditions match help :94-115.
- ECR section (new 12-15): asked once per return on the Family Head's copy, whether or not a credit is claimed, also on MFS.

Field comparison (main gaps only; 53 yaml names checked by script against the component and `us-tax-be/src/main/java`):

| yaml | screen | backend | note |
|---|---|---|---|
| institution{1,2}AddressLine22 | split into Street/City/State/Zip/Foreign* | split columns | yaml stale |
| aotcPriorDeterminationYear, aotcAllowedSinceForm8862 | yes | yes | missing in yaml |
| statementUploadCheck / imported1098T* / computedForm8863* | no | no | yaml-only, never built |
| everything else (gate, students, AOTC lines 23-26, line 7, denied) | yes | yes | match |

Help vs IRS: no wrong sentence found against the 2026 draft. One imprecision: `tinIssuedByDueDate` says the SSN is needed "for you, or your
spouse if filing jointly" - IRS: "only one spouse must have a valid SSN" (same meaning; reword "you or your spouse - one of you").

## C. Owner questions

1. **App picks the credit (AOTC when allowed, else LLC) with an override.** IRS: Tip above (AOTC always greater). TurboTax: "These credits
   and/or deductions save you the most money ... which is why we chose them for you" (static fdi10103916) with a manual "Choose one of the
   options for each student" (fdi10103911). H&R Block: "Which tax break you should claim to get the best tax benefit" with "Estimated tax
   savings" per credit (Tuition.cxml). Verdict: **SETTLED BY IRS TEXT + both competitors agree** - recommend the app decides after the four
   eligibility answers, override link. Example: Maya, 2nd year, half time, no felony, AOTC claimed 1 year -> "Maya: American opportunity
   credit, up to $2,500".
2. **Amounts start from Form 1098-T boxes as a visible suggestion.** IRS: box 1 "may not reflect the total amount ... paid", and amounts
   paid by scholarships must be left out. Verdict: **SETTLED BY IRS TEXT (suggest, never silent copy)** - "Statement shows $9,500 billed /
   paid - use this" button; user confirms.
3. **Drop the spouse "supplement" screen for one household list on a joint return.** IRS: one Form 8863 per return; Part III per student,
   nothing about which spouse paid (i8863 "you, your spouse, or a dependent you claim"). H&R Block: one list - "Did YouOrSp or a dependent
   attend one of these in 2025?" / "Add Student" (Tuition.cxml); TurboTax asks per student "Did {STUDENTNAMEYOU} go to college..."
   (fdi856824693) inside one return. Verdict: **IRS + both competitors agree on one list**; still **NEEDS OWNER** for the saved-data move
   (spouse copy's student rows; rule "no field delete without the owner"; not in production, so no data migration needed). Recommend: one
   list on the Family Head's copy, spouse tab links to it.

## D. Build list

| Item | Call |
|---|---|
| Gate -> fact: "Did you, your spouse or a dependent go to college or take courses in 2026?" (H&R / TurboTax wording); skip when a Form 1098-T is on file | DO |
| Hide + stop chasing "Credit denied before" unless a student has the AOTC (A6); put it in a closed "Less common situations" block | DO (IRS-settled) |
| Joint return: "you or your spouse" in denied-before label | DO |
| Replace the 1098-T confirmation card by a statement list; warn on Yes with 0 (A2) | DO |
| School picker from Forms 1098-T on file; boxes only for "A school not listed" | DO |
| Eligibility questions first, credit chosen by the app with override (C1) | DO |
| Amount hints from box 1 / box 5 with "use this" (C2) | DO |
| Result line per student + total (estimate until compute) | DO |
| Collapse finished students; sticky Save | ADAPT - sticky bar only if the shared `form-actions` supports it (standard S4) |
| One "Add another school" for 2nd+ school (drops the `studentHasSecondInstitutionLine22` question) | NEEDS OWNER (that saved field would become derived/unused) - recommend derive it from the school count, no column delete |
| One help icon per school group; none on City/State/ZIP | DO |
| Widths by content (ZIP, EIN, year) | DO via shared classes, no local CSS |
| Foreign / territory MAGI note only when an exclusion exists | DO |
| Labels: page table (EIN "School's tax ID number (EIN) - on Form 1098-T"; box 7 plain; "Why" -> "Reason the IRS gave"; "The refundable part" -> "Can part of the credit be paid to you as a refund?") | DO |
| Remove confirmation names the student | DO (word rules: Remove) |
| One household list on joint (C3) | NEEDS OWNER |
| Shared "credit denied before" owner (EIC/AOTC/CTC) | NEEDS OWNER (moves saved fields) |
| yaml refresh (A10) | DO (doc) |
| Sidebar group "Family and education" | ADAPT - names.json + gen.py, owner names table |
| Standard suggestions: pick-from-statements rule; app proposes / user overrides; ruled-out card collapses; help icon per sub-group | DO (propose) |

Competitors better: fact gate; one student list; app-chosen credit with savings shown (H&R "Estimated tax savings").

Tests pinning today: UI `form-education-credits.component.spec.ts`, `form-education-credits.ecr.spec.ts`; e2e `education-credits-screen.spec.ts`,
`line8863-education-credits.spec.ts`, `mfs-education-credit-blocked.spec.ts`, `education-credit-recapture-screen.spec.ts`,
`form4972-8863-preview-render.spec.ts`, `form-checkbox-reload-persistence.spec.ts`, `batch-88-1-followups.spec.ts`,
`line20-nonrefundable-credits.spec.ts`, `line21-total-credits.spec.ts`, `line32-total-other-payments.spec.ts`,
`form5329-exception-05-08-figured.spec.ts`, `form5329-parts-ii-vi-vii-ix-persistence.spec.ts`. Gate rewording and the credit dropdown removal
will break text/selector pins in the screen and line8863 specs.

## E. Not verified
Pub 970 (not on disk); live rendering; whether a spouse-student's ITIN-by-due-date test survives the 2026 law; compute side of Form 8863
(only screen + help read); `utils/education-credits-screen.ts` not read; 1098-T box 9 (graduate) field existence for the AOTC hide rule.
