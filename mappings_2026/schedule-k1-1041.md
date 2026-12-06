# Schedule K-1 (Form 1041) - Beneficiary's Share of Income, Deductions, Credits, etc.

Tax year 2026. Where every box goes on the 2026 return and what the app does with it. Related: `C:/us-tax/lines_2026/forms/schedule-e.md`
(Part III).
Paths are relative to `C:/us-tax`. `MS` = `us-tax-be/src/main/java/com/ustax/microservices/`; mapper
`MS/statement/ScheduleK1Form1041Mapper.java`; helper `MS/K1Form1041Items.java`; UI `us-tax-ui/src/app/forms/form-schedule-k1-1041.component.ts`.
As of 2026-12-06.

---

## 1. What this statement is

An estate or trust gives each beneficiary a Schedule K-1 (Form 1041) with the beneficiary's share of its income, deductions and
credits; page 2 of the K-1 summarizes where each item goes. Sources: `docs/IRS-Forms/2026/f1041sk1.pdf` (2026, **IRS draft**, created
5/22/26 - same boxes as 2025) and `docs/books/2026/i1041sk1.pdf` (2026 Instructions for a Beneficiary Filing Form 1040, **IRS draft**,
Aug 13, 2026, 5 pages). Attach the K-1 only when box 13 code B (backup withholding) is used (`i1041sk1.pdf p. 1`).

## 2. Box by box

| Box | IRS caption | App field | Where it goes (IRS 2026) | What the app does | Status |
|---|---|---|---|---|---|
| A / B / C | EIN, name, fiduciary | `part1AEstateOrTrustEin`, `part1BEstateOrTrustName`, `part1CFiduciaryNameAddress` | Schedule E line 33 (a), (b) | Line 33 row (`ScheduleEParts.java:350-359`) | Match |
| D / E | Form 1041-T; final year | `part1DForm1041tFiled/DateFiled`, `part1EFinalForm1041` | 1041-T needed for box 13 A; final year for box 11 | Stored | Not used (informational) |
| F / G / H | Beneficiary number, name, domestic / foreign | `part2F...` (-> `recipientTIN`), `part2G...`, `part2H*` | Whose K-1 | Person filter | Match |
| 1 | Interest | `part3Line1InterestIncome` | Line 2b, Schedule B (`p. 2`) | Schedule B | Match |
| 2a / 2b | Dividends; qualified | `part3Line2aOrdinaryDividends`, `part3Line2bQualifiedDividends` | Lines 3b / 3a (`p. 2`) | Schedule B / line 3a | Match |
| 3 / 4a / 4b / 4c | Capital gains | `part3Line3NetShortTermCapitalGain`, `part3Line4a...`, `part3Line4b28PercentRateGain`, `part3Line4c...` | Schedule D lines 5 / 12; worksheets (`p. 2`) | Schedule D | Match |
| 5 | Other portfolio and nonbusiness income | `part3Line5OtherPortfolioAndNonbusinessIncome` | Not passive; Schedule E Part III (`p. 2`; `i1040se.pdf p. 13`) | Line 33 column (f) (`K1Form1041Items.box5`) | Match |
| 6 | Ordinary business income | `part3Line6OrdinaryBusinessIncome` | Schedule E Part III; passive rules (`p. 2`) | Less box 9 (`box6Net`); passive or nonpassive by the participation answer | Match |
| 7 / 8 | Net rental real estate; other rental | `part3Line7NetRentalRealEstateIncome`, `part3Line8OtherRentalIncome` | Schedule E Part III, passive (`p. 2`) | Passive pool (`rentalNet`) | Match |
| 9 | Directly apportioned deductions, rows | `part3Line9DirectlyApportionedDeductionsRowN*` | Per activity in boxes 5-8 by statement (`p. 2`) | All taken off box 6 | Limit (statement split not entered) |
| 10 | Estate tax deduction | `part3Line10EstateTaxDeduction` | Schedule A line 17e (2026) (`p. 2`) | Schedule A line 17e (V641) | Match |
| 11 | Final year deductions, rows | `part3Line11FinalYearDeductionsRowN*` | A Schedule 1 line 24k; B Schedule A; C / D Schedule D lines 5 / 12; E line 8a; F Form 6251 line 2f (`p. 2-3`) | `Schedule1Computations` (A), `K1Form1041Items.box11B` (B), `LowIrsFixesChunk1` (C, D), `K1Form1041Items` (E, F) | Match |
| 12 | AMT items, rows | `part3Line12AlternativeMinimumTaxAdjustmentRowN*` | Form 6251 line 2j; J Form 8801 (`p. 3`) | AMT readers, `Form8801PriorYearLines` | Match |
| 13 | Credits, rows | `part3Line13CreditsAndCreditRecaptureRowN*` | A estimated tax payment made January 15, 2027 (line 26); B line 25c; others Form 3800 (`p. 3`) | `withBox13EstimatedTax` (fourth installment), backup withholding, credits | Match |
| 14 | Other information, 6 rows | `part3Line14OtherInformationRowN*` | A line 2a; E Form 4952; F Schedule E line 42; H Form 8960 line 7; I QBI; ZZ (`p. 3-5`) | `K1TaxExemptInterest`, `K1OtherInformation`, `Form2210FGrossIncome`, `K1QbiInputs` | Match |
| - | Material participation (app question) | `materiallyParticipatedInActivity` | Boxes 6-8 passive rules "haven't yet been issued" for beneficiaries (`p. 2`) | Box 6 passive or nonpassive by the answer (`isPassiveK1`) | Match |

## 3. Checkboxes and codes

See the box 11, 12, 13 and 14 rows above (codes per `i1041sk1.pdf p. 2-5`, unchanged from 2025 apart from the years).

## 4. Questions the app asks with this statement

Material participation; prior passive losses per K-1 (Suspended passive losses screen).

## 5. Differences from the IRS instructions

None new for 2026. The 2025 deviations D-k1-1041-1 ... -11b are fixed (row counts V389, box 13 A / B, box 5 / 7 / 8, box 9, box 11, box 14
codes). Limit: box 9 is taken off box 6 as a whole because the per-activity statement is not entered; with a box 7 / 8 activity the
passive / nonpassive split can differ (total unchanged).

## 6. IRS sources

- `docs/IRS-Forms/2026/f1041sk1.pdf` p. 1-2 (2026 draft).
- `docs/books/2026/i1041sk1.pdf` p. 1-5 (2026 draft).
- `docs/books/2026/i1040se.pdf` p. 13 (2026 draft).
