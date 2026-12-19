# Home energy credits, Form 5695 (`energy-credit-taxpayer`) - read-only investigation (2026-12-19)

Sources: review page `taxpayer__energy-credit-taxpayer.md`; `us-tax-ui/src/app/forms/form-energy-credit.component.ts` (802 lines; 2026 body
:88-109, ~300 hidden 2025 lines behind `costsEarnCredit = TAX_YEAR < 2026` :129 of the class), `data/energy-credit-help.ts`,
`data/carryover-rows.ts:208-216`, `data/tax-scenarios.ts:335-340`; backend `EnergyCreditInputs.java`, `TaxReturnComputeService.java`
:2565-2567 (bridge), :35424-35600 (`computeForm5695List`, `finalizeForm5695`, `computeForm5695Line2Limit`), `PriorYearCarryoverRows.java:82`;
yaml `yamls/5695-energy-credit-{taxpayer,spouse}.yaml`.
IRS: **2026 Form 5695 (draft, "Created 4/1/26")** `docs/IRS-Forms/2026/f5695.pdf`; **2026 Instructions for Form 5695 (draft, Aug 27 2026)**
`docs/books/2026/i5695.pdf`. TurboTax `static/screens.jsonl` fdi8255, fdi7336; H&R Block `F5695KB.cxml`.

## 2026 law (IRS text)
- i5695 2026 What's New: "You can't claim residential clean energy credits for expenditures made after December 31, 2025. You can't claim
  energy efficient home improvement credits for expenditures or property placed in service after December 31, 2025."
- Purpose: "Use Form 5695 to take any residential clean energy credit carryforward from 2025 or to carry the unused portion ... to 2027."
  Caution: "You may claim only a carryforward of any unused residential clean energy credit (which is shown on your prior-year Form 5695, line 16)."
- 2026 form = 4 lines: 1 carryforward (2025 line 16); 2 limit worksheet; 3 smaller of 1/2 -> **Schedule 3 line 5a**; 4 carryforward to 2027.
  "File this form even if you can't use any of your credit in 2026."
- Meaning for the screen: one amount. The energy efficient home improvement credit (old Part II) never carried forward - nothing of it is left.
  2026 is the app's first filing year, so the bridge (2025 out_form_5695 line 4 -> line 1, `EnergyCreditInputs.priorYearCarryforward`)
  **cannot fire this season**; every user types the amount.

Compute checked: `computeForm5695List` (one form per return; MFJ line 1 = taxpayer `line12PriorYearCarryforward` + spouse
`spouseLine12PriorYearCarryforward`, `EnergyCreditInputs.line1`); worksheet subtracts exactly the 11 Schedule 3 items + line 19 (reserved CLW-B
line 14) the 2026 worksheet lists; line 3 = min, line 4 = 1 - 3; form made whenever line 1 > 0. Matches i5695 2026. Example: line 1 $2,500,
line 18 $4,000, CTC $3,000, nothing else -> line 2 $1,000, line 3 $1,000 (Sch 3 line 5a), line 4 $1,500 to 2027.

Spouse copy `energy-credit-spouse` (same component, `spouse`-prefixed amount, gate `spouseHasEnergyCreditInputs`): subtitle "...that isn't on
the Family Head's screen... On a joint return it goes on the same Form 5695 ..., line 1"; on MFJ it ALSO shows "Did your spouse live in a
different main home from {name}?" (:94-96). The review page's "E2E's screen" is ALREADY FIXED (R192, `otherName` :186-188 = "the Family Head").

## A. Possible defects

| # | Item | Verdict | Evidence |
|---|---|---|---|
| A1 | "Ended" warning shown only after a Yes to the carryover | REAL | `#energyCreditsEnded` `*ngIf="on && !costsEarnCredit"` component :102. The subtitle says it once already (help.ts `energyCreditSubtitle`). Fix: one notice above the question, for everyone; drop the amber repeat. e2e `energy-credit-screen.spec.ts:63-64,114` pins the paragraph. |
| A2 | Help promises the import "If last year's return was done here, it is brought in for you when this box is blank" | REAL | help.ts `carryforward`; first filing year - the bridge cannot fire for any 2026 return; and when it does (2027) the value is never shown on screen (outstanding N-15 "not done"). Same finding as the D.C. homebuyer report A4. |
| A3 | Spouse copy (MFJ) asks "Did your spouse live in a different main home from {name}?" in 2026 | REAL (new) | component :94-96 not gated by `costsEarnCredit`; saved (`normalizeForSave` keeps it on MFJ :434); **no backend reader** (grep `spouseSeparateMainHomeForPartII` in src/main/java: none besides entity/mapper). It was a 2025 Part II rule. e2e `energy-credit-screen.spec.ts:113` pins the defect. |
| A4 | Sidebar / title "Home energy credits" in a year with no new credit | REAL | `screen-names.data.ts:142-143`; names.json:545. Production lists it only when the situation `energy-improvements` ("I have a home solar or clean energy credit left over from 2025") is ticked or the screen holds answers (screen-relevance + tax-scenarios :335) - relevance part ALREADY FIXED; the name is not. |
| A5 | Separate spouse screen for a second amount on a joint return | REAL (checklist rule) | screen-review-checklist.md:785 "A question the return has one box for: asked once on a joint return, on the Family Head's tab ... the spouse's copy is a pointer". Form 5695 has one line 1. Real case: spouses who filed separately (or were unmarried) in 2025, joint in 2026 - their two line 16s add. |
| A6 | Untouched Save says "Still to answer: the first question" | ALREADY FIXED | R193 :372-378 now "whether you have a credit carried over from 2025". Optional gate: per N-9 / required rule it should not be listed at all (blank does not stop the return) - ADAPT to the N-9 decision. |
| A7 | Gate wording uses the statute's name + form line ("residential clean energy credit ... (your 2025 Form 5695 line 16)") | REAL (wording) | component :204. |
| A8 | Box title "Home energy credits" repeats page title; Clear pill on one yes/no | REAL (S10) | :88-92. |
| A9 | Yes/No gate before one amount | REAL (UX) | an amount > 0 is the answer; compute needs `claimsEnergyCreditOnReturn` = Yes (:35439) - keep the column, set it from the amount (as the spouse copy already does :299-301, :413). |
| A10 | Help `claimsEnergyCreditOnReturn` describes the two 2025 credits at length (QMID-era costs, 80% business-use rule, basis reduction) | REAL (help) | irrelevant to a 2026 carryforward; cut to two sentences (see B3). |
| A11 | ~60 hidden 2025 inputs still saved/cleared and in the yaml/entity | REAL (dead code / dead columns) | owner 2026-12-03 "2026 returns only, no 2025 rules kept"; P.L. 119-21 ended both credits permanently (no restore date in i5695). Template removal = UI only; dropping columns = **field delete -> NEEDS OWNER**. |
| A12 | Stale entity comment "Residential Energy Credits" | REAL (comment) | outstanding N-19 (h) `entity/OutForm5695.java:9` - already listed. |

## B. Not checked items

- **Import implemented end to end?** Yes in compute only: `seedCarryforward` (in memory, never written) fills a blank line 1 and sets the gate
  Yes unless answered No. The screen never reads it (A2). In 2026 it never fires.
- **yaml vs payload vs columns vs compute (2026 path):**

| yaml / payload key | Shown 2026 | Saved | Compute reads |
|---|---|---|---|
| `claimsEnergyCreditOnReturn` (tp gate) | yes | yes | yes :35439 |
| `spouseHasEnergyCreditInputs` (sp gate) | yes (spouse) | yes | yes :35440 |
| `line12PriorYearCarryforward` / `spouseLine12PriorYearCarryforward` | yes | yes | yes `EnergyCreditInputs.line1` |
| `spouseSeparateMainHomeForPartII` | yes (spouse, MFJ) | yes | **no** (A3) |
| `claimsResidentialCleanEnergyCredit`, `claimsEnergyEfficientHomeImprovementCredit`, all Part I/II costs, addresses, QMIDs, joint totals | no | cleared to null when the gate is No; otherwise sent back as loaded | no (2026 has no Part I/II lines) |
| `confirmAllEnergySupportUploaded` | no | forced null :416 | no |

  yaml 2026 notes match the screen (line 32 / 109-114). No mismatch on the 2026 path except A3.
- **Help vs IRS:**
  - `carryforward`: "If last year's return was done here, it is brought in for you when this box is blank" - not true in 2026 (A2).
  - `claimsEnergyCreditOnReturn`: "Neither credit can be taken for expenditures made after December 31, 2025" - IRS: home improvement credit
    ends for "expenditures **or property placed in service** after December 31, 2025". Add "or property placed in service".
  - `spouseHasEnergyCreditInputs`: "Add here only what your spouse paid ..." / "a separate Part II is attached for your spouse's home" - 2025
    text, wrong for 2026 (nothing paid counts, no Part II). Rewrite for the carryover.
  - `spouseCarryforward`: correct (line 16 of 2025 form; MFJ both on line 1; nonrefundable; unused carries again).
  - carryover-rows `energy`: correct ("could only bring your tax to zero; the unused part carries forward"; example $7,500 credit / $5,000 tax -> $2,500).

## C. Owner questions

1. **Rename the item ("Solar credit left over from 2025") / move to Prior-year carryovers?**
   IRS: 2026 form title "Carryforward of Residential Energy Credit"; only the 2025 line 16 carryforward. TurboTax fdi8255 "Do You Have a Home
   Energy Credit to Carryforward?" - "Not sure? Check last year's return and see if there's an amount on Form 5695, line 16." H&R Block F5695KB:
   "Carryover Amount from your 2024 Form 5695 - Tell us the amount (if any) from line 16 of your 2024 form 5695". Both keep the box on the
   energy-credit topic. Later owner rules: names are year-free (so not "...from 2025"); N-27 (3) nothing typed on "Amounts carried over from last
   year" - it shows the amount and links here (already: carryover-rows :208). **Verdict: SETTLED BY OWNER RULES + COMPETITORS AGREE** - keep the
   box here; rename to **"Home clean energy credit (carried over)"** (matches "Older electric vehicle credit (carried over)" and "D.C. first-time
   homebuyer credit (carried over)"; covers wind/geothermal/battery/fuel cell, not just solar). Edit names.json :545 + gen.py.
2. **Show the carryover as a fact when last year's return was done here?** IRS silent. H&R Block: "If you used our software last year ... click
   Edit to confirm the amount of your carryforward"; TurboTax fdi8255 shows an entered field with a transferred value (`{value}`).
   **Verdict: COMPETITORS AGREE** - show "From your 2025 return: $X" with Change once a prior return exists (needs a backend read, N-15). For
   2026 nothing to show; just fix the help sentence (A2). No new saved field.
3. **Separate spouse screen on a joint return?** IRS: one Form 5695 per return, one line 1. TurboTax / H&R Block: one amount, no spouse split
   (fdi8255; F5695KB). **Verdict: SETTLED BY IRS TEXT + COMPETITORS AGREE + checklist :785** - joint return: one box on the Family Head screen
   labelled "your and your spouse's unused credit from 2025, added together" (help: "If you filed separate 2025 returns, add both line 16
   amounts"); spouse copy becomes the pointer (listed only if it holds old answers, shows them, Clear all), real only on separate returns.
   Example: Ann $1,200 + Ben $800 from separate 2025 returns -> one box $2,000. Edge: the MFJ compute already adds `spouseLine12...` - keep
   that until the pointer is cleared, so no figure changes.

## D. Build list

| # | Item | Call |
|---|---|---|
| 1 | Notice above the gate for everyone: "The credits for solar and other clean energy, and for energy-saving home improvements, ended for anything paid for after 2025. Nothing you paid for in 2026 earns a credit. Only a clean energy credit you could not use in full on your 2025 return can still be used." Drop `#energyCreditsEnded` and shorten the subtitle (no repeat). | DO (A1) |
| 2 | Gate: "Do you have a home clean energy credit (solar, wind, geothermal, battery or fuel cell) that you could not use in full on your 2025 return?"; amount label "Unused credit from 2025"; help "Line 16 of your 2025 Form 5695 (Residential Energy Credits)." | DO (A7; S14) |
| 3 | Drop the gate: amount only; gate column set Yes from amount > 0, No from blank/0 (as the spouse copy) | ADAPT - S62 pattern; keep the column (no field delete) |
| 4 | Hide `spouseSeparateMainHomeForPartII` in 2026 (gate it by `costsEarnCredit`) and clear it on save | DO (A3); re-pin e2e :113 |
| 5 | Help `carryforward`: drop the import sentence; `spouseHasEnergyCreditInputs` rewritten for the carryover; `claimsEnergyCreditOnReturn` cut to the 2026 rule with "or property placed in service" | DO (A2, A10, B) |
| 6 | Rename sidebar/title "Home clean energy credit (carried over)" (names.json + gen.py) | DO - year-free rule (A4, C1) |
| 7 | Remove box title + Clear pill | DO (A8) |
| 8 | One box on a joint return; spouse copy -> pointer on MFJ | DO per checklist :785 (C3) - shell pointer list `ASKED_ON_FAMILY_HEAD_TAB_WHEN_JOINT` |
| 9 | After compute: "Used this year: $X. Carried to 2027: $Y." | DO (reads out_form_5695 lines 3/4 - existing pattern?) or SKIP if no result line exists on sibling screens |
| 10 | Show imported value with Change | NEEDS backend read; no 2026 effect - park (N-15) |
| 11 | Remove ~300 hidden 2025 template lines + helpers (`utils/energy-credit-screen.ts`, JOINT_LINES, lists) | DO (UI-only; normalizeForSave must still clear old saved keys) |
| 12 | Drop ~60 dead columns (Part I/II costs, addresses, QMIDs, `spouseSeparateMainHomeForPartII`) | NEEDS OWNER (field delete; "not in production" rule allows outright drop) |
| 13 | Untouched Save: no "Still to answer" for an optional gate | ADAPT to N-9 decision |
| 14 | Standard: "ended credit" rule (name + first line say what is left); imported value always shown with source; a warning never repeats the subtitle | DO (standard) |

Competitors do better: both say where to find the number ("Form 5695, line 16") right at the question and show a transferred amount.
Tests pinning today: e2e `energy-credit-screen.spec.ts` (:53-66 labels/subtitle/`#energyCreditsEnded`, :108-116 spouse incl. the separate-home
question), `form5695-carryforward-bridge.spec.ts`, `line5695-energy-credit.spec.ts`, `mfs-spouse-energy-credit.spec.ts`,
`ctc-credit-limit-worksheet-a-energy.spec.ts`; UI `form-energy-credit.component.spec.ts` (4 tests, :50 names the Family Head screen),
`utils/energy-credit-screen.spec.ts`; Java `EnergyCreditsScreenReviewTest`, `Ty2026BackendFixesTest`, `TaxReturnComputeServiceTest`.

## E. Not verified
Nothing run. 2026 Form 5695 + i5695 are IRS drafts (re-check when final). Schedule 3 2026 line 5a not re-read here. MFS spouse leg
(MfsFormScoper un-prefixing) taken from the code comment. Whether a result line ("used / carried") exists on sibling carryover screens not checked.
