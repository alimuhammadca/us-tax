# Archer MSA / LTC (Form 8853)

- Tab: taxpayer | Section: Incomes | Form id: `msa-ltc-taxpayer`
- Component: `C:/us-tax/us-tax-ui/src/app/forms/form-msa-ltc.component.ts:126`
- Spouse copy: `msa-ltc-spouse` - Same component with 'your spouse' wording. Default screenshot seen: identical layout. The Archer MSA card asks for 'The other spouse's family plan deductible, if any' on both copies.
- Purpose: Tell us about an Archer or Medicare Advantage medical savings account, or long-term care insurance that paid you by the day, so we can work out what is deductible and what is taxed.
- Who needs it: Very rare. Archer MSAs have not been opened since 2007; Medicare Advantage MSAs are a small niche; long-term care policies that pay a fixed daily amount (or early life-insurance payouts) are occasional among the elderly and their families. Well under 1 in 500 returns (estimate).
- Proposed name: **Medical savings accounts and long-term care** - Only for an Archer or Medicare Advantage medical savings account, or long-term care insurance that paid a set amount per day.
- Placement: move to Deductions / health (next to HSA) and split by product: the long-term care part is income, the Archer part is a deduction. At minimum hide it unless a statement or scenario calls for it.

## Scores (1 poor - 5 good)

| Area | Score | Why |
|---|---|---|
| layout | 3 | Gate is in the first window; cards are tidy; but full 993 px width, three 298 px columns with ragged 1- and 2-line labels, and four cards opened by one click. |
| language | 2 | Sidebar name is two abbreviations and a form number; the gate is 35 words; labels such as 'Limit figured month by month - optional', 'Share of the tax-free limit', 'eligible individual', 'per diem' need the form instructions. |
| sections | 2 | The four cards map to the form's sections, but three unrelated products share one page and one gate, and the first insured is fields in a card while further insured are cards in that card. |
| flow | 2 | Within each card the order follows Form 8853. But contributions and withdrawals of the same account are two cards, and the question that decides everything (which product?) is never asked. |
| speed | 2 | Statements are listed and Form 1099-LTC fills the insured (good). A person with only a long-term care policy still scrolls past 16 Archer / Medicare boxes. |
| relevance | 2 | One Yes shows all four cards; the app has the statements (Form 1099-SA box 5 says Archer or MA MSA; Form 1099-LTC; W-2 code R) that tell which apply, and it sits in every user's list. |
| consistency | 3 | Shared list-driven kit; same deviations from the standard as its siblings; SSN box has the show/hide eye (good). |

## Today

The second item in every user's Incomes list. One gate of 35 words covers three unrelated things: "Did you have an Archer MSA or Medicare Advantage MSA with money going in or out in 2026, or get long-term care or accelerated death benefits paid by the day or period? *". Yes opens four cards at once - 'Archer MSA', 'Archer MSA withdrawals and excess', 'Medicare Advantage MSA', 'Long-term care and accelerated death benefits' - whichever of the three the person has. About 30 controls in three 298 px columns, 3,001 px tall with one extra insured.

| Section | Opens when | Questions | Remark |
|---|---|---|---|
| Archer MSA and long-term care | always | 1 | Gate; a note below points to Income adjustments and HSA. If a Form 1099-SA / 1099-LTC / W-2 code R is on file it says '... is entered - answer Yes.' but does not answer. |
| Archer MSA | gate = Yes | 7 | Coverage, deductible, contributions, pay, eligibility; 2 conditional. |
| Archer MSA withdrawals and excess | gate = Yes | 6 | 1 conditional. |
| Medicare Advantage MSA | gate = Yes | 3 | 3 conditional. |
| Long-term care and accelerated death benefits | gate = Yes | 6 | Per insured; 'Another insured or care period' repeat cards with the same 6-10 fields. |

Counts: sections 5, questions default 1, questions all open 35, help icons 36, notes 2, words all open 470, height default px 856, height expanded px 3001, first question y px 404

## Findings

- **[High / relevance / effort S]** One Yes opens four cards (Archer MSA, Archer MSA withdrawals and excess, Medicare Advantage MSA, Long-term care and accelerated death benefits) whichever product the person has.
  - Evidence: msa-ltc-taxpayer.expanded tiles 01-02; component template *ngFor sections
  - Recommendation: Replace the gate with 'Which of these did you have in 2026?' (three plain ticks) and open only the ticked part; pre-tick from the statements on file. (S5,S6,S7)
- **[High / language / effort S]** Gate (35 words): 'Did you have an Archer MSA or Medicare Advantage MSA with money going in or out in 2026, or get long-term care or accelerated death benefits paid by the day or period? *'.
  - Evidence: msa-ltc-taxpayer.default.png
  - Recommendation: Three short ticks, each with a one-line gloss: 'An Archer medical savings account (an older account, opened before 2008)'; 'A Medicare Advantage medical savings account'; 'Long-term care insurance, or life insurance paid early, that paid a set amount per day'. (S14,S20)
- **[High / relevance / effort M]** The item 'Archer MSA / LTC (Form 8853)' is the second link in every user's Incomes list (alphabetical), above Employment and Interest.
  - Evidence: all default screenshots (sidebar); shell.component.ts:1033
  - Recommendation: List it only when a Form 1099-SA with the Archer or Medicare Advantage box, a Form 1099-LTC, a Form W-2 box 12 code R, or last year's form is on file, or the scenario was ticked; otherwise reachable from 'Other / less common' on the HSA screen. (S7)
- **[Medium / prefill / effort S]** When a statement is on file the gate stays blank and a blue italic line says 'Your Form 1099-LTC ... is entered - answer Yes.'
  - Evidence: component template auto-answer-note
  - Recommendation: Answer it: 'We found your Form 1099-LTC from <payer>, so this applies - change'. (S5,S9)
- **[Medium / sections / effort S]** An Archer MSA is split into 'Archer MSA' (money in) and 'Archer MSA withdrawals and excess' (money out) as two equal cards with two Clear buttons; a person with only withdrawals sees the contribution card first.
  - Evidence: tile 01; component SECTIONS
  - Recommendation: One card 'Your Archer account' with two sub-groups, each behind 'Did money go in in 2026?' / 'Did money come out in 2026?' (pre-answered from W-2 code R and Form 1099-SA). (S6,S10)
- **[Medium / language / effort S]** 'Were you an eligible individual on the first day of every month of 2026?', 'Limit figured month by month - optional', 'Employer contributions - only to correct the Form W-2 amount', 'Rolled over within 60 days, or excess taken out'.
  - Evidence: tile 01; component :76-99
  - Recommendation: See label_rewrites; move 'limit figured month by month' and corrections of the Form W-2 amount to less common. (S6,S14,S20)
- **[Medium / language / effort S]** Long-term care card: 'Did anyone else receive per diem payments or accelerated death benefits for this insured?' / 'Share of the tax-free limit' / 'Per diem payments from qualified contracts' / 'Accelerated death benefits while chronically ill'.
  - Evidence: tile 02; component :63-74
  - Recommendation: Plain wording ('paid a set amount per day'), with the Form 1099-LTC box named in muted text after the label ('box 1'). (S14,S20)
- **[Medium / sections / effort M]** The first insured person's fields sit directly in the section card; further people are white cards under an upper-case heading 'ANOTHER INSURED OR CARE PERIOD' inside that card, titled 'Insured or period 2'.
  - Evidence: tile 02
  - Recommendation: Every insured person is one item of the same list ('Insured person 1 - <name>'), Add at the bottom. (S10,S12)
- **[Medium / speed / effort M]** No result line: after typing daily payments, days and costs the user cannot see how much is tax-free and how much is taxed; same for the Archer deduction.
  - Evidence: component (no computed note); tiles
  - Recommendation: Show 'Tax-free: $X - Taxable: $Y' per insured person and 'Deduction: $X' for the Archer account. (S13)
- **[Medium / layout / effort M]** Three 298 px columns across 943 px; 'Employer contributions - only to correct the Form W-2 amount' and other 2-line labels push their boxes lower than neighbours; yes/no questions break the grid to full width between rows of boxes.
  - Evidence: tile 01-02
  - Recommendation: Single reading column; 160 px money boxes; label above. (S2,S15)
- **[Low / validation / effort S]** The yes/no gate has a note under it about a different form: 'The Archer MSA deduction figured here replaces an amount typed on Income adjustments. A health savings account goes on HSA.' - shown before the user said anything.
  - Evidence: tile 01
  - Recommendation: Show the HSA pointer as the 'none of these' route of the tick list ('Looking for a health savings account (HSA)? It is on another screen'); drop the first sentence by removing the duplicate box on Income adjustments. (S8,S21)
- **[Medium / language / effort S]** Page title 'Archer MSA / LTC (E2E)' and section 'Archer MSA and long-term care'; 'LTC' is never spelled out in the sidebar.
  - Evidence: msa-ltc-taxpayer.default.png
  - Recommendation: Title 'Medical savings accounts and long-term care insurance'. (S1,S20)
- **[Low / defect / effort S]** Stored field names with fixed years are still in use for questions that now say 2025 / 2026: maMsaHeldOn20241231, maMsaValue20241231, maMsaHdhpDeductibleJan2025 (labels use PRIOR_TAX_YEAR / TAX_YEAR).
  - Evidence: component :48-51, :102-105
  - Recommendation: Rename when the fields are next touched (see findings/field_names.md); no user impact today.

## Proposed form

1. **Which of these did you have in 2026?** - shown when: always (pre-ticked from statements, with the statement named)
   - An Archer medical savings account (opened before 2008)
   - A Medicare Advantage medical savings account
   - Long-term care insurance, or life insurance paid early, that paid a set amount per day
   - None of these
   - _'None' closes the form. Link: 'Health savings account (HSA) is on another screen'._
2. **Your Archer account** - shown when: Archer ticked
   - Did you or your employer put money in for 2026? > who the plan covered; the plan's yearly deductible; money you put in; your pay from that employer; covered all 12 months? > months covered
   - Did you take money out in 2026? (Form 1099-SA listed) > how much paid medical bills; put into another account within 60 days; any non-medical money taken out after death, disability or 65?
   - _Result: 'Deduction $X - Taxable $Y - Penalty $Z'._
3. **Your Medicare Advantage account** - shown when: Medicare Advantage ticked
   - How much of the money taken out paid the account owner's medical bills?
   - Was any non-medical money taken out after the owner died or became disabled? > how much
   - Did you have the account on December 31, 2025? > its value then; the plan's deductible on January 1, 2026
4. **Long-term care payments** - shown when: long-term care ticked
   - Per insured person (item cards): name; Social Security number; was the person terminally ill?; daily-rate payments (box 1); life insurance paid early (box 2); days of care covered; cost of the care; amounts paid back by insurance or Medicare; did another person also get payments for this person? > your agreed share
   - _Filled from Form 1099-LTC. Result per person: 'Tax-free $X - Taxable $Y'. Add another insured person or care period._
5. **Less common** - shown when: closed disclosure inside the Archer part
   - Too much put in: amount taken back by the due date; excess from earlier years still in the account; account value on December 31, 2026
   - Your own month-by-month limit
   - Correct the employer amount shown on Form W-2
   - Your spouse's family plan deductible

## Label rewrites

| Current | Proposed | Why |
|---|---|---|
| Archer MSA / LTC (Form 8853) | Medical savings accounts and long-term care insurance | No abbreviations. |
| Your high-deductible health plan (HDHP) coverage: Self-only / Family | Who did your high-deductible health plan cover? - Only me / My family | Question form. |
| Own contributions for 2026 | Money you put into the account for 2026 | Plain. |
| Pay (or self-employment earnings) from the business with the plan | Your pay in 2026 from the employer (or your own business) that provides the health plan | Says whose pay. |
| Were you an eligible individual on the first day of every month of 2026? | Did you have the high-deductible plan (and no other health cover) for all 12 months of 2026? | Explains 'eligible individual'; details in help. |
| Limit figured month by month - optional | (less common) Your own month-by-month limit, if you worked it out | Rare override. |
| Withdrawals used for medical costs | How much of the money you took out paid medical bills not covered by insurance? | Question; 'unreimbursed' kept in meaning. |
| Rolled over within 60 days, or excess taken out | Money you took out and put into another medical savings account within 60 days, or took out to fix an over-contribution | Two things named. |
| Was any of the money not used for medical costs paid out after the account holder died, became disabled or turned 65? | Was any of the non-medical money taken out after the account owner died, became disabled or turned 65? (no 20% penalty then) | Says why it is asked. |
| Did anyone else receive per diem payments or accelerated death benefits for this insured? | Did another person also get daily payments for the same insured person? | Plain. |
| Share of the tax-free limit | Your agreed share of the yearly tax-free amount | Clearer. |
| Per diem payments from qualified contracts | Daily-rate payments from long-term care insurance (Form 1099-LTC box 1) | Names the box. |
| Accelerated death benefits while chronically ill | Life insurance paid early because the insured was chronically ill (Form 1099-LTC box 2) | Plain. |
| Days in the care period | Number of days of care these payments covered | Plain. |

## Notes and help

| Current | Action | Proposed |
|---|---|---|
| Tell us about your Archer medical savings account or Medicare Advantage MSA, and about long-term care insurance or accelerated death benefits paid by the day or period. We figure the deduction, what is taxable and any extra tax, and fill in Form 8853 (Archer MSAs and Long-Term Care Insurance Contracts). | shorten | For an Archer or Medicare Advantage medical savings account, or long-term care insurance that paid you by the day. We work out what is deductible and what is taxed. |
| The Archer MSA deduction figured here replaces an amount typed on Income adjustments. A health savings account goes on HSA. | shorten | Looking for a health savings account (HSA)? It has its own screen. |
| Your Form 1099-LTC with "reimbursed amount" checked shows $X; it is used if the reimbursements are left blank. If anything else paid back the same care (for example Medicare, or an insurer paying the facility directly), enter the full total instead. | shorten | We will use $X from your Form 1099-LTC unless you enter a higher total (include what Medicare or other insurers paid). |
| Filled in from your Form 1099-LTC: <fields>. Change anything that's wrong. | keep |  |

## Hide when not relevant

| What | Hide when | The app already knows from |
|---|---|---|
| Whole form (sidebar item) | No Form 1099-SA with the Archer / Medicare Advantage box, no Form 1099-LTC, no Form W-2 box 12 code R, nothing last year and scenario not ticked | statements (utils/msa-ltc-screen.ts already lists them); prior-year form; tax-scenarios-select |
| Archer cards | Archer not ticked | tick on this form; Form 1099-SA box 5; W-2 code R |
| Medicare Advantage card | Not ticked; person not on Medicare (under 65 and no disability) could soft-hide | tick; Form 1099-SA box 5; Identification date of birth |
| Long-term care card | Not ticked | tick; Form 1099-LTC on file |
| The other spouse's family plan deductible | Not married filing jointly / separately, or coverage is self-only (already so) | filing-status; this form |
| Excess-contribution fields | Until asked for under less common | this form |

## Ask once

| Question | Also asked on | Should live on |
|---|---|---|
| Archer MSA deduction amount | Income adjustments (a typed Archer MSA amount that this form replaces) | This form; remove the typed box there or show the result read-only |
| Employer contributions to the Archer MSA | Form W-2 box 12 code R (statement) | The statement; correction only under less common |
| Withdrawals (gross distribution) | Form 1099-SA statement | The statement |
| Insured's name, SSN, terminally ill / chronically ill, per-diem vs reimbursed | Form 1099-LTC statement (already filled from it) | The statement |

## Fill in for the user

| Field | From | How shown |
|---|---|---|
| Which product applies | Form 1099-SA box 5, Form 1099-LTC, Form W-2 code R | Pre-ticked with the statement named |
| Employer contributions | Form W-2 box 12 code R | Read-only line 'from your Form W-2' |
| Insured person, payments, terminally ill | Form 1099-LTC (already done) | Filled, with 'from Form 1099-LTC - change' |
| Medicare Advantage account value on December 31, 2025 | Form 5498-SA for 2025 / last year's entry | Amount with source |

## Input speed

- Typical user: An adult child reporting a parent's (or their own) long-term care policy that paid a daily amount, with one Form 1099-LTC (estimate)
- Today: 1 gate click, scroll past 3 cards (about 2 screens, 16 boxes that do not apply), then 3-4 amounts and 2 yes/no (estimate)
- After: 0-1 clicks (pre-ticked), 3-4 amounts, 2 yes/no on one screen (estimate)
- Biggest saving: Not seeing the Archer and Medicare Advantage cards at all.

## Quick wins

- Replace the gate with three ticks and open only the ticked part.
- Answer the gate from statements instead of telling the user to answer Yes.
- Rename the sidebar item and the page (no 'LTC').
- Move excess-contribution and override boxes to a closed 'less common' block.

## Bigger changes

- Hide the form from the default list.
- Merge the two Archer cards; one list pattern for insured persons.
- Result lines for deduction / tax-free / taxable.
- Remove the duplicate Archer MSA box on Income adjustments.

## Questions for the owner

- Should the long-term care part move next to 'Other incomes' (it starts from Form 1099-LTC) and the Archer / Medicare Advantage part next to HSA, instead of one screen named after the form?
- May this form be hidden unless a statement, last year's data or a scenario points to it?

## Possible defects

- With a statement on file the gate is not answered; it only tells the user 'answer Yes' (component template) - a missed auto-answer rather than a bug.
- Year-stamped stored keys (maMsaHeldOn20241231 ...) hold 2025 / 2026 facts.

## Suggestions for the standard

- S5 should allow a 'which of these?' tick list when one form covers several unrelated things, and say such forms should preferably be split.
- Add: when the app can answer a gate from a statement it must answer it, not instruct the user.

## Tax wording to verify

- 'Covered all 12 months' simplifies 'eligible individual on the first day of each month' (HDHP coverage, no other disqualifying coverage, not on Medicare, small employer or self-employed) - help must carry the conditions.
- The 20% additional tax on Archer withdrawals and the 50% on Medicare Advantage withdrawals are 'additional taxes'; if called penalties on screen, keep the IRS term in help.
- Per-diem limit is per insured and shared among all payees; 'your agreed share' must stay tied to that limit.
- Reimbursement-type long-term care payments are not reported on this form; the tick wording 'paid a set amount per day' must not pull them in.

## Not checked

- Statement lists and the Form 1099-LTC fill notes: from code, not seen (no such statements in the test account).
- Help texts in data/msa-ltc-help.ts not read one by one.
- Tile 03 (rest of the extra insured card and the footer) spot-checked only.
- yamls/8853-msa-ltc-taxpayer.yaml not compared field by field.

