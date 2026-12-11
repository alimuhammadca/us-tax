# Digital assets

- Tab: taxpayer | Section: Personal | Form id: `digital-assets-taxpayer`
- Component: `C:/us-tax/us-tax-ui/src/app/forms/form-digital-assets-taxpayer.component.ts:26 (template 31-69; help data/digital-assets-help.ts; shell.component.ts:437, sidebar item :962)`
- Spouse copy: `digital-assets-spouse (form-digital-assets.component.ts)` - Same single question about the spouse, saved under a different field name (hadDigitalAssetActivity vs digitalAssetsYes). On a joint return Form 1040 has one Yes/No box for the return, yet each tab asks separately and the checklist counts each as its own unfinished item. Captures: screens/spouse/digital-assets-spouse.default.png / .expanded.png (hashed only, not opened).
- Purpose: Form 1040 asks every filer one Yes/No question: did you receive, sell or trade crypto or another digital asset this year?
- Who needs it: Everyone must answer (the IRS requires Yes or No) - common. The answer is Yes for a minority (occasional).
- Proposed name: **Final questions (merged page)** - Short questions the IRS prints on the first and last page of every return.
- Placement: merge with presidential-election-campaign-taxpayer and third-party-designee-taxpayer into one 'Final questions' page at the end of the Personal section (or the review step before filing) - reason: three single-question pages printed on Form 1040 itself

## Scores (1 poor - 5 good)

| Area | Score | Why |
|---|---|---|
| layout | 2 | One question framed by a page title, a note, a boxed section title, a Clear link and a three-button bar; radios are tiny and far left while help is at the far right (x=1336). |
| language | 3 | The question is the IRS's own sentence - accurate but long ('or otherwise dispose of'). The note explains why it is asked, which is useful. Title repeats twice. |
| sections | 2 | Card-in-card for a single Yes/No with Clear. |
| flow | 2 | Stand-alone stop in the middle of the alphabetical Personal list (between Address and Filing status). A Yes leads nowhere; a No is the end. The answer is not connected to the crypto situation card or to a Form 1099-DA on file. |
| speed | 2 | Costs a full page load, a read of 137 characters, one click and Save/Next (3 clicks) for one bit of information the app often already knows. |
| relevance | 3 | Everyone must answer, so showing it is right; but it should be pre-answered when the app knows (1099-DA entered, crypto situation ticked) and asked once per return on a joint return. |
| consistency | 2 | Title size and margins differ from Identification/Address (18.7 px vs 21.6 px, top margin 18.7 vs 0); max width 920 px declared here but not there; shows the section header that those forms hide. |

## Today

A whole screen for one question. Card title 'Digital assets' (18.7 px, a different size from Identification's 21.6 px), a grey sentence 'Form 1040 asks everyone whether they had any digital asset activity during the year. It must be answered Yes or No.', then a bordered box again titled 'Digital assets' with a 'Clear' link, holding the 137-character question 'At any time during 2026, did you receive, sell, exchange, or otherwise dispose of any digital asset (such as cryptocurrency or an NFT)? *' with two 13 px radios (Yes / No) and a green (i) at the far right. Prev / Save / Next follow; about 350 px of the 856 px page is empty. Answering Yes changes nothing on the screen: no pointer to where sales are entered.

| Section | Opens when | Questions | Remark |
|---|---|---|---|
| Digital assets | always | 1 | A card with a title and a Clear button around a single Yes/No - the exact case S10 rules out. |

Counts: sections 1, questions default 1, questions all open 1, help icons 1, notes 1, words all open 52, height default px 856, height expanded px 856, first question y px 281

## Findings

- **[Medium / sections / effort S]** A dedicated page, a boxed section titled 'Digital assets' (the third time the words appear) and a 'Clear' link exist for one Yes/No question.
  - Evidence: screens/personal/digital-assets-taxpayer.default.png; template lines 40-44
  - Recommendation: Fold the question into one short 'Final questions' page with the campaign-fund and designee questions (three questions, one Save), without inner boxes or Clear. (S10)
- **[High / flow / effort M]** Answering Yes does nothing visible. The user is not told that sales and trades must be entered (Form 1099-DA under Statements, or Capital gain/loss), nor that crypto received as pay is income. Answering No while a Form 1099-DA or a ticked 'crypto' situation exists is accepted silently.
  - Evidence: template (no content after the radio group); form-digital-assets-taxpayer.component.ts has no reference to statements or scenarios
  - Recommendation: On Yes show the next step in place: 'Add what you sold or received' linking to the right screen; on a conflict (No but a 1099-DA is on file) say so at the question. (S8, S23, S24)
- **[Medium / prefill / effort M]** The app can often know the answer: a Form 1099-DA entry exists, the situation card about crypto is ticked, or digital-asset sales are on the capital gains screen. The question is still shown blank and required.
  - Evidence: Statement list includes 'Form 1099-DA - Digital Asset Proceeds' (statements-select); search hint on the scenarios page mentions 'crypto'
  - Recommendation: Pre-answer Yes with the reason ('because you entered a Form 1099-DA') and let the user only confirm; for everyone else ask it inside the final questions. (S5, S8)
- **[Medium / language / effort S]** The question is 137 characters of form language: 'At any time during 2026, did you receive, sell, exchange, or otherwise dispose of any digital asset (such as cryptocurrency or an NFT)? *'. The decisive detail - that only holding, or buying with dollars, is a No - is in a 431-word help text.
  - Evidence: metrics labels longestChars 137; data/digital-assets-help.ts (431 words)
  - Recommendation: Short question plus two one-line examples under it: 'Yes if you sold, traded, spent or were paid in crypto. No if you only bought with dollars or held it.' Keep the IRS sentence in help. (S14, S21)
- **[Medium / relevance / effort M]** On a joint return each spouse tab asks its own digital-asset question (different field names) and the checklist lists both as separate unfinished items, while Form 1040 has one Yes/No box for the return.
  - Evidence: utils/personal-requirements.ts:65-66; form-digital-assets.component.ts
  - Recommendation: On a joint return ask once: 'Did you or your spouse...'; keep separate answers only for separate returns. (S7, S8)
- **[Low / layout / effort S]** Radios are 13 px native circles at the left edge; the (i) is 900 px to the right of the question's start; half the page is empty below the action bar. At 1920 px the box is 1,473 px wide for two radio buttons.
  - Evidence: screenshot; data/metrics/digital-assets-taxpayer.default.json
  - Recommendation: Segmented Yes/No directly under the question in the reading column; help icon after the question text. (S2, S17)
- **[Low / consistency / effort M]** Page title is 18.7 px with 18.7 px margins; Identification and Address titles are 21.6 px with 0/4 px margins; Filing status 21.6 px with 21.6 px margins. Three different title treatments across six Personal screens.
  - Evidence: data/metrics_summary.csv h3_style column for the six Personal forms
  - Recommendation: One page frame component for every input screen. (S1)
- **[Low / accessibility / effort S]** The question is a <label> not tied to the radios; the group has no role or name; error 'Select Yes or No.' appears only after Save.
  - Evidence: template lines 46-61
  - Recommendation: Named radio group; keep the error wording. (S23, S25)

## Proposed form

1. **Crypto and other digital assets** - shown when: always (first of three questions on the merged page)
   - In 2026, did you (or your spouse, on a joint return) sell, trade, spend or receive any crypto, NFTs or other digital assets? Yes / No
   - _Pre-answered Yes with the reason when a Form 1099-DA or digital-asset sale is on file or the crypto situation is ticked. Never pre-answered No._
2. **What to do next** - shown when: answer is Yes
   - (link) Add what you sold or traded (Form 1099-DA or your own records)
   - (link) Add crypto you were paid as income
   - _Shows 'Already added: 3 sales' when present._
3. **$3 to the Presidential Election Campaign Fund** - shown when: always
   - see presidential-election-campaign-taxpayer
   - _Second question of the merged page._
4. **Someone the IRS may talk to** - shown when: always
   - see third-party-designee-taxpayer
   - _Third question of the merged page._

## Label rewrites

| Current | Proposed | Why |
|---|---|---|
| Digital assets (title, sidebar) | Crypto and other digital assets (as one question on 'Final questions') | People say crypto. |
| At any time during 2026, did you receive, sell, exchange, or otherwise dispose of any digital asset (such as cryptocurrency or an NFT)? * | In 2026, did you sell, trade, spend or receive any crypto, NFTs or other digital assets? | Shorter; same four actions in plain verbs (spend = dispose of for goods or services). |
| Form 1040 asks everyone whether they had any digital asset activity during the year. It must be answered Yes or No. | The IRS asks everyone this. Answer No if you only bought with dollars or just held it. | Adds the one fact that prevents wrong Yes answers. |
| Select Yes or No. | Please answer Yes or No - the IRS requires an answer. | Says why. |

## Notes and help

| Current | Action | Proposed |
|---|---|---|
| Form 1040 asks everyone whether they had any digital asset activity during the year. It must be answered Yes or No. | shorten | The IRS asks everyone this. Answer No if you only bought with dollars or just held it. |
| Help: Digital assets - 431 words ('What counts as a digital asset. Any digital representation of value recorded on a cryptographically secured distributed ledger or similar technology...') | shorten | Two short lists under 80 words. Yes: sold, traded one coin for another, paid for something with crypto, were paid or rewarded in crypto, mining or staking income, got coins from a hard fork. No: only held, only bought with dollars, moved coins between your own wallets. Then: 'If Yes, add your sales under Tax documents (Form 1099-DA) or Investments sold.' |

## Hide when not relevant

| What | Hide when | The app already knows from |
|---|---|---|
| Blank question | A Form 1099-DA entry or a digital-asset sale exists - show the answer Yes with its source and a 'change' link | Statement entries (1099-da); capital-gain-loss form; TaxScenarioService crypto card |
| Spouse's separate question | Joint return | filing-status filingStatus |
| Section box, inner title and Clear | Always | n/a (design) |

## Ask once

| Question | Also asked on | Should live on |
|---|---|---|
| Did you have digital asset activity? | Tax scenarios (crypto card), Select statements (Form 1099-DA), spouse tab copy | This question, pre-answered from the others |

## Fill in for the user

| Field | From | How shown |
|---|---|---|
| Digital assets Yes/No | Form 1099-DA entries, digital-asset rows on Capital gain/loss, crypto situation ticked | 'Yes - because you entered a Form 1099-DA. Change' |
| Last year's answer | Uploaded 2025 Form 1040 (the box is on page 1) | Hint only: 'Last year you answered No' - never applied automatically |

## Input speed

- Typical user: Filer with no crypto
- Today: 1 page, reads about 50 words, 1 radio click, Save, Next (3 clicks)
- After: 1 click on the merged page (shared Save with two other questions)
- Biggest saving: Merging three one-question pages into one removes two page loads and four clicks for every user.

## Quick wins

- Remove the inner box title and the Clear link.
- Add the one-line 'No if you only bought or held' hint under the question.
- On Yes, show a link to where sales are entered.
- Warn when the answer is No but a Form 1099-DA is on file.
- Align the title style with the other Personal screens.

## Bigger changes

- Merge into a three-question page.
- Pre-answer from statements, capital gains and situations.
- One answer per joint return.

## Questions for the owner

- May the answer be pre-set to Yes when a Form 1099-DA exists (user confirms)?
- On a joint return, is one household question acceptable instead of one per spouse tab?
- Should the three Form 1040 questions be one page, and should it sit in Personal or in a final review step?

## Possible defects

- No consistency check on this screen between the answer and Form 1099-DA entries or digital-asset sales (a compute flag may exist; not checked).
- Family-head and spouse copies save to different field names (digitalAssetsYes vs hadDigitalAssetActivity) and a legacy id ('digital-assets'), which makes a single household answer harder.
- Title style differs from sibling screens (18.7 px vs 21.6 px).

## Suggestions for the standard

- Add: a screen never exists for a single Yes/No; such questions are grouped on a short page.
- Add to S5: when the app pre-answers from other data it shows the reason and never pre-answers 'No' to a question the IRS requires the filer to answer.

## Tax wording to verify

- The IRS question covers (a) receiving a digital asset as a reward, award or payment and (b) selling, exchanging or otherwise disposing of one. 'Spend' must be understood as a disposal; 'receive' as payment/reward - a gift received or a purchase with dollars is not a Yes. Keep the official sentence in help and verify the 2026 wording.
- 'Other digital assets' includes stablecoins and NFTs; do not narrow to 'crypto' only.
- On a joint return the single box is Yes if either spouse had activity.

## Not checked

- Spouse copy screenshots were not opened.
- Whether compute raises a flag for a No with a 1099-DA on file.
- digital-assets-taxpayer.yaml not compared line by line.
- Full 431-word help read only in its first two thirds.

