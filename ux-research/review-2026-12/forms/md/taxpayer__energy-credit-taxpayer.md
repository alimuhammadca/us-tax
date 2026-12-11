# Home energy credits (Form 5695)

- Tab: taxpayer | Section: Deductions | Form id: `energy-credit-taxpayer`
- Component: `us-tax-ui/src/app/forms/form-energy-credit.component.ts:77 (template; about 300 template lines are switched off for 2026 by costsEarnCredit = TAX_YEAR < 2026, :425); help in data/energy-credit-help.ts`
- Spouse copy: `energy-credit-spouse` - Seen (screens/spouse/energy-credit-spouse.default.png): same single box; gate reworded 'Does your spouse have a residential clean energy credit carried over from 2025 that isn't on E2E's screen?' and a subtitle that explains the joint case ('On a joint return it goes on the same Form 5695 (Residential Energy Credits), line 1.'). It uses the person's name ('E2E's screen') where sibling screens say 'the Family Head's screen'. On a joint return a second screen for a second carryover amount is hard to justify - one box 'your spouse's unused credit' on the main page would do.
- Purpose: The tax credits for solar panels and energy-saving home improvements ended for anything paid for after 2025. For 2026 the only thing left is solar-type credit from 2025 that you could not use in full and are carrying over.
- Who needs it: Rare in 2026: only people whose 2025 return showed unused residential clean energy credit (2025 Form 5695 line 16) - typically a large solar installation and a small tax bill. People who improved their home in 2026 get nothing and need to be told so.
- Proposed name: **Solar credit left over from 2025** - These credits ended on December 31, 2025; only unused solar-type credit from 2025 can still be used.
- Placement: merge with Prior-year carryovers for 2026 (one amount), leaving at most a notice here; rename the item. Restore the full screen only if the credits return.

## Scores (1 poor - 5 good)

| Area | Score | Why |
|---|---|---|
| layout | 4 | One window, question at y 346, one box - the cleanest page of the batch; only the full-width box, the 298 px borderless amount and a repeated amber paragraph count against it. |
| language | 3 | The subtitle's first sentence is plain and honest. The question itself needs the 2025 paper form ('your 2025 Form 5695 line 16'), 'residential clean energy credit' is the statute's name, and the amount is labelled '(line 1)'. |
| sections | 3 | One box whose title repeats the page title and a Clear pill for a single yes/no. |
| flow | 2 | The person most likely to come - someone who bought solar or windows in 2026 - is asked about a carryover and must infer from the subtitle that their purchase earns nothing; the explicit 'ended' message shows only after answering Yes to the carryover. |
| speed | 3 | One click and one number - but the number is on last year's return, which the app may already hold. |
| relevance | 2 | The menu name promises credits that no longer exist; the item is shown to everyone; the carryover is not taken from the prior-year return on screen; a spouse copy exists for a second amount. |
| consistency | 3 | Shared look. Deviations: the warning duplicates the subtitle; the spouse copy uses the person's name while siblings say 'Family Head'; carryovers of other credits live on other screens (General business credit, Prior-year carryovers). |

## Today

The menu still says 'Home energy credits (Form 5695)'. The page fits one window: a 2-line subtitle that begins well ('The home energy credits ended for costs paid after 2025.'), and one box titled 'Home energy credits' with one yes/no - 'Do you have a residential clean energy credit carried over from 2025 (your 2025 Form 5695 line 16)?'. A Yes shows one amount, 'Credit carried over from 2025 (line 1)', and an amber paragraph that repeats the subtitle. Expanded and default captures are the same height (856 px). The rest of the component - solar, insulation, doors, windows, heat pumps, audits, shared homes - is hidden for 2026.

| Section | Opens when | Questions | Remark |
|---|---|---|---|
| Home energy credits | always | 2 | Gate + one amount. The amount is imported from last year's return when it was done here and the box is blank (help text) - the screen does not show the imported figure. The amber 'ended' warning appears only after a Yes, i.e. to the one group it does not concern. |
| (switched off for 2026) Solar, wind, geothermal, batteries and fuel cells; main home; Insulation, doors and windows; Heating, cooling, water heating and electrical panels; Home energy audit; Subsidies and shared homes | tax year before 2026 (from code, not rendered) | 50 | Not reviewed in depth - not reachable in 2026. Noted for a possible return of the credits: 'QMID' in three places, free-text 'one address per line' boxes, '(line n)' in every label. |

Counts: sections 1, questions default 1, questions all open 2, help icons 2, notes 2, words all open 105, height default px 856, height expanded px 856, first question y px 346

## Findings

- **[High / relevance / effort S]** The sidebar item is still 'Home energy credits (Form 5695)' although, as the page itself says, 'The home energy credits ended for costs paid after 2025.' A homeowner who installed solar or new windows in 2026 opens it expecting a credit.
  - Evidence: screens/deductions/energy-credit-taxpayer.default.png (sidebar, title 'Home energy credits (E2E)'); us-tax-ui/src/app/forms/form-energy-credit.component.ts:425
  - Recommendation: Rename for 2026 to what is left: 'Solar credit left over from 2025'. If the item stays under the old name, the first thing on the page must be the answer to the 2026 buyer. (S7 S14)
- **[High / flow / effort S]** The explicit message for 2026 buyers - 'The residential clean energy credit and the energy efficient home improvement credit ended for costs paid after 2025. The 2026 Form 5695 only carries over an unused residential clean energy credit from 2025.' - appears only after the user answers Yes to having a carryover; a person who answers No (the 2026 buyer) never sees it, only the subtitle.
  - Evidence: screens/deductions/energy-credit-taxpayer.expanded.png (y 521-540, amber, shown after Yes); us-tax-ui/src/app/forms/form-energy-credit.component.ts:102-104 (*ngIf on && !costsEarnCredit)
  - Recommendation: Show a plain notice before the question, for everyone: 'Paid for solar, windows, insulation or a heat pump in 2026? Sorry - these credits ended on December 31, 2025, so there is nothing to claim.' Then the carryover question. (S5 S11)
- **[High / prefill / effort M]** The carryover is the 2025 Form 5695 line 16. When last year's return was done here it is 'brought in for you when this box is blank' (help text) - but the screen still asks the yes/no and shows an empty box, so the user cannot see that it was brought in or how much.
  - Evidence: us-tax-ui/src/app/data/energy-credit-help.ts:53-56; screens/deductions/energy-credit-taxpayer.expanded.png (y 447-500)
  - Recommendation: With a 2025 return in the app: no question - 'From your 2025 return: $1,840 of solar credit carried over. We will use it.' Without one: ask, and say where to look. (S8 S9 S26)
- **[Medium / language / effort S]** The gate needs last year's paperwork and the credit's legal name: 'Do you have a residential clean energy credit carried over from 2025 (your 2025 Form 5695 line 16)?'; the amount is 'Credit carried over from 2025 (line 1)'.
  - Evidence: screens/deductions/energy-credit-taxpayer.default.png (y 384); us-tax-ui/src/app/forms/form-energy-credit.component.ts:99, :489-494
  - Recommendation: 'Did you install solar panels, a home battery, geothermal or wind power before 2026 and still have credit you couldn't use on your 2025 return?' Help: 'Look at line 16 of your 2025 Form 5695.' (S14 S20)
- **[Low / sections / effort S]** A box titled 'Home energy credits' under a page titled 'Home energy credits', holding one yes/no and a 'Clear' pill.
  - Evidence: screens/deductions/energy-credit-taxpayer.default.png (y 322-475)
  - Recommendation: No box title; question directly under the notice. (S10)
- **[Medium / other / effort S]** A separate spouse screen exists to enter one more number ('a residential clean energy credit carried over from 2025 that isn't on E2E's screen'), which on a joint return 'goes on the same Form 5695 ... line 1'.
  - Evidence: screens/spouse/energy-credit-spouse.default.png; us-tax-ui/src/app/data/energy-credit-help.ts:28-31
  - Recommendation: On a joint return ask on the one page: 'Does your spouse have their own unused credit from 2025 (from a separate 2025 return)?' -> amount. Keep a spouse screen only for separate returns. (S8)
- **[Medium / other / effort M]** Carryovers are scattered: this credit's here, the District of Columbia homebuyer credit on its own screen, business credits on General business credit, others on 'Prior-year carryovers' (Personal).
  - Evidence: findings/deductions.md DE-12; sidebar in screens/deductions/energy-credit-taxpayer.default.png
  - Recommendation: Move this single amount to 'Prior-year carryovers' as 'Solar / clean energy credit not used in 2025' and drop the screen for 2026. (S8)
- **[Low / validation / effort S]** From code: Save on the untouched screen reports 'Saved. Still to answer: the first question.' - a reminder that does not even name the question; a carryover Yes with a blank amount is saved with no message (for 2026 nothing else is checked).
  - Evidence: us-tax-ui/src/app/forms/form-energy-credit.component.ts:661-666, :778
  - Recommendation: No reminder for an untouched optional gate; after Save say what will be used: 'Saved. We will use $1,840 carried over from 2025.' (S23 S24)
- **[Low / other / effort L]** For a later year (if Congress restores the credits) the hidden part needs the same treatment as other long forms: 'QMID' unexplained in three places, '(line 18a)'-style labels, free-text 'one address per line' boxes, repeated-item cards with both Clear and Remove. Not reachable in 2026.
  - Evidence: us-tax-ui/src/app/forms/form-energy-credit.component.ts:111-287 (from code, not rendered)
  - Recommendation: Do not invest now; note it for the year the credits return. (S6 S12 S14)

## Proposed form

1. **Notice** - shown when: always
   - (read-only) The credits for solar and energy-saving home improvements ended on December 31, 2025. Nothing you paid for in 2026 earns a credit.
   - _First line of the page, in normal text (not amber, not faint)._
2. **Unused credit from 2025** - shown when: always; one question
   - (2025 return in the app with line 16 above zero) read-only: 'From your 2025 return: $1,840 of unused solar credit. We will use it.' - change
   - (otherwise) Do you still have credit from solar panels, a home battery, geothermal or wind power that you couldn't use on your 2025 return? (Yes / No) -> Unused credit from 2025 ($) - line 16 of your 2025 Form 5695
   - (joint return) Does your spouse have their own unused credit from 2025? -> amount
   - _After a calculation: 'Used this year: $1,200. Carried to 2027: $640.' Best home for this step: the Prior-year carryovers screen, in which case this page is only the notice with a link._

## Label rewrites

| Current | Proposed | Why |
|---|---|---|
| Home energy credits (Form 5695) | Solar credit left over from 2025 | Says what is actually available in 2026. |
| Do you have a residential clean energy credit carried over from 2025 (your 2025 Form 5695 line 16)? | Do you still have credit from solar panels, a home battery, geothermal or wind power that you couldn't use on your 2025 return? | Plain; the line reference goes to help. |
| Credit carried over from 2025 (line 1) | Unused credit from 2025 ($) - line 16 of your 2025 Form 5695 | Tells the user where the number is. |
| Does your spouse have a residential clean energy credit carried over from 2025 that isn't on E2E's screen? | Does your spouse have their own unused credit from 2025 (for example from a separate 2025 return)? | Explains when this happens. |
| Home energy credits (box title) | (remove) | Repeats the page title. |

## Notes and help

| Current | Action | Proposed |
|---|---|---|
| The home energy credits ended for costs paid after 2025. For 2026, enter only a residential clean energy credit you couldn't use on your 2025 return and carry over to this year (Form 5695 (Residential Energy Credits), line 1). | shorten | The credits for solar and energy-saving home improvements ended on December 31, 2025 - nothing paid for in 2026 counts. If you still have unused solar credit from 2025, enter it here. |
| The residential clean energy credit and the energy efficient home improvement credit ended for costs paid after 2025. The 2026 Form 5695 only carries over an unused residential clean energy credit from 2025. | merge | Merge into the notice at the top; do not repeat after the amount. |
| Help 'Credit carried over from 2025 (line 1)': '... If last year's return was done here, it is brought in for you when this box is blank; a typed amount is used instead.' | shorten | Show the fact on screen instead: 'From your 2025 return: $1,840.' |

## Hide when not relevant

| What | Hide when | The app already knows from |
|---|---|---|
| The carryover yes/no | last year's return was done in the app - show the imported amount (or 'none') instead | prior-year return import described in us-tax-ui/src/app/data/energy-credit-help.ts:53-56 (backend EnergyCreditInputs) |
| The whole screen for 2026 (keep only a notice / move the amount to Prior-year carryovers) | tax year 2026 or later | costsEarnCredit flag (us-tax-ui/src/app/forms/form-energy-credit.component.ts:425) |
| Spouse copy | joint return (same Form 5695 line 1) - ask on the main page | filing-status (isMfj already read) |
| Amber 'ended' paragraph after the amount | always - replaced by the notice at the top | n/a |

## Ask once

| Question | Also asked on | Should live on |
|---|---|---|
| Unused credit carried from 2025 | Prior-year carryovers (Personal); Last year 1040 upload | Prior-year carryovers |
| Main home address (older years) | Address | Address (the hidden part already fills it: 'Filled in from your address on Address. Check it.') |

## Fill in for the user

| Field | From | How shown |
|---|---|---|
| Credit carried over from 2025 | 2025 return done in the app (Form 5695 line 16) | Read-only tagged value with 'change' |
| Result | computed 2026 Form 5695 (credit used / carried to 2027) | One line after calculation |

## Input speed

- Typical user: A homeowner who bought energy improvements in 2026 (gets nothing) - more common than the person with a 2025 carryover.
- Today: Estimate: opens 'Home energy credits', reads the subtitle, meets a question about a 2025 carryover, answers No, Save - 2 clicks and some doubt about whether their 2026 purchase was understood. Carryover holder: 1 click + 1 typed number looked up on last year's return.
- After: Estimate: 2026 buyer reads one clear sentence - 0 clicks. Carryover holder with last year's return here: 0 typed, 0-1 clicks.
- Biggest saving: Telling 2026 buyers the answer in the first line, and importing the 2025 figure visibly.

## Quick wins

- Rename the sidebar item and page for 2026.
- Move the 'ended' sentence above the question, in normal text, and drop the amber repeat.
- Reword the gate without 'residential clean energy credit' and the form line.
- Show the amount imported from last year's return.
- Remove the box title and the Clear pill.

## Bigger changes

- Move the carryover amount to Prior-year carryovers and retire the screen for 2026.
- One page for both spouses on a joint return.
- A shared 'credit ended' pattern with Empowerment zone, Clean vehicle and Alternative fuel refueling.

## Questions for the owner

- May the 2026 item be renamed 'Solar credit left over from 2025' (or moved into Prior-year carryovers)? Example: a homeowner who bought windows in 2026 sees 'these credits ended on December 31, 2025' at once.
- When last year's return was done in the app, may the carryover be shown as a fact instead of asked?
- Is a separate spouse screen needed on a joint return for this one amount?

## Possible defects

- The 'ended' warning is shown only after answering Yes to the carryover question (us-tax-ui/src/app/forms/form-energy-credit.component.ts:102), so the people it is meant for (2026 buyers, who answer No) do not get it there.
- The imported carryover is used when the box is blank but is not displayed (help text us-tax-ui/src/app/data/energy-credit-help.ts:53-56).
- Menu label promises 'Home energy credits' in a year with none.
- Spouse copy says 'E2E's screen' (person's name) while sibling screens say 'the Family Head's screen' - inconsistent naming of the other person.
- Untouched Save message: 'Saved. Still to answer: the first question.' (us-tax-ui/src/app/forms/form-energy-credit.component.ts:662).

## Suggestions for the standard

- Add the 'ended credit' rule (same as proposed for Form 8844): menu label and first line say it ended; only what can still count is asked.
- Add: an imported prior-year value is always shown with its source; a blank box must never secretly mean 'use the import'.
- Add: a warning must not repeat the subtitle.

## Tax wording to verify

- Only the residential clean energy credit (solar, wind, geothermal, battery, fuel cell - Part I) carries forward; the energy efficient home improvement credit (insulation, windows, heat pumps - Part II) never did. The plain question must not suggest unused window or heat-pump credit can be carried.
- 'Ended on December 31, 2025' follows the app's own statement (P.L. 119-21: expenditures after 2025); property paid for in 2025 but installed in 2026 is an edge case the plain sentence should not decide - leave it to help with the IRS wording.
- The 2025 line reference (Form 5695 line 16) is from the screen's own text; the 2026 form puts the carryover on line 1 per the code comments.

## Not checked

- Nothing run live. The pre-2026 body (about 300 template lines) is not rendered and was read only for structure.
- Whether the import from the 2025 return is implemented end to end (taken from help text and backend class names).
- yamls/5695-energy-credit-taxpayer.yaml not read.

