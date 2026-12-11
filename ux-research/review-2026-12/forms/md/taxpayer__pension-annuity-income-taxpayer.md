# Pension withdrawals

- Tab: taxpayer | Section: Incomes | Form id: `pension-annuity-income-taxpayer`
- Component: `us-tax-ui/src/app/forms/form-pension-annuity-income-taxpayer.component.ts:138`
- Spouse copy: `pension-annuity-income-spouse` - A separate 2,824-line file that has drifted: gate reads 'Did your spouse receive any pension or annuity payments this year?' (head: 'during 2026'), a different intro sentence, totals labelled 'Line 5b - projected taxable contribution' and 'Final amount on Form 1040 is the taxpayer + spouse combined total' (uses the word 'taxpayer'). Same 17 steps. Should be one component.
- Purpose: Tell us about money you received from a pension, 401(k), 403(b) or annuity in 2026 so we can work out how much of it is taxed.
- Who needs it: Retirees and anyone who took money out of a workplace plan - common (about 1 return in 5). Most need nothing beyond their Form 1099-R; the cost-basis, General Rule, safety-officer and penalty parts are rare.
- Proposed name: **Pensions, 401(k) and annuities** - Money you took out of a workplace retirement plan or an annuity in 2026.
- Placement: stay in Incomes, renamed; merge the spouse file into the same component; take over the disability-pension and safety-officer questions from Other earned income.

## Scores (1 poor - 5 good)

| Area | Score | Why |
|---|---|---|
| layout | 2 | Sixteen full-width boxes each holding one Yes/No; hints sit between label and box so boxes in a row do not line up; one radio row overlaps the next column; first question at 423 px under two intro paragraphs. |
| language | 3 | Friendlier than most screens (explains rollovers, cost basis) but wordy - 19 notes, 4,749 characters - and it still shows 'Line 5c', 'exclusion ratio', 'General Rule', 'Exception number (01-24 ...)' and 'Was you a public-safety employee'. |
| sections | 2 | One question per card (S10 forbids); the follow-up 'Rollover amounts' is separated from 'Rollovers' by an unrelated card; cost-basis topics spread over 3-4 cards. |
| flow | 2 | Wizard order kept: statement housekeeping and rare disability/railroad questions first; the penalty question, which the Form 1099-R code and the date of birth usually answer, last. |
| speed | 2 | A retiree with one fully taxable Form 1099-R must answer 8 Yes/No questions and read ~700 words to say nothing new. |
| relevance | 2 | Railroad, disability-before-retirement, special notes and early-withdrawal questions go to everyone; the app has the Form 1099-R codes, box 2b and the date of birth. |
| consistency | 2 | Hand-built: own totals bar, 'upload-warning', 'preview-banner-blocker', native date inputs showing 'yyyy-mm-dd', black hint text in one field, a separate drifted spouse file. |

## Today

A former step-by-step wizard laid out as one page: each old step is its own boxed section with a Clear button, revealed in a fixed order. After Yes the user passes, in turn, 'Your pension statements', 'Railroad Retirement statements', 'Disability payments before retirement age', 'Rollovers', 'Taxable amount not determined', 'Special notes on your pension income', 'Less common situations' (three long tick boxes), 'Early pension withdrawals' and, at 73+, 'Required minimum distribution'. Almost every section carries a pale-grey paragraph above its question, so the page is about 1,900 words. Fully open it is 16 boxes and 5,842 px (7.2 windows). Two red 'required' banners appear the moment Yes is clicked on rollovers / special notes.

| Section | Opens when | Questions | Remark |
|---|---|---|---|
| Pension withdrawals | always | 1 | gate, with an intro paragraph that repeats the page subtitle |
| Your pension statements | gate Yes | 1 | asks 'Did you receive a pension statement ...?' even though the app counts Forms 1099-R on file; Yes shows an amber 'Upload your pension statement under Statements (link above)' |
| Railroad Retirement statements | gate Yes | 1 | shown to every pension user |
| Disability payments before retirement age | gate Yes | 1 | same topic as Other earned income section 1 |
| Confirm your wages entry | disability = Yes | 1 | 'Yes, confirmed / Not yet' - a confirmation, not data |
| Rollovers | gate Yes | 1 |  |
| Taxable amount not determined | gate Yes | 1 | readable from Form 1099-R box 2b |
| Rollover amounts | rollover = Yes | 3 | appears two sections below its own Yes; red banner at once |
| Special notes on your pension income | gate Yes | 3 | write-in text for line 5c; 'Most people answer No' |
| Less common situations | gate Yes | 3 | three tick boxes of 30-40 words each |
| Health insurance paid from your pension | tick box 1 | 3 | retired public safety officer; duplicated on Other earned income |
| When your pension started | tick box 2 | 4 | one/more-than-one pensions; per-pension cards with up to 17 fields |
| Your cost basis in the pension | tick box 2, one pension | 3 |  |
| General Rule (older or nonqualified annuities) | tick box 3 | 10 | actuarial inputs |
| Early pension withdrawals | gate Yes | 1 | asked whatever the person's age |
| Early withdrawal penalty | early = Yes | 7 | 'Exception number (01-24, or 99 if more than one) or a brief reason' |
| Required minimum distribution | age 73+ or an inherited-plan Form 1099-R | 6 | from code, not seen (test person born 1990) |

Counts: sections 16, questions default 1, questions all open 37, help icons 31, notes 19, words all open 1900, height default px 856, height expanded px 5842, first question y px 423

## Findings

- **[High / sections / effort M]** Sixteen boxed sections, nine of which hold exactly one Yes/No and a Clear button ('Rollovers', 'Taxable amount not determined', 'Disability payments before retirement age', 'Confirm your wages entry', 'Early pension withdrawals' ...).
  - Evidence: screens/incomes/pension-annuity-income-taxpayer.expanded.png (16 cards, gaps 48 px); data/metrics sections[]
  - Recommendation: Regroup into 4 sections: Your statements / Rollovers and after-tax money / Early withdrawal or missed minimum / Less common. One-question cards become plain questions. (S10)
- **[High / relevance / effort M]** 'Did you receive a pension statement from any retirement plan that is not an IRA?' and 'Did you receive a Railroad Retirement Board annuity statement?' are asked although the same card lists the uploaded Forms 1099-R with payer and amount; answering Yes with none on file only produces 'Upload your pension statement under Statements (link above); it is read from there.'
  - Evidence: screens/incomes/pension-annuity-income-taxpayer.expanded.png y=600-1190; us-tax-ui/src/app/forms/form-pension-annuity-income-taxpayer.component.ts upload-check-1099r / upload-check-rrb
  - Recommendation: Replace both cards with one 'Your statements' list (what is on file, 'Add a Form 1099-R', 'Add a Form RRB-1099-R'). No question. Railroad line only as a link. (S5 S8 S9)
- **[High / relevance / effort M]** 'Did any of your pension payments come from a disability plan before you reached your employer's minimum retirement age?' goes to every pension user; Form 1099-R box 7 code 3 already tells the app, and Other earned income asks the same per statement.
  - Evidence: screens/incomes/pension-annuity-income-taxpayer.expanded.png y=1275-1400; other-earned-income section 1
  - Recommendation: Ask only when a Form 1099-R has code 3, in one place (see ask_once). Drop the 'Confirm your wages entry' card: the app moves the amount itself. (S7 S8)
- **[High / flow / effort S]** 'Rollover amounts' opens two cards below the 'Rollovers' Yes (after 'Taxable amount not determined'), and immediately shows a red banner: 'Rollover amount is required. Without a dollar amount, the rollover disclosure on Line 5c is unsupported and the IRS will flag the apparent unaccounted-for portion.'
  - Evidence: screens/incomes/pension-annuity-income-taxpayer.expanded.png y=1700-2400
  - Recommendation: Put the amount directly under the Yes; show the required message only on Save or on leaving the box empty; reword to 'Enter how much you rolled over.' (S11 S23 S20)
- **[High / prefill / effort M]** Rollover total, Roth part and 'After-tax contributions you already paid tax on (total from all statements)' are typed although Form 1099-R code G/H, box 2a = 0 and box 5 carry them; the note itself says 'Your uploaded statements show N direct rollover(s)'.
  - Evidence: us-tax-ui/src/app/forms/form-pension-annuity-income-taxpayer.component.ts rollover-amounts; codeGCount getter :1953
  - Recommendation: Fill from the statements and show 'From your Form 1099-R (Fidelity): $40,000 rolled over - change'. Ask only for a 60-day rollover the statement cannot show. (S9 S26)
- **[Medium / language / effort S]** 'Special notes on your pension income': 'Has your tax professional or a specific IRS instruction told you to add a special note next to your pension income?' with fields 'Note text' and 'Amount associated with this note (if any)', and a second red banner 'Either note text or an amount is required.'
  - Evidence: screens/incomes/pension-annuity-income-taxpayer.expanded.png y=2530-2900
  - Recommendation: Move into 'Less common' as 'A special word must be printed next to line 5c'; a self-filer has no tax professional. (S6 S20)
- **[High / language / effort S]** 'Less common situations' options are 30-40 word first-person paragraphs: 'Pension started before July 1986 (older calculation method) - My pension began before mid-1986 and uses an older IRS-approved method - not the cost-basis method above - to determine the tax-free portion of each payment.' The section it opens says the General Rule covers pensions 'that began before November 19, 1996' and commercial annuities - the two dates disagree.
  - Evidence: screens/incomes/pension-annuity-income-taxpayer.expanded.png y=2950-3250 and y=4385-4500
  - Recommendation: Short option + one-line hint: 'I paid into this pension with money that was already taxed' / 'I am a retired police officer, firefighter or emergency responder and my pension pays my health insurance' / 'It is an annuity I bought myself, or a pension that started before November 19, 1996'. Make the date consistent. (S20 S21)
- **[High / layout / effort S]** In 'General Rule' the radio row 'Monthly / Quarterly / Twice a year / Once a year' does not fit its 304 px column: 'Twice a year' wraps to three lines and 'Once' is drawn on top of the next column's label 'Amount guaranteed to a beneficiary or the estate (refund feature), if any'. The survivor radios in 'When your pension started' wrap to 'No - single life' on three lines.
  - Evidence: screens/incomes/pension-annuity-income-taxpayer.expanded.png y=4760-4830 and y=4170-4240 (tile pension...expanded.03 / .02)
  - Recommendation: Give choice rows the full column, or use a select; never put a 3-4 option radio row in a one-third column. (S15 S17)
- **[Medium / layout / effort S]** Field hints sit between the label and the box ('Enter the number of MONTHS this year the payments were for - 12 for a full year ...'), so three boxes in one row start at three different heights; one hint is black 13 px text while its neighbours are grey.
  - Evidence: screens/incomes/pension-annuity-income-taxpayer.expanded.png y=1920-2110 and y=4200-4350; data/metrics notes cls 'small' rgb(0,0,0)
  - Recommendation: Hint under the box, max two lines, one colour; longer text to help. (S19 S21 S22)
- **[Medium / accessibility / effort S]** Section intros are rgb(148,163,184) on white (about 2.6:1) - eleven paragraphs; date fields are native browser inputs showing 'yyyy-mm-dd' (the standard is MM/DD/YYYY and the shared date control exists).
  - Evidence: data/metrics notes[] colors; screens/incomes/pension-annuity-income-taxpayer.expanded.png y=4230
  - Recommendation: Use the shared date control; darken notes. (S22 S15 S16)
- **[High / relevance / effort M]** 'Early pension withdrawals' asks every user whether payments came before age 59 1/2; the date of birth is on Identification and the code is in Form 1099-R box 7 (the app already counts code-1 statements).
  - Evidence: us-tax-ui/src/app/forms/form-pension-annuity-income-taxpayer.component.ts early-distribution; earlyDistributionNoExceptionCount
  - Recommendation: Skip for anyone 59 1/2 or older for the whole year with no code 1/J/S statement; otherwise state what the statement shows and ask only for an exception. (S5 S7)
- **[High / language / effort M]** Penalty exceptions are entered as 'Exception number (01-24, or 99 if more than one) or a brief reason' with follow-ups keyed to numbers ('half the account (exception 22) the account minus $1,000 (exception 23) or 10% of the account (exception 24)').
  - Evidence: us-tax-ui/src/app/forms/form-pension-annuity-income-taxpayer.component.ts:1300-1345
  - Recommendation: A plain list: 'I left that job in or after the year I turned 55', 'I am permanently disabled', 'Birth or adoption of a child' ...; the app stores the number. (S14 S20 S26)
- **[Low / defect / effort S]** Grammar: 'Was you a public-safety employee or private-sector firefighter?'
  - Evidence: us-tax-ui/src/app/forms/form-pension-annuity-income-taxpayer.component.ts (exception01PublicSafety label)
  - Recommendation: 'Were you a public-safety employee or a private-sector firefighter?' (S20)
- **[Low / other / effort S]** Running totals bar ('Line 5a - gross distributed', 'Your subtractions', 'Line 5b - projected taxable', 'Line 5c disclosures projected') is the right idea but speaks in line numbers and did not show in the capture (no statements).
  - Evidence: us-tax-ui/src/app/forms/form-pension-annuity-income-taxpayer.component.ts:150-190 (from code, not seen)
  - Recommendation: Keep as 'From your statements: $X received, $Y taxed so far'. (S13 S20)
- **[Low / consistency / effort S]** Asks 'Your age when your first payment was due' next to the date (filled from the date of birth but editable), and the starting date twice (Simplified Method card and General Rule card bind the same field).
  - Evidence: us-tax-ui/src/app/forms/form-pension-annuity-income-taxpayer.component.ts simplified-method-dates / general-rule
  - Recommendation: Show the age as a worked-out fact; ask the date once. (S8 S26)
- **[Medium / validation / effort M]** Blocking conditions are shown as red banners inside the form at the first click, and 'Until the gross amount, the cost, the payments and the age are filled in, this pension is counted as fully taxable.' is amber.
  - Evidence: screens/incomes/pension-annuity-income-taxpayer.expanded.png y=1790, 2780
  - Recommendation: One message style; show on Save / blur, in the after-save list. (S23 S24)

## Proposed form

1. **Your statements** - shown when: always
   - (no Form 1099-R on file) Did you get money from a pension, 401(k), 403(b) or annuity in 2026?
   - List of Forms 1099-R / RRB-1099-R on file: payer, amount received, taxable amount, what the code means in words
   - Add a Form 1099-R - Add a Railroad Retirement statement
   - _With a statement on file the gate is skipped: 'We found 2 statements'. Running line: 'Received $X - taxable so far $Y'._
2. **Did you move any of it?** - shown when: a statement exists
   - (statement shows a direct rollover) 'Fidelity shows $40,000 moved to another plan - correct? / change'
   - (otherwise) Did you put any of this money into another plan or IRA within 60 days? -> How much? -> How much of it went into a Roth account? -> (if > 0) Roth IRA or a Roth account in the same plan?
   - _Amount directly under its Yes._
3. **Your own after-tax contributions** - shown when: a Form 1099-R has box 2b 'taxable amount not determined' ticked, or box 2a blank, or box 5/9b > 0
   - For each such statement, a card 'Pension - <payer>': date the first payment was due; (age shown from date of birth); does it continue to a survivor?; your total after-tax contributions; months paid in 2026; tax-free amounts received before 2026
   - _Simplified Method by default; 'It is an annuity I bought myself or it started before Nov 19, 1996' switches the card to the General Rule fields._
4. **Taken before age 59 1/2** - shown when: person under 59 1/2 at any time in 2026 AND a statement has code 1 (or J/S)
   - '$X was taken early. An extra 10% applies unless one of these is true:' (plain list of exceptions, None of these)
   - (exception chosen) How much does it cover?
   - (exception-specific follow-ups: year you left the job; number of children; account balance)
   - Any part a qualified disaster distribution?
5. **Minimum yearly withdrawal** - shown when: age 73+ or a code 4 (inherited) statement
   - Did you take at least the required minimum in 2026? (Yes / No / Not sure - work it out)
   - (No) How much less? - Have you since taken it out? - Amount you ask the IRS to waive
   - (work it out) Plan balance on December 31, 2025; still working there?
6. **Less common situations (closed)** - shown when: user opens; saved data reopens
   - I am a retired police officer, firefighter or emergency responder and my pension pays my health insurance -> premiums paid, which statement
   - A Form 1099-R with code 3 was disability pay before my plan's retirement age (only when a code 3 statement exists; owner: this form)
   - A special word must be printed next to the pension line -> text, amount
   - Lump sum and the person was born before 1936 -> link to the lump-sum form

## Label rewrites

| Current | Proposed | Why |
|---|---|---|
| Did you receive any pension or annuity payments during 2026? | Did you get money from a pension, 401(k), 403(b) or annuity in 2026? (Not an IRA.) | Names the plans people recognise. |
| Did any of your pension statements leave the taxable amount blank? | (remove - read Form 1099-R box 2a / 2b) | The app has the statement. |
| Did you roll over any pension or annuity distribution into another retirement account or IRA? | Did you move any of this money into another retirement plan or an IRA? | Plain. |
| Total amount you rolled over from all plans | How much did you move in total? |  |
| Part of that rollover that went into a Roth IRA or Roth account | How much of it went into a Roth IRA or Roth 401(k)? |  |
| After-tax contributions you already paid tax on (total from all statements) | Your own after-tax contributions (Form 1099-R box 5), all statements added | Tells where to find it. |
| Has your tax professional or a specific IRS instruction told you to add a special note next to your pension income? | Do IRS instructions tell you to print a special word next to your pension amount? | Self-filers. |
| Number of months this year your pension payments were for | How many months of 2026 did the payments cover? (12 for a full year) | Hint folded in. |
| Total tax-free amounts already recovered from this plan in prior years | Tax-free amounts you received from this pension before 2026 (0 if 2026 is the first year) |  |
| Pre-computed tax-free ratio (optional) | Tax-free share, if the plan already told you (optional) | 'Exclusion ratio' is jargon. |
| Amount NOT subject to the additional tax (exempt portion) | How much of the early withdrawal does the exception cover? |  |
| Exception number (01-24, or 99 if more than one) or a brief reason | Why does the 10% extra tax not apply? (list) | Codes belong to the program. |
| Did you correct the RMD shortfall within the two-year correction window? Yes (10% applies) / No (25% applies) | Have you since taken out the missing amount (within two years)? | Spell out RMD; rates to help. |
| Was you a public-safety employee or private-sector firefighter? | Were you a public-safety employee or a private-sector firefighter? | Grammar. |

## Notes and help

| Current | Action | Proposed |
|---|---|---|
| Tell us about pension and annuity payments you received in 2026: from employer plans, 401(k) and 403(b) plans, annuity contracts and railroad retirement (not IRAs). We use them with your Forms 1099-R and RRB-1099-R to figure how much is taxable, and whether Form 5329 ... | shorten | Money you received in 2026 from a pension, 401(k), 403(b) or annuity (not an IRA). Most of it comes straight from your Form 1099-R. |
| Pension and annuity income includes payments from employer retirement plans, 401(k) and 403(b) withdrawals, and annuity contracts. Self-employment retirement income is handled separately. | cut |  |
| Pension and annuity payers send an annual statement each January showing the total payments made and how much of that amount was taxable. This statement covers employer pension plans, 401(k) and 403(b) withdrawals ... | cut | (the statements list replaces it) |
| A rollover moves retirement funds directly from one plan to another - for example, a pension into an IRA, or a 401(k) into a new employer's plan. Rolled-over amounts are not taxable - except a rollover into a Roth IRA ... | shorten | Money you moved into another plan or an IRA is not taxed - unless it went into a Roth account. |
| Rollover amount is required. Without a dollar amount, the rollover disclosure on Line 5c is unsupported and the IRS will flag the apparent unaccounted-for portion. Enter the actual amount rolled over below, or go back and answer No ... | shorten | Enter how much you moved, or change the answer above to No. |
| Your cost basis is the total after-tax money you contributed to this plan over the years - the amount you already paid tax on. Each year, a portion of your pension payments equal to your cost basis divided by the expected payment count ... | move to help | You get back your own already-taxed contributions tax-free, a little each year. |
| You indicated your pension or annuity uses the General Rule (IRS Pub. 939), where the tax-free portion of each payment is the ratio of your after-tax cost to the total you expect to receive ... | move to help |  |
| Pension and annuity payments are generally expected to begin after age 59 1/2. Receiving payments earlier triggers a 10% early withdrawal penalty on the taxable amount - in addition to regular income tax - unless a qualifying exception applies. | shorten | Money taken before age 59 1/2 usually costs an extra 10% unless an exception applies. |

## Hide when not relevant

| What | Hide when | The app already knows from |
|---|---|---|
| Statement questions ('Did you receive a pension statement ...', railroad) | always (replace with the list) | Statements: Forms 1099-R / RRB-1099-R on file (pensionRows, rrb1099RCount already loaded) |
| Disability-before-retirement question and 'Confirm your wages entry' | no Form 1099-R with box 7 code 3 | Form 1099-R distribution code (other-earned-income already detects these) |
| 'Taxable amount not determined' question | always | Form 1099-R box 2b / blank box 2a (imported1099RNonIraTaxableAmountNotDeterminedCount) |
| Early withdrawal section | person 59 1/2 or older all year and no code 1/J/S statement | Identification date of birth (ownerDateOfBirth already loaded) + Form 1099-R codes |
| Required minimum distribution | under 73 and no code 4 statement | already implemented (rmdOrSummary) |
| Rollover section | no statement on file; pre-answered when code G/H | Form 1099-R code (codeGCount) |
| Public safety officer card | until chosen in Less common | user |

## Ask once

| Question | Also asked on | Should live on |
|---|---|---|
| Disability pension before minimum retirement age | Other earned income (per Form 1099-R: 'Were you younger than the plan's minimum retirement age when these payments were made?') | One place - per statement, on this form (or on the Form 1099-R itself); the other shows the result |
| Retired public safety officer health-insurance premiums ($3,000) | Other earned income ('Insurance premiums paid from the pension - retired public safety officer') | Pensions form; Other earned income should only read it |
| Early-withdrawal exception and required-minimum shortfall | IRA income form (same Form 5329 parts for IRAs) | Keep per account type, but one shared wording and exception list |
| Lump-sum treatment | Lump-sum distributions form; 'Special notes' card mentions it | Lump-sum form; link only |
| Rollover into a Roth IRA | IRA income (conversions) / Roth contribution limit | Pensions form; IRA form reads it (already 'does not count toward the income limit' note) |

## Fill in for the user

| Field | From | How shown |
|---|---|---|
| Gate | a Form 1099-R (non-IRA) or RRB-1099-R on file | 'We found N statements' - no question |
| Rollover amount | Form 1099-R code G / H amounts (box 1) | Read-only with payer name and 'change' |
| After-tax contributions | Form 1099-R box 5 (year) / box 9b (total) | Shown per statement |
| Age at first payment | date of birth + first payment date (already computed) | Plain text 'You were 64' |
| Early amount | Form 1099-R code 1 statements | '$X was taken early' |
| Survivor's date of birth | spouse's Identification when the survivor is the spouse | not asked |

## Input speed

- Typical user: Retiree with one Form 1099-R, code 7, box 2a filled
- Today: Estimate: 8 Yes/No clicks (gate, 2 statement questions, disability, rollover, taxable-not-determined, special notes, early withdrawal), 0 numbers, ~3 windows scrolled, ~700 words read
- After: Estimate: 0-1 clicks (confirm the list), 1 window
- Biggest saving: Reading the Form 1099-R instead of asking about it.

## Quick wins

- Put 'Rollover amounts' directly under the rollover Yes.
- Do not show the two red 'required' banners until Save or blur.
- Fix the overlapping 'Once a year' radio row and the wrapping survivor radios.
- Fix 'Was you ...'.
- Make the 1986 / 1996 dates agree.
- Hints under the box, in one colour; darken section intros.

## Bigger changes

- Replace the statement questions with a statements list and derive rollover / not-determined / early / disability from box 7 and box 2b.
- Regroup 16 cards into 5 sections with a closed 'Less common'.
- Penalty exceptions as a plain list.
- One component for both spouses.

## Questions for the owner

- May the form skip its gate entirely when a Form 1099-R is on file?
- Should the disability-before-retirement decision be asked on the Form 1099-R statement screen (one question per statement) instead of on two input forms?
- Is 'Special notes on your pension income' needed for self-filers at all?

## Possible defects

- Radio row overlap in General Rule ('Once' drawn over the neighbouring label) - screens/incomes/pension-annuity-income-taxpayer.expanded.png y=4790.
- 'Less common situations' option says 'began before mid-1986' / 'July 1986' while the section it opens says 'before November 19, 1996' (Simplified Method cut-off is Nov 18, 1996; July 1, 1986 is a different rule) - wording conflict that can send a user down the wrong method.
- Grammar 'Was you a public-safety employee'.
- Spouse copy says 'taxpayer + spouse combined total' and 'this year' where the head copy says '2026'.
- Yes/No radios touch the next label ('Yes No' directly above 'Note text') - no gap, screens/incomes/pension-annuity-income-taxpayer.expanded.png y=2700.

## Suggestions for the standard

- State where a field hint goes (under the control) so rows of fields align.
- A rule for 'statement list' blocks: what is on file, source named, add link - replacing 'did you receive a statement' questions.
- A rule that blocking conditions are never shown as banners inside a section before the user has had a chance to answer.

## Tax wording to verify

- 'Not an IRA' must stay in the gate: IRA distributions go to lines 4a/4b.
- A direct rollover to a Roth is taxable; the Roth split question must survive any simplification.
- Simplified Method applies to qualified plans with a starting date after Nov 18, 1996 (and some July 1986 - Nov 1996 cases by choice); wording of the method switch needs an IRS-text check (Pub. 575 / 939).
- Early-distribution age test is 59 1/2 on the date of each distribution, not at year end - the hide rule must use 'under 59 1/2 at any time in 2026' plus the statement code.
- Public safety officer exclusion limit ($3,000) and plan conditions must stay as the Form 1040 instructions state.

## Not checked

- Required minimum distribution section, per-pension cards (more than one), early-withdrawal follow-ups and the totals bar: from code, not seen.
- Help modal texts (PENSION_SCREEN_HELP) not read.
- Spouse file compared by diff of the template only.
- Live behaviour of Clear on each card not tested.
- words_all_open is an estimate (captured characters / 6).

