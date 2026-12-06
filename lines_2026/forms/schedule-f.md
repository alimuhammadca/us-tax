# Schedule F (Form 1040) - Profit or Loss From Farming

Tax year 2026. What the IRS requires. How the app does it: `C:/us-tax/knowledge_2026/forms/schedule-f.md`. Picture:
`C:/us-tax/flowcharts_2026/forms/schedule-f.md`. A landlord who did not materially participate uses Form 4835 instead:
`C:/us-tax/lines_2026/forms/4835.md`. Loss limits: `forms/6198.md` (at risk), `forms/8582.md` (passive). The line it feeds is
Schedule 1 line 6, part of Form 1040 line 8 (see `C:/us-tax/lines_2026/8.md`).

Sources: `C:/us-tax/docs/IRS-Forms/2026/f1040sf.pdf` (Schedule F (2026), **IRS 2026 draft**, created 4/24/26) and
`C:/us-tax/docs/books/2026/i1040sf.pdf` (2026 Instructions for Schedule F, **IRS 2026 draft**, Sep 17, 2026). Also
`IRS-Forms/2026/f1040s1.pdf` (Schedule 1 (2026)), `books/2026/i1040sse.pdf` (2026 Instructions for Schedule SE, draft) and
Pub. 225, Farmer's Tax Guide - **2025 edition** (`docs/books/p225.pdf`, "For use in preparing 2025 Returns"; no 2026 edition yet).
Page = PDF page.

---

## 1. At a glance

Schedule F reports the profit or loss of a farming business run by a sole proprietor (or by each spouse of a qualified joint
venture). Gross income is figured in Part I (cash method) or Part III (accrual method) and carried to line 9; the farm expenses of
Part II (lines 10-32f) are totalled on line 33; line 34 is the net farm profit or (loss). A loss is first limited by the at-risk
rules (line 36, Form 6198), then by the passive activity rules when line E is "No" (Form 8582), then by the excess business loss
rule (Form 461). Line 34 goes to Schedule 1 line 6 and to Schedule SE line 1a.

```text
cash:     line 9  = 1c + 2 + 3b + 4b + 5a + 5c + 6b + 6d + 7 + 8          (1c = 1a - 1b)
accrual:  line 9  = line 50 = line 44 - line 49
          line 44 = 37 + 38b + 39b + 40a + 40c + 41 + 42 + 43
          line 49 = (45 + 46) - 48     (unit-livestock-price / farm-price method: if 48 > 47, line 50 = 44 + (48 - 47))
line 33 = lines 10 through 32e, less line 32f when 32f is negative (section 263A)
line 34 = line 9 - line 33        (a loss only after Form 6198 and Form 8582; "PAL" with prior-year passive losses)
Schedule 1 line 6  = sum of every Schedule F line 34 (after Form 461 is considered)
Schedule SE line 1a = line 34 (less CRP payments on line 1b for a social security recipient)
```

## 2. The IRS wording

**Purpose** (`i1040sf.pdf p. 2`): "Use Schedule F (Form 1040) to report farm income and expenses."

**Line E** (`f1040sf.pdf p. 1`): "Did you 'materially participate' in the operation of this business during 2026? If 'No,' see
instructions for limit on passive losses." Instructions (`i1040sf.pdf p. 4`): "If you checked 'No' and you have a loss from this
business, see Limit on passive losses next. If you have a profit from this business activity but have current-year losses from other
passive activities or prior-year unallowed passive activity losses, see the Instructions for Form 8582." A retired or disabled farmer
who materially participated 5 or more of the 8 years before is treated as materially participating.

**Line F** (`i1040sf.pdf p. 4`): "Generally, you must file Form 1099-MISC or Form 1099-NEC if you paid at least $2,000 in rents,
services, prizes, medical and health care payments, and other income payments." (2025: $600 - `i1040sf.pdf p. 1`, What's New,
"Reporting threshold increased ... from $600 to $2,000 for certain payments made on or after January 1, 2026.")

**Information returns table** (`i1040sf.pdf p. 5`): "1099-PATR ... Line 3a; 1099-A ... Line 5b; 1099-MISC for crop insurance ...
Line 6a; 1099-G or CCC-1099-G: For disaster payments ... Line 6a; For other agricultural program payments ... Line 4a."

**Line 3b** (`i1040sf.pdf p. 5`): "Don't include as income on line 3b patronage dividends from buying personal or family items, capital
assets, or depreciable assets. Enter these amounts on line 3a only."

**Lines 6a-6d** (`i1040sf.pdf p. 5`): "Enter on line 6a the total crop insurance proceeds you received in 2026, even if you elect to
include them in income for 2027. Enter on line 6b the taxable amount of the proceeds you received in 2026. Don't include proceeds you
elect to include in income for 2027. Enter on line 6d the amount, if any, of crop insurance proceeds you received in 2025 and elected
to include in income for 2026."

**Line 8** (`i1040sf.pdf p. 5-6`): other income, including state fuel tax refunds, the 2025 fuel tax credit, Form 4797 Part IV
recapture of listed property, cancellation of debt, and hedging gains or losses - "If you had a loss in a closed futures contract,
enclose the amount of the loss in parentheses."

**Line 12** (`i1040sf.pdf p. 7`): "Your deduction can't exceed 25% of your gross income from farming (excluding certain gains from
selling assets such as farm machinery and land). If your conservation expenses are more than the limit, the excess can be carried
forward and deducted in later tax years. However, the amount deductible for any 1 year can't exceed the 25% gross income limit for
that year."

**Lines 21a-21c, new line 21b** (`i1040sf.pdf p. 1, 9`): "New line 21b - Vehicle loan. Use line 21b to report the business-use portion
of your vehicle loan interest." "If you claim a deduction on Schedule 1-A (Form 1040) for the vehicle loan interest, then you can't
claim a deduction for that same interest on Schedule F (Form 1040)."

**Prepaid farm supplies** (`i1040sf.pdf p. 7`): "If the limit applies, you can deduct prepaid farm supplies that don't exceed 50% of
your other deductible farm expenses in the year of payment. You can deduct the excess only in the year you use or consume the
supplies."

**Line 32f / section 263A** (`i1040sf.pdf p. 6, 10`): "enter the total amount capitalized in parentheses on line 32f (to indicate a
negative amount) and enter '263A' in the space to the left of the total." Line 33 (`p. 10`): "If line 32f is a negative amount,
subtract it from the total of lines 10 through 32e."

**Line 34** (`i1040sf.pdf p. 11`): "If line 33 is more than line 9, don't enter your loss on line 34 until you have applied the
at-risk rules and the passive activity loss rules." "Use Form 8582 to figure the amount of prior-year unallowed passive activity
losses you may include on line 34. Make sure to indicate that you are including prior-year passive activity losses by entering 'PAL'
to the left of the entry space." "Individuals. Enter your net profit or loss on line 34 and on Schedule 1 (Form 1040), line 6; and
Schedule SE (Form 1040), line 1a."

**Line 36** (`i1040sf.pdf p. 11-12`): box 36b when some investment is not at risk - "Be sure to attach Form 6198." "Any loss from this
activity not allowed for 2026 only because of the at-risk rules is treated as a deduction allocable to the activity in 2027."

## 3. What goes on this form

- Sales of livestock and products you raised (line 2); resale items less their cost (lines 1a-1c).
- Cooperative distributions, agricultural program payments, CCC loans, crop insurance and federal crop disaster payments (lines 3-6),
  each with its total and taxable column.
- Custom hire income (line 7) and other farm income (line 8): fuel tax refunds, listed-property recapture, hedging gains / losses,
  pasture income for caring for someone else's livestock (`i1040sf.pdf p. 2`), crop-share rents of a landlord who materially
  participated (`p. 4`: "report these rents as income on line 2").
- Farm expenses (lines 10-32f), depreciation and section 179 (line 14, Form 4562), conservation expenses within the 25% limit
  (line 12), business-use vehicle loan interest (line 21b, new).
- The prior-year at-risk loss of this activity (`i1040sf.pdf p. 10`: "treated as a deduction allocable to this activity in 2026").

## 4. What does not go here

| Item | Where it goes instead | Source |
|---|---|---|
| Crop or livestock shares received by a landlord who did not materially participate | Form 4835 -> Schedule E line 40 | `i1040sf.pdf p. 2`; `i4835.pdf p. 1` |
| Cash rent for pasture or farmland on a flat charge | Schedule E Part I | `i1040sf.pdf p. 2` |
| Agricultural services, pet breeding, managing a farm for a fee | Schedule C | `f1040sf.pdf p. 2` |
| Sales of livestock held for draft, breeding, sport or dairy | Form 4797 | `f1040sf.pdf p. 2`; `i1040sf.pdf p. 2` |
| Speculative commodity futures (not hedges) | Form 6781 | `i1040sf.pdf p. 6` |
| Personal-use part of vehicle loan interest | Schedule 1-A (not both) | `i1040sf.pdf p. 9` |
| Self-employed health insurance / own retirement contributions | Schedule 1 lines 17 / 16 | `i1040sf.pdf p. 8, 9` |
| One-half of self-employment tax | Schedule 1 line 15 | `i1040sf.pdf p. 9` |
| Business use of the home | Line 32 by the Pub. 587 worksheets (not Form 8829) | `i1040sf.pdf p. 10` |
| Amortization of assets placed in service in 2026 | Form 4562-B (new), then line 32 | `i1040sf.pdf p. 1, 10` |

## 5. Where the numbers come from

| Source | Item | Line |
|---|---|---|
| Your records | Sales, cost of resale items | 1a, 1b, 2 |
| Form 1099-PATR | Cooperative distributions | 3a (taxable part 3b) |
| Form 1099-G box 7 / CCC-1099-G | Agricultural program payments (disaster payments: 6a) | 4a (4b) |
| Form 1099-A (CCC) | Forfeited CCC loans | 5b (5c) |
| Form 1099-MISC (crop insurance) | Crop insurance proceeds | 6a (6b) |
| Last year's Schedule F line 6c election | Proceeds deferred from 2025 | 6d |
| Form 1099-MISC / 1099-NEC / 1099-K, records | Custom hire, other income | 7, 8 |
| Form 4797 Part IV | Listed-property recapture | 8 |
| Form 4562 | Depreciation and section 179 | 14 |
| Form 1098 / lender statements | Mortgage interest | 21a |
| Your records, inventory counts | Accrual income, inventories, purchases | 37-49 |
| Form 6198 | Allowed loss (box 36b) | 34 |
| Form 8582 | Allowed passive loss, PAL (line E "No") | 34 |

## 6. How to fill it in, step by step

1. **Header and lines A-G.** Line A the principal crop or activity; line B one of the 17 six-digit codes in Part IV; line C cash or
   accrual; line D only an EIN issued to you as sole proprietor ("Don't enter your SSN"); line E material participation; lines F / G
   Forms 1099 (`i1040sf.pdf p. 3-4`).
2. **Cash method (Part I).** Report what was actually or constructively received, including the fair market value of goods received.
   Line 1c = 1a - 1b. Lines 3b, 4b, 5c and 6b hold only the taxable part of the "a" column. Line 6b leaves out proceeds deferred to
   2027 (box 6c checked, statement attached); line 6d adds proceeds deferred from 2025. Line 9 = 1c + 2 + 3b + 4b + 5a + 5c + 6b + 6d +
   7 + 8 (`f1040sf.pdf p. 1`).
3. **Accrual method (Part III).** Lines 37-43 (38b, 39b, 40c taxable columns) -> line 44; cost of goods sold line 49 = 45 + 46 - 48;
   line 50 = 44 - 49 -> line 9 (`f1040sf.pdf p. 2`). With the unit-livestock-price or farm-price method and line 48 above line 47,
   line 49 = 48 - 47 and line 50 = 44 + 49.
4. **Expenses (Part II).** Enter each expense line. Limits inside Part II:
   - line 12 conservation: at most 25% of gross income from farming; the excess carries forward and is again limited next year
     (`i1040sf.pdf p. 7`). Pub. 225 (2025) p. 32 defines the base: "the income you derive in the business of farming from the
     production of crops, fish, fruits, other agricultural products, or livestock. Gains from sales of draft, breeding, or dairy
     livestock are included. Gains from sales of assets such as farm machinery, or from the disposition of land, are not included";
     its example adds a $15,000 Form 4797 line 2 gain on culled raised breeding animals to $85,000 of Schedule F income.
   - prepaid farm supplies over 50% of the other deductible farm expenses: the excess is deducted when used (`p. 7`).
   - line 22 labor hired less the employment credits (Forms 5884, 8844, 8932, 8994) (`p. 9`).
   - line 15 less the Form 8941 credit (`p. 8`).
   - line 32f: section 263A capitalized costs in parentheses (`p. 6, 10`).
5. **Line 33** = lines 10 through 32e, less a negative line 32f.
6. **Line 34.** A profit with no prior-year unallowed passive loss: line 9 - line 33. Otherwise apply, in order:
   - **At risk (line 36):** box 36a (all at risk) or 36b (some not at risk). With 36b, Form 6198 limits the loss; the disallowed part is a
     2027 deduction of this activity (`i1040sf.pdf p. 11-12`).
   - **Passive (line E "No"):** Form 8582 limits the loss; a profit may absorb prior-year unallowed losses ("PAL") (`p. 11`).
   - **Excess business loss:** Form 461 - business losses over the business income plus $256,000 ($512,000 joint) become an NOL
     carryover (`p. 10`). At-risk and passive limits come first.
7. **Where line 34 goes.** Schedule 1 line 6 and Schedule SE line 1a. CRP payments of a person receiving social security retirement or
   disability benefits are subtracted on Schedule SE line 1b - no Schedule F adjustment (`p. 11`).

## 7. Special cases and elections

| Case | Rule | Source |
|---|---|---|
| Qualified joint venture | Spouses who each materially participate as the only members and file jointly may elect QJV: each files a Schedule F with their share of every item, and their own Schedule SE | `i1040sf.pdf p. 3` |
| Community income | A wholly owned community-property farm may be a sole proprietorship; one participating spouse: all SE earnings are theirs; both: by distributive shares | `i1040sf.pdf p. 3` |
| Crop insurance deferral | Box 6c and statement; all proceeds of a single business must be deferred | `i1040sf.pdf p. 5` |
| CCC loan election | Proceeds on line 5a with a statement; forfeits on 5b, and 5c only without the election | `i1040sf.pdf p. 5` |
| Weather-related livestock sales | Elect to report in the year after the sale (main business farming, federal-aid area) | `i1040sf.pdf p. 4` |
| Preproductive expenses | Election to deduct for plants with a preproductive period over 2 years (not citrus / almond in the first 4 years) | `i1040sf.pdf p. 6-7` |
| Small business taxpayer | Gross receipts $32 million or less: no section 263A capitalization (Rev. Proc. 2025-32) | `i1040sf.pdf p. 6` |
| Farming NOL | Carried back 2 years unless the election to forgo is made; Form 172 replaces Form 1045 Schedules A / B | `i1040sf.pdf p. 2` |
| Farm income averaging | Schedule J may lower the tax | `i1040sf.pdf p. 2` |
| Farmland sale to a qualified farmer | New section 1062: tax in four installments (Form 1062) | `i1040sf.pdf p. 1` |
| Retired / disabled farmer, surviving spouse | Treated as materially participating (5 of 8 years) | `i1040sf.pdf p. 4` |

## 8. Married filing jointly / separately

- Each spouse files their own Schedule F for their own farm; a farm both spouses run is a partnership (Form 1065) unless they elect
  QJV on a joint return (`i1040sf.pdf p. 3`).
- On separate returns each spouse reports their own farm; with community income, see the Instructions for Schedule SE before figuring
  self-employment tax (`i1040sf.pdf p. 11`).
- The section 179, excess business loss and passive limits are per return (Form 461 $512,000 joint).

## 9. Forms to attach or keep

- Filed: Schedule F (with Forms 1040, 1040-SR, 1040-NR, 1040-SS); Form 4562 when claiming car expenses, depreciation or section 179;
  Form 4562-B for 2026 amortization; Form 6198 with box 36b; Form 8582 when the passive rules apply; Form 461; statements for the CCC
  election, crop insurance deferral, weather-related livestock and "See attached" interest (`i1040sf.pdf p. 2, 5, 8-9, 12`).
- Kept: records of material participation, mileage, inventories, conservation plan approval.

## 10. Where the amount goes next

| Next | How |
|---|---|
| Schedule 1 line 6 -> Form 1040 line 8 | Line 34 of every Schedule F (`f1040s1.pdf p. 1`; `i1040sf.pdf p. 11`) |
| Schedule SE line 1a | Line 34 (`i1040sf.pdf p. 11`; `i1040sse.pdf`) |
| EIC earned income | A profit on line 34 (`i1040sf.pdf p. 11`) |
| Form 8995 / 8995-A | Qualified business income (patron reduction for cooperative payments) (`i1040sf.pdf p. 2`) |
| Form 461, Form 172 | Business loss limit and NOL |
| Form 2210-F | Gross farming income for the two-thirds test (`i1040sf.pdf p. 3`) |
| Schedule J | Elected farm income |

## 11. Worked example

Fictional: Dana Reyes (000-00-0001), single, cash method, materially participates, all investment at risk.

| Line | Item | Amount |
|---|---|---|
| 2 | Grain sales | $60,000 |
| 4a / 4b | Agricultural program payments (Form 1099-G box 7), all taxable | $20,000 / $20,000 |
| 6a / 6b | Crop insurance $8,000 received; $3,000 deferred to 2027 (box 6c) | $8,000 / $5,000 |
| 6d | Proceeds deferred from 2025 | $2,000 |
| 9 | 60,000 + 20,000 + 5,000 + 2,000 | $87,000 |
| 12 | Conservation expenses $25,000; limit 25% x $87,000 = $21,750 | $21,750 (carry $3,250 to 2027) |
| 14 | Depreciation (Form 4562) | $10,000 |
| 21b | Business part of the pickup loan interest | $1,200 |
| other Part II | Feed, fertilizer, fuel, repairs | $30,050 |
| 33 | 21,750 + 10,000 + 1,200 + 30,050 | $63,000 |
| 34 | 87,000 - 63,000 | $24,000 |

$24,000 goes to Schedule 1 line 6 and Schedule SE line 1a. Next year, the $3,250 joins the 2027 conservation expenses under the 2027
25% limit.

## 12. 2026 amounts used

| Amount | Value | Source |
|---|---|---|
| Form 1099-MISC / NEC filing threshold (line F) | $2,000 (was $600) | `i1040sf.pdf p. 1, 4` |
| Standard mileage rate | 72.5 cents (Jan 1 - Jun 30), 76 cents (Jul 1 - Dec 31) | `i1040sf.pdf p. 1, 7` |
| Section 179 limit / phase-out start | $2,560,000 / $4,090,000 | `i1040sf.pdf p. 1` |
| Special depreciation allowance | 100% for property acquired and placed in service after January 19, 2025 | `i1040sf.pdf p. 1, 8` |
| Conservation limit | 25% of gross income from farming | `i1040sf.pdf p. 7` |
| Prepaid farm supplies | 50% of other deductible farm expenses | `i1040sf.pdf p. 7` |
| Small business taxpayer (section 263A) | $32 million gross receipts | `i1040sf.pdf p. 6` |
| Excess business loss threshold | $256,000 / $512,000 joint | `i1040sf.pdf p. 10` |
| Startup costs | $5,000, reduced above $50,000 | `i1040sf.pdf p. 10` |
| Reforestation expense election | $10,000 ($5,000 MFS) per qualified timber property | `i1040sf.pdf p. 10` |
| Section 179D | only for property placed in service before June 30, 2026 | `i1040sf.pdf p. 1, 10` |

## 13. IRS sources

- `docs/IRS-Forms/2026/f1040sf.pdf` p. 1-2 (Schedule F (2026), draft).
- `docs/books/2026/i1040sf.pdf` p. 1-12 (2026 Instructions for Schedule F, draft).
- `docs/IRS-Forms/2026/f1040s1.pdf` p. 1 (Schedule 1 line 6).
- `docs/books/2026/i1040sse.pdf` (landlord / agent rules, CRP).
- `docs/books/p225.pdf` p. 32 (Pub. 225, 2025 edition: 25% limit, gross income from farming).
