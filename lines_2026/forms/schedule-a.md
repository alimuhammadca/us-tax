# Schedule A (Form 1040) - Itemized Deductions (2026)

Tax year 2026. What the IRS requires. How the app does it: `C:/us-tax/knowledge_2026/forms/schedule-a.md`. Picture:
`C:/us-tax/flowcharts_2026/forms/schedule-a.md`. Used by Form 1040 line 12e (`lines_2026/12abcde.md`). Related forms with their own
files: Form 4684 (`forms/4684.md`, step 26b), Form 4952 (`forms/` - investment interest, step 13 notes), Form 8283 (`forms/8283.md`),
Form 8396 (credit step), Form 1116 (credit step).

**Edition warning.** The 2026 Schedule A is an **IRS draft** (`docs/IRS-Forms/2026/f1040sa.pdf`, "Created 5/12/26"). The 2026
Instructions for Schedule A are **not out**: `docs/books/2026/i1040sca.pdf` is the 2025 edition, so the worksheets of the new 2026
lines (the Charitable Contribution Limitation Worksheet for line 13 and the Itemized Deductions Worksheet for line 18) are **not
available**. The 2026 Form 1040 instructions (`docs/books/2026/i1040gi.pdf`, draft) describe the changes in What's New (p. 6-7). Where
this file gives a 2026 rule that only the statute fixes, it says so. Pub. 502, 526, 547, 550, 936 are not in the 2026 sources.

---

## 1. At a glance

Schedule A totals the personal expenses the law allows instead of the standard deduction: medical (over 7.5% of AGI), state and local
taxes (limited), home mortgage interest, investment interest, charitable gifts (2026: over a 0.5%-of-AGI floor), personal casualty
losses from a declared disaster, and a short list of "other" deductions. For 2026 the total is reduced at high incomes (line 18).

```text
line 4  = max(0, line 1 - 7.5% x line 2)                         line 2 = Form 1040 line 11b
line 5e = min(line 5d, SALT limit)                                 limit $40,400 ($20,200 separate), phased down over $505,000
line 7  = line 5e + line 6
line 10 = line 8e + line 9                                         line 8e = 8a + 8b + 8c + 8d
line 15 = line 13 + line 14                                        line 13 = Charitable Contribution Limitation Worksheet line 6
line 16 = Form 4684 line 18
line 17z = 17a + ... + 17k
line 18 = lines 4 + 7 + 10 + 15 + 16 + 17z, reduced by the Itemized Deductions Worksheet when
          Form 1040 line 11b - line 13a - line 13b > $384,350
line 19 = box: elect to itemize although less than the standard deduction
```

## 2. The IRS wording - what changed for 2026 (`f1040sa.pdf` p. 1-2; `i1040gi.pdf` p. 6-7)

| Line | 2026 form | Change from 2025 |
|---|---|---|
| 2 | "Enter amount from Form 1040 or 1040-SR, line 11b" | same |
| 5e | "Enter the smaller of line 5d or $40,400 ($20,200 if married filing separately). If Form 1040 or 1040-SR, line 11b, is more than $505,000 ($252,500 if married filing separately), or if you completed Form 2555, Form 4563, or excluded income from Puerto Rico, see instructions" | $40,000 / $500,000 in 2025. i1040gi p. 7: "will not be reduced below $10,000 ($5,000 if married filing separately)" |
| 8d | "Mortgage insurance premiums (see instructions)" | "Reserved" in 2025; i1040gi p. 7: the election to deduct qualified mortgage insurance premiums (contracts issued after December 31, 2006, acquisition debt on a first or second home) "has been made permanent" |
| 11, 12 | Gifts by cash or check; other than by cash or check ("You must attach Form 8283 if over $500") | same |
| 13 | "Enter the amount from line 6 of the Charitable Contribution Limitation Worksheet" | new; i1040gi p. 6: "if you itemize, you can only deduct charitable contributions that are more than 0.5% of your adjusted gross income. Any amount that falls under the 0.5% floor can't be deducted in 2026" |
| 14, 15 | Carryover from prior year; add lines 13 and 14 | renumbered (2025 lines 13-14) |
| 16 | "Casualty and theft loss(es) from a federally or state-declared disaster (other than net qualified disaster losses). Attach Form 4684 and enter the amount from line 18 of that form" | 2025 line 15; i1040gi p. 7: losses from a state-declared disaster qualify from 2026 |
| 17a | "Deductible gambling losses" + box "If you have gambling winnings that you reported on Schedule C or Schedule E, check here" | i1040gi p. 7: "limited to the lesser of (1) 90% of your gambling losses or (2) your gambling winnings" |
| 17b, 17c | Net qualified disaster loss; standard deduction claimed with qualified disaster loss | were written next to 2025 line 16 |
| 17d-17k | Income-producing casualty / theft; estate tax on IRD; amortizable bond premium; contingent payment / inflation-indexed debt instrument loss; claim-of-right repayment over $3,000; unrecovered pension investment; impairment-related work expenses; **educator expenses not reported on Schedule 1** (new) | one write-in line 16 in 2025 |
| 17z | "Add lines 17a through 17k" | new |
| 18 | "Is the amount on Form 1040 or 1040-SR, line 11b, minus the amounts on lines 13a and 13b of that form, more than $384,350? No. Your deductions are not limited. Add the amounts in far-right column for lines 4 through 17z. Also enter this amount on Form 1040 or 1040-SR, line 12e. Yes. Your deductions may be limited. See the Itemized Deductions Worksheet in the instructions" | new (2025 line 17 was a plain total) |
| 19 | "If you elect to itemize deductions even though they are less than your standard deduction, check this box" | 2025 line 18 |

Top caution: "If you are claiming a net qualified disaster loss on Form 4684, see the instructions for line 17." (`f1040sa.pdf` p. 1)

## 3. What goes on each line (2026 form; detail from the 2025 instructions where the rule did not change)

| Line | Content | Source |
|---|---|---|
| 1 | Medical and dental expenses paid, not reimbursed (insurance premiums, Medicare, long-term care up to the age limits, medical mileage, ...) | 2025 i1040sca p. 2 |
| 5a | State and local income taxes **or** general sales taxes (box checked); actual or table amount + major purchases | 2025 i1040sca p. 3-6 |
| 5b, 5c | Real estate taxes (not for business property); personal property taxes based on value | 2025 i1040sca p. 6 |
| 6 | Other taxes: foreign income taxes not taken as a credit, generation-skipping tax on income distributions | 2025 i1040sca p. 7 |
| 8a-8c | Home mortgage interest and points on a main and second home, limited to acquisition debt of $750,000 ($375,000 separate; $1,000,000 / $500,000 for debt before December 16, 2017); box when loan proceeds were not all used to buy, build or improve the home; 8b paid to the seller with name, number and address | 2025 i1040sca p. 8-9 |
| 8d | Qualified mortgage insurance premiums (2026) | `i1040gi.pdf` p. 7 |
| 9 | Investment interest - Form 4952 line 8 (attach when required) | 2025 i1040sca p. 9 |
| 11-15 | Charitable gifts; percentage limits (60% cash, 50%, 30%, 20%); the 0.5% floor (2026); carryover from earlier years (5 years) | `f1040sa.pdf` p. 2; `i1040gi.pdf` p. 6; 2025 i1040sca p. 9-11 |
| 16 | Personal casualty / theft losses from a federally or state-declared disaster - Form 4684 line 18 | `f1040sa.pdf` p. 2; `i1040gi.pdf` p. 7 |
| 17a-17k | The listed "other" deductions only; nothing else (no 2%-of-AGI miscellaneous deductions - there is no line for them) | `f1040sa.pdf` p. 2 |

## 4. What does not go here

| Look-alike | Where it goes |
|---|---|
| Educator expenses up to the Schedule 1 line 11 limit | Schedule 1 line 11 (only the rest, of the Schedule A kind, on line 17k) (`i1040gi.pdf` p. 7) |
| Self-employed health insurance, half of SE tax | Schedule 1 lines 15-17 |
| Charitable cash gifts of a non-itemizer | Form 1040 line 12f |
| Business or rental taxes / interest | Schedules C, E, F |
| Foreign taxes taken as a credit | Form 1116 / Schedule 3 line 1, not line 6 |
| Net qualified disaster loss | Line 17b (never line 16) |
| Federal income tax, social security tax, fines | Not deductible |

## 5. Where the numbers come from

| Source | Box / line | Schedule A line |
|---|---|---|
| Form 1040 | line 11b | 2 (and the 5e, 18 tests) |
| Form W-2 box 17 / 19, Forms 1099 state withholding, estimated state payments, prior-year balance | | 5a |
| Form 1098 | box 1 interest, box 6 points, box 5 mortgage insurance premiums, box 2 principal | 8a, 8c / 8a, 8d, debt limit |
| Form 4952 | line 8 | 9 |
| Form 1098-C | box 4c gross proceeds | 12 (vehicle limited to proceeds) |
| Form 8283 | list of noncash gifts | 12 |
| Form 4684 | line 18 / line 15 / Section B | 16 / 17b / 17d |
| Schedule 1 line 8b; Schedules C / E | gambling winnings | 17a limit |
| Schedule K-1 (Form 1041) box 10, box 11 code B | estate tax on IRD; excess deductions | 17e; the lines the fiduciary names |

## 6. How to figure it, step by step

1. **Medical (lines 1-4).** Line 1 = expenses paid less reimbursements; line 3 = 7.5% x line 11b; line 4 = line 1 - line 3, not below 0.
2. **Taxes (lines 5-7).** Line 5d = 5a + 5b + 5c. Line 5e = smaller of 5d and the limit. The limit is $40,400 ($20,200 separate)
   unless MAGI (line 11b + excluded Puerto Rico income + Form 2555 lines 45 and 50 + Form 4563 line 15) is more than $505,000
   ($252,500 separate); then (2025 worksheet structure, 2026 amounts) $40,400 - 30% x (MAGI - $505,000 / $252,500), not below
   $10,000, halved when separate (2025 i1040sca p. 7 worksheet lines 1-10; 2026 amounts `f1040sa.pdf` line 5e, `i1040gi.pdf` p. 7).
   Line 7 = 5e + 6.
3. **Interest (lines 8-10).** Mortgage interest and points limited by the acquisition-debt limit (Pub. 936 Table 1); line 8d premiums
   reduced by 10% for each $1,000 ($500 separate) or part of it that AGI is over $100,000 ($50,000 separate) (section 163(h)(3)(E)(ii);
   the 2026 instructions for line 8d are not out); line 9 from Form 4952. Line 10 = 8e + 9.
4. **Gifts (lines 11-15).** Lines 11 and 12 the year's gifts (cash; property at fair market value or basis by the property rules).
   Line 13 = line 6 of the Charitable Contribution Limitation Worksheet - the gifts after the AGI percentage limits **and the 0.5%
   floor** (the worksheet itself is not published yet). Line 14 = the carryover from prior years allowed this year. Line 15 = 13 + 14.
   Over $500 of noncash gifts -> Form 8283.
5. **Casualty (line 16).** Form 4684 line 18 - personal casualty and theft losses from a federally declared or (from 2026) a
   state-declared disaster, after $100 per event and 10% of AGI (qualified disaster losses: $500, no 10%; they go on line 17b).
6. **Other (line 17).** 17a gambling losses = smaller of 90% of the losses or the winnings; 17b-17k each item; 17z the total.
7. **Line 18.** If line 11b - Form 1040 line 13a - line 13b is not more than $384,350: line 18 = lines 4 + 7 + 10 + 15 + 16 + 17z.
   Otherwise use the Itemized Deductions Worksheet (not yet published). The statute (section 68 as amended by P.L. 119-21, quoted in
   the code, not an IRS text in the sources) reduces the deductions by 2/37 of the smaller of the deductions or the amount by which
   taxable income increased by them is over the start of the 37% bracket ($640,600 single / head of household, $768,700 joint /
   surviving spouse, $384,350 separate - the 2026 Tax Computation Worksheet, line 16 step).
8. **Line 19.** Check when itemizing although line 18 is less than the standard deduction.
9. Line 18 -> Form 1040 line 12e.

**Standard deduction with a net qualified disaster loss** (not itemizing): only lines 17b (Form 4684 line 15), 17c (the standard
deduction) and 17z; line 12e = 17z (`i1040gi.pdf` p. 7, p. 37; 2025 i1040sca p. 11 for the procedure).

## 7. Special cases

| Case | Rule | Source |
|---|---|---|
| Separate returns | Each spouse itemizes own expenses; if one itemizes the other must (standard deduction $0); SALT limit, mortgage debt limit and SALT phase-down threshold halved | `f1040sa.pdf` 5e; `i1040gi.pdf` p. 37 |
| Excluded territory income | Each item allocated (Pub. 570); write-in on line 12e | `lines_2026/11a.md` |
| Gambling winnings on Schedule C / E (professional gambler) | Check the line 17a box | `f1040sa.pdf` p. 2 |
| Claim-of-right repayment of $3,000 or less | No line - not deductible | `f1040sa.pdf` p. 2 (17h "if over $3,000") |
| Foreign taxes | Credit (Form 1116) or line 6, not both | 2025 i1040sca p. 7 |

## 8. Married filing jointly / separately

See section 7 and `lines_2026/12abcde.md` section 8.

## 9. Forms to attach or keep

Schedule A is attached when itemizing or with Exception 5. Attach Form 4684 (lines 16, 17b, 17d), Form 4952 (line 9 when required),
Form 8283 (noncash gifts over $500), Form 1098-C (vehicle over $500). Keep receipts, written acknowledgments for gifts of $250 or more,
Form 1098, the SALT worksheet, the charitable and itemized-limit worksheets.

## 10. Where the amounts go next

| Line | Reader |
|---|---|
| 18 | Form 1040 line 12e |
| 5e, 6 (taxes), 8 (home mortgage interest not used to buy, build or improve), 9 | Form 6251 lines 2a, 2c (line 17 step) |
| 9 | Form 4952 / Form 6251 AMT copy |
| 15 carryover | Next year's line 14 |
| 4, 7, 10, 15, 16, 17z | Form 8995 / 8995-A taxable income (Schedule A filers, `i8995.pdf` p. 5) |
| 18 total and the limit | Form 1116 line 3a / Form 8960 lines 9-10 (their own steps) |

## 11. Worked example

See `lines_2026/12abcde.md` section 11, examples C (no limit), D (the line 18 limit) and E (disaster loss with the standard deduction).

## 12. 2026 amounts used

| Amount | Value | Source |
|---|---|---|
| Medical floor | 7.5% of line 11b | `f1040sa.pdf` line 3 |
| SALT limit | $40,400 ($20,200 separate); phase-down over $505,000 ($252,500); floor $10,000 ($5,000) | `f1040sa.pdf` 5e; `i1040gi.pdf` p. 7 |
| SALT phase-down rate | 30% of the excess | 2025 i1040sca p. 7 (worksheet line 7) |
| Charitable floor | 0.5% of AGI | `i1040gi.pdf` p. 6 |
| Gambling losses | 90% of losses, up to winnings | `i1040gi.pdf` p. 7 |
| Limit on itemized deductions | screening $384,350 | `f1040sa.pdf` line 18; `i1040gi.pdf` p. 7 |
| Mortgage insurance phase-out | $100,000 ($50,000 separate), 10% per $1,000 ($500) | section 163(h)(3)(E)(ii); no 2026 IRS text in the sources |
| Medical mileage | Not in the 2026 sources (the 2026 Form 3903 instructions give 20.5 cents for moving, 23.5 after June 30, 2026) | `i3903.pdf`; Pub. 502 (2026) not in the sources |

## 13. IRS sources

| Document | Pages | Used for |
|---|---|---|
| Schedule A (2026) (`f1040sa.pdf`), IRS draft | 1-2 | Every line |
| `i1040gi.pdf` (2026 draft) | 6-7, 37 | What's New: charitable floor, casualty, disaster loss, educator, mortgage insurance, limit, gambling, SALT; line 12e |
| Instructions for Schedule A (2025 edition, `docs/books/2026/i1040sca.pdf`) | 2-12 | Line rules unchanged in 2026; SALT worksheet; disaster-loss reporting |
