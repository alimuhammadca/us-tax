# Capital gain/loss

- Tab: dependent | Section: Incomes (dependent tab) | Form id: `capital-gain-loss-dependent`
- Component: `us-tax-ui/src/app/forms/form-capital-gain-loss-taxpayer.component.ts:49 (template 49-400; questions 470-620; dependent inputs 427-428, 456-466)`
- Purpose: For shares, funds or other property your child sold in 2026 and fund gain payouts in the child's name, so the gain or loss goes on the child's own tax return.
- Who needs it: A dependent with their own return who has an investment account in their name (often a custodial account) with sales or capital gain distributions - occasional. Nearly all of them have only a Form 1099-B or 1099-DIV; the other 70-odd questions are very rare for a child.
- Proposed name: **<name>'s investment sales** - Sales and fund gain payouts in Sample's name. Most of it comes from Sample's statements.
- Placement: stay under Incomes on the dependent's tab, listed only when the own return is on; cross-link with Child's interest and dividends because the two are alternatives for fund payouts.

## Scores (1 poor - 5 good)

| Area | Score | Why |
|---|---|---|
| layout | 2 | One-question first window; then full-width rows 62 px apart, boxes of 247 / 287 / 298 / 443 / 943 px, three-line Yes/No labels inside a 3-column grid, four heading styles. |
| language | 2 | Named for the child, but 'Has Sample entered it under Statements?' names the wrong actor (the parent types), and the vocabulary is expert-only (section 1256, straddle, unrecaptured section 1250, QOF). |
| sections | 3 | Section titles are mostly plain ('What happened in 2026', 'Less common situations'), but 'Less common situations' is 22 questions open by default and sub-heads are small caps with form numbers. |
| flow | 2 | Asks whether statements exist before looking at the statements it already holds; rare funds and futures questions sit among the first eight. |
| speed | 2 | A child with one entered Form 1099-B needs about 12 clicks to say 'that is all' (estimate). |
| relevance | 1 | Listed without an own return; none of the rare blocks are hidden for a child; points to Installment sales / Business property sales screens a dependent does not have. |
| consistency | 3 | Same component as the family head, so consistent with it; uses the shared radios and date control. |

## Today

Reuses the family-head component form-capital-gain-loss-taxpayer with the dependent's id. The section-by-section analysis of the shared template is in the family-head file for the same component; this file concentrates on what differs for a dependent. Wording is adapted well through a who-helper ('Did Sample sell ...', 'Sample's statements'). It opens with one card and one 37-word gate question that includes Qualified Opportunity Funds. After Yes, 'Sample's statements' asks nine Yes/No rows in pairs ('Did Sample get a Form 1099-B or 1099-DA?' / 'Has Sample entered it under Statements?'), then 'What happened in 2026' asks eight more, and each Yes opens another card. Fully open the page is 7,117 px (8.8 windows) with 89 questions and 90 help icons, including futures straddles, section 1256 dealer status, opportunity-fund deferrals and collectibles.

| Section | Opens when | Questions | Remark |
|---|---|---|---|
| Capital gains and losses | always | 1 | 37-word gate |
| Sample's statements | gate = Yes | 9 | 4 'did Sample get' + 4 'has Sample entered it' + 1 'entered every ...' |
| What happened in 2026 | gate = Yes | 13 | 8 Yes/No + opportunity-fund rows |
| Home and land sales (Form 1099-S) | a Form 1099-S answer | 0 | from code, not in the capture |
| Sales to report yourself (Form 8949) | sold property = Yes | 15 | sale rows + 'Totals from a Form 1099-B you haven't entered (rare)' |
| Employer shares sold | only with a Form 3921 / 1099-R on file | 0 | from code |
| Loss carried over from 2025 | carryover = Yes | 3 | worksheet lines |
| Return of capital and liquidating distributions | 1099-DIV boxes 2b-2d etc. | 7 |  |
| Gains and losses from other forms | 'Any installment sale, business property sale ...' = Yes | 19 | Form 6781 straddles, section 1256 contracts |
| Less common situations | gate = Yes | 22 | always open after the gate; 1,679 px |

Counts: sections 8, questions default 1, questions all open 89, help icons 90, notes 10, words all open 1200, height default px 856, height expanded px 7117, first question y px 442

## Findings

- **[High / relevance / effort S]** This screen is for the dependent's OWN tax return, yet it is listed for every saved dependent - including one for whom no own return is being prepared. In the screenshots the sidebar's Tax Return section says 'Dependent is claimed on the parents' return' while this screen sits a few lines above it. 
  - Evidence: us-tax-ui/src/app/shell/shell.component.ts:1583-1634 (dependent lists depend only on dependentId); screenshots: sidebar of any dependent__*.expanded.png
  - Recommendation: Show it only after the user has said <name> needs their own return (the app already has that fact); otherwise leave it out of the sidebar and checklist. (S7 S5)
- **[High / relevance / effort M]** For a child the realistic cases are a custodial account's Form 1099-B and a fund's capital gain distributions (Form 1099-DIV box 2a). The gate and the next eight questions nevertheless ask about a 'Qualified Opportunity Fund investment made in 2018-2025', 'installment sale, business property sale, casualty gain, futures contracts, like-kind exchange', and once opened: 'Dealer in section 1256 contracts?', 'Carry back a net section 1256 contracts loss to the 3 earlier years (box D)?', 'Straddle elections made', 'Small business stock gain excluded (code Q)'.
  - Evidence: dependent__capital-gain-loss-dependent.expanded.png tiles 1, 2, 4, 5; us-tax-ui/src/app/forms/form-capital-gain-loss-taxpayer.component.ts:477,512-528
  - Recommendation: On a dependent's tab show the statement summary and two questions (sold anything not on a statement? loss carried over?); everything else behind one closed 'Less common situations'. (S6 S7 S11)
- **[High / prefill / effort M]** 'Sample's statements' asks four pairs - 'Did Sample get a Form 1099-B or 1099-DA?' then 'Has Sample entered it under Statements?', the same for Form 1099-DIV, Form 2439 and Schedule K-1 - and a ninth, 'Has Sample entered every Form 1099-DIV, 1099-B, 1099-DA, 1099-S, 2439 and Schedule K-1 Sample got? *'. The app can list the statements that carry the child's SSN (it does so on Child's interest and dividends).
  - Evidence: tile 1 y=677-1200; us-tax-ui/src/app/forms/form-capital-gain-loss-taxpayer.component.ts:484-505; SSN lookup :711-714
  - Recommendation: Replace the nine rows with a fact list ('Sample's statements: Form 1099-B, Fidelity - 3 sales; none else') and one question: 'Is anything missing?'. (S5 S9 S26)
- **[Medium / language / effort S]** 'Has Sample entered it under Statements?' and 'Has Sample entered every Form ...?' make the child the one who types. The person at the keyboard is the parent; elsewhere on the same page the parent is 'you' ('Will you fill in Form 8997 yourself and attach it to the return? *', 'Sales to report yourself (Form 8949)', 'Totals from a Form 1099-B you haven't entered (rare)').
  - Evidence: tile 1 y=739, 863, 986, 1110, 1172; us-tax-ui/src/app/forms/form-capital-gain-loss-taxpayer.component.ts:488,505,528,224,252
  - Recommendation: 'Did Sample get ...' for the fact, 'Have you entered it ...' for the typing - or drop the typing questions (previous finding). (S20)
- **[Medium / defect / effort S]** Pointers to screens a dependent's tab does not have: the note under 'Gains and losses from other forms' refers to 'the Installment sales, Business property sales and like-kind exchange' screens, and 'Did Sample sell real estate that had been depreciated, not reported on Business property sales?' names one in the label. The code comment says 'A dependent has no Installment sales / Business property sales of their own here'.
  - Evidence: us-tax-ui/src/app/forms/form-capital-gain-loss-taxpayer.component.ts:322,728; tile 5 y=378
  - Recommendation: Leave these out on a dependent's tab or reword without naming screens that are absent. (S7 S24)
- **[Medium / flow / effort M]** The alternative is not mentioned: when the child's only gains are fund capital gain distributions and the parent reports the child's interest and dividends on their own return (Child's int. & dividends, which has a 'Capital gain distributions (line 3)' box), this screen is not needed. Neither screen points to the other.
  - Evidence: form-child-interest-dividends.component.ts:224; no link in us-tax-ui/src/app/forms/form-capital-gain-loss-taxpayer.component.ts
  - Recommendation: One line at the top: 'Only fund payouts and no sales? You may be able to put them on your own return instead' (link), and hide this screen when that choice is Yes and there are no sales. (S5 S8)
- **[High / reveal / effort S]** 'Less common situations' opens with everything after the gate: 22 questions, 1,679 px - collectibles, section 1202 stock, depreciated real estate, a worthless personal loan, destroyed or condemned investment property, five 'not on a statement' amounts and an AMT adjustment. Its own note says 'Most people answer No to these and leave the amounts blank.'
  - Evidence: tile 5; metrics section 'Less common situations' 22 fields, h 1679
  - Recommendation: Closed by default; each line opens its own follow-ups; for a dependent show only the nominee line and 'other gain or loss not on a statement'. (S6)
- **[Low / prefill / effort M]** The family head gets the 2025 capital loss carryover filled from last year's return ('We answered Yes from your 2025 return.'); the dependent's copy skips this, so 'Was a capital loss carried over from 2025?' and the worksheet lines are typed by hand even when the child's 2025 return was prepared here.
  - Evidence: us-tax-ui/src/app/forms/form-capital-gain-loss-taxpayer.component.ts:775 (if (this.dependentId) return;), 782-790
  - Recommendation: Bring the carryover from the child's own 2025 return when there is one. (S9 S26)
- **[Medium / layout / effort M]** Content runs the full 1,057 px card: Yes/No rows 943 px long with the icon at the far right; inside the 3-column grids the Yes/No labels wrap to three lines ('Was it a constructive sale (a short sale against the box or a similar hedge of shares already owned)?').
  - Evidence: data/metrics (card.w 1057) + screenshot
  - Recommendation: Reading column of 760-860 px; boxes sized by content (money 160 px); help icon directly after the label. (S2 S15)
- **[Medium / accessibility / effort S]** 90 help icons at full expansion, one per question, each a click-only <i role=button tabindex=0>; a keyboard user tabs through an icon between every pair of answers and cannot open any.
  - Evidence: us-tax-ui/src/app/forms/form-capital-gain-loss-taxpayer.component.ts:58,86 (click only); metrics help.iconCount 90
  - Recommendation: Fewer icons, real buttons, placed after the label. (S21 S25)
- **[Medium / flow / effort M]** Buttons are 'Reset' (left) and 'Save' (right) only. There is no Back / Next on a dependent's tab, the bar is not sticky, and after Save nothing says what is next for this child.
  - Evidence: screenshot bottom bar; us-tax-ui/src/app/shell/shell.component.ts:2757-2758 (the dependent tab's order is the single screen 'dependent')
  - Recommendation: Same sticky footer as every other input form: Back / Save / Save and continue, following the dependent tab's own short list. (S4 S24)

## Proposed form

1. **What we have for Sample** - shown when: always (screen exists only when Sample's own return is on)
   - (no question) list of Sample's statements by SSN: 'Form 1099-B, Fidelity - 3 sales, gain $412', 'Form 1099-DIV, Vanguard - gain payout $95' - or 'No statements for Sample yet - add one'
   - (link, only when there are fund payouts and no sales) 'You may be able to put these on your own return instead'
   - Did Sample sell anything in 2026 that is not on these statements? (Yes / No)
   - _With statements on file there is no gate at all; without any, the gate is the short plain question._
2. **Sales with no broker statement** - shown when: step 1 answer = Yes
   - What was sold
   - Date bought / Date sold (MM/DD/YYYY)
   - Sold for (money)
   - Cost (money)
   - (in a 'more' link) adjustment code, reporting category, bought at different times
   - _Titled item cards with a running gain / loss line (S12, S13)._
3. **Losses from earlier years** - shown when: Sample's 2025 return in the app shows a carryover, or the user opens it
   - Loss carried over from 2025: short-term / long-term (filled from Sample's 2025 return when available)
4. **Less common situations** - shown when: closed disclosure; each line opens its own follow-ups
   - A statement in Sample's name includes gains that belong to someone else
   - Return of capital or a liquidating distribution (Form 1099-DIV boxes 3, 9, 10)
   - A home or land sale (Form 1099-S)
   - Gains on a Schedule K-1 that is not entered
   - Collectibles, small business stock, a worthless personal loan, destroyed or condemned property
   - Opportunity-fund deferrals; futures and straddles (Form 6781)
   - _For a dependent these stay closed unless a saved value or a statement calls for one._

## Label rewrites

| Current | Proposed | Why |
|---|---|---|
| Capital gain/loss | Investments Sample sold | Plain sidebar name. |
| Did Sample sell investments or other property, get capital gain distributions, have a capital loss carried over, or still hold a Qualified Opportunity Fund investment made in 2018-2025, in 2026? * | In 2026, did Sample sell shares, funds, crypto or other property, or get a gain payout from a fund? | The carryover and opportunity-fund cases are caught by statements / last year's return or 'Less common'. |
| Sample's statements | Statements we have for Sample | Fact list, not a quiz. |
| Has Sample entered it under Statements? | (drop; if kept) Have you added it under Statements? | The parent types. |
| Has Sample entered every Form 1099-DIV, 1099-B, 1099-DA, 1099-S, 2439 and Schedule K-1 Sample got? * | Is any statement for Sample still missing? | Shorter; no list of six form numbers. |
| Sales to report yourself (Form 8949) | Sales with no broker statement | Says what belongs here. |
| Totals from a Form 1099-B you haven't entered (rare) | Totals from a broker statement you are not adding (rare) | Plain. |
| Is there an amount in box 2b, 2c or 2d of a Form 1099-DIV? | (drop - read boxes 2b-2d from Sample's entered Form 1099-DIV) | The statement holds the answer. |
| Any installment sale, business property sale, casualty gain, futures contracts, like-kind exchange or Schedule K-1 with capital gains? | (dependent: drop) / Gains from a partnership or trust statement (Schedule K-1)? | Five of the six cannot be entered for a dependent. |
| Was a capital loss carried over from 2025? | Did Sample have investment losses from 2025 that were not fully used? | Plain. |
| Does a Form 1099-DIV in Sample's name include capital gain distributions that belong to someone else? | Does one of Sample's fund statements include gains that belong to another person? | Plain. |

## Notes and help

| Current | Action | Proposed |
|---|---|---|
| Tell us about investments and other property Sample sold in 2026 - stocks, funds, crypto, a home or land - and capital gain distributions from funds. We use them to figure the gain or loss on Form 1040 line 7a, with Schedule D (Capital Gains and Losses) and Form 8949 (Sales and Other Dispositions of Capital Assets) when they are needed. | shorten | Shares, funds, crypto or other property Sample sold in 2026, and gain payouts from funds. We take most of it from Sample's statements. |
| Add each Form 1099-DIV, 1099-B, 1099-DA, 1099-S, 2439 and Schedule K-1 Sample got under Statements. We take the amounts from them, so they are not typed again here. | keep | Add Sample's broker and fund statements under Statements - nothing from them is typed again here. |
| These decide whether Schedule D is needed. With only capital gain distributions from funds (Form 1099-DIV box 2a) and nothing else, the total goes straight on Form 1040 line 7a. | move to help |  |
| Most people answer No to these and leave the amounts blank. | cut | (the block is closed by default) |

## Hide when not relevant

| What | Hide when | The app already knows from |
|---|---|---|
| the whole screen | the app is not preparing this dependent's own return | MultiReturnService.returns() has no 'dependent_own' row for this dependent (form-dependent.component.ts:506 ownReturnOn; the sidebar already prints 'Dependent is claimed on the parents' return') |
| the 'did Sample get / has Sample entered' rows | statements with the dependent's SSN are on file (list them instead) | statements matched by the dependent's SSN (us-tax-ui/src/app/forms/form-capital-gain-loss-taxpayer.component.ts:711-714) |
| opportunity-fund questions, Form 6781 block, 'Employer shares sold' | dependent tab, unless a matching statement exists or a value is saved | person kind + statements |
| '... not reported on Business property sales' and the note naming Installment sales / Business property sales | dependent tab (screens absent) | us-tax-ui/src/app/forms/form-capital-gain-loss-taxpayer.component.ts:728 |
| the whole screen | only fund payouts, no sales, and the parent chose to report the child's interest and dividends on their own return | child-interest-dividends 'elects' + the child's statements |
| 'Less common situations' | no saved value inside | this form |

## Ask once

| Question | Also asked on | Should live on |
|---|---|---|
| Did Sample get a Form 1099-B / 1099-DIV / 2439 / Schedule K-1 | the Statements section itself | Statements (show what is on file) |
| Capital gain distributions | child-interest-dividends (line 3) when the parent reports them | one of the two screens, never both |

## Fill in for the user

| Field | From | How shown |
|---|---|---|
| Statement list and totals | Forms 1099-B, 1099-DA, 1099-DIV, 1099-S, 2439 and Schedules K-1 with the dependent's SSN | fact list at the top |
| Loss carried over from 2025 | the dependent's own 2025 return when prepared here | filled, marked 'from Sample's 2025 return' |

## Input speed

- Typical user: A parent entering the own return of a 16-year-old with one Form 1099-B and one Form 1099-DIV already added (estimate).
- Today: About 18 clicks (gate, 9 statement rows, 8 'what happened' rows) and 3-4 windows of scrolling to learn nothing needs typing.
- After: 0-1 clicks: read the statement list, answer 'anything not on these? No', Save (estimate).
- Biggest saving: Replacing 17 Yes/No rows with a list of the statements the app already holds.

## Quick wins

- Close 'Less common situations' by default.
- Reword 'Has Sample entered ...' (the parent types).
- Remove pointers to screens a dependent does not have.
- Shorten the gate question (drop the opportunity-fund clause for a dependent).

## Bigger changes

- Statement-first summary replacing the nine statement questions.
- Dependent view limited to statements, manual sales, carryover and one closed disclosure.
- Carryover from the child's own prior-year return.
- Link to / hide against the Form 8814 choice.

## Questions for the owner

- For a dependent, may the opportunity-fund, futures / straddle and employer-share blocks be reachable only through 'Less common situations'?
- Should this screen hide itself when the parent reports the child's fund payouts on their own return and there are no sales?

## Possible defects

- Label and note refer to 'Business property sales' / 'Installment sales' screens that do not exist on a dependent's tab.
- Listed when no own return is prepared.
- No carryover import for a dependent's own return (by design in code, :775) - a gap rather than a bug.

## Suggestions for the standard

- Add a relevance rule for whole screens: a screen that feeds a return that is not being prepared is not listed (applies to all own-return screens on a dependent's tab).
- S9 / S5 should say: when statements for this person are on file, the form lists them and never asks 'did you get a Form ...?'.
- A rule for either / or screens (see Child's interest and dividends).

## Tax wording to verify

- Form 8814 covers only interest, dividends and capital gain distributions - a child with any sale (Form 1099-B) cannot use it; the cross-link must say 'only fund payouts and no sales'.
- Dropping the opportunity-fund clause from the gate must not hide a real 2026 inclusion (deferral ended December 31, 2026) - keep it reachable and trigger it from statements where possible.
- 'Investment losses from 2025 that were not fully used' must still mean the Schedule D carryover (short-term and long-term kept apart).

## Not checked

- Not opened in a browser; keyboard order, focus and error states are from code only.
- Tiles 3 and 6 of the 7,117 px capture were not viewed; tiles 1, 2, 4 and 5 were.
- Home and land sales and Employer shares sold were read in code only.
- Help texts (cgHelpForDependent) not read.

