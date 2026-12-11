# Empowerment zone employment credit (Form 8844)

- Tab: taxpayer | Section: Deductions | Form id: `empowerment-zone-credit-taxpayer`
- Component: `us-tax-ui/src/app/forms/form-own-business-credit.component.ts:37 (shared by 4 credit screens) + config us-tax-ui/src/app/data/own-business-credit-config.ts:86-111`
- Spouse copy: `empowerment-zone-credit-spouse` - Seen (screens/spouse/empowerment-zone-credit-spouse.default.png): identical text and gate, title ends '(Form 8844) (spouse)'. The question says 'the business', not 'your spouse's business'. As pointless for 2026 as the family-head copy.
- Purpose: A credit for a business that paid wages to employees who live and work in certain distressed areas called empowerment zones - but those zones ended on December 31, 2025, so wages paid in 2026 earn nothing.
- Who needs it: For 2026: effectively nobody for their own business (very rare even before). A credit passed through from a partnership or S corporation with a fiscal year, or carried forward from earlier years, is handled on the Schedule K-1 and General business credit screens, not here.
- Proposed name: **(not listed for 2026) - else 'Empowerment zone credit (ended in 2025)'** - This credit ended on December 31, 2025; only unused credit from earlier years can still be used.
- Placement: remove from the 2026 list (or keep as a notice under a 'Business credits' group for people with a business); carryforwards stay on General business credit.

## Scores (1 poor - 5 good)

| Area | Score | Why |
|---|---|---|
| layout | 3 | Short and fits in 1.3 windows; but a 4-line full-width subtitle, a raw browser button, unstyled black result text and full-width boxes. |
| language | 2 | 'empowerment zone', 'Qualified zone wages (line 1)', 'work opportunity credit', 'The business's wage deduction goes down by the credit' - and the key fact (it ended) is buried mid-paragraph. |
| sections | 3 | Three small boxes with clear enough roles; 'The credit' is a one-question box. |
| flow | 1 | The screen asks for data first and lets the user discover (in the subtitle, or as an advisory after calculating) that the data earns nothing. |
| speed | 3 | Few fields - but every one of them is wasted effort in 2026. |
| relevance | 1 | An ended credit offered to every filer and spouse; no check for a business; nothing to gain for 2026 wages. |
| consistency | 2 | Raw 'Add an employee' button, Remove without confirmation in Clear style, black unstyled totals, title with two brackets - the same breaks as its sibling Form 8941 screen. |

## Today

Listed for every filer. The page opens with the title 'Empowerment zone employment credit (Form 8844) (E2E)' and a 4-line subtitle whose third sentence says the credit cannot be earned this year ('The IRS says the empowerment zones ran only through December 31, 2025, so wages paid in 2026 earn no credit unless Congress extends them'). Under it a box 'The credit' still asks 'Did the business pay wages in 2026 to employees who live and work in an empowerment zone?'. A Yes opens 'The business' (two dropdowns) and 'Qualified zone wages (line 1)' with an employee list (name, 'Qualified zone wages paid', 'Wages used for the work opportunity credit'), an unstyled 'Add an employee' button, and two running lines in plain black text: 'Counted: $0' per row and 'Line 1, qualified zone wages: $0'. The page happily counts wages that the calculation then ignores.

| Section | Opens when | Questions | Remark |
|---|---|---|---|
| The credit | always | 1 | One yes/no + Clear. The answer cannot produce a credit for 2026 (backend: no credit on wages paid after 2025, advisory EMPOWERMENT_ZONE_CREDIT_ENDED_2025). |
| The business | gate Yes | 2 | 'Kind of business' then 'Which business' - same block as the three sibling credit screens. |
| Qualified zone wages (line 1) | gate Yes | 3 | Employee rows of three fields; 'Counted: $X' per row and 'Line 1, qualified zone wages: $X' total - shows positive figures for 2026 wages although the return will use none. |

Counts: sections 3, questions default 1, questions all open 5, help icons 2, notes 3, words all open 160, height default px 856, height expanded px 1076, first question y px 386

## Findings

- **[High / relevance / effort S]** The credit cannot be earned for 2026, yet the screen is in every filer's list and collects wages. The only place that says so is the third sentence of the subtitle: 'The IRS says the empowerment zones ran only through December 31, 2025, so wages paid in 2026 earn no credit unless Congress extends them; a credit carried forward from an earlier year (General business credit (Form 3800) screen) or from a partnership or S corporation still counts.'
  - Evidence: screens/deductions/empowerment-zone-credit-taxpayer.default.png (subtitle y 262-340); us-tax-ui/src/app/data/own-business-credit-config.ts:88-91; us-tax-be Form8844Compute.java:20-38 (LAST_ZONE_YEAR = 2025)
  - Recommendation: Remove the entry screen for 2026. If the item must stay, replace the questions with a short notice: 'This credit ended on December 31, 2025. Unused credit from earlier years: enter it under General business credit.' with a link - nothing to answer. (S7)
- **[High / defect / effort S]** The page shows the wages as counted while the return ignores them: typing $20,000 for an employee shows 'Counted: $15,000' and 'Line 1, qualified zone wages: $15,000' (the row and total notes have no year check), but the calculation gives no line 1 for a return after 2025. The screen and the return disagree.
  - Evidence: screens/deductions/empowerment-zone-credit-taxpayer.expanded.png (y 906, 967 'Counted: $0', 'Line 1, qualified zone wages: $0'); us-tax-ui/src/app/data/own-business-credit-config.ts:40-44, :104-105; Form8844Compute.java:20-25
  - Recommendation: If entry stays, the result lines must say 'Not counted for 2026 - the zones ended on December 31, 2025'. (S13)
- **[High / flow / effort S]** The gate invites a Yes ('Did the business pay wages in 2026 to employees who live and work in an empowerment zone?') and only the calculation's advisory later explains that nothing came of it - a dead end after work (the pattern DE-21 / DE-10 in earlier findings).
  - Evidence: screens/deductions/empowerment-zone-credit-taxpayer.expanded.png; findings/deductions.md DE-10, DE-21
  - Recommendation: Tell the outcome before asking for anything. (S5 S11)
- **[Medium / relevance / effort M]** Shown without checking that the person has a business or farm; a spouse copy for every spouse.
  - Evidence: screens/deductions/empowerment-zone-credit-taxpayer.default.png (sidebar for a wage-earner test user); us-tax-ui/src/app/forms/form-own-business-credit.component.ts:298-304
  - Recommendation: As for every own-business credit: list only when a business or farm is on the return. (S7)
- **[Medium / language / effort S]** Subtitle is four lines (508 characters) mixing how the credit worked, a deduction side-effect, the ending, and where carryforwards go; section title 'Qualified zone wages (line 1)'; labels 'Qualified zone wages paid', 'Wages used for the work opportunity credit'.
  - Evidence: screens/deductions/empowerment-zone-credit-taxpayer.default.png; data/metrics/empowerment-zone-credit-taxpayer.default.json noteTotalChars 508
  - Recommendation: Lead with the ending in one sentence; drop the mechanics. (S1 S21)
- **[Low / consistency / effort S]** 'Add an employee' is an unstyled browser button; 'Remove' is a grey pill at the right with no confirmation; 'Counted: $0' and the line-1 total are 16 px black text unlike any note style; title ends '(Form 8844) (E2E)'.
  - Evidence: screens/deductions/empowerment-zone-credit-taxpayer.expanded.png (y 906-970)
  - Recommendation: Shared buttons, shared result-line style, one title pattern. (S1 S12 S13)
- **[Low / validation / effort S]** Untouched, Save reports 'Saved. Still to answer: whether there is a credit.'; with Yes and no business: '... which business; qualified zone employees'.
  - Evidence: us-tax-ui/src/app/forms/form-own-business-credit.component.ts:385-403
  - Recommendation: No reminders for an ended credit. (S23)

## Proposed form

1. **Notice (no questions)** - shown when: 2026: always, if the screen is kept at all; only for people with a business or farm
   - (read-only) This credit ended on December 31, 2025. Wages your business paid in 2026 don't earn it.
   - (link) Have unused credit from 2025 or earlier? Enter it under General business credit.
   - (link, when a K-1 shows the credit) A credit passed to you by a partnership or S corporation is already counted from its Schedule K-1.
   - _No Save bar needed. If Congress extends the zones, restore: (1) knock-out 'Did your business pay wages to employees who live and work in an empowerment zone?' (2) business shown read-only (3) employee cards: name, wages paid, wages already used for the work opportunity credit; running 'Wages that count' line._

## Label rewrites

| Current | Proposed | Why |
|---|---|---|
| Empowerment zone employment credit (Form 8844) | Empowerment zone credit (ended in 2025) | Say on the menu that it has ended. |
| Did the business pay wages in 2026 to employees who live and work in an empowerment zone? | (remove for 2026) - notice: 'This credit ended on December 31, 2025. Wages paid in 2026 don't earn it.' | The answer cannot matter. |
| Qualified zone wages (line 1) | Wages paid to employees in the zone | Only if entry returns in a later year. |
| Wages used for the work opportunity credit | Part of these wages already used for the work opportunity credit (optional) | Mark optional the standard way. |
| Counted: $0 | Counts toward the credit: $0 (up to $15,000 for each employee) | Explain the cap where the number is shown. |
| Line 1, qualified zone wages: $0 | Total wages that count: $0 | No form line in feedback. |

## Notes and help

| Current | Action | Proposed |
|---|---|---|
| A credit of 20% of the wages paid to employees who live in an empowerment zone and do most of their work for the business there - counting up to $15,000 of wages for each. The business's wage deduction goes down by the credit. The IRS says the ... | shorten | This credit ended on December 31, 2025, so wages paid in 2026 don't earn it. If you have unused credit from earlier years, enter it under General business credit. |
| Help 'Qualified zone employees' (about 70 words) | keep | Keep for a later year; not needed in 2026. |

## Hide when not relevant

| What | Hide when | The app already knows from |
|---|---|---|
| The whole screen and its sidebar item (both copies) | tax year 2026 or later (unless the zones are extended); and in any year when the person has no business or farm | TAX_YEAR / backend LAST_ZONE_YEAR = 2025 (Form8844Compute.java:38); business-income-* / farm-income-* forms |
| Employee entry | the year is after 2025 | same |
| K-1 pass-through line | no Schedule K-1 shows the credit code | K-1 statements (the component already scans codes for sibling credits, us-tax-ui/src/app/forms/form-own-business-credit.component.ts:317-328) |

## Ask once

| Question | Also asked on | Should live on |
|---|---|---|
| Which business / kind of business | Business income, Farm income; sibling credit screens (Forms 6765, 8826, 8941) | Business screens |
| Carryforward of this credit | General business credit (Form 3800) | General business credit |

## Fill in for the user

| Field | From | How shown |
|---|---|---|
| Pass-through credit | Schedule K-1 (Form 1065 box 15 / Form 1120-S box 13) credit code | Read-only line 'already counted' |

## Input speed

- Typical user: Any filer who opens it out of curiosity; a former zone employer checking whether the credit still exists.
- Today: Estimate: read 4 lines of subtitle, click Yes, 2 dropdowns, 2-3 fields per employee - all for $0; or click No and Save (2 clicks).
- After: Estimate: nothing to do - one sentence read, or the item is not listed.
- Biggest saving: Not asking for wages that cannot earn a credit.

## Quick wins

- Put the ending first in the subtitle and in the sidebar label.
- Make 'Counted' and the total say 'not counted for 2026'.
- Hide the screen for people with no business.

## Bigger changes

- Replace the 2026 screen with a notice (or drop it) and route carryforwards to General business credit.
- A per-year 'ended credits' switch shared with Home energy, Clean vehicle and Alternative fuel refueling.

## Questions for the owner

- May the 2026 Empowerment zone screen be removed or reduced to a notice? Example: a business owner sees 'This credit ended on December 31, 2025' and a link for carryforwards - no questions.
- If it stays, should typed 2026 wages be discarded on save (they are ignored by the calculation)?

## Possible defects

- Row note and total ('Counted: $X', 'Line 1, qualified zone wages: $X') show wages as counted for a year in which the calculation uses none (us-tax-ui/src/app/data/own-business-credit-config.ts:40-44, 104-105 vs Form8844Compute.java).
- The gate question can only lead to a zero result in 2026.
- 'Add an employee' unstyled native button; 'Remove' without confirmation (us-tax-ui/src/app/forms/form-own-business-credit.component.ts:123-126, :269).
- 'Saved. Still to answer: whether there is a credit.' on an untouched screen (us-tax-ui/src/app/forms/form-own-business-credit.component.ts:386).

## Suggestions for the standard

- Add a rule for ended or suspended credits: the menu label and the first line say 'ended in <year>'; no data entry is offered for amounts that cannot count; carryovers are routed to one named place.
- Add: on-screen running results must come from the same rule as the calculation for the current year.

## Tax wording to verify

- The ending rests on the Form 8844 instructions (Rev. December 2021: designations extended to December 31, 2025) and the owner's decision Q-R26-8844; if Congress extends the zones the notice must change.
- A fiscal-year partnership's or S corporation's 2025 wages can still reach a 2026 return through Schedule K-1, and carryforwards remain usable - the notice must not say 'no credit at all'.

## Not checked

- Nothing run live; the advisory text EMPOWERMENT_ZONE_CREDIT_ENDED_2025 was read in the backend source, not seen on screen.
- Not seen: the business dropdown filled, several employees, positive 'Counted' values.
- Whether the General business credit screen really takes the Form 8844 carryforward (taken from the subtitle).
- yamls/8844-empowerment-zone-credit-taxpayer.yaml not read.

