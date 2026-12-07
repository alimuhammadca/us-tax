# Form 1040 lines 25a-25d - Federal income tax withheld

Tax year 2026. What the IRS requires. How the app does it: `C:/us-tax/knowledge_2026/25abcd.md`. Picture:
`C:/us-tax/flowcharts_2026/25abcd.md`.

Sources: `docs/IRS-Forms/2026/f1040.pdf` (IRS final 2026) p. 2; `docs/books/2026/i1040gi.pdf` (IRS 2026 draft) p. 42; the statement
forms' own instructions as mapped in `C:/us-tax/mappings_2026/` (W-2, 1099 series, SSA-1099, RRB-1099, W-2G, 1042-S). Page = PDF page.

---

## 1. At a glance

Line 25 collects the federal income tax already taken out of the filer's pay and other income during 2026, split by the kind of
statement it was reported on. Line 25d is their total and is a payment on line 33.

```text
25a = Forms W-2, box 2 (+ Form 4852 substitute W-2 withholding)
25b = Forms 1099 box 4 (1099-R, -INT, -DIV, -OID, -B, -DA, -G, -MISC, -NEC, -K, -PATR) + SSA-1099 box 6 + RRB-1099 box 10
      (+ RRB-1099-R box 9, Form 4852 substitute 1099-R withholding)
25c = W-2G box 4 + Form 8959 line 24 + Schedule K-1 withholding + Form 1042-S / 8805 / 8288-A withholding
25d = 25a + 25b + 25c
```

## 2. The IRS wording

Form 1040 (2026) p. 2: "25 Federal income tax withheld from: 25a Form(s) W-2 ... 25b Form(s) 1099 ... 25c Other forms (see
instructions) ... 25d Add lines 25a through 25c".

`i1040gi.pdf p. 42`:

- Line 25a: "Add the amounts shown as federal income tax withheld on your Form(s) W-2. Enter the total on line 25a. The amount withheld
  should be shown in box 2 of Form W-2. Attach your Form(s) W-2 to your return."
- Line 25b: "Include on line 25b any federal income tax withheld on your Form(s) 1099-R. The amount withheld should be shown in box 4.
  ... If you received a 2026 Form 1099 showing federal income tax withheld on dividends, taxable or tax-exempt interest income,
  unemployment compensation, social security benefits, railroad retirement benefits, or other income you received, include the amount
  withheld in the total on line 25b. This should be shown in box 4 of Form 1099, box 6 of Form SSA-1099, or box 10 of Form RRB-1099."
- Line 25c: "Federal income tax withheld on your Form(s) W-2G ... box 4"; "Additional Medicare Tax you had withheld. Include the amount
  shown on Form 8959, line 24"; "Federal income tax withheld that is shown on a Schedule K-1"; "Tax withheld that is shown on Form
  1042-S, Form 8805, or Form 8288-A."

## 3. What goes on these lines

- 25a: Form W-2 box 2 for every W-2 of this return's filer(s); Form 4852 line 7e (substitute for a missing W-2).
- 25b: box 4 of each Form 1099 listed above, including backup withholding (for example Form 1099-NEC, -MISC, -K, -B, -PATR box 4);
  Form SSA-1099 box 6 (voluntary withholding); Form RRB-1099 box 10; Form RRB-1099-R box 9; Form 4852 line 8f (substitute 1099-R).
- 25c: Form W-2G box 4; Form 8959 line 24 (Additional Medicare Tax withheld, Part V); federal income tax withheld shown on a Schedule
  K-1 (for example Schedule K-1 (Form 1041) box 13 code B, Schedule K-1 (Form 1065) box 13 code O backup withholding); Form 1042-S box
  10; Form 8805; Form 8288-A.

## 4. What does not go here

- Social security, Medicare and RRTA tax withheld (W-2 boxes 4 and 6, box 14 tier 1 / tier 2) - not income tax. Too much social security
  or tier 1 RRTA tax from two or more employers is a credit on Schedule 3 line 11 (`forms/schedule-3-part2.md`).
- Tax withheld by Guam, American Samoa or the U.S. Virgin Islands (box 2 of Form W-2GU / W-2AS / W-2VI) - credited through Form 5074,
  Form 1116, or Form 8689 (Schedule 3 line 13z "Form 8689", `i1040gi.pdf p. 121`), never line 25a.
- State and local tax withheld (W-2 boxes 17 / 19, 1099 state boxes) - Schedule A.
- Estimated tax payments and last year's overpayment applied - line 26.
- Amount paid with an extension request - Schedule 3 line 10.

## 5. Where the numbers come from

| Source | Box | Line |
|---|---|---|
| Form W-2 (`mappings_2026/w-2.md`) | 2 | 25a |
| Form 4852 | 7e (W-2 substitute) / 8f (1099-R substitute) | 25a / 25b |
| Form 1099-R, -INT, -DIV, -OID, -B, -DA, -G, -MISC, -NEC, -K, -PATR | 4 | 25b |
| Form RRB-1099-R | 9 | 25b |
| Form SSA-1099 | 6 | 25b |
| Form RRB-1099 | 10 | 25b |
| Form W-2G | 4 | 25c |
| Form 8959 | line 24 | 25c |
| Schedule K-1 (1041 / 1065 / 1120-S) | federal income tax / backup withholding item | 25c |
| Form 1042-S | 10 | 25c |
| Form 8805, Form 8288-A | tax withheld | 25c |

## 6. How to figure it, step by step

1. Add box 2 of every Form W-2 of the filer (and spouse on a joint return) -> line 25a.
2. Add the withholding of every Form 1099 / SSA-1099 / RRB-1099 -> line 25b.
3. Add W-2G box 4, Form 8959 line 24, K-1 withholding and Form 1042-S / 8805 / 8288-A withholding -> line 25c.
4. Line 25d = 25a + 25b + 25c.

## 7. Special cases

- Form 4852 replaces a missing or wrong Form W-2 / 1099-R; its withholding goes where the statement's would.
- Form 1099 backup withholding (24%) is income tax withheld and goes on 25b like any other box 4.
- Social security benefits on line 6a: the box 6 / box 10 withholding follows the statements whose benefits are on that line.

## 8. Married filing jointly / separately

Joint return: both spouses' statements. Separate return: only the filer's own statements (each statement belongs to the person named
as employee / recipient). Community-property rules split income, but withholding is credited under the state rules described in
Pub. 555 (not in the sources); the app keeps withholding with the person named on the statement.

## 9. Forms to attach or keep

Attach Forms W-2, W-2G and 1099-R (when tax was withheld) to the front of the return; Form 8959; Form 1042-S / 8805 / 8288-A "to assist in
processing" (`i1040gi.pdf p. 42`). Other 1099s are kept.

## 10. Where the amount goes next

Line 25d -> line 33 (total payments). Form 2210 uses the withholding (treated as paid evenly, or on the actual dates).

## 11. Worked example

Alex (fictional) has a Form W-2 box 2 of $6,200, a Form 1099-R box 4 of $800, a Form 1099-NEC box 4 of $240 (backup withholding) and a
Form W-2G box 4 of $500. Line 25a = $6,200; 25b = $800 + $240 = $1,040; 25c = $500; 25d = **$7,740**.

## 12. 2026 amounts used

None (amounts come from the statements).

## 13. IRS sources

`docs/IRS-Forms/2026/f1040.pdf` p. 2; `docs/books/2026/i1040gi.pdf` p. 42 (lines 25a-25c), p. 121 (Form 8689 on Schedule 3 line 13z).
