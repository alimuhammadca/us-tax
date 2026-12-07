# Schedule 3 (Form 1040) Part II - Other Payments and Refundable Credits (lines 9-15)

Tax year 2026. What the IRS requires. How the app does it: `C:/us-tax/knowledge_2026/forms/schedule-3-part2.md`. Picture:
`C:/us-tax/flowcharts_2026/forms/schedule-3-part2.md`. Part I (nonrefundable credits, lines 1-8): `lines_2026/forms/schedule-3.md`
(step 35). The line it feeds: `lines_2026/31.md`.

Sources: `docs/IRS-Forms/2026/f1040s3.pdf` (IRS final 2026, "Created 4/27/26"); `docs/books/2026/i1040gi.pdf` (IRS 2026 draft) p. 120-121
(Schedule 3 instructions) and p. 4 (changes); `docs/IRS-Forms/2026/f2439.pdf`; `docs/IRS-Forms/2026/f4136.pdf` (draft).

---

## 1. At a glance

```text
line 14 = 13a + 13b + 13c + 13d + 13e + 13z
line 15 = 9 + 10 + 11 + 12 + 14   -> Form 1040 line 31
```

**2026 change:** new line **13e** "Total section 1062 applicable net tax liability. Enter amount from Form 1062, line 14" (`i1040gi.pdf p. 4`:
"Line 13e - A new line was added ... from Form 1062, line 14"). Lines 9-13d and 13z are as in 2025.

## 2. The lines (2026 form and `i1040gi.pdf p. 120-121`)

| Line | Text | Rule |
|---|---|---|
| 9 | Net premium tax credit. Attach Form 8962 | Form 8962 line 26 when the credit is more than the advance payments |
| 10 | Amount paid with request for extension to file | Form 4868 payment or the payment that got the automatic extension; "don't include ... the fee"; "include any amounts paid with Form 2350" |
| 11 | Excess social security and tier 1 RRTA tax withheld | Two or more employers and total wages over **$184,500**: the amount withheld over **$11,439.00**, figured separately for each spouse; "if any one employer withheld more than $11,439.00, you can't claim the excess" (Form 843); tier 2 RRTA never here |
| 12 | Credit for federal tax on fuels. Attach Form 4136 | Form 4136 line 17 (`forms/4136.md`) |
| 13a | Form 2439 | box 2 tax paid by the RIC / REIT (`mappings_2026/2439.md`) |
| 13b | Section 1341 credit for repayment of amounts included in income from earlier years | Pub. 525 "Repayments" |
| 13c | Net elective payment election amount from Form 3800, Part III, line 6, column (j) | |
| 13d | Deferred amount of net 965 tax liability | the amount remaining to be paid in future years |
| 13e | Total section 1062 applicable net tax liability (Form 1062 line 14) | new |
| 13z | Other refundable credits | section 960(c) excess limitation ("960(c)"), U.S. tax allocable to the U.S. Virgin Islands ("Form 8689") |
| 14 | Total of 13a-13z | |
| 15 | Add lines 9 through 12 and 14 | to Form 1040 line 31 |

## 3. Worked example

Hollis (fictional) had two employers: W-2 box 4 $7,000 and $6,000. Neither withheld more than $11,439.00; total $13,000 -> line 11 =
$1,561. Extension payment $1,000 (line 10). Line 15 = **$2,561** -> Form 1040 line 31.

## 4. IRS sources

`docs/IRS-Forms/2026/f1040s3.pdf` (Part II); `docs/books/2026/i1040gi.pdf` p. 4, 120-121.
