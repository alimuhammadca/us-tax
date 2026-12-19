# Electric and clean vehicle credit, Form 8936 / Schedule A (`clean-car-credit-taxpayer`) - read-only investigation (2026-12-19)

Sources: review page `taxpayer__clean-car-credit-taxpayer.md`; `us-tax-ui/src/app/forms/form-clean-car-credit.component.ts` (570 lines),
`data/clean-vehicle-credit-help.ts` (134), `data/tax-scenarios.ts:632-636`; backend `TaxReturnComputeService.java` :28033-28080 (cutoff +
missing-date flag), :38092-38420 (Schedule A new / used), `Form8936Commercial.java`, `CleanVehicleRules.java`; yaml `8936sa-clean-car-credit-*.yaml`.
IRS: **2026 Instructions for Form 8936 (draft, Aug 10 2026)** `docs/books/2026/i8936.pdf`; **2026 Schedule A (Form 8936) (draft, Created 5/1/26)**
`docs/IRS-Forms/2026/f8936sa.pdf`. The 2026 Form 8936 itself is **not on file**. TurboTax 2024 study (fdi8675 - predates the cutoff); H&R Block 2025
`F8936KB.cxml`, `F8936SCHA.cxml`.

## 2026 law (IRS text)
- i8936 2026 What's New: "Taxpayers may claim a clean vehicle credit for a vehicle placed in service after September 30, 2025, only if the vehicle was
  acquired on or before September 30, 2025." Reminders: "Taxpayers cannot claim clean vehicle credits for new, previously owned, or commercial clean
  vehicles that they acquired after September 30, 2025." "'acquired' as of the date a written binding contract is entered into and a payment has been
  made. A payment includes a nominal down payment or a vehicle trade-in."
- 2026 Schedule A: line 3 placed-in-service date (MM/DD/YYYY); line 5/6/7 "...acquired before October 1, 2025 and placed in service during the tax
  year?"; no line holds the contract date - it only decides line 5/6/7.
- Meaning: the screen still exists for 2026 (contract + payment by 9/30/2025, delivery in 2026). All three paths (new, used, commercial) are cut off.
  Unused personal credit "is lost" (lines 13/18) - no carryover. 2027: nothing can qualify (a 2025 contract delivered in 2027 is theoretically
  possible - not decided here).
- The 2026 draft gives the $7,500 incremental-cost safe harbor only as "**2025 safe harbor** ... for vehicles placed in service during calendar year
  2025" (Notice 2025-9); nothing for 2026 placements.

Since the review (ALREADY FIXED): the gate now asks the cutoff fact (:308-311 "Did you take delivery in 2026 of a new, used or commercial clean vehicle
... that you had a signed contract for, with a payment, by September 30, 2025?"); subtitle leads with "The clean vehicle credits ended..." (help.ts
`cleanVehicleSubtitle`); year/make/model share a `vehicleDetails` help (no longer `creditPath`); dependent note says "Schedule A (Form 8936) line 13g".
The production sidebar lists the screen only with the `clean-vehicle` situation (reworded with the cutoff) or saved answers.

Spouse copy `clean-car-credit-spouse`: same component; `spouseVehicles` list; on MFJ no income section and gate "Did your spouse buy a clean vehicle in
2026 whose seller's report is in your spouse's name?"; on MFS a full copy (`showIncome = !isSpouse || isMfs`).

## A. Possible defects

| # | Item | Verdict | Evidence / example |
|---|---|---|---|
| A1 | **Blank contract date + 2026 delivery = $0 with no stop.** The contract-date required mark hides once the delivery date is typed (`*ngIf="!v['vehiclePlacedInServiceDate']"` :148); compute uses the delivery date when the contract date is blank (`form8936VehicleAcquiredAfterObbbaCutoff` :28041-28049), every 2026 delivery is after 9/30/2025 -> disqualified; the only flag (`FORM_8936_ACQUISITION_DATE_MISSING_FOR_OBBBA_CUTOFF`) fires only when BOTH dates are blank; "Still to answer" (:493) never lists the contract date. Screen shows "Acquired after September 30, 2025" though the user said nothing of the sort. | REAL (figure) | Contract 08/15/2025 left blank, delivered 01/10/2026, new SUV, tentative credit $7,500 -> Sch 3 line 6f $0 instead of $7,500. Same pattern as Form 8911 blank date (N-17 (h), recommended: stop + required). |
| A2 | Delivery date (Schedule A line 3, "Enter date vehicle was placed in service") marked required only when the contract date is blank (:154) | REAL | Both dates are needed for lines 3 and 5-7; mark both, always. |
| A3 | Spouse gate on a joint return: "Did your spouse **buy** a clean vehicle **in 2026** ..." - contradicts the cutoff (acquired by 9/30/2025) and the Family Head gate | REAL (new) | :305-307; joint subtitle (help.ts `cleanVehicleSubtitle` spouse && mfj) also omits the cutoff. e2e `clean-vehicle-credit-screen.spec.ts:96` pins "seller's report is in your spouse's name". |
| A4 | Spouse copy decides "separate return" by `isMfs` only - a married couple living apart filing head of household (two returns) gets the joint wording and **no income section** on the spouse's own return | REAL (new, wording + input) | `showIncome` :300-302, `gateQuestion` :305, subtitle `!this.isMfs`. Sibling screens use `householdReturns(...).separateReturns` (mortgage-interest-credit, foreign-tax-credit). Compute side not traced for HOH-apart. |
| A5 | Dependent note names a retired screen: "from 'Someone can claim you as a dependent' on the **Standard deduction screen**" | REAL | :244-245; screen is "Standard or itemized deductions" (`screen-names.data.ts:190`). Also still a line reference ("Schedule A (Form 8936) line 13g") - drop it. |
| A6 | Commercial: "Left blank, $7,500 is used for a vehicle under 14,000 pounds" (:218) and help `commercialIncrementalCost`; compute `Form8936Commercial` :75-76 defaults to $7,500 | REAL (IRS text) | 2026 i8936 draft: the $7,500 safe harbor is the "2025 safe harbor ... placed in service during calendar year 2025"; also excludes "compact car plug-in hybrid electric vehicles (PHEVs)", which the screen does not ask. A 2026 placement has no stated safe harbor - ask for the incremental cost (or park until the final 2026 instructions / a 2026 notice). |
| A7 | Purpose text invites then takes back | ALREADY FIXED | subtitle now leads with "ended". |
| A8 | Gate admits post-cutoff buyers | ALREADY FIXED | gate :310 carries the cutoff (HRB asks the same fact first). The pale note under the gate (:91) now repeats the gate - REAL (S21 repeat), drop it. |
| A9 | Help icons open unrelated text (year/make/model -> creditPath) | ALREADY FIXED | :138-150 now `vehicleDetails`. |
| A10 | Knocked-out vehicle keeps all inputs open; amounts typed afterwards saved | REAL (UX) | :162-245; compute ignores them (disqualified). Collapse to a verdict line. |
| A11 | Dates after six identity fields | REAL (flow) | card order :119-157. |
| A12 | "Incremental cost" placeholder holds the rule ('0.00' / 'Optional') | REAL (minor) | :215; the rule is in the note :218. |
| A13 | Commercial path offered to people with no business | REAL (relevance) | `creditPathOptions` :291-292 always three. |
| A14 | Income section asked before the vehicle; shown for commercial too (MAGI limit does not apply to Part V) | REAL | `showIncome` ignores `creditPath`; i8936: MAGI limit for new / previously owned only. |
| A15 | `* required` legend at the top of a screen where one rare path has marks | REAL (minor, S-required rule) | :80. Keep only if A1/A2 make the dates blocking. |
| A16 | VIN warning on every render | REAL (minor) | :162 `*ngIf="!vinOk(...)"` (blank passes? `vinLooksValid(null)` not read - not verified). |
| A17 | No per-vehicle result / repayment line | REAL (S13) | no result binding in the template. |

## B. Not checked items

- **States read from code:** gate null -> nothing else; Yes -> Income (Family Head, or spouse on MFS) + Vehicles with one blank card; No -> income and
  vehicles saved empty (`normalizeForSave`). Path NEW adds 4 fields + MSRP warning + >$7,500 warning; USED adds 3 + $25,000 / model-year warnings +
  read-only dependent line; COMMERCIAL replaces the seller's-report/transfer/resale block with 7 fields; switching path nulls the other path's keys
  (`normalizeVehicle`).
- **yaml vs payload:** all 27 vehicle keys + gate + 2 income keys are in `8936sa-clean-car-credit-taxpayer.yaml`; the list is `vehicles` in the yaml vs
  `taxpayerVehicles` / `spouseVehicles` in the payload (naming only). `previouslyOwnedCanBeClaimedAsDependent` is compute-injected from the household
  answer (V505), not a screen key. No unread saved key found; `vehicleNickname` is saved but not on any IRS line (fine - card title).
- **Help vs IRS 2026:**
  - `commercialIncrementalCost`: "For a vehicle under 14,000 pounds the IRS accepts $7,500" - 2026 draft limits this to 2025 placements and excludes
    compact PHEVs (A6).
  - `vehicleAcquiredDate`: "If blank, the delivery date is used, and a 2026 delivery is after that date" - true to the code, but that is the A1 defect
    written into help; replace with "Required: without it the credit can't be allowed."
  - `spouseHasCleanCarCreditInputs`: "The credit can be claimed on only one return, by the person named on the seller's report" - IRS: "the credit may be
    claimed on only one tax return (including on a joint return filed by two spouses)" and "The spouse that claims the credit must be the same spouse
    listed on the seller report" (MFS example). OK.
  - `vehiclePlacedInServiceDate`: "...only for a vehicle delivered after December 31, 2025 under a binding contract made by September 30, 2025" - the
    IRS text does not say "delivered after December 31, 2025"; that is the 2026-return consequence (a 2025 delivery is on the 2025 return). Fine, but
    say "made, with a payment, by September 30, 2025".
  - help header comment cites "Instructions for Form 8936 (2025)" while items cite 2026 (comment only).
  - The rest (MAGI limits, $25,000, 2-year model year, 30 days, Schedule 2 lines 1b / 1c, 3-year rule, 13g dependent, Part V 30%/15%, $7,500/$40,000
    GVWR split, section 179 from Form 4562 Part I) match the 2026 draft.

## C. Owner questions (review page)

1. **Group with other ended credits, hidden by default?** Production already lists it only with the `clean-vehicle` situation or saved answers (owner
   2026-12-12 relevance rule). HRB: a welcome page "the Clean Car Credit expired on September 30, 2025" then the cutoff question. **Verdict: SETTLED BY
   OWNER RULE (relevance) - no group needed.** Keep "Electric and clean vehicle credit"; no sidebar change.
2. **Gate = contract and payment by 9/30/2025?** IRS: "acquired ... written binding contract ... and a payment". HRB F8936KB: "Did you purchase and take
   possession of your clean vehicle before October 1, 2025, or Have a written binding contract in place and make a nominal down payment or trade-in by
   September 30, 2025? ... If you check 'No', you do not qualify ... Click next to exit this topic." **SETTLED BY IRS TEXT - ALREADY DONE** for the Family
   Head; fix the spouse copy (A3).
3. **Commercial path to the business credits group?** IRS: Part V credit goes through Form 3800 line 1aa (i8936 Part V), on the same Schedule A. HRB keeps it
   on Schedule A ("Does the VIN entered belong to a Qualified Commercial clean vehicle"). **COMPETITORS / IRS: same form** - keep it here; offer the option
   only when the person has a business, farm or rental (situation `freelance-gig` / `farm` / business screens hold answers). No field change.
4. **Assume the 2026 income test from the return without an input?** IRS: line 1a is the current-year MAGI (AGI + lines 1b-1d exclusions) - all on the
   return. **SETTLED BY IRS TEXT** - the 2026 box (`currentYearAdditionalMagiAddbacks`) duplicates figures the return has (compute already fills it
   when blank, `form8936WithFiguredMagiAddback`). Hide the box (keep the column - no field delete now; delete NEEDS OWNER); show a verdict; ask 2025 MAGI
   only when 2026 is over the limit. Example: MFJ AGI $180,000 < $300,000 -> "Your 2026 income is under the limit" and no 2025 question.
5. **Replace the spouse copy with "whose name is on the seller's report"?** IRS: one return claims it; on a joint return both spouses are on it.
   HRB F8936SCHA: one Form 8936 per return; if the couple did not file a joint 2025 return "we don't support your situation" (2024/2025 MAGI of the named
   spouse). **IRS + checklist :785 point to one list on a joint return; OPEN FOR THE OWNER on the mechanism**: (a) Family Head page shows both lists
   (taxpayerVehicles + spouseVehicles, two saved forms - no new field), or (b) one list + a "whose name" answer per vehicle (**new saved field**). Recommend
   (a). Edge kept: a couple not joint in 2025 needs the named spouse's 2025 MAGI - today only one joint `priorYearMagi` box on MFJ (not verified how compute
   tests it; `CleanVehicleRules.PRIOR_STATUS`).

New question from A6: **incremental cost for a 2026-placed commercial vehicle** - IRS 2026 draft gives the safe harbor for 2025 placements only.
Recommend: no $7,500 default for 2026 placements; ask the cost (or say "use the Department of Energy figure"); re-check when the final instructions / a
2026 notice appear. Verdict: SETTLED BY IRS TEXT (draft) unless a 2026 notice exists (not on file).

## D. Build list

| # | Item | Call |
|---|---|---|
| 1 | Contract date: always marked required on a filled card; "Still to answer" lists it; compute: blank contract + 2026 delivery -> blocking flag (like `FORM_8936_ACQUISITION_DATE_MISSING_...`, next-step text) instead of a silent $0; drop the "If blank, the delivery date is used" help sentence; warning `#cutoff-warn` only when a contract date is typed | DO (A1; required rule: the blank changes the return) - add flag to NonOverrideableFlags? -> use the existing blocking-with-override severity |
| 2 | Delivery date always required (Schedule A line 3) | DO (A2) |
| 3 | Spouse joint gate + subtitle carry the cutoff ("...that your spouse had a signed contract for, with a payment, by September 30, 2025, and took delivery of in 2026? (seller's report in your spouse's name)") | DO (A3); re-pin e2e :96 |
| 4 | Separate-returns test via `householdReturns(...).separateReturns` (HOH apart) for wording and income section | DO (A4) |
| 5 | Dependent line: "Nobody can claim you as a dependent (from Standard or itemized deductions)" - no line reference | DO (A5) |
| 6 | Commercial incremental cost: no $7,500 default for 2026 placements; ask compact PHEV? | DO per IRS draft (A6) - or NEEDS OWNER if a 2026 notice is wanted first |
| 7 | Card order: kind -> contract date -> delivery date (verdict line) -> seller's report questions -> VIN/year/make/model; nickname dropped from the card (title from year make model) | DO (A11, S11) - nickname column stays (no delete) |
| 8 | Knock-out collapses the card to the reason + "Change my answer" | DO (A10; standard suggestion) |
| 9 | Income: after the vehicle, hidden for commercial-only, 2026 box hidden, 2025 MAGI asked only when the 2026 test fails; verdict sentence | DO (A14, C4) |
| 10 | Commercial option only with a business / farm / rental | DO (A13, C3) |
| 11 | Drop the pale note under the gate (repeats gate) and the top `* required` legend unless the dates become marked | DO (A8, A15) |
| 12 | Label rewrites from the review page (plain words; IRS term in help) - "seller's report" stays (IRS word; review's "time of sale report" is not the IRS name) | ADAPT (word rules; IRS name "seller report") |
| 13 | Per-vehicle result line (credit / given by dealer / to repay) | DO if the computed Schedule A is readable on the screen (pattern exists on other screens?) else park |
| 14 | VIN decode for year/make | SKIP (no service; the seller's report has them) |
| 15 | One vehicle list on a joint return | NEEDS OWNER (C5 mechanism) |
| 16 | `currentYearAdditionalMagiAddbacks` / `spouseCurrentYearAdditionalMagiAddbacks` columns | keep (hidden); delete NEEDS OWNER |
| 17 | Standard: verdict-first knock-outs; VIN field type (17 chars, no I/O/Q, checked on blur) | DO (standard) |

Competitors do better: HRB opens with the expiry and the cutoff question and exits on No; asks "Date purchased or placed in service (MM/DD/YYYY)" with the
rule beside it; lists every disqualifying reason in one summary.
Tests pinning today: e2e `clean-vehicle-credit-screen.spec.ts` (:49 subtitle, :59 `#cutoff-warn-0`, :63 "Still to answer: Vehicle 1: date placed in
service", :96 spouse gate), `line8936sa-clean-car-credit.spec.ts`, `mfs-spouse-clean-car-credit.spec.ts`, `commercial-clean-vehicle-credit.spec.ts`
(likely pins the $7,500 default), `clean-vehicle-household-dependent.spec.ts`, `clean-vehicle-prior-year-filing-status.spec.ts`,
`form8936-new-vehicle-7500-cap.spec.ts`, `form8936-business-credit-3800.spec.ts`, `amt-line10-clean-vehicle-repayment.spec.ts`,
`clean-vehicle-credit-reduces-depreciation-basis.spec.ts`; UI `form-clean-car-credit.component.spec.ts`; Java `TaxReturnComputeServiceTest` (Form 8936).

## E. Not verified
Nothing run. 2026 Form 8936 (main form) not on file - Part I line numbers taken from the instructions. HOH-apart compute path for the spouse's vehicles
not traced. How MFJ tests the 2025 MAGI when the couple filed separately in 2025 not traced. Whether a commercial e2e pins the $7,500 default not opened.
