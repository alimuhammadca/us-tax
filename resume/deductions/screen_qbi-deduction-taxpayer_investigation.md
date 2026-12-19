# Business income deduction (20%), Forms 8995 / 8995-A (`qbi-deduction-taxpayer`) - read-only investigation (2026-12-19)

Sources: review page `taxpayer__qbi-deduction-taxpayer.md`; UI `forms/form-qbi-deduction.component.ts` (502 lines), `data/qbi-deduction-help.ts`,
`data/carryover-rows.ts:145-153`, `utils/screen-relevance.ts`, `data/tax-scenarios.ts:490-494`; backend `K1QbiInputs.java`, `QbiMinimumDeduction.java`,
`CooperativePatron.java`, `TaxReturnComputeService` 14870-14905 (aggregation), `personal/QbiDeductionMapper.java`; yamls
`13a-qualified-business-income-{taxpayer,spouse}.yaml`. IRS: **2026 Form 8995 and Instructions for Form 8995 (2026) - IRS drafts dated Nov 23, 2026**
(`docs/books/2026/i8995.pdf`, `docs/IRS-Forms/2026/f8995.pdf`), 2026 Form 8995-A / instructions (drafts, on disk, spot-read).
Spouse copy `qbi-deduction-spouse`: same component; saved keys prefixed `spouse...` (aggregation rows unprefixed in the spouse's own record); lists
statements whose recipient TIN is the spouse's SSN (the Family Head's copy lists all others); on a joint return both feed one Form 8995/8995-A,
aggregation labels are matched across both copies (`aggAssign` :14882-14891). Heading already "Business income deduction (20%)"; the empty-state
title fixed (R52: "Nothing to work out yet"). No dependent copy.

## A. Possible defects

| # | Item | Verdict | Evidence / example |
|---|---|---|---|
| A1 | **Statement A W-2 wages / UBIA / service-business answer are IGNORED when the K-1's QBI box on this screen is left blank** (the help tells the user a blank QBI uses the K-1 code amount) | **REAL (figure, High above the threshold)** | `K1QbiInputs.withQbi` :70-84: wages/UBIA/SSTB are copied only inside `if (sa != null && SA_QBI typed)`; the code-row branch sets QBI only. Help `statementA`: "Without Statement A, the amount beside the section 199A code on the K-1 is used". Example: single, taxable income before QBI $320,000 (above the 2026 phase-in), K-1 box 20 code Z $100,000, user types W-2 wages $40,000, leaves QBI blank. Correct (Form 8995-A): min(20% x 100,000 = 20,000; 50% x 40,000 = 20,000) = $20,000. App: wages 0 -> $0 for that business. Same path drops a typed SSTB Yes (over-states the deduction for a service business). Fix: in the code-row branch also `putIfAbsent` W2 / UBIA / SSTB from Statement A; unit test with this example. |
| A2 | **Carryforward help icons open an empty popup** | **REAL** | yes/no template :206-208 and amount `help` use keys `hasPriorYearQbiLossCarryforward` / `hasPriorYearReitPtpLossCarryforward`; the help map defines `hasPriorYearCarryforward` / `hasPriorYearReitPtpCarryforward` (`qbi-deduction-help.ts:57,61`) -> `openHelp` shows title "Help", no text; aria-label "Help for This question". |
| A3 | Title "Already counted" over "No business ... entered" | ALREADY FIXED | R52 :76 "Nothing to work out yet" when no source. |
| A4 | Subtitle "(line 13a before 2026)" | ALREADY FIXED | `qbiSubtitle` now ends "on Form 1040 line 13b" - still a line reference and form shorthand ("PTP") (S14/S20). |
| A5 | Carryforward yes/no asked although last year's amount is imported; imported value not shown | REAL (page finding) | :145-163; the note says the import happens "whatever the answer above" - the question's answer has no effect except to reveal the override box. |
| A6 | Three "rare" boxes open to everyone | REAL (page finding) | `#sec-manual` :173-196 unconditional. `manualQualifiedBusinessIncomeAdjustment` has `min: 0` - a business LOSS not on any statement cannot be typed (QBI can be negative, i8995 line 1 "(loss)") - small. |
| A7 | Per-K-1 wages / UBIA / SSTB / aggregation asked at every income level | REAL (relevance; SETTLED below) | :109-144. |
| A8 | Blocking patron message names the old screen | REAL (wording) | `CooperativePatron:108-112` "on the \"Qualified business income deduction\" form" - screen is "Business income deduction (20%)" (blocking-message rule: say where to go). |
| A9 | A K-1 with no EIN is listed as a source but gets no card (Statement A cannot be entered) | REAL (small) | `loadSources` :402 `if (ein) businesses.push`. The compute matches Statement A by EIN, so the card needs a key; say "add the EIN on the K-1 to enter its Statement A". |
| A10 | Free-text "Aggregation group" + "Group A" placeholder; two help icons mid-sentence; SSTB yes/no in a grid cell without help icon | REAL (S14/S17/S21) | :98-103, :126-143. |
| A11 | yaml lacks `businessKey` of `aggregationGroups` rows | REAL (doc) | yaml lists `groupLabel`, `statementA*`; screen saves and compute reads `businessKey` (:450, :14886). Exact yaml line to add under aggregationGroups fields: `- name: businessKey` / `type: string` / `description: "K-1 EIN, Schedule C business name, farm-<side>-<index> or rental-<person> - the business the row is for"`. |
| A12 | Local CSS (`.radio-group/.radio-option` unused, own `.row-card`) and Yes/No without `aria-labelledby` | REAL (consistency; aria parked outstanding.md 1750 (f)) | styles :226-236. |

Tax wording to verify (page list):
- "Up to 20%" - right: the deduction is the smaller of the QBI component and 20% of taxable income less net capital gain (Form 8995 lines 11-15);
  2026 adds a $400 minimum with $1,000+ of active QBI (i8995 2026 What's New; compute `QbiMinimumDeduction`, help `sources` already says it).
- Hiding wages / UBIA / SSTB below the threshold - **SETTLED** (Q1).
- Threshold figures: screen reads `QBI_THRESHOLD_*` from reference data with fallbacks (:333-336) - $201,750 / $201,775 MFS / $403,500 MFJ = i8995 2026. OK.
- SSTB examples must follow i8995 list: "health; law; accounting; actuarial science; performing arts; consulting; athletics; financial services;
  investing and investment management; trading or dealing in securities, partnership interests, or commodities; or any trade or business where the
  principal asset is the reputation or skill of one or more of its employees or owners". The page's rewrite omits investing / trading / reputation - add.
- Prior-year carryforward lines: the 2025 Form 8995 has them on lines 16 and 17 (help right); the 2026 form moved them to 18/19 (new line 16 minimum
  deduction) - so a 2027 help text must say 18/19. Today's help (2025 lines) is correct for a 2026 return.

## B. Not checked on the page

States: sources list (Schedule C names, Schedule F, safe-harbor rental, own K-1s, Forms 1099-DIV with box 5) with links; Businesses section only when
a business exists - K-1 cards with Statement A + SSTB + group, Schedule C / farm / safe-harbor rental cards with the group only; cooperative section
only with a Form 1099-PATR box 7 (or saved values) - both amounts marked required (matches the BLOCKING `LINE13A_PATRON_REDUCTION_INPUTS_MISSING`);
manual warnings: amounts with no source / amounts on top of sources. `hadQualifiedBusinessIncomeInputs` is worked out at save (:461-463).

Yaml vs payload vs columns vs compute: KEYS (10) + `aggregationGroups` rows - all in yaml (except A11 `businessKey`) and `QbiDeductionMapper`
(both prefixes). Compute reads Statement A via `K1QbiInputs`, groups via :14882, carryforwards via the seed, patron via `CooperativePatron`.
`hadQualifiedBusinessIncomeInputs` / `has...Carryforward` yes/no: not read by compute (UI gates only) - not dead (they drive the screen), no delete.

Help vs IRS: A2 (empty help). `statementA` "Wages, UBIA and the specified-service answer matter only above [threshold]" - matches i8995 ("these limits
won't apply until your income, before the QBI deduction, is more than the threshold"). `aggregation` - matches i8995 / 8995-A Schedule B (50%
common ownership, same tax year, no SSTB, two of three factors). `patron` - 9% / 50% wages (8995-A Schedule D) correct.

## C. Owner questions

**Q1. Hide K-1 wages / UBIA / service-business questions when taxable income is clearly below the threshold?**
- IRS: i8995 (2026): "these limits won't apply until your income, before the QBI deduction, is more than the threshold. If your income is more
  than the threshold, you must use Form 8995-A." SSTB: "all or a part of the SSTB may be a qualified trade or business if your taxable income is at
  or below the threshold or within the phase-in range". Form 8995 (used at or below) has no wage / UBIA / SSTB line.
- TurboTax: K-1 double-check "Does your K-1 have a code {Z} in Box {20}? ... If you received a Statement A for QBI Reporting info ..." (fdi-tps-qbidoublecheck*); wage/UBIA detail sits with the K-1 / business, not found gated by income in the studies.
- H&R Block: K-1 interview "Tell us about your Statement A. QBI income items ... W-2 wages, UBIA of qualified property, Section 199A dividends" (K1Wks) - asked with the K-1.
- Verdict: **SETTLED BY IRS TEXT - YES, hide below the threshold** (with a margin: show when the last calculation's taxable income before QBI is
  above 90% of the threshold or unknown; compute keeps a flag when it ends up above and they are blank - `anyFromCodeRow` exists). Example: single,
  $90,000 - only the K-1 QBI box matters (and only when the K-1 has no code amount).

**Q2. Hide the screen (or reduce it to one sentence) when there is no business, K-1 or REIT income?**
- IRS: Form 8995 "if: You have QBI, qualified REIT dividends, or qualified PTP income or loss" - nothing to file otherwise.
- TurboTax / H&R Block: no stand-alone QBI screen found - QBI questions live inside each business / K-1 flow; TurboTax's carryover screen fdi3488a
  shows only when carryovers exist.
- Verdict: **IRS SILENT on screens, BOTH COMPETITORS AGREE - YES.** Production already lists it only for a situation tick, a K-1 or saved answers
  (`screen-relevance.ts`); add the one-sentence empty state with "I have something to add". No field change.

**Q3. Carryforward entry only on "Amounts carried over"?** That screen is a signpost (`carryover-rows.ts:145` `qbi-loss` -> "where: Business
income deduction (20%)") - entry already lives HERE. TurboTax: "Here are your QBI and PTP loss carryovers from your {2025} return ... Make any necessary
corrections" (fdi3488a). Verdict: **COMPETITORS (TurboTax) - show the imported amount with "change"; ask only with no 2025 return here.** No field change.

**Q4. Aggregation free text -> "combine these businesses" picker?** IRS: 8995-A Schedule B lists aggregations by group; no UI rule. TurboTax: "Should
{business} be treated as part of a combined business? ... This business is part of the following activity:" (a pick list, fdi856825015*). H&R Block:
"Do your statements show any of your businesses as aggregated?" then refers to a tax pro (K1Wks). Verdict: **IRS SILENT, COMPETITORS DIFFER - DO
the picker** (TurboTax pattern) because it stores the SAME `groupLabel` text (no field change): "Combine with: [none / <other business> ...]"; on a
joint return list both spouses' businesses (compute already matches labels across both copies). Only above the threshold (Q1).

## D. Build list

| Item | Decision |
|---|---|
| A1 Statement A wages/UBIA/SSTB used with a code-row QBI + unit test | DO |
| A2 help keys (or rename map keys) + component test that every help icon has text | DO |
| A8 patron message names "Business income deduction (20%)"; A9 no-EIN note; A11 yaml line; A12 CSS/aria | DO |
| Q1 threshold-aware K-1 questions; Q4 picker; Q3 imported carryforward shown | DO |
| Empty state + result line "Your business income deduction: $x" from the last calculation ("Nothing else is needed") | DO |
| Manual amounts into a closed "Less common" block; allow a negative business amount (`min: null`) | DO (no field change) |
| Label rewrites (page table) with the full SSTB list | DO / ADAPT (SSTB list from i8995) |
| Remove the Form 8995 / 8995-A threshold sentence; show "Because your income is over $X, we need three more figures for each partnership or S corporation" only above | DO |
| Statement A collected with the K-1 statement | ADAPT: statement layouts are frozen and it would add saved fields to the K-1 - keep it here, link from the K-1's code Z/V/I row ("Enter its Statement A") |
| One page per joint return | SKIP for now (each spouse's sources differ; compute already merges; not asked by the IRS) - suggestion only |
| Standard: explicit empty state; threshold-gated questions with margin; figure from a statement attachment collected with it (when layout allows) | suggestions for the standard |

Competitors do better: TurboTax shows the imported carryover with corrections and asks aggregation with a pick list; H&R Block asks Statement A as
part of the K-1 interview.

Tests pinning today: e2e `qbi-deduction-screen.spec.ts`, `line13a-qbi-deduction.spec.ts`, `mfs-spouse-qbi-deduction.spec.ts`,
`qbi-8995a-carryforward-and-integrity.spec.ts`, `qbi-loss-carryforward-bridge.spec.ts`, `qbi-loss-carryforward-no-income-year.spec.ts`,
`qbi-reit-ptp-carryforward-bridge.spec.ts`, `qbi-negative-netting.spec.ts`, `qbi-farm-aggregation.spec.ts`, `qbi-k1-partner-se-deduction.spec.ts`,
`stage2i-qbi-k1-loss-netting.spec.ts`, `qbi-schedule-c-ubia.spec.ts`, `open-questions-b70-farm-qbi-w2-wages.spec.ts` (and the other qbi-* specs);
UI `form-qbi-deduction.component.spec.ts`; backend tests on `K1QbiInputs`, `QbiMinimumDeduction`, `CooperativePatron` (grep under src/test).

## E. Not verified
- A1 against an existing unit test that might pin the current behaviour (grep `K1QbiInputs` tests before changing).
- Form 8995-A 2026 draft line numbers (only Form 8995 read closely).
- Rendered Businesses / patron sections (read from code).
