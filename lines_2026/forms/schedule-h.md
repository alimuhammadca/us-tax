# Schedule H (Form 1040) - Household Employment Taxes

Tax year 2026. What the IRS requires. How the app does it: `C:/us-tax/knowledge_2026/forms/schedule-h.md`. Picture:
`C:/us-tax/flowcharts_2026/forms/schedule-h.md`. Line it feeds: Schedule 2 line 17a (`lines_2026/forms/schedule-2-part2.md`). The household
employee's own side (Form 1040 line 1b) is in `lines_2026/1b.md`.

Sources: `IRS-Forms/2026/f1040sh.pdf` (Schedule H (2026), **IRS final**, created 5/8/26); `books/2026/i1040sh.pdf` (2026 Instructions for
Schedule H, **IRS final**); `books/2026/i1040gi.pdf` p. 116 (Schedule 2 line 17a). Page = PDF page.

---

## 1. At a glance

Same layout as 2025 with 2026 years and amounts.

```text
Line A  any one employee paid cash wages of $3,000 or more in 2026?   Yes -> lines 1-9
Line B  federal income tax withheld for any household employee?        Yes -> line 7
Line C  $1,000 or more of cash wages in any calendar quarter of 2025 or 2026?  No -> don't file; Yes -> line 10 (FUTA only)
Part I   2 = 1 x 12.4%;  4 = 3 x 2.9%;  6 = 5 x 0.9%;  8 = 2 + 4 + 6 + 7
         9 = the $1,000 quarter test: No -> line 8 to Schedule 2 line 17a; Yes -> Part II
Part II  Section A (one state, paid on time, all wages taxable for state):  16 = 15 x 0.6%
         Section B: 21 = 20 x 6.0%;  22 = 20 x 5.4%;  23 = min(19, 22) (Worksheets 1 / 2);  24 = 21 - 23
Part III 25 = line 8 (0 when line C was Yes);  26 = 16 (or 24) + 25  -> Schedule 2 line 17a
```

## 2. Key rules (`i1040sh.pdf`)

| Rule | Source |
|---|---|
| "The social security wage base limit is $184,500" - line 1 takes only the first $184,500 of each employee's cash wages | p. 1, p. 5 |
| $3,000 test per employee; wages to your spouse, your child under 21, your parent (with an exception) and an employee under 18 (unless household work is the principal occupation; a student's isn't) don't count | p. 3-5; form line A |
| Line 5: wages over $200,000 paid to an employee (Additional Medicare Tax withholding) | p. 5 |
| FUTA: first $7,000 of each employee's cash wages; spouse, child under 21 and parent excluded | p. 6 |
| Credit reduction: "For 2026, California is the only credit reduction state" - Worksheet 2 rate CA x 0.015 | p. 1, p. 10 |
| Line 10: check "No" if you paid contributions to a credit reduction state | form line 10 |
| Worksheet 1: credit for late contributions (90%) | p. 8-9 |
| State disability payments: social security and Medicare taxes withheld by the state are subtracted on line 8 ("disability") | Instructions, State Disability Payments |

## 3. Married filing jointly / separately

A joint return may carry one Schedule H for each spouse who is an employer (2025 instructions, "Name of employer" - B63); both line 26
amounts go on Schedule 2 line 17a. Separate: only the filer's own.

## 4. Worked example (fictional)

Robin Hale paid one nanny $30,000 cash wages in 2026 (no withholding), quarters over $1,000, one state (not California), paid on time.

- Line 1 = 30,000; 2 = 3,720; 3 = 30,000; 4 = 870; 8 = 4,590.
- Section A: 15 = 7,000; 16 = 42. Line 25 = 4,590; 26 = **4,632** -> Schedule 2 line 17a.

## 5. IRS sources

`IRS-Forms/2026/f1040sh.pdf` p. 1-2; `books/2026/i1040sh.pdf` p. 1, 3-6, 8-10; `books/2026/i1040gi.pdf` p. 116.
