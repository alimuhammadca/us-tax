# Schedule 2 (Form 1040) - Additional Taxes - Part II (Additional Taxes)

Tax year 2026. What the IRS requires. How the app does it: `C:/us-tax/knowledge_2026/forms/schedule-2-part2.md`. Picture:
`C:/us-tax/flowcharts_2026/forms/schedule-2-part2.md`. Line it feeds: Form 1040 line 23 (`lines_2026/23.md`). Part I (lines 1a-3):
`lines_2026/forms/schedule-2.md`.

Sources: `IRS-Forms/2026/f1040s2.pdf` (Schedule 2 (2026), **IRS final**, created 4/27/26); `books/2026/i1040gi.pdf` (2026 draft), Instructions
for Schedule 2 p. 114-117. Page = PDF page.

---

## 1. At a glance

New 2026 layout (`i1040gi.pdf` p. 6: "Schedule 2 has been reorganized to separate out income taxes and employment and other taxes"):

```text
Section A - Additional Income Taxes
  15 = 4 + 5 + 6 + 7 + 8 + 9 + 10 + 11 + 14          (12 is shown but not added)
  14 = 13a + ... + 13o + 13z
Section B - Additional Employment and Other Taxes
  16c = 16a + 16b ; 17d = 17a + 17b + 17c ; 19c = 19a + 19b
  20 = 16c + 17d + 18 + 19c
Section C
  21 = 15 + 20  -> Form 1040 line 23
```

2025 -> 2026 moves: SE tax stays line 4; Form 4137 / 8919 (2025 lines 5 / 6) -> 16a / 16b; Form 5329 (2025 line 8) -> split into 5 and 18;
household (2025 line 9) -> 17a; Form 5405 (2025 line 10, reserved) -> gone; Additional Medicare (2025 line 11) -> split into 11 (SE) and
17b (wages / RRTA); NIIT (2025 line 12) -> 6; W-2 box 12 codes A / B / M / N (2025 line 13) -> 17c; 453(l) / 453A interest (2025 14 / 15)
-> 7 / 8; LIHC (2025 16) -> 9; 2025 17a-17o, 17z -> 13a-13o, 13z; Form 8621 interest (2025 17p / 17q) -> 19a / 19b; Form 4255 net EPE
(2025 19) -> 10; section 965 installment (2025 20) -> 12.

## 2. The lines (`f1040s2.pdf` p. 1-2; `i1040gi.pdf` p. 114-117)

| Line | Text (short) | Rule / source |
|---|---|---|
| 4 | Self-employment tax. Attach Schedule SE; boxes 1 (4361), 2 (4029), 3 | Schedule SE line 12 (`forms/schedule-se.md`). Box 1: Form 4361 approved and no other SE income; box 2: Form 4029; box 3 + "EAS" (foreign agreement statement attached), "ECI" (community business income of the other spouse), "EN" (notary; "EN" and the notary profit when other SE earnings are $400 or more) (`p. 114`; `i1040sse.pdf` p. 2) |
| 5 | Additional tax on IRAs or other tax-favored accounts; box "if not required" | Form 5329 lines 4, 8, 63 (`forms/5329.md`). Without Form 5329: only early distributions with code 1 correct on every Form 1099-R -> 10% of the taxable amount (line 4b / 5b / Form 4972) and check the box; Form 5329 is required for a wrong code 1 or an exception (`p. 114`) |
| 6 | Net investment income tax. Attach Form 8960 | Form 8960 line 17 (`forms/8960.md`); see Form 8960 if line 11b > $125,000 MFS / $250,000 MFJ, QSS / $200,000 single, HOH; with Form 2555 > $0 / $117,100 / $67,100 (`p. 114`) |
| 7 | Interest on tax due on installment income from certain residential lots and timeshares | section 453(l)(3) (`p. 114`) |
| 8 | Interest on the deferred tax on gain from certain installment sales with a sales price over $150,000 | section 453A(c) (`p. 114`; `forms/6252.md`) |
| 9 | Recapture of low-income housing credit. Attach Form 8611 | Form 8611 line 14 (`p. 115`) |
| 10 | Recapture of net EPE from Form 4255, line 1d, column (l) | Form 3468 Part IV recapture (`p. 115`) |
| 11 | Additional Medicare Tax on self-employment income. Attach Form 8959 | Form 8959 line 18 (`forms/8959.md`, `p. 115`) |
| 12 | Section 965 net tax liability installment from Form 965-A | not added to line 15 |
| 13a | Recapture of other credits (type, form, amount) | "3468", "NEPE3468", "NMCR" (Form 8874), "ECCFR" (Form 8882), "6418(g)(3)" (`p. 115`) |
| 13b | Recapture of federal mortgage subsidy | Form 8828 (`p. 115`) |
| 13c / 13d | HSA distribution tax / failure to remain eligible | Form 8889 line 17b / line 21 |
| 13e / 13f | Archer MSA / Medicare Advantage MSA distribution tax | Form 8853 line 9b / line 13b |
| 13g | Recapture of fractional-interest charitable deduction | Pub. 526 |
| 13h | Section 409A | 20% of the amount included (W-2 box 12 code Z, Form 1099-MISC box 15) plus interest under 409A(a)(1)(B)(ii) |
| 13i | Section 457A | 20% plus interest under 457A(c)(2) |
| 13j | Section 72(m)(5) excess benefits tax | Pub. 560 |
| 13k | Golden parachute payments | 20% of the excess parachute payment: W-2 box 12 code K (already the tax); Form 1099-NEC box 3 x 20% |
| 13l | Tax on accumulation distribution of trusts | Form 4970 |
| 13m | Excise tax on insider stock compensation from an expatriated corporation | section 4985 |
| 13n | Look-back interest | Form 8697 / 8866 |
| 13o | Tax on non-effectively connected income (1040-NR part-year) | 1040-NR instructions |
| 13z | Any other taxes (type and amount) | "PWA7210", "PWA8933", "NPWA" (Form 4255 columns (o) / (p)); negative "Form 8978 ADJ" from the worksheet; not Form 8621 line 9c (`p. 115-116`) |
| 14 | Total additional income taxes = 13a ... 13z | |
| 15 | Add lines 4 through 11 and line 14 | |
| 16a / 16b / 16c | Form 4137 taxes; Form 8919 line 13; 16a + 16b | `forms/4137.md`, `forms/8919.md`; Form 8919 line 6 wages to Form 1040 line 1g (`p. 116`) |
| 17a | Household employment taxes. Attach Schedule H | Schedule H line 26 (or line 8 when line 9 is No) (`forms/schedule-h.md`) |
| 17b | Additional Medicare Tax on Medicare wages and RRTA compensation | Form 8959 line 12 (`p. 116`) |
| 17c | Uncollected social security and Medicare or RRTA tax on tips or group-term life insurance | W-2 box 12 codes A and B, M and N (`p. 116`) |
| 17d | 17a + 17b + 17c | |
| 18 | Additional tax on excess contributions or accumulations | Form 5329 lines 17, 25, 33, 41, 49, 51, 55, 61 (`p. 116-117`) |
| 19a / 19b / 19c | Form 8621 line 16f interest; Form 8621 line 24 interest; sum | `forms/8621.md` (`p. 117`) |
| 20 | 16c + 17d + 18 + 19c | |
| 21 | 15 + 20 -> Form 1040 line 23 | |

## 3. Negative Form 8978 Adjustment Worksheet - Schedule 2 (Line 13z) (`p. 116`)

Only when the Schedule 3 line 6l worksheet left a shortfall. 1 = the chapter 1 taxes "reported under Section A in Part II" ("Chapter 1 taxes
include taxes from sections 1 through 1400Z-2 of the Code, as well as certain amounts the Code treats as chapter 1 taxes"); 2 = the
shortfall; 3 = the smaller, as a negative "Form 8978 ADJ" on line 13z. Chapter 1 in Section A: line 5's Form 5329 Parts I-II taxes (section
72(t), 530(d), 529, 529A), 7, 8, 9, 10, 13a-13j, 13l (section 667), 13n, 13o; not 4, 11 (chapter 2), 6 (chapter 2A), 13k (chapter 46), 13m
(chapter 45). The 2026 text has no "Generally, this does not include ..." list (2025 had one).

## 4. Married filing jointly / separately

One Schedule 2 per return. Joint: both spouses' amounts (two Schedules SE, two Forms 5329, two Schedules H possible). Separate: the filer's own.

## 5. Worked example

`lines_2026/23.md` section 11.

## 6. IRS sources

`IRS-Forms/2026/f1040s2.pdf` p. 1-2; `books/2026/i1040gi.pdf` p. 6, 114, 115, 116, 117; `books/2026/i1040sse.pdf` p. 2; `IRS-Forms/f5405.pdf`.
