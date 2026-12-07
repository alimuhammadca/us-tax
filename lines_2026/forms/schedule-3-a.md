# Schedule 3-A (Form 1040) - Federal Public Benefit (new for 2026)

Tax year 2026. What the IRS requires. How the app does it: `C:/us-tax/knowledge_2026/forms/schedule-3-a.md`. Picture:
`C:/us-tax/flowcharts_2026/forms/schedule-3-a.md`. The lines it feeds: `lines_2026/32abc.md`.

Sources: `docs/books/2026/i1040gi.pdf` (IRS 2026 draft) p. 3, 4, 44, 47, 65-66, 122-124 ("Instructions for Schedule 3-A"). **The Schedule
3-A form is not in the sources** - the IRS has not published it (no row in `docs/IRS-Forms/2026/_status-2026-12-01.csv`); its lines 1-6 are
known only from the instructions' references to "line 5" and "line 6". Page = PDF page.

---

## 1. What it is

Under the Personal Responsibility and Work Opportunity Reconciliation Act of 1996 (PRWORA), a "federal public benefit" includes payments
provided by a federal agency. For 2026 the IRS treats **the refunded portion** of four "affected refundable credits" - the adoption credit,
the child tax credit (as the ACTC), the American opportunity credit and the EIC - as a federal public benefit, which only a U.S. citizen,
U.S. national or qualified alien may receive (`p. 122`). Schedule 3-A figures that amount and records whether the filer receives it.
The credits themselves are still claimed: "you may still claim the non-refunded portion of the affected credits" (`p. 122`).

"Complete Schedule 3-A only if you have on Form 1040 amounts entered on line 27a for the earned income credit (EIC), line 28 for the
additional child tax credit (ACTC), line 29 for refundable American opportunity credit (AOTC), or line 30 for the refundable adoption
credit" (`p. 122`). With an IRS-figured EIC, "don't file Schedule 3-A" (`p. 47`).

## 2. The lines (from the instructions)

```text
Part I   lines 1-4  the four credits (refundable adoption, ACTC, refundable AOTC, EIC) and their total   [form not published]
         line 5     "your income tax liability (the amount shown on Schedule 3-A, line 5)"                [definition not published]
         line 6     total of the credits - line 5, if more (the federal public benefit)
         line 7     want to receive it?  Yes -> line 8;  No -> line 6 to Form 1040 line 32b, skip Part II
Part II  line 8     U.S. citizen, U.S. national or qualified alien?  Yes -> 0 on line 8 and on line 32b;
                    No -> line 6 on line 8 and on line 32b
```

- `p. 122`: "To calculate the federal public benefit, you first add the credit amounts for the refundable adoption credit, ACTC,
  refundable AOTC, and EIC. In general, if this total amount is greater than your income tax liability (the amount shown on Schedule 3-A,
  line 5), then the difference between the total amount of these credits and your income tax liability is the federal public benefit."
- `p. 124` line 7: "If you want to receive your federal public benefit from line 6 ... check "Yes." Then go to line 8. If you do not want to
  receive your federal public benefit, check "No." Then enter the amount from line 6 on Form 1040, 1040-SR, or 1040-NR, line 32b ... Do not
  complete Part II of this form."
- `p. 124` line 8 (unmarried / separate): citizen, national or qualified alien -> "Yes", 0; otherwise "No", line 6. Joint: "If you or your
  spouse are a U.S. citizen, U.S. national, or qualified alien ... check "Yes."" - "If only one spouse is ..., the other spouse on the
  joint return will be treated as a qualified alien for this purpose."

## 3. Who is a qualified alien (`p. 122-123`)

Lawful permanent resident; asylee; refugee; parolee for at least 1 year (INA 212(d)(5)); deportation withheld (INA 243(h) / 241(b)(3));
conditional entrant (INA 203(a)(7) before April 1, 1980); Cuban and Haitian entrant; Compact of Free Association resident; certain
battered aliens (PRWORA 431(c)). "If you are lawfully present in the United States or are authorized to work in the United States, you
may or may not be a qualified alien."

## 4. Timing (`p. 123-124`)

Status is tested "on the date you file an original or amended return first claiming any amount of the EIC, CTC, AOTC, and/or the adoption
credit for the tax year" (claiming any part, refundable or not; the CTC includes the ACTC; an adoption-credit carryforward is not a
claim). A later status change does not cure a return already filed claiming the credit (Example 2); a credit first claimed on an amended
return filed after the change is eligible (Example 3).

## 5. Worked example

Ira (fictional), single, a lawful permanent resident: EIC $1,500, ACTC $1,000; income tax liability $400. Line 6 = $2,500 - $400 = $2,100.
Line 7 Yes; line 8 Yes (qualified alien) -> Form 1040 line 32b = **$0**. Same facts, but Ira is not a qualified alien: line 8 No -> line 8
and line 32b = **$2,100**; the $400 still offsets tax.

## 6. Open points (IRS has not settled them in the sources)

- The meaning of line 5 "income tax liability" (Form 1040 line 22? line 24a? less other credits?) - to be checked when the form is
  published.
- Lines 1-4 order and wording.

## 7. IRS sources

`docs/books/2026/i1040gi.pdf` p. 3, 4, 44, 47, 65-66, 122-124.
