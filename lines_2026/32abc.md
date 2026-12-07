# Form 1040 lines 32a, 32b, 32c - Refundable credits, the Schedule 3-A amount, and the net

Tax year 2026. What the IRS requires. How the app does it: `C:/us-tax/knowledge_2026/32abc.md`. Picture:
`C:/us-tax/flowcharts_2026/32abc.md`. Schedule 3-A: `lines_2026/forms/schedule-3-a.md`. (The 2025 template was `lines/32.md`, one line; the
2026 form splits it, so this file is named `32abc.md`.)

Sources: `docs/IRS-Forms/2026/f1040.pdf` (IRS final 2026) p. 2; `docs/books/2026/i1040gi.pdf` (IRS 2026 draft) p. 4, 122-124. The
Schedule 3-A form itself is not in the sources (not yet published - `docs/IRS-Forms/2026/_status-2026-12-01.csv` has no row for it).

---

## 1. At a glance

**New for 2026.** The 2025 line 32 ("Add lines 27a, 28, 29, 30 and 31") is now line 32a; line 32b takes off the Schedule 3-A amount - the
refunded part of the EIC, ACTC, refundable AOTC and refundable adoption credit that the filer does not receive (declined on Schedule 3-A
line 7, or not eligible on line 8); line 32c is the net that enters total payments.

```text
32a = 27a + 28 + 29 + 30 + 31
32b = Schedule 3-A amount: line 6 when line 7 = No, or line 8 = No (else 0)
32c = 32a - 32b
```

## 2. The IRS wording

Form 1040 (2026) p. 2: "32a Add lines 27a, 28, 29, 30, and 31"; "32b Amount from Schedule 3-A"; "32c Subtract line 32b from line 32a";
margin "If you entered an amount on line 27a, 28, 29, or 30, attach Sch. 3-A."

`i1040gi.pdf p. 4`: "Line 32 expanded. For 2026, line 32 is now line 32a. If you claim the earned income credit (EIC), ACTC, refundable
American opportunity credit, or refundable adoption credit, you will complete Schedule 3-A to determine your federal public benefit."

`p. 124`, Schedule 3-A line 7: "If you do not want to receive your federal public benefit, check "No." Then enter the amount from line 6 on
Form 1040, 1040-SR, or 1040-NR, line 32b." Line 8: "If you are a U.S. citizen, U.S. national, or qualified alien ... check "Yes." Then enter
-0- on line 8. Enter -0- on Form 1040, 1040-SR, or 1040-NR, line 32b." / "... check "No." Then enter the amount from line 6 on line 8. Also
enter the amount from line 6 on Form 1040 ... line 32b."

## 3. What goes on these lines

- 32a: the four affected credits plus Schedule 3 line 15.
- 32b: the Schedule 3-A amount (0 when the filer receives the benefit; blank when there is no Schedule 3-A).
- 32c: 32a less 32b - also when 32b is blank (then 32c = 32a).

## 4. What does not go here

Withholding (25d) and estimated payments (26) are added on line 33, not here. Schedule 3 line 15 is in 32a but never in the Schedule 3-A
amount.

## 5. Where the numbers come from

Lines 27a-31 (`27abc.md`, `28.md`, `29.md`, `30.md`, `31.md`); Schedule 3-A lines 6-8 (`forms/schedule-3-a.md`).

## 6. How to figure it, step by step

1. 32a = 27a + 28 + 29 + 30 + 31.
2. If any of 27a, 28, 29, 30 has an amount, complete Schedule 3-A (unless the IRS figures the EIC and it is the only one): line 6 = the
   four credits less the income tax liability (line 5); line 7 Yes / No; line 8 Yes / No.
3. 32b = line 6 when line 7 is No or line 8 is No; otherwise 0.
4. 32c = 32a - 32b.

## 7. Special cases

- Joint return: one spouse who is a U.S. citizen, U.S. national or qualified alien makes the other "treated as a qualified alien" (line 8
  Yes).
- Status is tested on the date the return first claiming the credit is filed; an amended return can't cure an original return filed
  without the status (`p. 123-124`, Examples 1-4).
- "Choosing "No" may reduce the amount that can be refunded to you, credited against tax you owe, or offset against certain other debts"
  (`p. 124`).

## 8. Married filing jointly / separately

Separate returns: the filer's own status only. Joint: either spouse.

## 9. Forms to attach

Schedule 3-A whenever 27a, 28, 29 or 30 has an amount (except an IRS-figured EIC).

## 10. Where the amount goes next

32c -> line 33.

## 11. Worked example

Fran (fictional), single, U.S. citizen: EIC $2,000, ACTC $1,200, Schedule 3 line 15 $300; income tax liability (Schedule 3-A line 5)
$700. 32a = $3,500. Schedule 3-A line 6 = $3,200 - $700 = $2,500; line 7 Yes; line 8 Yes -> 32b = **$0**; 32c = **$3,500**. Had Fran
checked No on line 7: 32b = $2,500 and 32c = $1,000 - the credits still offset the $700 of tax.

## 12. 2026 amounts used

None.

## 13. IRS sources

`docs/IRS-Forms/2026/f1040.pdf` p. 2; `docs/books/2026/i1040gi.pdf` p. 4, 122-124.
