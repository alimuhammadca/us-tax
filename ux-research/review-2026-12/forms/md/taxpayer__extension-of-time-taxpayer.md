# Extension of time

- Tab: taxpayer | Section: Applications | Form id: `extension-of-time-taxpayer`
- Component: `C:/us-tax/us-tax-ui/src/app/forms/form-extension-of-time.component.ts:61`
- Spouse copy: `extension-of-time-spouse` - Same component. Joint return: one box 'Your spouse's extension payment' with 'Amount your spouse paid' and 'Confirmation or check number' and a pointer to the family head's screen. Separate returns: the spouse's own full set under spouse-prefixed keys. From code; spouse screenshot not opened.
- Purpose: For people who asked the IRS for extra time to file: records any payment made with that request, and helps work out what to pay if you still need to ask.
- Who needs it: Filers who got, or want, the automatic six-month extension. Occasional (estimate: about 1 in 10). For the return itself only the amount paid with the extension matters.
- Proposed name: **More time to file (extension)** - Tell us about an extension you asked for, or get help asking for one. Tax is still due April 15, 2027.
- Placement: move to 'Payments and refund'; when the user still needs to ask, it belongs to the finishing / filing steps (see filing_flow_and_missing.md), not in a list called Applications.

## Scores (1 poor - 5 good)

| Area | Score | Why |
|---|---|---|
| layout | 3 | Good first window; in the open state two box skins sit side by side and a one-select box wastes 135 px. |
| language | 2 | Form 4868 line numbers in four labels; '(line 8 checked)'; 'fiscal year'; the key fact is an amber one-liner. |
| sections | 2 | A box for one select; rare date questions placed before the common money questions. |
| flow | 2 | Mixes two different jobs - 'I already extended and paid' and 'help me extend now' - behind one question worded for the second. |
| speed | 2 | Figures the app already has need two 'Use' clicks; method / date / confirmation number are asked of everyone who pays. |
| relevance | 3 | One gate, as the standard asks; but three rare questions are open for everyone who says Yes. |
| consistency | 3 | Shared frame; select vs text box mismatch; amber text used for a plain fact. |

## Today

Opens well: a two-sentence intro and one question, 'Do you want more time to file the 2026 return?'. Yes shows an amber line ('This app doesn't send anything to the IRS: file Form 4868 or make the extension payment with the IRS by <date>.') and three more boxes: 'Due date' (three Yes/No about living abroad, a disaster and a fiscal year), 'How you will get the extension' (one pick list) and 'Tax and payment' (total tax, total payments, a computed balance, amount paying, how, date, confirmation number). A grey line offers the last computed figures with two 'Use' links.

| Section | Opens when | Questions | Remark |
|---|---|---|---|
| Request the extension | always | 1 | The gate. Its Clear button clears the whole screen. |
| Due date | gate = Yes | 5 | 3 Yes/No (abroad on April 15, disaster, fiscal year) + 2 dates for a fiscal year. All rare. |
| How you will get the extension | gate = Yes | 1 | A box for one select whose label 'Way to get the extension' repeats the title. |
| Tax and payment | gate = Yes | 6 | 2 amounts with '(line 4)', '(line 5)', read-only 'Balance due (line 6)', amount paying '(line 7)', method select (7 options), then date and confirmation number. |

Counts: sections 4, questions default 1, questions all open 12, help icons 11, notes 5, words all open 230, height default px 856, height expanded px 1437, first question y px 346

## Findings

- **[High / flow / effort M]** One question, 'Do you want more time to file the 2026 return?', serves two different people: someone who already filed Form 4868 in April and must record the payment, and someone deciding now. The first group has to answer that they 'want' time and then fill a Form 4868 worksheet (way to get it, total tax estimate, payment method) that no longer matters to them.
  - Evidence: screens/applications/extension-of-time-taxpayer.default.png; component :93-94
  - Recommendation: First ask which case: 'No extension' / 'I already asked for one' / 'I still need to ask'. 'Already asked' needs only the amount paid (and date). (S5,S11,S26)
- **[High / other / effort M]** The most important fact on the page - nothing is sent to the IRS - is a small amber sentence under the radio: 'This app doesn't send anything to the IRS: file Form 4868 or make the extension payment with the IRS by June 15, 2027.' There is no link to IRS Direct Pay or Free File and no 'open Form 4868 to print' action on this screen (a Form 4868 preview exists under Tax Return).
  - Evidence: screens/applications/extension-of-time-taxpayer.expanded.png tile t0 (y about 446); component :95-96; findings/filing_flow_and_missing.md:57
  - Recommendation: A 'What to do next' panel with numbered steps, the deadline in bold, the IRS payment link and a button to open the filled Form 4868. (S13,S21,S24)
- **[Medium / relevance / effort S]** 'Due date' opens for everyone with three rare questions: 'Will you be living and working outside the United States and Puerto Rico on April 15, 2027 (or on military duty there)?', 'Was your filing deadline postponed because of a state or federally declared disaster?', 'Is the tax year a fiscal year (ending on a date other than December 31)?'. A fiscal year is almost unknown for individuals.
  - Evidence: screens/applications/extension-of-time-taxpayer.expanded.png tile t0 (y 533-910); component :99-120
  - Recommendation: Move all three to 'Less common situations' at the end; pre-answer 'abroad' from Address (foreign address) or Foreign income and show it as a fact with 'change'. (S6,S7,S8,S11)
- **[Medium / sections / effort S]** 'How you will get the extension' is a bordered box with a Clear button for a single pick list labelled 'Way to get the extension'.
  - Evidence: screens/applications/extension-of-time-taxpayer.expanded.png tile t0 (y 960-1097); component :122-135
  - Recommendation: Fold into the 'what to do next' step as three plain choices; no box of its own. (S10)
- **[Medium / language / effort S]** Labels carry Form 4868 line numbers: 'Total 2026 tax (line 4)', 'Total 2026 payments (line 5)', 'Balance due (line 6)', 'Amount paying with the extension (line 7)'. The deadline note says 'Due June 15, 2027 without asking; Form 4868 filed by then (line 8 checked) extends filing to October 15.'
  - Evidence: component :142-144, :154, :298
  - Recommendation: 'Your best estimate of your total 2026 tax', 'Tax already paid for 2026', 'Still to pay', 'How much are you paying with the extension?'. Line numbers in help. (S14,S20)
- **[Medium / prefill / effort S]** The app knows the tax and payments so far, but shows them as a sentence with two links: 'From the last computed return: total tax (Form 1040 line 24a) $116.00 Use; payments (line 33 without Schedule 3 line 10) $78.00 Use'. The boxes stay empty and 'Balance due' shows '-'.
  - Evidence: screens/applications/extension-of-time-taxpayer.expanded.png tile t0 (y 1210-1275); component :147-152
  - Recommendation: Fill both boxes from the return so far, marked 'from your return so far - change', so the balance shows at once. (S9,S13,S26)
- **[Medium / speed / effort S]** Anyone paying must also pick 'How it is paid' from seven options (including 'EFTPS' and 'Digital wallet (Click to Pay, PayPal, Venmo)'), a payment date and a 'Confirmation or check number'. Only the amount reaches the return (Schedule 3 line 10 / Form 1040 payments) as far as the screen shows.
  - Evidence: component :30-38, :154-166
  - Recommendation: Mark method, date and confirmation number '(optional, for your records)' or drop them if the calculation does not use them. (S18,S26)
- **[Medium / consistency / effort M]** Selects are white, bordered, 39 px, radius 6 and 621 or 298 px wide; money boxes next to them are grey, borderless, 41 px, radius 8. Date boxes add a bordered calendar button to a grey box with placeholder 'YYYY-MM-DD'.
  - Evidence: screens/applications/extension-of-time-taxpayer.expanded.png tile t0 (y 1040-1350); metrics controlHeights 41 x5 / 39 x2
  - Recommendation: One field skin; MM/DD/YYYY. (S15,S16)
- **[Low / other / effort S]** The Clear button of the first box ('Request the extension') clears every answer on the screen (clearAll), not just that box. Answering No also clears everything, after a confirm ('Answer No? The extension answers on this screen will be cleared.').
  - Evidence: component :91, :398-406, :416
  - Recommendation: Remove Clear from the gate box; keep the confirm on No and offer undo. (S10,S24)
- **[Low / language / effort S]** The intro leads with a form number: 'Form 4868 gives you until October 15, 2027 to file the 2026 return - but not more time to pay.'
  - Evidence: data/extension-of-time-help.ts:31-34
  - Recommendation: 'You can get until October 15, 2027 to file - but any tax is still due April 15, 2027.' (S1,S20)
- **[Low / validation / effort S]** Warnings appear as amber sentences below the fields: 'The payment is $X less than the balance due. Interest runs on the unpaid tax from April 15, 2027, and a late payment penalty applies unless at least 90% of the total tax is paid by then.' Useful content, but no positive state ('This covers the balance').
  - Evidence: component :169-172 (from code, not seen)
  - Recommendation: Keep the content; add a result line for both cases. (S13,S23)
- **[Low / relevance / effort S]** The disaster question has no follow-up and no visible effect on the dates shown (the deadline line only reacts to the abroad answer).
  - Evidence: component :107-109, :293-300
  - Recommendation: Either show what changes ('your Form 4868 will have the disaster box ticked') or move to 'less common' with that explanation. (S13)

## Proposed form

1. **Extension?** - shown when: always
   - Did you ask the IRS for more time to file your 2026 return? No / Yes, I already asked / Not yet - I need to
   - _One question in the first window. 'No' ends the screen._
2. **What you paid (already asked)** - shown when: step 1 = already asked
   - How much did you pay with the extension request? ($, 0 if nothing)
   - Date paid (optional)
   - Which form? Form 4868 (most people) / Form 2350 (waiting to qualify for the foreign income exclusion)
   - _This is all the return needs. The Form 2350 amount comes here from 'Other payments / credits'._
3. **Work out what to pay (need to ask)** - shown when: step 1 = not yet
   - Your best estimate of your total 2026 tax - filled from the return so far
   - Tax already paid for 2026 - filled
   - Still to pay - shown
   - How much will you pay with the extension?
   - _Result line: 'This covers the balance' or 'You will owe interest on $X from April 15'._
4. **What to do next (need to ask)** - shown when: step 1 = not yet
   - How will you ask for it? Pay online and mark it 'extension' / E-file Form 4868 / Mail Form 4868
   - _Panel with the deadline, IRS link, and 'Open your Form 4868'. After the user has done it, a button 'I've done this' moves them to step 2._
5. **Less common situations** - shown when: collapsed, after steps 2-4
   - Living and working abroad on April 15, 2027? (pre-answered from Address / Foreign income)
   - Deadline postponed by a declared disaster?
   - Tax year ends on a date other than December 31? -> begin / end dates

## Label rewrites

| Current | Proposed | Why |
|---|---|---|
| Extension of time | More time to file (extension) | Says what it gives. |
| Do you want more time to file the 2026 return? | Did you ask the IRS for more time to file your 2026 return - or do you need to? | Covers both cases; three answers. |
| Will you be living and working outside the United States and Puerto Rico on April 15, 2027 (or on military duty there)? | On April 15, 2027, will you be living and working outside the U.S. and Puerto Rico (or serving there in the military)? | Date first; same meaning. |
| Is the tax year a fiscal year (ending on a date other than December 31)? | Does your tax year end on a date other than December 31? (very unusual) | Plain; signals rarity. |
| Way to get the extension | How will you ask for it? | Plain. |
| Pay electronically and say it is for an extension (no Form 4868 to file) | Pay online and mark the payment 'extension' - no form needed | Shorter. |
| Total 2026 tax (line 4) | Your best estimate of your total 2026 tax | It is an estimate; no line number. |
| Total 2026 payments (line 5) | Tax already paid for 2026 (taken out of pay + payments you sent) | Explains 'payments'. |
| Balance due (line 6) | Still to pay | Plain. |
| Amount paying with the extension (line 7) | How much are you paying with the extension? | Question. |
| How it is paid | How did you pay? (optional) | Optional record. |
| Confirmation or check number | Confirmation or check number (optional) | Optional. |

## Notes and help

| Current | Action | Proposed |
|---|---|---|
| Form 4868 gives you until October 15, 2027 to file the 2026 return - but not more time to pay. Saving here doesn't send anything to the IRS: file Form 4868 or make an extension payment with the IRS by April 15, 2027. | shorten | An extension gives you until October 15, 2027 to file. Tax is still due April 15, 2027. TaxBeans does not send the request - you do (steps below). |
| This app doesn't send anything to the IRS: file Form 4868 or make the extension payment with the IRS by June 15, 2027. | merge | Part of the 'What to do next' panel. |
| Due June 15, 2027 without asking; Form 4868 filed by then (line 8 checked) extends filing to October 15. Interest on tax not paid by April 15 still runs. | shorten | Because you are abroad you have until June 15, 2027 without asking. Ask by then to get until October 15. Interest still starts April 15. |
| From the last computed return: total tax (Form 1040 line 24a) $116.00 Use; payments (line 33 without Schedule 3 line 10) $78.00 Use | merge | Fill the boxes; note under them: 'From your return so far - change if you expect more income.' |
| A fiscal year Form 4868 must be filed on paper. | keep |  |

## Hide when not relevant

| What | Hide when | The app already knows from |
|---|---|---|
| Due-date questions | Default; show the abroad one only when Address is foreign or Foreign income is in use | address-taxpayer (foreign address), foreign-earned-income-taxpayer |
| Worksheet (tax, payments, method) | User says the extension was already requested | this form |
| Spouse copy on a joint return | Nothing paid separately by the spouse - fold 'my spouse paid separately' into the family head's screen | Filing status |

## Ask once

| Question | Also asked on | Should live on |
|---|---|---|
| Living abroad on the due date | Address (foreign address), Foreign income (tax home abroad) | Address / Foreign income; shown here as a fact |
| Extension payment | Other payments / credits ('Amount paid with Form 2350') | This screen for both forms |

## Fill in for the user

| Field | From | How shown |
|---|---|---|
| Total 2026 tax | Last computed return (Form 1040 total tax) | Filled, 'from your return so far - change' |
| Tax already paid | Last computed return (payments without the extension payment) | Filled, same marking |
| Abroad on April 15 | Address / Foreign income | Fact with 'change' |

## Input speed

- Typical user: Someone who filed Form 4868 in April with a $500 payment and is now finishing the return
- Today: Estimate: 1 click Yes, read the amber line, skip 3 due-date questions, 1 select, 2 'Use' clicks, type 1 amount, 1 select, 1 date, 1 confirmation number - about 8 actions, 2 screens of scrolling.
- After: Estimate: 1 click, 1 amount typed, Save.
- Biggest saving: Separating 'already asked' from 'need to ask'.

## Quick wins

- Fill tax and payments from the computed return.
- Move the three due-date questions to 'less common'.
- Remove line numbers from labels.
- Mark method / date / confirmation as optional.
- Drop the Clear button on the gate box.

## Bigger changes

- Three-way first question and two paths.
- A 'what to do next' panel with links and the printable Form 4868.
- Take the Form 2350 payment in here.

## Questions for the owner

- Does the calculation use payment method, payment date or confirmation number? If not, may they become optional or go?
- May the Form 2350 payment move here from 'Other payments / credits'?
- Should the app link to IRS Direct Pay / Free File for the extension itself?

## Possible defects

- The 'Clear' button on 'Request the extension' clears the whole screen (clearAll) - wider than it looks.
- The disaster answer has no visible effect on any date shown on the screen.

## Suggestions for the standard

- A pattern for 'things you must do outside the app': a next-steps panel with deadline, link and a done tick.
- A rule that values the app can compute are filled in, not offered as 'Use' links.

## Tax wording to verify

- Out of the country: the 2-month automatic extension is for those living AND with main place of work outside the U.S. and Puerto Rico, or in military service outside them, on the due date - keep both conditions.
- An extension to file is not an extension to pay; interest runs from April 15 even for those abroad (the screen already says this).
- Form 2350 is a different extension (to meet the foreign-income tests); if merged here, keep its name visible.
- Due dates must come from tax-year.ts (weekend / holiday rule).

## Not checked

- Whether the backend reads payment method / date / confirmation number.
- Help texts read only for the disaster item.
- Underpayment and mismatch warnings not captured (from code).
- words_all_open is an estimate; the '1 in 10' share is my estimate.

