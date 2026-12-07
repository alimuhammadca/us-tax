# Schedule 3 (Form 1040) - Additional Credits and Payments (Part I)

Tax year 2026. What the IRS requires. How the app does it: `C:/us-tax/knowledge_2026/forms/schedule-3.md`. Picture:
`C:/us-tax/flowcharts_2026/forms/schedule-3.md`. The line it feeds first: `lines_2026/20.md`. **This file covers Part I (nonrefundable
credits, lines 1-8 -> Form 1040 line 20). Part II (lines 9-15 -> Form 1040 line 31) is added with step 37 (lines 25-33).**

Sources: `docs/IRS-Forms/2026/f1040s3.pdf` (IRS final 2026), `docs/books/2026/i1040gi.pdf` (IRS 2026 draft, pages 6 and 118-121), and
each credit's own instructions. Page = PDF page.

---

## 1. At a glance

Part I lists every nonrefundable credit except the child tax credit / credit for other dependents. Each line is the final line of
another form, already limited by that form's credit limit worksheet; line 8 is the total that goes to Form 1040 line 20.

```text
line 7 = 6a + 6b + 6c + 6d + 6f + 6g + 6h + 6i + 6j + 6k + 6l + 6m + 6z     (6e reserved; 6z left blank)
line 8 = 1 + 2 + 3 + 4 + 5a + 7                                            (5b reserved)
```

## 2. The IRS wording

`i1040gi.pdf p. 6`, Changes to Schedule 3 for 2026: "Line 5a - The credit for the residential clean energy credit has expired; however,
line 5a will remain on Schedule 3 for any taxpayers that have a carryforward of the credit from Form 5695. Line 5b - The energy efficient
home improvement credit has expired and line 5b has been reserved for future use. Lines 6f and 6m - The clean vehicle credit and the
credit for previously owned clean vehicles have expired. Only those taxpayers who had a binding contract for a clean vehicle by
September 30, 2025, and that vehicle was not delivered until after December 31, 2025, can claim a credit on line 6f or 6m. Line 6j - The
alternative fuel vehicle refueling property credit expires in 2026 for property acquired and placed in service after June 30, 2026.
Line 13e - A new line was added ..." (Part II).

## 3. What goes on this form (Part I)

| Line | Credit | Form | Note (`i1040gi.pdf p. 118-120` unless stated) |
|---|---|---|---|
| 1 | Foreign tax credit | Form 1116, or none under the election | Election: all passive income on Forms 1099-INT / 1099-DIV / K-1 (1041) / K-3; foreign taxes not over $300 ($600 MFJ); 16 days held; no Form 4563 / Puerto Rico exclusion; legally owed. Then line 1 = smaller of the foreign taxes or "the total of the amounts on Form 1040 or 1040-SR, line 16, and Schedule 2, line 1a" |
| 2 | Child and dependent care | Form 2441 line 11 | `lines_2026/forms/2441.md` |
| 3 | Education credits | Form 8863 line 19 | Valid SSN for the filer (and a student other than filer / spouse); not MFS; AGI under $90,000 / $180,000 |
| 4 | Saver's credit | Form 8880 line 12 | AGI not over $40,250 / $60,375 HOH / $80,500 MFJ |
| 5a | Residential clean energy | Form 5695 line 3 | Carryforward from 2025 only |
| 5b | Reserved | - | - |
| 6a | General business credit | Form 3800 | Net elective payment goes to line 13c |
| 6b | Prior-year minimum tax | Form 8801 line 25 | |
| 6c | Adoption | Form 8839 | `lines_2026/forms/8839.md` |
| 6d | Elderly or disabled | Schedule R | |
| 6e | Reserved | - | |
| 6f | New clean vehicle, personal use | Form 8936 Part III | Binding contract by 9/30/2025, delivered after 12/31/2025 |
| 6g | Mortgage interest | Form 8396 line 9 | |
| 6h | DC first-time homebuyer | Form 8859 | Carryforward only |
| 6i | Qualified electric vehicle | Form 8834 | Passive carryforward only |
| 6j | Alternative fuel refueling property, personal use | Form 8911 line 10 | Ends for property placed in service after 6/30/2026 |
| 6k | Tax credit bonds | Form 8912 | |
| 6l | Negative Form 8978 line 14 | Form 8978 | Negative Form 8978 Adjustment Worksheet (p. 120): line 6l at most Form 1040 line 18 |
| 6m | Previously owned clean vehicle | Form 8936 Part IV | As 6f |
| 6z | Other | - | "Leave line 6z blank." |

## 4. What does not go here

Child tax credit / ODC (Form 1040 line 19); refundable credits and payments (Part II, and Form 1040 lines 27a-30); positive Form 8978
line 14 (Form 1040 line 16); the net elective payment amount (line 13c).

## 5. Where the numbers come from

The table in section 3.

## 6. How to fill it in, line by line - the order the credit limit worksheets need

Each credit's limit is Form 1040 line 18 less the credits its worksheet lists. The 2026 worksheets (their own instructions):

| Credit | Subtracts from line 18 | Source |
|---|---|---|
| Form 2441 line 10 | Sch 3 lines 1, 6l | `i2441.pdf p. 5` |
| Form 8863 line 19 | Sch 3 lines 1, 2, 6d, 6l | `i8863.pdf` (2025 edition) p. 8 |
| Form 8880 line 11 | Sch 3 lines 1-3, 6d, 6l | `f8880.pdf p. 2` |
| Schedule 8812 line 13 | Sch 3 lines 1-4, 6d, 6f, 6l, 6m (+ Worksheet B credits) | `i1040s8.pdf p. 4` |
| Form 8936 Part III line 11 / Part IV line 16 | Sch 3 lines 1-4, 6d, 6l and 6m / lines 1-4, 6d, 6l | `i8936.pdf p. 6` |
| Form 8396 line 8 | Form 1040 line 19 (or Worksheet B line 14), Sch 3 lines 1-4, 6d, 6f, 6l, 6m | `f8396.pdf p. 2` |
| Form 5695 line 2 | Sch 3 lines 6l, 1, 2, 6d, 3, 4, 6m, 6f, Form 1040 line 19 (or Worksheet B line 14), 6g, 6c, 6h | `i5695.pdf p. 1` |
| Form 3800 line 10b, Form 8801 line 22, Forms 8911 / 8834 / 8912 | Nearly all others, including line 19 | their instructions |

Then line 7 = 6a-6z and line 8 = 1 + 2 + 3 + 4 + 5a + 7.

## 7. Special cases and elections

- Section 962 shareholders: the foreign tax credit on Form 1118 is handled at Form 1040 line 16 (`i1040gi.pdf p. 118`).
- Negative Form 8978: worksheet on p. 120; the part over line 18 goes to Schedule 2 line 17z.

## 8. Married filing jointly / separately

Joint: one Schedule 3. Separate: each filer's own credits; the education credit is not allowed, the care credit only when "considered
unmarried" (Form 2441 line A).

## 9. Forms to attach or keep

Schedule 3 when any line has an amount; each "Attach Form ..." on the line.

## 10. Where the amount goes next

Line 8 -> Form 1040 line 20 -> line 21 -> line 22.

## 11. Worked example

See `lines_2026/20.md` section 11.

## 12. 2026 amounts used

Foreign tax credit election $300 / $600 (`i1040gi.pdf p. 118`); the others are on each form's file.

## 13. IRS sources

| Document | Pages | Used for |
|---|---|---|
| `docs/IRS-Forms/2026/f1040s3.pdf` (final) | 1 | Part I lines |
| `docs/books/2026/i1040gi.pdf` (draft) | 6, 118-121 | Changes for 2026, line instructions, Negative Form 8978 worksheet |
