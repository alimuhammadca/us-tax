# Presidential election campaign

- Tab: taxpayer | Section: Personal | Form id: `presidential-election-campaign-taxpayer`
- Component: `C:/us-tax/us-tax-ui/src/app/forms/form-presidential-election-campaign-taxpayer.component.ts:25 (template 30-68; help data/presidential-election-help.ts; shell.component.ts:503, sidebar item :963)`
- Spouse copy: `presidential-election-campaign-spouse (form-presidential-election-campaign.component.ts)` - Same question for the spouse ('It is your spouse's own choice' in help), saved under another field name (youFundElection) with a legacy id fallback. Here a separate answer per spouse is correct: Form 1040 has a 'You' box and a 'Spouse' box. But the spouse's answer could be asked on the same page as the filer's. Captures exist (screens/spouse/presidential-election-campaign-spouse.*), hashed only.
- Purpose: Choose whether $3 of the tax you already pay should go to the public fund for presidential election campaigns - it does not change your tax or refund.
- Who needs it: Everyone may answer; nobody has to (the IRS says you do not have to check the box) - common but optional.
- Proposed name: **Final questions (merged page)** - Short questions the IRS prints on the first and last page of every return.
- Placement: merge with digital-assets-taxpayer and third-party-designee-taxpayer into one 'Final questions' page at the end of Personal (or in the final review step) - reason: single optional checkbox on Form 1040

## Scores (1 poor - 5 good)

| Area | Score | Why |
|---|---|---|
| layout | 2 | Same over-framed single question as Digital assets: page title, note, boxed title, Clear, tiny radios, help icon 900 px away, empty page. |
| language | 4 | The clearest text in the batch: plain question, and the note says the one thing users worry about ('Your tax or refund won't change'). Minor: the fund name appears three times; 'each filer'. |
| sections | 2 | Card-in-card for one Yes/No. |
| flow | 2 | A stop of its own in the alphabetical Personal list. Its natural place is the very end, next to other 'boxes on the form' questions. |
| speed | 2 | A page load, one click, Save, Next for an optional $3 designation. |
| relevance | 2 | Shown as required ('*', 'Select Yes or No.', checklist 'Still needed: $3 to the fund?') although the IRS treats an unchecked box as No and says checking is optional. |
| consistency | 2 | Title size differs from Identification/Address; section header shown here but hidden there; same private styles block copied per form. |

## Today

A whole screen for one optional question. Card title 'Presidential election campaign' (18.7 px), a grey sentence 'Form 1040 lets each filer send $3 of federal tax to the Presidential Election Campaign Fund. Your tax or refund won't change.', then a bordered box titled 'Presidential Election Campaign Fund' with a 'Clear' link, the question 'Do you want $3 to go to the Presidential Election Campaign Fund? *' marked required, two 13 px radios (Yes / No, none selected) and a green (i) at the far right. Prev / Save / Next; the lower 40% of the page is empty. Until it is answered the checklist shows the row as 'Not started' and 'Your information' cannot reach '6 of 6 complete'.

| Section | Opens when | Questions | Remark |
|---|---|---|---|
| Presidential Election Campaign Fund | always | 1 | A titled card with Clear around a single Yes/No (S10). Title case differs from the page title's sentence case. |

Counts: sections 1, questions default 1, questions all open 1, help icons 1, notes 1, words all open 48, height default px 856, height expanded px 856, first question y px 281

## Findings

- **[Medium / relevance / effort S]** An optional choice is presented as a required field: the label ends with '*', saving without an answer shows 'Select Yes or No.', and the checklist lists 'Presidential election campaign - Not started' and withholds 'complete' until it is answered. The app's own help says 'Optional. You don't have to check the box. Answering No leaves it unchecked.'
  - Evidence: template lines 46, 59; utils/personal-requirements.ts:67; data/presidential-election-help.ts
  - Recommendation: Treat no answer as No. Remove the asterisk and the error; do not count it toward completion. (S7, S18)
- **[Medium / sections / effort S]** A dedicated page, a boxed section and a Clear link for one Yes/No; the fund's name is printed three times within 130 px (page title, section title, question).
  - Evidence: screens/personal/presidential-election-campaign-taxpayer.default.png
  - Recommendation: Make it one row on a short 'Final questions' page with the digital-asset and designee questions; on a joint return show 'You' and 'Your spouse' side by side on that row. (S10)
- **[Low / flow / effort S]** The screen sits fifth of six in the alphabetical Personal list, between Identification and Third party designee, with its own Prev / Save / Next. On the spouse tab the user must visit the same page again for the spouse's box.
  - Evidence: sidebar order in screenshot; shell.component.ts:1439 sortByLabel
  - Recommendation: Ask both spouses' choices together, once, at the end of the personal details or in the final review. (S11, S26)
- **[Low / layout / effort S]** Tiny native radios; the (i) icon is at x=1336 while the question starts at x=401; about 350 px of blank page under the buttons.
  - Evidence: screenshot; data/metrics/presidential-election-campaign-taxpayer.default.json
  - Recommendation: Segmented Yes/No under the question in the reading column; help after the question text. (S2, S17)
- **[Low / language / effort S]** Sidebar label 'Presidential election campaign' (no 'fund') reads like a political topic; title case in the section title vs sentence case in the page title; 'each filer'.
  - Evidence: shell.component.ts:963; template lines 33, 41
  - Recommendation: Use '$3 for the presidential campaign fund' as the short name; 'you' instead of 'each filer'. (S14, S20)
- **[Low / accessibility / effort S]** Question label not tied to the radio group; no group role/name; help is an <i role=button> with a click-only handler.
  - Evidence: template lines 45-58
  - Recommendation: Named radio group; real help button. (S25)

## Proposed form

1. **Crypto and other digital assets** - shown when: always
   - see digital-assets-taxpayer
   - _First question of the merged page._
2. **$3 for the presidential campaign fund** - shown when: always
   - Do you want $3 of your tax to go to the Presidential Election Campaign Fund? (optional) Yes / No
   - (joint return only) Does your spouse, <first name>? (optional) Yes / No
   - _Muted line: 'This does not change your tax or your refund.' Unanswered = No; the row never blocks completion. Last year's choice may be shown as a hint if read from the uploaded return._
3. **Someone the IRS may talk to** - shown when: always
   - see third-party-designee-taxpayer
   - _Third question of the merged page._

## Label rewrites

| Current | Proposed | Why |
|---|---|---|
| Presidential election campaign (sidebar, title) | $3 for the presidential campaign fund (row on 'Final questions') | Says what the choice is. |
| Do you want $3 to go to the Presidential Election Campaign Fund? * | Do you want $3 of your tax to go to the Presidential Election Campaign Fund? (optional) | 'of your tax' prevents the 'extra $3' misunderstanding; optional marked. |
| Form 1040 lets each filer send $3 of federal tax to the Presidential Election Campaign Fund. Your tax or refund won't change. | This does not change your tax or your refund. | Keeps only the sentence that matters. |
| Select Yes or No. | (remove) | No answer means No. |
| (spouse) question on a separate tab | Does your spouse want $3 to go to the fund? (optional) | Same row, same page. |

## Notes and help

| Current | Action | Proposed |
|---|---|---|
| Form 1040 lets each filer send $3 of federal tax to the Presidential Election Campaign Fund. Your tax or refund won't change. | shorten | This does not change your tax or your refund. |
| Help: Presidential Election Campaign Fund - about 130 words ('What the fund does. It helps pay for Presidential election campaigns... The fund also helps pay for pediatric medical research...') | shorten | What: a public fund that helps pay for presidential election campaigns and pediatric medical research. Cost to you: nothing - $3 of the tax you already pay is directed to it. Optional: leaving it unanswered counts as No. Each spouse chooses separately. (Under 60 words.) |

## Hide when not relevant

| What | Hide when | The app already knows from |
|---|---|---|
| Required marker, 'Select Yes or No.' error, checklist 'Not started' row | Always - optional on Form 1040 | IRS instructions quoted in data/presidential-election-help.ts |
| Spouse's question | No spouse on the return, or spouse files a separate return (then it is asked on the spouse's own return) | filing-status; spouse tab |
| Separate spouse-tab page | Joint return - asked on the same row | filing-status filingStatus |
| Section box, inner title and Clear | Always | n/a (design) |

## Ask once

| Question | Also asked on | Should live on |
|---|---|---|
| $3 to the fund (you / spouse) | Spouse tab copy (separate page) | One row on the merged page, two answers |

## Fill in for the user

| Field | From | How shown |
|---|---|---|
| Your / spouse's choice | Uploaded 2025 Form 1040 page 1 checkboxes, if the reader extracts them | Hint 'Last year: Yes' - not applied automatically |
| Default | No answer | Treated as No on the return (box left unchecked) |

## Input speed

- Typical user: Any filer
- Today: 1 page per person, about 45 words read, 1 click, Save, Next (3 clicks; 6 for a couple across two tabs)
- After: 0-2 clicks on a shared page; nothing required
- Biggest saving: Not requiring an answer and not giving it a page.

## Quick wins

- Remove the asterisk, the error and the checklist requirement.
- Remove the inner box title and Clear.
- Shorten the note to 'This does not change your tax or your refund.'
- Rename the sidebar item to include 'fund' until it is merged.

## Bigger changes

- Merge into the three-question page with the spouse's answer on the same row.

## Questions for the owner

- May an unanswered question be filed as No (box unchecked), removing it from the required list?
- Should both spouses' choices be asked together on the family-head tab for a joint return?

## Possible defects

- Optional IRS checkbox enforced as required in three places (label, save error, checklist completion).
- Family-head and spouse copies use different field names (presidentialElectionFundTaxpayer / youFundElection) plus a legacy id fallback.
- Title style differs from sibling screens (18.7 px vs 21.6 px).

## Suggestions for the standard

- Add to S18: a box that is optional on the IRS form is never required in the app; unanswered maps to the form's default.
- Add: questions answered separately by each spouse are shown side by side on one page for a joint return.

## Tax wording to verify

- The designation is $3 per person, of tax already owed; wording must not suggest a donation, an extra charge or a smaller refund.
- Each spouse decides independently on a joint return; one spouse's answer must not be copied to the other.
- A filer with no tax liability can still check the box under IRS instructions - do not hide the question based on tax owed without checking the 2026 instructions.

## Not checked

- Spouse copy screenshots were not opened.
- Whether the uploaded-1040 reader extracts the two checkboxes.
- presidential-election-campaign-taxpayer.yaml not compared line by line.
- Saved-state banner on this form.

