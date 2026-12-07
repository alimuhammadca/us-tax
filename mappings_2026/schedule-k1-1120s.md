# Schedule K-1 (Form 1120-S) - Shareholder's Share of Income, Deductions, Credits, etc.

Tax year 2026. Where every box goes on the 2026 return and what the app does with it. Related: `C:/us-tax/lines_2026/forms/schedule-e.md`
(Part II), `forms/8582.md`, `forms/6198.md`.
Paths are relative to `C:/us-tax`. `MS` = `us-tax-be/src/main/java/com/ustax/microservices/`; mapper
`MS/statement/ScheduleK1Form1120sMapper.java`; UI `us-tax-ui/src/app/forms/form-schedule-k1-1120s.component.ts`. As of 2026-12-06.

---

## 1. What this statement is

An S corporation gives each shareholder a Schedule K-1 (Form 1120-S) with the shareholder's pro rata share of its items. Sources:
`docs/IRS-Forms/2026/f1120ssk.pdf` (2026, **IRS draft**, created 4/23/26 - same boxes as 2025) and `docs/books/2026/i1120ssk.pdf` (2026
Shareholder's Instructions, **IRS draft**, 21 pages). Losses and deductions are limited first by stock and debt basis (Form 7203), then
at risk, passive, excess business loss (`i1120ssk.pdf p. 2-3`). S corporation income is not SE income.

## 2. Box by box

| Box | IRS caption | App field | Where it goes (IRS 2026) | What the app does | Status |
|---|---|---|---|---|---|
| A / B | Corporation EIN, name | `part1ACorporationEin`, `part1BCorporationNameAddressCityStateZip` | Schedule E line 28 (a), (d) | Line 28 row (`ScheduleEParts.java:339-340`), QBI key | Match |
| C, D, G, H | IRS center, shares, allocation % | `part1C*`, `part1D*`, `part2GCurrentYearAllocationPercentage`, `part2H*` | Informational | Stored | Not used |
| E / F1-F3 | Shareholder number, name, entity | `part2EShareholderIdentifyingNumber` (-> `recipientTIN`), `part2F*` | Whose K-1 | Person filter | Match |
| I | Loans from shareholder | `part2ILoansFromShareholderBeginning/Ending` | Debt basis (Form 7203) | Stored; basis is the typed `shareholderStockAndDebtBasis` | Match (basis typed) |
| - | Stock and debt basis before losses (app field) | `shareholderStockAndDebtBasis` | Form 7203 | `SCorpBasisLimit` (box 1 and coded losses pro rata) | **Status 2026-12-07: D26-k1-1120s-2: Fixed be 8b52a08a** (was: Match; advisory years text D26-k1-1120s-2) |
| - | Material participation; professional safe harbor | `materiallyParticipatedInActivity`, `reProNiitSafeHarbor500Hours` | Passive or not (`i1120ssk.pdf p. 6`) | Blank / No = passive | Match |
| 1 | Ordinary business income (loss) | `part3Line1OrdinaryBusinessIncomeLoss` | Schedule E line 28 (`p. 6`) | Basis, passive; Part II row "S" | Match |
| 2 / 3 | Net rental real estate; other net rental | `part3Line2...`, `part3Line3...` | Schedule E line 28, passive / allowance / professional (`p. 6`) | `K1PassiveClasses` | Match |
| 4 | Interest | `part3Line4InterestIncome` | Line 2b, Schedule B (`p. 7`) | Schedule B | Match |
| 5a / 5b | Dividends; qualified | `part3Line5aOrdinaryDividends`, `part3Line5bQualifiedDividends` | Lines 3b / 3a (`p. 7`) | Less PTEP | Match |
| 6 | Royalties | `part3Line6Royalties` | Schedule E line 4 (`p. 7`) | Part I "From Schedule K-1" column | Match |
| 7 / 8a / 8b / 8c | Capital gains | `part3Line7...`, `part3Line8a...`, `part3Line8b...`, `part3Line8c...` | Schedule D, worksheets (`p. 7-8`) | Schedule D | Match |
| 9 | Net section 1231 gain (loss) | `part3Line9NetSection1231GainLoss` | Form 4797 (`p. 8`) | `K1PassThroughAmounts`, `K1Passive1231` | Match |
| 10 | Other income (loss), rows | `part3Line10RowNCode/Amount` | By code (`p. 8-10`) | `K1CodedItems` (A 8z, C 6781, E 8o, F / G 8n, J 8z, K 8b / 17a) | **Status 2026-12-07: D26-k1-1120s-1: Owner decision (Q-D26-k1-gambling)** (was: Match except code K in a gambling business (D26-k1-1120s-1)) |
| 11 | Section 179 deduction | `part3Line11Section179Deduction` | Form 4562 (`p. 10`) | `K1Section179`, Schedule E column (j) | Match |
| 12 | Other deductions, rows | `part3Line12RowNCode/Amount` | By code (`p. 10-12`) | `K1CodedItems` (A-G Schedule A, H Form 4952, L Schedule A ...) | Match |
| 13 | Credits, rows | `part3Line13CreditsRowNCode/Amount` | By code (`p. 12-15`) | `K1CodedItems`, `K1PartIIICredits` | Match |
| 14 | Schedule K-3 attached | `part3Line14ScheduleK3Attached` | Schedule K-3 | Stored | Match |
| 15 | AMT items | `part3Line15AmtRowNCode/Amount` | Form 6251 (`p. 15`) | `K1AmtCodes`, AMT readers | Match |
| 16 | Items affecting basis (5 rows; row 5 saved as `part3Line17OtherInformationRow1`) | `part3Line16ItemsAffectingBasisRowN*` | A line 2a; B-C basis; D distributions (excess over basis = gain, `p. 15`); F foreign taxes -> Schedule K-3 | `K1TaxExemptInterest` (A), Form 1116 notice (F) | **Status 2026-12-07: D26-k1-1120s-3: Deferred (outstanding 1F 100)** (was: Code D excess: D26-k1-1120s-3) |
| 17 | Other information (rows 2-11) | `part3Line17OtherInformationRowNCode/Amount` | By code (`p. 15-18`); AN gross farming / fishing -> Schedule E line 42 | `K1OtherInformation`, `K1QbiInputs` (V), `Form2210FGrossIncome` (AN) | Match |
| 18 / 19 | More than one activity | `part3Line18...`, `part3Line19...` | Statement | Stored | Not used |

## 3. Checkboxes and codes

Codes follow the 2026 draft (checked 2026-12-04, `K1CodedItems.java:15-25`). Box 10 K: "If the corporation was engaged in the trade or
business of gambling, (a) enter gambling winnings in column (k) of Schedule E (Form 1040), line 28; and (b) deduct gambling losses (to
the extent of winnings) in column (i)" (`i1120ssk.pdf p. 9`).

## 4. Questions the app asks with this statement

Material participation; stock and debt basis before losses; per-K-1 prior passive / at-risk losses and disposition (Suspended passive
losses screen).

## 5. Differences from the IRS instructions

| Id | Difference | Status |
|---|---|---|
| D26-k1-1120s-1 | Box 10 code K from a corporation in the gambling business goes on Schedule E line 28; the app always uses Schedule 1 line 8b / Schedule A line 17a | **Status 2026-12-07: D26-k1-1120s-1: Owner decision (Q-D26-k1-gambling)** (was: Owner decision (new question)) |
| D26-k1-1120s-2 | Advisory `SCORP_LOSS_LIMITED_BY_BASIS` says "not deductible in 2025; it carries to 2026" (`SCorpBasisLimit.java:30-33`) - fixed years | **Status 2026-12-07: D26-k1-1120s-2: Fixed be 8b52a08a** (was: Deviation - fix pending (text)) |
| D26-k1-1120s-3 | Box 16 code D distributions over stock basis are capital gain (`i1120ssk.pdf p. 15`) - not figured | **Status 2026-12-07: D26-k1-1120s-3: Deferred - needs a stock-basis-before-distributions field (owner question Q-D26-k1-3, outstanding 2A-2)** (was: Not supported) |

The 2025 deviations D-k1-1120s-1 ... -7 are fixed (row map, coded boxes, box 17 codes, basis).

## 6. IRS sources

- `docs/IRS-Forms/2026/f1120ssk.pdf` (2026 draft).
- `docs/books/2026/i1120ssk.pdf` p. 2-3, 6-18 (2026 draft).
- `docs/books/2026/i1040se.pdf` p. 10-13 (2026 draft).
