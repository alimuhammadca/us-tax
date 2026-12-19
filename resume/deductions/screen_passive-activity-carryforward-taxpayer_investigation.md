# Losses from a business you own part of but do not run, Form 8582 (`passive-activity-carryforward-taxpayer`) - read-only investigation (2026-12-19)

Sources: review page `taxpayer__passive-activity-carryforward-taxpayer.md` (titled with the old name "Suspended passive losses"); UI
`forms/form-passive-activity-carryforward.component.ts` (708 lines), `data/passive-losses-help.ts` (163), `data/carryover-rows.ts:95-111`,
`utils/screen-relevance.ts:119-184`, `data/tax-scenarios.ts:212,353-357`, `shell/screen-names.data.ts:146-147`; backend `K1Disposition.java`,
`K1ParticipationBlank.java`, `K1NonpassiveAtRisk.java`, `K1AtRiskPerK1.java`, `PassiveCarryforwardPriorYearResource.java`,
`TaxReturnComputeService` 4300-4335 (per-K-1 prior-year seed), `personal/PassiveActivityCarryforwardMapper.java`; yaml
`yamls/8582-passive-activity-carryforward-taxpayer.yaml` (no spouse yaml). IRS: **Instructions for Form 8582 (2026) - IRS draft** (on disk,
`docs/books/2026/i8582.pdf`); Instructions for Form 6198 and the K-1 partner/shareholder instructions as quoted in the backend comments (not re-read).
Spouse copy `passive-activity-carryforward-spouse`: same component, questions say "your spouse", reads the spouse's own K-1s (by SSN). Section
titles now switch ("Your spouse's basis ...") - the page finding is ALREADY FIXED for titles; the label "(your basis at the end of last year)"
still says "your" on the spouse copy. Both copies are read on a joint return (MFS: own only). No dependent copy.

## A. Possible defects

| # | Item | Verdict | Evidence / example |
|---|---|---|---|
| A1 | **Final K-1 with a BLANK "materially participated" answer never gets the disposition question, so its suspended losses are never released** | **REAL (figure)** | UI `loadPartnerships` :~500 `if (e['headerFinalK1'] !== true \|\| e['materiallyParticipatedInActivity'] !== false ...) continue;` - asks only on an explicit No. Compute treats a blank as PASSIVE (`K1ParticipationBlank.passive`, owner option a 2026-11-27) and `K1Disposition.disposed` needs a Yes answer. Example: final partnership K-1, participation left blank (blocking flag overridden), $6,000 carried loss, sold to a stranger for cash: IRS (i8582: losses are allowed "when you sell or exchange your entire interest in the activity in a fully taxable transaction to an unrelated party") -> $6,000 allowed in 2026; app: question never shown, $6,000 stays suspended. Fix: use `!== true` (as the SE row already does). |
| A2 | **At-risk question and help say "passive" but the answer also limits NONPASSIVE K-1 losses** | **REAL (figure via wording)** | `atRiskQuestion` "Is any of your investment in a passive K-1 activity not at risk?"; help `someK1InvestmentNotAtRisk` "Answer Yes if some of your investment in another passive K-1 activity is not at risk". Compute since 2026-12-13 (`K1NonpassiveAtRisk`, N-36 item 10) applies the rows to nonpassive K-1s too. Example: S corporation owner who works in it, box 1 loss $20,000, only $5,000 at risk (rest a nonrecourse loan): reads "passive", answers No -> $20,000 deducted; right: $5,000, $15,000 carried (Form 6198). |
| A3 | **Screen name (and sidebar) say "a business you ... do not run", but the screen also holds basis and at-risk amounts for businesses you DO run** | **REAL (sidebar name)** | Basis rows (`PartnershipBasisRoll`, `SCorpBasisLimit`) and at-risk rows (`K1NonpassiveAtRisk`) apply to every K-1. An active partner with a loss over basis has no reason to open this item. Names table entry `screen-names.data.ts:146-147` and `carryover-rows.ts:102,106` `where:`. Needs a names.json + gen.py change (owner). |
| A4 | Listed for people with no Schedule K-1 (situations `rental-property`, `farm-rental`), but direct rentals keep their carryover on their own screens (subtitle says so) | REAL (relevance) | `screen-relevance.ts:119,123`. A Schedule K-1 (Form 1041) does NOT list it (:184 maps to `income-adjustments-taxpayer` only) though the screen handles 1041 carryovers and dispositions. Fix: drop from the two situations, add to `schedule-k1-1041`. |
| A5 | "K-1 rental real estate" yes/no shown always, one answer for all K-1s | REAL (relevance); per-K-1 = NEEDS OWNER | `#sec-box2` unconditional; compute reads one `k1RentalActiveParticipation`. Hide when no K-1 has a box 2 amount (no field change). Per-K-1 answer would be a new saved field (Q3). |
| A6 | "Add partnership" / "Add S corporation" shown with nothing to pick (empty select) | REAL | :262, :293 always rendered; select options empty. Hide the button when `partnerships` / `sCorporations` is empty. |
| A7 | Last year's per-K-1 passive loss is imported by compute but not shown | REAL (visibility) | Compute seeds blank K-1 rows from last year's Form 8582 split (`PassiveCarryforwardByActivity.seed` / `K1PerActivity` :4320-4330); the prior-year endpoint returns only `k1AtRisk` (`PassiveCarryforwardPriorYearResource`), so the boxes look empty while an amount is used. Only the at-risk carry is shown (`priorAtRisk`). Needs the endpoint to return the per-K-1 passive rows too (read-only, no saved field). |
| A8 | Gate Yes with no K-1: note only | PARTLY FIXED | Note now links to all three K-1 statement screens (:121-127). Still a dead end; with A4 the screen is rarely reached without a K-1. Hide the gate's Yes path when no K-1: ADAPT. |
| A9 | Spouse copy: label "Basis at the start of the year (your basis at the end of last year)" | REAL (wording) | :238 literal "your". Titles fixed. |
| A10 | yaml incomplete | REAL (doc) | yaml lacks `k1Dispositions` (k1Key, k1Name, fullyTaxableDisposition), `k1PassiveSeElections` (k1Key, k1Name, treatSeDeductionAsPassive), partnership `heldOneYearOrLess`, S corporation `corporationName`; no spouse yaml. Lines to add under a `dispositions` section: `- name: k1Dispositions` / `multiplicity: multiple` / fields `{ name: k1Key, type: text, readOnly: true }`, `{ name: k1Name, type: text, readOnly: true }`, `{ name: fullyTaxableDisposition, type: boolean }`; same shape for `k1PassiveSeElections` with `treatSeDeductionAsPassive`. |
| A11 | Help icon inside two section titles and again on the first field; Clear on single-question sections; nested row-card in section; yes/no `label for` points at a div (aria) | REAL (consistency / S10, S21, S17; aria parked outstanding.md 1750 (f)) | :220-222, :240-241, :299-316. |
| A12 | Old single at-risk amount note (`k1AmountAtRisk`) | NOT REAL | Legacy saved value is shown and removed on save of a per-K-1 row (O7, V745) - deliberate migration path. |
| A13 | One at-risk total for all activities (page question) | ALREADY FIXED | O7 (V745): one box per K-1 (`k1AtRiskAmounts`). |

## B. Not checked on the page (now read from code)

K-1-on-file state: one carried-loss box per K-1 (label = K-1 name; a saved row whose K-1 is gone shows "(no Schedule K-1 this year)" so a value is never lost); per-K-1 at-risk boxes; per-partnership prior at-risk loss with last year's figure shown read-only (1B-22); disposition section for final passive K-1s (A1); SE section for passive non-PTP partnerships with box 14 code A; basis cards pick the K-1 by EIN.
`missingAnswers` (save-partial warnings) asks for the gate, carried amounts, at-risk amount, dispositions, partnership / corporation picks - no
required marks shown; nothing on the screen is blocking at compute except via K-1 flags (participation blank) - consistent with the required rule.

Yaml vs payload vs columns: KEYS (4) + arrays `k1Carryovers`, `k1AtRiskAmounts`, `k1Dispositions`, `k1PassiveSeElections`,
`partnershipBasisEntries`, `sCorpBasisEntries` - mapper stores the scalar gate and the arrays as JSON rows; A10 for the yaml gaps. No dead fields
found: `hasPassiveActivityCarryforward` only reveals the boxes (compute reads the rows), same pattern as QBI.

Help vs IRS: A2 (stale "passive"). `k1RentalActiveParticipation` matches i8582 (10% test, limited partners not active participants, $25,000
allowance phased out $100,000-$150,000). `hasPassiveActivityCarryforward` - "material participation" definition fine. Passive losses carry forward
with no time limit (help does not suggest expiry - OK).

## C. Owner questions

**Q1. Hide the screen when no Schedule K-1 is on file?** IRS: silent on screens; i8582 is needed only with a passive activity. TurboTax: carried
losses, at-risk and basis are inside each K-1 ("Other Situations ... I have passive activity losses carried over from last year. ... All of my
investment in this activity is at risk. ... I have at-risk losses carrying over", fdi3215; "Shown below are the passive loss carryovers for
{TITLENAME}, which transferred from your {value} return", fdi3216). H&R Block: inside the K-1 ("previous year losses from this S corporation that
you weren't allowed to take because of the passive loss rules? Yes No", K1Wks). Verdict: **BOTH COMPETITORS AGREE - YES** (A4 fix; keep a saved
row visible if one exists). No field change.

**Q2. Show last year's carried passive loss and basis filled in?** TurboTax fdi3216 shows the transferred carryovers for correction. Compute
already imports the passive split (A7) and the ending basis (#76 `beginningBasis` carry). Verdict: **COMPETITORS AGREE - YES, show read-only
"from your 2025 return - change"** (endpoint addition, no saved field).

**Q3. Ask active participation per K-1 instead of once?** IRS: active participation is per activity (i8582: "less than 10% (by value) of all
interests in the activity"; "Limited partners are not" active participants). H&R Block: per K-1 "Check the box that applies to you: Actively
participated / Did not actively participate" (K1Wks). TurboTax: per K-1 (not found as a single question). Verdict: **SETTLED BY IRS TEXT +
COMPETITORS AGREE - per K-1, NEEDS OWNER (new saved field `activeParticipation` in a per-K-1 row, migration of the one answer)**. Example: a
limited-partner K-1 (not active) and a general-partner K-1 (active) both with box 2 losses - one answer is wrong for one of them.

**Q4. One card per K-1 (rebuild)?** Both competitors organise these questions per K-1 inside the K-1 interview. Our K-1 statement layouts are
frozen, so: **ADAPT - one card per K-1 on THIS screen** (title = K-1 name; carried loss, at-risk, basis, disposition, SE answer inside), same saved
keys (rows already keyed by k1Key / EIN). No field change except Q3.

**Q5. SE tax question decided from the K-1?** It follows from passive status (box 14 code A on a passive partnership); i8582 / Schedule SE
instructions let the half-SE-tax deduction be treated as passive only by the taxpayer's choice per Regs. 1.469-2(c)... not verified (E).
Verdict: **OPEN - keep the question, move under "Less common" in the K-1 card.**

**Q6. Rename?** See A3. Recommendation: names table "Partnership and S corporation losses: carryovers and limits" (2nd line "Forms 8582, 6198,
7203"); the page's "Schedule K-1 losses and limits" is fine too. **OPEN (owner names) - sidebar change.**

## D. Build list

| Item | Decision |
|---|---|
| A1 disposition shown for blank participation + unit/e2e pin | DO |
| A2 at-risk question/help without "passive" ("Is any of your money in a business on a Schedule K-1 not at risk?") | DO |
| A4 relevance (drop rental/farm-rental situations, add K-1 1041) | DO |
| A5 hide box 2 question without a box 2 amount; A6 hide Add buttons; A8 hide dead-end; A9 "your" | DO |
| A7 + Q2 show imported carried loss per K-1 | DO (endpoint + read-only note) |
| A10 yaml; A11 CSS/aria | DO |
| Q4 one card per K-1 | ADAPT |
| Q3 per-K-1 active participation | NEEDS OWNER (new saved field) |
| A3 / Q6 rename in names.json + gen.py | NEEDS OWNER (sidebar) |
| Per-K-1 result line after compute ("Loss used in 2026 $X, carried to 2027 $Y") | DO if the compute output already has it per K-1 (K1PerActivity) - verify (E) |
| Move the screen into Incomes next to K-1 statements | SKIP for now (sidebar move; owner) |

Competitors do better: both keep these questions inside each K-1 and show last year's transferred carryovers for correction; H&R Block asks
active participation per K-1 with the disposition "to an unrelated person in a fully taxable transaction" checkbox per box.

Tests pinning today: e2e `suspended-passive-losses-screen.spec.ts`, `passive-loss-by-activity-bridge.spec.ts`, `passive-credit-carry-bridge.spec.ts`
(+ other passive/K-1 at-risk specs); UI `form-passive-activity-carryforward.component.spec.ts`, `...at-risk.spec.ts`, `...titles.spec.ts`; backend
tests on `K1Disposition`, `K1NonpassiveAtRisk`, `K1AtRiskPerK1`.

## E. Not verified
- A1 against existing tests (a spec may pin "explicit No only"); the review recorded the state without K-1s only.
- Q5 regulation text; Form 6198 / K-1 instructions re-read for 2026.
- Whether per-K-1 allowed / carried amounts are available in the compute output for a result line.
