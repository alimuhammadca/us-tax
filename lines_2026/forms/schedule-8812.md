# Schedule 8812 (Form 1040) - Credits for Qualifying Children and Other Dependents

Tax year 2026. What the IRS requires. How the app does it: `C:/us-tax/knowledge_2026/forms/schedule-8812.md`. Picture:
`C:/us-tax/flowcharts_2026/forms/schedule-8812.md`. The line it feeds first: `lines_2026/19.md`. **Part I is covered in full here
(step 35, line 19). Parts II-A, II-B and II-C (the additional child tax credit, Form 1040 line 28) are summarised in section 6 only;
they are analysed with line 28 (step 37).**

Sources: `docs/IRS-Forms/2026/f1040s8.pdf` (IRS final 2026), `docs/books/2026/i1040s8.pdf` (IRS 2026 draft), `docs/books/2026/i1040gi.pdf`
(draft). Page = PDF page.

---

## 1. At a glance

One Schedule 8812 per return figures three credits: the child tax credit (CTC, $2,200 per qualifying child), the credit for other
dependents (ODC, $500 per other dependent) - together the nonrefundable Form 1040 line 19 - and the additional child tax credit (ACTC,
up to $1,700 per qualifying child) - the refundable line 28. The 2026 form has the same lines as 2025 (line 15 still reserved); the
2026 instructions are the 2025 ones with the year changed (SSN rule for the filer, $2,200 / $1,700).

```text
Part I   line 3 = AGI + 2a + 2b + 2c;  line 8 = 2,200 x line 4 + 500 x line 6
         line 11 = 5% x roundup1000(max(0, line 3 - 400,000 / 200,000));  line 12 = line 8 - line 11 (stop if <= 0)
         line 13 = Credit Limit Worksheet A;  line 14 = min(12, 13)  -> Form 1040 line 19
Part II  line 16a = 12 - 14;  16b = 1,700 x line 4;  17 = min;  20 = 15% x (earned income - 2,500)
         (3+ children or Puerto Rico: lines 21-26 social security tax method)  line 27 -> Form 1040 line 28
```

## 2. The IRS wording

- Line 4 (`f1040s8.pdf p. 1`): "Number of qualifying children under age 17 with the required social security number"; line 6 "Number
  of other dependents, including any qualifying children who are not under age 17 or who do not have the required social security
  number. Caution: Do not include yourself, your spouse, or anyone who is not a U.S. citizen, U.S. national, or U.S. resident alien.
  Also, do not include anyone you included on line 4."
- Line 10: "If more than zero and not a multiple of $1,000, enter the next multiple of $1,000."
- Line 12: "Is the amount on line 8 more than the amount on line 11? No. Stop here. You cannot take the child tax credit, credit for
  other dependents, or additional child tax credit."
- `i1040s8.pdf p. 1`: "You must have a valid SSN to claim the CTC or ACTC. If you are filing a joint return, only one filer must have a
  valid SSN. The other filer must have either an SSN or an individual taxpayer identification number (ITIN) ... To claim the ODC ... you
  (and your spouse if filing jointly) must have an SSN or ITIN issued on or before the due date of your return."
- `i1040s8.pdf p. 2`, ODC conditions: "1. The person is claimed as a dependent on your return. 2. The person can't be used by you to
  claim the CTC or ACTC. 3. The person was a U.S. citizen, U.S. national, or U.S. resident alien ... 4. The person has an SSN, ITIN, or
  ATIN issued on or before the due date of your return."
- `i1040s8.pdf p. 2`, Modified AGI: "For purposes of the CTC and ODC, your modified AGI is the amount on line 3 of Schedule 8812."

## 3. What goes on this form

Every dependent the filer claims who meets the CTC or ODC conditions; the MAGI add-backs; the Form 1040 line 18 tax and the Schedule 3
credits that come first; for Part II, earned income, nontaxable combat pay, withheld social security / Medicare tax, EIC.

## 4. What does not go here

The filer and spouse (never on line 6); a nonresident-alien dependent (other than an adopted child as below); the dependent care
credit and adoption credit (Schedule 3). A filer filing Form 2555 can't take the ACTC (Part II) but can take line 14.

## 5. Where the numbers come from

| Line | Source |
|---|---|
| 1 | Form 1040 line 11b |
| 2a | Puerto Rico income excluded (bona fide resident, section 933) |
| 2b | Form 2555 lines 45 and 50 |
| 2c | Form 4563 line 15 |
| 4 / 6 | Count of "Child tax credit" / "Credit for other dependents" boxes, Form 1040 Dependents row (7) (`i1040s8.pdf p. 3`) |
| 13 | Credit Limit Worksheet A (Form 1040 line 18; Schedule 3 lines 1, 2, 3, 4, 6d, 6f, 6l, 6m; Worksheet B line 15) |
| 18a | Earned Income Chart / Worksheet (`i1040s8.pdf p. 7-8`) |
| 18b | Nontaxable combat pay (line 1i or W-2 box 12 code Q) |
| 21 | W-2 boxes 4 and 6 (and Puerto Rico 499R-2/W-2PR boxes 21, 23), with the Additional Medicare Tax and RRTA Tax Worksheet |
| 22 | Schedule 1 line 15, Schedule 2 lines 16c and 17c (2026 numbering) |
| 24 | Form 1040 line 27a and Schedule 3 line 11 |

## 6. How to fill it in, line by line

**Part I** - see `lines_2026/19.md` section 6 for lines 1-14 step by step.

**Credit Limit Worksheet A** (`i1040s8.pdf p. 4`): 1 = Form 1040 line 18; 2 = Schedule 3 lines 1 + 2 + 3 + 4 + 6d + 6f + 6l + 6m; 3 = 1 - 2;
4 = Worksheet B line 15 if Worksheet B is completed, else 0; 5 = 3 - 4 -> line 13. (The 2026 list no longer has line 5b; that line is
reserved.)

**Credit Limit Worksheet B** (`i1040s8.pdf p. 5-6`), only when all three hold: claiming Form 8396, 8839, 5695 or 8859; not filing Form
2555; line 4 > 0. Lines: 1 = line 12; 2 = children x $1,700; 3 = Earned Income Worksheet line 7; 4-5 = 15% over $2,500; 6 routing ($5,100
test, Puerto Rico); 7-11 social security / Medicare method; 12 = larger of 5 and 11; 13 = smaller of 2 and 12; 14 = line 1 - line 13
(0 if line 13 is more) - used **instead of Form 1040 line 19** in the four credits' worksheets; 15 = Schedule 3 lines 5a + 6c + 6g + 6h
-> Worksheet A line 4.

**Part II-A / II-B / II-C (summary; full analysis at line 28)**: 16a = 12 - 14 (stop if 0); 16b = children x $1,700 (stop if 0); 17 =
smaller; 18a earned income, 18b combat pay; 19 = 18a - $2,500; 20 = 15%. If 16b < $5,100 (and not Puerto Rico): line 27 = smaller of
17 and 20. If 16b >= $5,100: if 20 >= 17, line 27 = 17 (skip Part II-B); otherwise Part II-B: 21 withheld taxes, 22 Schedule 1 line 15 +
Schedule 2 lines 16c + 17c, 23 = 21 + 22, 24 = Form 1040 line 27a + Schedule 3 line 11, 25 = 23 - 24 (>= 0), 26 = larger of 20 and 25;
line 27 = smaller of 17 and 26 -> Form 1040 line 28.

## 7. Special cases and elections

| Case | Rule | Source |
|---|---|---|
| Filer without a valid SSN (both spouses on a joint return) | No CTC / ACTC | `i1040s8.pdf p. 1` |
| Child without a valid SSN but with an ITIN / ATIN | ODC for that child | `i1040s8.pdf p. 1` |
| Adopted child of a U.S. citizen / national who lived with the filer all year | Meets the citizenship condition for the ODC | `i1040s8.pdf p. 2` |
| Bona fide resident of Puerto Rico | Part II-B with one or more children; or Form 1040-SS | `i1040s8.pdf p. 3` |
| Form 2555 | No ACTC; no Worksheet B | `f1040s8.pdf p. 2`; `i1040s8.pdf p. 3` |
| Earned Income Worksheet | Disregards community property laws; Medicaid waiver payments not elected into earned income come off | `i1040s8.pdf p. 8` |
| Form 8862 / bans | See `lines_2026/19.md` section 7 | `i1040s8.pdf p. 2` |
| ACTC refund and Schedule 3-A | Refund of the ACTC needs U.S. citizen / national / qualified alien status (Schedule 3-A) | `i1040s8.pdf p. 2` |

## 8. Married filing jointly / separately

One schedule per return. Joint: both spouses' dependents, $400,000 threshold, Earned Income Worksheet and line 21 include both spouses.
Separate: own dependents only, $200,000.

## 9. Forms to attach or keep

Schedule 8812 attached. Worksheets A and B, Earned Income Worksheet, Additional Medicare Tax and RRTA Tax Worksheet kept.

## 10. Where the amount goes next

Line 14 -> Form 1040 line 19; line 27 -> Form 1040 line 28 (and Schedule 3-A); Worksheet B line 14 -> Forms 8396 / 8839 / 5695 / 8859
credit limit worksheets.

## 11. Worked example

See `lines_2026/19.md` section 11 (Part I). Part II example: same family with line 18 $3,000 and line 14 = $3,000 -> 16a = $1,350;
16b = $3,400; 17 = $1,350; earned income $60,000 -> 20 = $8,625; 16b < $5,100 -> line 27 = $1,350 -> Form 1040 line 28.

## 12. 2026 amounts used

| Amount | Value | Source |
|---|---|---|
| CTC per child / ODC per dependent | $2,200 / $500 | `f1040s8.pdf p. 1` |
| Threshold | $400,000 MFJ / $200,000 | line 9 |
| ACTC per child | $1,700 | line 16b |
| Earned income floor / rate | $2,500 / 15% | lines 19-20 |
| Part II-B threshold | $5,100 | page 2 |

## 13. IRS sources

| Document | Pages | Used for |
|---|---|---|
| `docs/IRS-Forms/2026/f1040s8.pdf` (final) | 1-2 | All lines |
| `docs/books/2026/i1040s8.pdf` (draft) | 1-9 | TIN rules, ODC, Worksheets A / B, earned income, line 21 worksheet |
| `docs/books/2026/i1040gi.pdf` (draft) | 42 | Form 1040 line 19 |
