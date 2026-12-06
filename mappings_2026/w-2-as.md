# Form W-2AS (`w-2-as`) - every box and where it goes

Tax year 2026. Paths are relative to `C:/us-tax`. `TRCS` = `us-tax-be/src/main/java/com/ustax/microservices/TaxReturnComputeService.java`;
`MS` = `us-tax-be/src/main/java/com/ustax/microservices/`; `MAP` = `MS/statement/W2TerritoryMapper.java`;
`UI-T` = `us-tax-ui/src/app/forms/form-w-2-as.component.ts`. Box-by-box destinations of the Form W-2 boxes are in
`mappings_2026/w-2.md`; line 1a rules in `lines_2026/1a.md`.

---

## 1. What this statement is

Form W-2AS, American Samoa Wage and Tax Statement, reports wages paid by an American Samoa employer and the **American Samoa**
income tax withheld: "Form W-2AS is used to report American Samoa wages paid by American Samoa employers ... Do not use these
forms to report wages subject to U.S. income tax withholding" (General Instructions for Forms W-2 and W-3 (2026),
`books/2026/iw2w3.pdf p. 4`). The 2026 form (`IRS-Forms/2026/fw2as.pdf`, IRS final) has the Form W-2 boxes except boxes 8, 10
and 15-20 (`iw2w3.pdf p. 19, p. 24`); box 2 is "Samoa income tax withheld"; box 14 is split into 14a and 14b
(`iw2w3.pdf p. 1`). The Notice to Employee says to file Copy B "with your 2026 American Samoa income tax return"
(`fw2as.pdf p. 5`).

Unlike the Guam and USVI forms, American Samoa wages reach a U.S. return in both cases (Pub. 570, 2025 edition - no 2026
edition yet, `books/p570.pdf p. 16-17`):

- A U.S. citizen or resident alien who is a **bona fide resident of American Samoa** files an American Samoa return and "A U.S.
  tax return reporting income from worldwide sources, but excluding income from sources within American Samoa ... attach a
  completed Form 4563" - wages for services as a U.S. Government employee cannot be excluded (`p570.pdf p. 16`). Social
  security, Medicare and Additional Medicare Tax still apply.
- A U.S. citizen or resident alien who is **not** a bona fide resident files both returns; the U.S. return reports worldwide
  income and "You can take a credit against your U.S. tax liability if you paid income taxes to American Samoa"
  (`p570.pdf p. 17`) - a foreign tax credit.

So for a non-resident the boxes go where the Form W-2 boxes go, except box 2 (American Samoa tax: foreign tax credit, never
line 25a, `iw2w3.pdf p. 18`). For a bona fide resident box 1 is excluded (Form 4563) and boxes 3-7 still count.

**Whose statement it is.** Box a, saved as `employeeSSN`. Stored per household account (table `se_w2_territory`, by
`form_id`). Person filter: `ReturnStatementOwners` (`OWNER_FIELD` `"w-2-as" -> employeeSSN`). A box a that is nobody in the
household raises the blocking `STATEMENT_DOES_NOT_BELONG_TO_FAMILY` (`MS/StatementSsnRules.java:58`).

**How the compute uses it.** `TerritoryW2s.withTerritoryWages` (`MS/TerritoryW2s.java:34-108`, called `TRCS:3607`) appends a
copy of each W-2AS to the W-2 list. For a non-resident the copy keeps every box but box 2, which is moved to
`territoryIncomeTaxWithheld`. When the employee's possession-residence form says "American Samoa" and bona fide resident for
the entire year, the copy (`TerritoryW2s.samoaResidentCopy`, `MS/TerritoryW2s.java:150-170`) has box 1 = 0 and keeps boxes
3-7 and the uncollected-tax codes A, B, M, N, with the advisory `TERRITORY_W2_BONA_FIDE_RESIDENT_LEFT_OFF` ("its social
security and Medicare boxes still count"). The resident's wages are excluded through the possession-residence (Form 4563)
screen, which can be filled from the person's Forms W-2AS.

**What the user sees.** The form-replica screen (`UI-T`), box 2 labelled "Samoa income tax withheld", box 14a /
14b inputs (`UI-T:190-199`). The VOID box of 2025 is gone.

## 2. Box by box

| Box | IRS caption (2026) | App field | Where it goes on the return (IRS) | What the app does | Status |
|---|---|---|---|---|---|
| a | Employee's social security number | `employeeSSN` | Whose statement | Person filter; residence form of that person | Match |
| b / c / d / e / f | EIN; employer's name and address; control number; employee's name and address | `employerEIN`, `employerNameAddress`, `controlNumber`, `employeeFirstName`, `employeeLastName`, `employeeSuffix`, `employeeAddress` | - | EIN / name used as on a Form W-2 (Form 4852 match, duplicate check); rest stored | Not used for amounts |
| 1 | Wages, tips, other compensation | `wagesTipsOtherCompAmount` | Form 1040 line 1a (non-resident, `p570.pdf p. 17`); a bona fide resident excludes it on Form 4563 (`p570.pdf p. 16`) | Non-resident: added through the copy. Resident: copy box 1 = 0; the Form 4563 screen excludes the wages | Match |
| 2 | Samoa income tax withheld | `federalIncomeTaxWithheldAmount` (screen key; stored as `territoryIncomeTaxWithheldAmount`) | Non-resident: foreign tax credit (Form 1116) (`p570.pdf p. 17`) - not line 25a (`iw2w3.pdf p. 18`) | Kept off line 25a. Deducted on Schedule A line 5a when the deductions screen says so (V497, `TerritoryW2s.deductOnScheduleA`); otherwise advisory `TERRITORY_W2_TAX_WITHHELD_NOT_CREDITED` | **Not supported D26-1a-2** (credit; advisory) |
| 3 | Social security wages | `socialSecurityWagesAmount` | As Form W-2 box 3 (Schedule SE line 8a, Forms 4137 / 8919 line 8) | As Form W-2 | Match |
| 4 | Social security tax withheld | `socialSecurityTaxWithheldAmount` | Schedule 3 line 11 excess with more than one employer: "if you are required to file Form 1040 or 1040-SR with the United States, you must claim the excess tax as a credit on Form 1040" (`fw2as.pdf p. 5`) | As Form W-2 box 4 | Match |
| 5 / 6 | Medicare wages and tips / Medicare tax withheld | `medicareWagesAndTipsAmount`, `medicareTaxWithheldAmount` | Form 8959 (`fw2as.pdf p. 5`, Boxes 5, 6) | As Form W-2 | Match |
| 7 | Social security tips | `socialSecurityTipsAmount` | As Form W-2 box 7 | As Form W-2 | Match |
| 8, 10 | (not applicable to Form W-2AS) | - | - | - | n/a |
| 9 | (blank) | - | - | - | n/a |
| 11 | Nonqualified plans | `nonqualifiedPlansAmount` | Schedule 1 line 8t when a distribution in box 1 (`fw2as.pdf p. 5`, Box 11) | As Form W-2 box 11 (off line 1a, on 8t). The "not a distribution" question is on the Form W-2 screen only | Match (see D26-1a-1 for a blank box 11) |
| 12 | Codes | `box12Entries[].code`, `.box12Amount` | As Form W-2 box 12 (`fw2as.pdf p. 5, p. 7`) | As Form W-2 (`w-2.md` section 3) | Match |
| 13 | Statutory employee / Retirement plan / Third-party sick pay | `statutoryEmployee`, `retirementPlan`, `thirdPartySickPay` | As Form W-2 box 13 | As Form W-2 | Match |
| 14a | Other | `box14Other[0].label` (amount read from the text, as on Form W-2) | Information | As Form W-2 box 14a | Match |
| 14b | Treasury Tipped Occupation Code(s) | `box14Other[1].label`, `box14Other[2].label` | Schedule 1-A line 4 (with box 12 code TP) | As Form W-2 box 14b | Match |
| 15-20 | (not on this form) | - | - | - | n/a |

## 3. Checkboxes and codes

Same box 12 codes and box 13 checkboxes as Form W-2 (`fw2as.pdf p. 5, p. 7`; `iw2w3.pdf p. 20-24`); destinations in
`w-2.md` section 3. Codes TA, TP and TT apply to Form W-2AS too (`iw2w3.pdf p. 23`: "(Forms W-2AS, W-2CM, W-2GU, or W-2VI
...)" notes under each).

## 4. Questions the app asks with this statement

| Where | Question | Decides |
|---|---|---|
| Personal - possession residence (taxpayer / spouse) | Which possession; bona fide resident for the entire tax year? "Use these Forms W-2AS" fills the excluded wages | Box 1 on line 1a, or excluded on Form 4563 |
| Deductions - taxes | Deduct territory income tax on Schedule A? | Box 2 on Schedule A line 5a, else advisory |
| Employment form | Wages? Missing W-2? (the territory W-2 counts as a W-2 for the "missing W-2" check once it joins the list) | Line 1a checks |

## 5. Differences from the IRS instructions

| Id | IRS rule | What the app does | Effect |
|---|---|---|---|
| **D26-1a-2** | Pub. 570 (2025) p. 17: a non-resident takes "a credit against your U.S. tax liability" for American Samoa income tax | The tax is not put on Form 1116 (the advisory names Form 1116); the user may deduct it on Schedule A (one or the other) or claim it by hand; an advisory says so | Refund understated unless the user acts. Not supported (advisory). Recorded in `outstanding.md` |

The 2025 deviations D-1a-3 (W-2AS never read) and D-w-2-as-1 (VOID box not saved) are closed: the copy joins the W-2 list
(2026-10-26) and the VOID box was removed from the screen (TY2026 statement clean-up).

## 6. IRS sources

- `IRS-Forms/2026/fw2as.pdf` (2026 Form W-2AS, IRS final): p. 3 (captions), p. 5 (Notice to Employee: American Samoa return, excess
  social security credit; Instructions for Employee: boxes 5, 6, 11, 12), p. 7 (codes continued).
- `books/2026/iw2w3.pdf` (2026, IRS final): p. 1 (box 14a / 14b), p. 4 (territory forms), p. 18 (box 2), p. 19 (boxes 8, 10
  not applicable), p. 23 (codes TA / TP / TT), p. 24 (boxes 15-20 not applicable).
- `books/p570.pdf` (Pub. 570, 2025 edition): p. 16 (bona fide residents, Form 4563), p. 17 (non-residents, foreign tax credit).
