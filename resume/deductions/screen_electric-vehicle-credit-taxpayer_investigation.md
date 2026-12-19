# Older electric vehicle credit (carried over), Form 8834 (`electric-vehicle-credit-taxpayer`) - read-only investigation (2026-12-19)

Sources: review page `taxpayer__electric-vehicle-credit-taxpayer.md`; `us-tax-ui/src/app/forms/form-electric-vehicle-credit.component.ts` (235 lines),
`data/electric-vehicle-credit-help.ts`, `utils/screen-relevance.ts:124`, `data/tax-scenarios.ts:354-358, 632-636`; backend
`TaxReturnComputeService.java` :7395-7410 (Form 6251 trigger), :8049-8056 (release), :37638-37700 (`computeForm8834`), `Form8834Release.java`,
`multireturn/MfsFormScoper.java:1261`; yaml `8834-electric-vehicle-credit-*.yaml`.
IRS: **Form 8834 (Rev. October 2024)** with its instructions on page 2, `docs/IRS-Forms/2026/f8834.pdf` (continuous use: "Use this October 2024
revision ... for tax years beginning in 2024 or later until a later revision is issued"); **Instructions for Form 8582-CR (Rev. December 2025)**
`docs/books/2026/i8582cr.pdf`; **2026 Instructions for Form 6251** `docs/books/2026/i6251.pdf`; 2026 Schedule 3 (line 6i). TurboTax 2024 and H&R Block
2025: **no Form 8834** (TurboTax static screens: no match; HRB: no screen, outstanding "H&R Block 2025 has no Form 8834, 8911 or 8912").

## 2026 law (IRS text)
- Form 8834 notes: "Use this form to claim qualified electric vehicle passive activity credits from prior years (allowed on Form 8582-CR ... for the
  current year). The qualified electric vehicle credit was available for certain vehicles placed in service before 2007. Claim the credit for certain
  clean vehicles placed in service after 2022 on Form 8936." P.L. 119-21 does not touch it; 2026 Schedule 3 still has "6i Qualified electric vehicle
  credit. Attach Form 8834". So the screen **still applies in 2026**, unchanged.
- Line 1 = credit allowed this year on Form 8582-CR; line 7 = smaller of line 1 and the tax limit (regular tax - FTC - certain credits - TMT); "If you
  can't use part of the credit because of the tax liability limit, the unused credit is lost." (The part Form 8582-CR does not allow keeps carrying as a
  passive credit - i8582cr: "Form 8834 ... See the Instructions for Form 8834 for the amount to enter in column (a) of Worksheet 1 or 4".)
- i6251 2026 Who Must File 3: "You claim the qualified electric vehicle credit (Form 8834), the personal-use part of the alternative fuel vehicle
  refueling property credit (Form 8911), or the credit for prior year minimum tax (Form 8801)" -> attach Form 6251.
- First filing year: no carryover bridge exists for this credit (the typed "credit not allowed last year" is the only input; the "carries to next year"
  part is a message only, `Form8834Release` flag) - nothing can be filled this season.

Since the review (ALREADY FIXED): sidebar / title "Older electric vehicle credit (carried over)" (`screen-names.data.ts:162-163`); the redirect line
"A vehicle placed in service after 2022 goes on Electric and clean vehicle credit" is now always shown (`#newerVehicleNote` :55-58, no `*ngIf`);
the either/or precedence is stated in help ("It is used in place of the release worked out from the credit carried from last year") and in compute
(`Form8834Release.withRelease`: "A typed released amount still wins").

Spouse copy `electric-vehicle-credit-spouse`: same component; keys `spouseHasElectricVehicleCreditInputs`, `spouseQevPriorYearUnallowedCreditContribution`,
`spouseReleasedQevPassiveActivityCreditContribution`; subtitle adds "Enter your spouse's released credit here."

## A. Possible defects

| # | Item | Verdict | Evidence / example |
|---|---|---|---|
| A1 | **Joint return, only the spouse has the credit -> $0.** `computeForm8834` returns null unless the Family Head copy's `claimsElectricVehicleCredit` is Yes (:37647); `Form8834Release.withRelease` likewise returns early (:withRelease first line). The spouse's own gate and amounts are read only as an add-on. | REAL (figure) | MFJ; spouse screen: Yes, credit not allowed last year $500; Family Head screen unanswered; tax on net passive income $800 -> Schedule 3 line 6i should be $500 (within the line 6 limit), app gives $0 and no Form 8834. Fix: claim = Family Head Yes OR (joint AND spouse Yes), in both places (alt-fuel and energy already test `taxpayerClaims || spouseClaims`). |
| A2 | **Form 6251 not attached when only the spouse claims on a joint return**: the trigger reads `claimsElectricVehicleCredit` / `claimsAltFuelCreditOnReturn` on the **spouse** copies (:7406-7408), but those copies save `spouseHasElectricVehicleCreditInputs` / `spouseHasAltFuelCreditInputs` - never true. | REAL (attachment) | i6251 Who Must File 3. For Form 8834 masked by A1; bites for Form 8911 today (spouse-only home charger on MFJ -> Form 8911 personal part claimed, Form 6251 not in the return). Also `priorMinTaxCreditSpouse` uses the taxpayer key (not checked which key the spouse copy saves - Form 8801 screen is another agent's). |
| A3 | Production listing: the `clean-vehicle` situation ("I installed a home electric vehicle charger ... or took delivery of a clean vehicle ...") lists this screen (`SITUATION_SCREENS['clean-vehicle']`, screen-relevance.ts:124) - exactly the 2026 car buyer the review says must NOT land here | REAL (relevance) | The holder of a pre-2007 passive credit is a passive-activity person: list it with `passive-loss-carryover` ("I have rental or passive losses I could not deduct in past years") instead, plus saved answers. |
| A4 | Gate built from form numbers: "Does Form 8582-CR allow you a qualified electric vehicle passive activity credit for 2026?" | REAL (language) | :147. The app works out the release itself (V500) - the user cannot know the 8582-CR answer first. |
| A5 | Section title "Released credit"; Clear pill on one question | REAL (minor, S10) | :45-48. |
| A6 | Two amounts side by side joined by "Or:" | REAL (UX) | :62-81; precedence is defined (typed allowed amount wins) but only in help. Second box -> "I already worked out Form 8582-CR" link. |
| A7 | Both boxes can be filled with no message | NOT REAL as a figure defect (precedence defined) - add one line under the boxes when both hold amounts: "We use the allowed amount; the carried amount is ignored." |
| A8 | No result line (released / carried to next year) | REAL (S13) | the backend already writes it in flag `FORM_8834_RELEASED_FROM_CARRYOVER` (released, room, left) - show on screen. |
| A9 | Subtitle leads with jargon ("held back because it came from a passive activity and released in 2026 on Form 8582-CR") | REAL (language) | help.ts `electricVehicleSubtitle`. |
| A10 | Local CSS (`.radio-group`, `.radio-option` unused; own 3-col row) | REAL (consistency, minor) | styles :89-96. |

## B. Not checked items

- **States:** gate null -> one question + redirect; No -> same; Yes -> two amounts. Save clears both amounts unless Yes (`normalizeForSave`). "Still to
  answer" names "whether there is a released credit" / "the credit carried from last year".
- **yaml vs payload vs compute:** payload = gate + `releasedQevPassiveActivityCredit` + `qevPriorYearUnallowedCredit` (spouse: prefixed keys).
  Compute reads all three (taxpayer) and the spouse's prefixed released / carried amounts only on MFJ with the spouse gate Yes; MFS spouse via
  MfsFormScoper:1261 (un-prefixed). yaml `8834-electric-vehicle-credit-taxpayer.yaml` not compared line by line (V500 added the carried key - assumed
  present; not verified).
- **Help vs IRS:** `releasedQevPassiveActivityCredit`: "limited to the regular tax (Form 1040 line 16 plus Schedule 2 line 1z) less the foreign tax
  credit and most other nonrefundable credits, and less the tentative minimum tax. Any part over that limit is lost" - matches Form 8834 lines 2-7.
  `qevPriorYearUnallowedCredit`: "the smaller of it and the regular tax on the net passive income on Form 8582 line 3" - a simplification of Form
  8582-CR (shared with other passive credits - said in the same help). OK. `claimsElectricVehicleCredit`: matches the form notes. No wrong sentence found.

## C. Owner questions (review page)

1. **Leave the sidebar; reach it from Clean vehicle credit or a "carried over" page?** IRS: separate form, still current; nothing on placement.
   TurboTax / H&R Block: no Form 8834 at all (not supported). Owner rules since the review: production lists a screen only for a ticked situation or saved
   answers (2026-12-12); "Amounts carried over from last year" lists rows linking to owning screens (N-27) - this credit was left OUT of it on purpose,
   pending owner (outstanding, list grew to 29 rows: "Left out ... the electric vehicle credit not allowed by the passive rules (Form 8834)").
   **Verdict: IRS SILENT, competitors don't support - OPEN FOR THE OWNER (only the carryover-row part).** Recommend: (a) move the listing from the
   `clean-vehicle` situation to `passive-loss-carryover` (A3 - DO, it is a defect of the current rule); (b) add an "Amounts carried over from last year"
   row "Electric vehicle credit from before 2007 that the passive rules held back" -> this screen (owner to confirm, reverses the earlier "leave out").
   Sidebar name already non-colliding - no rename.
2. **Both amounts filled - which wins?** Code + help: the typed allowed amount wins (Form8834Release; help `releasedQevPassiveActivityCredit`). IRS: line 1
   is "allowed ... on Form 8582-CR" - the figured amount IS line 1, so a user's own Form 8582-CR result is the better figure. **SETTLED BY IRS TEXT (line 1
   = Form 8582-CR allowed amount) - keep the precedence; say it on screen (A7).**

## D. Build list

| # | Item | Call |
|---|---|---|
| 1 | Compute: Form 8834 claimed when Family Head Yes OR (joint AND spouse Yes), in `computeForm8834` and `Form8834Release.withRelease` | DO (A1) - unit test: spouse-only MFJ $500 carried, room $800 -> line 1 $500 |
| 2 | Form 6251 trigger: read the spouse copies' own keys (`spouseHasElectricVehicleCreditInputs`, `spouseHasAltFuelCreditInputs`) | DO (A2) - also fixes Form 8911; Form 8801 key to check by its owner |
| 3 | Relevance: drop from `SITUATION_SCREENS['clean-vehicle']`; add to `passive-loss-carryover` (SITUATION_SCREENS) | DO (A3) - spec `screen-relevance.spec.ts` |
| 4 | Gate: "Do you have an electric vehicle credit from before 2007, from a business or rental you didn't run yourself, that the passive activity rules held back?" | DO (A4) |
| 5 | Subtitle: "Most people don't need this page. It is only for an electric vehicle credit from before 2007 that the passive activity rules held back. Bought an electric car recently? Go to Electric and clean vehicle credit." (merge with the redirect, normal text, top) | DO (A9) |
| 6 | One amount "Credit held back in earlier years (your 2025 Form 8582-CR)"; second box behind "I worked out Form 8582-CR myself"; line when both filled | DO (A6, A7) |
| 7 | Result line from the release (released / limit / carried to next year) | DO if the computed note is readable on the screen; else park |
| 8 | No box title / Clear pill; drop local CSS | DO (A5, A10) |
| 9 | Carryover-page row for this credit | NEEDS OWNER (C1 b) |
| 10 | Prior-year bridge for the unallowed credit (would need the carried-forward figure persisted - new output column) | NEEDS OWNER / SKIP for 2026 (cannot fire this season) |
| 11 | Spouse copy on a joint return -> pointer (checklist :785: one Form 8834 line 1) | ADAPT - same mechanism as energy (spouse amounts add to one line); after A1 is fixed |
| 12 | Standard: a situation must not list a screen whose name a buyer of the situation's thing would confuse with the right one | DO (standard) |

Competitors: neither supports Form 8834 - nothing to copy.
Tests pinning today: e2e `electric-vehicle-credit-screen.spec.ts` (gate text, labels, redirect), `form8834-release-from-carryover.spec.ts`,
`line8834-electric-vehicle-credit.spec.ts`, `mfs-spouse-electric-vehicle-credit.spec.ts`; UI `form-electric-vehicle-credit.component.spec.ts`,
`utils/screen-relevance.spec.ts` (clean-vehicle situation list); Java `TaxReturnComputeServiceTest` (Form 8834), Form8834Release tests (V500).

## E. Not verified
Nothing run. Form 8582-CR 2026 form itself not read (instructions only). The spouse copy's Form 8801 key (A2 third part) not checked. Whether
`electric-vehicle-credit-spouse` is listed on a joint return's spouse tab not checked. yaml not compared line by line.
