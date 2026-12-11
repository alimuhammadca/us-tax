# District of Columbia homebuyer credit (Form 8859)

- Tab: taxpayer | Section: Deductions | Form id: `carryforward-homebuyer-credit-taxpayer`
- Component: `C:/us-tax/us-tax-ui/src/app/forms/form-carryforward-homebuyer-credit.component.ts:34`
- Spouse copy: `carryforward-homebuyer-credit-spouse` - Seen: screens/spouse/carryforward-homebuyer-credit-spouse.default.png. Joint return subtitle: 'On a joint return there is one Form 8859 (...), on the Family Head's screen. Use this screen only if your spouse's own unused credit isn't in the Family Head's amount.' Gate: 'Does your spouse have an unused District of Columbia first-time homebuyer credit that isn't in the Family Head's amount?'. The internal term 'Family Head' appears three times in user text. The import note ('filled from line 4 of its Form 8859') is not shown on the spouse copy.
- Purpose: If you bought your first home in Washington, DC years ago and still have part of that old credit left over, enter the leftover amount so it can be used this year.
- Who needs it: Only someone who claimed the DC first-time homebuyer credit (homes bought before 2012) and has still not used all of it. Very rare - the subtitle itself says 'Most people have none.'
- Proposed name: **(no item of its own - a row on 'Carried over from earlier years')** - Amounts you could not use on earlier returns and may use now; most are filled in from last year's return.
- Placement: merge with the other 'carried over from earlier years' forms (Electric vehicle credit Form 8834, General business credit carryovers, Prior-year minimum tax credit, the carryover parts of Mortgage interest credit and Home energy) into one screen; reason: two controls do not justify a sidebar item on two tabs (DE-12).

## Scores (1 poor - 5 good)

| Area | Score | Why |
|---|---|---|
| layout | 3 | Fits one window and is tidy; but full-width card for two controls, a two-line label over a 298 px box, and the note in failing-contrast grey. |
| language | 3 | The gate is clear to the rare person it concerns; the amount label is a form-line reference and the note ('filled from line 4 of its Form 8859') is awkward; 'Family Head' leaks on the spouse copy. |
| sections | 3 | One card, fine; violates the 'no card for a single yes/no' rule only until Yes is chosen. |
| flow | 4 | Gate then amount - nothing to reorder. |
| speed | 4 | Two answers at most, and the amount is imported when last year was done here. |
| relevance | 1 | A menu item, on both tabs, for a credit almost nobody has; the app can tell from last year's return whether there is anything to carry. |
| consistency | 3 | Shared frame and controls; wording of 'carried forward' differs from siblings ('carryover', 'unused'), and the import is described in a note instead of being shown as a value. |

## Today

A one-question screen. A two-line paragraph explains that the credit 'ended years ago; only an unused credit still carried forward can be used in 2026 ... Most people have none.' A card 'Unused credit' asks 'Do you have an unused District of Columbia first-time homebuyer credit carried forward to 2026?'. Yes shows one money box, 'Unused credit (line 4 of your 2025 Form 8859)', and a pale grey note: 'When last year's return was done here and this is blank, it is filled from line 4 of its Form 8859.' Reset and Save follow. The whole page fits in one window (856 px).

| Section | Opens when | Questions | Remark |
|---|---|---|---|
| Unused credit | always | 2 | One yes/no and one amount; card with a Clear button. |

Counts: sections 1, questions default 1, questions all open 2, help icons 2, notes 2, words all open 95, height default px 856, height expanded px 856, first question y px 346

## Findings

- **[High / relevance / effort M]** 'District of Columbia homebuyer credit (Form 8859)' is a permanent item in every filer's Deductions list on both tabs, for a credit whose own subtitle says 'ended years ago ... Most people have none.'
  - Evidence: shell.component.ts:1117-1118; screens/deductions/carryforward-homebuyer-credit-taxpayer.default.png
  - Recommendation: Remove the menu item. Show the question only as one row on a single 'Amounts carried over from earlier years' screen, and only when last year's return (done here or uploaded) had a Form 8859 amount - or when the user opens 'Less common'. (S6, S7)
- **[High / prefill / effort M]** The import is described, not shown: 'When last year's return was done here and this is blank, it is filled from line 4 of its Form 8859.' The user cannot see whether an amount was found or what it is; the box shows the placeholder '0.00'. The gate is still asked even when last year's return answers it.
  - Evidence: component :75-77; expanded.png y 540 (note) and y 497 (empty box)
  - Recommendation: When last year's return has the amount: skip the gate and show 'Unused credit from 2025: $1,250 (from last year's return - change)'. When it has none: do not ask at all. (S5, S8, S9)
- **[Low / language / effort S]** Amount label: 'Unused credit (line 4 of your 2025 Form 8859)' - useful only to someone holding last year's paper form; wraps to two lines over a 298 px box.
  - Evidence: amountLabel; expanded.png y 446-463
  - Recommendation: 'Credit left over from 2025' with the line reference in muted text beneath: 'Last year's Form 8859, line 4'. (S14)
- **[Medium / language / effort S]** Spouse copy uses the internal role name: 'on the Family Head's screen', 'isn't in the Family Head's amount' (subtitle, gate and help).
  - Evidence: dcHomebuyerSubtitle; data/dc-homebuyer-credit-help.ts; screens/spouse/carryforward-homebuyer-credit-spouse.default.png
  - Recommendation: Use the person's name or 'your' ('... that is not already in the amount on <name>'s screen'). Better: one row per return, no spouse copy on a joint return. (S20)
- **[Low / accessibility / effort S]** The import note is pale grey (measured rgb 148,163,184 on white, about 2.6:1 - ratio calculated).
  - Evidence: expanded.png y 540; metrics carryforward-homebuyer-credit-taxpayer.expanded.json: note 'section-instructions' colour rgb(148,163,184)
  - Recommendation: Normal muted colour at 4.5:1 or better; or remove the note by showing the value. (S22)
- **[Low / consistency / effort S]** Easily confused with two other items: 'Homebuyer credit repayment (Form 5405)' (hidden for 2026) and 'Mortgage interest credit (Form 8396)'. The help has to say 'It is not the national first-time homebuyer credit of 2008-2010, which is repaid on Form 5405.'
  - Evidence: data/dc-homebuyer-credit-help.ts; findings/deductions.md DE-4
  - Recommendation: On the merged carryover screen, name the row 'Washington, DC first-home credit (bought before 2012)' so nobody mistakes it for something current. (S14, S20)
- **[Low / other / effort S]** No result: the user is not told how much of the leftover is used this year and how much carries on to 2027 (the help explains the limit in terms of 'the Tax Liability Limit Worksheet ... Credit Limit Worksheet B').
  - Evidence: help priorYearForm8859Line4Carryforward
  - Recommendation: After compute: 'Used this year: $...; left for 2027: $...'. (S13)

## Proposed form

1. **Carried over from earlier years (shared screen)** - shown when: Listed when last year's return (done here or uploaded) carried anything forward, or opened by the user
   - _One row per carried amount, each 'From last year's return: $... (change)'. Rows with nothing known are not shown._
2. **Row: Leftover Washington, DC first-home credit** - shown when: Last year's Form 8859 line 4 is above zero, or the user adds it from 'Add an amount that is not listed'
   - Credit left over from 2025 (pre-filled when known)
   - _No yes/no gate: an amount means yes. On a joint return one amount for the return; a separate return shows it on each spouse's own leg._
3. **Add an amount that is not listed (less common)** - shown when: Closed disclosure
   - Which carryover? (list, including 'Leftover Washington, DC first-home credit')
   - Amount
   - _For users whose last year's return was not done here and not uploaded._
4. **Result** - shown when: After compute
   - _'Used this year: $...; left for 2027: $...'._

## Label rewrites

| Current | Proposed | Why |
|---|---|---|
| Do you have an unused District of Columbia first-time homebuyer credit carried forward to 2026? | Do you still have part of the old Washington, DC first-time homebuyer credit left to use? | 'Carried forward' explained by 'left to use'; 'old' signals it is not a current credit. |
| Unused credit (line 4 of your 2025 Form 8859) | Credit left over from 2025 (muted: last year's Form 8859, line 4) | Plain label; reference second. |
| When last year's return was done here and this is blank, it is filled from line 4 of its Form 8859. | From last year's return: $... (change) | Show the value instead of describing the mechanism. |
| Does your spouse have an unused District of Columbia first-time homebuyer credit that isn't in the Family Head's amount? | Does your spouse have a leftover DC homebuyer credit of their own that is not in the amount already entered? | Removes 'Family Head'. |
| Unused credit (section title) | (no card title needed for one question) | S10: no card around a single yes/no. |
| District of Columbia homebuyer credit (Form 8859) | Leftover Washington, DC first-home credit | Says it is a leftover, not a current credit. |

## Notes and help

| Current | Action | Proposed |
|---|---|---|
| The District of Columbia first-time homebuyer credit ended years ago; only an unused credit still carried forward can be used in 2026, on Form 8859 (Carryforward of the District of Columbia First-Time Homebuyer Credit). Most people have none. | shorten | Only for people who bought a first home in Washington, DC before 2012 and still have part of that credit left. Most people can skip this. |
| On a joint return there is one Form 8859 (...), on the Family Head's screen. Use this screen only if your spouse's own unused credit isn't in the Family Head's amount. | cut | (Not needed with one row per return. Until then: 'On a joint return the amount on <name>'s screen usually covers you both. Add an amount here only if your spouse has a separate leftover credit.') |
| Help 'Unused credit from 2025': ... limited to the tax less most other credits (the Tax Liability Limit Worksheet, which uses Schedule 8812 ... Credit Limit Worksheet B when Schedule 8812 directs it - figured for you) ... | shorten | Enter the amount from line 4 of last year's Form 8859. We use as much as your tax allows this year and carry the rest to next year. |

## Hide when not relevant

| What | Hide when | The app already knows from |
|---|---|---|
| The whole form / row | Last year's return (done here or uploaded) shows no Form 8859 line 4 amount and the user has not added one | the prior-year carryforward bridge already imports Form 8859 line 4 (component note; MEMORY: carryforward bridges incl. Form 8859 line 4 -> 1); uploaded last-year Form 1040 |
| The yes/no gate | Always - an amount above zero is the answer | the amount itself |
| Spouse copy on a joint return | Always (one Form 8859 per joint return) | filing-status (already read: isMfs) |

## Ask once

| Question | Also asked on | Should live on |
|---|---|---|
| Unused credit carried from last year | Auto-import from last year's return; the prior-year carryovers screen (form-prior-year-carryovers.component.ts - not checked whether this amount is also there) | Last year's return; one carryovers screen for manual entry |
| Spouse's share of the same joint amount | Family Head tab and spouse tab | One amount per joint return |

## Fill in for the user

| Field | From | How shown |
|---|---|---|
| Credit left over from 2025 | Line 4 of last year's Form 8859 when last year's return was done here (already imported when blank) | As a filled value with its source and 'change' - not as an empty box with a note |
| Gate | Same import | Not asked |

## Input speed

- Typical user: Almost nobody. The real user: someone who bought in DC around 2010 and still carries a small unused credit, with last year's return done here
- Today: Estimate: find the item among 33, 1 click (Yes), 0-1 typed amount (the import fills it silently if blank), Save. Everyone else: one more menu item to read and skip, on two tabs.
- After: Estimate: 0 clicks and 0 typing when last year's return is here (value shown on the carryovers screen); 1 choice + 1 amount otherwise.
- Biggest saving: Removing a menu item from every filer's list; for the real user, seeing the imported amount instead of guessing whether it was filled.

## Quick wins

- Show the imported amount in the box (or as text) instead of the note.
- Remove 'Family Head' from the spouse copy and its help.
- Rename the amount label to 'Credit left over from 2025' with the line reference muted.
- Shorten the subtitle to one sentence.

## Bigger changes

- Fold into a single 'Carried over from earlier years' screen and drop both sidebar items.
- Skip the gate when last year's return answers it.
- Show how much was used and how much carries on.

## Questions for the owner

- May the small carryover forms be merged into one 'Carried over from earlier years' screen (this changes the sidebar and several form ids)?
- When last year's return was not done here, should the upload of last year's Form 1040 try to read Form 8859, or is manual entry enough for something this rare?

## Possible defects

- User text contains 'Family Head' (spouse subtitle, spouse gate, two help items).
- The import note is hidden on the spouse copy, and the screen never shows the imported value, so the user cannot verify what will be used (from code).
- The label says 'line 4 of your 2025 Form 8859' while the help adds '(Form 8859 line 1)' - two line numbers for one box without saying one is last year's and one is this year's.

## Suggestions for the standard

- A minimum-size rule: a form with fewer than about three questions should be a row on a shared screen, not a sidebar item.
- An import rule: imported values are always displayed with their source; never 'if blank, it is filled'.
- A rule that amount-only items need no yes/no gate.

## Tax wording to verify

- 'Bought before 2012' is my shorthand for when the DC credit stopped applying to new purchases; verify the exact end date before using it in user text.
- On a joint return there is one Form 8859; on separate returns each spouse carries their own amount - the merged screen must keep that split.
- The carryforward has no expiry stated in the help; do not add wording that implies one.

## Not checked

- Help popups read from source, not seen rendered.
- The state with an imported amount (needs a prior-year return) was not captured; behaviour read from the note and code.
- Whether the prior-year carryovers screen also holds this amount.
- Word count is an estimate (rendered characters / 6); keyboard behaviour not tested; intake YAML not compared line by line.

