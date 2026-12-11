# IRA income

- Tab: taxpayer | Section: Incomes | Form id: `ira-income-taxpayer`
- Component: `C:/us-tax/us-tax-ui/src/app/forms/form-ira-income-taxpayer.component.ts:63`
- Spouse copy: `ira-income-spouse` - A separate 2,412-line component (form-ira-income-spouse.component.ts) - a hand-made copy with 'your spouse' wording, about 120 lines shorter in template; any change must be made twice and the two can drift (the 'Most people answer No ... two or more' note differs already). Expanded spouse capture is 4,442 px vs 5,012 px.
- Purpose: Tell us about money you took out of an IRA this year, so we tax only the part that is really taxable.
- Who needs it: People who took money out of a traditional or Roth IRA, moved it (rollover, Roth conversion), or have after-tax IRA savings to track. Occasional overall; common for retirees. Most of them need only the statement and four 'No' answers.
- Proposed name: **IRA withdrawals** - What you took out of or moved between IRAs in 2026, so only the taxable part is taxed.
- Placement: stay in Incomes; consider one 'Retirement money' item with Pension withdrawals (both start from Form 1099-R and share rollover / early-withdrawal / disaster questions). Move the Trump account block to another form.

## Scores (1 poor - 5 good)

| Area | Score | Why |
|---|---|---|
| layout | 2 | Full-width 943 px boxes for every amount and date, no gap between a Yes/No row and the next question, notes in three visual styles, 6 screens of cards. |
| language | 2 | Good plain questions ('Did you roll over any IRA money ...?') next to 'IRC §72(t)', 'special IRA notation', 'Exception number (01-24, or 99 ...)', 'breakout statement'; 18 notes over 40 words. |
| sections | 2 | Cards mix intake with paperwork ('Multiple exceptions'); the 'less common' toggle lives in one card but reveals fields in three; a card stays open after No. |
| flow | 2 | Statement first is right; but penalty and 'multiple exceptions' cards come after calculations, the RMD card is last, and two confirm questions precede the real ones. |
| speed | 2 | The simple case costs 1 gate + 2 confirmations + 7 'No' clicks + 1 more 'No' = 11 clicks for facts the statement mostly shows; nothing is defaulted from distribution codes. |
| relevance | 2 | Uses date of birth for age 70 1/2 and age 73 (good) but shows the early-withdrawal card at any age, shows Roth and conversion questions when the codes already tell, and keeps the basis card after No. |
| consistency | 1 | Hand-built: 13 px browser radios, native date pickers (yyyy-mm-dd), full-width boxes, green 'Remove' with a bin, full-width green 'Add a conversion' bar, own banners - none match the shared kit or the standard; spouse is a forked file. |

## Today

One gate, "Did you receive money from an IRA this year? *". Yes opens seven or more cards: the Form 1099-R list, 'What happened with your IRA money?' (4 questions), 'IRA tax basis and conversions' (3 questions plus a 'less common' link), two calculation cards, 'Early-distribution additional tax (Form 5329, Additional Taxes on Qualified Plans)' and 'Multiple exceptions'. Money and date boxes run the full 943 px width, Yes/No are 13 px browser radios, and warnings, blue 'Most people' boxes and 16 px black paragraphs sit between questions. All-open the page is 5,012 px (6.2 screens) with about 1,200 words visible and 3,000 in the template.

| Section | Opens when | Questions | Remark |
|---|---|---|---|
| IRA distributions | always | 1 | Gate. Not answered from statements even when a Form 1099-R for an IRA is on file. |
| Your Form 1099-R statements | gate = Yes | 2 | Count pill (red when 0), totals table, two confirm questions ('entered at least one', 'entered every'). |
| What happened with your IRA money? | gate = Yes | 4 | Rollover, charity, HSA, 'other special IRA notation'; up to 17 follow-ups. |
| IRA tax basis and conversions | gate answered Yes or No | 3 | Stays open on No, with no reason given. Holds the 'less common situations' toggle (about 20 more fields incl. repayments grid and inherited IRA rows). |
| Traditional IRA basis calculation | nondeductible = Yes or conversion = Yes | 7 | Collapsible; 'Where to find these numbers' with an example. |
| Roth IRA distribution details | took money from a Roth = Yes | 5 | Plus a repeat list of conversions (year, amount, taxable part). |
| Early-distribution additional tax (Form 5329 ...) | gate = Yes (any age) | 1 | Asks for an 'Exception number (01-24, or 99 if more than one) or a brief reason'. |
| Multiple exceptions | gate = Yes | 1 | Asks the user to count their own Yes answers and to confirm a 'breakout statement' is prepared. |
| Required minimum distribution | age 73+ (from date of birth) | 5 | From code, not seen. |
| Trump account excess contributions (Form 5329 Part X) | trumpApplies() (from code, not seen) | 3 | Labels end in '(line 57)', '(line 59)'. |

Counts: sections 8, questions default 1, questions all open 41, help icons 37, notes 12, words all open 1240, height default px 856, height expanded px 5012, first question y px 405

## Findings

- **[High / speed / effort L]** A person with one Form 1099-R and a plain withdrawal must click: gate Yes; 'Have you entered at least one Form 1099-R for an IRA?' Yes; 'Have you entered every Form 1099-R ...?' Yes; four 'No' in 'What happened'; three 'No' in 'IRA tax basis'; 'No' in 'Multiple exceptions' - 11 clicks, no typing.
  - Evidence: ira-income-taxpayer.expanded tiles 01-04; component :63-1458
  - Recommendation: When a Form 1099-R for an IRA is on file, open with what it says and one question: 'Was all of it a normal withdrawal that you kept?' Yes = done. Everything else opens from 'No, something else happened'. (S5,S6,S26)
- **[High / relevance / effort S]** 'Have you entered at least one Form 1099-R for an IRA? *' is asked although the screen itself shows 'Forms 1099-R for an IRA: 0' (or the count) one line above; answering Yes with none on file produces the amber box 'No Form 1099-R for an IRA with your SSN is entered.'
  - Evidence: tile 01; component :43-45, :77-86
  - Recommendation: Drop the first question (the app knows). Keep only 'Is that all of them?' and only when at least one is on file; with none, show one button 'Add a Form 1099-R'. (S5,S8,S9)
- **[High / sections / effort M]** Card 'Multiple exceptions' asks 'Do more than one of the IRA exceptions (rollover, charitable gift, HSA transfer, or basis) apply on this return?' then 'Is the only combination the IRA basis situation plus exactly one other exception?' and 'Have you prepared the required statement ...?' - the user is asked to count their own answers above; a red box says computing 'will be blocked'.
  - Evidence: tile 04; component :444-472
  - Recommendation: Derive the count from the answers on this page. If a statement is really required, show one line at the end: 'Because two of these apply, the IRS wants a short statement of the amounts - we will prepare it from your answers.' (S8,S10,S26)
- **[High / language / effort M]** 'Does your return require any other special IRA notation?' / 'What text should appear on the return?' (placeholder 'Word or code from the IRS instruction') / 'Amount associated with this notation'.
  - Evidence: tile 02; component :196-205
  - Recommendation: Replace with named rare cases under 'less common' (for example 'A retired public safety officer paying insurance premiums') or remove; no ordinary user can answer a free-text 'notation' question. (S6,S14,S20)
- **[High / language / effort M]** Early-withdrawal card: title 'Early-distribution additional tax (Form 5329, Additional Taxes on Qualified Plans)', note '... the IRS generally adds a 10% additional tax under IRC §72(t) unless a qualifying exception applies. Answer below only if this affects your return.', then 'Exception number (01-24, or 99 if more than one) or a brief reason'.
  - Evidence: tile 04; component :418-435
  - Recommendation: Title 'Money taken out before age 59 1/2'. Ask 'Was the withdrawal for one of these reasons?' with the reasons as a plain list (first home, medical bills, disability, birth or adoption, ...); the number is stored for the user. (S14,S20,S21)
- **[High / relevance / effort S]** The early-withdrawal card is shown to every person who answers Yes to the gate, including a 75-year-old; the app already uses the date of birth for the age 70 1/2 warning and the age-73 card.
  - Evidence: component :416 (inside gate only) vs :473 rmdApplies(); tile 04
  - Recommendation: Show it only when the person was under 59 1/2 at some point in the year, or a Form 1099-R shows an early code (1, J, S). (S7)
- **[Medium / relevance / effort S]** 'IRA tax basis and conversions' stays on screen after answering No to 'Did you receive money from an IRA this year?', with no explanation; its third question is 'Did you take money out of a Roth IRA this year?'.
  - Evidence: component :206; findings/incomes.md
  - Recommendation: On No, close the form with one optional line: 'Did you put after-tax money into a traditional IRA or convert to a Roth this year? Tell us'. Never ask about taking money out after the user said they took none. (S6,S7)
- **[Medium / layout / effort M]** Every amount box and date box is 943 px (or 919 px indented) wide, one per row: 'How much did you roll over?' takes the same width as a sentence.
  - Evidence: tile 01-03; metrics control_widths 943x14 | 919x9
  - Recommendation: 160 px money and date boxes in a reading column of about 800 px. (S2,S15)
- **[Medium / layout / effort S]** There is no space between a Yes/No row and the next question: 'Yes  No' is directly followed by 'Have you entered every Form 1099-R ...' 4 px below; sub-questions are indented 24 px with no other cue.
  - Evidence: tile 01-02, 04
  - Recommendation: 20-24 px between questions; group follow-ups under the question that opened them with a light left rule. (S19)
- **[High / consistency / effort L]** Yes/No are 13 px blue browser radios with 'Yes' and 'No' 4 px apart; dates are native pickers showing 'yyyy-mm-dd'; 'Remove' is green text with a bin; 'Add a conversion' is a 943 px green-outlined bar.
  - Evidence: tile 01, 03; findings/visual_incomes.md:43-52
  - Recommendation: Rebuild on the shared kit: segmented Yes/No, MM/DD/YYYY date control used on the list-driven screens, standard Add / Remove. (S12,S15,S16,S17)
- **[Medium / layout / effort M]** Explanations appear in three looks: grey 15 px under the card title, 16 px black paragraphs between a label and its radios ('A distribution from an ongoing SEP or SIMPLE IRA is not a qualified charitable distribution ...', 'Only one can be excluded in a lifetime ...', 'One row per conversion ...'), and blue / amber / red boxes.
  - Evidence: tile 02-03
  - Recommendation: One note style, at most two lines, placed after the control; move the rest to help. (S21,S22)
- **[Medium / language / effort S]** Red box on answering Yes to the charity question when under 70 1/2: 'You may not be eligible for this charitable-transfer exclusion. ... If the IRS rejects the exclusion, the full amount becomes taxable. Either change this answer to No, update your date of birth on the Identification form if it's wrong, or confirm with your tax advisor ...' (60+ words).
  - Evidence: tile 01-02; component :124-128
  - Recommendation: Do not ask the charity question when the date of birth shows the person is under 70 1/2 all year; if asked, say 'You must be 70 1/2 or older for this. Our record of your birth date is <date> - change'. (S7,S8,S21)
- **[Medium / sections / effort M]** The 'less common situations' link sits at the bottom of 'IRA tax basis and conversions' but also reveals fields in the rollover, charity and Roth cards above and below it; a second kind of expander ('Where to find these numbers') and collapsible card arrows exist on the same page.
  - Evidence: component :109, :150, :153, :163, :233, :413; tile 02-03
  - Recommendation: One 'Other / less common situations' block at the end of the form, as a list of named situations each opening its own questions. (S6,S10)
- **[High / prefill / effort M]** Rollover, Roth conversion, early withdrawal, death, charity and Roth withdrawals are largely visible in Form 1099-R box 7 codes (G, 2, 1, 4, Q, J, T) and the IRA box, yet all are asked as blank Yes/No.
  - Evidence: component :2110 reads codes only for T; tile 01-02
  - Recommendation: Pre-answer from codes with the source shown ('Your Form 1099-R from Fidelity is coded as a direct rollover - is that right?'). (S5,S9,S26)
- **[Medium / language / effort S]** Running-totals strip uses 'Line 4a — gross distributed', 'Your exception subtractions', 'Line 4b — projected taxable', 'Basis applied: 37.5% tax-free'.
  - Evidence: component :5-18 (from code, not seen: no statement in the test account)
  - Recommendation: 'Taken out of your IRAs: $X', 'Not taxed (rolled over, given to charity, moved to an HSA): $Y', 'Taxable so far: $Z'. (S13,S14,S20)
- **[Low / validation / effort S]** Three 'over the limit' red boxes and the 'breakout statement' red box state consequences in tax terms ('taxable on line 4b', 'Form 1040 instructions, line 4, Exception 3').
  - Evidence: component :141-143, :175-177, :470-472
  - Recommendation: Say the amount and the effect in dollars: 'Only $111,000 can be given tax-free; $4,000 will be taxed.' (S21,S23)
- **[Medium / language / effort M]** 'Trump account excess contributions (Form 5329 Part X)' with labels 'Excess contributions for 2026 (over $5,000, not counting exempt contributions) (line 57)'.
  - Evidence: component :503-515 (from code, not seen)
  - Recommendation: Move out of 'IRA income' (it is not an IRA withdrawal) to the children's savings / Income adjustments area; drop line numbers from labels. (S14,S20)
- **[Medium / accessibility / effort M]** Radios are bare inputs with 'Yes'/'No' text 4 px away (13 px target); help icons are 37 extra tab stops; red is the only signal on the 'Forms 1099-R for an IRA: 0' pill.
  - Evidence: tile 01; findings/visual_incomes.md:199
  - Recommendation: Larger hit areas (segmented control), neutral colour for a zero count, icons out of tab order. (S17,S22,S25)
- **[Medium / consistency / effort L]** The spouse form is a second 2,412-line file; wording has already drifted (taxpayer: 'Most people who took a simple withdrawal answer No'; spouse: 'whose spouse took a simple withdrawal').
  - Evidence: form-ira-income-spouse.component.ts; diff of visible strings
  - Recommendation: One component with person wording, as the list-driven forms do. (S1)

## Proposed form

1. **Your IRA statements** - shown when: always; the gate is skipped when a Form 1099-R for an IRA is on file
   - (no statement on file) Did you take money out of an IRA in 2026, or move it to another account or a Roth IRA?
   - List of Forms 1099-R with payer, amount taken out, taxable amount shown, tax withheld, and what its code says in words
   - Is that all of them?  /  Add a Form 1099-R
   - _Running line: Taken out $X - Taxable so far $Z._
2. **What did you do with the money?** - shown when: at least one statement or gate = Yes
   - Was all of it a normal withdrawal that you kept? (Yes ends the common path)
   - If No - tick what happened: put some back into an IRA or plan within 60 days; moved it to a Roth IRA (conversion); my IRA sent money straight to a charity (only if 70 1/2+); moved it once into a health savings account; took money out of a Roth IRA
   - _Ticks pre-set from Form 1099-R codes, with the source shown._
3. **Details for each thing ticked** - shown when: per tick
   - Rollover: how much; date you got the money
   - Charity: how much; date (only in the year you turn 70 1/2); was any from a SEP or SIMPLE IRA your employer still pays into?
   - Health savings account: how much; have you ever done this before?
   - Roth conversion: amount converted
   - Roth withdrawal: how much before 59 1/2 or before 5 years; total you ever put in minus taken back; total converted and still there; conversions in the last 5 years (rows)
   - _Each amount 160 px; limits shown as dollar effects._
4. **After-tax money in your traditional IRAs** - shown when: conversion ticked, or 'Did you ever put money into a traditional IRA without deducting it?' = Yes, or last year's return had a Form 8606
   - After-tax money put in before 2026 (prefilled from last year)
   - After-tax money put in for 2026 (from Income adjustments, read-only)
   - What all your traditional, SEP and SIMPLE IRAs were worth on December 31, 2026
   - _Help per field carries the 'where to find it' text._
5. **Money taken out before age 59 1/2** - shown when: under 59 1/2 during 2026 (date of birth) or an early code on a statement
   - Was it for one of these reasons? (plain list)
   - How much was for that reason?
   - follow-ups for birth/adoption count and account balance where the reason needs them
6. **Required yearly withdrawal** - shown when: age 73 or older in 2026
   - What your traditional IRAs were worth on December 31, 2025
   - If you took out less than required: have you since taken out the rest?
   - _First-year delay and much-younger-spouse questions only when age / filing status make them possible._
7. **Other / less common situations** - shown when: closed disclosure at the end
   - A contribution was returned to you or switched between traditional and Roth
   - IRA divided in a divorce
   - You inherited an IRA
   - Disaster, birth/adoption, emergency, domestic abuse or terminal illness withdrawals you repaid
   - One-time gift from an IRA to a charitable annuity or trust
   - Rollover into a 401(k) or finished in 2027
   - _Each opens its own short set of questions. The 'statement' the IRS wants for combined cases is prepared by the app, not asked about._

## Label rewrites

| Current | Proposed | Why |
|---|---|---|
| Did you receive money from an IRA this year? * | Did you take money out of an IRA in 2026 - or move it to another account or a Roth IRA? | 'Receive' misses rollovers and conversions; name the year. |
| Have you entered every Form 1099-R you received for an IRA? * | Is that all the Forms 1099-R you got for IRAs? | Shorter; shown under the list. |
| Did you roll over any IRA money to another IRA or retirement account? | Did you put any of this money back into an IRA or retirement plan within 60 days (a rollover)? | Says what a rollover is. |
| Did you transfer money directly from your IRA to a charity this year? | Did your IRA send money straight to a charity? | Shorter; 'this year' is implied. |
| Does your return require any other special IRA notation? | (remove - replace with named situations) | Cannot be answered. |
| Total nondeductible IRA contributions carried over from all prior years (your IRA basis) | After-tax money you had put into traditional IRAs before 2026 (last year's Form 8606, line 14) | Plain first, where to find it second. |
| Total value of all your traditional, SEP, and SIMPLE IRAs on December 31 | What all your traditional, SEP and SIMPLE IRAs were worth on December 31, 2026 | Year named. |
| Total amount you took out of your Roth IRA that was not a fully qualified distribution | How much did you take out of Roth IRAs before age 59 1/2 or before the account was 5 years old? | 'Qualified distribution' explained by its two tests. |
| Your basis in regular Roth IRA contributions: direct contributions over the years, minus contributions already withdrawn (not counting conversions or rollovers) | Total you have ever put into Roth IRAs yourself, minus what you already took back | 34 words to 17; exclusions go to help. |
| Does an exception to the 10% additional tax apply? | Was the early withdrawal for a reason that avoids the 10% penalty? | 'Penalty' is the word people use; help says the IRS calls it an additional tax. |
| Exception number (01-24, or 99 if more than one) or a brief reason | What was the reason? (pick from the list) | No code lookup. |
| Amount NOT subject to the additional tax (exempt portion) | How much of the withdrawal was for that reason? | Plain. |
| Multiple exceptions | (remove the section) | Work it out from the answers. |
| If less than the minimum was taken: was the missed amount taken out within the correction window?  Yes (10%) / No (25%) | If you took out less than the required amount: have you since taken out the rest? | Rates go to the result line. |
| Early-distribution additional tax (Form 5329, Additional Taxes on Qualified Plans) | Money taken out before age 59 1/2 | Title in plain words; form in help. |

## Notes and help

| Current | Action | Proposed |
|---|---|---|
| Tell us about money you took out of an IRA (individual retirement account) in 2026. We use it with your Forms 1099-R (Distributions From Pensions, Annuities, Retirement or Profit-Sharing Plans, IRAs, Insurance Contracts, etc.) to figure how much of it is taxable, and whether Form 8606 ... | shorten | Money you took out of an IRA in 2026. Your Form 1099-R gives the amount; a few questions tell us how much is taxed. |
| Each IRA custodian sends a Form 1099-R (Distributions From Pensions, Annuities, Retirement or Profit-Sharing Plans, IRAs, Insurance Contracts, etc.). Enter each one you received under Statements; its boxes are read from there. | shorten | Your IRA company sends a Form 1099-R. Add each one - we read the amounts from it. |
| Most people who took a simple withdrawal answer No to all four questions below. Say Yes only if you rolled IRA money to another retirement account, sent it directly to a charity, transferred it to an HSA, or had another special situation. | cut | Replaced by the single question 'Was all of it a normal withdrawal that you kept?'. |
| Heads-up: one of your Forms 1099-R has "taxable amount not determined" checked (box 2b), and you haven't declared any after-tax IRA basis below. Without a basis declaration, the application will treat the full distribution as taxable on Line 4b ... | shorten | Your Form 1099-R does not say how much is taxable. Unless you tell us about after-tax contributions below, we will tax all of it. |
| If you took an IRA distribution before age 59½, the IRS generally adds a 10% additional tax under IRC §72(t) unless a qualifying exception applies. Answer below only if this affects your return. | shorten | Money taken out before age 59 1/2 usually has a 10% penalty, unless it was for one of the reasons below. |
| Most people answer No to the question below — Yes only if you answered Yes to two or more of the questions in "What happened with your IRA money?" ... OR you also have an IRA-basis situation in addition to one of those. | cut |  |
| Because you have after-tax money in a traditional IRA or converted to a Roth, the IRS requires extra paperwork to figure the taxable portion. We'll prepare and attach that paperwork to your return automatically — we just need the numbers below. | keep | Because some of your IRA money was already taxed, we need three numbers to work out the tax-free part. |
| Where to find these numbers (expander with Maria / James examples) | move to help | Good content; move each line to the help of its own field so it is next to the box. |
| You may not be eligible for this charitable-transfer exclusion. Direct IRA-to-charity transfers are allowed only when the IRA owner is at least age 70½ on the distribution date. ... | shorten | You must be 70 1/2 or older for this. We have your birth date as <date> - change. |

## Hide when not relevant

| What | Hide when | The app already knows from |
|---|---|---|
| Gate question | A Form 1099-R with the IRA box ticked is on file for this person | statements (ira1099RCount already computed) |
| 'Have you entered at least one Form 1099-R for an IRA?' | Always (the count is known) | ira1099RCount |
| Charity (QCD) question and its follow-ups | Person is under 70 1/2 for all of 2026 | Identification date of birth (seventyHalfDate already computed) |
| Early-withdrawal section | Person was 59 1/2 or older on January 1, 2026 and no statement has an early code | Identification date of birth; Form 1099-R box 7 |
| Required minimum distribution | Under 73 (already hidden) | rmdApplies() |
| 'IRA tax basis and conversions' after gate = No | Gate = No and no Form 5498 / last-year Form 8606 basis on file | prior-year return, Form 5498 statements |
| Roth IRA questions | No Form 1099-R with a Roth code (J, Q, T) and the user did not tick Roth | Form 1099-R box 7 |
| 'Is the spouse the sole beneficiary ... more than 10 years younger?' | Not married, or spouse's date of birth is within 10 years | Filing status; identification-spouse |
| 'Multiple exceptions' section | Always - derive from answers | this form |
| Trump account section | Move off this form |  |

## Ask once

| Question | Also asked on | Should live on |
|---|---|---|
| Nondeductible traditional IRA contributions made this year | Income adjustments (IRA deduction: what was contributed and what was deducted) | Income adjustments; shown read-only here |
| Did you transfer money from your IRA to fund an HSA / how much | HSA (Form 8889) funding distribution | This form (it starts from the Form 1099-R); HSA shows it read-only |
| Taxable part of a charity transfer 'already included with your charitable gifts on the Deductions screen?' | Standard or itemized deductions (gifts to charity) | Deductions; here only the amount |
| Date of birth checks (70 1/2, 73, 59 1/2) | Identification | Identification - already read; never ask age here |
| Qualified disaster distributions / repayments | Pension withdrawals asks the same family of questions | One shared 'disaster withdrawals' block |

## Fill in for the user

| Field | From | How shown |
|---|---|---|
| Rollover / conversion / early / Roth ticks | Form 1099-R box 7 codes and the IRA box | Tick pre-set with 'from your Form 1099-R, <payer>' |
| After-tax money put in before 2026 (basis) | Last year's Form 8606 line 14 when the return was done here; the 'Last year 1040' upload | Amount with source and 'change' |
| Value of traditional IRAs on December 31 | Form 5498 box 5 statements when entered | Sum with the statements named |
| Roth conversions in the last five years | Earlier years' IRA income forms in the app | Rows already listed |
| Value on December 31, 2025 for the required withdrawal | Last year's Form 5498 / last year's entry | Amount with source |

## Input speed

- Typical user: A retiree with one Form 1099-R, code 7, who kept the money (estimate: the large majority of users of this form)
- Today: 11 clicks (1 gate, 2 confirmations, 8 'No'), 0 typed, about 3 screens scrolled past 4 cards and 2 blue 'Most people' boxes (estimate)
- After: 2 clicks ('Is that all of them?' Yes, 'normal withdrawal that you kept?' Yes), 0 typed, 1 screen (estimate)
- Biggest saving: Reading the statement's code instead of asking seven 'No' questions, and deleting the 'Multiple exceptions' card.

## Quick wins

- Remove 'Have you entered at least one Form 1099-R for an IRA?'.
- Hide the early-withdrawal card for people 59 1/2 or older all year.
- Do not show 'IRA tax basis and conversions' after a No without saying why.
- Rename the two card titles that carry form names.
- Neutral (not red) pill for a zero statement count.
- Add space between a Yes/No row and the next question.

## Bigger changes

- Statement-first flow with one 'normal withdrawal?' question and code-based pre-answers.
- Rebuild on the shared kit and merge taxpayer / spouse into one component.
- Delete 'Multiple exceptions' and 'special IRA notation' as questions; derive them.
- One 'less common' block at the end.
- Combine with Pension withdrawals under 'Retirement money'.

## Questions for the owner

- May the app pre-answer rollover / conversion / early withdrawal from Form 1099-R codes and ask the user only to confirm?
- The 'breakout statement' for several exceptions: can the app generate it from the amounts entered, so the user is never asked whether they 'prepared' one?
- Should IRA income and Pension withdrawals become one screen driven by each Form 1099-R?

## Possible defects

- 'IRA tax basis and conversions' asks 'Did you take money out of a Roth IRA this year?' after the user answered No to 'Did you receive money from an IRA this year?' (component :206, :228) - contradictory path; the Roth details card needs the gate = Yes (:356), so a Yes there shows nothing.
- Label and its grey gloss run together as one 2-line label of about 220 characters ('... without taking a tax deduction for it? (the IRS calls this ...)') - metrics longest_label.
- With the gate = Yes and no statement, answering Yes to 'entered at least one' gives a warning but the form still projects nothing; the user can save an impossible state.
- Spouse copy is a fork: text differences already exist (see spouse_copy).

## Suggestions for the standard

- Add a rule: 'statement-first forms' open with the statements on file and what they say in words, not with a gate (extends S5/S9).
- Add: never ask the user whether they prepared an attachment the app can produce.
- Add a single pattern for running totals (S13) so IRA, Interest and Other earned income look the same.
- Add: one component per form for both spouses.

## Tax wording to verify

- 'Penalty' for the 10% additional tax is the common word but the IRS term is 'additional tax'; keep the IRS term in help and on the result.
- A 60-day rollover and a direct trustee-to-trustee transfer are different (the one-per-12-months limit applies to the first); the rewritten rollover question must not merge them.
- 'Normal withdrawal that you kept' must not hide basis: a person with after-tax contributions also 'kept' the money. The basis question must still be reachable (last-year Form 8606 or one extra question).
- QCD age test is on the date of the transfer, not year-end; hiding the question for 'under 70 1/2 all year' is safe, the rest needs the date.
- The list of early-withdrawal reasons must match the current Form 5329 exception list for 2026.

## Not checked

- Running-totals strip, statements table, RMD and Trump sections: from code, not seen (the test account has no Form 1099-R and is under 73).
- Help texts in data/ira-income-help.ts were not read one by one.
- The 'less common situations' block was not expanded in the capture; read from code.
- yamls/4abc-ira-income-taxpayer.yaml not compared field by field.
- Spouse copy compared by a diff of visible strings only.
- Keyboard and screen-reader behaviour not tested live.

