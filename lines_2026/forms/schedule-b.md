# Schedule B (Form 1040) - Interest and Ordinary Dividends

Tax year 2026. What the IRS requires. How the app does it: `C:/us-tax/knowledge_2026/forms/schedule-b.md`. Picture:
`C:/us-tax/flowcharts_2026/forms/schedule-b.md`. First used by Form 1040 line 2b (`C:/us-tax/lines_2026/2b.md`), which covers every
taxable-interest item in full; ordinary dividends (Part II) are covered with line 3b, and line 3 with Form 8815
(`C:/us-tax/lines_2026/forms/8815.md`). This file covers the form as a whole: when it is required, its layout, and Part III.

Sources: `C:/us-tax/docs/IRS-Forms/2026/f1040sb.pdf` (Schedule B (2026), IRS final, created 6/9/26) and
`C:/us-tax/docs/books/2026/i1040sb.pdf` (2026 Instructions for Schedule B, IRS final); also `books/2026/i1040gi.pdf` (2026 draft),
`IRS-Forms/2026/f8815.pdf` (final), `books/2026/i8815.pdf`, `i8814.pdf` (2026 drafts), and Pub. 17 (2025 edition, `docs/books/p17.pdf`
- no 2026 edition yet). Page = PDF page. The 2026 form has the same lines and entry spaces as 2025 (14 payer rows on line 1, 15 on
line 5); the 2026 instructions change the year, the FBAR penalty amounts and the Form 3520-A due date.

---

## 1. At a glance

Schedule B is a one-page attachment in three parts. **Part I** lists every payer of taxable interest and ends in Form 1040 line 2b;
**Part II** lists every payer of ordinary dividends and ends in Form 1040 line 3b; **Part III** asks yes/no questions about foreign
financial accounts and foreign trusts. It is required when taxable interest or ordinary dividends are over $1,500, or when any of
seven other conditions applies. Part III must be completed when either total is over $1,500 or there is a foreign account or trust.

```text
Part I    line 1  = each taxable-interest payer and amount (seller-financed mortgage interest first, with the buyer's
                    name, address and SSN); under a subtotal the reductions "Nominee Distribution", "Accrued Interest",
                    "OID Adjustment", "ABP Adjustment"
          line 2  = add line 1
          line 3  = Form 8815 line 14 (excludable series EE / I savings bond interest)
          line 4  = line 2 - line 3                       ->  Form 1040 line 2b
Part II   line 5  = each ordinary-dividend payer and amount (1099-DIV box 1a); "Nominee Distribution" under a subtotal
          line 6  = add line 5                            ->  Form 1040 line 3b
Part III  line 7a = Q1 financial interest in / signature authority over a foreign financial account? (Yes / No)
                    Q2 if Yes: required to file FinCEN Form 114 (FBAR)? (Yes / No)
          line 7b = country names, if FinCEN Form 114 is required
          line 8  = distribution from, grantor of, or transferor to a foreign trust? (Yes / No)
```

Terms used below:

- **Nominee** - someone who receives income in their name that belongs to someone else.
- **OID / ABP** - original issue discount; amortizable bond premium (see `lines_2026/2b.md`).
- **FinCEN Form 114 (FBAR)** - Report of Foreign Bank and Financial Accounts, filed electronically with the Treasury's Financial
  Crimes Enforcement Network, never with the tax return.
- **Signature authority** - "the authority of an individual (alone or in conjunction with another individual) to control the
  disposition of assets held in a foreign financial account by direct communication ... to the bank or other financial institution"
  (`i1040sb.pdf p. 3`).

## 2. The IRS wording

**Schedule B (Form 1040) 2026** (`f1040sb.pdf p. 1`): Part I line 1 "List name of payer. If any interest is from a seller-financed
mortgage and the buyer used the property as a personal residence, see the instructions and list this interest first. Also show that
buyer's social security number and address"; margin note "If you received a Form 1099-INT, Form 1099-OID, or substitute statement
from a brokerage firm, list the firm's name as the payer and enter the total interest shown on that form"; line 2 "Add the amounts on
line 1"; line 3 "Excludable interest on series EE and I U.S. savings bonds issued after 1989. Attach Form 8815"; line 4 "Subtract
line 3 from line 2. Enter the result here and on Form 1040 or 1040-SR, line 2b"; "Note: If line 4 is over $1,500, you must complete
Part III." Part II line 5 "List name of payer"; line 6 "Add the amounts on line 5. Enter the total here and on Form 1040 or 1040-SR,
line 3b"; "Note: If line 6 is over $1,500, you must complete Part III." Part III: "You must complete this part if you (a) had over
$1,500 of taxable interest or ordinary dividends; (b) had a foreign account; or (c) received a distribution from, or were a grantor
of, or a transferor to, a foreign trust." Line 7a: "At any time during 2026, did you have a financial interest in or signature
authority over a financial account (such as a bank account, securities account, or brokerage account) located in a foreign country?
... If "Yes," are you required to file FinCEN Form 114 ...?" Line 7b: "If you are required to file FinCEN Form 114, list the name(s)
of the foreign country(ies) where the financial account(s) is (are) located". Line 8: "During 2026, did you receive a distribution
from, or were you the grantor of, or transferor to, a foreign trust? If "Yes," you may have to file Form 3520."

**When Schedule B is required** (`i1040sb.pdf p. 1`): "Use Schedule B (Form 1040) if any of the following applies. • You had over
$1,500 of taxable interest or ordinary dividends. • You received interest from a seller-financed mortgage and the buyer used the
property as a personal residence. • You have accrued interest from a bond. • You are reporting original issue discount (OID) of less
than the amount shown on Form 1099-OID. • You are reporting interest income of less than the amount shown on a Form 1099 due to
amortizable bond premium. • You are claiming the exclusion of interest from series EE or I U.S. savings bonds issued after 1989.
• You received interest or ordinary dividends as a nominee. • You had a financial interest in, or signature authority over, a
financial account in a foreign country or you received a distribution from, or were a grantor of, or transferor to, a foreign trust."
Pub. 17 (2025) lists two more interest conditions reported the same way (`p17.pdf p. 63`): savings bond interest that includes
amounts reported in a previous year, and interest on frozen deposits.

**Form 1040 instructions** (`i1040gi.pdf p. 26`): "Foreign accounts and trusts. You must complete Part III of Schedule B if you: • Had
a foreign account; or • Received a distribution from, or were a grantor of, or a transferor to, a foreign trust. You may also have to
file Form 3520." Line 2b (`p. 28`): "you must fill in and attach Schedule B if the total is over $1,500 or any of the other conditions
listed at the beginning of the Schedule B instructions applies to you."

**More space** (`i1040sb.pdf p. 1`): "You can list more than one payer on each entry space for lines 1 and 5, but be sure to clearly
show the amount paid next to each payer's name. Add the separate amounts paid by the payers listed on an entry space and enter the
total in the "Amount" column. If you still need more space, attach separate statements using the same format as lines 1 and 5, but
show your totals on Schedule B. Put your name and social security number (SSN) on the statements and attach them at the end of your
return."

**Reductions** (`i1040sb.pdf p. 1-2`): nominees - "report the total on line 1 ... Under your last entry on line 1, put a subtotal of
all interest listed on line 1. Below this subtotal, enter "Nominee Distribution" and show the total interest you received as a
nominee. Subtract this amount from the subtotal and enter the result on line 2"; accrued interest - the same, "identify the amount to
be subtracted as "Accrued Interest""; OID - "If you are reporting OID in an amount less than the amount shown in box 1 or box 8 of Form
1099-OID ... identify the amount to be subtracted as "OID Adjustment." However, if the payer reported to you a net amount of OID ...
no reduction ... is permitted"; ABP - "If you elect to reduce your interest income on a taxable bond by the amount of taxable
amortizable bond premium ... identify the amount to be subtracted as "ABP Adjustment." However, if the payer reported to you a net
amount of interest income ... no reduction ... is permitted on Schedule B for the bond."

## 3. What goes on this form

- **Part I:** every taxable interest item (full list in `lines_2026/2b.md` section 3), seller-financed mortgage interest first; the
  reductions below a subtotal; line 3 the Form 8815 exclusion.
- **Part II:** every ordinary dividend (1099-DIV box 1a and substitute statements, Schedule K-1 ordinary dividends, dividends with no
  Form 1099-DIV, and the Form 8814 line 9 amount identified as "Form 8814" when a parent reports a child's dividends - see line 3c),
  less nominee dividends (`i1040sb.pdf p. 2`).
- **Part III:** the foreign account and foreign trust answers and the country names.

## 4. What does not go here

| Look-alike item | Where it goes instead | Source |
|---|---|---|
| Tax-exempt interest (1099-INT box 8, 1099-OID box 11 and box 2 of a tax-exempt bond, 1099-DIV box 12) | Form 1040 line 2a ("Don't report on line 1 any tax-exempt interest") | `i1040sb.pdf p. 1-2` |
| Market discount on a tax-exempt bond | Part I line 1 - it **is** taxable interest | `i1040sb.pdf p. 1` |
| Private activity bond interest (1099-INT box 9) | Form 6251 line 2g (it stays in line 2a) | `i1040sb.pdf p. 2` |
| Qualified dividends (1099-DIV box 1b) | Form 1040 line 3a; part of, not added to, line 5 | `i1040gi.pdf p. 28-29` |
| Early withdrawal penalty (1099-INT box 2) | Schedule 1 line 18; not netted against interest | `f1099int.pdf p. 5` |
| FinCEN Form 114 itself | "Do not attach FinCEN Form 114 to your tax return" | `i1040sb.pdf p. 3` |
| Form 3520 | "Don't attach Form 3520 to Form 1040 or Form 1040-SR. Instead, file it at the address shown in its instructions" | `i1040sb.pdf p. 3` |
| Form 8938 | Its own form attached to the return, required "Regardless of whether you are required to file FinCEN Form 114" | `i1040sb.pdf p. 2` |

## 5. Where the numbers come from

| Source | Box / line | Where it lands |
|---|---|---|
| Form 1099-INT | Boxes 1, 3 (10 under a section 1278(b) election) | Line 1, under the payer |
| Form 1099-INT | Boxes 11, 12 | "ABP Adjustment" |
| Form 1099-OID | Boxes 1, 8, box 2 of a taxable bond (5 under the election) | Line 1 |
| Form 1099-OID | Box 6 / box 10 | "OID Adjustment" / "ABP Adjustment" |
| Schedule K-1 (1065 box 5, 1120-S box 4, 1041 box 1) | Interest | Line 1 |
| Buyer of seller-financed property | Interest, buyer's name, address, SSN | Line 1, first |
| Your records | Nominee interest, accrued interest paid | "Nominee Distribution", "Accrued Interest" |
| Form 8815 | Line 14 | Line 3 |
| Form 1099-DIV, K-1s, Form 8814 line 9 | Box 1a; 1065 box 6a, 1120-S box 5a, 1041 box 2a | Line 5 |
| Your records / FinCEN Form 114 rules | Accounts, countries; trust distributions, grants, transfers | Lines 7a, 7b, 8 |

## 6. How to fill it in, line by line

Header: the name(s) shown on the return and **your** SSN.

**Part I - Interest**

1. **Line 1.** Each payer of taxable interest and the amount, seller-financed interest first with the buyer's name, address and SSN
   ("If you don't show the buyer's name, address, and SSN, or let the buyer know your SSN, you may have to pay a $50 penalty",
   `i1040sb.pdf p. 1`). A brokerage firm is the payer for its statement.
2. **Reductions.** A subtotal under the last entry, then each reduction as a labelled amount: "Nominee Distribution" (also give the
   owner a Form 1099-INT / 1099-OID unless the owner is your spouse), "Accrued Interest", "OID Adjustment", "ABP Adjustment"; savings
   bond interest reported earlier and frozen-deposit interest the same way (`p17.pdf p. 63`).
3. **Line 2.** Add line 1.
4. **Line 3.** Form 8815 line 14 - "If, during 2026, you cashed series EE or I U.S. savings bonds issued after 1989 and you paid
   qualified higher education expenses for yourself, your spouse, or your dependents, you may be able to exclude part or all of the
   interest on those bonds" (`i1040sb.pdf p. 2`). Not when married filing separately (`i8815.pdf p. 1`).
5. **Line 4.** Line 2 - line 3; enter on **Form 1040 line 2b**. Over $1,500 -> complete Part III.

**Part II - Ordinary dividends**

6. **Line 5.** Each payer and its ordinary dividends (box 1a), the Form 8814 amount identified as "Form 8814", nominee dividends under
   a subtotal as "Nominee Distribution" (`i1040sb.pdf p. 2`).
7. **Line 6.** Add line 5; enter on **Form 1040 line 3b**. Over $1,500 -> complete Part III.

**Part III - Foreign accounts and trusts**

8. **Line 7a, question 1.** "Check the "Yes" box if at any time during 2026 you had a financial interest in or signature authority over
   a financial account located in a foreign country ... Check the "Yes" box even if you aren't required to file FinCEN Form 114"
   (`i1040sb.pdf p. 2`). A financial account includes bank, securities, brokerage, commodity futures or options accounts, cash-value
   insurance and annuity policies, and mutual fund shares; it is foreign if physically outside the United States (a foreign branch of
   a U.S. bank counts, a U.S. branch of a foreign bank does not). "Don't consider the exceptions relating to signature authority in
   answering Question 1" (`i1040sb.pdf p. 2-3`).
9. **Line 7a, question 2.** Only after a "Yes" to question 1: "Check the "Yes" box if you are required to file the form. Check the "No"
   box if you aren't" - the FinCEN instructions decide; generally required "if the aggregate value of foreign financial accounts
   exceeds $10,000 at any time during 2026" (`i1040sb.pdf p. 3`).
10. **Line 7b.** If FinCEN Form 114 is required, the country or countries; "Attach a separate statement if you need more space"
    (`i1040sb.pdf p. 3`).
11. **Line 8.** Yes if during 2026 you received a distribution from a foreign trust ("a loan of cash or marketable securities is
    generally considered to be a distribution"), or were the grantor of, or transferor to, a foreign trust that existed during 2026
    (`i1040sb.pdf p. 3`); Form 3520 may be due, and an owner under the grantor trust rules must see that the trust files Form 3520-A,
    "due on March 15, 2027, for a calendar year trust".

## 7. Special cases

| Case | Rule | Source |
|---|---|---|
| More payers than entry spaces | Several payers per space with each amount and their total; then a statement in the same format, totals on Schedule B, name and SSN on it, attached at the end | `i1040sb.pdf p. 1` |
| Payer already netted premium | No further ABP / OID Adjustment for that bond | `i1040sb.pdf p. 2` |
| Seller or buyer with no SSN | Use the appropriate TIN | `i1040sb.pdf p. 1` |
| Officer / director / 10% owner of a foreign corporation | May have to file Form 5471 (not part of Schedule B) | `i1040sb.pdf p. 2` |
| FBAR penalties | Civil penalty up to $16,536; willful up to the greater of $165,353 or 50% of the balance; criminal penalties possible (2025: $10,000 / $100,000) | `i1040sb.pdf p. 3` |
| Child's dividends by parent's election | Form 8814 line 9 on line 5 as "Form 8814" | `i8814.pdf` |

## 8. Married filing jointly / separately

- **Joint return:** one Schedule B listing both spouses' payers; one set of Part III answers on the joint return. The instructions do
  not say in words how a spouse's own foreign account is answered on a joint return; the form asks "did you" on the joint return.
- **Separate returns:** each spouse files their own Schedule B with their own items and Part III answers; line 3 is always blank
  (Form 8815 not allowed, `i8815.pdf p. 1`).

## 9. Forms to attach or keep

| Form | Filed with the return? |
|---|---|
| Schedule B | Attached when any condition in section 2 applies (Attachment Sequence No. 08) |
| Continuation statements for lines 1 / 5 / 7b | Attached at the end of the return (`i1040sb.pdf p. 1, 3`) |
| Form 8815 | Attached when line 3 has an amount (form line 3) |
| FinCEN Form 114; Forms 3520 / 3520-A | Never attached; filed separately (`i1040sb.pdf p. 3`) |
| Form 8938 | Attached when required (`i1040sb.pdf p. 2`) |

## 10. Where the amounts go next

- **Line 4 -> Form 1040 line 2b**; **line 6 -> Form 1040 line 3b**.
- **Line 2** (interest before the exclusion) is Form 8815 Line 9 Worksheet line 1 (`i8815.pdf p. 2`).
- **Line 3** reduces educator expenses on Schedule 1 line 11 (`i1040gi.pdf p. 97`).
- **Part III** answers point to filings outside the return (FinCEN Form 114, Forms 3520 / 3520-A) and to Form 8938.

## 11. Worked example

Alex Sample (000-00-0001) and Jordan Sample (000-00-0002) file jointly. Pat Buyer (000-00-0031, 12 Elm St, Springfield) pays $1,200 of
interest on the note for Alex's old house (Pat's home); First Bank Form 1099-INT box 1 $900; Broker A box 1 $2,000 (of which $300
belongs to Jordan's sister); U.S. Treasury box 3 $4,000 (series EE bonds cashed); Form 8815 line 14 $1,500; Fund Co Form 1099-DIV box
1a $1,100; Broker A box 1a $700; Jordan's savings account at a bank in Toronto, highest balance $14,000 in 2026.

Part I: Pat Buyer $1,200 (with SSN and address), First Bank $900, Broker A $2,000, U.S. Treasury $4,000; subtotal $8,100; Nominee
Distribution ($300). **Line 2 $7,800, line 3 $1,500, line 4 $6,300 -> Form 1040 line 2b.** Part II: **line 6 $1,800 -> line 3b.**
Part III (required): 7a Q1 **Yes**; Q2 **Yes** (over $10,000 - FinCEN Form 114 filed separately); 7b **Canada**; line 8 **No**.

## 12. 2026 amounts used

| Amount | Value | Source |
|---|---|---|
| Schedule B / Part III threshold | Over $1,500 of taxable interest or ordinary dividends | `i1040sb.pdf p. 1`; `f1040sb.pdf` notes |
| FBAR filing threshold | Aggregate value over $10,000 at any time in 2026 | `i1040sb.pdf p. 3` |
| FBAR civil penalty | Up to $16,536; willful: greater of $165,353 or 50% of the balance | `i1040sb.pdf p. 3` |
| Seller-financed mortgage identification penalty | $50 | `i1040sb.pdf p. 1` |
| Form 3520-A due date (calendar-year trust) | March 15, 2027 | `i1040sb.pdf p. 3` |
| Entry spaces | 14 on line 1, 15 on line 5 | `f1040sb.pdf` |

## 13. IRS sources

| Document | Pages | Used for |
|---|---|---|
| `IRS-Forms/2026/f1040sb.pdf` (Schedule B (2026), final) | 1 | Line wording, notes after lines 4 and 6, Part III |
| `books/2026/i1040sb.pdf` (2026, final) | 1 | When required, more space, line 1, seller-financed, nominees |
| | 2 | Accrued interest, OID / ABP adjustments, tax-exempt interest, line 3, line 5, Form 5471, Form 8938, line 7a Q1 |
| | 3 | Account definitions, signature authority, Q2, FBAR threshold and penalties, line 7b, line 8, Forms 3520 / 3520-A |
| `books/2026/i1040gi.pdf` (2026 draft) | 26, 28, 97 | Part III; line 2b; educator expenses less Form 8815 |
| `books/2026/i8815.pdf` (2026 draft) | 1-2 | No exclusion on MFS; Line 9 Worksheet line 1 |
| `docs/books/p17.pdf` (Pub. 17, 2025) | 63 | Schedule B conditions 4 and 6 |
