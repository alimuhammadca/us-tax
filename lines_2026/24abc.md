# Form 1040 lines 24a, 24b, 24c - Total tax, section 1062 installment, and their sum

Tax year 2026. What the IRS requires. How the app does it: `C:/us-tax/knowledge_2026/24abc.md`. Picture: `C:/us-tax/flowcharts_2026/24abc.md`.
Form 1062: `lines_2026/forms/1062.md`. Previous line: `lines_2026/23.md`.

One combined file: the 2025 template was one `24.md` (one line); the 2026 form splits line 24 into 24a, 24b and 24c.

Sources: `docs/IRS-Forms/2026/f1040.pdf` (IRS final); `docs/books/2026/i1040gi.pdf` (2026 draft) p. 6, 42, 66, 120. Page = PDF page.

---

## 1. At a glance

```text
24a = line 22 + line 23                       "This is your total tax"
24b = Form 1062, line 15                      first installment of the section 1062 tax (new for 2026)
24c = 24a + 24b                               compared with line 33 on lines 34 and 37
```

New for 2026. Line 24 became 24a, and lines 24b / 24c were added for the section 1062 election (installment payment of the tax on a sale
of qualified farmland property to a qualified farmer).

## 2. The IRS wording

- Form 1040 (2026) p. 2: "24a Add lines 22 and 23. This is your total tax"; "24b Enter amount from Form 1062, line 15"; "24c Add lines 24a
  and 24b". Line 34: "If line 33 is more than line 24c, subtract line 24c from line 33"; line 37: "Subtract line 33 from line 24c".
- `i1040gi.pdf` p. 6: "Line 24 expanded. For 2026, line 24 (your 'total tax') is now line 24a. If you made a proper election under section
  1062, you will report the first installment of the net income tax liability on the sale or exchange of qualified farmland to a qualified
  farmer from Form 1062, line 15, on line 24b."
- `i1040gi.pdf` p. 42: "On line 24b enter the amount from Form 1062, line 15. This is the amount of the first installment due after making
  a proper election under section 1062 to defer the applicable net income tax liability on the sale or exchange of qualified farmland
  property to a qualified farmer."
- `i1040gi.pdf` p. 120 (Schedule 3 line 13e): "Enter your total section 1062 applicable net tax liability from Form 1062, line 14."
- `i1040gi.pdf` p. 66 (Section 1062 Election): "Any payment amount that is more than the installment amount will be applied to your next
  scheduled installment. You will only receive a refund or have credit elect payments applied when your total income tax, including your
  entire section 1062 liability, is paid in full."

## 3. What goes on these lines

- 24a: the tax after nonrefundable credits (line 22) plus the Schedule 2 Part II taxes (line 23). Line 22 is never below zero, so 24a is
  zero or more. 24a still includes the whole tax on the farmland gain.
- 24b: only the Form 1062 line 15 first installment; blank without a section 1062 election.
- 24c: 24a + 24b.

## 4. What does not go here

Payments and refundable credits (lines 25-33). The whole section 1062 liability (Form 1062 line 14) is not a tax line - it goes on
Schedule 3 line 13e, which reaches line 31 as a payment-type amount, so that only the first installment (24b) is due with the return.

## 5. Where the numbers come from

| Line | Source |
|---|---|
| 24a | Form 1040 line 22 (`lines_2026/22.md`) + line 23 (Schedule 2 line 21, `lines_2026/23.md`) |
| 24b | Form 1062 line 15 (`forms/1062.md`) |
| 24c | 24a + 24b |

## 6. How to figure it, step by step

1. Line 24a = line 22 + line 23.
2. If you made the section 1062 election, complete Form 1062: line 14 (applicable net tax liability) goes to Schedule 3 line 13e; line 15
   (first installment) goes to line 24b.
3. Line 24c = line 24a + line 24b.
4. Lines 34 / 37 compare line 33 (which includes Schedule 3 line 13e through line 31) with line 24c.

Net effect: tax due with the return = 24a - (Form 1062 line 14) + (Form 1062 line 15) = the tax without the deferred part + the first
installment.

## 7. Special cases and elections

- **Section 1062 election** (`forms/1062.md`): the remaining three installments are paid in later years. An overpayment on a return with the
  election is applied to the next installment - no refund (and no credit to next year's estimated tax) until the whole section 1062 liability
  is paid (`p. 66`).
- **Form 1040-NR**: line 23b instead of 23 (Schedule 2 line 21 text); not in this app.

## 8. Married filing jointly / separately

One line 24a / 24b / 24c per return. On a joint return Form 1062 covers the joint return's tax.

## 9. Forms to attach or keep

Form 1062 (and, for a partner / shareholder, Schedule A (Form 1062) and a copy of the covenant - 2026 K-1 instructions) with the election.

## 10. Where the amount goes next

- 24c -> lines 34 (overpaid) / 37 (owed).
- 24a -> Form 2210 (current-year tax), the Schedule 3-A tests (`lines_2026/32*.md`, step 37), estimated tax worksheets.

## 11. Worked example (fictional)

Pat and Lee Moreno, MFJ. Line 22 $48,000 (it includes $32,000 tax caused by an elected farmland gain); line 23 $2,000.

- 24a = 48,000 + 2,000 = **50,000**.
- Form 1062 line 14 = 32,000 (Schedule 3 line 13e); line 15 = 32,000 / 4 = 8,000 -> **24b = 8,000**.
- 24c = 50,000 + 8,000 = **58,000**.
- Withholding $20,000; line 33 = 20,000 + 32,000 = 52,000; line 37 = 58,000 - 52,000 = **6,000** owed
  (= 50,000 - 32,000 + 8,000 - 20,000).

The four-equal-installments rule is section 1062 as quoted by the instructions; Form 1062's own line 15 wording is not in the sources.

## 12. 2026 amounts used

None (no thresholds); the installment count (four) is from section 1062 (`books/p17.pdf`, Pub. 17 for 2025, p. 4: "pay the net income tax liability on
the sale or exchange in four equal installments").

## 13. IRS sources

`IRS-Forms/2026/f1040.pdf` p. 2; `books/2026/i1040gi.pdf` p. 6, 42, 66, 120; `books/p17.pdf` (Pub. 17 for 2025) p. 4; 2026 Instructions
for Schedule K-1 (Form 1065) / (Form 1120-S) (Form 1062 attachments). Form 1062 and its instructions are not in the sources.
