# Electric vehicle credit (Form 8834)

- Tab: taxpayer | Section: Deductions | Form id: `electric-vehicle-credit-taxpayer`
- Component: `us-tax-ui/src/app/forms/form-electric-vehicle-credit.component.ts:33 (template 33-93, gate wording :147)`
- Spouse copy: `electric-vehicle-credit-spouse` - Same component with 'your spouse' wording ('Does Form 8582-CR allow your spouse a qualified electric vehicle passive activity credit for 2026?', intro ends 'Enter your spouse's released credit here.'). Seen. A second sidebar entry for a credit almost nobody has.
- Purpose: A leftover credit from an electric vehicle bought before 2007 through a business or rental you did not run yourself. If part of that old credit was held back in earlier years and can be used now, enter it here. Almost nobody has one.
- Who needs it: Only someone still carrying an unused pre-2007 electric vehicle credit from a passive activity - very rare (close to nobody). People who bought an electric car recently need 'Clean vehicle credit' instead.
- Proposed name: **(not listed by default) Old electric vehicle credit (before 2007)** - Only for a leftover credit from a pre-2007 electric vehicle - most people skip this.
- Placement: merge into a 'Credits carried over from earlier years' screen (with the District of Columbia homebuyer carryover and other leftovers), or reach it from a link inside Clean vehicle credit; not a top-level item.

## Scores (1 poor - 5 good)

| Area | Score | Why |
|---|---|---|
| layout | 4 | Short and uncluttered; everything in the first window. Minus points for the full-width box, two 298 px money boxes with two-line labels, and the pointer to the right form being the palest text on the page. |
| language | 1 | The worst wording in the batch: the question is built from two form numbers and a legal phrase ('qualified electric vehicle passive activity credit'); labels are 'last year's Form 8582-CR' and 'Form 8834 line 1'. The honest sentence 'Most people have none' is buried in the intro. |
| sections | 4 | One section for one topic - fine, though it is a single-question card with a Clear button. |
| flow | 3 | Gate then amounts. The either/or between the two amounts is expressed only by 'Or:' at the start of a label. |
| speed | 4 | Three inputs at most; nothing to save. |
| relevance | 1 | A near-extinct credit is listed for every filer and spouse under a name that collides with the credit people actually look for. |
| consistency | 3 | Shared frame and bar. The gate is not a 'Did you ... in 2026?' fact; the title of the section ('Released credit') and of the page do not match the sidebar wording pattern of 'Clean vehicle credit'; the redirect link vanishes after Yes. |

## Today

The sidebar says 'Electric vehicle credit (Form 8834)', which every recent electric-car buyer will click. The page then explains in two dense lines that it is 'An old credit for electric vehicles placed in service before 2007, held back because it came from a passive activity and released in 2026 on Form 8582-CR (Passive Activity Credit Limitations). Most people have none'. One box, 'Released credit', asks 'Does Form 8582-CR allow you a qualified electric vehicle passive activity credit for 2026?' (first question y=346) with a pale pointer to Clean vehicle credit. Yes shows two amounts side by side that are alternatives joined by the word 'Or:' in the second label. The whole page is one screen (856 px), 3 controls, 3 help icons.

| Section | Opens when | Questions | Remark |
|---|---|---|---|
| Released credit | always; the two amounts appear after Yes | 3 | Gate names a form the user has never heard of. The amounts are 'Credit not allowed last year (last year's Form 8582-CR)' and 'Or: credit allowed for 2026 on Form 8582-CR, if figured yourself (Form 8834 line 1)'. The pointer to Clean vehicle credit disappears once Yes is chosen. |

Counts: sections 1, questions default 1, questions all open 3, help icons 3, notes 2, words all open 104, height default px 856, height expanded px 856, first question y px 346

## Findings

- **[High / relevance / effort M]** 'Electric vehicle credit (Form 8834)' sits in every filer's list two rows from 'Clean vehicle credit (Form 8936)'. Someone who bought an electric car in 2026 is likely to open this one first and meet 'placed in service before 2007' and 'Form 8582-CR'.
  - Evidence: shell.component.ts:1089-1090; sidebar in electric-vehicle-credit-taxpayer.expanded.t1.png; findings/deductions.md
  - Recommendation: Remove from the default list. Reach it from a line inside Clean vehicle credit ('Have an unused credit from an electric vehicle bought before 2007?') or from a 'Credits carried over from earlier years' screen. (S7, S6)
- **[High / language / effort S]** Gate: 'Does Form 8582-CR allow you a qualified electric vehicle passive activity credit for 2026?' - asks the user to consult another IRS form the app (by its own intro) works out.
  - Evidence: form-electric-vehicle-credit.component.ts:147; expanded.t1.png y=384
  - Recommendation: Ask the fact: 'Do you have an unused credit for an electric vehicle that a business or rental you did not run yourself bought before 2007?' (S5, S20, S14)
- **[Medium / language / effort S]** The two amount labels: 'Credit not allowed last year (last year's Form 8582-CR)' and 'Or: credit allowed for 2026 on Form 8582-CR, if figured yourself (Form 8834 line 1)'. Two alternatives shown as two equal boxes; a user may fill both.
  - Evidence: form-electric-vehicle-credit.component.ts:72, 80; expanded.t1.png y=446-515
  - Recommendation: Ask one amount ('Unused credit left from earlier years') and put the second behind a link 'I already worked out how much I can use this year'. Say what happens when both are filled. (S6, S11, S14)
- **[Medium / prefill / effort M]** The carried-over amount is typed every year even when last year's return was prepared here.
  - Evidence: template :70-77; no prior-year read in the component (grep for 8582 / passive shows only labels)
  - Recommendation: Bring the unused amount forward from the 2025 return and show it as a fact; then the form needs no input at all. (S9, S5, S26)
- **[Medium / reveal / effort S]** 'A vehicle placed in service after 2022 goes on Clean vehicle credit.' is pale grey, shown only while the gate is unanswered or No, and gone after Yes - when a confused clean-vehicle buyer most needs it.
  - Evidence: template :64-67; default vs expanded screenshots
  - Recommendation: Make it the first line of the page, normal contrast, as a button-like link: 'Bought an electric car recently? Go to Clean vehicle credit.' (S21, S22)
- **[Low / other / effort M]** No result and no explanation of what limits the amount: the user types a carried-over credit and never learns how much is used in 2026.
  - Evidence: template has no result line
  - Recommendation: Result line after compute: 'Used this year: $x. Still carried forward: $y.' (S13)
- **[Medium / language / effort S]** Intro: 'An old credit for electric vehicles placed in service before 2007, held back because it came from a passive activity and released in 2026 on Form 8582-CR (Passive Activity Credit Limitations). Most people have none - a vehicle bought recently is on Clean vehicle credit (Form 8936).'
  - Evidence: expanded.t1.png y=262-300
  - Recommendation: Lead with who it is not for: 'Most people do not need this page. It is only for an unused credit from an electric vehicle bought before 2007.' (S1, S21)

## Proposed form

1. **Redirect line** - shown when: always, first line
   - _'Bought an electric car recently? Go to Clean vehicle credit.'_
2. **Opening question (no card)** - shown when: no carried amount is known from the 2025 return; otherwise replaced by 'From your 2025 return: $x unused - change'
   - Do you have an unused credit for an electric vehicle that a business or rental you did not run yourself bought before 2007? (Yes / No)
3. **The amount** - shown when: step 2 = Yes
   - Unused credit left over from earlier years
   - (link) I already worked out how much I can use this year - opens: Amount you can use in 2026
   - _Result after compute: 'Used this year: $x. Still carried forward: $y.'_

## Label rewrites

| Current | Proposed | Why |
|---|---|---|
| Electric vehicle credit (Form 8834) | Old electric vehicle credit (before 2007) | Stops the collision with Clean vehicle credit. |
| Does Form 8582-CR allow you a qualified electric vehicle passive activity credit for 2026? | Do you have an unused credit for an electric vehicle that a business or rental you did not run yourself bought before 2007? | A fact the rare holder knows; no form numbers. |
| Credit not allowed last year (last year's Form 8582-CR) | Unused credit left over from earlier years (see your 2025 Form 8582-CR) | Plain first, source second. |
| Or: credit allowed for 2026 on Form 8582-CR, if figured yourself (Form 8834 line 1) | Amount you can use in 2026, if you have already worked it out (optional) | Marks it as the optional alternative. |
| Released credit | (no section title needed) | One short block; 'released' is jargon. |
| A vehicle placed in service after 2022 goes on Clean vehicle credit. | Bought an electric car recently? Go to Clean vehicle credit. | 'Placed in service' is tax language. |

## Notes and help

| Current | Action | Proposed |
|---|---|---|
| An old credit for electric vehicles placed in service before 2007, held back because it came from a passive activity and released in 2026 on Form 8582-CR (Passive Activity Credit Limitations). Most people have none - a vehicle bought recently is on Clean vehicle credit (Form 8936). | shorten | Most people do not need this page. It is only for an unused credit from an electric vehicle bought before 2007 through a business or rental you did not run yourself. |
| A vehicle placed in service after 2022 goes on Clean vehicle credit. | keep | Bought an electric car recently? Go to Clean vehicle credit. (Always visible, first line.) |

## Hide when not relevant

| What | Hide when | The app already knows from |
|---|---|---|
| Whole form and spouse copy (sidebar) | no unused amount came from the 2025 return and the user has not asked for it from Clean vehicle credit or a carried-over-credits screen | prior-year return (verify whether the carryforward bridges include it); user choice |
| Opening question | a carried amount is known | prior-year return |
| Second amount ('if figured yourself') | until the user asks | user action |

## Ask once

| Question | Also asked on | Should live on |
|---|---|---|
| Passive activity credit not allowed last year | Suspended passive losses (Form 8582) and any Form 8582-CR input; General business credit carryovers | One 'Credits and losses carried over from earlier years' screen (also holding the District of Columbia homebuyer carryover and similar leftovers) |

## Fill in for the user

| Field | From | How shown |
|---|---|---|
| Unused credit from earlier years | 2025 return prepared here | 'From your 2025 return: $x - change' |

## Input speed

- Typical user: Estimate: almost every visitor is a recent electric-car buyer who opened the wrong page
- Today: Estimate: read two dense lines, answer No or find the pale link - 1-2 clicks, 20-30 seconds of confusion
- After: Estimate: never sees the page; the rare holder answers 1 question and types 1 amount (or none when carried forward)
- Biggest saving: Removing the entry from the default list.

## Quick wins

- Rename the sidebar entry so it cannot be mistaken for Clean vehicle credit.
- Put the Clean vehicle redirect first, at normal contrast, always visible.
- Reword the gate as a fact without form numbers.
- Mark the second amount as an optional alternative.

## Bigger changes

- Remove from the default sidebar; open from Clean vehicle credit or a carried-over-credits screen.
- Carry the unused amount forward from last year's return and show the used / remaining result.

## Questions for the owner

- May this page leave the sidebar and be reached only from Clean vehicle credit or a 'carried over from earlier years' page? Example: a 2026 electric-car buyer would see only 'Clean vehicle credit'.
- When both amounts are filled, which one wins? The screen does not say.

## Possible defects

- The redirect note to Clean vehicle credit disappears when the gate is Yes (template :64, condition m[gateKey] !== true) - seen by comparing default and expanded screenshots.
- Both amount boxes can be filled although they are alternatives; no message (from code; compute precedence not checked).
- Metrics count 2 notes in the default state and 1 in the expanded state for this reason.

## Suggestions for the standard

- A rule for near-extinct credits and carryovers: one shared 'carried over from earlier years' screen, never individual sidebar items.
- A rule that sidebar names must not collide: two entries may not differ only by a word a non-expert treats as a synonym (electric / clean vehicle).
- Redirect notes ('you probably want X') sit at the top and never disappear.

## Tax wording to verify

- The cut-off: the screen's intro says vehicles placed in service before 2007, the redirect says after 2022; the plain wording must use the date from the Form 8834 instructions.
- 'A business or rental you did not run yourself' paraphrases 'passive activity'; keep the term in help.
- The amount usable in 2026 is determined by Form 8582-CR; if the app does not compute that form for this credit, the first box alone cannot produce line 1 - verify before hiding the second box.
- I did not check whether Form 8834 is still current for 2026.

## Not checked

- Help popups and the rest of the TypeScript (save logic, precedence between the two amounts).
- yamls/8834-electric-vehicle-credit-*.yaml not compared.
- Whether a prior-year carryforward bridge exists for this credit.
- Word count is an estimate from 583 measured characters.

