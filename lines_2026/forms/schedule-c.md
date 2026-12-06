# Schedule C (Form 1040) - Profit or Loss From Business (Sole Proprietorship)

Tax year 2026. What the IRS requires. How the app does it: `C:/us-tax/knowledge_2026/forms/schedule-c.md`. Picture:
`C:/us-tax/flowcharts_2026/forms/schedule-c.md`. First used by Form 1040 line 8 through Schedule 1 line 3
(`C:/us-tax/lines_2026/8.md`). Line 13 (depreciation, Form 4562) is covered in `lines_2026/forms/4562.md`, line 30 (business use
of the home, Form 8829 and the Simplified Method Worksheet) in `lines_2026/forms/8829.md`, and the self-employment tax that line 31
feeds in `lines_2026/forms/schedule-se.md`. Passive and at-risk limits (Forms 8582 and 6198) and the excess business loss (Form 461)
have their own files (`forms/8582.md`, `forms/6198.md`, `forms/461.md`).

Sources: `C:/us-tax/docs/IRS-Forms/2026/f1040sc.pdf` (Schedule C (Form 1040) 2026, IRS final, created 5/15/26) and
`C:/us-tax/docs/books/2026/i1040sc.pdf` (2026 Instructions for Schedule C, **IRS draft** dated Oct 8, 2026); also
`books/2026/i1040gi.pdf` (2026 Form 1040 instructions, draft), `IRS-Forms/2026/f1040s1.pdf` (Schedule 1 2026, final),
`IRS-Forms/2026/f1099nec.pdf` (Form 1099-NEC Rev. December 2026). Page = PDF page. Pub. 334 / 463 / 946 / 587 are not in the 2026
folders; where the instructions point to them, the pointer is given but no rule is taken from them.

**What changed for 2026** (`i1040sc.pdf p. 1`): the standard mileage rate is 72.5 cents (January 1 - June 30) and 76 cents (July 1 -
December 31); **new line 16b, Vehicle loan interest**, and **new line 16c, Other interest** (2025 had 16a mortgage and 16b other);
the energy efficient commercial buildings deduction (line 27a) only for property whose construction began before July 1, 2026; no
deduction for meals at an employer-operated eating facility or for the convenience of the employer paid after 2025; the Form 1099
reporting threshold for certain payments rises from $600 to $2,000; gambling losses limited to 90%; the film / television / live
theatrical expensing election ends for productions starting after 2025; the section 179 limit is $2,560,000, reduced above
$4,090,000; amortization that begins in 2026 is reported on the new **Form 4562-B** (`p. 2`, `p. 16`).

---

## 1. At a glance

Schedule C reports the income and expenses of one business run as a sole proprietor (including a single-member LLC that is not a
corporation, a statutory employee's job, and each spouse's share of a qualified joint venture). Each business has its own Schedule C.
Line 31 (net profit or loss) of every Schedule C is added on Schedule 1 line 3 and, for self-employment income, on Schedule SE
line 2.

```text
Part I    line 1  = gross receipts or sales (box: statutory employee W-2 income)
          line 2  = returns and allowances
          line 3  = line 1 - line 2
          line 4  = cost of goods sold (Part III line 42)
          line 5  = line 3 - line 4                                   gross profit
          line 6  = other business income (fuel tax credits / refunds, recaptures, 1099-PATR ...)
          line 7  = line 5 + line 6                                   gross income
Part II   lines 8-27b = expenses (line 24b meals at the deductible %, line 27b = Part V line 48)
          line 28 = add lines 8 through 27b
          line 29 = line 7 - line 28                                  tentative profit or (loss)
          line 30 = business use of the home (Form 8829 line 36, or the Simplified Method Worksheet)
          line 31 = line 29 - line 30                                 net profit or (loss)
                    -> Schedule 1 line 3 and Schedule SE line 2 (a loss only after line 32, Form 6198 / Form 8582)
          line 32 = 32a all investment at risk / 32b some not at risk (attach Form 6198)
Part III  lines 33-42 cost of goods sold (line 42 = line 40 - line 41)
Part IV   lines 43-47b vehicle information (only when Form 4562 is not required)
Part V    other expenses, total on line 48 -> line 27b
```

Terms used below:

- **Statutory employee** - a worker whose Form W-2 box 13 "Statutory employee" is checked (full-time life insurance agents, certain
  drivers, traveling salespersons, homeworkers); social security and Medicare tax were withheld, so no self-employment tax.
- **Qualified joint venture (QJV)** - a business owned and run only by spouses who file jointly and both materially participate;
  each spouse files a Schedule C with their share instead of a partnership return (`i1040sc.pdf p. 2-3`).
- **Material participation** - involvement that meets one of seven tests (`i1040sc.pdf p. 4-5`); without it the business is a
  passive activity (Form 8582).
- **Small business taxpayer** - average annual gross receipts of $32 million or less for the 3 prior years and not a tax shelter
  (`i1040sc.pdf p. 15`).

## 2. The IRS wording

**Schedule C (Form 1040) 2026** (`f1040sc.pdf p. 1-2`): line 1 "Gross receipts or sales. See instructions for line 1 and check the
box if this income was reported to you on Form W-2 and the "Statutory employee" box on that form was checked"; line 6 "Other income,
including federal and state gasoline or fuel tax credit or refund"; Part II heading "Enter expenses for business use of your home
only on line 30"; line 9 "Car and truck expenses"; line 13 "Depreciation and section 179 expense deduction (not included in Part
III)"; line 16 "Interest (see instructions): a Mortgage (paid to banks, etc.) b Vehicle loan c Other"; line 24b "Deductible meals";
line 27a "Energy efficient commercial buildings deduction (attach Form 7205)"; line 27b "Other expenses (from line 48)"; line 30
"Expenses for business use of your home. Do not report these expenses elsewhere. Attach Form 8829 unless using the simplified
method ... Simplified method filers only: Enter the total square footage of (a) your home ... and (b) the part of your home used for
business"; line 31 "Net profit or (loss). Subtract line 30 from line 29. • If a profit, enter on both Schedule 1 (Form 1040), line 3,
and on Schedule SE, line 2. (If you checked the box on line 1, see instructions.) ... • If a loss, you must go to line 32"; line 32
"If you checked box 32a, enter the loss on both Schedule 1 (Form 1040), line 3, and on Schedule SE, line 2 ... If you checked box
32b, you must attach Form 6198. Your loss may be limited." Part IV: "Complete this part only if you are claiming car or truck
expenses on line 9 and are not required to file Form 4562 for this business."

**Who files** (`i1040sc.pdf p. 1`): "An activity qualifies as a business if your primary purpose for engaging in the activity is for
income or profit and you are involved in the activity with continuity and regularity. For example, a sporadic activity, a
not-for-profit activity, or a hobby does not qualify as a business. To report income from a nonbusiness activity, see Schedule 1
(Form 1040) and its instructions, line 8j. Also, use Schedule C to report (a) wages and expenses you had as a statutory employee;
(b) income and deductions of certain qualified joint ventures; and (c) certain amounts shown on a Form 1099, such as Form 1099-MISC,
Form 1099-NEC, and Form 1099-K."

**Schedule 1 line 3** (`i1040gi.pdf p. 93`): "If you operated a business or practiced your profession as a sole proprietor, report
your income and expenses on Schedule C." Lines 8a-8z (`p. 93`): "Do not report on lines 8a through 8z any income from
self-employment or fees received as a notary public. Instead, you must use Schedule C, even if you don't have any business expenses."

**Line 1** (`i1040sc.pdf p. 5`): "If you received one or more Forms 1099-NEC, be sure line 1 includes amounts properly shown on your
Forms 1099-NEC. If the total amounts that were reported in box 1a of Forms 1099-NEC are more than the total you are reporting on line
1, attach a statement explaining the difference." Statutory employees: "Enter your statutory employee income from box 1 of Form W-2
on line 1 of Schedule C and check the box on that line ... If you had both self-employment income and statutory employee income, you
must file two Schedules C."

**Line 31** (`i1040sc.pdf p. 14`): "Individuals. Enter your net profit or loss on line 31 and include it on Schedule 1 (Form 1040),
line 3. Also, include your net profit or loss on Schedule SE (Form 1040), line 2. However, if you are a statutory employee or notary
public, see ... Statutory employees. Enter your net profit or loss on line 31 and include it on Schedule 1 (Form 1040), line 3.
However, do not report this amount on Schedule SE (Form 1040), line 2." Excess business loss: "The disallowed loss resulting from the
limitation will not be reflected on line 31 of your Schedule C. Instead, use Form 461 ... which will be included as income on
Schedule 1 (Form 1040), line 8p."

## 3. What goes on this form

- **Income:** every receipt of the business - cash, checks, Form 1099-NEC box 1a, Form 1099-MISC business amounts, Form 1099-K
  business payments, bartering, NIL income of a student-athlete that is self-employment income (`i1040sc.pdf p. 5`); line 6
  items: finance reserve income, scrap sales, recovered bad debts, interest on business receivables, state fuel tax refunds,
  biofuel credit (Form 6478 line 3), the credit for federal tax paid on fuels claimed on the 2025 Form 1040, business prizes, Form
  1099-PATR amounts, listed-property recapture when business use drops to 50% or less (Form 4797 Part IV), a net positive section
  481(a) adjustment (`i1040sc.pdf p. 4, p. 6`).
- **Cost of goods sold** (Part III) when merchandise is an income-producing factor (a small business taxpayer may choose not to
  keep an inventory, `i1040sc.pdf p. 15`).
- **Expenses** of lines 8-27b and Part V; business use of the home only on line 30.
- **A statutory employee's** W-2 box 1 wages and related expenses, on a Schedule C of its own.
- **Each spouse's share** of a qualified joint venture, on separate Schedules C (`i1040sc.pdf p. 2`).
- **Medicaid waiver payments** of a home-care business reported on Form 1099-MISC / 1099-NEC: the full amount on line 1, the
  excludable part as a Part V expense "Notice 2014-7" (`i1040sc.pdf p. 5-6`).

## 4. What does not go here

| Look-alike item | Where it goes instead | Source |
|---|---|---|
| Hobby or sporadic activity income | Schedule 1 line 8j (hobby) or 8z; expenses not deductible | `i1040sc.pdf p. 1`; 1099-NEC recipient instructions (`f1099nec.pdf p. 4`) |
| Rental real estate and royalties not from a business | Schedule E | `i1040sc.pdf p. 2, p. 5` |
| Farming | Schedule F | `i1040sc.pdf p. 2` |
| Business owned by spouses who don't elect QJV (and not community property treated as a sole proprietorship) | Form 1065 partnership return | `i1040sc.pdf p. 2-3` |
| Pay from a payer who treated you as a contractor when you were an employee | Form 1040 line 1g with Form 8919 | `f1099nec.pdf p. 4` |
| Personal items sold at a loss or 1099-K amounts in error | Schedule 1 top entry space | `i1040gi.pdf p. 92` |
| Sales of business property (not inventory) | Form 4797 (Schedule 1 line 4) | `i1040sc.pdf p. 2` |
| Your own health insurance as a self-employed person | Schedule 1 line 17, not line 14 | `i1040sc.pdf p. 7` |
| Your own SEP / SIMPLE / qualified plan contributions | Schedule 1 line 16, not line 19 | `i1040sc.pdf p. 8` |
| One-half of self-employment tax | Schedule 1 line 15; never line 23 | `i1040sc.pdf p. 9` |
| Personal-use share of vehicle loan interest | Schedule 1-A (car loan interest deduction), never both | `i1040sc.pdf p. 8` |
| Home mortgage interest and taxes on the personal part of the home | Schedule A | `i1040sc.pdf p. 2` |
| The disallowed excess business loss | Not on line 31; Form 461 -> Schedule 1 line 8p | `i1040sc.pdf p. 14` |
| Capital construction fund deduction | Reduce Form 1040 line 15 with "CCF" | `i1040sc.pdf p. 3` |

## 5. Where the numbers come from

| Source | Box / item | Schedule C line |
|---|---|---|
| Form 1099-NEC | Box 1a nonemployee compensation (box 1b tips and 1d overtime are included in 1a) | 1 |
| Form 1099-MISC | Business rents, royalties, other income, fishing boat proceeds (box 5), medical payments (box 6), direct sales (box 7) | 1 / 6 (see `mappings_2026/1099-misc.md`) |
| Form 1099-K | Box 1a gross payments for business sales | 1 |
| Form W-2 | Box 1 with box 13 "Statutory employee" checked | 1 (box checked) |
| Form 1099-PATR | Patronage dividends of the business | 6 |
| Form 4797 Part IV | Recapture when listed-property business use drops to 50% or less | 6 |
| Form 4562 | Line 22 total (depreciation, section 179) | 13 |
| Form 1098 | Business mortgage interest | 16a |
| Vehicle loan records | Business-use share of vehicle loan interest | 16b |
| Form 7205 | Section 179D deduction | 27a |
| Form 8829 line 36 / Simplified Method Worksheet line 6 | Home office | 30 |
| Form 6198 / Form 8582 | Allowed loss | 31 |
| Records | Everything else | 2, 6, 8-27b, Part III, Part V |

## 6. How to fill it in, line by line

**Header and lines A-J** (`i1040sc.pdf p. 3-5`): A principal business or profession; B the six-digit activity code; C business
name (blank if none); D the EIN only if you have one for a retirement plan, employment / excise returns or gambling withholding -
never your SSN or another taxpayer's EIN; E business address (not needed if the same as the return's home address); F accounting
method (cash, accrual, other; inventory businesses that are not small business taxpayers use accrual for inventory); G material
participation (seven tests; "No" = passive, Form 8582 may limit a loss); H started or acquired in 2026, or reopened without a 2025
Schedule C; I "Did you make any payments in 2026 that would require you to file Form(s) 1099?" - "For 2026, the information
reporting threshold for certain payments reported on Forms 1099 increased from $600 to $2,000" (`p. 5`); J whether you filed them.

**Part I**

1. **Line 1** - all gross receipts; include the Forms 1099-NEC; statement if the box 1a total is more than line 1. A statutory
   employee's W-2 box 1 goes on its own Schedule C with the box checked (`p. 5`).
2. **Line 2** - returns and allowances as a positive number. **Line 3** = 1 - 2.
3. **Line 4** - Part III line 42. **Line 5** = 3 - 4.
4. **Line 6** - the other business income listed in section 3 (`p. 6`). **Line 7** = 5 + 6.

**Part II** (reduce lines 8-27a and Part V by amounts capitalized under the uniform capitalization rules unless an exception
applies, `p. 6`)

5. **Line 9 - car and truck** (`p. 6-7`): standard mileage rate "Multiply your business miles driven from January 1, 2026, to June
   30, 2026, by 72.5 cents per mile; Multiply your business miles driven from July 1, 2026, to December 31, 2026, by 76 cents per
   mile; and Add to this amount your parking fees and tolls". The rate only for an owned vehicle that used it in its first year, or a
   leased vehicle that uses it for the whole lease; actual expenses are required with five or more vehicles used at once. With either
   method the business share of vehicle loan interest goes on **line 16b** and personal property tax on line 23. Actual expenses: the
   business share of gas, oil, repairs, insurance, plates on line 9; depreciation line 13; lease payments line 20a.
6. **Lines 10, 11** - commissions / fees and contract labor; Form 1099-NEC is due for "$2,000 or more" (`p. 7`).
7. **Line 12** depletion; **line 13** depreciation and section 179 (Form 4562 required for property placed in service in 2026,
   listed property, or a section 179 deduction; see `forms/4562.md`); **line 14** employee benefit programs (reduced by the Form
   8941 credit); **line 15** business insurance.
8. **Lines 16a-16c - interest** (`p. 7-8`): if Form 8990 applies (not a small business taxpayer), figure the limit first "but report
   the reduced interest on lines 16a, 16b, and 16c". 16a mortgage interest on business real property paid to a lender that sent Form
   1098 (no Form 1098 -> 16c; a co-borrower who did not get the Form 1098 -> 16c with a statement); **16b** "interest paid or accrued
   on debt incurred to purchase a vehicle that is used in your trade or business", business share only - "If you claim a deduction on
   Schedule 1-A (Form 1040) for vehicle loan interest, then you can't claim a deduction for that same interest on Schedule C"; **16c**
   any other business interest.
9. **Lines 17-23** - legal and professional; office expense; employee pension plans (your own plan on Schedule 1 line 16); rent or
   lease (20a vehicles / machinery / equipment, less any inclusion amount for a vehicle leased 30 days or more; 20b other property);
   repairs; supplies; taxes and licenses (employer payroll taxes reduced by Form 8846 line 4; never federal income tax or SE tax).
10. **Line 24a travel** - lodging and transport away from the tax home; optional $5 a day incidental expenses only on days with no
    meal expense (`p. 9`).
11. **Line 24b meals** (`p. 9-10`): "In most cases, you can deduct only 50% of your business meal expenses"; 80% for individuals
    under the Department of Transportation hours-of-service limits; 100% for meals included in an employee's wages, meals for a
    nonemployee reported on Form 1099-NEC, certain fishing-vessel meals, and meals sold to customers. **New for 2026:** "an employer,
    including a sole proprietor, may not deduct costs paid or incurred after 2025 for the operation of an employer-operated eating
    facility ... and meals provided to employees for the convenience of the employer" (unless sold at full price or on certain fishing
    vessels). Entertainment is not deductible.
12. **Line 25** utilities (not the base rate of the first home phone line); **line 26** wages less the work opportunity, differential
    wage and paid family leave credits (`p. 10`).
13. **Line 27a** - section 179D deduction, Form 7205, "for property for which construction began before July 1, 2026" (`p. 10`).
    **Line 27b** = Part V line 48.
14. **Line 28** = lines 8 through 27b. **Line 29** = line 7 - line 28.
15. **Line 30** - Form 8829 line 36, or the simplified method ($5 x up to 300 square feet, limited to the business income; the two
    square-footage entry spaces filled only for the simplified method) (`p. 10-14`; detail `forms/8829.md`).
16. **Line 31** = line 29 - line 30 (`p. 14`). A loss is entered only after the at-risk rules (line 32 / Form 6198) and the passive
    activity rules (line G "No" / Form 8582); a profit of a line G "No" business with prior-year unallowed passive losses also goes
    through Form 8582, with "PAL" written next to line 31.
17. **Line 32** (`p. 15`) - not needed when line 7 is more than lines 28 + 30. 32a all investment at risk; 32b some not at risk
    (nonrecourse loans, guaranteed amounts, loans from interested persons) - attach Form 6198. A loss not allowed for 2026 only
    because of the at-risk rules is a deduction of the business in 2027.

**Part III** (`p. 15-16`) - line 33 method (cost, lower of cost or market, other); line 34 change in method; line 35 beginning
inventory (refigured under a new method); 36 purchases less items withdrawn for personal use; 37 cost of labor (not paid to
yourself); 38 materials and supplies; 39 other costs; 40 = 35 through 39; 41 ending inventory; 42 = 40 - 41 -> line 4.

**Part IV** (`p. 6-7, p. 16`) - only when claiming car / truck expenses and Form 4562 is not otherwise required: date placed in
service; business / commuting / other miles (44a-c); availability for personal use; another vehicle; evidence and whether written.
More than one vehicle: a statement with the same information for each additional vehicle.

**Part V** (`p. 16-17`) - each other expense by type and amount, total on line 48 and line 27b: amortization (Form 4562-B when it
begins in 2026), the at-risk loss carried from 2025, bad debts, startup costs (up to $5,000, reduced by costs over $50,000; the rest
over 180 months), up to $15,000 of barrier removal costs, nontaxable Medicaid waiver payments ("Notice 2014-7"), the de minimis safe
harbor ($2,500 per item or invoice; $5,000 with an applicable financial statement), sound recording production costs (productions
begun before January 1, 2026, cap $150,000), reforestation up to $10,000 ($5,000 MFS), deductible software subscriptions, a negative
section 481(a) adjustment. Not: equipment, improvements, personal expenses, charitable gifts, fines and penalties.

## 7. Special cases and elections

| Case | Rule | Source |
|---|---|---|
| Statutory employee | W-2 box 1 on its own Schedule C, box on line 1 checked; line 31 to Schedule 1 line 3 but **not** Schedule SE | `i1040sc.pdf p. 5, p. 14` |
| Notary public | Line 31 not on Schedule SE line 2 unless other SE income requires Schedule SE | `i1040sc.pdf p. 14` |
| Qualified joint venture | Joint return, both materially participate, only owners, not through a state-law entity; split every item by interest; each spouse files Schedule C and Schedule SE | `i1040sc.pdf p. 2-3` |
| Community property business owned by spouses | Either a sole proprietorship (all on one spouse's Schedule C), a partnership, or a QJV | `i1040sc.pdf p. 3` |
| Community income, separate returns | See the Schedule SE instructions before figuring SE tax | `i1040sc.pdf p. 15` |
| Line G "No" (passive) | Loss limited by Form 8582; profit may absorb prior-year passive losses ("PAL") | `i1040sc.pdf p. 4-5, p. 14` |
| Some investment not at risk | Form 6198 limits the loss; excess carried to 2027 | `i1040sc.pdf p. 15` |
| Excess business loss | Line 31 in full; Form 461 adds back on Schedule 1 line 8p (NOL carryforward) | `i1040sc.pdf p. 14` |
| Wagering business | Losses (expenses included) limited to 90% and to the winnings from 2026 | `i1040sc.pdf p. 1` |
| Business interest limit | Form 8990 unless a small business taxpayer; reduced interest on lines 16a-16c | `i1040sc.pdf p. 7-8` |
| Installment method for residential lots / timeshares | Interest on the deferred tax on Schedule 2 line 7; statement | `i1040sc.pdf p. 6` |
| Chapter 11 debtor | See the Form 1040 and Schedule SE instructions | `i1040sc.pdf p. 5` |
| Medicaid waiver home-care business | Full amount on line 1, excludable part as "Notice 2014-7" in Part V | `i1040sc.pdf p. 5-6` |
| Simplified home office | $5 a square foot, 300 square feet for all businesses in one home, election each year | `i1040sc.pdf p. 10-11` |
| Section 481(a) adjustment | Positive: line 6 (generally over 4 years); negative: Part V | `i1040sc.pdf p. 4` |

## 8. Married filing jointly / separately

- Each spouse files a Schedule C for each of their own businesses; on a joint return Schedule 1 line 3 is the total of both.
- A business both spouses own is a partnership unless they elect QJV (joint return only) or hold it as community property and treat
  it as a sole proprietorship (`i1040sc.pdf p. 2-3`).
- On separate returns each spouse reports only their own businesses; in a community property state the community income is split
  for income tax under Pub. 555 rules, while self-employment tax follows the Schedule SE instructions (`i1040sc.pdf p. 3, p. 15`).
- Per-person limits that touch Schedule C: Schedule SE is per person; the section 179 limit is one limit for a married couple (split
  on separate returns, see `forms/4562.md`); reforestation $10,000 ($5,000 MFS).

## 9. Forms to attach or keep

| Form | Filed with the return? |
|---|---|
| Schedule C (one per business) | Filed |
| Form 4562 | When depreciation on property placed in service in 2026, listed property, or a section 179 deduction (`i1040sc.pdf p. 7`) |
| Form 4562-B | Amortization beginning in 2026 (`i1040sc.pdf p. 2, p. 16`) |
| Form 8829 | Actual-expense home office (simplified method: worksheet kept) |
| Form 6198 | Box 32b checked |
| Form 8582, Form 461, Form 8990, Form 7205 | When they apply |
| Statement: 1099-NEC box 1a total above line 1 | Attached (`p. 5`) |
| Statement: more than one vehicle in Part IV; installment sales; disputed Form 1098 interest; co-borrower interest | Attached (`p. 6-8`) |
| Forms 1099-NEC / 1099-MISC / 1099-K / W-2 | Kept (W-2 attached on paper when tax was withheld) |
| Simplified Method Worksheet; mileage logs; receipts | Kept |

## 10. Where the amount goes next

- **Schedule 1 line 3** (every Schedule C line 31) -> line 10 -> Form 1040 line 8.
- **Schedule SE line 2** (each person's line 31, not statutory employees or notary fees) -> Schedule 2 SE tax and Schedule 1 line 15.
- **Form 8995 / 8995-A** - Schedule C income may be qualified business income (`i1040sc.pdf p. 5`) -> Form 1040 line 13a.
- **Form 461** (excess business loss) -> Schedule 1 line 8p; **Form 8582** for a passive business.
- **Earned income** for the EIC (net profit; Worksheet B, `i1040sc.pdf p. 15`), the self-employed health insurance and retirement
  limits (Schedule 1 lines 16 and 17), and Form 2441.
- **Form 8960** for a passive business's income.

## 11. Worked example

Jordan Example (000-00-0021) runs a one-person design studio, cash method, materially participates, all investment at risk.
2026 records: Form 1099-NEC box 1a $38,000 and other client payments $4,000; supplies $1,200; software subscriptions $600 (Part V);
business meals $800; a car used 6,000 business miles (2,500 of them from July 1) out of 15,000 total, standard mileage rate used since
the car was bought in 2024, parking $150; car loan interest $900; simplified home office 200 of 1,500 square feet.

1. **Line 1** = $38,000 + $4,000 = $42,000 (the 1099-NEC total is not more than line 1, so no statement). Lines 3, 5, 7 = $42,000.
2. **Line 9** = 3,500 x $0.725 + 2,500 x $0.76 + $150 = $2,537.50 + $1,900 + $150 = **$4,588** (rounded).
3. **Line 16b** = $900 x 6,000 / 15,000 = **$360** (the other $540 may count on Schedule 1-A).
4. **Line 22** = $1,200; **line 24b** = $800 x 50% = **$400**; **line 27b** = Part V line 48 = $600.
5. **Line 28** = 4,588 + 360 + 1,200 + 400 + 600 = **$7,148**; **line 29** = 42,000 - 7,148 = **$34,852**.
6. **Line 30** (simplified) = 200 x $5 = **$1,000** (less than line 29). **Line 31** = **$33,852**.
7. Schedule 1 line 3 = $33,852; Schedule SE line 2 = $33,852.

## 12. 2026 amounts used

| Amount | Value | Source |
|---|---|---|
| Standard mileage rate | 72.5 cents (Jan 1 - Jun 30, 2026); 76 cents (Jul 1 - Dec 31, 2026) | `i1040sc.pdf p. 1, p. 6` |
| Form 1099-NEC / certain Form 1099 reporting threshold | $2,000 (was $600) | `i1040sc.pdf p. 1, p. 5, p. 7` |
| Business meals | 50%; 80% DOT hours-of-service; 100% listed exceptions; 0% employer eating facility / convenience meals after 2025 | `i1040sc.pdf p. 1, p. 10` |
| Incidental expenses optional method | $5 a day | `i1040sc.pdf p. 9` |
| Section 179 | $2,560,000, reduced above $4,090,000 | `i1040sc.pdf p. 1` |
| Section 179D construction start | Before July 1, 2026 | `i1040sc.pdf p. 1, p. 10` |
| Simplified home office | $5 a square foot, 300 square feet | `i1040sc.pdf p. 10` |
| Small business taxpayer | $32 million average gross receipts (3 prior years, indexed) | `i1040sc.pdf p. 15` |
| Startup costs | $5,000, reduced by costs over $50,000; 180 months | `i1040sc.pdf p. 16` |
| Barrier removal | $15,000 | `i1040sc.pdf p. 16` |
| De minimis safe harbor | $2,500 per item / invoice; $5,000 with an applicable financial statement | `i1040sc.pdf p. 16` |
| Reforestation expensing | $10,000 ($5,000 MFS) | `i1040sc.pdf p. 17` |
| Sound recording production costs | $150,000 cap (productions begun before Jan 1, 2026) | `i1040sc.pdf p. 16-17` |
| Gambling losses | 90% of losses, limited to winnings | `i1040sc.pdf p. 1` |
| Form 8300 cash reporting | More than $10,000 | `i1040sc.pdf p. 2` |

## 13. IRS sources

| Document | Pages | Used for |
|---|---|---|
| `IRS-Forms/2026/f1040sc.pdf` (Schedule C 2026, final) | 1-2 | Line captions; new lines 16b / 16c; Parts III-V |
| `books/2026/i1040sc.pdf` (2026 instructions, draft) | 1 | What's New: mileage, 16b / 16c, 179D, meals, $2,000, gambling, section 179 |
| | 2-3 | Other forms; QJV; community income; Form 4562-B; CCF |
| | 3-5 | Lines A-J; material participation; line 1; statutory employees; NIL; Medicaid waiver |
| | 6 | Installment sales; lines 2, 6; capitalization; line 9 |
| | 7-8 | Lines 10-16c; Form 8990; line 16b and Schedule 1-A |
| | 8-10 | Lines 17-27a; meals; line 30 |
| | 10-14 | Simplified method (detail in `forms/8829.md`); line 31 |
| | 15 | EIC; line 32; Part III; small business taxpayer |
| | 16-17 | Part IV; Part V items and amounts |
| `books/2026/i1040gi.pdf` (2026 draft) | 92-93 | Schedule 1 general instructions, 1099-K, line 3, lines 8a-8z caution |
| `IRS-Forms/2026/f1040s1.pdf` (Schedule 1 2026, final) | 1 | Line 3 caption |
| `IRS-Forms/2026/f1099nec.pdf` (Rev. December 2026) | 4 | Box 1a includes boxes 1b / 1d; hobby and Form 8919 routing |
