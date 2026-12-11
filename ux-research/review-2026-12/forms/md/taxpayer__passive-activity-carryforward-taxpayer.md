# Suspended passive losses (Form 8582)

- Tab: taxpayer | Section: Deductions | Form id: `passive-activity-carryforward-taxpayer`
- Component: `us-tax-ui/src/app/forms/form-passive-activity-carryforward.component.ts:103`
- Spouse copy: `passive-activity-carryforward-spouse` - Same component; questions switch to 'your spouse'. Two section titles do not switch: the spouse copy still shows 'Your basis in a partnership' and 'Your stock basis in an S corporation', and field labels such as 'Basis at the start of the year (your basis at the end of last year)' keep 'your'. Same 1,340 px default height with the same five sections.
- Purpose: If you own part of a business through a Schedule K-1 and do not work in it, losses you could not use in earlier years are entered here so they can be used when allowed.
- Who needs it: Only people who received a Schedule K-1 (partnership, S corporation, estate or trust). Rare among all filers; among K-1 holders the carried-loss part is occasional and the 'at risk' and 'basis' parts are needed mainly when the K-1 shows a loss or pays out more than was invested.
- Proposed name: **Schedule K-1 losses and limits** - For people with a Schedule K-1 from a business they do not work in: losses left from earlier years, and how much you have invested.
- Placement: move next to the Schedule K-1 statements (or into Incomes as 'Schedule K-1 losses and limits') - it is not a deduction the user chooses, it is follow-up to a K-1; hide when no K-1 exists.

## Scores (1 poor - 5 good)

| Area | Score | Why |
|---|---|---|
| layout | 2 | 1,340 px of boxed sections for three yes/no on the empty state; nested cards; 282 px borderless boxes in a 3-column grid with two-line labels; 48 px between sections. |
| language | 1 | Title and every question depend on unexplained terms: 'Suspended passive losses', 'actively participate', 'not at risk', 'basis', 'fully taxable transaction to an unrelated party', 'treat the deduction for half of the self-employment tax ... as a passive deduction (Form 8582)'. |
| sections | 2 | Five to seven sections on five different subjects under a name that covers only the first; two single-question cards; card-in-card for the basis rows. |
| flow | 2 | Starts with last year's leftovers before this year's facts; at-risk and basis questions are not tied to the K-1 they belong to, so the same K-1 is touched in up to five sections. |
| speed | 2 | For a K-1 holder with nothing unusual it is 3 clicks, but they must read about 300 words of tax vocabulary to be sure; basis amounts are typed with no figure from the K-1 shown beside them. |
| relevance | 1 | Shown in full to everyone, including people with no Schedule K-1; lets the user add partnership cards that cannot be completed. |
| consistency | 2 | Shared look, but nested 'section row-card' markup, help icon inside the section title, placeholder-less amount boxes mixed with 'leave blank to have it figured' in a label, and 'Your' on the spouse copy. |

## Today

A person with no Schedule K-1 opens a 1,340 px page with a four-line purpose paragraph and five boxed sections: 'Losses carried over from 2025' (yes/no), 'K-1 rental real estate' (yes/no), 'Amount at risk' (yes/no), 'Your basis in a partnership' and 'Your stock basis in an S corporation' - the last two only say that no Schedule K-1 is entered. Answering Yes to the first question with no K-1 leads to a dead end: 'No Schedule K-1 is entered for you. A carried loss belongs to its activity - enter the Schedule K-1 first, under Statements.' The two basis sections still offer 'Add a partnership' / 'Add an S corporation', which open a card (a card inside a card) whose first field is a select with nothing to pick. With K-1s on file, two more sections can appear (interests disposed of; self-employment tax from a passive partnership). The words 'passive', 'at risk', 'basis' and 'activity' are used throughout without explanation on the page.

| Section | Opens when | Questions | Remark |
|---|---|---|---|
| Losses carried over from 2025 | always | 1 | Yes reveals one amount box per Schedule K-1 on file (label = the K-1's name), or the dead-end note when there is none. |
| K-1 rental real estate | always | 1 | One yes/no in a card with Clear; applies only when a K-1 has an amount in box 2. |
| Amount at risk | always | 2 | Yes/no, then one amount; plus one amount per partnership K-1 and read-only lines from last year's return when available. |
| K-1 interests disposed of in 2026 | a passive K-1 is marked final | 1 | From code, not seen. One yes/no per final K-1. |
| Self-employment tax from a passive partnership | a passive partnership K-1 has box 14 code A earnings | 1 | From code, not seen. An election-like question per K-1. |
| Your basis in a partnership | always (cards via 'Add a partnership') | 6 | Per partnership: select, 3 amounts (+1 conditional), 1 yes/no. Nested card. |
| Your stock basis in an S corporation | always (cards via 'Add an S corporation') | 4 | Per corporation: select, 2 amounts, 1 yes/no. Nested card. |

Counts: sections 5, questions default 3, questions all open 16, help icons 15, notes 4, words all open 325, height default px 1340, height expanded px 1996, first question y px 386

## Findings

- **[High / relevance / effort S]** A filer with no Schedule K-1 sees five sections and three questions about K-1 losses ('Do you have passive losses from a Schedule K-1 that couldn't be deducted in 2025 or earlier?', 'Did you actively participate in 2026 in the rental real estate reported in box 2 of a Schedule K-1?', 'Is any of your investment in a passive K-1 activity not at risk?') plus two sections that only say 'No Schedule K-1 (Form 1065) is entered for you...'.
  - Evidence: passive-activity-carryforward-taxpayer.default.png (1,340 px); component :114-167, :218-292
  - Recommendation: Do not list the form unless a Schedule K-1 is on file. If opened without one: a single line 'This is only for people with a Schedule K-1. Add the K-1 under Statements first' with a link, and no inputs. (S7, S5)
- **[High / defect / effort S]** Dead ends: (1) answering Yes to the first question with no K-1 shows 'No Schedule K-1 is entered for you. A carried loss belongs to its activity - enter the Schedule K-1 first, under Statements.' and no box; (2) 'Add a partnership' and 'Add an S corporation' create cards whose first field, 'Partnership (Schedule K-1 item A)', is an empty select, directly under a note saying no K-1 is entered.
  - Evidence: passive-activity-carryforward-taxpayer.expanded.p01 tile (y~486 and y~1080-1210); component :121-122, :224-255
  - Recommendation: Disable or hide the Add buttons and the gate until a matching K-1 exists; make the 'under Statements' text a link in the first note (the two later notes already link). (S7, S23)
- **[High / sections / effort L]** The form is organised by tax rule, not by K-1: carried losses, rental participation, at-risk, disposals, self-employment tax, partnership basis, S corporation basis. A person with one partnership K-1 must find that partnership in up to five places, and the sidebar name ('Suspended passive losses') describes only the first.
  - Evidence: component template :114-292; findings/deductions.md item 9
  - Recommendation: One card per Schedule K-1 on file ('Acme Partners LP - Schedule K-1'), holding only the questions that K-1 raises: carried loss, rental participation (if box 2), money at risk, what you paid in (basis), sold this year (if final). Rename the form to match. (S10, S11, S12)
- **[High / language / effort M]** Unexplained terms in questions: 'passive losses', 'actively participate', 'not at risk', 'Amount at risk in those activities', 'Basis before this year's losses - leave blank to have it figured from the K-1', 'Loss not allowed in earlier years because of basis', 'Stock basis before this year's payouts (Form 7203 line 6)', '... dispose of the entire interest in a fully taxable transaction to an unrelated party?', '... treat the deduction for half of the self-employment tax from this partnership as a passive deduction (Form 8582)?'.
  - Evidence: component :177-178, :201-202, :246-250, :286-287, :420-431
  - Recommendation: Rewrite each as a plain question with a concrete example (see label_rewrites); keep the tax term in muted text after it for people copying from a preparer's worksheet. (S14, S20)
- **[Medium / language / effort S]** The purpose paragraph is four lines and 75 words: '... Enter what carried over from 2025, and the figures the partnership doesn't report (the amount at risk and the basis), so the right part of the loss is deducted in 2026. Rental properties and farm rentals owned directly have their own carryover boxes on those screens.' The carried-loss note sends the user to 'Form 8582 Part VII, column (c), of the 2025 worksheets'.
  - Evidence: passive-activity-carryforward-taxpayer.default.png (y~262-340); component :123-124
  - Recommendation: One sentence of purpose; move the rest to help. Name the place on last year's paper in help with a picture or a plain description ('the last page of last year's Form 8582 worksheets, the column headed Unallowed loss'). (S1, S21)
- **[High / prefill / effort L]** Carried losses and basis are typed from last year's worksheets even though the app keeps cross-year carryforwards; only the at-risk amount shows last year's value ('... not allowed under the at-risk rules on your 2025 return here. It is used because the box is blank.').
  - Evidence: component :159-165 (priorAtRisk only); CLAUDE.md lists carryforward bridges; findings/deductions.md item 9
  - Recommendation: Bring last year's unallowed passive loss, at-risk loss and ending basis in for each K-1 when the 2025 return was done here; show them filled with 'from your 2025 return - change'. (S9, S26)
- **[Medium / flow / effort M]** 'K-1 rental real estate' asks one question for all K-1s together ('... the rental real estate reported in box 2 of a Schedule K-1?') and is shown even when no K-1 has a box 2 amount; 'Amount at risk' asks one total 'Amount at risk in those activities' for all activities together, then per-partnership boxes below a grey note.
  - Evidence: passive-activity-carryforward-taxpayer.expanded.p01 tile (y~603-960); component :133-151
  - Recommendation: Ask the participation question per K-1 that has rental real estate income or loss, and the at-risk question per K-1 that shows a loss; hide both otherwise. (S7, S11)
- **[Medium / layout / effort M]** Basis cards are a section inside a section (card in card) with their own Clear / Remove; labels wrap to two lines above 282 px boxes ('Basis at the start of the year (your basis at the end of last year)', 'Basis before this year's losses - leave blank to have it figured from the K-1'), so the three boxes of a row sit at different heights than a single-line neighbour would.
  - Evidence: passive-activity-carryforward-taxpayer.expanded.p01 tile (y~1100-1290); metrics: controlWidths 282 x7; component :229
  - Recommendation: No nested cards: the K-1 card is the only card; basis is a small sub-group in it. Shorter labels with the hint as muted text under the label. (S10, S14, S19)
- **[Medium / other / effort M]** No feedback: after entering carried losses and basis the user is not told how much loss is usable this year or what stays suspended; the K-1's own loss for this year is not shown beside the boxes.
  - Evidence: template has no result line
  - Recommendation: Per K-1: show 'This year's K-1 loss: $X; allowed so far: $Y; carried to 2027: $Z' after compute. (S13, S9)
- **[Low / language / effort S]** Person wording slips on the spouse copy: section titles 'Your basis in a partnership', 'Your stock basis in an S corporation' and label '(your basis at the end of last year)' on the spouse tab.
  - Evidence: metrics passive-activity-carryforward-spouse.default.json headings; component :220, :246, :260
  - Recommendation: Use the person's name or 'your spouse's' as the questions already do. (S20)
- **[Low / consistency / effort S]** Help icon sits inside two section titles (and again on the first field of each card, opening the same text); the two single-question sections each have a Clear button; amount boxes have '0.00' placeholders although blank and zero mean different things here ('leave blank to have it figured').
  - Evidence: component :220-222, :240-241, :343
  - Recommendation: One help per concept at the question; no Clear on a single yes/no; when blank means 'work it out for me', say so under the box, not with a 0.00 placeholder. (S10, S21, S18)
- **[Low / accessibility / effort S]** Small radios, pale borderless boxes, notes at 13.6 px; the per-K-1 yes/no blocks label the group with a 'for' pointing at a div (not a form control), so the question is not announced as the group's name by all screen readers.
  - Evidence: component :299-316 (label for = radiogroup div id); screenshot
  - Recommendation: Use fieldset/legend or aria-labelledby for yes/no groups; standard segmented control. (S17, S25, S16)

## Proposed form

1. **No K-1 state** - shown when: No Schedule K-1 on file (if the form is reachable at all)
   - One line: 'This is only for people with a Schedule K-1. [Add a Schedule K-1]'
   - _No inputs, no Add buttons._
2. **Summary of your K-1s** - shown when: One or more K-1s on file
   - List: '<Name> - partnership - loss of $4,200 this year', '<Name> - S corporation - income of $9,000' ...
   - _Tells the user which K-1s need anything: those with a loss, a final mark, box 2 rental, or payouts. K-1s with only income and no carryover show 'Nothing needed'._
3. **<K-1 name> (one item card per K-1 that needs something)** - shown when: The K-1 shows a loss, is final, has rental real estate, has payouts over what was invested, or had a carryover last year
   - Loss from earlier years not used yet (pre-filled from the 2025 return when available)
   - (if rental real estate) Did you take part in decisions for this rental in 2026 and own at least 10%?
   - (if a loss) Is part of your money in this business protected from loss? - if Yes: How much of your own money could you actually lose? - Loss from 2025 held back for this reason
   - (partnership, if a loss or payouts) What you had invested at the start of 2026 - Earlier losses you could not use because nothing was left invested
   - (S corporation, if a loss or payouts) What you had invested before this year's payouts - Earlier losses not used
   - (if payouts are more than you had invested) Have you owned your share for one year or less?
   - (if marked final) Did you sell or give up all of your share in 2026 to someone not related to you, in a fully taxed sale?
   - _The card title is the K-1's name; collapsed summary when done. Conditions are read from the K-1 statement._
4. **A K-1 from an earlier year that you no longer receive** - shown when: Last year's return carried a loss for a K-1 not on file this year, or the user clicks 'I have a loss left from a K-1 I no longer get'
   - Name of the business
   - Loss not used yet
   - _Covers today's '(no Schedule K-1 this year)' rows._
5. **Less common situations (closed, inside each card)** - shown when: User opens it
   - Your basis before this year's loss, if you worked it out yourself
   - Part of an earlier loss that counts for the business income deduction
   - Count the self-employment tax deduction from this partnership with its passive losses? (only for a partnership with self-employment earnings)
6. **Result** - shown when: After compute
   - Per K-1: 'Loss used in 2026: $X. Carried to 2027: $Y.'
   - _S13._

## Label rewrites

| Current | Proposed | Why |
|---|---|---|
| Suspended passive losses (Form 8582) | Schedule K-1 losses and limits | Covers all the subjects on the screen and names the paper the user holds. |
| Do you have passive losses from a Schedule K-1 that couldn't be deducted in 2025 or earlier? | Did last year's return leave you with K-1 losses you could not use yet? | Plain; pre-filled when last year was done here. |
| <K-1 name> (amount box under 'Enter each activity's loss not allowed in 2025 - Form 8582 Part VII, column (c)') | Loss from <K-1 name> not used by the end of 2025 | The label should say what the amount is, not only whose. |
| Did you actively participate in 2026 in the rental real estate reported in box 2 of a Schedule K-1? | For <K-1 name>'s rental property: did you take part in decisions in 2026, such as approving tenants, rents or repairs, and own at least 10%? | Explains 'actively participate'; asked per K-1. |
| Is any of your investment in a passive K-1 activity not at risk? | Is part of your money in <K-1 name> protected from loss - for example covered by a loan you do not have to repay yourself, or by a guarantee? | Explains 'not at risk' by example. |
| Amount at risk in those activities | How much of your own money could you actually lose in <K-1 name>? | Per K-1, plain. |
| Basis at the start of the year (your basis at the end of last year) | What you had invested in <partnership> at the start of 2026 (your 'basis' at the end of 2025) | Explains basis as money invested; keeps the term. |
| Basis before this year's losses - leave blank to have it figured from the K-1 | Your basis before this year's loss (optional - we work it out from the K-1 if you leave it empty) | Moves the instruction out of the label into an '(optional)' hint. |
| Loss not allowed in earlier years because of basis | Earlier losses from <partnership> you could not use because you had nothing left invested | Plain. |
| Qualified part of that loss allowed this year (Form 8995 line 3) - optional | (Less common) Part of that loss that counts for the business income deduction | Very rare; move out of the main row. |
| Stock basis before this year's payouts (Form 7203 line 6) | What you had invested in <S corporation> before this year's payouts (Form 7203, line 6) | Plain first, reference after. |
| Did you own this share for one year or less? | Have you owned your share of <name> for one year or less? | Names the thing; needed only when payouts exceed basis. |
| <K-1>: did you dispose of the entire interest in a fully taxable transaction to an unrelated party? | Did you sell or give up all of your share of <K-1 name> in 2026, to someone not related to you, in a sale where the whole gain or loss is taxed? | Three conditions in plain words. |
| <K-1>: treat the deduction for half of the self-employment tax from this partnership as a passive deduction (Form 8582)? | (Less common) Count the self-employment tax deduction from <K-1 name> with its passive losses? | Should be decided from the K-1 where possible (deductions.md row 20). |

## Notes and help

| Current | Action | Proposed |
|---|---|---|
| If a partnership, S corporation, estate or trust gave you a passive loss on a Schedule K-1 that couldn't be deducted, it carries forward until there is passive income to use it against. Enter what carried over from 2025, and the figures the partnership doesn't report (the amount at risk and the basis)... | shorten | For people with a Schedule K-1 from a business they do not work in. Tell us about losses left from earlier years and how much you have invested, so the right amount of loss is used. |
| No Schedule K-1 is entered for you. A carried loss belongs to its activity - enter the Schedule K-1 first, under Statements. | shorten | Add the Schedule K-1 first (Statements), then come back. [Add a Schedule K-1] |
| Enter each activity's loss not allowed in 2025 - Form 8582 Part VII, column (c), of the 2025 worksheets. Leave an activity blank when nothing carried over. | move to help | On page: 'Leave empty if nothing was left over.' In help: where to find the figure on last year's Form 8582 worksheets. |
| A partnership loss not allowed in 2025 under the at-risk rules, for each partnership: | shorten | Loss from 2025 held back because your money was not at risk |
| <K-1>: $X not allowed under the at-risk rules on your 2025 return here. It is used because the box is blank. | keep | From your 2025 return: $X. [Change]  (shown in the box itself, not as a separate line) |
| No Schedule K-1 (Form 1065) is entered for you. Enter it under Schedule K-1 (Form 1065) first; a partnership is picked from it here. | cut | (section hidden when there is no partnership K-1) |
| These passive Schedules K-1 are marked as your final K-1. | shorten | This K-1 is marked 'final' - it looks like you left this business in 2026. |

## Hide when not relevant

| What | Hide when | The app already knows from |
|---|---|---|
| Whole form (sidebar item) | No Schedule K-1 (1065, 1120-S or 1041) on file for the person | Statements: schedule-k1-1065 / -1120s / -1041 (the component already loads them into carryRows, partnerships, sCorporations) |
| 'K-1 rental real estate' question | No K-1 has an amount in box 2 (net rental real estate income or loss) | K-1 statement box 2 |
| 'Amount at risk' questions | No K-1 shows a loss this year and none had an at-risk carryover | K-1 statement boxes 1-3; last year's return (priorAtRisk) |
| 'Your basis in a partnership' and 'Add a partnership' | No Schedule K-1 (Form 1065) on file | partnerships list in the component |
| 'Your stock basis in an S corporation' and 'Add an S corporation' | No Schedule K-1 (Form 1120-S) on file | sCorporations list in the component |
| 'Did you own this share for one year or less?' | Payouts on the K-1 do not exceed the basis entered | K-1 distributions box vs the basis fields |
| Self-employment tax question | No passive partnership K-1 with box 14 code A (already so) | K-1 box 14 (component seRows) |
| Disposal question | No K-1 marked final (already so) | K-1 'final K-1' checkbox (component dispositions) |

## Ask once

| Question | Also asked on | Should live on |
|---|---|---|
| Whether the K-1 activity is passive / whether the person materially participates | The Schedule K-1 statement screens and Rental & royalty / business screens (not re-checked here) | The K-1 entry; this form reads it |
| Loss carried from last year | Rental properties and farm rentals have their own carryover boxes (the subtitle says so); QBI deduction asks about a loss carried forward from 2025 | One 'From last year' source: last year's return, shown where each amount is used |
| Active participation in rental real estate | Rental & royalty income screen for directly owned rentals | Per property / per K-1, same wording in both places |
| S corporation stock basis | Any Form 7203 inputs elsewhere (not checked) | One basis entry per S corporation |

## Fill in for the user

| Field | From | How shown |
|---|---|---|
| Carried passive loss per K-1 | Last year's return done here (Form 8582 worksheets) | Filled, 'from your 2025 return - change' |
| At-risk loss carried | Last year's return (already read: priorAtRisk) | In the box, not as a side note |
| Basis at the start of the year | Last year's ending basis when done here; K-1 item L capital account as a hint for partnerships | Filled with source; hint line 'Your K-1 shows a capital account of $X' |
| Which K-1s need anything | K-1 statement amounts (loss, box 2, final mark, distributions) | Summary list at the top |
| Partnership / S corporation name in each card | K-1 on file | Card title - no select needed |

## Input speed

- Typical user: An investor with one partnership K-1 showing a small loss and a carried loss from 2025, return done elsewhere last year (estimate).
- Today: Estimate: 5 clicks (3 yes/no, Add a partnership, select), 2-3 typed amounts found on last year's worksheets, 1.6 screens, about 300 words of tax vocabulary to read; a K-1 holder with nothing unusual still reads all of it to answer 3 times No.
- After: Estimate: 2-3 clicks and 1-2 typed amounts inside one card named after the K-1; a K-1 holder with only income sees 'Nothing needed' and leaves.
- Biggest saving: Deciding from the K-1 itself which questions can apply, so most K-1 holders answer nothing and nobody without a K-1 sees the form.

## Quick wins

- Hide 'Add a partnership' / 'Add an S corporation' and the two basis sections when no matching K-1 exists.
- Make 'under Statements' in the first note a link.
- Fix 'Your' in two section titles and one label on the spouse copy.
- Cut the purpose paragraph to one sentence.
- Hide 'K-1 rental real estate' when no K-1 has box 2, and 'Amount at risk' when no K-1 shows a loss.
- Remove Clear from the two single-question sections.

## Bigger changes

- Rebuild around one card per K-1 with only the questions that K-1 raises.
- Pre-fill carried losses and basis from last year's return.
- Hide the form entirely without a K-1; rename and move it next to the K-1 statements.
- Per-K-1 result line after compute.

## Questions for the owner

- May the form be hidden when no Schedule K-1 is on file?
- Should carried passive losses and basis be auto-imported from last year's return (today only the at-risk loss is shown)?
- Is one at-risk amount for all activities together ('Amount at risk in those activities') what the calculation needs, or should it be per activity as Form 6198 is?
- Can the self-employment tax question be decided from the K-1 without asking?
- Rename 'Suspended passive losses' to something like 'Schedule K-1 losses and limits'?

## Possible defects

- Gate Yes with no K-1 gives no way to enter anything (note only).
- 'Add a partnership' / 'Add an S corporation' create cards with an empty select when no K-1 exists; such a card can be saved with amounts but no partnership (from code: missing answers are only listed after Save).
- Spouse copy titles say 'Your basis in a partnership' / 'Your stock basis in an S corporation'.
- The single 'Amount at risk in those activities' box covers several activities; at-risk limits apply per activity - confirm the calculation is not applying one total across K-1s.
- The first no-K-1 note is plain text while the two later ones link to the K-1 screens.
- Yes/no group label 'for' attribute points at a div, not a control (component :302-305).

## Suggestions for the standard

- Add a rule for forms that are follow-ups to a statement: one card per statement, title = the statement's name, questions chosen from the statement's own boxes.
- Add a rule: an Add button never appears when the list it picks from is empty.
- Add 'blank means we work it out' as a defined field state with its own hint style (not a 0.00 placeholder).

## Tax wording to verify

- 'Active participation' (rental real estate, $25,000 special allowance; needs 10% ownership and real decisions) is different from 'material participation' - the plain rewrite must not blur them.
- 'At risk' has a precise meaning (amounts borrowed for which the person is personally liable count as at risk; nonrecourse loans generally do not, except qualified nonrecourse real estate financing) - the example in the question is a simplification.
- 'Basis' is not simply money paid in: it moves each year with income, losses, payouts and (for partnerships) share of debts. Any plain label must keep the word 'basis' visible.
- A full disposition releases suspended losses only when the entire interest is sold in a fully taxable transaction to an unrelated party - all three conditions must survive the rewrite.
- Passive losses carry forward without a time limit; do not suggest they expire.
- Limited partners generally cannot meet the active-participation test - help should say so.

## Not checked

- The state with K-1s on file (per-K-1 boxes, disposals, self-employment section, last year's at-risk lines) was not in the captures - from code, not seen.
- The 2,534-word help file was not read in full.
- Whether the calculation uses the single at-risk amount per activity or in total was not traced in the backend.
- yamls/8582-passive-activity-carryforward-taxpayer.yaml not compared field by field.
- Not run live; word count is an estimate (rendered characters / 6).

