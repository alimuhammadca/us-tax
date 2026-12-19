# Items given to charity (not cash), Form 8283 (`form-8283`) - read-only investigation (2026-12-19)

Sources: review page `taxpayer__form-8283.md`; UI `forms/form-form-8283.component.ts` (605 lines), `utils/noncash-charity-screen.ts`,
`data/noncash-charity-help.ts`; backend `Form8283Compute.java` (611), `Form8283Deduction.java` (132), `Form8283PartII.java`,
`personal/Form8283Mapper.java`, `entity/PfForm8283(Donation).java`, `MfsFormScoper:333-341`; yaml `yamls/8283-noncash-charitable-contributions.yaml`.
IRS: **Instructions for Form 8283 (Rev. December 2025)** and **Form 8283 (Rev. December 2025)** (continuous-use, current for 2026;
`docs/books/2026/i8283.pdf`, `docs/IRS-Forms/2026/f8283.pdf`); **2026 Instructions for Schedule A - DRAFT** (`i1040sca--dft.pdf`) and the
2025 final; **2026 Form 1040 instructions - draft** (`i1040gi.pdf`, line 12f).
Copies: ONE household screen on the Family Head tab (no spouse copy, no dependent copy). On a married return it adds "Given by"; on
separate returns `MfsFormScoper` keeps each spouse's own gifts plus half of the joint ones (`Form8283Compute.forSeparateReturn`; blank
Given by = Family Head). Sidebar name already applied from the names table: heading "Items given to charity (not cash)" (`shell/screen-names.data.ts`).
Interaction with Schedule A (being rebuilt on branch screen-dd1): the list fills Schedule A line 12 only when every typed noncash box on
Standard or itemized deductions is blank (`Form8283Deduction.fill`, TYPED list :28-30); vehicles are never taken from the list (they are
typed as `charitableVehicles` rows with a Form 1098-C on `sd-charity.component.ts:84-100`); the two screens are checked against each other
(`Form8283Compute.checkAgainstStandardDeductions` :395-414 - flags `FORM_8283_LIST_NOT_DEDUCTED`, blocking `FORM_8283_LIST_INCOMPLETE`).

## A. Possible defects

| # | Item | Verdict | Evidence / example |
|---|---|---|---|
| A1 | **"Various" date acquired is treated as held 1 year or less in the deduction** | **REAL (figure)** | `Form8283Deduction.longTerm` :114-121 parses the date; `date("Various")` = null -> not long-term, so appreciated property goes to the 50% bucket at the SMALLER of value and cost. `Form8283Compute.putSectionA` :460 treats "VARIOUS" as held over a year (form side right, deduction side wrong). IRS: "If you are donating a group of similar items and you acquired the items on various dates (but have held all the items for at least 12 months), you can enter 'Various.'" (i8283 col. (e)). Example: coin collection, cost $1,000, value $3,000, "Various", public charity: correct line 12 = $3,000 (30% limit); app = $1,000. No unit test covers it (`Form8283ScreenReviewTest:192` only checks `date("Various")` is null). Fix: `longTerm` returns true for "Various". |
| A2 | Gate help says the deduction is typed on Standard or itemized deductions and "the return checks the two against each other" | REAL (help stale) | `noncash-charity-help.ts` `hasNoncashDonations` 2nd paragraph; since 2026-12-12 (form-8283#P1) a blank Standard-or-itemized screen takes the deduction FROM this list (`DEDUCTED_FROM_LIST_NOTE`). |
| A3 | Screen's "deducted from the list" test ignores the two typed basis boxes | REAL (already parked, outstanding.md 1705 (k), not built) | UI `STANDARD_DEDUCTIONS_NONCASH` lacks `charitablePfCapGainBasis`, `charitableUnrelatedUseTangibleBasis`; backend TYPED has them (`Form8283Deduction:28-30`). A basis typed with no value: screen says "worked out from this list", the return does not. |
| A4 | Mixed list (clothing + car) with nothing typed: car silently not deducted, no message | REAL (already parked, 1705 (k)) | `Form8283Deduction.fill` skips `isVehicle`; `checkAgainstStandardDeductions` returns early when `deductedFromList`. Example: clothing $600 + car $4,000 (Form 1098-C box 4c $4,000): line 12 = $600, not $4,600. |
| A5 | "Given by" asked (and listed as missing) on a JOINT return, where it changes nothing | REAL (low) | `married = /married/i` :419 shows it for MFJ; `missingAnswers` :488 demands it; only reader is `forSeparateReturn` (MFS). Own help: "On a joint return one Form 8283 lists every gift." Ask only when filing status is married filing separately. e2e `noncash-charity-screen.spec.ts:110` pins it on a joint return (update). |
| A6 | Part II text and amount fields: amount box has no help icon; text boxes open one shared popup | REAL (consistency, small) | template :213-224 (`priorYearsDeduction_` has no icon); p2Text :262-269 all open `sectionBPartII`. |
| A7 | Editable selects ("Select or type") store free text | REAL (consistency) - figure effect NOT REAL | `howAcquired` / `fmvMethod` :169-170, :193-194 `[editable]`. Compute reads `howAcquired` only for "inherit" (case-insensitive contains, `Form8283Deduction:115`) - typed "Inherited" still works; printed form gets the text as typed (IRS col. (f)/(i) are free text). Only S16 control consistency. |
| A8 | "Various dates" ticked leaves the label with no box under it | REAL (layout) | :154-162. |
| A9 | Date placeholders "YYYY-MM-DD" | ALREADY FIXED | dates use the shared `app-date-input` (MM/DD/YYYY) :150, :157; old typed text read by `isoDate` :601. |
| A10 | Title "Noncash charity (E2E)" / sidebar "Noncash charity (Form 8283)" | ALREADY FIXED (heading) | heading :46 "Items given to charity (not cash) ({{title}})"; sidebar from `screen-names.data.ts`. Remaining: the gate card is still titled "Noncash gifts" :55 and the gate asks "property other than cash" :349. |
| A11 | Gate note + warning contradict (gifts listed, none deducted) | PARTLY FIXED | `deductionNote` :361-367 now says "worked out from this list" when nothing typed; the contradiction remains only for a vehicle-only list (A4). |
| A12 | Verdict note on a clothing item >$500 not in good condition: "over $5,000 or not in good used condition" wording | NOT REAL (wording only) | `verdictNote` :389; rule matches i8283 ("single article of clothing or household item that is not in good used condition ... deduction of over $500" -> Section B). |
| A13 | Help `dateAcquired`: "Property held one year or less is deducted at its cost, not its value" | REAL (help, small) | IRS: "limited to the FMV minus the amount that would be ordinary income or short-term capital gain" = the smaller of cost and value; compute does `fmv.min(cost)` (:61). Say "at the smaller of its cost and its value". |
| A14 | Local CSS: unused `.radio-group`, `.radio-option`; own `.toolbar-button`, `.section-remove`, `.pointer-note`, `.field-warning` | REAL (consistency, S24) | styles :283-301. |
| A15 | Yes/No groups without `aria-labelledby` (3 templates) | REAL (already parked, outstanding.md 1750 (f)) | `giftYesNo`, `p2YesNo`, gate `app-yes-no` pass no `aria-labelledby`. |

Tax wording to verify (page list):
- "fair market value", "cost or adjusted basis", "qualified appraisal" - the form's terms (Form 8283 columns (g)/(h), Section B); keep in muted text / help.
- **Columns (e), (f), (g) for $500-or-less items - SETTLED:** i8283 "Note: If the amount you claimed as a deduction for the item is $500 or
  less, you do not have to complete columns (e), (f), and (g). However, see Similar Items of Property, earlier." So date acquired, how
  acquired and cost may be hidden for a gift claimed at $500 or less whose similar-items group is also $500 or less. Caveat for THIS app:
  `Form8283Deduction` uses cost + dates to cut short-term / ordinary-income property to cost. Hidden = treated as value at the 50% limit,
  which is right for used goods (worth less than cost) and over-states only short-term appreciated property of $500 or less (tiny). H&R
  Block does exactly this ("Tell us about your donations over $500": date acquired, how acquired, cost - screen `AddlInfoOver500`).
- **"Private non-operating foundation" vs "family foundation" - REAL risk in the page's rewrite.** A family foundation can be an operating
  foundation; i8283 / Pub. 526 reduce only gifts to "certain private nonoperating foundations". Keep the precise term: "Is the charity a
  private foundation that only makes grants (a private non-operating foundation)? Most charities are not."
- **$500 filing threshold - SETTLED:** Form 8283 top: "Attach ... if you claimed a total deduction of over $500 for all contributed
  property"; Schedule A 2026 draft line 12: "If the amount of your deduction is more than $500, you must complete and attach Form 8283"
  ("before applying any income limits"). Compute uses the claimed total (`Form8283Compute:157`), bargain-sale part given - same total the
  short path must use. The $5,000 test groups similar items "even if ... donated to more than one donee" (compute `similarGroup`, UI same).

## B. Not checked on the page

States (from code):
- Gate blank / No: only the gate card; No saves `donations: []` (:525). Yes with no gifts: one blank card (:426, :445).
- Type list: hidden when "traded on an exchange" = Yes (:115); vehicle question shown while type blank, Vehicle or Other (:324-326);
  choosing Vehicle sets `isVehicle` (:449); VIN only for a vehicle (:131); clothing/household/electronics -> condition question (:141);
  related-use question for tangible types when not a private foundation (:125); Section B (verdict) -> appraisal question + Part II
  (not for conservation, which shows the conservation note) (:205-232); verdict + 1098-C match + art >= $20,000 + Part III (<= $500 in a
  Section B group) + not-deductible notes (:233-242).
- Save drops blank cards (`verdicts` section null) and clears hidden answers (:522-545).

Yaml vs payload vs columns vs compute:

| Key | yaml | screen | column | compute reads |
|---|---|---|---|---|
| hasNoncashDonations | yes | yes | pf_form_8283 | Form8283Deduction.fill |
| doneeName / doneeAddress | yes | yes | yes | Section A/B, Part II grouping |
| givenBy | yes | married only | given_by | forSeparateReturn (MFS only) |
| description, dateContributed, dateAcquired, howAcquired, costBasis, fairMarketValue, fmvMethod | yes | yes | yes | yes |
| isVehicle, vehicleVin | yes | yes | yes | yes (VIN match to 1098-C box 3) |
| isPubliclyTradedSecurity, propertyCategory, goodUsedCondition, hasQualifiedAppraisal, bargainSaleAmountReceived | yes | yes | yes | yes |
| doneePrivateFoundation, relatedUse (V520) | yes | yes | yes | yes |
| sectionBPartII (V521, JSON) | yes (one field) | yes | section_b_part2_json | Form8283PartII |
No mismatches.

Help text vs IRS (wrong sentences): A2, A13. Others checked against i8283 (vehicle, similar items, Section A list, appraisal 60 days,
art $20,000, Part III, clothing condition) - correct. `isPubliclyTradedSecurity`: "For securities held more than 12 months, the cost
(column (g)) is left out" - IRS adds "unless you elect to reduce the FMV by the amount of appreciation"; fine for a help line.

## C. Owner questions on the page

**Q1. May the gift list become the only place noncash gift amounts are entered?**
- IRS: silent on screens; Form 8283 "Note: Figure the amount of your contribution deduction before completing this form" - the list holds
  every input the figure needs (value, cost, dates, charity type, related use) - the app already derives it (`Form8283Deduction`).
- TurboTax: per charity, "Tell us about the items you gave to <charity>": Description, Value, Method (fdi7895), with "Your items donated
  saved you money" - the item list IS the amount; purchase info only on the over-$500 path (fdi7911, module FIVEHUNDRED).
- H&R Block: "Tell Us About Your Donations": "Donated used clothing and household goods" / "Donated other property - Vehicles, art,
  collectibles, securities"; each donation on its own worksheet (`NonCashDePro`/`NonCashOther` BasicInfo: charity, description, date, value,
  method) feeds Schedule A; no second amount box.
- Also: an owner decision already exists - outstanding.md 2026-11-13 quoted in `Form8283Deduction` header: "Owner: work them out from the
  list when Standard or itemized deductions is reviewed".
- Verdict: **IRS SILENT, BOTH COMPETITORS AGREE (and an earlier owner decision) - YES.** Recommendation: the list owns the amounts;
  Standard or itemized deductions (screen-dd1) shows "Goods and property given to charity: $X - from your list - change". Vehicles move to
  the list too (VIN match to Form 1098-C exists; the deduction = box 4c when sold). Consequence: the 9 typed noncash keys on
  Standard or itemized deductions (`charitableNonCashContributions`, `charitableCapitalGainPropertyContributions`, `charitableCapGainPrivateFoundation`,
  `charitablePfCapGainBasis`, `charitablePfCapGainIsQualifiedAppreciatedStock`, `charitableUnrelatedUseTangibleFmv/Basis`,
  `charitableConservationEasement`, `charitableVehicleDonationAmount`, `charitableVehicles`) become unused -> **FIELD DELETES need the owner**;
  until then keep them read-only "typed amounts replace the list" as today. K-1 noncash amounts stay separate.
  Example: coats $240 + sofa $400 + car (1098-C $3,200): today type $640 or leave blank and type the car row on the other screen; after: three
  cards, total $3,840, Schedule A line 12 $3,840.

**Q2. For gifts of $500 or less in total, is one total enough?**
- IRS: no Form 8283 at $500 or less (Form 8283 top line); Schedule A line 12 needs only the total; records: "keep a receipt or written
  statement from the organization ... or a reliable written record that shows the organization's name ..., the date and location ... and a
  description" (Schedule A instructions, Recordkeeping).
- TurboTax: still asks per charity description + value + method (fdi7895); no one-total path found in the studies.
- H&R Block: BasicInfo per donation (charity, description, date, value, method) for every donation; "over $500" screen only adds cost/date/how.
- Verdict: **IRS SILENT (no form needed), BOTH COMPETITORS AGREE - keep a short per-gift card, no single-total path.** Recommendation: below
  $500 per gift (and its group) ask only charity, what, date, value, method (5 answers); no new saved field. A one-total box would be a NEW
  saved field (or reuse `charitableNonCashContributions`, which Q1 retires) - not recommended.

## D. Build list

| Item | Decision |
|---|---|
| A1 "Various" = held over a year in `Form8283Deduction.longTerm` + unit test (coin collection example) | DO |
| A2 help rewrite (the list is the source when nothing is typed on Standard or itemized deductions) | DO |
| A3 / A4 (outstanding 1705 (k)) | DO with Q1 on screen-dd1; until then add the 2 basis keys to the UI list and a message for a vehicle not deducted |
| A5 Given by only on married filing separately; update e2e :110 | DO |
| A6 help icons on Part II fields; A13 help sentence; A14 local CSS; A15 aria | DO |
| Hide cols (e)/(f)/(g) (date acquired, how acquired, cost) when the gift and its group are $500 or less (i8283 Note) | DO (IRS + H&R Block) |
| Type first ("What did you give?" incl. "Shares, bonds or mutual funds traded on a stock exchange" option replacing the yes/no) | ADAPT: keep saved key `isPubliclyTradedSecurity`, set it from the option (no new field) |
| Family-foundation question moved into the charity part; wording keeps "non-operating" (see tax wording) | ADAPT (IRS precision) |
| Bargain-sale amount behind "Did the charity pay you anything for it?" | DO as a reveal from the value already saved (no new field: Yes shown when amount > 0) |
| "Various dates" as two options One date / Several dates | DO (S17); no new field (`dateAcquired = 'Various'`) |
| Plain select + "Other" text instead of editable selects | DO (no new field; value stored as text) |
| Verdict as "What you need": receipt / written appraisal + appraiser + charity signatures / attach statement | DO (S13/S21) |
| Fill vehicle from Form 1098-C on file (charity, date, VIN, value) | DO (values only, existing keys) |
| Collapsed summary per gift + running "Total given" above Add gift | DO |
| Label rewrites from the page | DO except the foundation one (ADAPT above) and "Who gave it?" (ask only MFS, A5) |
| Gate wording "In 2026, did you give things - not money - to a charity?" + rename card "Noncash gifts" | DO (year from tax-year.ts) |
| Standard-deduction notice: "Gifts of things don't lower your tax unless you itemize" | DO - SETTLED: 2026 i1040 line 12f: non-itemizers "may be able to take a charitable contribution deduction for cash contributions" only |
| Soft-hide the whole form when the standard deduction is taken | ADAPT: show the notice, do not hide (a user may switch to itemizing; production relevance rule keeps saved screens) |
| $500 short path with ONE amount | SKIP (Q2) - short card instead |
| The list as the only entry place (Q1) | NEEDS OWNER only for the field deletes on Standard or itemized deductions; the UI change is DO on screen-dd1 |
| Charity suggestions from earlier gifts / cash gifts | DO (no saved field) |
| Standard: "a detail list that feeds a line owns the number" + "what you must keep or attach" checklist + "date or several dates" | suggestions for the standard |

Competitors do better: TurboTax per-charity grouping and "uncommon details" as ONE tick list ("I retained partial ownership / I attached
conditions / I gave others rights / None of the above", fdi10104731) - the page's "Less common" disclosure matches; H&R Block's two
doors (used clothing and household goods vs other property).

Tests pinning today: e2e `noncash-charity-screen.spec.ts` (9 tests: Given by on joint :110, Section B verdict, V520, V521, conservation,
Part III, art, two vehicles), `noncash-from-list-and-8801-line12.spec.ts`, `open-questions-batch-1018-ui.spec.ts`,
`schedule-a-disaster-theft-short-held-ui.spec.ts`; UI `utils/noncash-charity-screen.spec.ts`; backend `Form8283ScreenReviewTest`,
`Form8283PrivateFoundationTest`, `Form8283PartIITest`, `Form8283PartIIITest`, `Form8283ArtAppraisalTest`, `Form8283ConservationTest`,
`Form8283Vehicle1098CTest`, `NoncashAndMtftceTest`, `LowMediumG4Test`.

## E. Not verified
- Rendered screen (read from code only); help popups not seen rendered.
- Whether screen-dd1 has already changed the noncash boxes (branch has no commits beyond main at 2026-12-19).
- The 2026 Schedule A FINAL instructions (draft used); Pub. 526 / 561 not on disk (Pub. 526 cited via the code comments only).
