# EV charger and fuelling equipment credit, Form 8911 / Schedule A (`alt-fuel-credit-taxpayer`) - read-only investigation (2026-12-19)

Sources: review page `taxpayer__alt-fuel-credit-taxpayer.md`; `us-tax-ui/src/app/forms/form-alt-fuel-credit.component.ts` (465 lines),
`data/alt-fuel-credit-help.ts` (97), `data/tax-scenarios.ts:632-636`; backend `TaxReturnComputeService.java` :36495-36560
(`computeAlternativeFuel...`), `Form8911Stops.java`, `Form8911Business.java`, `model/output/Form8911ScheduleA.java`; yaml `8911-alt-fuel-credit-*.yaml`.
IRS: **Instructions for Form 8911 (Rev. December 2025)** `docs/books/2026/i8911.pdf` and **Schedule A (Form 8911) (Rev. December 2025)**
`docs/IRS-Forms/2026/f8911sa.pdf` (continuous-use revisions, the latest on file; status csv: "older copy ... Rev. December 2025"); 2026 Schedule 3
`docs/IRS-Forms/2026/f1040s3.pdf` (line 6j). TurboTax 2024 fdi860438 / fdi867590 / fdi863479; H&R Block 2025 has **no Form 8911** (outstanding:
"H&R Block 2025 has no Form 8834, 8911 or 8912").

## 2026 law (IRS text)
- i8911 What's New: "P.L. 119-21 ... changed the termination date for the section 30C ... credit from December 31, 2032, to June 30, 2026. You can't
  claim the credit for alternative fuel vehicle refueling property placed in service after June 30, 2026."
- So the credit **still exists for 2026** - property placed in service 01/01/2026-06/30/2026. Personal part: "30% of the cost ... limited to $1,000 for
  each single item" at the main home (Schedule A lines 17-21 -> Form 8911 line 4 -> Schedule 3 line 6j). Business part: 6% / 30% with PWA, $100,000 per
  item (lines 8-16 -> Form 3800 line 1s). "The unused personal portion ... is lost" (line 10) - no carryover. 2027: no new property can qualify.
- Line 5: "property is placed in service when it is ready and available for a specific use ... an EV charger installed at an individual taxpayer's
  principal residence will be placed in service when it is operational."
- Line 6: "Use the address or coordinates on line 3 with the Census Bureau's 2020 Census Tract Identifier to obtain the 11-digit census tract GEOID
  (www.census.gov/data/data-tools/2020-censustract.html). Search for the 11-digit census tract GEOID in Appendix B (IRS.gov/pub/irs-drop/appendix-b-...).
  If it is listed ..., check 'Yes' in line 6a ... If it is not listed ..., you cannot claim the credit for this property."
- Schedule A line 3: "a Address (if applicable): b Coordinates (i) Latitude (ii) Longitude" - no specific Line 3 instruction for Schedule A.

Since the review (ALREADY FIXED): owner name / TIN and IRS registration number now show only with business use > 0 (:122-143, cleared in
`normalizeProperty`); labels say "if not you / your spouse" (not "the filer"); PWA auto-answered from a pre-1/29/2023 start date; K-1 code AO now read
from entered K-1s (`Form8911Business.withK1`), the typed box is a fallback with warning `FORM_8911_K1_CREDIT_TYPED_IGNORED`.

Spouse copy `alt-fuel-credit-spouse`: same component (`spouseProperties`, `spouseHasAltFuelCreditInputs`, `spousePassthroughRefuelingPropertyCreditContribution`);
joint subtitle "On a joint return a charger or fueling property your spouse owns goes on the same Form 8911. Enter it here." (no cutoff); joint vs separate
decided by `isMfs` only.

## A. Possible defects

| # | Item | Verdict | Evidence / example |
|---|---|---|---|
| A1 | **Blank "Date placed in service" = $0 with only an advisory.** Owner decision N-36 (6) (2026-12-13): "Settled: STOP and mark required when a cost is entered. TO BUILD." Not built: `Form8911Stops.flag` emits `FORM_8911_PROPERTY_NO_CREDIT_<side>` with `false` (non-blocking); the screen has no required mark (:101-104). | REAL (settled, not built) | $3,000 home charger, date blank -> $0; dated 05/01/2026 -> $900 (30% x 3,000, under $1,000). |
| A2 | Output model calls the placed-in-service date `line6PlacedInServiceDate` (and the mapper comment `line5ConstructionBeganDate`); Rev. 12-2025 prints construction on line 4, placed in service on line 5, census tract on line 6 | REAL (naming; noted in N-36 (6)) | `model/output/Form8911ScheduleA.java:31`, `Form8911ScheduleAListOutputMapper.java:76`. Rename = output field rename (no intake field) - check the preview binds by printed line. |
| A3 | Gate has no cutoff: "Did you place an electric vehicle charger or other alternative fuel refueling property in service in 2026?" - a September installer answers Yes, types everything, then sees an orange line | REAL | gate :279; date warning :106. |
| A4 | Joint subtitle (spouse) omits the cutoff and the census-tract rule | REAL (wording) | help.ts `altFuelSubtitle` spouse && mfj. |
| A5 | Spouse copy decides "separate return" by `isMfs` only (married HOH living apart) | REAL (wording; compute side not traced) | `subtitle` :295 `!this.isMfs`; compute adds spouse properties only `isMfJ` (:36513) - for HOH-apart the spouse's own return path is MfsFormScoper (not traced). Same as clean vehicle A4. |
| A6 | Knock-outs (tract No, used property, outside U.S., date after 6/30/2026) only add an orange line; the card stays open | REAL (UX) | :106-121. |
| A7 | Eligibility checks come after description, address, coordinates, nickname, two dates, cost | REAL (flow) | :91-104 then :108-121. |
| A8 | "Is it used mostly outside the United States?" - reversed polarity | REAL (UX) | :120. Keep the saved key; flip the question text and store the inverse? -> that changes meaning of the saved Boolean; **no**: keep the key, reword as "Is it used mainly in the United States?" only with an inverted binding (UI-only, no field change). |
| A9 | Card in a card ("Refueling property" section wraps "Property 1") | REAL (S10) | :81-82. |
| A10 | Placeholders carry rules ('Optional', 'If any', '11 digits', 'Only for a payment or transfer election', 'SSN or EIN') | REAL (minor) | :95, :114-115, :138-143. |
| A11 | GEOID help: "from the eligible tract maps referenced in the instructions" - the IRS gives two concrete steps (Census tool -> Appendix B) | REAL (help) | help.ts `eligibleCensusTractGeoid`; TurboTax fdi860438 has "How do I find my Census Tracts GEOID?". |
| A12 | K-1 amount box is the first thing after the gate and needs a Yes to "Did you place ... property in service" | PARTLY FIXED | compute reads entered K-1s regardless of the gate (`withK1` sets the claim); the typed box is only for a K-1 not entered. Screen still shows the box up front and does not show the K-1 amount it already uses. |
| A13 | No result (credit per charger) | REAL (S13) | no binding to Schedule A line 21 / 16. |
| A14 | Help `claimsAltFuelCreditOnReturn` fuel list omits "Any transportation fuel (as defined in section 45Z(d)(5))", compressed / liquefied natural gas; omits the two-/three-wheel charger rule (business property only) | REAL (help, minor) | i8911 p.2 "Alternative fuel" list; "Special rule for electric charging stations for certain vehicles with two or three wheels". |
| A15 | "Date construction began" shown to every homeowner | NOT REAL as a defect (Schedule A line 4 is printed for every property, no "if applicable"); ADAPT: show it after the date placed in service with "(used for the business part)" help - it matters only to line 13 (PWA), business part. Keep asked. |
| A16 | Nickname field on the card | REAL (S speed) | not on the form; title from description. Column stays. |
| A17 | **Form 6251 not attached when only the spouse claims on a joint return**: the Form 6251 trigger reads `claimsAltFuelCreditOnReturn` on the spouse copy (`TaxReturnComputeService.java` :7406-7408), which saves `spouseHasAltFuelCreditInputs` - never true. i6251 2026 Who Must File 3: "You claim ... the personal-use part of the alternative fuel vehicle refueling property credit (Form 8911)" -> attach Form 6251. | REAL (attachment; found with the Form 8834 screen, same line also wrong for 8834) | Spouse-only $3,000 home charger, MFJ -> Form 8911 $900 personal part, no Form 6251 in the return. Fix: read the spouse copy's own key. |

## B. Not checked items

- **States from code:** gate null/No -> nothing saved but the gate; Yes -> K-1 box + property list (no card is added automatically - unlike the clean
  vehicle screen; "Add property"). Per property: tract Yes -> GEOID + permit; business % > 0 -> section 179, PWA (auto Yes before 1/29/2023), registration,
  owner name, owner TIN; business % >= 100 -> main-home question hidden and cleared. "Still to answer" lists date, cost, tract, original use, outside U.S.,
  main home (:398-407) - not GEOID (a Yes with a blank GEOID passes; line 6b blank on the filed schedule - minor, add to the list).
- **yaml vs payload:** 20 `PROPERTY_KEYS` + gate + K-1 key; all in `8911-alt-fuel-credit-taxpayer.yaml` per the V503 notes (owner, coordinates) - not
  compared line by line (time). Compute reads all property keys via `buildForm8911ScheduleAAttachment` / `Form8911Stops` / `ownerAndCoordinates`;
  `propertyNickname` only for card / flag names.
- **Help vs IRS:** A11, A14. `placedInServiceDate` help "ready and available for use ... It must be in 2026 for this return, and no later than June 30,
  2026" - matches. `eligibleCensusTract` "a low-income community or a non-urban census tract (Notice 2024-20, as modified by Notice 2024-64)" - the
  Notices are cited by i8911, the gloss itself is not in i8911 (Notice not on file - not verified). `businessInvestmentUsePercentage` (6%/30%, $100,000,
  30% / $1,000, Schedule 3 line 6j, Form 3800 line 1s) - matches i8911 and 2026 Schedule 3. `coordinates` "They matter most for a property with no street
  address" - inference, IRS silent (form: "Address (if applicable)").

## C. Owner questions (review page)

1. **Latitude / longitude required for a home charger?** IRS: Schedule A line 3 "a Address (if applicable) b Coordinates (i) Latitude (ii) Longitude" -
   no instruction for Schedule A line 3; line 6 uses "the address **or** coordinates on line 3". TurboTax fdi860438: a choice - "Address of the charging
   station." / "Latitude and Longitude of the charging station." H&R Block: no Form 8911. MeF schema not on file. **Verdict: IRS SILENT, only one
   competitor (address OR coordinates) - OPEN FOR THE OWNER.** Recommend: address first (filled from the home address when "at your main home" is Yes),
   coordinates under "Less common" (optional). No field change. Example: 12 Oak St, Austin TX -> no coordinates asked.
2. **Link to the official census tract lookup, or look it up in-app?** IRS names both tools (Census 2020 tract identifier + Appendix B PDF). TurboTax
   links a "How do I find my Census Tracts GEOID?" help. **Verdict: IRS TEXT + TurboTax agree on a link with steps** - put the two links and three steps
   on the screen next to the GEOID box; in-app lookup SKIP (outside service; outstanding "Census-tract GIS lookup - needs an outside lookup service").
3. **Remove the form for 2027?** IRS: no credit for property placed in service after June 30, 2026; unused personal part is lost (no carryover); the
   business part joins the Form 3800 carryforward (handled on General business credit). **SETTLED BY IRS TEXT** - in 2027 nothing can be entered here;
   the screen should not be listed (relevance already needs the situation). Nothing to build for 2026.

## D. Build list

| # | Item | Call |
|---|---|---|
| 1 | Date placed in service: required mark when a cost is entered; blank -> blocking flag (STOP) instead of the advisory | DO - owner decision N-36 (6) already made (A1) |
| 2 | Gate: "Did you have an electric vehicle charger (or other clean-fuel equipment) installed and working between January 1 and June 30, 2026?" | DO (A3) |
| 3 | Spouse joint subtitle with the cutoff; separate-returns test via `householdReturns(...).separateReturns` | DO (A4, A5) |
| 4 | Card order: quick checks first (date working, new, in the U.S., eligible tract + GEOID with Census / Appendix B links), then description, address, cost; knock-out collapses the card with the reason | DO (A6, A7, A11, C2) |
| 5 | Reverse-polarity question reworded with an inverted binding (saved `usedPredominantlyOutsideUs` unchanged) | DO (A8) - UI only |
| 6 | One card level; sub-headings "Does it qualify?", "The equipment", "Business use", "Less common" | DO (A9) |
| 7 | Coordinates, permit number, construction date (when business % = 0), nickname -> "Less common" (closed) | ADAPT - C1 OPEN for coordinates; rest DO |
| 8 | K-1 box to "Less common", shown as "From your Schedule K-1 (<entity>): $X" when an entered K-1 has code AO; typed box only "for a Schedule K-1 you haven't entered" | DO (A12) - read via the computed return or the K-1 entries |
| 9 | Result per property (Schedule A line 21 / 16) | DO if a computed-value read exists, else park |
| 10 | Help: GEOID steps (A11); fuel list + two/three-wheel rule (A14) | DO |
| 11 | Placeholders -> labels / hints (A10); GEOID added to "Still to answer" when the tract is Yes | DO |
| 12 | Rename `line6PlacedInServiceDate` -> line 5 naming in the output model (A2) | DO (output model only; no intake column) - check the preview / PDF map first |
| 13 | Sidebar: "EV charger and fuelling equipment credit" stays (owner table 2026-12-11); the review's "Home EV charger credit" would hide fuel pumps and business chargers | SKIP (later owner rule: names.json) |
| 14 | One list for both spouses on a joint return | NEEDS OWNER (same mechanism question as clean vehicle C5) |
| 15a | Form 6251 trigger reads the spouse copy's `spouseHasAltFuelCreditInputs` (A17; shared fix with Form 8834 report D2) | DO |
| 15 | Standard: no rules in placeholders; Yes always means "qualifies"; a value looked up on a government site gets the link + steps on screen | DO (standard) |

Competitors do better: TurboTax asks address OR coordinates, links GEOID help on the same screen, and shows a credit summary (fdi863479 "Good News: The
personal portion of your Alternative Vehicle Refueling Property Credit is {value}").
Tests pinning today: e2e `alt-fuel-credit-screen.spec.ts`, `alt-fuel-owner-coordinates.spec.ts`, `line8911-alt-fuel-credit.spec.ts`, `form8911-business-credit-3800.spec.ts`, `form8911-passive-k1-credit.spec.ts`, `mfs-spouse-alt-fuel-credit.spec.ts`, `refueling-credit-reduces-depreciation-basis.spec.ts` (not opened); UI
`form-alt-fuel-credit.component.spec.ts`; Java `Form8911Stops` tests / `TaxReturnComputeServiceTest` (8911). Pins likely include the gate text and the
orange warnings.

## E. Not verified
Nothing run. Notice 2024-20 / 2024-64 not on file. MeF schema for Schedule A line 3 not on file. HOH-apart compute path for spouse properties not traced.
yaml not compared line by line. e2e spec names for this screen not listed exactly.
