# Schedule E (Form 1040) - Supplemental Income and Loss

Tax year 2026. What the IRS requires. How the app does it: `C:/us-tax/knowledge_2026/forms/schedule-e.md`. Picture:
`C:/us-tax/flowcharts_2026/forms/schedule-e.md`. Loss limits: `forms/6198.md` (at risk), `forms/8582.md` (passive); farm rental
(line 40): `forms/4835.md`; the line it feeds: Schedule 1 line 5 -> Form 1040 line 8 (`C:/us-tax/lines_2026/8.md`). Statements:
`C:/us-tax/mappings_2026/schedule-k1-1065.md`, `schedule-k1-1120s.md`, `schedule-k1-1041.md`.

Sources: `C:/us-tax/docs/IRS-Forms/2026/f1040se.pdf` (Schedule E (2026), **IRS draft**, created 5/6/26, now **three pages** - Part V
is on page 3) and `C:/us-tax/docs/books/2026/i1040se.pdf` (2026 Instructions for Schedule E, **IRS draft**, Sep 21, 2026). Also
`books/2026/i1040gi.pdf` (2026 draft), `IRS-Forms/2026/f1040s1.pdf` (Schedule 1 (2026)), `books/2026/i8582.pdf` (2026 draft),
`books/2026/i6198.pdf` (Rev. November 2025 - no 2026 edition). Pub. 527 and Pub. 925 are not in the sources; where the instructions
send the reader to them, this file says so. Page = PDF page.

---

## 1. At a glance

Schedule E reports income or loss from rental real estate and royalties (Part I), partnerships and S corporations (Part II), estates
and trusts (Part III), REMIC residual interests (Part IV) and, for an individual, the Form 4835 farm rental (Part V line 40). Each
loss is limited, in this order, by basis (Part II), the at-risk rules (Form 6198) and the passive activity loss rules (Form 8582);
the excess business loss limit (Form 461) is applied afterwards and is **not** shown on Schedule E (`i1040se.pdf p. 1, 3`).

```text
Part I, per property:  line 21 = (line 3 rents or line 4 royalties) - line 20 (lines 5-19)   [at-risk-limited loss: Form 6198]
                       line 22 = rental real estate loss allowed after Form 8582              [blank for royalties]
line 24 = positive line 21 amounts;  line 25 = royalty losses (line 21) + rental losses (line 22);  line 26 = 24 + 25
line 32 = line 30 (cols h + k) + line 31 (cols g + i + j)          Part II
line 37 = line 35 (cols d + f) + line 36 (cols c + e)              Part III
line 39 = REMIC cols (d) + (e)                                     Part IV
line 41 = lines 26 + 32 + 37 + 39 + 40   ->  Schedule 1 line 5  ->  Form 1040 line 8
```

## 2. The IRS wording

- **What's New 2026** (`i1040se.pdf p. 1`): mileage 72.5 cents (Jan 1 - Jun 30, 2026) and 76 cents (Jul 1 - Dec 31, 2026); 100% bonus
  depreciation permanent for property acquired and placed in service after January 19, 2025; new Form 4562-B for amortization; Form
  1099 threshold raised "from $600 to $2,000 for certain payments made on or after January 1, 2026"; section 179 limit $2,560,000,
  reduced above $4,090,000; "New line 13a - Vehicle loan"; gambling losses limited to 90%; section 179D (Form 7205) only for property
  placed in service on or before June 30, 2026; QBI deduction permanent.
- **Order of limits** (`i1040se.pdf p. 3`): "Basis rules apply to losses from a partnership or S corporation ... At-risk rules apply
  to losses from rental real estate or royalties ... Passive activity loss rules apply to losses from rental real estate ... Excess
  business loss rules ... Any limitation to your loss resulting from these rules will not be reflected on your Schedule E. Instead, it
  will be included as income on Schedule 1 (Form 1040), line 8p."
- **Line 2** (`i1040se.pdf p. 6`): "You used the unit as a home if your personal use of the unit was more than the greater of: 14
  days, or 10% of the total days it was rented to others at a fair rental price." "If you did use the unit as a home and rented the
  unit out for fewer than 15 days in 2026, do not report the rental income and do not deduct any rental expenses." "Regardless of
  whether you used the unit as a home, expenses related to days of personal use do not qualify as rental expenses."
- **Line 13a** (`i1040se.pdf p. 8`): "Enter interest paid or accrued on debt incurred to purchase a vehicle used in your rental
  activity ... Deduct only the business use portion ... If you claim a deduction on Schedule 1-A (Form 1040) for vehicle loan
  interest, then you can't claim a deduction for that same interest on Schedule E."
- **Line 21** (`i1040se.pdf p. 9`): "If you have amounts for which you are not at risk, use Form 6198 to determine the amount of your
  deductible loss. Enter that amount in the appropriate column of Schedule E, line 21. In the space to the left of line 21, enter
  'Form 6198.'"
- **Line 22** (`i1040se.pdf p. 9`): "Do not complete line 22 if the amount on line 21 is from royalty properties."
- **Line 27** (`i1040se.pdf p. 12`): prior-year losses now allowed after the basis or at-risk rules go "on a separate line in column
  (i) of line 28. Do not combine these losses with, or net them against, any current-year amounts ... Enter 'PYA' in column (a)".
- **Line 41** (`f1040se.pdf p. 3`): "Combine lines 26, 32, 37, 39, and 40. Enter the result here and on Schedule 1 (Form 1040), line 5."

## 3. What goes on this schedule

- **Part I**: rents from real estate (including personal property leased with it, and any other income with a statement); royalties
  from oil, gas and mineral properties (not operating interests), copyrights, patents and - new text for 2026 - **name, image and
  likeness (NIL) rights** when the NIL income is royalty income that is not self-employment income (`i1040se.pdf p. 7`); the
  expenses of lines 5-19 for the rental part; depreciation (Form 4562) and depletion on line 18.
- **Part II**: the partner's / shareholder's share of ordinary income or loss and separately stated items the K-1 instructions send
  here, one row per entity, split passive / nonpassive; section 179 (column (j)); "PYA" and "UPE" rows (`i1040se.pdf p. 12`).
- **Part III**: the beneficiary's share from Schedule K-1 (Form 1041) (`i1040se.pdf p. 13`).
- **Part IV**: REMIC residual interests from Schedules Q (`i1040se.pdf p. 13`).
- **Part V**: line 40 Form 4835; line 42 gross farming and fishing income; line 43 real estate professional's rental net.

## 4. What does not go here

| Item | Where it goes instead | Source |
|---|---|---|
| Rental of personal property as a business | Schedule C | `i1040se.pdf p. 5` |
| Rental of personal property for profit, not a business | Schedule 1 lines 8l and 24b | `i1040se.pdf p. 6` |
| Rental with significant services (maid service); real estate dealer's inventory | Schedule C | `i1040se.pdf p. 7` |
| Crop-share / livestock-share farm rent without material participation (individual) | Form 4835 -> line 40 | `i1040se.pdf p. 7` |
| Royalties of a self-employed writer, inventor, artist; NIL business income | Schedule C | `i1040se.pdf p. 7` |
| Home used as a home, rented under 15 days | Not reported; interest / taxes on Schedule A | `i1040se.pdf p. 6` |
| REMIC regular interest | Form 1040 line 2b | `i1040se.pdf p. 13` |
| S corporation distributions of accumulated E&P | Form 1040 line 3b | `i1040se.pdf p. 12` |
| Trust estimated tax credited (K-1 (1041) box 13 code A) | Form 1040 line 26 ("ES payment claimed" next to line 37, not in line 37) | `i1040se.pdf p. 13` |
| Excess business loss | Form 461 -> Schedule 1 line 8p | `i1040se.pdf p. 1, 3` |
| Gambling winnings of a partnership not in the gambling business | Schedule 1; losses on Schedule A (90% limit) | `i1040se.pdf p. 12` |

## 5. Where the numbers come from

| Source | Item | Line |
|---|---|---|
| Own records, Form 1099-MISC box 1 (rents) / box 2 (royalties) | Rents, royalties | 3, 4 |
| Own records; Form 1098 box 1 | Expenses; mortgage interest | 5-19; 12 |
| Form 4562 / depreciation records | Depreciation, depletion | 18 |
| Form 6198 line 21 | At-risk-limited loss | 21 |
| Form 8582 Parts VI-IX | Passive loss allowed | 22, 28 (g), 33 (c) |
| Schedule K-1 (Form 1065) box 1, 2, 3, 4, 7, 12, 14 code B | Part II, line 4 (royalties), line 42 | 28-32 |
| Schedule K-1 (Form 1120-S) box 1, 2, 3, 6, 11, 17 code AN | Part II, line 4, line 42 | 28-32 |
| Schedule K-1 (Form 1041) boxes 5, 6, 7, 8, 14 code F | Part III, line 42 | 33-37 |
| Schedules Q (Form 1066) lines 1b, 2c, 3b | Part IV | 38-39 |
| Form 4835 line 34c / line 7 | Line 40 / line 42 | 40, 42 |

## 6. How to fill it in, step by step

1. **Lines A and B** (`i1040se.pdf p. 5`): Yes on line A if 2026 payments needed Forms 1099 (generally $2,000 or more for services
   (1099-NEC) or rents (1099-MISC)); answer lines A / B on one Schedule E only.
2. **Lines 1a, 1b, 2** (`i1040se.pdf p. 6`): address; type code 1-8 (5 land, 6 royalties - lines 1a and 2 left blank, 7 self-rental to
   a business you materially participate in, 8 other with a statement); fair-rental and personal-use days; QJV box.
3. **Days tests**: home used as a home and rented under 15 days -> drop it; otherwise allocate expenses by days; a home used as a home
   rented 15+ days follows Pub. 527 (expense limit; not in the sources).
4. **Lines 3-4**: gross rents / royalties (royalties gross, state taxes withheld by the producer on line 16).
5. **Lines 5-19** (`i1040se.pdf p. 7-9`): line 6 actual costs or 72.5 / 76 cents a mile plus parking and tolls (Form 4562 Part V);
   line 12 interest paid to banks (Form 1098); **line 13a vehicle loan (business-use part)**; line 13b other interest (including a
   co-borrower's share where the other person got the Form 1098); line 18 depreciation / depletion; line 19 other (section 179D only
   for construction begun before July 1, 2026). Interest of a rental trade or business may first be limited on Form 8990.
6. **Line 20, 21**: total; income less expenses; with amounts not at risk, the Form 6198 deductible loss and "Form 6198" to the left.
7. **Line 22**: for rental real estate, the loss allowed after Form 8582 (or the line 21 loss when the loss is nonpassive or the
   exception below applies), including prior-year losses now allowed; blank for royalties.
8. **Lines 23a-26**: combined totals on one Schedule E: 23a rents, 23b royalties, 23c line 12, 23d line 18, 23e line 20; 24 income;
   25 losses; 26 total.
9. **Part II** (`i1040se.pdf p. 10-13`): per entity name, P or S (column (b)), foreign partnership box (c), EIN, column (e) basis
   computation (S corporation loss, distribution, stock disposition or loan repayment - attach Form 7203), column (f) amount not at risk
   (attach Form 6198); then passive loss allowed (g), passive income (h), nonpassive loss (i), section 179 (j), nonpassive income (k).
   Separate rows for PYA, UPE, "business interest", "passive interest", "investment interest". Line 27 Yes when any PYA / prior passive
   / UPE row exists. Totals 29a / 29b, line 30, 31, 32.
10. **Part III**: rows 33, totals 34a / 34b, lines 35-37.
11. **Part IV**: column (c) excess inclusion (not in line 39; floor for Form 1040 line 15 and Form 6251 line 4); line 39 = (d) + (e).
12. **Part V**: line 40 from Form 4835; line 41 total -> Schedule 1 line 5; line 42 Form 4835 line 7 + K-1 (1065) box 14 code B +
    K-1 (1120-S) box 17 code AN + K-1 (1041) box 14 code F; line 43 for a real estate professional.

## 7. Special cases and elections

- **Real estate professional** (`i1040se.pdf p. 4`): more than half of personal services and more than 750 hours in real property
  trades or businesses in which you materially participated; on a joint return one spouse must meet both alone. Rental real estate in
  which you materially participated is not passive. Election to treat all interests as one activity (statement; Rev. Proc. 2011-34
  late election). Complete line 43.
- **Exception for certain rental real estate** (`i1040se.pdf p. 5`): no Form 8582 when rental real estate with active participation is
  the only passive activity, no prior-year unallowed losses, net loss $25,000 or less ($12,500 MFS living apart all year), no passive
  credits, MAGI $100,000 or less ($50,000 MFS), no limited-partner or beneficiary interest.
- **Not passive** (`i1040se.pdf p. 4`): a dwelling unit used as a home; a working interest in oil or gas without limited liability;
  royalties not derived in the ordinary course of a trade or business.
- **At-risk exception** (`i1040se.pdf p. 3`): real property placed in service before 1987 (not mineral property); qualified nonrecourse
  financing counts as at risk (`p. 3-4`).
- **QJV** (`i1040se.pdf p. 2-3`): spouses on a joint return who both materially participate in a jointly owned rental business (not
  through an LLC) may elect; each spouse's share is a separate property; election does not change SE tax or passive rules.
- **Gambling partnership** (`i1040se.pdf p. 12`): winnings column (k), losses column (i), limited to 90% of losses and to winnings.

## 8. Married filing jointly / separately

Joint return: both spouses' properties and K-1s on one Schedule E (one set of lines A / B and totals). A real estate professional
qualifies on the joint return when either spouse alone meets both tests (`i1040se.pdf p. 4`). MFS: each spouse's own items; the
$25,000 allowance is $12,500 only when living apart all year and $0 otherwise (`i8582.pdf p. 4`).

## 9. Forms to attach or keep

Attach Schedule E; Form 4562 (property placed in service in 2026, listed property, section 179 or 2026 amortization - `i1040se.pdf
p. 9`); Form 6198, Form 8582, Form 7203, Form 4835, Form 461, statements for type 8, line 12 differences, PYA / UPE. Keep Schedules
K-1 / K-3 and Schedules Q (not attached).

## 10. Where the amount goes next

Line 41 -> Schedule 1 line 5 -> Form 1040 line 8. Also: QBI (Form 8995 / 8995-A), Form 8960 (net investment income), Form 461, Form
6251 (preference items from K-1s), Form 1040 line 15 / Form 6251 line 4 floor (REMIC), Form 2210-F (line 42), Schedule SE (K-1 (1065)
box 14 code A - not Schedule E).

## 11. Worked example

Avery Example (single) owns a house rented all year (actively participates, MAGI $90,000) and a 10% interest in Sample Partners LP
(nonpassive, K-1 box 1 $12,000).

| Line | Amount |
|---|---|
| 3 rents | 18,000 |
| 9 insurance 1,200; 12 mortgage interest 8,000; 13a vehicle loan 200; 14 repairs 1,600; 16 taxes 3,000; 18 depreciation 9,000 | |
| 20 total expenses | 23,000 |
| 21 | (5,000) |
| 22 (exception applies: only passive activity, loss under $25,000, MAGI under $100,000 - no Form 8582) | (5,000) |
| 23a 18,000; 23c 8,000; 23d 9,000; 23e 23,000; 24 0; 25 (5,000); 26 | (5,000) |
| 28 row A: Sample Partners LP, P, column (k) | 12,000 |
| 29a (k) 12,000; 30 12,000; 32 | 12,000 |
| 41 = (5,000) + 12,000 -> Schedule 1 line 5 | 7,000 |

## 12. 2026 amounts used

| Amount | Value | Source |
|---|---|---|
| Standard mileage | 72.5 cents (to Jun 30), 76 cents (from Jul 1) | `i1040se.pdf p. 1, 7` |
| Forms 1099-NEC / MISC threshold (line A) | $2,000 | `i1040se.pdf p. 1, 5` |
| Section 179 limit / phase-out start | $2,560,000 / $4,090,000 | `i1040se.pdf p. 1` |
| Personal-use test; under-15-day rule | greater of 14 days / 10%; fewer than 15 days | `i1040se.pdf p. 6` |
| Special allowance / MAGI limit | $25,000 ($12,500 MFS apart); $100,000 ($50,000) | `i1040se.pdf p. 5` |
| Real estate professional | more than 750 hours, more than half | `i1040se.pdf p. 4` |
| Barrier removal deduction | up to $15,000 | `i1040se.pdf p. 7` |
| Royalty Form 1099-MISC / Form 1098 | $10 / $600 | `i1040se.pdf p. 7, 8` |
| Gambling loss limit | 90% | `i1040se.pdf p. 1, 12` |
| Farming estimated-tax rule (line 42) | two-thirds; file and pay by March 1, 2027 | `i1040se.pdf p. 14` |

## 13. IRS sources

- `docs/IRS-Forms/2026/f1040se.pdf` p. 1-3 (Schedule E (2026), draft).
- `docs/books/2026/i1040se.pdf` p. 1-14 (2026 Instructions for Schedule E, draft).
- `docs/books/2026/i8582.pdf` p. 2-4 (2026 draft: exception, active participation, MFS).
- `docs/books/2026/i6198.pdf` (Rev. November 2025).
- `docs/IRS-Forms/2026/f1040s1.pdf` p. 1 (Schedule 1 line 5).
- `docs/books/2026/i1040gi.pdf` (2026 draft; Schedule 1 line 5).
