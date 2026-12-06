# Schedule SE (Form 1040) - Self-Employment Tax

Tax year 2026. What the IRS requires. How the app does it: `C:/us-tax/knowledge_2026/forms/schedule-se.md`. Picture:
`C:/us-tax/flowcharts_2026/forms/schedule-se.md`. Written with Form 1040 line 8 part A (Schedule C, `lines_2026/forms/schedule-c.md`);
Schedule F and Form 1065 K-1 box 14 inputs are covered in `lines_2026/forms/schedule-f.md` and `mappings_2026/schedule-k1-1065.md`.

Sources: `C:/us-tax/docs/IRS-Forms/2026/f1040sse.pdf` (Schedule SE (Form 1040) 2026, IRS final, created 4/27/26) and
`C:/us-tax/docs/books/2026/i1040sse.pdf` (2026 Instructions for Schedule SE, **IRS final**); also `IRS-Forms/2026/f1040s1.pdf`
(line 15), `IRS-Forms/2026/f1040s2.pdf` (line 4) and `books/2026/i1040sc.pdf` (line 31). Page = PDF page.

**What changed for 2026** (`i1040sse.pdf p. 1`; `f1040sse.pdf p. 1-2`): the social security wage base is **$184,500**; the optional
methods use **$7,560** (maximum), **$11,340** (farm gross income), **$8,186** (net profit) and **72.189%**; the CRP filing test is
$434. The form lines are the same as 2025.

---

## 1. At a glance

Schedule SE figures the social security and Medicare tax of a self-employed person. Each person with self-employment income files
their own Schedule SE (on a joint return, two). Net earnings = 92.35% of the combined farm and nonfarm profit (plus church employee
income); no tax under $400. The social security part (12.4%) applies only up to the wage base left after the person's W-2 social
security wages; the Medicare part (2.9%) applies to all of it.

```text
line 1a = Schedule F line 34 + farm partnership K-1 (1065) box 14 code A
line 1b = (CRP payments, if receiving social security retirement / disability benefits)       negative
line 2  = Schedule C line 31 + K-1 (1065) box 14 code A (nonfarm) + other SE income (clergy ...)
line 3  = 1a + 1b + 2
line 4a = line 3 x 92.35% if line 3 > 0, else line 3
line 4b = optional methods (line 15 + line 17)
line 4c = 4a + 4b; under $400 -> stop (unless church employee income: enter 0 and continue)
line 5a = church employee income (W-2);  5b = 5a x 92.35%, 0 if under $100
line 6  = 4c + 5b
line 7  = $184,500
line 8a = W-2 boxes 3 + 7 and RRTA tier 1 compensation; 8b = Form 4137 line 10; 8c = Form 8919 line 10; 8d = 8a + 8b + 8c
line 9  = line 7 - line 8d, not below 0
line 10 = smaller of line 6 or line 9 x 12.4%
line 11 = line 6 x 2.9%
line 12 = 10 + 11  -> Schedule 2 line 4
line 13 = line 12 x 50%  -> Schedule 1 line 15
```

## 2. The IRS wording

**Form** (`f1040sse.pdf p. 1`): line 2 "Net profit or (loss) from Schedule C, line 31; and Schedule K-1 (Form 1065), box 14, code A
(other than farming)"; line 4c "Combine lines 4a and 4b. If less than $400, stop; you don't owe self-employment tax. Exception: If
less than $400 and you had church employee income, enter -0- and continue"; line 7 "Maximum amount of combined wages and
self-employment earnings subject to social security tax or the 6.2% portion of the 7.65% railroad retirement (tier 1) tax for 2026
... $184,500"; line 12 "Self-employment tax. Add lines 10 and 11. Enter here and on Schedule 2 (Form 1040), line 4"; line 13
"Deduction for one-half of self-employment tax. Multiply line 12 by 50% (0.50). Enter here and on Schedule 1 (Form 1040), line 15".
Part II (`p. 2`): "Farm optional method. You may use this method only if (a) your gross farm income wasn't more than $11,340, or (b)
your net farm profits were less than $8,186 ... Nonfarm optional method. You may use this method only if (a) your net nonfarm
profits were less than $8,186 and also less than 72.189% of your gross nonfarm income, and (b) you had net earnings from
self-employment of at least $400 in 2 of the prior 3 years. Caution: You may use this method no more than five times."

**Who must file** (`i1040sse.pdf p. 1`): "You must file Schedule SE if: • The amount on line 4c of Schedule SE is $400 or more, or
• You had church employee income of $108.28 or more."

**Joint returns** (`p. 2`): "If both spouses have self-employment income, each must file a separate Schedule SE ... Enter the
combined SE tax on Schedule 2 (Form 1040), line 4." **More than one business**: "your net earnings from self-employment are the
combined net earnings from all of your businesses. If you had a loss in one business, it reduces the income from another."

**Community income** (`p. 3`): "If only one spouse participates in the business, all of the income from that business is the
self-employment earnings of the spouse who carried on the business. If both spouses participate, the income and deductions are
allocated to the spouses based on their distributive shares."

## 3. What goes on this form

- Schedule C line 31 and Schedule F line 34 of the person (not a statutory employee's Schedule C; not notary fees).
- Partnership K-1 (Form 1065) box 14 code A (general partners less certain expenses; limited partners only guaranteed payments for
  services); codes B / C are the gross amounts for the optional methods (`p. 4`, `p. 6`).
- Ministers' pay and housing (unless Form 4361 approved), less unreimbursed church-employee expenses (`p. 1-2`).
- Pay from a foreign government or international organization for services in the United States (`p. 2`).
- The other items in "Other Income and Losses Included" (`p. 4-5`): material-participation farm rent, USDA program payments, rooms
  with substantial services, newspaper sales at 18 or older, direct sellers, insurance agents' renewal / deferred commissions,
  small-fishing-boat crews, fee-basis officials, business interest, director's fees, section 179 / 280F recapture on a business-use
  drop, professional fiduciary fees, a dealer's section 1256 gains or losses.
- Church employee income of $108.28 or more on lines 5a / 5b.
- A chapter 11 debtor's own SE profit ("Chap. 11 bankruptcy income" next to line 3) (`p. 2`).

## 4. What does not go here

| Item | Where / why | Source |
|---|---|---|
| Statutory employee Schedule C profit | Not on line 2 (FICA withheld); its W-2 wages count on line 8a | `i1040sse.pdf p. 5` |
| Notary fees | Subtracted next to line 3 ("Exempt-Notary"), or "EN" on Schedule 2 line 4 | `p. 5` |
| Wages, rental real estate (not a dealer), non-participating farm rent, investment income, capital gains, Form 4797 gains, NOLs, retired partner payments, qualifying insurance termination payments | Not SE income | `p. 5` |
| CRP payments when receiving SS retirement / disability | Subtracted on line 1b | `p. 3`, `p. 5` |
| Foreign earned income exclusion | Cannot reduce SE earnings | `p. 2` |
| Form 4029 / approved Form 4361 / totalization agreement | No Schedule SE; box on Schedule 2 line 4 ("EAS" for a certificate of coverage) | `p. 1-2` |
| Additional Medicare Tax (0.9% over $250,000 / $125,000 / $200,000) | Form 8959, not Schedule SE | `p. 4` |

## 5. Where the numbers come from

| Source | Item | Line |
|---|---|---|
| Schedule F | Line 34; line 4b CRP; line 9 gross (optional) | 1a, 1b, Part II |
| Schedule C | Line 31; line 7 gross (optional) | 2, Part II |
| Schedule K-1 (1065) | Box 14 code A / B / C; box 20 code AQ (CRP) | 1a / 2, Part II, 1b |
| Form W-2 | Boxes 3 + 7; box 14 RRTA tier 1; church employee wages | 8a, 5a |
| Form 4137 / Form 8919 | Line 10 | 8b / 8c |
| SSA-1099 / RRB-1099 | Whether benefits were received when CRP was paid | 1b |

## 6. How to figure it, step by step

1. **Who files** - each person whose line 4c is $400 or more, or with $108.28 or more of church employee income.
2. **Line A** - Form 4361 approved but $400 or more of other SE earnings: check line A and leave the exempt ministerial income out.
3. **Lines 1a, 1b, 2, 3** - farm and nonfarm net (skip 1a / 1b with the farm optional method, line 2 with the nonfarm optional
   method); notary, community income ("Community income taxed to spouse", "Exempt community income") and chapter 11 adjustments are
   written next to line 3 (`p. 2-3`, `p. 5`).
4. **Line 4a** - line 3 x 92.35% when positive. **Line 4b** - optional methods (Part II). **Line 4c** - under $400: stop, unless
   church employee income (enter 0). CRP case: if both 4a and 4c are under $400 and line 1b has an amount, and lines 1a + 2 are $434
   or more, file Schedule SE through line 4c and enter 0 on Schedule 2 line 4 (`p. 4`).
5. **Lines 5a, 5b, 6** - church employee income x 92.35% (0 if under $100); line 6 = 4c + 5b.
6. **Lines 7-10** - $184,500 less line 8d (W-2 SS wages and tips, RRTA tier 1, Form 4137 and Form 8919 line 10); 12.4% of the smaller
   of line 6 or line 9.
7. **Lines 11-13** - 2.9% of line 6; line 12 to Schedule 2 line 4; line 13 = 50% to Schedule 1 line 15.
8. **Part II** - farm: two-thirds of gross farm income, up to $7,560 (eligibility: gross $11,340 or less, or net under $8,186; no
   limit on years). Nonfarm: two-thirds of gross nonfarm income, up to $7,560 less line 15; net under $8,186 and under 72.189% of gross;
   $400 of SE earnings in 2 of the 3 prior years; 5 years in a lifetime; never less than the actual nonfarm net earnings. Both: total at
   most $7,560 (`p. 5-6`).

## 7. Special cases and elections

| Case | Rule | Source |
|---|---|---|
| Ministers / Form 4361 | Ministerial pay and housing SE-taxable unless 4361 approved; line A when other SE earnings are $400+ | `i1040sse.pdf p. 1-2` |
| Religious sect (Form 4029) | Exempt; box 2 on Schedule 2 line 4 | `p. 2` |
| Totalization agreement (30 countries) | Exempt with a certificate of coverage; "EAS" | `p. 2` |
| Community income, one spouse runs the business | All SE earnings to that spouse; on separate returns each attaches its own Schedule C / F share | `p. 3` |
| Qualified joint venture | Each spouse a separate Schedule SE | `p. 3` |
| CRP with SS benefits | Line 1b; $434 filing test | `p. 3-4` |
| Chapter 11 debtor | SE tax on the estate's SE income by the debtor | `p. 2` |
| Optional methods | Can raise or lower net earnings; may help the EIC, ACTC, Form 2441, Form 7206; change with Form 1040-X | `p. 5-6` |
| Fiscal year | Rates and limit of the year the fiscal year begins | `p. 3` |

## 8. Married filing jointly / separately

Schedule SE is always per person: each spouse's own Schedules C / F and K-1s, their own W-2 wages on line 8a, their own $184,500
base. Joint returns add both line 12 amounts on Schedule 2 line 4 and both line 13 amounts on Schedule 1 line 15. On separate returns
in a community property state, SE income follows who carried on the business, unlike the income tax split (`p. 3-4`).

## 9. Forms to attach or keep

Schedule SE for each person who must file (also through line 4c only in the $434 CRP case); explanations for a reduced K-1 box 14
amount or minister's expenses; the foreign coverage statement instead of Schedule SE under a totalization agreement.

## 10. Where the amount goes next

- Line 12 -> **Schedule 2 line 4** (Form 1040 line 23 through Schedule 2).
- Line 13 -> **Schedule 1 line 15** (Form 1040 line 10).
- Line 6 -> **Form 8959** Part II (Additional Medicare Tax).
- Net earnings -> EIC (Worksheet B), Form 7206 (self-employed health insurance), the SEP / SIMPLE / qualified plan limit (Schedule 1
  line 16), QBI (the one-half SE deduction reduces QBI).

## 11. Worked example

Jordan Example (Schedule C line 31 $33,852, `forms/schedule-c.md`) also has a W-2 with box 3 = $170,000. Line 2 = line 3 = $33,852;
line 4a = 33,852 x 0.9235 = $31,262; 4c = $31,262; line 6 = $31,262. Line 8a = $170,000; line 9 = 184,500 - 170,000 = $14,500;
line 10 = 14,500 x 12.4% = **$1,798**; line 11 = 31,262 x 2.9% = **$907**; line 12 = **$2,705** (Schedule 2 line 4); line 13 =
**$1,353** (Schedule 1 line 15; 1,352.50 rounded).

## 12. 2026 amounts used

| Amount | Value | Source |
|---|---|---|
| Social security wage base | $184,500 | `f1040sse.pdf p. 1`; `i1040sse.pdf p. 1` |
| Net earnings factor | 92.35% | `f1040sse.pdf p. 1` |
| Rates | 12.4% / 2.9%; one-half deductible | `f1040sse.pdf p. 1` |
| Filing threshold | $400; church employee income $108.28 (5b under $100 -> 0) | `i1040sse.pdf p. 1`; form line 5b |
| CRP filing test | $434 | `i1040sse.pdf p. 4` |
| Optional methods | $7,560 max; farm gross $11,340; net $8,186; 72.189%; 5 times nonfarm | `f1040sse.pdf p. 2`; `i1040sse.pdf p. 6` |
| Additional Medicare Tax thresholds | $250,000 MFJ / $125,000 MFS / $200,000 others | `i1040sse.pdf p. 4` |

## 13. IRS sources

| Document | Pages | Used for |
|---|---|---|
| `IRS-Forms/2026/f1040sse.pdf` (final) | 1-2 | Lines, amounts, optional-method tests |
| `books/2026/i1040sse.pdf` (final) | 1 | What's new; who must file; ministers |
| | 2 | Sects, foreign governments, totalization, chapter 11, more than one business, joint returns |
| | 3 | Community income, QJV, fiscal year, line 1b |
| | 4 | Lines 4a-4c CRP, line 13, Additional Medicare, partnership income, included items |
| | 5 | Excluded items, notary, statutory employees, optional methods (why) |
| | 6 | Farm and nonfarm optional methods |
| `books/2026/i1040sc.pdf` (draft) | 14 | Line 31 to Schedule SE line 2; statutory / notary |
