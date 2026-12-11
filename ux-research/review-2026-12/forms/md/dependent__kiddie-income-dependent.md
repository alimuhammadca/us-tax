# Kiddie income

- Tab: dependent | Section: Incomes (dependent tab) | Form id: `kiddie-income-dependent`
- Component: `us-tax-ui/src/app/forms/form-kiddie-income-taxpayer.component.ts:53 (template 53-175)`
- Purpose: A few extra facts the app needs when a child has more than $2,700 of investment income, because part of it is then taxed at the parents' rate on the child's own return.
- Who needs it: Only a child under 19 (or a student under 24) who files their own return and has more than $2,700 of interest, dividends or gains - rare. Most of the questions inside apply to almost none of them.
- Proposed name: **Tax on <name>'s investment income** - Only if Sample has more than $2,700 of interest, dividends or gains - part of it is taxed at your rate.
- Placement: merge into the '<name>'s own tax return' area as a short conditional screen (or a card on it); it should not be an always-listed income screen - it holds no income entry.

## Scores (1 poor - 5 good)

| Area | Score | Why |
|---|---|---|
| layout | 3 | Regular cards; full width; money boxes 460 px here vs 298 px on neighbouring screens; first question at about y=451. |
| language | 2 | 'Kiddie income' / 'Kiddie tax' are slang; legal sentences about foreign accounts and 'grantor of, or transferor to, a foreign trust'; 'Earned income rules' says nothing. |
| sections | 2 | Four always-open cards for four unrelated rare situations; 'Foreign accounts and trusts' is a Schedule B matter, not a kiddie-tax one. |
| flow | 1 | Opens with the rarest question (are both parents dead), then foreign trusts; the common facts are worked out silently and never shown. |
| speed | 3 | Little typing, but 6 questions shown where a typical child needs 0-1. |
| relevance | 1 | Not gated by own return, by age (only a note) or by the amount of investment income; business / farm questions for a child with no business screen. |
| consistency | 3 | Shared look; a loose sentence with a link sits outside any card above the buttons. |

## Today

Reuses the family-head component form-kiddie-income-taxpayer (a legacy family-head route still exists; on a dependent's tab it adds the 'Foreign accounts and trusts' card). Wording is correctly addressed: the child by name, 'you' = the parent. It opens with four cards and six questions at once, 1,406 px: 'Kiddie tax' (one question: 'Was at least one of Sample's parents alive at the end of 2026?'), 'Foreign accounts and trusts' (three legal Yes/No), 'Itemized deductions' (one money box) and 'Earned income rules' (a business-or-farm question and two money boxes), then a loose line linking to 'Child's int. & dividends'. Nothing gates the screen, and nothing says whether the child's income is anywhere near $2,700.

| Section | Opens when | Questions | Remark |
|---|---|---|---|
| Kiddie tax | always | 1 | rare question first; age notes from the dependent's record |
| Foreign accounts and trusts | dependent tab only | 3 | Schedule B Part III, 'needed when interest or ordinary dividends are over $1,500' |
| Support | age 18, or 19-23 student, or age unknown | 1 | from code, not seen |
| Itemized deductions | parent alive not No | 1 | 'Only if Sample itemizes' |
| Earned income rules | parent alive not No | 3 | business or farm; disability trust |

Counts: sections 4, questions default 6, questions all open 8, help icons 10, notes 4, words all open 270, height default px 1406, height expanded px 1468, first question y px 451

## Findings

- **[High / relevance / effort S]** This screen is for the dependent's OWN tax return, yet it is listed for every saved dependent - including one for whom no own return is being prepared. In the screenshots the sidebar's Tax Return section says 'Dependent is claimed on the parents' return' while this screen sits a few lines above it. The intro itself says 'We figure this on Sample's own return, on Form 8615'.
  - Evidence: us-tax-ui/src/app/shell/shell.component.ts:1583-1634 (dependent lists depend only on dependentId); screenshots: sidebar of any dependent__*.expanded.png
  - Recommendation: Show it only after the user has said <name> needs their own return (the app already has that fact); otherwise leave it out of the sidebar and checklist. (S7 S5)
- **[High / relevance / effort M]** The whole screen matters only when the child's investment income is over $2,700, which the app can total from the child's statements - the intro says so ('When Sample has more than $2,700 of investment income ...') and the first card says 'We work out Sample's unearned income, the parents' taxable income and any other children's amounts from the returns.' Yet all four cards are shown whatever the amount, and the amount is not displayed.
  - Evidence: us-tax-ui/src/app/forms/form-kiddie-income-taxpayer.component.ts:59,69-70; dependent__kiddie-income-dependent.default.png
  - Recommendation: Start with the number: 'Sample's investment income so far: $X. The extra tax applies above $2,700.' Under the limit: 'Nothing to do here.' (S5 S7 S13)
- **[High / relevance / effort S]** Age is read from the dependent's record but only produces a note ('Sample is 25 at the end of 2026, so Form 8615 doesn't apply. If the date of birth is wrong, fix it on the dependent's record.'); the cards stay and the sidebar item stays.
  - Evidence: us-tax-ui/src/app/forms/form-kiddie-income-taxpayer.component.ts:71-75
  - Recommendation: Hide the screen and its sidebar item when age (and student status) rule it out. (S7)
- **[High / flow / effort S]** The first question is 'Was at least one of Sample's parents alive at the end of 2026?' - asked of a parent who is signed in and filling the form. The second card is three legal questions about foreign bank accounts and foreign trusts.
  - Evidence: dependent__kiddie-income-dependent.default.png y=430-795; findings/incomes.md IN-10
  - Recommendation: Assume Yes when a parent is the filer and keep the question in 'Less common situations'; move foreign accounts to where interest and dividends are handled. (S5 S11 S6)
- **[Medium / sections / effort M]** 'Foreign accounts and trusts' (Schedule B Part III) is on this screen only because the dependent's tab has no Interest or Dividend screen; its note says it is 'needed when Sample's interest or ordinary dividends are over $1,500' but the three questions show regardless.
  - Evidence: us-tax-ui/src/app/forms/form-kiddie-income-taxpayer.component.ts:80-93
  - Recommendation: Show only when the child's interest or ordinary dividends on statements exceed $1,500, as one question ('Did Sample have a bank or investment account outside the U.S.?') with the follow-ups behind Yes. (S7 S6)
- **[High / language / effort S]** Names and terms: sidebar and title 'Kiddie income', card 'Kiddie tax', 'unearned income', 'Only if Sample itemizes: deductions directly connected with the unearned income', 'do both capital (equipment, inventory, property) and Sample's own work produce its income?', 'the grantor of, or transferor to, a foreign trust', 'FinCEN Form 114 (FBAR)'.
  - Evidence: us-tax-ui/src/app/forms/form-kiddie-income-taxpayer.component.ts:57,66,87-91,111,125
  - Recommendation: Plain names (see rewrites); legal wording kept in help. (S14 S20)
- **[Medium / relevance / effort S]** 'If Sample has a business or farm: ...' and 'A reasonable amount to pay someone for Sample's work in the business' are asked although a dependent's tab has no business or farm screen at all; 'Only if Sample itemizes' although the dependent's tab has no itemized-deductions screen.
  - Evidence: us-tax-ui/src/app/forms/form-kiddie-income-taxpayer.component.ts:105-131; dependent sidebar lists (shell.component.ts:1169-1188)
  - Recommendation: Remove from the default view; one closed 'Less common situations' block, or drop until the dependent can enter a business. (S7 S6)
- **[Medium / layout / effort S]** A closing sentence with a link sits outside any card, between the last card and the buttons: 'Instead, you may be able to report Sample's interest and dividends on your own return: Child's int. & dividends -> (Form 8814, Parents' Election To Report Child's Interest and Dividends).'
  - Evidence: dependent__kiddie-income-dependent.expanded.png y=1372-1390; us-tax-ui/src/app/forms/form-kiddie-income-taxpayer.component.ts:146-148
  - Recommendation: Put the alternative at the top, next to the amount, as the first choice the parent makes. (S11 S10)
- **[Low / consistency / effort S]** Money boxes are 460 px wide in a two-column grid here and 298 px in three columns on Child's interest and dividends and Income adjustments.
  - Evidence: metrics controlWidths 460 x3; us-tax-ui/src/app/forms/form-kiddie-income-taxpayer.component.ts:179 (.kid-row two columns)
  - Recommendation: Money 160 px everywhere. (S15)
- **[Medium / flow / effort M]** Buttons are 'Reset' (left) and 'Save' (right) only. There is no Back / Next on a dependent's tab, the bar is not sticky, and after Save nothing says what is next for this child.
  - Evidence: screenshot bottom bar; us-tax-ui/src/app/shell/shell.component.ts:2757-2758 (the dependent tab's order is the single screen 'dependent')
  - Recommendation: Same sticky footer as every other input form: Back / Save / Save and continue, following the dependent tab's own short list. (S4 S24)

## Proposed form

1. **What we found** - shown when: always (screen exists only when the own return is on and the age fits)
   - (no question) 'Sample's investment income from statements: $3,400. The amount above $2,700 is taxed at your rate - we work it out.' / 'Under $2,700 - nothing to do here.'
   - (link) 'Sample's only income is interest and dividends under $13,500? You could report it on your return instead.'
   - _S9, S13. For most children the screen ends here._
2. **Support** - shown when: only age 18, or 19-23 and a full-time student
   - Did Sample's own pay cover more than half of Sample's living costs in 2026? (Yes / No)
   - _Already gated by age in the code (showSupport)._
3. **Accounts outside the U.S.** - shown when: only when Sample's interest or ordinary dividends on statements are over $1,500
   - Did Sample own, or could Sample sign for, a bank or investment account outside the U.S. in 2026? -> FBAR follow-up
   - Did Sample get money from, set up or fund a foreign trust in 2026?
   - _Belongs with interest and dividends; kept here only while the dependent tab has no such screen._
4. **Less common situations** - shown when: closed disclosure
   - Both of Sample's parents had died before the end of 2026
   - Sample itemizes deductions: costs paid to earn the investment income (money)
   - Sample has a business or farm where both equipment and Sample's work produce the income -> a reasonable pay for Sample's work (money)
   - Taxable payments from a qualified disability trust (money)

## Label rewrites

| Current | Proposed | Why |
|---|---|---|
| Kiddie income | Tax on Sample's investment income | Slang; and it is not 'income'. |
| Kiddie tax | Does the parents' tax rate apply? | Plain. |
| We work out Sample's unearned income, the parents' taxable income and any other children's amounts from the returns. | We add up Sample's interest, dividends and gains from Sample's statements and take your taxable income from your return. | 'Unearned income' explained; 'you' for the parent. |
| Was at least one of Sample's parents alive at the end of 2026? | Had both of Sample's parents died before the end of 2026? (less common) | Same fact, asked only as an exception. |
| At any time during 2026, did Sample have a financial interest in, or signature authority over, a financial account in a foreign country? | Did Sample own, or could Sample sign for, a bank or investment account outside the U.S. in 2026? | Plain; legal text in help. |
| Is Sample required to file FinCEN Form 114 (FBAR) to report that account? | Were Sample's foreign accounts worth more than $10,000 in total at any time in 2026? (then an FBAR report is required) | Says what decides it - check wording. |
| During 2026, did Sample receive a distribution from, or was Sample the grantor of, or transferor to, a foreign trust? | In 2026, did Sample get money from a foreign trust, or set one up or put money into one? | Plain. |
| Only if Sample itemizes: deductions directly connected with the unearned income | Costs Sample paid to earn this investment income (only if Sample itemizes deductions) | Order: what, then condition. |
| Earned income rules | If Sample runs a business or has a disability trust | Title that says what is inside. |
| Was Sample's earned income (pay for work) more than half of Sample's own support for 2026? | Did Sample's own pay cover more than half of Sample's living costs in 2026? | 'Support' explained. |

## Notes and help

| Current | Action | Proposed |
|---|---|---|
| When Sample has more than $2,700 of investment income, part of it can be taxed at the parents' rate instead of Sample's own. We figure this on Sample's own return, on Form 8615 (Tax for Certain Children Who Have Unearned Income), from Sample's statements and your return. Answer the questions below. | shorten | If Sample has more than $2,700 of interest, dividends or gains, part of it is taxed at your rate. We work it out from Sample's statements and your return. |
| Schedule B Part III on Sample's own return, needed when Sample's interest or ordinary dividends are over $1,500. | move to help |  |
| Sample is 25 at the end of 2026, so Form 8615 doesn't apply. If the date of birth is wrong, fix it on the dependent's record. | cut | (screen hidden; the line appears once on the dependent's summary) |
| Instead, you may be able to report Sample's interest and dividends on your own return: Child's int. & dividends (Form 8814 ...). | merge | Moves to the top as the first choice. |

## Hide when not relevant

| What | Hide when | The app already knows from |
|---|---|---|
| the whole screen | the app is not preparing this dependent's own return | MultiReturnService.returns() has no 'dependent_own' row for this dependent (form-dependent.component.ts:506 ownReturnOn; the sidebar already prints 'Dependent is claimed on the parents' return') |
| the whole screen | child is 24+, or 19-23 and not a full-time student | date of birth + isFullTimeStudent on the dependent's record (already read, us-tax-ui/src/app/forms/form-kiddie-income-taxpayer.component.ts:71-75) |
| everything below 'What we found' | the child's investment income on statements is $2,700 or less | the child's Forms 1099-INT / DIV / B / K-1 matched by SSN (same matching as Child's interest and dividends) |
| 'Foreign accounts and trusts' | the child's interest and ordinary dividends are $1,500 or less | the child's statements |
| 'Was at least one of Sample's parents alive' | a parent is the filer (always, in this app) - keep under Less common | the household itself |
| business / farm questions | the dependent has no business screen (always today) | dependent sidebar has no Business income |

## Ask once

| Question | Also asked on | Should live on |
|---|---|---|
| Full-time student / age | dependent | dependent (already read from there - good) |
| Support (own pay more than half) | dependent asks 'Did X provide over half of their own support' - a different test (any funds vs earned income) | keep both, but word them so the difference is clear and show the Dependent answer beside this one |
| Foreign accounts (Schedule B Part III) | interest-income / dividend-income on the family-head tab ask the same for the parents | per person; same wording and control on both |

## Fill in for the user

| Field | From | How shown |
|---|---|---|
| Investment income total | the child's statements | read-only line at the top with the statements named |
| Parents' taxable income | the parents' return (already taken automatically) | one read-only line 'from your return' |

## Input speed

- Typical user: A parent of a 15-year-old with $3,400 of dividends who files the child's own return (estimate).
- Today: 6 questions shown, about 4 clicks (parent alive, 2-3 foreign questions), 1.7 windows; no confirmation that anything applies.
- After: 0-1 clicks: read the 'What we found' line and Save (estimate).
- Biggest saving: Showing the amount and hiding the four rare cards.

## Quick wins

- Rename ('Tax on <name>'s investment income').
- Hide when age rules it out (the note already knows).
- Move 'parents alive' and the business / itemize / trust items into one closed 'Less common situations'.
- Move the Form 8814 alternative to the top.
- Money boxes 160 px.

## Bigger changes

- Amount-first summary from the child's statements.
- Gate by own return and by the $2,700 and $1,500 amounts.
- Give the dependent's tab a proper place for Schedule B foreign-account questions.

## Questions for the owner

- May the screen be hidden (not just noted) when the child's age or income rules the kiddie tax out?
- Should foreign accounts for a dependent move to a small 'Interest and dividends' screen on the dependent's tab?

## Possible defects

- Listed and answerable when no own return is prepared (answers unused).
- Age 24+ still lets every question be answered and saved (calculation-side handling not checked).

## Suggestions for the standard

- Add a relevance rule for whole screens: a screen that feeds a return that is not being prepared is not listed (applies to all own-return screens on a dependent's tab).
- Amount-driven relevance: when a screen only matters above a dollar threshold that the app can total from statements, the screen states the total and hides the rest below the threshold.

## Tax wording to verify

- 'Had both parents died' must match Form 8615's condition exactly (at least one parent alive at the end of the year).
- The FBAR rewrite ($10,000 aggregate) is the FinCEN rule, not Schedule B wording - Schedule B line 7a asks about the requirement to file; keep the IRS sentence in help and verify.
- 'Investment income' for 'unearned income' is close but not identical (unearned income also includes taxable scholarships not on a W-2, some trust income, unemployment) - say 'income not from work' in help.
- The $2,700 and $1,500 figures are the 2026 amounts used in the code/text; confirm against the 2026 Form 8615 and Schedule B instructions.

## Not checked

- Not opened in a browser; keyboard order, focus and error states are from code only.
- The 'Support' card was not rendered in the capture (age-dependent) - from code.
- Help texts (data/kiddie-income-help.ts) not read in full.
- The legacy family-head route 'kiddie-income-taxpayer' was not reviewed.

