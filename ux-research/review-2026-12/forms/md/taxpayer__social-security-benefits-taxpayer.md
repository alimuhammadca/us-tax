# Social Security benefits

- Tab: taxpayer | Section: Incomes | Form id: `social-security-benefits-taxpayer`
- Component: `C:/us-tax/us-tax-ui/src/app/forms/form-social-security-benefits-taxpayer.component.ts:88`
- Spouse copy: `social-security-benefits-spouse` - Separate file (form-social-security-benefits-spouse.component.ts) that has drifted: its statements section is titled '<Spouse's> Social Security statements' and does NOT ask 'Did you get a Form SSA-1099?' / 'Have you entered it under Statements?' (nor the RRB pair); section order and rendering differ (terrorist-attack section hand-written, treaty sections from a list). Expanded capture 2,340 px vs 3,137 px. 'Filing separately' and the lived-with-spouse fact appear on both copies. The back-payment rows on either copy have a 'Whose benefits' selector listing both spouses, so a back payment can be entered on either tab.
- Purpose: Confirm the Social Security or railroad retirement benefits you got in 2026 so we can work out how much of them, if any, is taxed.
- Who needs it: Anyone who got a Form SSA-1099 or RRB-1099: retirees, people on disability, survivors (common among older filers, occasional overall). The extra sections apply to very few: back payments for earlier years (occasional), repayments over $3,000, foreign benefits, citizens living abroad (rare to very rare).
- Proposed name: **Social Security benefits** - Check the benefit statements you entered. Most people have nothing else to do here.
- Placement: stay in Incomes. Show it near the top for people aged 62+ or with an SSA-1099 on file; for others keep it available but lower.

## Scores (1 poor - 5 good)

| Area | Score | Why |
|---|---|---|
| layout | 3 | Shared card kit, gate in the first window. Section intros are pale grey on white (hard to read in social-security-benefits-taxpayer.expanded.png y 557-603, 1134, 1347); a 943 px money box; three chained questions side by side; 48 px gaps make 3,137 px for 28 controls. |
| language | 4 | The plainest wording in the batch: 'Did your 2026 benefits include a back payment for an earlier year?', 'Amount for that year', 'That year's income, not counting Social Security'. Weak spots: 'figure the tax', 'The same in U.S. dollars - only to use the payment-date rates instead', the long terrorist-attack title. |
| sections | 3 | Clear noun titles; but the back-payment gate and its rows are separated by three unrelated cards, and three rare cards have equal weight with the common ones. |
| flow | 3 | Gate -> statements -> extras is right. Inside statements, five questions precede nothing; back-payment rows come after 'Living abroad'. |
| speed | 4 | With statements on file the typical user answers nothing more than the gate (already answered). Without statements, five Yes/No stand between the user and the 'Add a Form SSA-1099' action. |
| relevance | 2 | Four rare cards (separate filing when status unknown, terrorist-attack disability, Canada / Germany, living abroad) are open for every beneficiary; only the repayment card is truly conditional. |
| consistency | 3 | Shared kit, but the family-head and spouse copies differ in questions and height; red 'count' pills exist only here and on a few hand-built screens; item card has Clear + Remove. |

## Today

Title, a two-line intro ('Up to 85% of them can be taxed ...') and a card with one starred Yes/No at y = 346; with a statement on file it is answered Yes with the reason. Yes opens 'Social Security statements' - with nothing on file: two red pills 'Forms SSA-1099: 0' / 'Forms RRB-1099: 0', two green 'Add' links and five Yes/No questions about whether forms were received and entered. Then five more cards, all open: 'Filing separately', 'Back payments for earlier years' (3 chained Yes/No laid out side by side), 'Disability payments for terrorist-attack or military-action injuries (rare)' (a 943 px money box), 'Social security from Canada or Germany', 'Living abroad as a U.S. citizen', and, when a back payment is chosen, 'Back payment by year' with 10-11 fields per year. Section intros are printed in pale grey. Expanded height 3,137 px, 29 help icons.

| Section | Opens when | Questions | Remark |
|---|---|---|---|
| Social Security benefits | always | 1 | Gate; auto-answered Yes from a Form SSA-1099 / RRB-1099 with this person's SSN - good. |
| Social Security statements | gate = Yes | 5 | With statements on file: a linked list with amounts and three confirmation lines (good). With none: red count pills and five Yes/No ('Did you get a Form SSA-1099?', 'Have you entered it under Statements?', same for RRB, 'Have you entered every ... you got? *'). |
| Filing separately | gate = Yes and filing status is married filing separately or not yet known; replaced by a one-line note when Filing status already has the answer | 1 | Shown in the capture because the test account's filing status was not set. |
| Back payments for earlier years | gate = Yes | 3 | Three dependent Yes/No shown in three columns on one row. |
| Disability payments for terrorist-attack or military-action injuries (rare) | gate = Yes | 1 | Always open; one money box 943 px wide. |
| Social security from Canada or Germany | gate = Yes | 4 | Always open; Yes reveals country, amount in foreign currency, optional U.S. dollar amount. |
| Living abroad as a U.S. citizen | gate = Yes | 5 | Always open; lists eight countries in the intro. |
| Benefits repaid for an earlier year | net repayment over $3,000 detected from the statements | 6 | From code, not seen. Appears only when needed - good; asks six figures from last year's return. |
| Back payment by year | back payment = Yes | 11 | Placed three cards below its gate; item card inside a section card; 'Earlier year 1' with Clear + Remove. |

Counts: sections 8, questions default 1, questions all open 28, help icons 29, notes 9, words all open 560, height default px 856, height expanded px 3137, first question y px 346

## Findings

- **[High / relevance / effort S]** Three rare cards are open for everyone who got benefits: 'Disability payments for terrorist-attack or military-action injuries (rare)', 'Social security from Canada or Germany', 'Living abroad as a U.S. citizen' (intro lists Canada, Egypt, Germany, Ireland, Israel, Italy, Romania, United Kingdom).
  - Evidence: social-security-benefits-taxpayer.expanded.png tile 1 y 150-920
  - Recommendation: One closed 'Less common situations' list at the end with three ticks; each tick opens its questions. (S6, S7)
- **[High / speed / effort S]** With no statement on file the user meets red pills 'Forms SSA-1099: 0' 'Forms RRB-1099: 0' and then 'Did you get a Form SSA-1099?', 'Have you entered it under Statements?', 'Did you get a Form RRB-1099?', 'Have you entered it under Statements?', 'Have you entered every Form SSA-1099 and Form RRB-1099 you got? *' - the app knows the answer to three of the five (nothing is entered).
  - Evidence: social-security-benefits-taxpayer.expanded.png y 625-1000; findings/incomes.md IN-6
  - Recommendation: Empty state: 'No benefit statement entered yet.' with two buttons 'Add Form SSA-1099' / 'Add Form RRB-1099 (railroad)'. Drop all five questions (the spouse copy already lives without four of them). (S5, S8, S26)
- **[Medium / accessibility / effort S]** Section intros are light grey text on white: 'Add each Form SSA-1099 ... We take the amounts from them.', 'Supplemental Security Income (SSI) isn't taxed ...', 'On a separate return, more of your benefits are taxed ...'.
  - Evidence: social-security-benefits-taxpayer.expanded.png y 557-603, 1134, 1347 (contrast judged by eye, not measured)
  - Recommendation: Use the standard note colour with at least 4.5:1 contrast. (S22)
- **[Medium / flow / effort S]** 'Back payments for earlier years' holds the three gate questions; the rows they open ('Back payment by year') appear at the bottom of the page after 'Disability payments ...', 'Social security from Canada or Germany' and 'Living abroad as a U.S. citizen'.
  - Evidence: tile 0 y 1285; tile 1 y 970
  - Recommendation: Put the year rows directly under the questions that open them, in the same section. (S6, S11)
- **[Medium / layout / effort S]** The three back-payment questions depend on each other but are laid out left to right in one row, so the third ('Does your Social Security or Railroad Retirement Board notice show how much is for each year?') appears beside its parent rather than under it.
  - Evidence: tile 0 y 1393; tile 1 y 5-60
  - Recommendation: One question per row in reading order; the next appears only after a Yes. (S6, S11, S2)
- **[Medium / language / effort M]** 'Do you want to figure that part using the earlier year's income?' asks the user to choose a method they cannot judge; the section intro says only 'This can lower your tax.'
  - Evidence: form-social-security-benefits-taxpayer.component.ts:710-713
  - Recommendation: Do not ask: work it out both ways once the year rows are filled and use the lower tax, saying which was used. If the choice must stay, word it 'Use the method that taxes the back payment as if you got it in the earlier year?'. (S13, S20, S26)
- **[Medium / speed / effort M]** Each 'Earlier year' row asks eight figures from that year's return (other income, tax-exempt interest, adjustments, benefits, taxable benefits, income left out, filing status, lived with spouse). For last year the app may hold the uploaded prior-year Form 1040.
  - Evidence: tile 1 y 1090-1400; template lump-sum rows; lumpSumFilledNote exists in code
  - Recommendation: Fill the row from the prior-year return when the year matches and say so; for older years keep the labels with their line numbers (they are good). (S9, S26)
- **[Medium / relevance / effort M]** 'Whose benefits *' with a 'Select owner' list appears in each year row on the family-head tab; the form is already per person.
  - Evidence: tile 1 y 1127-1180
  - Recommendation: Remove the selector; a row on your tab is yours, on the spouse tab your spouse's. (S8, S26)
- **[Low / validation / effort S]** 'Year the payment is for *' is a number box prefilled '2025' (placeholder look); a row could take any number.
  - Evidence: tile 1 y 1175
  - Recommendation: A short list of years (2025 back to about 2019) or a 4-digit field with a range check. (S15, S23)
- **[Low / layout / effort S]** The terrorist-attack amount is a 943 px wide money box; the U.S. dollar override 'The same in U.S. dollars - only to use the payment-date rates instead' wraps under the first row on its own.
  - Evidence: tile 1 y 255-295, 567-640
  - Recommendation: Money fields 160 px; hide the override behind 'use my own exchange rate'. (S15, S6)
- **[Medium / relevance / effort S]** 'Filing separately' card is shown while the filing status is unknown, asking 'Did you live with your spouse at any time in 2026?' of people who may be single.
  - Evidence: tile 0 y 1070-1235; template condition isMfs || filingStatusUnknown
  - Recommendation: When filing status is not yet set, show one line 'Set your filing status first' with a link, not the question. (S7, S8)
- **[Medium / other / effort M]** No result: the intro says 'Up to 85% of them can be taxed' but the form never shows the benefit total or the taxed part.
  - Evidence: screenshot; template has per-statement amounts but no total
  - Recommendation: Total line under the statements ('Benefits in 2026: $21,600') and, after Compute, 'Taxed part: $4,300'. (S13)
- **[Medium / consistency / effort M]** Spouse copy is a different file with different questions (no 'Did you get a Form SSA-1099?' pair) and a different height.
  - Evidence: findings/incomes.md IN-23; spouse capture 2,340 px
  - Recommendation: One component for both people. (S1)
- **[Low / language / effort S]** Gate: 'Did you get Social Security or railroad retirement benefits in 2026 (including social security from Canada or Germany)? *' - the bracket makes every retiree read about two foreign systems.
  - Evidence: screenshot y 384
  - Recommendation: Drop the bracket; cover it in 'Less common' and in help. (S14, S20)

## Proposed form

1. **Your benefit statements** - shown when: always
   - (statements on file - no question) list: Form SSA-1099 - $21,600 - open; total line; 'Add another statement'
   - (none on file) Did you get Social Security or railroad retirement benefits in 2026? - Yes shows 'Add Form SSA-1099' / 'Add Form RRB-1099 (railroad)'
   - _Total: 'Benefits in 2026: $21,600'. After Compute: 'Taxed part: $4,300'. One muted line: 'SSI payments are not taxed - leave them out.'_
2. **Lived with your spouse (only for married filing separately)** - shown when: filing status = married filing separately AND Filing status has no lived-apart answer
   - Did you live with your spouse at any time in 2026?
   - _Otherwise a read-only line 'From Filing status: lived apart all year - change'. Nothing shown for other statuses; if status is not set, a link to set it._
3. **Back payment for an earlier year** - shown when: benefits exist; pre-opened when the SSA-1099 description shows amounts for earlier years (if the statement entry captures box 3 detail)
   - Did your 2026 benefits include a back payment for an earlier year?
   - (Yes) Does your statement show how much was for each earlier year?
   - (Yes) per year card: Which year? / Amount for that year / That year's income, not counting Social Security / tax-exempt interest / adjustments to income / benefits on that return / taxable benefits on that return / income left out (usually 0) / filing status / (if separate) lived with spouse that year
   - _Year cards sit right under the questions. Prior-year card prefilled from the uploaded 2025 return. Result line: 'Using the earlier-year method saves $X' or 'No saving - we used the normal method'._
4. **Benefits you paid back for an earlier year** - shown when: statements show a net repayment over $3,000 (already coded)
   - Your 2025 benefits (box 5)
   - Taxable benefits on your 2025 return
   - Taxable income on your 2025 return
   - Tax-exempt interest on your 2025 return
   - Filing status on your 2025 return
   - (if separate) Did you live apart from your spouse all of 2025?
   - _Prefill all six from the uploaded 2025 return when present._
5. **Less common situations (closed; tick any that apply)** - shown when: benefits exist
   - I got social security from Canada or Germany -> Which country? / Amount in that currency / (optional) amount in U.S. dollars
   - I am a U.S. citizen and lived in another country in 2026 -> Which country? / (Italy) Are you also a citizen of Italy? / Did you live there all of 2026? / Benefits received while you lived there
   - Part of my benefits is disability pay for injuries from a terrorist attack or military action -> Amount (part of box 5)
   - _A foreign-benefit tick must also work when there is no U.S. statement (the opening question then counts as Yes)._

## Label rewrites

| Current | Proposed | Why |
|---|---|---|
| Did you get Social Security or railroad retirement benefits in 2026 (including social security from Canada or Germany)? * | Did you get Social Security or railroad retirement benefits in 2026? | Foreign systems move to 'Less common'. |
| Forms SSA-1099: 0 / Forms RRB-1099: 0 (red pills) | No benefit statement entered yet. | A count of zero in red reads as an error. |
| Have you entered every Form SSA-1099 and Form RRB-1099 you got? * | (remove) | Cannot be checked and blocks nothing useful; the statement list shows what is entered. |
| Did your 2026 benefits include a back payment for an earlier year? | Did your 2026 benefits include a back payment for an earlier year? (box 3 of Form SSA-1099 lists it) | Keep; add where to look. |
| Do you want to figure that part using the earlier year's income? | (not asked - we use whichever way gives the lower tax) | A method choice the user cannot judge. |
| Does your Social Security or Railroad Retirement Board notice show how much is for each year? | Does your statement show how much was for each earlier year? | Shorter. |
| Disability payments for terrorist-attack or military-action injuries (rare) | Part of my benefits is disability pay for injuries from a terrorist attack or military action | A tick in 'Less common'. |
| The same in U.S. dollars - only to use the payment-date rates instead | Amount in U.S. dollars (optional - only if you want to use your own exchange rates) | Clearer condition. |
| 2026 benefits after repayments, in Canadian dollars or euros | Benefits you got in 2026, in Canadian dollars / euros (after anything you paid back) | Currency follows the country chosen. |
| Are you a U.S. citizen who lived outside the United States in 2026? | I am a U.S. citizen and lived in another country in 2026 | A tick in 'Less common'. |
| Whose benefits * / Select owner | (remove) | The tab already says whose. |
| Income left out that year: foreign earned income (Form 2555), adoption benefits (Form 8839), American Samoa (Form 4563) or Puerto Rico | Income you left out that year (foreign earned income, employer adoption benefits, American Samoa or Puerto Rico income) - usually 0 | Form numbers to muted text; tells most users it is zero. |
| Net benefits on the 2025 Form SSA-1099 (box 5) | Your 2025 benefits (2025 Form SSA-1099, box 5) | Plain first, source second. |

## Notes and help

| Current | Action | Proposed |
|---|---|---|
| Tell us about the Social Security and railroad retirement benefits you got in 2026. Up to 85% of them can be taxed, depending on the other income on the return. | shorten | We take your benefits from your Form SSA-1099. Part of them may be taxed, depending on your other income. |
| Add each Form SSA-1099 (Social Security Benefit Statement) and Form RRB-1099 (Payments by the Railroad Retirement Board) you got. We take the amounts from them. | shorten | Add each benefit statement you got. (Shown only in the empty state.) |
| Supplemental Security Income (SSI) isn't taxed and isn't on Form SSA-1099, so leave it out. | keep | SSI payments are not taxed - leave them out. |
| We answered Yes because a Form SSA-1099 or RRB-1099 with your SSN is entered. | keep | Open because you entered a Form SSA-1099. |
| If part of your 2026 benefits was a back payment for an earlier year, you can choose to figure the tax on that part as if you got it in that year. This can lower your tax. | shorten | A back payment can be taxed as if you got it in the earlier year when that is lower. We check both. |
| Add one row for each earlier year the payment covers. The amounts are on the Social Security or Railroad Retirement Board notice; the other figures are on that year's return. | keep | Add each earlier year. The amount is on your statement; the rest is on that year's tax return. |
| A U.S. citizen living in Canada, Egypt, Germany, Ireland, Israel, Italy, Romania or the United Kingdom doesn't pay U.S. tax on their Social Security benefits. | move to help | Shown only after the tick; the country list becomes the pick-list. |
| You paid back more than $3,000 beyond what you got in 2026. The tax on it comes back as a deduction or as a credit; we figure both and use the one that saves more. We need these figures from the 2025 return. | shorten | You paid back more than you got in 2026. You get that tax back; we use whichever way saves more. We need a few numbers from your 2025 return. |

## Hide when not relevant

| What | Hide when | The app already knows from |
|---|---|---|
| Opening question | a Form SSA-1099 / RRB-1099 with this person's SSN is on file (already auto-answered; show the list instead) | statement entries ssa-1099 / rrb-1099 |
| 'Did you get a Form ...' / 'Have you entered it' / 'entered every' questions | always (remove); the statement count answers them | statement entries |
| Lived with your spouse | filing status is not married filing separately, or Filing status already has the lived-apart answer (partly coded) | filing-status form |
| Year rows | back payment not Yes (already coded) | this form |
| Repaid-benefits section | no net repayment over $3,000 on the statements (already coded) | SSA-1099 box 4 / box 5 |
| Canada / Germany, living abroad, terrorist-attack disability | their tick is not set | this form; a foreign address on the Address form could pre-tick 'lived in another country' |
| 'Whose benefits' selector | always | person tab |

## Ask once

| Question | Also asked on | Should live on |
|---|---|---|
| Did you live with your spouse at any time in 2026? | Filing status (lived apart); the form already defers to it when answered | Filing status |
| Benefit amounts | Form SSA-1099 / RRB-1099 statements | the statements |
| Last year's filing status, taxable income, tax-exempt interest, taxable benefits | Last year 1040 upload (Personal) | the prior-year return import |
| U.S. citizen living abroad / country of residence | Address; Foreign income; Tax treaty positions | Address (country), read here |

## Fill in for the user

| Field | From | How shown |
|---|---|---|
| Benefit list and total | Form SSA-1099 box 5, Form RRB-1099 net amount | read-only rows with links (already done) plus a total |
| 2025 figures for the repayment section and the 2025 back-payment row | uploaded 2025 Form 1040 (lines 2a, 6a, 6b, 9, 10, 15, filing status) | filled, 'from your 2025 return - change' (a filled note already exists in code) |
| Year the payment is for | default to last year | preselected in a short list |
| Lived with spouse | Filing status | read-only line with 'change' link (already done when answered) |

## Input speed

- Typical user: A retiree with one Form SSA-1099 already entered, filing jointly or single (estimate of the typical case).
- Today: 0 typed, 0-1 clicks; but scrolls about 3 screens past four rare cards to be sure nothing is missed, reading about 300 words (estimate). Without a statement: 5 extra Yes/No clicks.
- After: 0 typed, 0 clicks; one window showing the statement, the total and two closed items (estimate).
- Biggest saving: Closing the three rare cards and removing the five statement questions.

## Quick wins

- Remove the five 'did you get / have you entered' questions and the red zero pills; show an empty state with two Add buttons.
- Move 'Back payment by year' directly under its gate questions and stack the three questions vertically.
- Collapse the three rare cards into a 'Less common situations' tick list.
- Darken the section intro text.
- Remove 'Whose benefits' from year rows.
- Shorten the gate (drop the Canada / Germany bracket).

## Bigger changes

- Add a total line and, after Compute, the taxed part.
- Decide the back-payment method automatically and report the saving.
- Prefill prior-year figures from the uploaded 2025 return.
- Merge the spouse file into one component.

## Questions for the owner

- May the app choose the back-payment (lump-sum) method automatically when it lowers the tax, instead of asking? The IRS worksheets let the taxpayer choose; choosing the lower result seems safe but is a product decision.
- May 'Have you entered every Form SSA-1099 and Form RRB-1099 you got? *' (a required confirmation) be removed?
- Should the SSA-1099 statement screen capture the box 3 breakdown by year so the back-payment rows can be started from it?

## Possible defects

- With no filing status set, the 'Filing separately' card shows to every beneficiary (condition includes filingStatusUnknown).
- 'Back payment by year' renders far from its gate, after two unrelated cards.
- Section intro text appears lighter than other notes on this screen (possible contrast failure; not measured).
- A back-payment row has an owner selector, so the same back payment could be entered on both the family-head and spouse tabs (from code; whether the backend dedupes was not checked).
- Spouse copy lacks questions the family-head copy asks (drift).

## Suggestions for the standard

- Empty state for a statement-driven form: say what is missing and offer the Add button(s); never ask whether a statement was received or entered.
- A question that opens rows must be immediately followed by those rows.
- When the user is offered a choice between two computation methods, default to 'use the better one' and show the difference.

## Tax wording to verify

- The back-payment (lump-sum election) method is an election in Publication 915; if automated, the return must still mark the election the way the instructions require (the 'D' / lump-sum box next to line 6).
- Railroad retirement: only the Social Security equivalent part (Form RRB-1099) belongs here; other railroad pensions (RRB-1099-R) are pension income - keep the form names exact.
- Canada / Germany benefits are treated as U.S. Social Security only for U.S. residents; wording must keep 'when you live in the United States'.
- The treaty country list for citizens abroad and the Italy citizenship condition come from Publication 915 and must not be shortened.
- Married filing separately: the harsher rule applies if the spouses lived together at ANY time in the year.

## Not checked

- State with statements on file (linked list, confirmation lines) and the 'Benefits repaid for an earlier year' section were read from code; the capture had no statements.
- Third tile of the expanded capture (rest of the year row and footer) not viewed.
- Help texts in data/social-security-help.ts not read.
- Whether the SSA-1099 statement stores box 3 detail.
- Contrast of the pale intro text not measured.

