# Dividend income

- Tab: taxpayer | Section: Incomes | Form id: `dividend-income-taxpayer`
- Component: `C:/us-tax/us-tax-ui/src/app/forms/form-dividend-income-taxpayer.component.ts:108`
- Spouse copy: `dividend-income-spouse` - Separate file (form-dividend-income-spouse.component.ts) with the same sections; default and expanded captures are the same height as the family-head copy (856 / 2,750 px). Wording switches to 'your spouse'; the nominee note swaps 'unless the owner is your spouse' for 'unless the owner is you'. No difference that changes the recommendations; two files to keep in step.
- Purpose: Confirm the dividends your investments paid you in 2026 (from your Forms 1099-DIV) and tell us about the few dividends that are not on one.
- Who needs it: Anyone who owns stocks or mutual funds outside a retirement account (common). The sections after the statements apply to few people: dividends with no form (occasional), nominee, ESOP, K-1 previously taxed earnings, dividends that are not qualified (rare to very rare).
- Proposed name: **Dividends** - Check the dividends from your Forms 1099-DIV. Most people have nothing to type here.
- Placement: stay in Incomes, next to Interest income; consider one 'Interest and dividends' group since both feed the same schedule and share brokers' statements.

## Scores (1 poor - 5 good)

| Area | Score | Why |
|---|---|---|
| layout | 2 | Gate in the first window. In dividend-income-taxpayer.expanded.png: section intros in 16 px black dominate the 12.8 px questions; second-row labels touch the boxes above (y 1063-1092, 1160-1190 on tile 1); money boxes 298 / 460 / 943 px; 13 px browser radios; holding card nested in a section. |
| language | 3 | Plain where it matters ('Most people leave these blank', 'Rarely needed'), but 'nominee', 'ESOP', 'PTEP (Schedule K-3, Part V)', 'surrogate foreign corporation (inversion)', 'payments in lieu of dividends', 'Risk of loss reduced from' and 'names for Schedule B' are expert terms in labels and titles. |
| sections | 3 | Each card is one topic with a noun title; but five rare topics are five full cards, and the first two cards (gate, statements) could be one. |
| flow | 4 | Common first (gate, statements, amounts), rare after, rarest last - the right order. |
| speed | 3 | Statement totals are read and linked; the common path is gate (auto) + one confirmation. Costs: 'Does this amount look correct?' twice, the 'entered every form' confirmation, and about 1,900 px of rare cards to scroll past. |
| relevance | 2 | Four rare cards are open for every dividend owner; they say 'Rarely needed' instead of being closed. |
| consistency | 2 | Mixed build: shared cards and Clear pills, but 13 px browser radios (list-driven screens use 20 px rings), 16 px intros, italic blue computed notes, a red zero pill, bordered date pickers beside borderless money boxes, H6 item titles. |

## Today

Title, a two-line intro, and a card 'Dividend income' with a one-line note and a starred Yes/No at y = 379 (auto-answered Yes when a Form 1099-DIV with this person's SSN is on file). Yes opens 'Dividend statements' (a four-line paragraph in 16 px text, a red pill 'Forms 1099-DIV: 0', a green 'Add a Form 1099-DIV' link and a starred 'Have you entered every Form 1099-DIV you received?'), then - with statements - 'Amounts from your statements' with box 1a and box 1b totals each followed by 'Does this amount look correct?'. Below, four cards are always open: 'Dividends not on a Form 1099-DIV' (two near-identical rows of three boxes), 'Dividends received for someone else (nominee)', 'Dividends from an employee stock ownership plan (ESOP)' and 'Dividends that aren't qualified' (a holding-period calculator and four more amounts). Expanded height 2,750 px, 20 help icons, 9 notes (1,582 characters).

| Section | Opens when | Questions | Remark |
|---|---|---|---|
| Dividend income | always | 1 | Gate in a card with Clear; auto-answered from statements - good. |
| Dividend statements | gate = Yes | 1 | Count pill (red at 0), Add link, and a required confirmation that every form is entered - answerable Yes with zero forms on file. |
| Amounts from your statements | at least one Form 1099-DIV on file | 2 | From code, not seen. Box 1a and 1b totals with per-payer rows and links (good) plus 'Does this amount look correct?' Yes/No under each. |
| Dividends not on a Form 1099-DIV | gate = Yes | 6 | Two rows: 'Dividends with no Form 1099-DIV at all' and 'Other dividends not on an entered Form 1099-DIV', each with 'Of that, qualified dividends' and 'Who paid them (names for Schedule B)'. |
| Dividends received for someone else (nominee) | gate = Yes | 5 | Yes opens two amounts, a penalty note and two 'Will you ...' questions about issuing and filing a Form 1099-DIV. |
| Dividends from an employee stock ownership plan (ESOP) | gate = Yes | 1 | 'Rarely needed.' One 943 px money box. |
| Schedule K-1 dividends from previously taxed earnings (PTEP) | a Schedule K-1 with dividends is on file (or an amount was saved) | 2 | From code, not seen. Properly conditional. |
| Dividends that aren't qualified | gate = Yes | 12 | 'Rarely needed.' Yes opens a per-holding calculator (7 fields per holding) and four expert amounts. |

Counts: sections 8, questions default 1, questions all open 30, help icons 20, notes 9, words all open 575, height default px 856, height expanded px 2750, first question y px 379

## Findings

- **[High / relevance / effort M]** Four rare cards are always open after Yes: 'Dividends not on a Form 1099-DIV' ('Most people leave these blank'), 'Dividends received for someone else (nominee)', 'Dividends from an employee stock ownership plan (ESOP)' ('Rarely needed'), 'Dividends that aren't qualified' ('Rarely needed').
  - Evidence: dividend-income-taxpayer.expanded.png y 875-1400 (tile 0), y 197-1265 (tile 1); findings/incomes.md IN-3
  - Recommendation: One closed 'Less common situations' list ('Tick any that apply'); each tick opens its block. The notes 'Most people leave these blank' / 'Rarely needed' then disappear. (S6, S7)
- **[High / defect / effort S]** With 'Forms 1099-DIV: 0' shown in a red pill, the starred question 'Have you entered every Form 1099-DIV you received? *' can be answered Yes and the form saves - a confirmation of nothing.
  - Evidence: dividend-income-taxpayer.expanded.png y 690-795
  - Recommendation: Remove the confirmation. Empty state: 'No Form 1099-DIV entered yet.' + 'Add a Form 1099-DIV' button + 'My dividends were not on a Form 1099-DIV' (opens that block). (S5, S8, S26)
- **[Medium / speed / effort S]** 'Does this amount look correct?' Yes/No under the box 1a total and again under the box 1b total; No only says 'Open the statement above and correct box 1a there.'
  - Evidence: template statementBoxes block (from code, not seen); findings/incomes.md
  - Recommendation: Show the totals with per-payer rows and 'open' links; no question. (S9, S26)
- **[Medium / layout / effort S]** Section intros are 16 px black paragraphs (up to 4 lines) while questions are 12.8 px grey: the explanation is louder than the question. 'Dividend statements' opens with a 60-word paragraph about boxes 12 and 2a living on other screens.
  - Evidence: dividend-income-taxpayer.expanded.png y 385, 595-650, 938-992; findings/visual_incomes.md VI-10
  - Recommendation: Standard note style (two lines at most); move the 'box 12 / box 2a are on other screens' sentence to help or to a muted line under the totals. (S19, S21)
- **[Medium / sections / effort M]** 'Dividends not on a Form 1099-DIV' has two rows with the same three labels ('... dividends', 'Of that, qualified dividends', 'Who paid them (names for Schedule B)'); the difference - no form issued at all vs a form or broker statement not entered - is explained only in the paragraph above.
  - Evidence: dividend-income-taxpayer.expanded.png y 1028-1160
  - Recommendation: One repeatable row 'Add a dividend that is not on an entered form': Who paid it / Amount / Of that, qualified / tick 'I got a statement for it (not entered)'. One payer per row also gives Schedule B its names cleanly. (S12, S14, S11)
- **[Medium / layout / effort S]** Labels of the second row sit directly under the boxes of the first row (0 px): 'Other dividends not on an entered Form 1099-DIV' under the 0.00 box; same in the nominee and not-qualified grids.
  - Evidence: tile 0 y 1063-1092; tile 1 y 1160-1190, 904-925
  - Recommendation: Standard 20-24 px gap between questions. (S19)
- **[Medium / language / effort S]** Nominee block: 'As a nominee you must give the actual owner a Form 1099-DIV and file it with the IRS, unless the owner is your spouse. A missing or late form can cost up to $340 per form.' then 'Will you give the actual owner a Form 1099-DIV showing their share?' and 'Will you file that Form 1099-DIV with the IRS (with Form 1096 on paper)?' - two promises the return does not need.
  - Evidence: tile 1 y 5-118
  - Recommendation: Keep the two amounts. Replace the two 'Will you' questions with one info line and a link to the IRS instructions; ask 'Is the other owner your spouse?' only if it changes the message. (S21, S26)
- **[Medium / language / effort S]** 'Of your Form 1099-DIV box 1a, dividends paid directly to you from an employee stock ownership plan (ESOP)' in a 943 px box; 'Dividends from a surrogate foreign corporation (inversion)'; 'Payments in lieu of dividends (shares lent out)'; 'Risk of loss reduced from (a put, a short sale - blank if none)'.
  - Evidence: tile 1 y 324-360, 925, 1125-1225
  - Recommendation: See label rewrites; money boxes 160 px. (S14, S15, S20)
- **[Low / other / effort S]** The holding-period calculator shows 'Enter the ex-dividend date and the date acquired.' and 'Not held long enough: $0.00 common (61 of 121 days), $0.00 preferred (91 of 181 days) - taken out of qualified dividends.' in blue italics, before anything is typed.
  - Evidence: tile 1 y 990, 1095
  - Recommendation: Show the result only once dates exist, in the standard result-line style: 'Held 45 days - not long enough. $120 is not qualified.' (S13, S21)
- **[Medium / consistency / effort S]** Yes/No are 13 px browser radios; date fields are bordered pickers 'YYYY-MM-DD' while money boxes are borderless grey; 'Kind of stock' radios run across the full width with 12-word option labels.
  - Evidence: tile 0 y 450, 794; tile 1 y 848, 904
  - Recommendation: Standard Yes/No control; MM/DD/YYYY dates; one field kit. (S15, S16, S17)
- **[Medium / other / effort M]** No overall result: the user never sees 'Total ordinary dividends' and 'Total qualified dividends' after the manual, nominee and not-qualified adjustments, or whether Schedule B will be needed (the intro mentions it).
  - Evidence: template: totals exist only per statement box
  - Recommendation: Result line at the end of the common part: 'Dividends: $2,140 - of which taxed at the lower rate: $1,870'. (S13)
- **[Low / language / effort S]** Intro: 'We use them to figure your ordinary and qualified dividends, and whether Schedule B (Interest and Ordinary Dividends) is needed.'
  - Evidence: tile 0 y 270-292
  - Recommendation: 'We take your dividends from your Forms 1099-DIV. Most people only need to check the totals.' (S1, S20)
- **[Low / validation / effort S]** Qualified-amount check box: 'Qualified dividends are part of the ordinary dividends, not added to them. You can still save. If the IRS finds a difference from the Forms 1099-DIV the payers sent it, it may send a notice (CP2000) asking about it.'
  - Evidence: template qualifiedAdvisoryMessages (from code, not seen)
  - Recommendation: At the field: 'This cannot be more than the dividends on its left.' (S23)
- **[Low / sections / effort S]** Holding cards are H6-titled boxes inside the 'Dividends that aren't qualified' card with Clear + Remove; 'Stock bought or sold near an ex-dividend date' is a label-styled sub-heading followed by a 16 px paragraph.
  - Evidence: tile 1 y 623-1030
  - Recommendation: Standard item card with a content title ('Holding 1 - ACME') and Remove only; plain small sub-heading. (S10, S12)

## Proposed form

1. **Your dividend statements** - shown when: always
   - (statements on file - no question) list per payer: name - ordinary dividends (box 1a) - qualified (box 1b) - open; total line; 'Add another Form 1099-DIV'
   - (none on file) Did you get dividends in 2026 (from stocks, mutual funds or other investments)? - Yes shows 'Add a Form 1099-DIV' and 'My dividends were not on a Form 1099-DIV'
   - _Result line: 'Dividends: $2,140 - of which taxed at the lower rate: $1,870'. Muted line about box 12 and box 2a being counted elsewhere. Schedule K-1 dividends, when on file, appear in the same list marked 'Schedule K-1'._
2. **Less common situations (closed; tick any that apply)** - shown when: dividends exist or step 1 = Yes
   - I got dividends that are not on an entered form
   - Some dividends on my form belong to someone else
   - My company paid me dividends on stock in my employee stock plan (ESOP)
   - Some box 1b dividends do not count as qualified for me (for example, I sold the stock too soon)
   - (only with a Schedule K-1 on file) My Schedule K-3 shows dividends already taxed in an earlier year
   - _Pre-ticked when a saved amount exists._
3. **Dividends not on an entered form** - shown when: tick 1
   - Per row: Who paid it?
   - Amount
   - Of that, qualified (taxed at the lower rate)
   - tick: I got a statement for it (not entered)
   - _'Add another' at the bottom; rows feed the payer list on Schedule B._
4. **Dividends that belong to someone else** - shown when: tick 2
   - How much belongs to the other person?
   - Of that, qualified
   - Is the other owner your spouse?
   - _Info line about giving the owner a Form 1099-DIV (hidden when the owner is the spouse)._
5. **Employee stock plan (ESOP) dividends** - shown when: tick 3
   - Dividends paid straight to you on company stock in your ESOP (part of box 1a)
   - _160 px money field._
6. **Box 1b dividends that are not qualified** - shown when: tick 4
   - Per stock card: Stock name (for your reference) / Dividend (in box 1b) / Ex-dividend date / Date bought / Date sold (optional) / Kind of stock (Common / Preferred paying for periods over 366 days) / protected with a put or short sale: from - until (optional)
   - Other reasons (closed sub-group): dividends on shares you sold short / payments instead of dividends / dividends from a U.S. company that moved abroad / dividends from a foreign company that is not qualified
   - _Result per card once dates exist: 'Held 45 days - not long enough. $120 is not qualified.'_
7. **Schedule K-1 dividends already taxed** - shown when: tick 5 (K-1 with dividends on file)
   - Dividends on a Schedule K-1 that were already taxed in an earlier year (Schedule K-3, Part V)
   - Of that, qualified
   - _List the K-1 dividend rows above the fields (already done)._

## Label rewrites

| Current | Proposed | Why |
|---|---|---|
| Did you have any dividend income in 2026? * | Did you get dividends in 2026 (from stocks, mutual funds or other investments)? | Says what dividends are; drop the separate one-line note above it. |
| Forms 1099-DIV: 0 (red pill) | No Form 1099-DIV entered yet. | Zero in red reads as an error. |
| Have you entered every Form 1099-DIV you received? * | (remove) | Unverifiable; replaced by the visible list. |
| Does this amount look correct? | (remove) | No real answer other than Yes. |
| Dividends with no Form 1099-DIV at all / Other dividends not on an entered Form 1099-DIV | Dividend not on an entered form: Who paid it? / Amount / Of that, qualified (taxed at the lower rate) | One repeatable row instead of two look-alike rows. |
| Who paid them (names for Schedule B) | Who paid it? | The schedule name is our concern. |
| Dividends received for someone else (nominee) | Some dividends on my form belong to someone else | 'Nominee' in help. |
| The other person's share of the dividends | How much belongs to the other person? | Question form. |
| Of your Form 1099-DIV box 1a, dividends paid directly to you from an employee stock ownership plan (ESOP) | Dividends paid straight to you on company stock in your employee stock plan (ESOP) - part of box 1a | Plain first, box reference last. |
| Schedule K-1 dividends from PTEP (Schedule K-3, Part V) | Dividends on a Schedule K-1 that were already taxed in an earlier year (Schedule K-3, Part V) | Earlier finding IN-13 row 17. |
| Does box 1b of your Forms 1099-DIV include dividends that aren't qualified for you? | Some box 1b dividends do not count as qualified for me (for example, I sold the stock too soon) | A tick with the commonest reason. |
| Risk of loss reduced from (a put, a short sale - blank if none) | If you protected this stock with a put or short sale: start date (optional) | Says what it is. |
| Dividends from a surrogate foreign corporation (inversion) | Dividends from a U.S. company that moved abroad (the payer will have told you) | Earlier finding IN-13 row 18. |
| Payments in lieu of dividends (shares lent out) | Payments you got instead of dividends because your broker lent out your shares | Explains 'in lieu'. |

## Notes and help

| Current | Action | Proposed |
|---|---|---|
| Tell us about the dividends you received in 2026: from stocks, mutual funds and other investments. We use them to figure your ordinary and qualified dividends, and whether Schedule B (Interest and Ordinary Dividends) is needed. | shorten | We take your dividends from your Forms 1099-DIV. Most people only need to check the totals. |
| Dividends from stocks and mutual funds are usually reported on Form 1099-DIV (Dividends and Distributions). | cut |  |
| Enter every Form 1099-DIV you received under Statements. Their box amounts are read from there, so there is no need to type them again here. Exempt-interest dividends (box 12) are on Interest income, and capital gain distributions (box 2a) on Capital gains and losses. | shorten | Muted line under the totals: 'Tax-free dividends (box 12) and capital gain payouts (box 2a) are counted under Interest income and Capital gains.' |
| These totals are added from your statements. Check each one; if an amount is wrong, open the statement and correct the box there. | shorten | From your statements. To change an amount, open the statement. |
| Most people leave these blank. The first row is for dividends no Form 1099-DIV was issued for at all (for example from a small private corporation, or under $10 from one payer). The second is for dividends shown on another statement, such as a broker's substitute statement ... | move to help | Under the tick: 'For example, a small private company, or less than $10 from one payer.' |
| As a nominee you must give the actual owner a Form 1099-DIV and file it with the IRS, unless the owner is your spouse. A missing or late form can cost up to $340 per form. | shorten | You must give the other owner a Form 1099-DIV and send a copy to the IRS (not needed if the owner is your spouse). We do not prepare that form. |
| Rarely needed. Leave this blank unless a company paid you dividends directly on its stock held in your employee stock ownership plan. | cut | (the tick wording carries it) |
| Rarely needed. The payer already decides which dividends go in box 1b (qualified). Use this only for box 1b dividends that the IRS rules say aren't qualified for you, such as stock sold too soon. | move to help |  |
| Add each holding whose dividend is in box 1b but that may not have been held long enough. The app counts the days. | keep | Add each stock you may not have held long enough. We count the days. |
| Part of the dividends on a Schedule K-1 can come from a foreign corporation's previously taxed earnings and profits, which aren't taxed again. The partnership or S corporation shows it on Schedule K-3, Part V. Leave these blank if there is none. | shorten | Only if your Schedule K-3, Part V shows dividends that were taxed in an earlier year. |

## Hide when not relevant

| What | Hide when | The app already knows from |
|---|---|---|
| Opening question | a Form 1099-DIV with this person's SSN (or a K-1 with dividends) is on file (already auto-answered) | statement entries 1099-div, K-1 |
| 'Have you entered every Form 1099-DIV' and 'Does this amount look correct?' | always (remove) | statement list |
| Not-on-a-form, nominee, ESOP, not-qualified blocks | their tick is not set and no saved amount | this form |
| K-1 previously-taxed block and its tick | no Schedule K-1 with dividends on file (already coded) | K-1 statements |
| Nominee Form 1099-DIV reminder | the other owner is the spouse | this form |
| 'Until' protection date | no protection start date (already coded) | this form |

## Ask once

| Question | Also asked on | Should live on |
|---|---|---|
| Ordinary and qualified dividend amounts per payer | Form 1099-DIV statements | the statements |
| Exempt-interest dividends (box 12) | Interest income | Interest income reads the statement; nothing to enter here |
| Capital gain distributions (box 2a) | Capital gain/loss | Capital gain/loss reads the statement |
| Nominee amounts (same idea for interest) | Interest income nominee section | each form for its own income type, but one shared wording and layout |
| Child's dividends | dependent tab 'Child's int. & dividends' | the dependent form; no overlap here |

## Fill in for the user

| Field | From | How shown |
|---|---|---|
| Dividend list and totals | Form 1099-DIV boxes 1a and 1b; Schedule K-1 dividend boxes | read-only rows with 'open' links and a total (rows already exist in code) |
| Tick 'dividends not on an entered form' | saved manual amounts | pre-ticked |
| Holding rows | Form 1099-B sales of the same security near the ex-dividend date (possible later) | suggested rows - not for now |

## Input speed

- Typical user: An investor with one or two Forms 1099-DIV from a broker, already entered (estimate of the typical case).
- Today: 0 typed; 3 clicks ('entered every form' Yes, 'look correct' Yes twice); scrolls about 2.5 screens past four rare cards and reads about 400 words (estimate).
- After: 0 typed, 0 clicks; one window with the payer list, the totals and a closed list of five items (estimate).
- Biggest saving: Closing the rare cards and dropping the three confirmations.

## Quick wins

- Remove 'Have you entered every Form 1099-DIV' and both 'Does this amount look correct?'.
- Replace the red zero pill with an empty state and an Add button.
- Collapse the four rare cards into a 'Less common situations' tick list.
- Set section intros in the standard note style and add the missing row gaps.
- Rename labels: nominee, ESOP, PTEP, surrogate foreign corporation, payments in lieu.
- Show holding-period results only after dates are entered.

## Bigger changes

- Per-payer statement list with one total and a result line (ordinary / lower-rate).
- One repeatable 'dividend not on an entered form' row replacing the two fixed rows (a field change - needs sign-off).
- Replace the two nominee 'Will you ...' questions with an information line.
- Merge the spouse file into one component; align the pattern with Interest income.

## Questions for the owner

- May the two nominee 'Will you give / file' questions be removed (they do not change the return)?
- May the two fixed manual rows become one repeatable per-payer row?
- May 'Have you entered every Form 1099-DIV you received? *' be removed, here and on Interest income?

## Possible defects

- 'Have you entered every Form 1099-DIV you received?' accepts Yes while the count is 0.
- Holding calculator prints a result sentence with $0.00 values and the fixed day thresholds before any holding has data.
- Second-row labels touch the boxes above them (missing row gap) in three grids.
- Yes/No radios are 13 px browser controls here but 20 px rings on list-driven screens.

## Suggestions for the standard

- No 'Does this look correct?' confirmations on statement-derived amounts (extend S9).
- Section intro text uses the note style - never larger than the question text.
- Two rows with identical labels are not allowed; make it a repeatable row with a distinguishing choice.

## Tax wording to verify

- 'Taxed at the lower rate' is a gloss for qualified dividends; keep the word 'qualified' beside it because it is the word on Form 1099-DIV box 1b.
- Dividends under $10 from one payer are still income even without a form - keep that example.
- Nominee: the Form 1099-DIV duty does not apply when the other owner is the spouse; the penalty figure changes yearly and should come from reference data if shown.
- Holding period: more than 60 days in the 121-day window for common stock, more than 90 days in the 181-day window for certain preferred stock; days when risk of loss was reduced do not count - the calculator wording must keep these.
- ESOP dividends stay in ordinary dividends but are not investment income for the investment interest limit; the label must not suggest they are removed from income.

## Not checked

- 'Amounts from your statements' and the K-1 block were read from code; the capture had no Form 1099-DIV or K-1.
- Third tile of the expanded capture (footer) not viewed.
- Help texts in data/dividend-income-help.ts not read.
- Spouse file compared by screenshot height and section titles only.
- Keyboard order not tested.

