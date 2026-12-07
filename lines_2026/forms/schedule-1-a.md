# Schedule 1-A (Form 1040) - Additional Deductions

Tax year 2026. What the IRS requires. How the app does it: `C:/us-tax/knowledge_2026/forms/schedule-1-a.md`. Picture:
`C:/us-tax/flowcharts_2026/forms/schedule-1-a.md`. Line that uses it: Form 1040 line 13a (`lines_2026/13ab.md`). Related: `forms/4137.md`
(line 4 column (iv)), `forms/8919.md`, `forms/schedule-c.md` / `schedule-e.md` / `schedule-f.md` (line 6, line 28 column (ii)),
`forms/2555.md` (Part I).

Sources: `docs/IRS-Forms/2026/f1040s1a.pdf` (Schedule 1-A (2026), **IRS final**, "Created 6/16/26"), `docs/books/2026/i1040gi.pdf`
(2026 Instructions for Form 1040, **IRS draft** - "Instructions for Schedule 1-A", pp. 105-112; What's New p. 7-8). Page = PDF page.

---

## 1. At a glance

Four deductions taken whether the filer itemizes or not, added on line 44 and carried to Form 1040 line 13a (13b in 2025). 2026
changes (`i1040gi.pdf` p. 7): Parts II and III now carry the per-employer / per-business tables that were worksheets in 2025 (lines 4, 6,
16, 18), so the form has 44 lines (38 in 2025); Part IV adds two Yes / No questions per vehicle (original use, final assembly in the
United States).

```text
Part I   line 3  = MAGI = Form 1040 line 11b + 2a (Puerto Rico excluded) + 2b (Form 2555 line 45) + 2c (Form 2555 line 50) + 2d (Form 4563 line 15)
Part II  line 15 = tips:     min(line 8, 25,000) - 100 x floor((line 3 - 150,000 / 300,000 MFJ) / 1,000), not below 0
Part III line 27 = overtime: min(line 20, 12,500 / 25,000 MFJ) - 100 x floor((line 3 - 150,000 / 300,000) / 1,000), not below 0
Part IV  line 36 = car loan: min(line 29, 10,000) - 200 x ceil((line 3 - 100,000 / 200,000) / 1,000), not below 0
Part V   line 43 = seniors:  (6,000 - 6% x (line 3 - 75,000 / 150,000), not below 0) for each eligible person
Part VI  line 44 = 15 + 27 + 36 + 43  -> Form 1040 line 13a
```

## 2. The IRS wording

Line 44 (`f1040s1a.pdf` p. 3): "Add lines 15, 27, 36, and 43. Enter here and on Form 1040, 1040-SR, or 1040-NR, line 13a."

General (`i1040gi.pdf` p. 105): "Use Schedule 1-A to report additional deductions that can't be entered directly on Form 1040 ... You can
claim these deductions whether you claim the standard deduction or itemize deductions ..."

Part I (p. 105): "If you don't have income from Puerto Rico that you excluded from your income, or you aren't filing Form 2555 or 4563,
then enter the amount from Form 1040 ... line 11b, on Schedule 1-A, line 3."

## 3. What goes on this form

### Part II - No tax on tips (lines 4-15)

- Fill out only if you (or your spouse on a joint return) received **qualified tips** and the person who received them has a **valid
  SSN** (valid for work, issued before the due date incl. extensions) (p. 105, p. 107). Married: must file jointly (p. 105).
- Qualified tips: cash tips (cash, check, card, gift card, app ...) paid voluntarily, not negotiated, amount set by the customer, in an
  occupation on the list of occupations that customarily and regularly received tips on or before December 31, 2024 (Treasury Tipped
  Occupation Codes, IRS.gov/TippedOccupations). Not: service charges / automatic gratuities, tips in a specified service trade or business
  (SSTB - transition relief of Notice 2025-69 for listed occupations), tips for illegal services, prostitution / pornography (pp. 105-107).
- **Line 4** (employee, one row per employer, up to five rows - more on an additional Schedule 1-A): (iii) qualified tips in Form W-2 box
  12 code TP; (iv) qualified tips in Form 4137 line 1 column (c) ("If Form 4137 is not filed, enter -0-"); (v) the larger. Only tips
  received in a listed occupation (p. 107). A Form 8919 worker's tips reported on Form 1099-MISC / 1099-NEC go on line 4 (p. 107 TIP).
- **Line 5** = sum of column (v).
- **Line 6** (trade or business, one row per business): (iii) net profit (Schedule C line 31; Schedule E line 28(g)-(k); Schedule F
  line 34), (iv) other allocable deductions (½ SE tax, SE retirement, SE health insurance - not the tips deduction), (v) = (iii) - (iv);
  (vi)-(xi) up to three Forms 1099-NEC box 1(b) / 1099-MISC box 13(a) / 1099-K box 1(c) with the payer's TIN; (xii) their total; (xiii)
  the smaller of (v) or (xii). Net income limitation per business; a loss -> 0 (pp. 107-108).
- **Line 7** = sum of column (xiii); **line 8** = 5 + 7; **line 9** = min(line 8, $25,000) - combined on a joint return (p. 105).
- **Lines 10-15**: MAGI over $150,000 ($300,000 MFJ) -> $100 for each full $1,000 (round the quotient down: "decrease 1.5 to 1"); line 12
  zero or less -> line 15 = line 9 (p. 108).

### Part III - No tax on overtime (lines 16-27)

- Qualified overtime: the FLSA section 7 overtime pay above the regular rate (the "half" of time-and-a-half), for an FLSA-eligible
  employee. Not: premium pay above FLSA, holiday / weekend pay without 40+ hours, qualified tips, state-law-only overtime (pp. 108-109).
  Valid SSN; married must file jointly.
- **Line 16** (per employer): "Enter on line 16 only the qualified overtime compensation amount that is reported on Form W-2, box 12 with
  code "TT."" (p. 109). A Form 8919 worker's overtime on Form 1099 goes on line 16 (p. 109 TIP).
- **Line 18** (per business / payer): "only the qualified overtime compensation amount that is reported in Form 1099-NEC, box 1d; or Form
  1099-MISC, box 14" (p. 109).
- **Line 21** = min(line 20, $12,500 / $25,000 MFJ - combined); lines 22-27 the same phase-out as tips.

### Part IV - No tax on car loan interest (lines 28-36)

- Qualified passenger vehicle loan interest (QPVLI) paid or accrued in 2026 on a loan (1) originated after December 31, 2024, (2) by
  you, (3) to buy an applicable passenger vehicle (APV; leases don't count), (4) for personal use (expected > 50%), (5) secured by a first
  lien on it. Refinanced loans keep qualifying up to the refinanced eligible balance; an obligor by reason of a previous obligor's death
  qualifies (pp. 109-110).
- APV: original use starts with you (new vehicle; dealer stock exception; joint purchasers; 30-day return exception), motor vehicle for
  public roads, at least 2 wheels, car / minivan / van / SUV / pickup / motorcycle under 14,000 lbs GVWR, final assembly in the United
  States (label or VIN decoder) (pp. 110-111).
- "VIN required on your return" (p. 109). **Line 28** (two vehicles per form): (i) VIN, (ii) QPVLI deducted on Schedule C / E / F,
  (iii) total QPVLI minus (ii); (1) original use Yes / No (Yes also for an obligor after death), (2) final assembly Yes / No - a No means
  no deduction for that vehicle (p. 111). Form 1098-VLI box 1 may help (p. 109).
- **Line 30** = min(line 29, $10,000) (same on a joint return); lines 31-36: MAGI over $100,000 ($200,000 MFJ) -> $200 for each $1,000
  or part (round the quotient **up**: "increase 1.5 to 2, and increase 0.05 to 1"). Allowed on a separate return (no MFJ requirement in
  the Part IV caution).

### Part V - Enhanced deduction for seniors (lines 37-43)

- Each person born before January 2, 1962 with a valid SSN; married must file jointly. A person who died in 2026 before reaching 65
  (65 = the day before the 65th birthday) doesn't qualify (pp. 111-112). The special rules for U.S. nationals and residents of Canada,
  Mexico, South Korea and India don't apply (p. 111).
- Line 41 = $6,000 - 6% x (line 3 - $75,000 / $150,000 MFJ), not below 0; line 42a / 42b = line 41 for each qualifying spouse; line 43 =
  42a + 42b (max $12,000 MFJ).

## 4. What does not go here

Tips / overtime themselves (income lines); vehicle interest deducted on Schedule C / E / F (column (ii)); the age-65 additional standard
deduction (Form 1040 line 12e - separate and in addition).

## 5. Where the numbers come from

| Source | Box / line | Schedule 1-A |
|---|---|---|
| Form 1040 | line 11b | line 1 |
| Form 2555 / Form 4563 | lines 45, 50 / line 15 | lines 2b, 2c, 2d |
| Form W-2 | box 12 code TP; box 14b TTOC | line 4 (iii) |
| Form 4137 | line 1 column (c) | line 4 (iv) |
| Schedule C / E / F | line 31 / 28(g)-(k) / 34; line D / 28(d) EIN | line 6 (iii), (ii) |
| Forms 1099-NEC / 1099-MISC / 1099-K | box 1b / 13a / 1c (TTOC 1c / 13b / 1d) | line 6 (vii), (ix), (xi) |
| Form W-2 | box 12 code TT | line 16 |
| Forms 1099-NEC / 1099-MISC | box 1d / box 14 | line 18 |
| Loan records, Form 1098-VLI | box 1; VIN | line 28 |
| Dates of birth, SSN cards | | lines 42a / 42b |

## 6. How to figure it, step by step

Follow the lines in order (section 1 formula). The rounding rules: lines 13 and 25 round **down**, line 34 rounds **up**; lines 12, 24,
33 zero or less -> skip to 15 / 27 / 36 with the capped amount; line 39 zero or less -> line 41 = $6,000.

## 7. Special cases and elections

- More than five employers / businesses / payers, more than three Forms 1099 per business, more than two vehicles: additional
  Schedule(s) 1-A, totals carried to the main form (pp. 107-111).
- Territory residents (Puerto Rico / American Samoa): excluded income enters MAGI (lines 2a / 2d).
- Interest deductible in more than one place: choose, but deduct once (p. 111).

## 8. Married filing jointly / separately

Joint: one Schedule 1-A; tips cap $25,000 and overtime cap $25,000 for both together; car loan cap $10,000 for the return; senior per
person. Separate: Parts II, III and V not allowed; Part IV allowed (own loans; thresholds $100,000).

## 9. Forms to attach or keep

Attach Schedule 1-A (and any additional ones) when line 44 has an amount. Keep tip / overtime statements, loan records, the vehicle label.

## 10. Where the amount goes next

Form 1040 line 13a -> line 14 -> line 15; Form 8995 line 11 / 8995-A lines 20, 33 subtract it; Schedule A line 18 test subtracts it;
qualified tips deducted here come out of the business's QBI (`i8995.pdf` p. 1).

## 11. Worked example

Sam Example, single, MAGI $162,400. W-2 code TP $9,000 (bartender, TTOC 101); W-2 code TT $14,000; new US-assembled car, loan
originated 2026, interest $2,300, VIN on file; born 1958, valid SSN.
- Tips: line 9 = 9,000; line 12 = 12,400; line 13 = 12; line 14 = 1,200; **line 15 = 7,800**.
- Overtime: line 21 = 12,500; line 25 = 12; line 26 = 1,200; **line 27 = 11,300**.
- Car loan: line 30 = 2,300; line 33 = 62,400; line 34 = 63 (rounded up from 62.4); line 35 = 12,600; **line 36 = 0**.
- Senior: line 39 = 87,400; line 40 = 5,244; **line 41 = 756**; line 42a = 756; line 43 = 756.
- **Line 44 = 7,800 + 11,300 + 0 + 756 = 19,856** -> Form 1040 line 13a.

## 12. 2026 amounts used

| Amount | Value | Source |
|---|---|---|
| Tips cap | $25,000 (any status, combined) | `f1040s1a.pdf` line 9; p. 105 |
| Overtime cap | $12,500; $25,000 MFJ | line 21; p. 108 |
| Tips / overtime threshold | $150,000; $300,000 MFJ; $100 per $1,000 (down) | lines 11-14, 23-26 |
| Car loan cap / threshold | $10,000; $100,000 / $200,000 MFJ; $200 per $1,000 (up) | lines 30-35; p. 110 |
| Senior | $6,000 per person; $75,000 / $150,000 MFJ; 6% | lines 38-41; p. 112 |
| Senior birth date | before January 2, 1962 | line 42a; p. 111 |
| Loan origination | after December 31, 2024 | p. 110 |

## 13. IRS sources

`f1040s1a.pdf` pp. 1-3; `i1040gi.pdf` pp. 7-8 (What's New, information returns for tips / overtime), 37 (line 13a), 105-112.
