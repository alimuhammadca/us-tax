# Form 1040 lines 12a-12e - Standard deduction or itemized deductions

Tax year 2026. What the IRS requires. How the app does it: `C:/us-tax/knowledge_2026/12abcde.md`. Picture:
`C:/us-tax/flowcharts_2026/12abcde.md`. Schedule A itself: `lines_2026/forms/schedule-a.md`; Form 8283: `lines_2026/forms/8283.md`.
Line 11b (the amount the deductions start from): `lines_2026/11b.md` and `lines_2026/11a.md`. Line 12f (charitable deduction for
non-itemizers) and lines 13a-15 are the next step (row 33).

One combined file, as the 2025 template (`lines/12abcde.md`) was: lines 12a-12d are checkboxes that only decide which standard
deduction applies, and line 12e is the amount.

Sources are the 2026 editions unless a line says otherwise. **IRS 2026 draft**: `docs/books/2026/i1040gi.pdf` (Instructions for Form
1040), `docs/IRS-Forms/2026/f1040sa.pdf` (Schedule A, draft created 5/12/26). **IRS final 2026**: `docs/IRS-Forms/2026/f1040.pdf`.
**No 2026 edition** in the sources: Instructions for Schedule A (`docs/books/2026/i1040sca.pdf` is the 2025 edition), Instructions for
Form 4684 (2025). Pub. 501, Pub. 526 and Pub. 976 are not in the sources. Page = PDF page.

---

## 1. At a glance

Line 12e is the larger of two amounts in most cases: the **standard deduction** (a fixed amount by filing status, changed by the
checkboxes on lines 12a-12d) or the **itemized deductions** figured on Schedule A. The filer chooses; the instructions say the tax is
usually lower with the larger one, and a filer may itemize even when itemizing gives less (Schedule A line 19).

```text
Standard deduction (SD):
  line 12b or 12c checked             -> SD = 0
  line 12a checked                    -> Standard Deduction Worksheet for Dependents
  line 12d boxes checked (no 12a)     -> chart for people born before January 2, 1962, or blind
  otherwise                           -> $16,100 single / separate, $32,200 joint / surviving spouse, $24,150 head of household
  net qualified disaster loss elected -> SD + the loss, figured on Schedule A lines 17b + 17c, total 17z

Form 1040 line 12e = SD                                 (standard deduction taken)
                   = Schedule A line 18                 (itemized deductions, after the 2026 limit on itemized deductions)
```

## 2. The IRS wording

**Form 1040 (2026)**, page 2 (`f1040.pdf` p. 2):

- 12a "Someone can claim [ ] You as a dependent [ ] Your spouse as a dependent"
- 12b "[ ] Spouse itemizes on a separate return"   12c "[ ] You were a dual-status alien"
- 12d "You: [ ] Were born before January 2, 1962 [ ] Are blind   Spouse: [ ] Was born before January 2, 1962 [ ] Is blind"
- Margin: "Standard deduction for- Single or Married filing separately, $16,100; Married filing jointly or Qualifying surviving
  spouse, $32,200; Head of household, $24,150; If you checked a box on line 12a, 12b, 12c, or 12d, see inst."
- 12e "Standard deduction or itemized deductions (from Schedule A)"

**Instructions** (`i1040gi.pdf` p. 36-38):

- Line 12a: "If you or your spouse (if you are married and filing a joint return) can be claimed as a dependent on someone else's
  return, check the appropriate box(es) on line 12a. If you are married and filing a joint return, you can be claimed on someone
  else's return if you file the joint return only to claim a refund of withheld income tax or estimated tax paid." (p. 36)
- Line 12b: "If your filing status is married filing separately and your spouse itemizes deductions on their return, check the box
  on line 12b." (p. 36)
- Line 12c: "If you were a dual-status alien, check the box on line 12c. If you were a dual-status alien and you file a joint return
  with your spouse who was a U.S. citizen or resident alien at the end of 2026 and you and your spouse agree to be taxed on your
  combined worldwide income, don't check the box." (p. 36)
- Line 12d: "If you or your spouse (if you are married and filing a joint return) were born before January 2, 1962, or were blind at
  the end of 2026, check the appropriate box(es) on line 12d. Don't check any boxes for your spouse if your filing status is head of
  household. If your filing status is married filing separately and your spouse was born before January 2, 1962, or was blind at the
  end of 2026, you can check the appropriate box(es) on line 12d if your spouse had no income, isn't filing a return, and can't be
  claimed as a dependent on another person's return." (p. 36)
- "Death of spouse in 2026. If your spouse was born before January 2, 1962, but died in 2026 before reaching age 65, don't check the
  box ... A person is considered to reach age 65 on the day before the person's 65th birthday." "Death of taxpayer in 2026 ... see
  Pub. 501." (p. 36)
- Blindness: not totally blind -> a statement certified by an eye doctor (20/200 or a field of 20 degrees or less), kept with the
  records (p. 36-37).
- Line 12e: "In most cases, your federal income tax will be less if you take the larger of your standard deduction or itemized
  deductions." Exceptions 1 (dependent, worksheet), 2 (line 12b: "your standard deduction is zero, even if you were born before
  January 2, 1962, or were blind"), 3 (line 12c: zero), 4 (line 12d: chart), 5 ("Standard deduction claimed with net qualified
  disaster loss ... use Schedule A to figure your standard deduction ... See the Instructions for Form 4684 and Schedule A, line
  17c"). "To figure your itemized deductions, fill in Schedule A." Section 962 election with a section 250 deduction: "don't report
  the deduction on line 12e" - report the tax on line 16. (p. 37)
- What's New (p. 6-7): standard deduction amounts; the net qualified disaster loss "is now figured as a below-the-line deduction that
  is taken in addition to your standard deduction ... you still need to figure the amount of your standard deduction plus your net
  qualified disaster loss on Schedule A and then enter that amount on Form 1040 or 1040-SR, line 12e"; the 0.5% charitable floor,
  the limit on itemized deductions over $384,350, the 90% gambling-loss limit, mortgage insurance premiums, the SALT limit $40,400,
  state-declared disasters, educator expenses on Schedule A.

## 3. What goes on this line

- **Standard deduction** - the margin amount for the filing status, or the worksheet / chart amount (section 6).
- **Standard deduction plus a net qualified disaster loss** - when elected without itemizing: Schedule A line 17b (the loss) + line
  17c (the standard deduction), total line 17z, entered on line 12e (`i1040gi.pdf` p. 7, p. 37; `f1040sa.pdf` p. 2).
- **Itemized deductions** - Schedule A line 18: lines 4 + 7 + 10 + 15 + 16 + 17z, reduced by the Itemized Deductions Worksheet when
  line 11b minus lines 13a and 13b is more than $384,350 (`f1040sa.pdf` p. 2).

## 4. What does not go here

| Look-alike | Where it goes | Source |
|---|---|---|
| Charitable cash gifts of a non-itemizer (up to $1,000 / $2,000 joint) | Line 12f (new in 2026) | `i1040gi.pdf` p. 37 |
| Tips, overtime, car loan interest, senior deduction (Schedule 1-A) | Line 13a (2026 order flipped) | `i1040gi.pdf` p. 6, p. 37 |
| Qualified business income deduction | Line 13b | `i1040gi.pdf` p. 37 |
| Section 250 deduction with a section 962 election | Not on line 12e; the tax goes on line 16 | `i1040gi.pdf` p. 37 |
| Above-the-line adjustments (educator expenses up to the Schedule 1 limit, HSA, IRA, ...) | Schedule 1 Part II, line 10 | `f1040.pdf` p. 1 |

## 5. Where the numbers come from

| Source | Item | How it enters |
|---|---|---|
| Filing status | Single / joint / separate / head of household / surviving spouse | Margin amount; per-box amount; which spouse boxes exist |
| Identification (dates of birth, date of death) | Born before January 2, 1962; 65 at death | Line 12d age boxes |
| Filer's answers | Can be claimed as a dependent; blind; spouse itemizes; dual-status alien; separate-return spouse test | Lines 12a-12d |
| Form 1040 line 1z, Schedule 1 lines 3, 6, 8r, 8t, 8u, 15 | Earned income | Dependent worksheet line 2 (`i1040gi.pdf` p. 38) |
| Schedule A | Lines 1-19 | Itemized deductions (`lines_2026/forms/schedule-a.md`) |
| Form 4684 | Line 15 (net qualified disaster loss) | Schedule A line 17b (with 17c on the standard path) |

## 6. How to figure it, step by step

1. **Line 12a.** Check "You" if someone can claim you as a dependent; on a joint return also "Your spouse" if the spouse can be
   claimed. A joint return filed only to get a refund of withheld or estimated tax does not stop either spouse from being claimable.
2. **Line 12b.** Married filing separately and the spouse itemizes -> check.
3. **Line 12c.** Dual-status alien -> check, unless filing jointly under the election to be taxed on combined worldwide income.
4. **Line 12d.** Count the boxes:
   - "You": born before January 2, 1962 (65 on the day before the 65th birthday; a person who died in 2026 counts only if 65 at death),
     and blind at the end of 2026.
   - "Spouse": only on a joint return; on a separate return only if the spouse had no income, isn't filing, and can't be claimed as a
     dependent; never for head of household. Qualifying surviving spouse has no spouse boxes (the chart has 1-2 boxes only).
5. **Standard deduction** (`i1040gi.pdf` p. 37-38), first rule that applies:
   1. Line 12b or 12c checked -> **$0**, even with line 12d boxes.
   2. Line 12a checked -> **Standard Deduction Worksheet for Dependents**:
      - line 1 = number of line 12d boxes (the worksheet repeats the four boxes);
      - line 2 = earned income + $450 if earned income is more than $900, otherwise $1,350. Earned income = line 1z + Schedule 1
        lines 3, 6, 8r, 8t, 8u - Schedule 1 line 15 ("Generally");
      - line 3 = $16,100 single / separate, $32,200 joint, $24,150 head of household;
      - line 4a = smaller of line 2 or line 3; 4b = line 1 x $1,650 ($2,050 single or head of household); 4c = 4a + 4b.
   3. A line 12d box checked -> **chart**: single 1 box $18,150, 2 boxes $20,200; joint 1-4 boxes $33,850 / $35,500 / $37,150 /
      $38,800; surviving spouse $33,850 / $35,500; separate 1-4 boxes $17,750 / $19,400 / $21,050 / $22,700; head of household
      $26,200 / $28,250 (`i1040gi.pdf` p. 38). Each is the base amount + $2,050 (single, head of household) or $1,650 (others) a box.
   4. Otherwise the margin amount.
6. **Itemized deductions** - fill in Schedule A (`lines_2026/forms/schedule-a.md`); the result is Schedule A line 18.
7. **Choose.** Usually the larger of step 5 and step 6. A filer can itemize even when it is smaller (check Schedule A line 19) - for
   example when the spouse on a separate return itemizes (then the standard deduction is $0 anyway), or for a state-tax reason.
   Because line 12f is available only without itemizing, the fair comparison in 2026 is (standard deduction + line 12f) against
   Schedule A line 18.
8. **Net qualified disaster loss without itemizing** (Exception 5): Schedule A line 17b = Form 4684 line 15, line 17c = the standard
   deduction from step 5, line 17z = 17b + 17c, and that is line 12e; nothing else on Schedule A (2025 Instructions for Schedule A,
   p. 11, for the layout of the then line 16; 2026 Schedule A line 17c and `i1040gi.pdf` p. 37 for the 2026 lines).
9. Enter the chosen amount on line 12e.

## 7. Special cases and elections

| Case | Rule | Source |
|---|---|---|
| Spouse itemizes on a separate return | Standard deduction $0; in effect both spouses itemize | `i1040gi.pdf` p. 37 |
| Dual-status alien | $0, unless joint with the worldwide-income election | `i1040gi.pdf` p. 36-37 |
| Spouse died in 2026 before 65 | Don't check the spouse's age box | `i1040gi.pdf` p. 36 |
| Filer died in 2026 | See Pub. 501 (not in the sources): 65 only if 65 at death | `i1040gi.pdf` p. 36 |
| Net qualified disaster loss, not itemizing | Standard deduction + loss via Schedule A 17b / 17c | `i1040gi.pdf` p. 7, p. 37 |
| Excluded territory income (Puerto Rico / American Samoa) | Standard and itemized deductions allocated (Pub. 570) | `lines_2026/9.md`, `lines_2026/11a.md` |
| Section 962 election with a section 250 deduction | Not on line 12e | `i1040gi.pdf` p. 37 |
| Itemize although smaller | Check Schedule A line 19 | `f1040sa.pdf` p. 2 |

## 8. Married filing jointly / separately

- Joint: one standard deduction for the couple; both spouses' boxes on lines 12a and 12d count.
- Separate: each spouse's own standard deduction; if one itemizes, the other's standard deduction is $0 (line 12b). Spouse boxes on
  line 12d only under the no-income / not-filing / not-a-dependent test. Each separate Schedule A has only that spouse's expenses
  (community-property states: Pub. 555, not in the sources).
- Head of household: no spouse boxes, even if married and living apart.

## 9. Forms to attach or keep

- **Schedule A** when itemizing, and when claiming the standard deduction with a net qualified disaster loss.
- **Form 4684** with a casualty or theft loss or a net qualified disaster loss.
- **Form 8283** when noncash gifts deducted are more than $500 (`lines_2026/forms/8283.md`).
- **Form 4952** when required for investment interest (Schedule A line 9).
- Kept, not filed: the Standard Deduction Worksheet for Dependents ("Keep for Your Records", `i1040gi.pdf` p. 38), the eye doctor's
  statement for blindness.

## 10. Where the amount goes next

| Reader | Use | Source |
|---|---|---|
| Line 14 | 12e + 12f + 13a + 13b | `f1040.pdf` p. 2 |
| Line 12f | Only when the standard deduction is taken | `i1040gi.pdf` p. 37 |
| Form 8995 line 11 / 8995-A | Taxable income before the QBI deduction = line 11a - 12e - 12f - 13a | `i8995.pdf` p. 5 (`lines_2026/11a.md` §10) |
| Schedule A line 18 | Uses line 11b - 13a - 13b (the 13b amount is figured first) | `f1040sa.pdf` p. 2 |
| Form 6251 line 2a | Standard deduction added back when not itemizing; Schedule A taxes otherwise | Form 6251 (line 17 step) |
| Form 8615 line 2 | The child's deduction ($2,700 or the itemized deductions directly connected to the unearned income) | `i8615.pdf` (line 16 step) |

## 11. Worked examples

**A. Age and blindness.** Pat and Lee Sample (000-00-0050 / 000-00-0051), married filing jointly. Pat was born March 10, 1960 (born
before January 2, 1962); Lee was born 1965 and is blind. Line 12d: 2 boxes. Chart: **$35,500** (= 32,200 + 2 x 1,650).

**B. Dependent.** Jordan Sample (000-00-0060), single, age 17, claimed by the parents, W-2 wages $3,200. Line 12a checked. Worksheet:
line 2 = 3,200 + 450 = 3,650; line 3 = 16,100; line 4a = **$3,650**. With wages of $500 instead: line 2 = $1,350, so **$1,350**.

**C. Itemized.** Robin Sample (000-00-0070), single, line 11b $120,000. Schedule A: medical $10,000 - 7.5% x 120,000 = $1,000 (line 4);
state income tax $7,000 + real estate tax $5,000 = $12,000 (lines 5d, 5e, 7); Form 1098 mortgage interest $9,000 (lines 8a, 8e, 10);
cash gifts $3,000, 0.5% floor $600 -> $2,400 (line 13, assuming the 2026 worksheet applies the floor to the year's gifts). Line 11b -
13a - 13b = $120,000, not more than $384,350 -> line 18 "No" = 1,000 + 12,000 + 9,000 + 2,400 = **$24,400**, more than $16,100 ->
line 12e **$24,400**.

**D. Limit on itemized deductions.** Sam and Alex Sample (000-00-0080 / 000-00-0081), joint, line 11b $1,000,000, no 13a / 13b.
State income tax $60,000 -> line 5e $10,000 (40,400 - 30% x (1,000,000 - 505,000) is below the floor). Mortgage interest $23,000.
Lines 4-17z = $33,000. Line 11b - 13a - 13b is more than $384,350 -> worksheet: 2/37 x smaller of 33,000 or (1,000,000 - 768,700)
= $1,784 (statute as coded; the 2026 worksheet is not yet published). Line 18 = $31,216 - **less than the $32,200 standard
deduction**, so the standard deduction ($32,200) gives the lower tax.

**E. Disaster loss with the standard deduction.** Casey Sample (000-00-0090), single, not itemizing, Form 4684 line 15 net qualified
disaster loss $6,000. Schedule A line 17b $6,000, 17c $16,100, 17z $22,100 -> line 12e **$22,100**.

## 12. 2026 amounts used

| Amount | Value | Source |
|---|---|---|
| Standard deduction | $16,100 single / separate; $32,200 joint / surviving spouse; $24,150 head of household | `f1040.pdf` p. 2; `i1040gi.pdf` p. 6 |
| Additional amount a box | $2,050 single / head of household; $1,650 others | `i1040gi.pdf` p. 38 |
| Age date | Born before January 2, 1962 | `f1040.pdf` p. 2; `i1040gi.pdf` p. 36 |
| Dependent worksheet | $900 test, $450 added, $1,350 minimum | `i1040gi.pdf` p. 38 |
| Limit on itemized deductions | Screening amount $384,350 (line 11b - 13a - 13b) | `f1040sa.pdf` p. 2; `i1040gi.pdf` p. 7 |

## 13. IRS sources

| Document | Pages | Used for |
|---|---|---|
| Form 1040 (2026) (`f1040.pdf`), IRS final | 2 | Lines 11b-12f, margin amounts |
| `i1040gi.pdf` (2026 draft) | 6, 7, 36, 37, 38 | What's New; lines 12a-12f; worksheet and chart |
| Schedule A (2026) (`f1040sa.pdf`), IRS draft | 1, 2 | Lines 17b / 17c / 17z, 18, 19 |
| Instructions for Schedule A (2025 edition) | 11 | Increased standard deduction reporting (2025 line 16 layout) |
