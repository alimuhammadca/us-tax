# Schedule D (Form 1040) - Capital Gains and Losses

Tax year 2026. What the IRS requires. How the app does it: `C:/us-tax/knowledge_2026/forms/schedule-d.md`. Picture:
`C:/us-tax/flowcharts_2026/forms/schedule-d.md`. How Schedule D's bottom line becomes Form 1040 line 7a (Exception 1, the Form
8814 child amount, the line 7b boxes) is in `C:/us-tax/lines_2026/7a.md`; the row-by-row detail of lines 1b, 2, 3, 8b, 9 and 10
is in `forms/8949.md`. This file is the form-level detail: every line, the Capital Loss Carryover Worksheet, the 28% Rate Gain and
Unrecaptured Section 1250 Gain Worksheets, and the Schedule D Tax Worksheet that lines 18-20 send the filer to.

Sources (page = PDF page): `docs/IRS-Forms/2026/f1040sd.pdf` - **Schedule D (Form 1040) 2026, IRS draft** (created 4/1/26). Its
text is word for word the 2025 form except the year (compared line by line): same lines 1a-22, the 1099-DA wording on lines 1a /
8a, boxes G-L beside A-F on lines 1b-3 / 8b-10, the QOF question at the top. `docs/books/2026/i1040sd.pdf` is the **2025
Instructions for Schedule D** (no 2026 edition published; the status file calls it an older copy) - its rules are used with the
years read one on. 2026 dollar thresholds come from `docs/books/2026/i1040gi.pdf` (2026 draft).

---

## 1. At a glance

Schedule D nets every capital gain and loss of the year - your own and, on a joint return, your spouse's - into one figure. Part I
collects **short-term** items (held one year or less), Part II **long-term** items (held more than one year), and Part III combines
them, limits a net loss to **$3,000 ($1,500 married filing separately)**, and decides which tax worksheet figures Form 1040 line 16.

```text
Part I   line 7  = 1a + 1b + 2 + 3 + 4 + 5 - 6           (column (h); line 6 = short-term carryover)
Part II  line 15 = 8a + 8b + 9 + 10 + 11 + 12 + 13 - 14   (column (h); line 14 = long-term carryover)
Part III line 16 = line 7 + line 15
         line 16 > 0  - Form 1040 line 7a = line 16; go to line 17
         line 16 = 0  - Form 1040 line 7a = 0; go to line 22
         line 16 < 0  - line 21 = -min(|line 16|, 3,000 or 1,500 MFS) - Form 1040 line 7a; go to line 22
         line 17: lines 15 and 16 both gains?  Yes - lines 18, 19, 20; No - line 22
         line 18 = 28% Rate Gain Worksheet line 7
         line 19 = Unrecaptured Section 1250 Gain Worksheet line 18
         line 20: lines 18 and 19 both zero / blank AND no Form 4952?  Yes - QDCG worksheet; No - Schedule D Tax Worksheet
         line 22: qualified dividends on Form 1040 line 3a?  Yes - QDCG worksheet
```

Terms used below:

- **Capital asset**, **short-term / long-term**, **capital loss carryover** - see `lines_2026/7a.md` section 1.
- **Column (d) proceeds, (e) cost or other basis, (g) adjustments, (h) gain or (loss)** - column (h) = (d) - (e) + (g)
  (`f1040sd.pdf p. 1`).
- **28% rate gain** - collectibles gain and the taxable part of a section 1202 small-business-stock exclusion (`i1040sd.pdf p. 11`).
- **Unrecaptured section 1250 gain** - the part of a gain on depreciated real property that reflects straight-line depreciation;
  taxed at up to 25% (`i1040sd.pdf p. 11-13`).
- **QOF** - qualified opportunity fund. **QDCG worksheet** - the Qualified Dividends and Capital Gain Tax Worksheet in the Form
  1040 line 16 instructions.

## 2. The IRS wording

**Schedule D 2026** (`f1040sd.pdf p. 1-2`): "Use Form 8949 to list your transactions for lines 1b, 2, 3, 8b, 9, and 10." "Did you
dispose of any investment(s) in a qualified opportunity fund during the tax year? ☐ Yes ☐ No If "Yes," attach Form 8949 and see its
instructions for additional requirements for reporting your gain or loss." Line 1a: "Totals for all short-term transactions reported
on Form 1099-B or Form 1099-DA for which basis was reported to the IRS and for which you have no adjustments (see instructions).
However, if you choose to report all these transactions on Form 8949, leave this line blank and go to line 1b." Line 1b: "Totals for
all transactions reported on Form(s) 8949 with Box A or Box G checked"; line 2 "Box B or Box H"; line 3 "Box C or Box I"; lines 8a,
8b ("Box D or Box J"), 9 ("Box E or Box K"), 10 ("Box F or Box L") the same for long-term.

**Purpose** (`i1040sd.pdf p. 1`): "Use Schedule D: • To figure the overall gain or loss from transactions reported on Form 8949;
• To report certain transactions you don't have to report on Form 8949; • To report a gain from Form 2439 or 6252 or Part I of Form
4797; • To report a gain or loss from Form 4684, 6781, or 8824; • To report a gain or loss from a partnership, S corporation,
estate, or trust; • To report capital gain distributions not reported directly on Form 1040 or 1040-SR, line 7a ...; and • To report
a capital loss carryover" (2025 text: "from 2024 to 2025"). "Complete Form 8949 before you complete line 1b, 2, 3, 8b, 9, or 10."

**What's New (2025 instructions, still the current edition)** (`i1040sd.pdf p. 1`): codes / boxes G-L for digital asset
transactions; "Taxpayers who made a deferral election in a QOF that meets the 7-year holding period threshold may be eligible for a
basis adjustment. See Form 8997."

**When Schedule D (and Form 8949) can be skipped** - Form 1040 line 7a instructions (`i1040gi.pdf p. 34, 36`): Exception 1 (only
1099-DIV box 2a, no 2b-2d, no losses, no QOF - no Schedule D) and Exception 2 (Schedule D but no Form 8949 when the only items are
capital gain distributions, a carryover "from 2025", Form 2439 / 6252 / 4797 Part I gains, Forms 4684 / 6781 / 8824, pass-through
gains or losses, and basis-reported 1099-B / 1099-DA sales with no QOF box, column (g) adjustment or column (f) code). Quoted in
full in `lines_2026/7a.md` section 2.

**Rounding** (`i1040sd.pdf p. 9`): "You can round off cents to whole dollars on your Schedule D. If you do round to whole dollars,
you must round all amounts. ... If you have to add two or more amounts to figure the amount to enter on a line, include cents when
adding the amounts and round off only the total."

**Capital losses** (`i1040sd.pdf p. 3`): "You can deduct capital losses up to the amount of your capital gains plus $3,000 ($1,500
if married filing separately)."

## 3. What goes on this form

| Item | Line | Source |
|---|---|---|
| Short-term sales on Form 1099-B / 1099-DA, basis reported, no adjustments, no codes, not collectibles, Ordinary and QOF boxes unchecked (totals) | 1a | `i1040sd.pdf p. 10` |
| Form 8949 Part I totals, box A or G / box B or H / box C or I | 1b / 2 / 3 | `f1040sd.pdf p. 1` |
| Short-term gain from Form 6252; short-term gain or (loss) from Forms 4684, 6781 (40%), 8824 | 4 | `f1040sd.pdf p. 1` |
| Net short-term gain or (loss) from Schedules K-1 | 5 | `f1040sd.pdf p. 1` |
| Short-term capital loss carryover (worksheet line 8) | 6 | `i1040sd.pdf p. 10` |
| Long-term sales meeting the line 1a test (totals) | 8a | `i1040sd.pdf p. 10` |
| Form 8949 Part II totals, box D or J / E or K / F or L | 8b / 9 / 10 | `f1040sd.pdf p. 1` |
| Gain from Form 4797 Part I; long-term gain from Forms 2439 and 6252; long-term gain or (loss) from Forms 4684, 6781 (60%), 8824 | 11 | `f1040sd.pdf p. 1`; `i1040sd.pdf p. 6` |
| Net long-term gain or (loss) from Schedules K-1 | 12 | `f1040sd.pdf p. 1` |
| Capital gain distributions (1099-DIV box 2a, your share only); Form 8814 line 10 of an elected child | 13 | `i1040sd.pdf p. 2`; `i8814.pdf p. 4` |
| Long-term capital loss carryover (worksheet line 13) | 14 | `i1040sd.pdf p. 10` |

## 4. What does not go here

| Amount | Where it goes instead | Source |
|---|---|---|
| Capital gain distributions only (Exception 1) | Form 1040 line 7a directly, no Schedule D | `i1040gi.pdf p. 36` |
| Short-term capital gain distributions of a fund | Ordinary dividends (1099-DIV box 1a) - line 3b | `i1040sd.pdf p. 2` |
| Business real property, depreciable business property, section 1244 ordinary loss, a trader's mark-to-market gains | Form 4797 (only its Part I net gain reaches line 11) | `i1040sd.pdf p. 1, 5-7` |
| Section 1256 contracts and straddles; casualty and theft; installment payments; like-kind exchanges | Forms 6781; 4684; 6252; 8824 (then lines 4 / 11) | `i1040sd.pdf p. 1, 6` |
| Tax paid on undistributed gains (Form 2439 box 2) | Schedule 3 line 13a | `i1040sd.pdf p. 6`; 2026 Schedule 3 line 13a "Form 2439" |
| Interest on a section 1260 constructive ownership transaction | Schedule 2 | `i1040sd.pdf p. 4` |
| Ordinary part of a market discount bond or contingent payment debt instrument gain | Interest income (Form 8949 codes D / O) | `i1040sd.pdf p. 4-5`; `i8949.pdf p. 5` |

## 5. Where the numbers come from

| Source | Box / line | Schedule D line |
|---|---|---|
| Form 1099-B / 1099-DA meeting the line 1a / 8a test | 1d / 1f proceeds, 1e / 1g basis | 1a / 8a (columns d, e, h) |
| Form 8949 Part I / Part II line 2 totals, by box checked | columns (d), (e), (g), (h) | 1b, 2, 3 / 8b, 9, 10 |
| Forms 6252, 4684, 6781 (line 8, 40%), 8824 - short-term parts | | 4 |
| Schedule K-1 (1065) box 8; (1120-S) box 7; (1041) box 3 (and box 11 code C) | net short-term | 5 |
| 2025 return | Capital Loss Carryover Worksheet line 8 | 6 |
| Form 4797 | line 7 (or line 9 after the 5-year look-back) gain | 11 |
| Form 2439 | box 1a (1b - section 1250 worksheet line 11; 1c - section 1202; 1d - 28% worksheet line 4) | 11 |
| Forms 6252, 4684, 6781 (line 9, 60%), 8824 - long-term parts | | 11 |
| Schedule K-1 (1065) box 9a; (1120-S) box 8a; (1041) box 4a (and box 11 code D) | net long-term | 12 |
| Form 1099-DIV | box 2a (2b - section 1250 worksheet line 11; 2c - section 1202 row on Form 8949; 2d - 28% worksheet line 4) | 13 |
| Form 8814 | line 10 | 13 |
| 2025 return | Capital Loss Carryover Worksheet line 13 | 14 |
| Form 1040 line 3a | qualified dividends | 22 |
| Form 4952 | filing it at all; line 4g / 4e | 20 |

## 6. How to figure it, line by line

### Top of the form - QOF question

"Did you dispose of any investment(s) in a qualified opportunity fund during the tax year?" Yes only for a **disposal** of a QOF
investment; then Form 8949 is attached and Form 8997 completed (`i1040sd.pdf p. 10`, "Disposal of QOF Investment"). A new deferral
(Form 8949 code Z) alone is not a disposal.

### Part I - Short-term

1. **Line 1a** - totals of short-term 1099-B / 1099-DA transactions that meet **all** of (`i1040sd.pdf p. 10`): basis reported to
   the IRS and no adjustment in 1099-B box 1f / 1g or 1099-DA box 1h / 1i; "The Ordinary box in box 2 on Form 1099-B isn't checked";
   "The Ordinary box in box 6 on Form 1099-DA isn't checked"; the QOF box (1099-B box 3 / 1099-DA box 3b) not checked; no QOF
   deferral or termination; no adjustment to basis, type of gain or gain; not collectibles. Column (g) is not used. "If you choose to
   report these transactions on lines 1a and 8a, don't report them on Form 8949."
2. **Line 1b / 2 / 3** - Form 8949 Part I totals with box A or G / B or H / C or I checked.
3. **Line 4** - "Short-term gain from Form 6252 and short-term gain or (loss) from Forms 4684, 6781, and 8824".
4. **Line 5** - "Net short-term gain or (loss) from partnerships, S corporations, estates, and trusts from Schedule(s) K-1".
5. **Line 6** - "Short-term capital loss carryover. Enter the amount, if any, from line 8 of your Capital Loss Carryover
   Worksheet" - in parentheses.
6. **Line 7** - "Net short-term capital gain or (loss). Combine lines 1a through 6 in column (h)."

### Part II - Long-term

7. **Line 8a** - like line 1a, for long-term transactions. **Lines 8b / 9 / 10** - Form 8949 Part II totals, box D or J / E or K /
   F or L.
8. **Line 11** - "Gain from Form 4797, Part I; long-term gain from Forms 2439 and 6252; and long-term gain or (loss) from Forms
   4684, 6781, and 8824".
9. **Line 12** - "Net long-term gain or (loss) from partnerships, S corporations, estates, and trusts from Schedule(s) K-1".
10. **Line 13** - "Capital gain distributions": "Enter on Schedule D, line 13, the total capital gain distributions paid to you
    during the year, regardless of how long you held your investment. This amount is shown in box 2a of Form 1099-DIV." Nominee
    amounts are left out, with a statement attached (`i1040sd.pdf p. 2`). A child's Form 8814 line 10 is added with "Form 8814" on
    the dotted line (`i8814.pdf p. 4`).
11. **Line 14** - "Long-term capital loss carryover. Enter the amount, if any, from line 13 of your Capital Loss Carryover
    Worksheet" - in parentheses.
12. **Line 15** - "Net long-term capital gain or (loss). Combine lines 8a through 14 in column (h)."

### Capital Loss Carryover Worksheet - lines 6 and 14 (`i1040sd.pdf p. 10`)

Used only if the 2025 Schedule D line 21 is a loss and either that loss is smaller than the 2025 line 16 loss, or 2025 Form 1040
line 15 would be below zero. The 13 lines are in `lines_2026/7a.md` section 6 (line 8 = short-term carryover to line 6; line 13 =
long-term carryover to line 14). A joint-return carryover on later separate returns goes only to "the spouse who actually had the
loss" (`p. 10`). The same worksheet next year turns the 2026 result into the 2027 carryover (`p. 14`).

### Part III - Summary (`f1040sd.pdf p. 2`)

13. **Line 16** - "Combine lines 7 and 15". Gain: enter on Form 1040 line 7a and go to line 17. Loss: "skip lines 17 through 20
    below. Then, go to line 21. Also be sure to complete line 22." Zero: "skip lines 17 through 21 below and enter -0- on Form 1040
    ... line 7a. Then, go to line 22."
14. **Line 17** - "Are lines 15 and 16 both gains?" Yes - line 18. No - "Skip lines 18 through 21, and go to line 22."
15. **Line 18** - "If you are required to complete the 28% Rate Gain Worksheet (see instructions), enter the amount, if any, from line
    7 of that worksheet."
16. **Line 19** - "If you are required to complete the Unrecaptured Section 1250 Gain Worksheet (see instructions), enter the amount,
    if any, from line 18 of that worksheet."
17. **Line 20** - "Are lines 18 and 19 both zero or blank and you are not filing Form 4952?" Yes - QDCG worksheet; No - Schedule D
    Tax Worksheet; either way "Don't complete lines 21 and 22 below."
18. **Line 21** - "If line 16 is a loss, enter here and on Form 1040 ... line 7a, the smaller of: • The loss on line 16; or
    • ($3,000), or if married filing separately, ($1,500). Note: When figuring which amount is smaller, treat both amounts as
    positive numbers."
19. **Line 22** - "Do you have qualified dividends on Form 1040, 1040-SR, or 1040-NR, line 3a?" Yes - QDCG worksheet; No - "Complete
    the rest of Form 1040". Reached when line 16 is zero or a loss, or line 17 is No.

### 28% Rate Gain Worksheet - line 18 (`i1040sd.pdf p. 11`)

| Line | Instruction |
|---|---|
| 1 | Total collectibles gain or (loss) from Form 8949 Part II (collectibles carry code C) |
| 2 | Section 1202 exclusions in Form 8949 Part II column (g), code Q, as a positive number: the full exclusion if 50%; 2/3 of it if 60%; 1/3 of it if 75%; nothing if 100% |
| 3 | Collectibles gain or (loss) from Form 4684 line 4 (only if Form 4684 line 15 > 0), Form 6252, Form 6781 Part II and Form 8824 |
| 4 | Collectibles gain on Form 1099-DIV box 2d, Form 2439 box 1d, and Schedules K-1 |
| 5 | Long-term capital loss carryovers from Schedule D line 14 and K-1 (1041) box 11 code D (as a negative) |
| 6 | Schedule D line 7 if a loss (as a negative), else 0 |
| 7 | Lines 1-6 combined; zero or less - 0. This is **Schedule D line 18** |

### Unrecaptured Section 1250 Gain Worksheet - line 19 (`i1040sd.pdf p. 12-13`)

"If you aren't reporting a gain on Form 4797, line 7, skip lines 1 through 9 and go to line 10." Lines 1-3 (per section 1250
property in Form 4797 Part III with a Part I entry: smaller of line 22 or 24, less line 26g); 4 (installment-sale section 1250 gain,
Form 6252); 5 (partnership / S corporation K-1 amounts); 6 = 3 + 4 + 5; 7 = smaller of line 6 or the Form 4797 line 7 gain; 8 = Form
4797 line 8; 9 = 7 - 8 (not below 0); 10 (sale of a partnership interest); 11 (K-1, Form 1099-DIV box 2b, Form 2439 box 1b); 12 (no
Form 4797 Part I entry, e.g. a former rental); 13 = lines 9-12; 14 = 28% worksheet lines 1-4 when there is section 1202 or
collectibles gain; 15 = Schedule D line 7 if a loss; 16 = long-term carryovers (line 14, K-1 1041 box 11 code D); 17 = 14 + 15 + 16,
a loss as a positive, else 0; 18 = 13 - 17 (not below 0) - **Schedule D line 19**.

### Schedule D Tax Worksheet (`i1040sd.pdf p. 15-16`; when to use it: `i1040gi.pdf p. 39`)

"Use the Schedule D Tax Worksheet ... if: • You have to file Schedule D, line 18 or 19 of Schedule D is more than zero, and lines 15
and 16 of Schedule D are gains; or • You have to file Form 4952 and you have an amount on line 4g, even if you don't need to file
Schedule D. But if you are filing Form 2555, you must use the Foreign Earned Income Tax Worksheet instead" (`i1040gi.pdf p. 39`).
The worksheet lines are those of the 2025 edition (`i1040sd.pdf p. 15-16`): line 7 = smaller of Schedule D line 15 or 16; line 11 =
Schedule D line 18 + line 19; lines 15 / 19 / 26 carry the 0%, 32%-bracket and 20% thresholds; 25% applies to the line 19 part and
28% to the rest; line 47 = smaller of the special-rate tax and the regular tax on line 1. The tax computation belongs to Form 1040
line 16 (documented there); the 2026 thresholds are in section 12.

## 7. Special cases and elections

| Case | Rule | Source |
|---|---|---|
| Nominee capital gain distributions | Line 13 shows only your share; statement attached | `i1040sd.pdf p. 2` |
| Main home sale | On Form 8949 only if the gain is not all excluded or a 1099-S arrived; code H | `i1040sd.pdf p. 2-3` |
| Personal-use / related-party loss | Not deductible; code L | `i1040sd.pdf p. 3-4` |
| Wash sale | Code W; amount added to the replacement's basis | `i1040sd.pdf p. 5` |
| Trader with a section 475(f) election | Form 4797 Part II, not Schedule D | `i1040sd.pdf p. 5` |
| Section 1244 stock | Ordinary loss on Form 4797 up to $50,000 ($100,000 joint); the rest on Form 8949 code S | `i1040sd.pdf p. 6-7` |
| QSB stock (section 1202) | Code Q; 28% worksheet line 2 | `i1040sd.pdf p. 7-8, 11` |
| Rollovers (QSB stock, ESOP), DC Zone / qualified community assets | Code R / code X | `i1040sd.pdf p. 8-9` |
| QOF deferral / disposal / 7-year basis adjustment | Code Z / code Y; top box Yes on a disposal; Form 8997 | `i1040sd.pdf p. 1, 9-10` |
| Undistributed capital gains (Form 2439) | Box 1a on line 11; box 2 tax on Schedule 3 line 13a; basis increased | `i1040sd.pdf p. 6` |
| Form 4952 filer | Line 20 answer is No; Schedule D Tax Worksheet | `f1040sd.pdf p. 2` |
| Separate returns after a joint year | Carryover only on the return of the spouse who had the loss | `i1040sd.pdf p. 10` |

## 8. Married filing jointly / separately

- **Joint return:** one Schedule D with both spouses' items; "you must include on your Schedule D the totals from all Forms 8949 for
  both you and your spouse" (`i8949.pdf p. 1`). One $3,000 limit.
- **Separate returns:** each spouse files their own Schedule D with their own items; $1,500 limit each (`f1040sd.pdf p. 2`).

## 9. Forms to attach or keep

| Form / worksheet | Filed? |
|---|---|
| Schedule D | "Attach to Form 1040, 1040-SR, or 1040-NR" (`f1040sd.pdf p. 1`) whenever Exception 1 does not apply |
| Form 8949 | When any transaction needs it (Exception 2 lets most basis-reported broker sales skip it) |
| Nominee statement; Regulations section 1.1(h)-1(e) statement (sale of a pass-through interest) | Attached (`i1040sd.pdf p. 2, 11, 13`) |
| Capital Loss Carryover, 28% Rate Gain, Unrecaptured Section 1250 Gain, Schedule D Tax Worksheets | Kept with records (`i1040sd.pdf p. 10, 11, 13, 15`) |
| Form 8997 | With any QOF deferral or disposal |

## 10. Where the amounts go next

| Schedule D line | Goes to |
|---|---|
| 16 (gain or zero) / 21 (limited loss) | **Form 1040 line 7a** (then line 9, AGI) |
| 7, 15, 16 | 2027 Capital Loss Carryover Worksheet; Schedule D Tax Worksheet line 7 / QDCG worksheet line 3 (smaller of 15 and 16, `i1040gi.pdf p. 41`) |
| 18, 19 | Schedule D Tax Worksheet; Form 6251 Part III; Form 8615 (a child's return) |
| 20, 22 | Choice of tax worksheet for **Form 1040 line 16** |
| Schedule D items | Form 8960 (net investment income tax); Form 4952 line 4e |

## 11. Worked example

**Pat Sample** (000-00-0011), single, 2026 taxable income $120,000, no qualified dividends.

| Item | Detail | Line |
|---|---|---|
| Form 1099-B, short-term, basis reported, no adjustment | proceeds 10,000, basis 6,000 | 1a: (h) 4,000 |
| Form 1099-DA, short-term, basis not reported (box 9 noncovered) | proceeds 3,000, basis from records 5,000 | Form 8949 box H - line 2: (h) (2,000) |
| Form 1099-B, long-term, basis reported, box 1g wash sale 600 | proceeds 4,000, basis 5,000 | Form 8949 box D, code W, (g) 600 - line 8b: (h) (400) |
| Form 1099-B, long-term, basis reported, no adjustment | proceeds 20,000, basis 8,000 | 8a: (h) 12,000 |
| K-1 (1065) box 9a | 2,000 | 12 |
| Form 1099-DIV box 2a 5,000, of which box 2b 4,000 | | 13: 5,000 |
| 2025 long-term carryover (worksheet line 13) | 3,000 | 14: (3,000) |

1. Line 7 = 4,000 - 2,000 = **2,000**. 2. Line 15 = 12,000 - 400 + 2,000 + 5,000 - 3,000 = **15,600**.
3. Line 16 = **17,600** - Form 1040 line 7a. Line 17: both gains - Yes.
4. 28% worksheet: nothing - line 18 = 0.
5. Section 1250 worksheet: no Form 4797 gain - line 11 = 4,000; line 13 = 4,000; line 14 = 0; line 15 = 0; line 16 = (3,000); line 17
   = 3,000; line 18 = **1,000** - Schedule D line 19.
6. Line 20: line 19 is not zero - **No** - Schedule D Tax Worksheet.

**Loss year** - Robin Sample (000-00-0012), single: line 7 = (5,000), line 15 = 1,000, line 16 = (4,000); line 21 = **(3,000)** on
Form 1040 line 7a; line 22 answered. With 2026 taxable income of 40,000, the 2027 worksheet gives a **1,000 short-term carryover**.

## 12. 2026 amounts used

| Amount | Value | Source |
|---|---|---|
| Capital loss limit | $3,000; $1,500 married filing separately | `f1040sd.pdf p. 2` |
| Home-sale exclusion | $250,000; $500,000 joint (both spouses meet the tests) | `i1040sd.pdf p. 2` |
| Section 1244 ordinary-loss maximum | $50,000; $100,000 joint | `i1040sd.pdf p. 7` |
| Long-term holding period | more than 1 year (3 years for applicable partnership interests) | `i1040sd.pdf p. 2` |
| 0% rate ceiling (Schedule D Tax Worksheet line 15 / QDCG) | $49,450 single / MFS; $98,900 joint / QSS; $66,200 HOH | `i1040gi.pdf p. 41` |
| 32% bracket start (worksheet line 19) | $201,775 single / MFS; $403,550 joint / QSS; $201,750 HOH | `i1040gi.pdf p. 84` (Tax Computation Worksheet) |
| 20% rate floor (worksheet line 26) | $545,500 single; $306,850 MFS; $613,700 joint / QSS; $579,600 HOH | `i1040gi.pdf p. 41` |
| Rates | 0%, 15%, 20%, 25% (section 1250), 28% | `i1040sd.pdf p. 15-16` |

## 13. IRS sources

| Document | Pages | Used for |
|---|---|---|
| `docs/IRS-Forms/2026/f1040sd.pdf` (2026 draft) | 1-2 | Line text, Part III routing |
| `docs/books/2026/i1040sd.pdf` (2025 edition; no 2026 yet) | 1-7 | Purpose, What's New, capital asset, holding period, distributions, home sale, losses, wash sales, 2439, section 1244 |
| | 7-10 | QSB stock, rollovers, QOF, rounding, Capital Loss Carryover Worksheet, QOF disposal, lines 1a / 8a |
| | 11-16 | 28% and section 1250 worksheets, line 21, Schedule D Tax Worksheet |
| `docs/books/2026/i1040gi.pdf` (2026 draft) | 34, 36, 39, 41, 84 | Exceptions 1 and 2, which tax worksheet, QDCG thresholds, Tax Computation Worksheet |
| `docs/books/2026/i8949.pdf` (2025 edition) | 1 | Joint filers' Forms 8949 |
| `docs/books/2026/i8814.pdf` (2026 draft) | 4 | Form 8814 line 10 on Schedule D line 13 |
