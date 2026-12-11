# Foreign assets (Form 8938)

- Tab: taxpayer | Section: Applications | Form id: `form-8938`
- Component: `C:/us-tax/us-tax-ui/src/app/forms/form-form-8938.component.ts:40`
- Purpose: Lists bank accounts and investments you hold outside the United States, which must be reported when their total value is large.
- Who needs it: People with foreign accounts or assets worth more than the IRS limit - from code: $50,000 on December 31 or $75,000 at any time for a single filer living in the U.S., double for a joint return, $200,000 / $300,000 living abroad. Rare - mostly immigrants, expatriates and people with family assets abroad.
- Proposed name: **Foreign accounts and investments** - Only if you had money or investments held outside the United States in 2026.
- Placement: move to a 'Foreign' group with Foreign income, Foreign tax credit and Tax treaty positions (or list only when something foreign is on the return) - it is not a payment, a refund or an application.

## Scores (1 poor - 5 good)

| Area | Score | Why |
|---|---|---|
| layout | 2 | Good first window; then every card is fully open (about 1,050 px per account), three-column rows of 298 px boxes with wrapped labels that knock boxes out of line, one cut-off pick list. |
| language | 2 | 'GIIN', 'issuer or counterparty', 'U.S. person', 'bona fide resident', 'Forms 5471 (line 17)', 'Part III', 'Part IV'. |
| sections | 3 | One card per account is right; but no summary line, and the verdict sits in the first box far from the cards that feed it. |
| flow | 2 | All details are asked before the user learns whether the form is needed at all. |
| speed | 1 | About 22 boxes per account, values asked in dollars and again in the foreign currency, seven return amounts per account. |
| relevance | 2 | One gate (good) and 'living abroad' is pre-answered from Foreign income; but Part IV and GIIN are shown to everyone and the screen is listed for everyone. |
| consistency | 3 | Shared frame and Clear / Remove pills; select vs box mismatch; two wordings for Add. |

## Today

Opens with a 57-word intro and one question: 'Did you have a financial account outside the United States, or another foreign financial asset, at any time in 2026?'. Yes adds a 41-word question about living abroad, a grey verdict line ('Form 8938 is needed when the total is more than $200,000 on December 31 or $300,000 at any time. Entered: $0 ... so Form 8938 is not needed.') and an 'Account 1' card that is fully open. Each account card has about 22 boxes; each 'Other asset' card about the same; a last box asks for counts of five other forms by number. With two accounts and one asset the page is 4,278 px with 75 questions and 65 help icons.

| Section | Opens when | Questions | Remark |
|---|---|---|---|
| Foreign financial assets | always (gate inside) | 3 | Gate; then 'Did you live abroad ...' and an optional 'highest total on any one day' box. Holds the verdict line. |
| Account N (repeats) | gate = Yes; one added automatically | 22 | Type, institution, account number, GIIN, 3 address boxes, 2 values + currency (+5 when a foreign currency is picked), opened? + date, closed? + date, 'any income ... on your return?' + 7 amounts. |
| Other asset N (repeats) | user adds | 24 | Description, identifying number, 'stock of a foreign entity?' then entity or issuer details, address, values, acquired? / disposed? with 'Various dates' tick, 7 amounts; extra issuers repeat inside the card. |
| Assets reported on other forms (Part IV) | gate = Yes | 5 | Five count boxes: 'Forms 3520 (line 15)', 'Forms 3520-A (line 16)', 'Forms 5471 (line 17)', 'Forms 8621 (line 18)', 'Forms 8865 (line 19)'. |

Counts: sections 5, questions default 1, questions all open 75, help icons 65, notes 7, words all open 590, height default px 856, height expanded px 4278, first question y px 366

## Findings

- **[High / flow / effort M]** The user must add each account with institution, address, values and dates before the page can say 'Form 8938 is not needed'. The verdict line exists (good) but sits in the top box in 13.6 px grey and only becomes useful after the details are typed.
  - Evidence: screens/applications/form-8938.expanded.png tile t0 (y 540-570); component :61, :573-580
  - Recommendation: Ask the totals question first ('Roughly, what were all of them worth together - on December 31 and at their highest?' or two Yes/No against this person's own limits). If clearly under: stop with 'You don't need this form'. Only then collect details. (S5,S6,S11,S13)
- **[High / speed / effort L]** One account = about 22 boxes; 7 of them are 'The amounts reported from it on the 2026 return (Part III)': Interest, Dividends, Royalties, Other income, Gains (losses), Deductions, Credits - each with its own help icon that opens the same help. With two accounts and one asset: 75 questions, 65 help icons, 4,278 px.
  - Evidence: screens/applications/form-8938.expanded.png tiles t1, t2; metrics counts.questions 75, help.iconCount 65
  - Recommendation: Collapsed card with a one-line summary; inside, the six facts everyone has (bank, country, account number, type, highest value, value on December 31), then a 'More details' part. One help icon for the group of seven amounts. (S12,S21,S26)
- **[High / speed / effort M]** Values are asked in U.S. dollars ('Maximum value in 2026 (U.S. dollars)', 'Value on December 31 (U.S. dollars)') and, once a currency is chosen, again 'in that currency', plus 'Another exchange rate, only if not the Treasury's (units per U.S. dollar)' and 'Source of the rate ...' - although the app loads the Treasury rates and can convert.
  - Evidence: component :335-391 (from code; currency not picked in the capture)
  - Recommendation: Ask the currency first, then the two values in that currency; show the dollar amounts as computed ('= $10,830 at the Treasury rate - change'). (S9,S11,S26)
- **[Medium / language / effort S]** Jargon labels: 'GIIN (optional)' with placeholder 'XXXXXX.XXXXX.XX.XXX', 'Issuer or counterparty?', 'Type of issuer or counterparty', 'Is the issuer or counterparty a U.S. person?', 'Identifying number or other designation', 'Is it stock of a foreign entity or an interest in one (a corporation, partnership, trust or estate)?'.
  - Evidence: screens/applications/form-8938.expanded.png tiles t0, t2; component :104, :140-176
  - Recommendation: Plain wording with the IRS term in brackets; hide GIIN under 'More details' (the IRS marks it optional). (S14,S20,S6)
- **[Medium / language / effort S]** The second question is 41 words: 'Did you live abroad in 2026 - a tax home in a foreign country, and either a bona fide resident there for the whole year or there at least 330 full days in 12 months in a row?'
  - Evidence: screens/applications/form-8938.expanded.png tile t0 (y 466-490); component :548-551
  - Recommendation: 'Did you live outside the U.S. for all or nearly all of 2026?' with the exact tests in help; skip it when Foreign income already answers it. (S14,S20,S8)
- **[Medium / relevance / effort S]** The last box, 'Assets reported on other forms (Part IV)', asks every user for 'Forms 3520 (line 15)', 'Forms 3520-A (line 16)', 'Forms 5471 (line 17)', 'Forms 8621 (line 18)', 'Forms 8865 (line 19)' - five boxes labelled only with form numbers - followed by 'Forms 8621 (line 18): left blank, so 0 is used - 0 copies of Other tax items report a PFIC. Enter the number if you file more, for example for a PFIC with no tax.'
  - Evidence: screens/applications/form-8938.expanded.png tile t3; component :474-477
  - Recommendation: Put under 'Less common' with one question first ('Do you also file a separate IRS form about a foreign trust, company, fund or partnership?') and plain names beside the numbers. (S6,S7,S14)
- **[Medium / layout / effort S]** 'Mailing address of the institution: number and street' wraps to two lines in its 298 px column, so the three boxes of that row start at different heights (street box about 18 px lower than City and Country). 'Type of account' shows 'Deposit account (savings, che...' cut off.
  - Evidence: screens/applications/form-8938.expanded.png tile t0 (y 870-945 and y 745); metrics layoutIssues.truncatedTextElements 2
  - Recommendation: Shorter labels ('Street address'), a sub-heading 'Bank's address' above the row; selects as wide as their longest option. (S14,S15,S19)
- **[Medium / speed / effort S]** Each account asks two Yes/No ('Was the account opened in 2026?', 'Was the account closed in 2026?') and each asset two more ('Did you acquire it in 2026?', 'Did you sell or dispose of it in 2026?'); for a long-held account both are No - 2 clicks per item that carry no information for most people.
  - Evidence: screens/applications/form-8938.expanded.png tile t0 (y 1040-1210)
  - Recommendation: Two optional tick boxes on one line: 'Opened in 2026' / 'Closed in 2026', each revealing its date. (S26)
- **[Medium / language / effort M]** 'Is any income, gain, loss, deduction or credit from this account on your 2026 return?' then free-text 'Where the deductions are reported' / 'Where the credits are reported' with placeholder 'e.g. Schedule 3 line 1' - the user is asked for form and line numbers.
  - Evidence: component :273-291, :552-553
  - Recommendation: 'Did this account pay you interest or other income in 2026?' and work out the form and line from what the app already put on the return, or offer a pick list. (S20,S26)
- **[Medium / other / effort S]** The separate FBAR report (FinCEN Form 114, for foreign accounts over $10,000 in total) is mentioned only inside the help popup of the first question ('Filing Form 8938 doesn't replace FinCEN Form 114 (FBAR) ...'). The page itself, and the verdict 'Form 8938 is not needed', say nothing about it, so a user may believe nothing at all is required.
  - Evidence: data/foreign-assets-help.ts:41 (help only); page text in screens/applications/form-8938.expanded.png tile t0
  - Recommendation: One line under the verdict: 'You may still need to file an FBAR with FinCEN (separate from your tax return)' with a link. Listed under Missing in the batch notes. (S21)
- **[Low / consistency / effort M]** 'Add an account' and 'Add another foreign asset' are bordered buttons between cards; Estimated tax payments uses a green link ('Add another payment'). Cards carry two pills, 'Clear' and a red 'Remove'. Card titles fall back to 'Account 1' / 'Other asset 1'.
  - Evidence: screens/applications/form-8938.expanded.png tile t2 (y 128-158, y 1257-1287)
  - Recommendation: One repeat pattern: titled card ('Account 1 - Banco X'), Add at the bottom of the list, Remove with confirm, no Clear on a repeat card. (S12)
- **[Low / accessibility / effort M]** Account number becomes a password box after the first character; 65 help icons are <i> elements with click handlers (from code); the 'Various dates' tick replaces the date box with nothing.
  - Evidence: component :100-102; tile t2 (y 708-740)
  - Recommendation: Show digits while typing; real help buttons; keep the date box visible but disabled when 'Various dates' is ticked. (S15,S25)

## Proposed form

1. **Do you have any?** - shown when: always
   - In 2026, did you have a bank or investment account outside the U.S., or own foreign shares or other foreign investments? Yes / No
   - _First window. No ends the screen._
2. **Is the form needed?** - shown when: step 1 = Yes
   - Did you live outside the U.S. for all or nearly all of 2026? (shown as a fact when Foreign income answers it)
   - Were they worth more than $<limit A> in total on December 31, 2026? Yes / No / Not sure
   - Were they ever worth more than $<limit B> in total during 2026? Yes / No / Not sure
   - _Limits come from filing status + living abroad (utils/foreign-assets-screen.ts thresholds). Both No: 'You don't need this form' + the FBAR reminder; stop. 'Not sure' continues to the list, where the totals decide._
3. **Your accounts** - shown when: form may be needed
   - Per account (collapsed card 'Account 1 - Banco X - highest $12,000'): name of the bank or broker; country; account number; type (bank / investment); currency; highest value in 2026; value on December 31; whose is it (married only)
   - More details (inside the card): bank's address; opened or closed in 2026 (ticks + date); GIIN
   - _Dollar values worked out from the currency. Running total and verdict under the list._
4. **Income from each account** - shown when: inside each card, after values
   - Did this account pay you interest or other income in 2026, or give you a loss, deduction or credit? Yes / No
   - (Yes) the amounts, one help for the group; where reported offered from the return
5. **Other foreign investments** - shown when: user adds
   - Description; is it shares or a stake in a foreign company, partnership, trust or estate?; name; type; country; highest value; value on December 31
   - More details: address, identifying number, acquired / sold in 2026, further issuers
   - _Same card pattern._
6. **Less common** - shown when: collapsed
   - Do you also file a separate IRS form about a foreign trust, company, fund or partnership? -> how many of each (names with numbers)

## Label rewrites

| Current | Proposed | Why |
|---|---|---|
| Foreign assets (Form 8938) | Accounts and investments outside the U.S. | Plain; form number second. |
| Did you have a financial account outside the United States, or another foreign financial asset, at any time in 2026? | In 2026, did you have a bank or investment account outside the U.S., or own foreign shares or other foreign investments? | Examples instead of 'foreign financial asset'. |
| Did you live abroad in 2026 - a tax home in a foreign country, and either a bona fide resident there for the whole year or there at least 330 full days in 12 months in a row? | Did you live outside the U.S. for all or nearly all of 2026? | Tests go in help. |
| The highest total of all your foreign assets on any one day in 2026 (optional) | Highest total of all of them on any one day in 2026 (optional - we add up the highest values if you leave it blank) | Says what blank means (today that is the placeholder). |
| Financial institution | Name of the bank or broker | Plain. |
| GIIN (optional) | Bank's GIIN, if you know it (optional) | Still jargon - belongs under 'More details'. |
| Mailing address of the institution: number and street | Street address | With a sub-heading 'Bank's address'. |
| Maximum value in 2026 (U.S. dollars) | Highest value in 2026 | Currency handled separately. |
| Currency it is kept in | Currency of the account | Plain. |
| Is any income, gain, loss, deduction or credit from this account on your 2026 return? | Did this account pay you interest or other income in 2026, or give you a loss, deduction or credit? | Starts with the common case. |
| Is it stock of a foreign entity or an interest in one (a corporation, partnership, trust or estate)? | Is it shares in, or a stake in, a foreign company, partnership, trust or estate? | Plain. |
| Issuer or counterparty? | Who is on the other side? The one that issued it / The other party to a contract | Explains the two words. |
| Forms 5471 (line 17) | Foreign company reports you file (Form 5471) - how many | Name before number. |
| Assets reported on other forms (Part IV) | Already reported on another IRS form | Plain. |

## Notes and help

| Current | Action | Proposed |
|---|---|---|
| List the bank and investment accounts outside the United States and the other foreign financial assets you had in 2026, such as shares of a foreign company or an interest in a foreign partnership. When their total value is over the reporting threshold, they are listed on Form 8938 (Statement of Specified Foreign Financial Assets), which goes with your return. | shorten | Accounts and investments you hold outside the U.S. must be listed on your return when their total value is large. We will tell you if yours is. |
| Form 8938 is needed when the total is more than $200,000 on December 31 or $300,000 at any time. Entered: $0 on December 31 and $0 at the most, so Form 8938 is not needed. | keep | Keep the content; show it as a result line under the list, in normal text size: 'Your total: $X on December 31, $Y at the highest. Limit for you: $200,000 / $300,000. You don't need this form.' |
| The amounts reported from it on the 2026 return (Part III). | shorten | Amounts from this account that are on your 2026 return: |
| Forms 8621 (line 18): left blank, so 0 is used - 0 copies of Other tax items report a PFIC. Enter the number if you file more, for example for a PFIC with no tax. | move to help |  |
| Each one is reported on its own copy of page 2 (line 36). | cut |  |
| We answered Yes from Foreign income: a tax home in <country> and the <test> test. Check it. | keep | From Foreign income: you lived in <country> - change |

## Hide when not relevant

| What | Hide when | The app already knows from |
|---|---|---|
| Whole screen (sidebar item) | No sign of anything foreign: no foreign address, no Foreign income / Foreign tax credit, no Schedule B foreign-account answer, no scenario tick | address-taxpayer, foreign-earned-income-*, foreign-tax-credit-*, interest / dividend forms (Schedule B Part III), Select tax scenarios |
| 'Did you live abroad' question | Foreign income already says so | foreign-earned-income-taxpayer / -spouse (component :673 already fills it) |
| Detail cards | Totals are clearly under the limit | this form (thresholds / totals) |
| Part IV counts | Until the user says they file one of those forms | Other tax items (Form 8621 copies are already counted, component form8621Note) |

## Ask once

| Question | Also asked on | Should live on |
|---|---|---|
| Did you live abroad (tax home abroad, bona fide residence / 330 days) | Foreign income | Foreign income |
| Do you have a foreign account (Schedule B Part III question) | Interest / dividend screens (a flag SCHEDULE_B_FOREIGN_ACCOUNT_FROM_FORM_8938 links them) | This screen; Schedule B answer derived |
| Number of Forms 8621 | Other tax items (PFIC entries) | Other tax items; shown here as a count |

## Fill in for the user

| Field | From | How shown |
|---|---|---|
| Living abroad | Foreign income | Fact with 'change' (exists as 'We answered Yes from Foreign income') |
| Dollar values | Value in foreign currency x Treasury year-end rate (already loaded) | '= $X at the Treasury rate - change' |
| Forms 8621 count | Other tax items | Shown as counted |
| Last year's accounts | Prior-year return in the app, when there is one | Offer 'Same accounts as last year' (new values only) - not available today as far as I saw |

## Input speed

- Typical user: Immigrant with two bank accounts in the home country worth $15,000 in total, living in the U.S.
- Today: Estimate: 2 Yes/No, then for each account about 9 typed boxes + 2 selects + 3 Yes/No before the verdict says not needed: roughly 20 typed fields, 12 clicks, 3 screens of scrolling - for a form that is not filed.
- After: Estimate: 3 clicks (Yes, No, No) and a clear 'not needed' answer; 0 typed.
- Biggest saving: Deciding whether the form is needed before asking for details.

## Quick wins

- Shorten the address labels so the row lines up.
- Widen the 'Type of account' select.
- Move GIIN and Part IV behind 'More details' / 'Less common'.
- One help icon for the seven amounts.
- Show the verdict as a result line under the list.
- Add the FBAR reminder.

## Bigger changes

- Totals-first check that can end the screen.
- Collapsed cards with a summary line.
- Currency-first value entry with automatic conversion.
- Carry accounts forward from last year.

## Questions for the owner

- May the screen ask two quick total-value questions first and skip the details when both are No?
- Should the app mention the FBAR (it is not part of the return and not in scope as a form)?
- May accounts be carried forward from the prior year's return in the app?

## Possible defects

- 'Type of account' text is cut off in a 298 px select (metrics: 2 truncated elements).
- Row misalignment where a label wraps (address row).
- Ticking 'Various dates' removes the date box entirely (seen) - fine if intended, but nothing explains it.

## Suggestions for the standard

- Optional rare facts about a repeated item ('opened this year', 'closed this year') as tick boxes instead of Yes/No pairs - S17 covers only real Yes/No questions.
- A 'do you need this form?' pre-check pattern for forms with a dollar threshold.
- A rule: one help icon per group of same-kind amounts.

## Tax wording to verify

- The two quick questions must use the exact thresholds for the filer (living in the U.S. or abroad; joint or not) and the IRS tests: total value on the last day of the year OR at any time during the year (Instructions for Form 8938).
- 'Lived outside the U.S. for all or nearly all of 2026' must still resolve to the IRS tests (tax home abroad and bona fide residence for a full tax year, or 330 full days in 12 consecutive months).
- Maximum value must be converted at the Treasury year-end rate unless another rate is disclosed - keep the override.
- Assets reported on Forms 3520, 3520-A, 5471, 8621, 8865 are not listed again but still count toward the threshold - a totals-first question must say 'all of them'.
- Anything said about FBAR must make clear it is filed with FinCEN, not the IRS, and has its own $10,000 test.

## Not checked

- Foreign-currency fields, extra issuers and the married 'Whose is it?' select were not in the capture (from code).
- words_all_open is an estimate.
- Help texts (data/foreign-assets-help.ts) read only for the subtitle and the FBAR sentence.
- Thresholds read from utils/foreign-assets-screen.ts:91-95 ($50,000 / $75,000 single in the U.S.; $100,000 / $150,000 joint; $200,000 / $300,000 and $400,000 / $600,000 abroad) but not checked against the IRS instructions.

