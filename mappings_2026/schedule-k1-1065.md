# Schedule K-1 (Form 1065) - Partner's Share of Income, Deductions, Credits, etc.

Tax year 2026. Where every box goes on the 2026 return and what the app does with it. Related: `C:/us-tax/lines_2026/forms/schedule-e.md`
(Part II), `forms/8582.md`, `forms/6198.md`; the screen-slot map: `schedule-k1-1065-slot-map-correct.md`.
Paths are relative to `C:/us-tax`. `MS` = `us-tax-be/src/main/java/com/ustax/microservices/`; `TRCS` = `MS/TaxReturnComputeService.java`;
`MAP` = `MS/statement/ScheduleK1Form1065Mapper.java`. As of 2026-12-06 (read-only step).

---

## 1. What this statement is

A partnership gives each partner a Schedule K-1 (Form 1065) with the partner's share of its income, deductions and credits; the partner
reports each item where the instructions say and does not attach the K-1 (`i1065sk1.pdf p. 1`). Sources:
`docs/IRS-Forms/2026/f1065sk1.pdf` (**IRS final 2026**, created 3/24/26, same boxes as 2025) and `docs/books/2026/i1065sk1.pdf` (2026
Partner's Instructions, **IRS draft**, 36 pages). What's New 2026 (`i1065sk1.pdf p. 1`): gambling losses changed by P.L. 119-21 (90%
limit); box 15 code AH retitled "Employer-provided childcare credit"; box 13 code X includes qualified sound recording production
expenses; box 19 distributions separately coded (codes A-G); box 20 code ZZ includes the section 1062 farmland-sale installment election.

Losses are limited in order: basis, at risk, passive activity, excess business loss (`i1065sk1.pdf p. 8-10`).

Whose K-1: `recipientTIN` / item E; on an MFS leg the other spouse's K-1s are dropped; community-property shares are split
(`CommunityProperty`); `ReturnStatementOwners` gives each return its own statements.

## 2. Box by box

| Box | IRS caption | App field | Where it goes (IRS 2026) | What the app does | Status |
|---|---|---|---|---|---|
| A / B | Partnership EIN; name and address | `part1APartnershipEin`, `part1BPartnershipNameAddressCityStateZip` | Schedule E line 28 (a), (d) | Line 28 name / EIN (`ScheduleEParts.java:315-316`); QBI key; Form 8990 rows | Match |
| D | PTP | `part1DPubliclyTradedPartnership` | PTP rules, per PTP (`i8582.pdf p. 15-16`) | `K1PassiveClasses` | Match |
| E / F | Partner TIN; name | `part2EPartnerSsnOrTin` (-> `recipientTIN`), `part2FPartnerNameAddressCityStateZip` | Whose K-1 | Person filter | Match |
| G | General / limited partner | `part2GGeneralPartnerOrLlcMemberManager`, `part2GLimitedPartnerOrOtherLlcMember` | Limited partner: no active participation (`i8582.pdf p. 4`) | `K1PassiveClasses`, `K1TypedCarryovers` | Match |
| H1-I2, J, M, N | Partner type, percentages, built-in gain, 704(c) | `part2H*`, `part2I*`, `part2J*`, `part2M*`, `part2N*` | Informational | Stored | Not used |
| K1 / K2 / K3 | Liabilities (nonrecourse, QNF, recourse) | `part2K1*`, `part2K2*`, `part2K3*` | Basis and at risk | At risk (`K1AtRisk`), basis roll (`PartnershipBasisRoll`) | Match |
| L | Capital account | `part2L*` | Basis / at risk | Capital contributed in basis and at risk | Match |
| - | Material participation (app question); professional 500-hour safe harbor | `materiallyParticipatedInActivity`, `reProNiitSafeHarbor500Hours` | Passive vs nonpassive (`i1065sk1.pdf p. 14`); Form 8960 | Blank or No = passive (`K1ParticipationBlank`, blocking until answered) | Match |
| 1 | Ordinary business income (loss) | `part3Line1OrdinaryBusinessIncomeLoss` | Schedule E line 28 (`i1065sk1.pdf p. 14`) | After basis (`PartnershipBasisLimit`), at risk, passive; Part II row | Match |
| 2 | Net rental real estate income (loss) | `part3Line2NetRentalRealEstateIncomeLoss` | Schedule E line 28; Form 8582 Part IV with active participation; nonpassive for a materially participating professional (`p. 14`) | `K1PassiveClasses` | Match |
| 3 | Other net rental income (loss) | `part3Line3OtherNetRentalIncomeLoss` | Schedule E line 28, passive (`p. 14`) | Passive pool | Match |
| 4a / 4b / 4c | Guaranteed payments | `part3Line4aGuaranteedPaymentsForServices`, `...4b...`, `part3Line4cTotalGuaranteedPayments` | Schedule E line 28 column (k), nonpassive (`p. 15`) | `K1PassThroughAmounts.guaranteedPayments` (4c, else 4a + 4b) | Match |
| 5 | Interest | `part3Line5InterestIncome` | Form 1040 line 2b, Schedule B (`p. 15`) | Schedule B item | Match |
| 6a / 6b / 6c | Dividends; qualified; equivalents | `part3Line6aOrdinaryDividends`, `part3Line6bQualifiedDividends`, `part3Line6cDividendEquivalents` | Lines 3b / 3a; 6c not reported (`p. 15`) | 3b less PTEP, 3a; 6c unused | Match |
| 7 | Royalties | `part3Line7Royalties` | Schedule E line 4 (`p. 15`) | Part I column "From Schedule K-1"; Schedule 1 line 5 | Match |
| 8 / 9a / 9b / 9c | Capital gains | `part3Line8...`, `part3Line9a...`, `part3Line9b...`, `part3Line9c...` | Schedule D lines 5 / 12; 28% and section 1250 worksheets (`p. 15-16`) | Schedule D (`CapitalOwnStatements`) | Match |
| 10 | Net section 1231 gain (loss) | `part3Line10NetSection1231GainLoss` | Form 4797 line 2; passive via Form 8582 (`p. 16`) | `K1PassThroughAmounts`, `K1Passive1231` | Match |
| 11 | Other income (loss), 2 rows | `part3Line11Code/Amount`, `part3Line11Row2Code/Amount` | By code (`p. 16-18`) | `K1CodedItems.withOtherIncome`, Form 6781 (C), Form 4797 (L, R); advisories | **Status 2026-12-07: D26-k1-1065-1: Owner decision (Q-D26-k1-gambling)** (was: Match except code K in a gambling business (D26-k1-1065-1)) |
| 12 | Section 179 deduction | `part3Line12Section179DeductionAmount` | Form 4562 line 6 (`p. 18`) | `K1Section179`, Schedule E column (j) | Match |
| 13 | Other deductions, 3 rows | `part3Line13Row1Code/Amount` ... `Row3` | By code (`p. 18-21`) | `K1CodedItems` (A-G Schedule A, H Form 4952, K Form 8990, L not for Form 1040 filers, M, N, O ...) | Match |
| 14 | Self-employment earnings, 2 rows | `part3Line14Code` / `part3Line14SelfEmploymentEarningsLossAmount`, `part3Line14Row2*` | A Schedule SE; B line 42 / Form 2210-F; C gross nonfarm (`p. 21`) | `K1Form1065Rows.box14A`, `K1SeGross`, `Form2210FGrossIncome` | Match |
| 15 | Credits, 2 rows | `part3Line15Row1*`, `part3Line15Row2*` | By code (`p. 22-24`) | `K1CodedItems` credits, `K1PartIIICredits`, Form 3800 | Match |
| 16 | Schedule K-3 attached | `part3Line16ScheduleK3Attached` | Use Schedule K-3 (`p. 24`) | Stored; Form 1116 notice | Match |
| 17 | AMT items, 3 rows | `part3Line17Code/...Amount`, `part3Line17Row2*`, `part3Line17Row3*` | Form 6251 (`p. 24`) | AMT readers, `K1AmtCodes` | Match |
| 18 | Tax-exempt income / nondeductible expenses, 3 rows | `part3Line18Row1-3*` | A line 2a; B, C basis (`p. 24-25`) | `K1TaxExemptInterest`; basis roll | Match |
| 19 | Distributions, 2 rows | `part3Line19Row1-2*` | Basis; excess over basis is gain (`p. 25-27`) | Basis roll subtracts codes A and C only | **Status 2026-12-07: D26-k1-1065-2: Fixed be b91b7672; D26-k1-1065-3: Fixed (e4a3a1c6)** (was: D26-k1-1065-2 (F, G); D26-k1-1065-3 (gain)) |
| 20 | Other information, 4 rows | `part3Line20Row1-4*` | By code (`p. 27-32`) | `K1OtherInformation` (A / B Form 4952, Z QBI, AQ SE, B line 42 ...), advisories | Match |
| 21 | Foreign taxes | `part3Line21Row1Amount` | Use Schedule K-3, not this box (`p. 32`) | Notice only (`Form1116Inputs.java:300`) | Match |
| 22 / 23 | More than one activity (at risk / passive) | `part3Line22...`, `part3Line23...` | Statement (`p. 32`) | Stored; one row per K-1 | Not used (statement detail not entered) |
| - | Header (final, amended, tax year) | `headerFinalK1`, `headerAmendedK1`, `headerTaxYear*` | Informational | Stored | Not used |

## 3. Checkboxes and codes

Code destinations follow the 2026 draft (`K1CodedItems.java:15-25` records the 2026-12-04 check). Box 11: A line 8z, C Form 6781, E line
8c, J line 8z, K gains line 8b / losses Schedule A line 17a, L / R Form 4797, others advisory. Box 13: A-G Schedule A lines 11 / 12, H Form
4952, K Form 8990, L "doesn't apply to Form 1040 filers" (2026), O Form 2441, X (sound recording, 2026) advisory. Box 14: A, B, C. Box 15:
credits by code (AH childcare, 2026 title). Box 19: A cash, B section 737, C other property, D deemed (liabilities), E reserved, F / G for
services (2026). Box 20: Z QBI, AQ, ZZ (section 1062 election, 2026) advisory.

## 4. Questions the app asks with this statement

Material participation (and real estate professional safe harbor); on the Suspended passive losses screen: per-K-1 prior passive and
at-risk losses, starting basis (rolled forward next year), disposed in full.

## 5. Differences from the IRS instructions

| Id | Difference | Status |
|---|---|---|
| D26-k1-1065-1 | Box 11 code K of a partnership **in the trade or business of gambling** belongs on Schedule E line 28 column (k) / (i) (`i1065sk1.pdf p. 17`; `i1040se.pdf p. 12`); the app always uses Schedule 1 line 8b / Schedule A line 17a | **Status 2026-12-07: D26-k1-1065-1: Owner decision (Q-D26-k1-gambling)** (was: Owner decision (new question)) |
| D26-k1-1065-2 | Box 19 codes F and G (2026: distributions for services) are not subtracted in the basis roll (`PartnershipBasisRoll.java:54`), so the basis that limits losses is too high | **Status 2026-12-07: D26-k1-1065-2: Fixed be b91b7672** (was: Deviation - fix pending) |
| D26-k1-1065-3 | Cash / marketable-security distributions over basis are gain (Form 8949 / Schedule D) (`i1065sk1.pdf p. 25`) - not figured | **Status 2026-12-07: D26-k1-1065-3: Fixed (e4a3a1c6)** - rolled basis only; long-term box F row + advisory (was: Not supported) |

The 2025 deviations (D-k1-1065-1 slot map, -2 guaranteed payments, -4 / -5 / -6 coded boxes, -8 box 20, -9 blank TIN) are fixed.

## 6. IRS sources

- `docs/IRS-Forms/2026/f1065sk1.pdf` (2026, final).
- `docs/books/2026/i1065sk1.pdf` p. 1, 8-10, 14-32 (2026 draft).
- `docs/books/2026/i1040se.pdf` p. 10-13; `docs/books/2026/i8582.pdf` p. 4, 15-16 (2026 drafts).
