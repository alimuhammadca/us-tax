# Limit on business loan interest, Form 8990 (`form-8990`) - read-only investigation (2026-12-19)

Sources: review page `taxpayer__form-8990.md` (captured before several fixes - see A-list); UI `forms/form-form-8990.component.ts` (567 lines),
`data/business-interest-help.ts`, `utils/business-interest-screen.ts` (limit / placeholders), `utils/screen-relevance.ts:110-120`, shell
551-552 / 1241-1243; backend `Form8990Compute`, `Form8990K1Rows` (Schedule A rows seeded from Schedules K-1), `Form8990SmallBusiness` (O15,
V747), `Form8990Schedules`, `Form8990TwoPass`, `Form8990NonBusiness`, `Form8990ScheduleC`; yaml `8990-business-interest-limitation.yaml`.
IRS: **Form 8990 (Rev. December 2026) draft** (`docs/IRS-Forms/2026/f8990.pdf`), **Instructions for Form 8990 (Rev. December 2025)** - the
only edition on file (`docs/books/2026/i8990.pdf`; its line numbers are the 2025 form's), 2026 Partner's Instructions for Schedule K-1 (Form
1065) (`i1065sk1.pdf`). Competitors: TurboTax `fdi_k1pw_form8990`, fdi4438, fdi535; H&R Block - no Form 8990 interview found in the 243
`.cxml` screens (only "opt-out of the limitation ... Section 163(j)" in depreciation help).

Spouse copy `form-8990-spouse` (form id without `-taxpayer` suffix on the Family Head copy - renaming is a data change, SKIP): same component,
`person="spouse"`, "your spouse" wording; since S-6 it loads worked-out lines too (the spouse's own return on separate returns; the joint
Form 8990 less the lines typed on the Family Head copy otherwise). Joint return: both copies are ADDED into one Form 8990 ("the limit applies if
either says so", `Form8990Compute`). No dependent copy.

## A. Possible defects

| # | Item | Verdict | Evidence / example |
|---|---|---|---|
| A1 | **A partnership typed on the screen without its EIN (or with a different EIN) is counted twice** - once typed, once seeded from the Schedule K-1 | **REAL (figure)** | `Form8990K1Rows` :65-73 skips a K-1 only when `typedEins.contains(e)`; the screen does not require the EIN (`missingAnswers` checks only the name). Example: K-1 box 13 code K $10,000, box 20 AE $5,000; user types "ABC LP", no EIN, (c) $10,000, (f) $5,000. Correct Schedule A: one row, (h) $5,000, (i) $5,000. App: two rows, (h) $10,000 deducted, (i) $10,000 carried - $5,000 too much deducted (and too much carried). Fix: match on name when the EIN is blank, or show the seeded rows on the screen (D3) so the user edits instead of adding. |
| A2 | The K-1 rows the return fills in are invisible on the screen | REAL (UI) | seeded only in compute + an advisory ("Schedule A rows filled from the Schedules K-1 ... Enter a row ... to replace it"); the screen lists typed rows only and its result note (`schedA` over typed rows) shows $0. |
| A3 | "Still to answer: tentative taxable income (line 7)" although line 7 is worked out when blank | REAL | `missingAnswers` :455; `FIGURED_FIELDS` includes line 7 ("figured since 2026-11-13, Form8990TwoPass"); placeholder says "Worked out if left blank". |
| A4 | Listed for every sole proprietor and farmer (situations `freelance-gig`, `farm`) though nearly all are small businesses; not pointed to from a K-1 with box 13 code K | REAL (relevance) | `SITUATION_SCREENS` :110-120; `STATEMENT_SCREENS['schedule-k1-1065']` lacks it. i8990 Exclusions: "not required to file ... if the taxpayer is a small business taxpayer and does not have excess business interest expense from a partnership". |
| A5 | Gate is one 60-word statement-question with three tests and a dash | REAL (language) | `gateQuestion` :307-314 ("Are you limited - average yearly gross receipts over $32 million ... or did a partnership report excess business interest expense to you (Schedule K-1 box 13 code K), this year or carried from last year?"). |
| A6 | Lines 4, 15, 16, 26 vanish when a row exists (only a note) | REAL (low) | `*ngIf="!(hasRows && scheduleLine(l.key))"`; save nulls them. Show them read-only. |
| A7 | yaml lacks `line2CapitalizableBizInterest` (V701) | REAL (docs) | yaml field list vs `SECTIONS`. |
| A8 | Label style "(Form 8990 line 2)" vs "(line N)"; unused `.radio-group` CSS; title name in brackets | REAL (consistency, low) | SECTIONS :26; styles; :83. |
| A9 | Unstyled Remove / Add buttons | ALREADY FIXED | R53 local styles :216-222. |
| A10 | K-1 excess business interest case missing from the gate | ALREADY FIXED | V79 gate + subtitle; O15 small-business question (V747) and compute works the form out even on No (`Form8990K1Rows` advisory). |
| A11 | Spouse copy shows no worked-out values | ALREADY FIXED | S-6 `figuredSource()`. |
| A12 | Row Remove without confirmation | ALREADY FIXED | S-7 `removeRow` confirms. |
| A13 | Help cites the Rev. December 2025 instructions while labels use Rev. December 2026 line numbers | NOT REAL (by rule) | the 2026 instructions are not published; owner rule: use the latest edition until the IRS publishes. Help already gives both numbers where it quotes a line (e.g. "line 43, column (i) (line 47 on the Rev. December 2026 form)"). Revise when the 2026 instructions arrive. |
| A14 | Partner-not-subject logic (small business deducts Schedule A (h) in full) | NOT REAL - matches IRS | i8990: "If a partner not subject to the section 163(j) limitation has excess business interest expense from a prior year and is allocated excess taxable income or excess business interest income in the current year, the partner would file Form 8990 and the amount ... would not be subject to further limitation"; line 30 [34]: "enter the amount from Schedule A, line 44, column (h)". |

Tax wording to verify (page list):
- K-1 box 13 code K = EBIE - CONFIRMED: 2026 i1065sk1 "Code K. Excess business interest expense (EBIE). If the partnership reports EBIE to the
  partner, the partner is required to file Form 8990." Box 20 AE / AF for excess taxable income / excess business interest income (per the code
  comment in `Form8990K1Rows`; AE/AF wording not re-read).
- $32 million = average of the 3 prior tax years; "2023-2025" only for a calendar-year filer - i8990 on file still says $31 million (2025);
  $32 million comes from the 2026 Schedule F instructions (Rev. Proc. 2025-32) as `Form8990SmallBusiness` notes. Use "the 3 years before 2026"
  only in the calendar-year text, keep "average yearly gross receipts" in help; aggregation rules stay in help.
- Small-business partner needs only Schedule A, not the ATI lines - CONFIRMED by the partner sentence above; the screen already hides the ATI
  sections when "small business" is Yes (O15).
- "Tax shelter" (section 448(d)(3)) - keep the term, explain in help (i8990 Definitions).

## B. Not checked on the page

States: gate blank / No -> gate only (No clears all amounts and rows on save; compute still works out the K-1 part - advisory). Yes -> "Are you a
small business?" Yes -> small-business note, rows only, result = Schedule A (h) total; No / blank -> rows + 3 sections (4 Schedule lines hidden
when rows exist) + result "Adjusted taxable income ...; limit ...; deductible (line 34); carried (line 35)". Placeholders "Worked out: $X" from
the last computed return, else "Worked out if left blank"; line 3 "From last year: $X" (Family Head only on a joint return - bridge cannot fire
this season).

Yaml vs payload vs columns vs compute: payload = `hasBusinessInterestExpense`, `isSmallBusinessTaxpayer`, 21 amount keys,
`partnerships163j[name, ein, currentExcessInterest, priorCarryforward, excessTaxableIncome, excessInterestIncome]`,
`sCorporations163j[name, ein, excessTaxableIncome, excessInterestIncome]` - all read by compute; yaml misses line 2 only (A7).

Help vs IRS: no wrong sentence found. Limit = business interest income + 30% ATI + floor plan (i8990 Computation); exclusions list (employee,
electing real property / farming, utilities); W-2 wages / social security out of an individual's gross receipts; partnership share counts;
floor plan incl. trailers and campers after 2024; depreciation add-back restored after 2024. The O15 example ($4,000 vs 30% of $10,000)
is right.

## C. Owner questions

**Q1. Read the K-1 excess business interest expense from the Schedule K-1 screens instead of typing it here (needs a field there)?**
- IRS: K-1 box 13 code K (EBIE), box 20 codes AE / AF (excess taxable income / excess business interest income) carry the numbers Schedule
  A needs (2026 i1065sk1).
- App today: **already done in compute, no new field** - `Form8990K1Rows` (2026-11-28, "owner-approved, no fields") seeds Schedule A rows from
  box 13 K / 20 AE / 20 AF and last year's column (i) by EIN; a typed row with the same EIN wins. What is missing is the screen showing them (A2)
  and the double count when the EIN differs (A1).
- TurboTax: reads code K on the K-1 and stops: "You entered a value in Box 13 for Code K - Excess business interest expense. The program currently
  does not support Form 8990 ... You may need to print and complete a copy of Form 8990" (`fdi_k1pw_form8990`). H&R Block: no Form 8990 interview
  found.
- Verdict: **SETTLED BY IRS TEXT (the K-1 is the source) - and already implemented**; no new field needed. Recommendation: list one read-only row
  per partnership from the Schedules K-1 ("ABC LP - from your Schedule K-1: $10,000 box 13 K; $5,000 box 20 AE - change"), typed override rows
  only via "change"; drop free typing of new rows except for a partnership with no K-1 this year (carryforward only).

**Q2. Joint return: one form per return instead of two copies?**
- IRS: Form 8990 is filed by the "taxpayer"; a joint return is one return, and compute already makes one Form 8990 per return by adding both
  copies (`Form8990Compute`: "One Form 8990 per return: on a joint return the two copies are added"). Separate returns need each spouse's own.
- TurboTax / H&R Block: no Form 8990 interview (not supported), so no precedent.
- Verdict: **OPEN FOR THE OWNER** (IRS settles one form per return - already true in compute; the screen split is a UI choice). Recommendation:
  keep the two saved copies (separate returns need them; no migration), but on a joint return show the household result on both copies with
  "Your joint return has one Form 8990 - amounts on both copies are added", and put the return-level questions (gate, small business, last
  year's carryforward) only on the Family Head copy. Example: spouse A's K-1 row and spouse B's K-1 row both appear on one Schedule A.

## D. Build list

| # | Item | Call |
|---|---|---|
| D1 | Fix A1: in `Form8990K1Rows` also skip a K-1 whose partnership name matches a typed row with a blank EIN; or require the EIN on a typed row ("Still to answer") | DO (compute; unit test in `Stage2fForm8990Test`) |
| D2 | Fix A3: line 7 not "still to answer" | DO |
| D3 | Q1: show K-1-seeded rows read-only with "change" (needs the computed Schedule A rows - check they are in the output model; if not, a display-only read of the K-1 entries in the UI) | DO |
| D4 | Relevance: list on a K-1 with box 13 code K (pointer), a carryforward, or saved answers; drop it from `freelance-gig` / `farm` (rare: >$32 million) or keep it behind "Show all screens" | DO (relevance rule, not a sidebar-name change) - drop from situations = owner-visible -> confirm with owner if unsure |
| D5 | Gate as two plain questions, most likely first: "Does a Schedule K-1 from a partnership show excess business interest expense (box 13, code K)?" / "Did your business take in more than $32 million a year on average over the 3 years before 2026, or is it a tax shelter?" | ADAPT - two saved answers exist already (`hasBusinessInterestExpense`, `isSmallBusinessTaxpayer`); rephrase within them: Q-a = gate (any reason to file), Q-b = small business. No new field. |
| D6 | Figured lines as read-only rows with source + "change" instead of placeholders; "Added back" / "Taken off" sub-groups with a running ATI line | DO |
| D7 | Lines 4, 15, 16, 26 shown read-only "from the rows above" (A6) | DO |
| D8 | Result block: "You can deduct this year: $X. Carried to next year: $Y." answer first; per-row "From this partnership you can use $X this year; $Y waits" | DO |
| D9 | Floor plan, capitalized interest, tax shelter under "Less common" | DO |
| D10 | Q2 joint-return note; return-level questions on the Family Head copy only | DO (UI) |
| D11 | Labels: drop line numbers / column letters (muted reference), K-1 box + code per row label; plain rewrites from the page | DO |
| D12 | yaml line 2 (A7); remove unused CSS; title name on its own line | DO |
| D13 | Schedule B (S corporation) rows from Schedules K-1 (Form 1120-S) | NOT VERIFIED whether a 1120-S code exists for excess taxable income - check the 2026 i1120ssk before building |
| D14 | Standard: "figured, may override" pattern; one result-block style | DO (standard) |

Competitors: neither builds Form 8990; TurboTax's flag on K-1 code K is the useful pattern (detect the case from the K-1) - the app already
goes further.

Pinned today: e2e `business-interest-screen.spec.ts`, `form8990-small-business-release.spec.ts`, `form8990-carryforward-bridge.spec.ts`,
`stage2f-form8990-nonbusiness-and-k1-rows.spec.ts`, `figure-fixes-n32-c.spec.ts`, `farm-amt-interest-bridges.spec.ts`,
`prior-year-carryovers-onboarding.spec.ts`; unit `Form8990ScreenReviewTest`, `Form8990SchedulesTest`, `Form8990SmallBusinessTest`,
`Form8990SmallBusinessReleaseTest`, `Form8990Line2CapitalizableTest`, `Stage2fForm8990Test`, `FarmAmtInterestBridgesTest`, `Deferred1FBatch7Test`,
`OwnerAnswersBatch1208PersistenceTest`, `ComputedPreviewFieldKeysTest`. D5/D6 will move selectors in `business-interest-screen.spec.ts`.

## E. Not verified
Not run live. 2026 Instructions for Form 8990 not published (Rev. December 2025 used). Box 20 AE / AF wording and any Form 1120-S K-1 code for
S corporation excess items not re-read. Whether the computed output exposes the seeded Schedule A rows to the UI (D3).
