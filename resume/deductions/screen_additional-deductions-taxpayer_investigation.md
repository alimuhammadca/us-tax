# additional-deductions-taxpayer - investigation (read-only, 2026-12-19)

Code (UI = us-tax-ui/src/app): `forms/form-additional-deductions.component.{ts,html}` (AD), `utils/additional-deductions-screen.ts` (ADS), `data/additional-deductions-help.ts` (H),
`shell/screen-names.data.ts:129-131`. Backend: `Schedule1AComputations`, `Schedule1AStatementCodes`, `Form1098VliVehicles`, `DependentW2Tips`, `AdditionalDeductionsMapper`.
IRS: 2026 i1040gi (IRS draft) Schedule 1-A instructions (pp. 106-110 of the extracted text). Builds on the dependent investigation
(screen_additional-deductions-dependent_investigation.md) and N-84 item 5; its all-copy fixes ("Since 2025" subtitle, lemon-law line into help, MM/DD/YYYY birth date,
Clear naming the vehicles, zero-tip W-2 rows hidden) are in the code now.

Spouse copy `additional-deductions-spouse`: same component. Tips / Overtime / senior only on a joint return or the spouse's own HOH return (`perPersonParts`, AD ts);
otherwise car loan only with the "carOnly" subtitle. Vehicles are per person. Heading and sidebar keep the full "Tips, overtime, car loan interest and senior deduction"
on car-only copies (#9). Dependent copy: car loan only, title "{first}'s car loan interest", Sch C/E/F boxes hidden, own obligor label.

## A. Possible defects
| # | Item | Verdict | Evidence / example |
|---|---|---|---|
| 1 | Typed W-2 overtime box | REAL (figure) - partly fixed | S-3 added a note and an "is not used" warning (html:155-156) when statements carry TT. Still: (a) the box shows when a W-2 is on file; (b) with W-2s on file but **no code TT**, a typed amount **is used** with only an advisory (Schedule1AStatementCodes:241-253). 2026 i1040gi Line 16: "Enter on line 16 only the qualified overtime compensation amount that is reported on Form W-2, box 12 with code 'TT'." Example: W-2 on file, no TT, typed $2,000 -> Sch 1-A line 16 $2,000 (IRS: $0) |
| 2 | Spouse subtitle promises tips / overtime | ALREADY FIXED | H:53-57 'carOnly' |
| 3 | W-2 row with $0.00 code TP | ALREADY FIXED | AD ts:419 `codeTp > 0 or box7 > 0` |
| 4 | Date of birth ISO | ALREADY FIXED | `usDateFromIso` in seniorNote |
| 5 | Car-loan Clear wipes vehicles with a generic confirm | ALREADY FIXED | `clearQuestion` AD ts:580 names the vehicles |
| 6 | Help icon touching the link | Likely fixed (`&ngsp;` html:19) | not seen live |
| 7 | **Family Head / spouse W-2 code TP tips not counted unless two questions are answered** | REAL (figure) | Schedule1AComputations:297-300 needs ReceivedQualifiedTips = Yes and TippedOccupationConfirmed = Yes; only the dependent's copy is pre-set from a W-2 with code TP and a listed box 14b code (DependentW2Tips:30-31); overtime is pre-set from TT (Schedule1AStatementCodes:217). No flag found when code TP is on file and the screen is blank. Example: W-2 code TP $3,400, box 14b a listed code, screen untouched -> tips deduction $0 (about $408 of tax at 12%) |
| 8 | Form 1098-VLI vehicles are not shown on the screen | REAL (flow) - N-84 (5) | Backend adds each statement VIN as a vehicle (Form1098VliVehicles) but personal use and "you took out the loan" stay blank; its flag says "add it ... with the same VIN" (:151) - the user must retype a vehicle the app holds. AD ts loads only W-2 and 1099 statements (:395, :445) |
| 9 | Heading / sidebar name on car-only copies (MFS, spouse not joint) | REAL (low) | AD ts heading; screen-names.data.ts:129-130. The dependent copy got its own name |
| 10 | Senior box for people under 65 | REAL (relevance) | seniorNote "... under 65 ... - no senior deduction" |
| 11 | "Who can take them" foreign / territory note to everyone | REAL (relevance) | html:32-36 |
| 12 | Interest on Schedule C / E / F boxes on every vehicle | REAL (relevance) | `showDeductedBoxes` true for every non-dependent copy |
| 13 | Overtime note shows box 1 wages | REAL (low) | html:158; the code TT per W-2 is the figure that counts (#1) |
| 14 | Vehicle conditions after VIN / interest / date | REAL (flow; N-84 (5), all copies) | html:203-229 |
| 15 | "Was the loan taken out by the buyer (in their name)?" / "Did the buyer take over this loan..." - third person on the Family Head copy | REAL (word rule "you") | ADS:37, html:231; 2026 i1040gi Part IV: the deduction belongs to the person responsible for the loan |
| 16 | Intake yaml lacks `w2TipAmounts`, `tip1099PartAmounts` (V647) | REAL (docs) | payload AD ts:660 vs yamls/13b-additional-deductions-taxpayer.yaml |
| 17 | Gate wording "qualified" / "(overtime the FLSA requires)" | NOT a defect - language (D) | IRS term is right; plain wording wanted |

REAL: 11 (#1, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16).

## B. Not checked -> checked
- **States.** Gate key `hadAdditionalDeductions` (spouse `spouseHasAdditionalDeductionInputs`). Tips Yes opens occupation + SSTB Yes/No, the W-2 TP list (with a "part in the listed
  occupation" box for a 000-beside-listed W-2), the mixed-code 1099 list, the 1099-marked-as-tips list (tips part, business pick when more than one business), the typed own-business
  tips, territory part, and the business net-income cap only when it can't be worked out. Overtime Yes opens two typed boxes (+ territory). Car loan Yes opens vehicle sections; VIN and
  loan date marked required once interest > 0; six conditions marked while none is No; "No" on "taken out by the buyer" opens the after-death question; refinance opens 3 boxes.
- **yaml vs payload:** all 11 person keys, `hadAdditionalDeductions`, `paidCarLoanInterestOnNewVehicle`, `carLoanVehicles` (incl. `vehicleObligorAfterDeath`,
  `vehicleOldLoanOriginationDate`) and `tip1099Amounts` are documented; missing: `w2TipAmounts`, `tip1099PartAmounts`. Compute reads the gate, the per-person keys, the vehicle keys
  and the three lists (Schedule1AStatementCodes / Schedule1AComputations). No orphan found.
- **Help vs IRS 2026.** Tips "Form W-2, box 12, with code 'TP'" - right; overtime help `overtimeW2` "Only the qualified overtime your employer reports in Form W-2 box 12 with code TT" -
  right, but the screen then still offers a typed W-2 box (#1). FLSA "half" portion - matches i1040gi ("generally means the 'half' portion of 'time-and-a-half'"). Car loan: VIN on the
  return, lemon-law substitute VIN - match. Final assembly: i1040gi "You can rely on that information label. You can also rely on the vehicle's plant of manufacture as reported in the
  VIN. The VIN Decoder website for the National Highway Traffic Safety Administration provides plant of manufacture information". No wrong sentence found in the keys read
  (limits, receivedTips, occupation, receivedOvertime, overtimeW2, carLoan, senior).

## C. Owner questions on the page
1. **Stop asking W-2 overtime when a W-2 is on file.** IRS: line 16 "only ... reported on Form W-2, box 12 with code 'TT'"; line 18 "only ... Form 1099-NEC, box 1d; or Form 1099-MISC,
   box 14"; Form 8919 filers put the 1099 overtime on line 16. TurboTax: not in the TY2024 studies. H&R Block 2025 (AdditionaDed): explains the "more than your standard hourly rate"
   rule and asks the amount (2025 had no code TT). **SETTLED BY IRS TEXT.** Recommend: per-W-2 read-only TT rows; typed W-2 box only when no Form W-2 of that person is on file;
   compute counts a typed W-2 amount only in that case (#1b). Example: W-2 TT $1,250 -> row "$1,250 - counted", no box.
2. **Tipped-occupation pick list, read from W-2 box 14b.** IRS: 2026 Form W-2 box 14b carries the Treasury Tipped Occupation Code; i1040gi: only tips "received in an occupation on the list"
   count; the list (TTOC, title, description) is at IRS.gov. H&R Block: states the rule and links "View list of qualifying professions" (no pick list found). TurboTax: not found.
   **Box 14b part SETTLED BY IRS TEXT; pick list OPEN.** Recommend: pre-answer gate + occupation from a W-2 with code TP and a listed box 14b code (as DependentW2Tips does; fixes #7);
   ask only without a W-2 code; a pick list of TTOC titles that sets the same Yes / No (no new field) - ADAPT.
3. **"Assembled in the U.S." from the VIN's first character.** IRS: rely on the window label or the plant of manufacture in the VIN (NHTSA decoder) - the plant is not the first character.
   H&R Block help: "Your VIN should start with 1, 4, 5, or 7 to indicate U.S. assembly" + decoder link (hint only). Form 1098-VLI box 7 already answers it (Form1098VliVehicles).
   **IRS TEXT: first character is not the test.** Recommend: a hint under the question ("VINs starting 1, 4 or 5 are usually U.S.-built - check the window sticker"), never an
   automatic answer; Form 1098-VLI box 7 pre-answers (done in compute; show it).
4. **Senior line for under-65.** IRS silent (UI); H&R Block lists "Enhanced deduction for Seniors" as a tick, no under-65 message found. **OPEN, low.** Recommend: say nothing under 65;
   keep the missing-birth-date and ITIN lines.
5. **Rename the sidebar item.** ALREADY DONE by the names table ("Tips, overtime, car loan interest and senior deduction", screen-names.data.ts:129) - owner table wins; only #9 remains.

## D. Build list
| Item | Call |
|---|---|
| Seed taxpayer / spouse tips gate + occupation from W-2 code TP with a listed box 14b code (compute, like DependentW2Tips) and show them answered with the reason | DO (IRS: box 14b; no new field) |
| Overtime: per-W-2 TT rows read-only; typed W-2 box only with no W-2 on file; compute ignores a typed W-2 amount when a W-2 of that person is on file | DO (IRS wins) |
| Form 1098-VLI vehicles shown as cards ("from your Form 1098-VLI", VIN / interest / date / new / U.S. read-only), asking only personal use and "is the loan in your name" | DO (N-84 (5); reads `1098-vli` statements, no new field) |
| Vehicle card order: new? personal use? assembled in the U.S.? -> then VIN, date, interest; one checklist of conditions (all copies) | DO (N-84 (5)) |
| Vehicles inside the Car loan section; Remove only (no per-vehicle Clear) | DO |
| Remove the "Senior deduction" box under 65 and "Who can take them" unless MFS / ITIN / an exclusion exists; one result line instead | DO |
| Sch C / E / F boxes only when the return has a business, rental or farm screen with data, else one Yes/No "Did you also deduct part of this interest for a business, rental or farm?" | DO (keep a saved amount visible) |
| Label "Is the loan in your name (you must pay it)?" and "Did you take over this loan because the person who took it out died?" | DO |
| Gates: "Were you paid tips in 2026?" / "Were you paid overtime in 2026?" with "qualified" in help | DO (follow-ups still apply every IRS condition) |
| SSTB question as a tick list of fields + "None of these" (sets the same boolean) | ADAPT (no new field) |
| Heading / names.json for car-only copies ("Car loan interest") | DO (names table + gen.py) |
| Drop the box-1-wages overtime note | DO |
| Result lines from the last calculation (tips / overtime / car loan / senior counted) | DO (H&R Block has the same summary, AdditionaDed "Deductible No Tax on Tips $ ... Total deduction $") |
| Pre-open parts from the What happened ticks (tips, overtime, car loan, 65+) | ADAPT (checklist 29) |
| yaml: add w2TipAmounts, tip1099PartAmounts | DO |
| VIN first-character hint | DO (hint only, C3) |
| Shared VIN control with Clean vehicle credit / Noncash charity | NEEDS OWNER (bigger) |
| Competitors do better: H&R Block's opening tick list of the four deductions and its closing per-part summary. |

Pinning: e2e additional-deductions-screen, additional-deductions-1099-tips-part, additional-deductions-w2-tips-part, additional-deductions-tips-per-business,
line13b-additional-deductions, line14-total-deductions, line15-taxable-income, mfs-spouse-additional-deductions, open-questions-b68-car-loan-business-share,
open-questions-b86-schedule1a-tips-lines, open-questions-batch47, owner-answers-batch1207, owner-answers-d26-batch5, schedule1a-territory-excluded-tips-overtime,
statement-1098-vli, sidebar-relevant-screens, dependent-own-inputs, ty2026-ui-dependent-tab. Unit: form-additional-deductions.component.spec, screen-names.spec;
backend Schedule1A* tests, Line10/13 API tests.

## E. Not verified
Nothing run. #7's missing flag (searched "code TP" flags only), whether production lists the screen for a W-2 with code TP and no tick, #6 layout, the help popups not listed in B,
TurboTax (TY2024 has no Schedule 1-A), the H&R Block overtime entry screen beyond its intro text.
