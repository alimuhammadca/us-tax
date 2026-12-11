# Credit for tax credit bonds (Form 8912)

- Tab: taxpayer | Section: Deductions | Form id: `bond-credit-taxpayer`
- Component: `us-tax-ui/src/app/forms/form-bond-credit.component.ts:87 (template 87-263, bond types 299-306; help in data/bond-credit-help.ts)`
- Spouse copy: `bond-credit-spouse` - Same component. On a joint return the intro changes to 'On a joint return the bond credit for both of you is on one Form 8912. Your spouse's Forms 1097-BTC are counted from Statements; enter here a carried-over credit or a bond your spouse holds without a Form 1097-BTC.' The pass-through question on a statement row is asked on the family head's copy only (from code). Seen: title 'Credit for tax credit bonds (spouse)', same gate with 'your spouse'.
- Purpose: A few older government bonds (issued before 2018) pay their owner a tax credit instead of, or on top of, interest. If you hold one, this page works out that credit - usually straight from the Form 1097-BTC the bond issuer sent you.
- Who needs it: Holders of pre-2018 tax credit bonds (school construction, clean energy, Build America bonds) - very rare for ordinary filers, and the group shrinks every year as the bonds mature.
- Proposed name: **Bonds that pay a tax credit** - For holders of older government bonds that pay a tax credit - usually shown on Form 1097-BTC.
- Placement: move: list only when a Form 1097-BTC exists (or on request) and group with investment items next to Interest and Dividend income rather than among business credits.

## Scores (1 poor - 5 good)

| Area | Score | Why |
|---|---|---|
| layout | 3 | Compact and orderly. But: a card inside a card (S10); 288 px date boxes with 'YYYY-MM-DD' (S15); one two-line label pushes its date box 17 px below its neighbours in two rows; four dates in a row order that is not chronological; the pale grey notes; 'Forms 1097-BTC' section has a help icon where siblings have a Clear button. |
| language | 2 | The intro's first sentence is a model of plain explanation. Labels are not: 'Outstanding principal (BAB: interest payable)', 'Credit figured (line 18 (f))', 'CUSIP number (or payment dates)', 'Did this CREB credit come to you through a partnership, S corporation, estate or trust?', 'it is used here for Part III', '(Part IV)'. |
| sections | 3 | Statement list separated from hand-typed bonds - right split. The carry-over box sits inside the gate card, and the hand-typed section opens with a full blank card. |
| flow | 3 | Statement first, exceptions after - good. Inside the bond card, the acquire date comes after the disposal date and the computed credit is an input next to its own ingredients. |
| speed | 4 | Best in the batch for the normal case: with a Form 1097-BTC on file the gate is pre-answered and nothing needs typing. |
| relevance | 2 | Listed for everybody although the app knows whether a Form 1097-BTC exists; 'Bonds without a Form 1097-BTC' is always open after Yes; the form will be dead weight for nearly all users. |
| consistency | 3 | Shared frame and patterns; reuses statements properly (S9) and explains the automatic answer. Differences: private 3-column 'bc-row'; date format; help-icon-in-header; 'row-card' nested card; yes/no inside a bullet list item for the pass-through question. |

## Today

A two-line intro, then one boxed question: 'Did you hold a tax credit bond in 2026 (a Form 1097-BTC, or a bond issued before 2018 that pays a tax credit)?' (first question y=346). The form answers it Yes by itself when a Form 1097-BTC is on file and says so - a good pattern. Yes shows 'Unused credit carried from 2025 (line 3)', a 'Forms 1097-BTC' box (a list of statements, or a pale sentence saying none is entered) and 'Bonds without a Form 1097-BTC' with a 'Bond 1' card inside the card: 12 boxes in three columns (bond type, issuer name, city/state, EIN, four dates, CUSIP, principal, rate, credit). All open: 1,366 px, 14 controls, 15 help icons. Labels carry 'BAB', 'CUSIP', '(line 3)', '(line 18 (f))', 'Part III', 'Part IV'.

| Section | Opens when | Questions | Remark |
|---|---|---|---|
| Claiming the credit | always; pre-answered Yes when a Form 1097-BTC is on file | 2 | Gate plus, after Yes, the carried-over credit box. Title is about a decision ('Claiming'); the question is a fact - good. |
| Forms 1097-BTC | gate = Yes | 2 | Read-only list from Statements with links; for a clean renewable energy bond row, a pass-through yes/no and an income amount. Empty state is a pale sentence ending 'it is used here for Part III.' |
| Bonds without a Form 1097-BTC | gate = Yes; a 'Bond 1' card is shown open in the capture | 14 | The rare path (bond held with no statement) takes most of the page and looks like the main task. |

Counts: sections 3, questions default 1, questions all open 14, help icons 15, notes 3, words all open 193, height default px 856, height expanded px 1366, first question y px 346

## Findings

- **[High / relevance / effort M]** The form is in every filer's list, though the app can tell who needs it: the gate is already auto-answered from Form 1097-BTC ('We answered Yes because a Form 1097-BTC is entered for you.').
  - Evidence: form-bond-credit.component.ts:103-104; shell.component.ts:1087-1088
  - Recommendation: List the form only when a Form 1097-BTC is on file, a carry-over came from last year's return, or the user picked it under 'less common investments'. (S7, S5)
- **[High / reveal / effort S]** 'Bonds without a Form 1097-BTC' shows a full 12-box 'Bond 1' card as soon as the gate is Yes (in the capture), with the pale note 'Only a bond held directly or through a nominee, or a credit passed through without a Form 1097-BTC (Part IV).' A statement holder thinks they must fill it.
  - Evidence: bond-credit-taxpayer.expanded.t1.png y=735-1270
  - Recommendation: Replace with one link at the end: 'I hold a tax credit bond but got no Form 1097-BTC'. The card appears only after that click. (S6, S11)
- **[Medium / language / effort S]** Labels need bond-desk knowledge: 'Outstanding principal (BAB: interest payable)', 'Credit rate %', 'Credit figured (line 18 (f))', 'CUSIP number (or payment dates)', 'Date you acquired it - blank if held since it was issued', bond types as acronyms 'CREB', 'NCREB', 'QECB', 'QZAB', 'QSCB', 'BAB'.
  - Evidence: form-bond-credit.component.ts:156-173, 299-306; expanded.t1.png y=863-1200
  - Recommendation: Plain labels with the acronym in muted text; split the principal / interest-payable label by bond type instead of a bracket (see label rewrites). (S14, S20)
- **[Medium / speed / effort S]** 'Credit figured (line 18 (f))' is an input beside principal and rate; a note then says 'Left blank, the credit is $x (principal x rate x n% for the year, from the dates).' The user is offered a box for something the app computes.
  - Evidence: form-bond-credit.component.ts:171-185
  - Recommendation: Show the computed credit as a result line; put 'use a different amount' behind a link. (S13, S26)
- **[Medium / flow / effort S]** The four dates read: 'Date issued', 'Date it matures', 'Date disposed of (if any)', 'Date you acquired it - blank if held since it was issued' - acquisition after disposal, and the two-line label drops its box below the others.
  - Evidence: expanded.t1.png y=953-1100
  - Recommendation: Order: issued, matures, then 'Did you own it for all of 2026?' - No opens 'Date you bought it' and 'Date you sold it'. Dates as MM/DD/YYYY, 160 px. (S11, S15, S6)
- **[Medium / validation / effort S]** 'Issued after December 31, 2017: no credit for this bond.' appears as small amber text after the date is typed, and the rest of the card stays open.
  - Evidence: form-bond-credit.component.ts:169
  - Recommendation: Ask the issue date first; when it is after 2017, show the verdict as the card's result and hide the other boxes. (S7, S13, S23)
- **[Low / language / effort S]** Empty state: 'No Form 1097-BTC (Bond Tax Credit) is entered for you. Add each one on Form 1097-BTC; it is used here for Part III.' - pale grey, with a form-part reference that tells the user nothing.
  - Evidence: expanded.t1.png y=645; template :114-118
  - Recommendation: 'No Form 1097-BTC entered yet. Add it (link) - we take the credit from it.' at normal contrast. (S21, S22)
- **[Medium / prefill / effort M]** 'Unused credit carried from 2025 (line 3)' is an empty box inside the gate card. Whether last year's unused credit is brought in automatically is not shown.
  - Evidence: form-bond-credit.component.ts:105-107; expanded.t1.png y=446-500
  - Recommendation: If the 2025 return was prepared here, show it as a fact with 'change'; otherwise ask it under 'less common' ('Did your 2025 Form 8912 show credit you could not use?'). (S9, S6)
- **[Medium / other / effort S]** The intro says 'The credit also counts as taxable interest.' Nothing shows the user that amount or where it was added.
  - Evidence: data/bond-credit-help.ts bondCreditSubtitle
  - Recommendation: A result block: 'Credit: $x. The same $x is added to your interest income (the law treats it as interest).' (S13)
- **[Low / consistency / effort S]** On a statement row for a clean renewable energy bond, a yes/no ('Did this CREB credit come to you through a partnership, S corporation, estate or trust?') and an amount box are rendered inside a bullet list item.
  - Evidence: form-bond-credit.component.ts:120-132 (from code, not seen)
  - Recommendation: Show statement rows as the standard item card with the follow-up question under it; ask it in plain words. (S12, S10)

## Proposed form

1. **What we found (no question)** - shown when: a Form 1097-BTC is on file - then the form is listed and opens here
   - (per statement) '<Issuer> - credit $x - view statement'
   - Did you get this credit through a partnership, S corporation, estate or trust rather than owning the bond yourself? (only for the bond kind where it matters) - Yes opens: Your taxable income this year from that entity
   - _Add another Form 1097-BTC link._
2. **Opening question** - shown when: no Form 1097-BTC on file and the user opened the form from 'less common investments'
   - In 2026, did you own a bond that pays a tax credit instead of interest? (Yes / No)
   - _Yes offers: 'Add the Form 1097-BTC you received' (to Statements) or 'I got no Form 1097-BTC'._
3. **Result** - shown when: any statement or bond
   - _'Bond credit: $x. The same amount is added to your interest income.'_
4. **Less common (closed disclosure)** - shown when: always after step 1 or 2
   - Bond credit you could not use on your 2025 return (shown as a fact when carried from last year's return here)
   - I hold a tax credit bond but got no Form 1097-BTC - opens a bond card: Date issued (after 2017 ends the card) / Kind of bond / Issuer name, city and state, tax ID / Date it matures / Did you own it for all of 2026? (No: date bought, date sold) / Bond ID number (CUSIP) / Face amount (or 2026 interest for a Build America bond) / Credit rate - then the result line with 'use a different amount'
   - _Bond cards titled with the issuer; collapsed summary when done._

## Label rewrites

| Current | Proposed | Why |
|---|---|---|
| Did you hold a tax credit bond in 2026 (a Form 1097-BTC, or a bond issued before 2018 that pays a tax credit)? | In 2026, did you own a bond that pays a tax credit instead of interest (you would have received Form 1097-BTC)? | Leads with the thing, then the paper that proves it. |
| Unused credit carried from 2025 (line 3) | Bond credit you could not use on your 2025 return | No line number; says what it is. |
| Bond type | Kind of bond (printed on the bond or the broker statement) | Tells where to look; options need full names first, acronym after. |
| Issuer EIN | Issuer's tax ID number (EIN) | Plain first. |
| Date disposed of (if any) | Date you sold or redeemed it (if you did in 2026) | 'Disposed of' is form language. |
| Date you acquired it - blank if held since it was issued | Date you bought it (leave blank if you have owned it since it was issued) | Sentence form. |
| CUSIP number (or payment dates) | Bond ID number (CUSIP) - or the dates it pays, if it has no number | Explains CUSIP. |
| Outstanding principal (BAB: interest payable) | Face amount of the bond you hold (for a Build America bond: the interest it paid you in 2026) | Removes the acronym bracket; better still, switch the label by bond type. |
| Credit rate % | Credit rate set for this bond (%) | Slightly clearer; help says where it is published. |
| Credit figured (line 18 (f)) | (replace by a result line) Credit for this bond: $x - use a different amount | Computed value should not be an input. |
| Did this CREB credit come to you through a partnership, S corporation, estate or trust? | Did you get this credit through a partnership, S corporation, estate or trust rather than owning the bond yourself? | No acronym. |
| Bonds without a Form 1097-BTC | A bond with no Form 1097-BTC (less common) | Marks it as the exception. |

## Notes and help

| Current | Action | Proposed |
|---|---|---|
| Some bonds issued before 2018 pay a tax credit instead of (or as well as) interest. If you held one in 2026, the credit is figured from the Forms 1097-BTC entered on Statements and the bonds listed here. The credit also counts as taxable interest. | shorten | Some bonds issued before 2018 pay a tax credit instead of interest. We take the credit from your Form 1097-BTC. The credit is also taxed as interest. |
| We answered Yes because a Form 1097-BTC is entered for you. | keep | We found a Form 1097-BTC from <issuer>, so this applies to you. |
| No Form 1097-BTC (Bond Tax Credit) is entered for you. Add each one on Form 1097-BTC; it is used here for Part III. | shorten | No Form 1097-BTC entered yet - add it. |
| Only a bond held directly or through a nominee, or a credit passed through without a Form 1097-BTC (Part IV). | move to help | Use this only if nobody sent you a Form 1097-BTC for the bond. |
| Left blank, the credit is $x (principal x rate x n% for the year, from the dates). | merge | Credit for this bond: $x (face amount x rate, for the part of 2026 you owned it). |
| Issued after December 31, 2017: no credit for this bond. | keep | This bond was issued after 2017, so it does not give a tax credit. |

## Hide when not relevant

| What | Hide when | The app already knows from |
|---|---|---|
| Whole form (sidebar) | no Form 1097-BTC on file, no carry-over from last year, and not chosen by the user | Statements: 1097-btc entries (already read for the auto-answer); prior-year return |
| Opening yes/no | a Form 1097-BTC is on file (today it is pre-answered but still shown) | same |
| 'Bonds without a Form 1097-BTC' card | until the user asks for it | user action |
| All bond boxes after the issue date | issue date is after December 31, 2017 | issue date on the card (after2017 already computed) |
| Bought / sold dates | the bond was owned all year | new yes/no on the card |
| Pass-through question | bond kind is not a clean renewable energy bond (already) | statement / bond type |

## Ask once

| Question | Also asked on | Should live on |
|---|---|---|
| Issuer name, EIN, bond kind, credit amount | Form 1097-BTC statement | The statement (already the case) |
| The credit as taxable interest | Interest income (verify whether the user is asked to type it there as well) | Computed from this form; shown read-only on Interest income |
| Unused credit from 2025 | Prior-year carryovers screen (verify) | One place, displayed here |

## Fill in for the user

| Field | From | How shown |
|---|---|---|
| Gate | Form 1097-BTC on file (already) | Statement of fact instead of a pre-ticked radio |
| Credit per bond | Form 1097-BTC box 1 (already listed) | Row per statement with amount and link |
| Credit for a hand-typed bond | face amount x rate x share of year (already computed as a note) | Result line |
| Carried-over credit and bond details | 2025 return prepared here | 'From your 2025 return - change' |

## Input speed

- Typical user: An investor with one Form 1097-BTC already entered under Statements
- Today: Estimate: 0-1 clicks (gate pre-answered), read three boxes including an empty 12-box bond card, Save - 1 click, 0 typed, 1.7 screens
- After: Estimate: read one statement row and the result - 0 clicks, 0 typed, half a screen
- Biggest saving: Removing the open blank bond card and the pre-answered question.

## Quick wins

- Do not open a blank 'Bond 1' card; use a link 'I got no Form 1097-BTC'.
- Plain labels; full bond names before acronyms; drop '(line 3)', '(line 18 (f))', 'Part III', 'Part IV'.
- Reorder the dates; MM/DD/YYYY.
- Normal contrast for the empty-state and section notes.
- Turn 'Credit figured' into a result line.

## Bigger changes

- List the form only when a statement or carry-over exists.
- Result block that also shows the amount added to interest income.
- Carry-over and bond details brought forward from last year's return.
- On a joint return, one household screen.

## Questions for the owner

- May this form disappear from the sidebar unless a Form 1097-BTC is on file or the user asks for it? Example: today all users see 'Credit for tax credit bonds (Form 8912)'; afterwards only bondholders would.
- Is the credit automatically added to interest income, or must the user also type it on Interest income? The intro says it 'counts as taxable interest' without saying who adds it.

## Possible defects

- Date boxes show 'YYYY-MM-DD' (seen) - differs from the standard MM/DD/YYYY; shared control.
- 'Forms 1097-BTC' and 'Bonds without a Form 1097-BTC' have no Clear button while other sections do (seen; noted earlier in findings/deductions.md) - probably intended for the read-only list, inconsistent for the bonds section.
- Field key 'line19BaseCreditAmount' labelled 'line 18 (f)' - a field named for a line that has since moved (name only).
- 'Date you acquired it...' two-line label misaligns its box with the row (seen, y=1034-1105).

## Suggestions for the standard

- The 'We answered Yes because <statement> is entered' note should become the standard S5 pattern - but as a fact line replacing the question, not a pre-ticked radio.
- A rule for 'exception without a statement' paths: a link, never an open blank card.
- A rule that computed values are never inputs; an override sits behind 'use a different amount'.

## Tax wording to verify

- 'Pays a tax credit instead of interest' is right for most tax credit bonds, but Build America bonds pay interest and a credit; the gate wording should keep 'instead of or as well as'.
- The principal / interest-payable distinction by bond type and the credit rate source must follow the Form 8912 instructions exactly; my label split is a suggestion.
- The pass-through limit (credit limited by income from the entity) applies to specific bond kinds; I relied on the screen's logic, not the instructions.
- Whether unused bond credit from 2025 can still be carried must be checked for each bond kind.

## Not checked

- A Form 1097-BTC row, the auto-answer note and the pass-through question: from code, not seen (no statement in the capture account).
- The lower end of the page (Add a bond, action bar) not viewed; help text not read.
- yamls/8912-bond-credit-*.yaml not compared.
- Whether the credit flows into interest income automatically.
- Word count is an estimate from 1,082 measured characters.

