# Form 1040 lines 27a, 27b, 27c - Earned income credit (EIC)

Tax year 2026. What the IRS requires. How the app does it: `C:/us-tax/knowledge_2026/27abc.md`. Picture:
`C:/us-tax/flowcharts_2026/27abc.md`. Schedule EIC: `lines_2026/forms/schedule-eic.md`. Schedule 3-A: `lines_2026/forms/schedule-3-a.md`.

Sources: `docs/IRS-Forms/2026/f1040.pdf` (IRS final 2026) p. 2; `docs/books/2026/i1040gi.pdf` (IRS 2026 draft) p. 44-64 (steps,
definitions, Worksheets A and B, EIC Table); `docs/IRS-Forms/2026/f1040sei.pdf` (IRS final 2026); `docs/books/2026/i8862.pdf` (Rev.
December 2025, the newest in the sources). Pub. 596 is not in the sources (the instructions send some cases there). Page = PDF page.

---

## 1. At a glance

The EIC is a refundable credit for people who work and have earned income and AGI under the 2026 limits. It is figured with the six
steps of the instructions, then Worksheet A (no self-employment) or Worksheet B (self-employment, clergy, church employee, statutory
employee), reading the EIC Table twice (earned income and AGI) and taking the smaller amount when AGI is at or above the phase-out start.

```text
line 27a = EIC worksheet line 6 (A) or line 11 (B)
         = table(earned income)                                 if AGI < phase-out start
         = min(table(earned income), table(AGI line 11b))        otherwise
line 27b = box: clergy filing Schedule SE whose Schedule SE line 2 includes an amount also on line 1z
line 27c = box: "do not want to claim the EIC" - or instructed by the line 27a steps
```

2026 is the first year the EIC is one of the "affected refundable credits" of the new Schedule 3-A (federal public benefit): "If you claim
the EIC, you must complete Schedule 3-A ... But see Credit figured by the IRS" (`i1040gi.pdf p. 44`).

## 2. The IRS wording

- Form 1040 (2026) p. 2: "27a Earned income credit (EIC)"; "27b Clergy filing Schedule SE (see instructions)"; "27c If you do not want to
  claim the EIC, check here"; margin "If you have a qualifying child, you may need to attach Sch. EIC."
- `p. 47`, Line 27b: "Check the box on line 27b if you are (1) a minister, member of a religious order who has not taken a vow of poverty,
  or a Christian Science practitioner; and (2) filing Schedule SE and the amount on line 2 of that schedule includes an amount that was
  also reported on Form 1040 or 1040-SR, line 1z."
- `p. 47`, Line 27c: "Check the box on line 27c if you do not want to claim the earned income credit or if you have been instructed to
  check the box in the instructions for line 27a."

## 3. Who can take it - the steps (`i1040gi.pdf p. 44-46`)

**Step 1 - all filers.** (1) Line 11b must be under the limit for the number of children with valid SSNs who lived with the filer:
3+ $62,974 ($70,244 MFJ); 2 $58,629 ($65,899); 1 $51,593 ($58,863); none $19,540 ($26,820) - "No. STOP You can't take the credit."
(2) The filer (and spouse on a joint return) has an SSN issued by the due date that allows work and is valid for EIC - "No. STOP ...
Check the box on line 27c." (3) Filing Form 2555 - "Yes. STOP". (4) Nonresident alien any part of 2026 - see "Nonresident aliens"
(`p. 48`): only with the choice to treat a nonresident spouse as a resident; "Otherwise, stop; you can't take the EIC. Check the box on
line 27c."

**Step 2 - investment income.** Line 2a + 2b + 3b + 7a (a loss = 0) over **$12,200** -> only a Form 4797 filer may go on (Pub. 596
Worksheet 1, `p. 47` "Form 4797 filers"); otherwise "STOP" (no 27c instruction). Schedule E, rental of personal property, Form 8814 or a
passive activity -> Pub. 596 Worksheet 1.

**Step 3 - qualifying child** (son, daughter, stepchild, foster child, sibling, step- or half-sibling or a descendant; under 19, or under
24 and a full-time student, and younger than the filer (or spouse), or any age and permanently and totally disabled; not filing a joint
return except for a refund; lived with the filer in the United States more than half of 2026). Joint return: go to Step 5. Married
filing separately or head of household and married: same home for the last 6 months -> must be legally separated and living apart at
year-end, else "STOP". Q6: "Could you be a qualifying child of another person for 2026?" "Yes. STOP ... Check the box on line 27c."
Otherwise check the separated-spouse box (if used) and go to Step 5.

**Step 4 - no qualifying child.** Married filing separately or head of household -> "STOP"; age at least 25 and under 65 (born after
December 31, 1961, and before January 2, 2002; either spouse on a joint return) else "STOP"; main home in the United States more than
half of 2026 -> "No. STOP ... Check the box on line 27c"; not a qualifying child of another person (Q5, "Yes. STOP ... Check the box on
line 27c"); can't be claimed as a dependent (Q6, "Yes. STOP").

**Step 5 - earned income.** Worksheet: line 1 = Form 1040 line 1z; line 2 = Medicaid waiver payments excluded on Schedule 1 line 8s
unless chosen as earned income; line 3 = 1 - 2; line 4 = nontaxable combat pay if elected (also on line 1i); line 5 = 3 + 4. Clergy
and church employees adjust line 1 (`p. 47`). Q2: self-employed, clergy / church employee filing Schedule SE, or a statutory employee ->
Worksheet B. Q3: earned income under the Step 1 limits, else "STOP".

**Step 6 - figure the credit**, or have the IRS figure it ("EIC" on the dotted line; then don't file Schedule 3-A, `p. 47`).

## 4. Worksheets

- **Worksheet A** (`p. 50`): line 1 earned income; line 2 EIC Table on line 1 - "If line 2 is zero, You can't take the credit. Check the
  box on Form 1040 or 1040-SR, line 27c"; line 3 = line 11b; line 4 same as line 1? -> line 6 = line 2; else line 5: under $10,860
  ($18,140 MFJ) with no children / $23,890 ($31,160 MFJ) with children -> line 6 = line 2; otherwise line 5 = table on line 3 and line 6 =
  the smaller of lines 5 and 2.
- **Worksheet B** (`p. 51-52`): Part 1 Schedule SE line 3 (+ 4b and 5a) - line 13; Part 2 Schedule F / C / K-1 for those not required to
  file Schedule SE; Part 3 statutory employee Schedule C line 1; Part 4 line 4b = total earned income - "If line 4b is zero or less ...
  Check the box on ... line 27c" and over the limit "No. You can't take the credit. Check the box on ... line 27c"; Part 5 line 7 table -
  "If line 7 is zero ... Check the box on ... line 27c"; Parts 6-7 as Worksheet A lines 3-6.
- **EIC Table** (`p. 53-64`): $50 rows; the credit for the row. The table equals these 2026 parameters:

| Children with valid SSN | Phase-in rate / end | Maximum | Phase-out start (MFJ) | Rate | Phase-out end (MFJ) |
|---|---|---|---|---|---|
| 0 | 7.65% / $8,680 | $664 | $10,860 ($18,140) | 7.65% | $19,540 ($26,820) |
| 1 | 34% / $13,020 | $4,427 | $23,890 ($31,160) | 15.98% | $51,593 ($58,863) |
| 2 | 40% / $18,290 | $7,316 | $23,890 ($31,160) | 21.06% | $58,629 ($65,899) |
| 3+ | 45% / $18,290 | $8,231 | $23,890 ($31,160) | 21.06% | $62,974 ($70,244) |

(Maximums read from the table rows, phase-out starts from Worksheet A line 5 / Worksheet B line 9, ends from Step 1.)

## 5. Line 27c - when the box is checked

Checked when the filer does not want the EIC, or where a line 27a step says "Check the box on line 27c": Step 1 Q2 (no valid SSN),
nonresident alien (`p. 48`), Step 3 Q6 and Step 4 Q5 (qualifying child of another person), Step 4 Q3 (main home not in the United States
more than half the year), Worksheet A line 2 = 0, Worksheet B line 4b zero or less or over the limit, Worksheet B line 7 = 0. The other
STOPs (AGI over the limit, Form 2555, investment income, the separated-spouse rule, Step 4 Q1 / Q2 / Q6, Step 5 Q3) say only "You can't
take the credit" - no box.

## 6. Other rules

- **Form 8862** (`p. 47`; `i8862.pdf`): needed after an EIC reduced or disallowed for a year after 1996 for a reason other than math or
  clerical error, unless allowed since with Form 8862 or (childless claim) the only reason was a child found not qualifying. A final
  determination of reckless or intentional disregard bars the credit for 2 years, fraud for 10 years. `i8862.pdf p. 1-2` example: a
  determination made in December 2025 bars tax years 2025 and 2026.
- **Refund timing**: refunds of EIC returns not before mid-February 2027 (`p. 44`).
- **Schedule EIC**: attach with a qualifying child, even one without a valid SSN (self-only EIC with a qualifying child).
- **Schedule 3-A**: the refunded part of the EIC (with ACTC, AOTC, adoption) is a federal public benefit (`forms/schedule-3-a.md`).

## 7. Married filing jointly / separately

Joint: both spouses' earned income and the joint AGI; the MFJ columns. Separate: only with a qualifying child and the separated-spouse
rule (Step 3 Q3-Q5); the single columns.

## 8. Forms to attach or keep

Schedule EIC (with a qualifying child), Form 8862 (when required), Schedule 3-A (unless the IRS figures the credit). The worksheets are
kept.

## 9. Where the amount goes next

Line 27a -> line 32a and Schedule 3-A (affected credit). Line 27a also enters Schedule 8812 line 24 / Credit Limit Worksheet B line 10
(Part II-B).

## 10. Worked example

Casey (fictional), single, one qualifying child with an SSN, W-2 box 1 $30,000, no other income; AGI $30,000. Worksheet A line 1 = $30,000;
row 30,000-30,050, midpoint $30,025: $4,427 - 15.98% x ($30,025 - $23,890) = $4,427 - $980.37 = $3,446.63 -> table **$3,447**. Line 3 =
line 1 -> line 6 = **$3,447** on line 27a. Line 27c is not checked.

## 11. 2026 amounts used

Step 1 / Worksheet limits and table parameters above (`p. 44-52`); investment income $12,200 (`p. 44`); church employee income $108.28
(`p. 46`); childless age window born after December 31, 1961 and before January 2, 2002 (`p. 45`).

## 12. IRS sources

`docs/IRS-Forms/2026/f1040.pdf` p. 2; `docs/books/2026/i1040gi.pdf` p. 44-64; `docs/IRS-Forms/2026/f1040sei.pdf`; `docs/books/2026/i8862.pdf`
p. 1-2.
