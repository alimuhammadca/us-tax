# Form 1040 lines 35a-35d - Amount refunded to you, direct deposit (2026)

Tax year 2026. Sources: `C:/us-tax/docs/IRS-Forms/2026/f1040.pdf` (IRS final), `C:/us-tax/docs/books/2026/i1040gi.pdf` (IRS 2026
draft), `C:/us-tax/docs/IRS-Forms/2026/f8888.pdf` and `C:/us-tax/docs/books/2026/i8888.pdf` (Form 8888 Rev. November 2026, IRS
drafts). Page = PDF page. App: `C:/us-tax/knowledge_2026/35abcd.md`. Flowchart: `C:/us-tax/flowcharts_2026/35abcd.md`. Form 8888:
`forms/8888.md`. One combined file for 35a-35d (they are one refund block on the form).

---

## 1. At a glance

Line 35a is the part of the overpayment (line 34) to be refunded: line 34 less line 36 (applied to 2027) and less any line 38
penalty. Lines 35b-35d give one account for direct deposit (routing number, checking or savings, account number). To split the refund
among two or three accounts, check the box on line 35a and attach Form 8888 instead of filling 35b-35d.

```text
line 35a = line 34 - line 36 - line 38      (each not below 0; 35a + 36 + 38 = 34)
35b / 35c / 35d: one account, or blank with the 35a box checked and Form 8888 attached
```

## 2. The IRS wording

- Form 1040 line 35a: "Amount of line 34 you want refunded to you. If Form 8888 is attached, check here"; 35b "Routing number", 35c
  "Type: Checking Savings", 35d "Account number" (`f1040.pdf p. 2`).
- "Starting in October 2025, the IRS will generally stop issuing paper checks for federal disbursements, including tax refunds, unless
  an exception applies." (`i1040gi.pdf p. 66`).
- "Complete lines 35b through 35d (if you want your refund deposited to only one account), or Check the box on line 35a and attach
  Form 8888 if you want to split the direct deposit of your refund into more than one account." (`i1040gi.pdf p. 66`).
- "Account must be in your name." (`i1040gi.pdf p. 66`). "If you file a joint return ... your spouse may get at least part of the
  refund." (`i1040gi.pdf p. 67`).
- IRA: refund can go to a traditional or Roth IRA, not a SIMPLE IRA; tell the trustee the year (`i1040gi.pdf p. 67`).
- "You can't have your refund deposited into more than one account if you file Form 8379" (`i1040gi.pdf p. 67`).
- Line 35b: "The routing number must be nine digits. The first two digits must be 01 through 12 or 21 through 32." (`i1040gi.pdf
  p. 67`).
- Line 35c: "Don't check more than one box." IRA / HSA / brokerage: ask the institution which box (`i1040gi.pdf p. 67`).
- Line 35d: "The account number can be up to 17 characters (both numbers and letters). Include hyphens but omit spaces and special
  symbols." (`i1040gi.pdf p. 67`).
- Amount You Owe: "you can enter your direct deposit information on lines 35b through 35d ... Don't include an amount on line 35a."
  (`i1040gi.pdf p. 68`).

## 3. What goes on this line

35a: the refund in whole dollars. 35b-35d: one U.S. account in the filer's name (checking, savings, or an IRA / HSA / brokerage account
treated as one of the two).

## 4. What does not go here

| Look-alike | Where it goes |
|---|---|
| Amount for 2027 estimated tax | Line 36 |
| Two or three accounts | Form 8888 lines 1-3, with the 35a box checked |
| Preparer's account | Not allowed (`i1040gi.pdf p. 66`) |

## 5. Where the numbers come from

| Source | Box / line | How it enters |
|---|---|---|
| Form 1040 | 34, 36, 38 | 35a = 34 - 36 - 38 |
| Filer's bank | routing, type, account | 35b-35d |
| Form 8888 | line 5 | must equal 35a (`i8888.pdf p. 2`) |

## 6. How to figure it, step by step

1. Start from line 34. Take out line 36 (if any) and the line 38 penalty (from 35a or 36, `i1040gi.pdf p. 69`).
2. Line 35a = what is left. If the penalty is more than line 34, 35a and 36 are -0-.
3. One account: fill 35b (9 digits, valid prefix), 35c (one box), 35d (up to 17 characters).
4. Two or three accounts: check the 35a box, leave 35b-35d blank, attach Form 8888.

## 7. Special cases and elections

- Form 8379 filers: one account only (`i1040gi.pdf p. 67`).
- Deceased taxpayer: Form 1310 unless a joint return with the deceased spouse or a court-appointed representative
  (`i1040gi.pdf p. 66`).
- Rejected deposits (name mismatch, invalid number, crossed-out entries) delay the refund (`i1040gi.pdf p. 67`).
- Balance due: 35b-35d may still be filled, with no 35a amount (`i1040gi.pdf p. 68`).

## 8. Married filing jointly / separately

One refund for a joint return; the spouse may get part of it; a joint refund to an individual account may be rejected by the bank
(`i1040gi.pdf p. 67`). Separate returns: each its own 35a-35d.

## 9. Forms to attach or keep

Form 8888 when the 35a box is checked. Form 1310 for a deceased taxpayer's refund (other filers).

## 10. Where the amount goes next

Line 35a = Form 8888 line 5 total.

## 11. Worked example

Fictional Sam and Jo Park, joint. Line 34 $3,000, line 36 $500, no penalty: line 35a $2,500. One savings account: 35b 250250025
(sample routing number from the instructions), 35c Savings, 35d 20202086.

## 12. 2026 amounts used

| Rule | Value | Source |
|---|---|---|
| Routing number | 9 digits, prefix 01-12 or 21-32 | `i1040gi.pdf p. 67` |
| Account number | up to 17 characters | `i1040gi.pdf p. 67` |
| Accounts on Form 8888 | up to three | `i1040gi.pdf p. 67`, `i8888.pdf p. 1` |

## 13. IRS sources

| Document | Page | Used for |
|---|---|---|
| `docs/IRS-Forms/2026/f1040.pdf` | 2 | Captions 35a-35d |
| `docs/books/2026/i1040gi.pdf` | 66-68 | Lines 35a-35d, direct deposit rules, owe case |
| `docs/books/2026/i1040gi.pdf` | 69 | Penalty taken out of 35a / 36 |
| `docs/books/2026/i8888.pdf` (Rev. November 2026, draft) | 1-2 | Split refund |
