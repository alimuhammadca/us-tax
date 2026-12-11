# Self-employment tax options

- Tab: taxpayer | Section: Incomes | Form id: `se-tax-options-taxpayer`
- Component: `us-tax-ui/src/app/forms/form-se-tax-options.component.ts:124 (template 124-211; sections 64-110; help data/se-tax-options-help.ts)`
- Spouse copy: `se-tax-options-spouse` - Same component with 'your spouse' wording (screens/spouse/se-tax-options-spouse.default.png looked at: same layout).
- Purpose: Special cases that change the Social Security and Medicare tax on self-employment: ministers and church workers, approved religious exemptions, coverage under another country's system, and a choice to pay tax on a higher amount to earn Social Security credits.
- Who needs it: Ministers, church employees whose church opted out, members of exempt religious groups, people covered by a foreign social security agreement, and low-profit self-employed people who want Social Security credits. Rare; nobody without self-employment or church pay needs it.
- Proposed name: **Ministers and special self-employment tax cases** - Only for clergy, church employees, approved religious exemptions, foreign social security coverage, or choosing to earn Social Security credits on low profit (Schedule SE).
- Placement: split: carryovers to their owning forms; the rest becomes a rare, trigger-shown form ('Ministers and special self-employment tax cases'), or a less-common block at the end of Business income.

## Scores (1 poor - 5 good)

| Area | Score | Why |
|---|---|---|
| layout | 3 | Short and tidy; full-width, 3-line wrapped labels, a W-2 pick list whose empty message hangs under the first column. |
| language | 2 | Title and gate are abstractions; 'farm optional method', 'nonfarm optional method', 'Form 4029', 'Form 4361', 'fair rental value (furnished, plus utilities)'. |
| sections | 2 | Five unrelated topics under one vague name; the always-open carryover card belongs to other forms. |
| flow | 2 | Amount before the Yes/No that decides it; the most common case for this screen (minister) is not the first thing asked. |
| speed | 3 | Few fields; for nearly everyone the cost is reading a screen that does not apply and three carryover boxes that look required. |
| relevance | 1 | Shown to every person, including those with no self-employment; carryovers shown regardless of the gate; Conservation Reserve Program and farm method shown with no farm. |
| consistency | 3 | Shared look and bar; standard departures as elsewhere. |

## Today

A gate that cannot be answered from its own words ('Do any special self-employment tax situations apply to you? *') and, below it, a card that is always open: 'Carried over from last year' with three amounts about at-risk losses and section 179 - nothing to do with the title. Yes adds four cards: Church and clergy (11 fields), Other self-employment items, Exemptions, Optional methods. The all-Yes state is 2,587 px (3.2 screens) with 25 controls.

| Section | Opens when | Questions | Remark |
|---|---|---|---|
| Special situations | always | 1 | The subtitle (30 words) carries the meaning; it says 'most people answer No'. |
| Church and clergy | gate = Yes | 11 | Opens with an amount ('Wages from a church that opted out ...') before the minister Yes/No. |
| Other self-employment items | gate = Yes | 3 | Notary profit, pay from a foreign government, a Conservation Reserve Program question. |
| Exemptions | gate = Yes | 3 | Form 4029, foreign agreement, country (bordered dropdown among borderless boxes). |
| Optional methods | gate = Yes | 4 | 'Use the farm optional method?' / 'Use the nonfarm optional method?' - no reason given on screen. |
| Carried over from last year | always (even before the gate is answered) | 3 | Business and farm at-risk losses and section 179 carryover; duplicated on Business income / Farm income. |

Counts: sections 6, questions default 4, questions all open 25, help icons 25, notes 4, words all open 455, height default px 856, height expanded px 2587, first question y px 346

## Findings

- **[Medium / layout / effort M]** The white page card is 1,057 px wide and the form inside it 993 px, with no maximum width; a Yes/No question's help icon sits at the far right edge, up to 940 px away from the question it explains.
  - Evidence: data/metrics (card.w 1057, formView.w 993, maxWidth none); tiles/forms/incomes_1/se-tax-options-taxpayer.default.t1.png, expanded.t1.png, t2.png
  - Recommendation: Put the content in one reading column of about 800 px and place the help icon directly after the label text. (S2, S14)
- **[Medium / consistency / effort M]** Text and amount boxes are pale grey fills with no border (298 px wide whatever goes in them), while dropdowns and the date button have a 1 px border and white fill - two kits on one screen. Yes/No is a pair of small radio buttons.
  - Evidence: data/metrics (control borderWidth 0px); tiles/forms/incomes_1/se-tax-options-taxpayer.default.t1.png, expanded.t1.png, t2.png
  - Recommendation: Use one box style (1 px border, white, 40 px) for text, amount, select and date; size money boxes to about 160 px; make Yes/No the two-button choice. (S15, S16, S17)
- **[Medium / layout / effort M]** Reset and Save sit at the very end of the page (not sticky); on the long state the user must scroll to the bottom to save, and nothing shows where they are. 'Reset' (wipes the whole screen) is the same size as Save and sits where 'Back' would be expected.
  - Evidence: tiles/forms/incomes_1/se-tax-options-taxpayer.default.t1.png, expanded.t1.png, t2.png; form-actions bar
  - Recommendation: Sticky footer with Back / Save / Save and continue; move 'Reset this screen' into a quiet overflow action with its confirmation. (S4, S24)
- **[High / relevance / effort M]** The screen is in every person's Incomes list and its default state shows three amount boxes ('Business (Schedule C) loss carried over because of the at-risk rules', 'Farm (Schedule F) loss carried over ...', 'Section 179 deduction carried over (last year's Form 4562 line 13)') to people with no business.
  - Evidence: tiles/forms/incomes_1/se-tax-options-taxpayer.default.t1.png
  - Recommendation: Show the form only when the person has self-employment income, church wages or a minister scenario; move the three carryovers to the business / farm / assets screens (or Prior-year carryovers) where they are filled from last year. (S7, S8)
- **[High / language / effort S]** Gate: 'Do any special self-employment tax situations apply to you? *' under the title 'Special situations'. The user has to read the 30-word subtitle to learn what 'special' means.
  - Evidence: tiles/forms/incomes_1/se-tax-options-taxpayer.default.t1.png
  - Recommendation: Tick list of the five real situations with 'None of these'. (S5, S14, S20)
- **[High / sections / effort S]** 'Carried over from last year' sits inside a form about self-employment tax, always open, with the note 'An amount entered on the business or farm itself (Business income, Farm income) is used for it instead.'
  - Evidence: tiles/forms/incomes_1/se-tax-options-taxpayer.default.t1.png (y 524-655)
  - Recommendation: Remove from this form; one owner per carryover. (S8, S10)
- **[Medium / flow / effort S]** 'Church and clergy' starts with an amount, 'Wages from a church that opted out of Social Security and Medicare tax (not as a minister)', then asks 'Are you a minister, a member of a religious order or a Christian Science practitioner?'.
  - Evidence: tiles/forms/incomes_1/se-tax-options-taxpayer.expanded.t1.png (y 557-700)
  - Recommendation: Ask the two Yes/No first (minister? church employee of an opted-out church?), then the amounts each opens. (S11)
- **[Medium / language / effort M]** 'Use the farm optional method?' and 'Use the nonfarm optional method?' give no hint of what is chosen or why; the blue italic note above reads 'From your returns figured here: $400 or more of self-employment earnings in 0 of the last 3 years; the nonfarm method used in 0 earlier years. Years filed elsewhere aren't counted.'
  - Evidence: tiles/forms/incomes_1/se-tax-options-taxpayer.expanded.t2.png (y 540-680)
  - Recommendation: Ask 'Do you want to pay self-employment tax on a higher amount than your profit, to earn Social Security credits?' and show it only when profit is low enough for the method to apply; let the app pick farm or nonfarm from the kind of business. (S14, S20, S7)
- **[Medium / relevance / effort M]** 'With Conservation Reserve Program payments: were you already getting Social Security retirement or disability benefits when they were paid?' is asked of everyone who answers Yes to the gate; 'Pay from a foreign government or international organization for work in the United States' is employee pay, not self-employment.
  - Evidence: tiles/forms/incomes_1/se-tax-options-taxpayer.expanded.t2.png (y 26); us-tax-ui/src/app/forms/form-se-tax-options.component.ts:89-92
  - Recommendation: Show the first only when Farm income has Conservation Reserve Program payments; decide whether the second belongs on Employment. (S7, S11)
- **[Low / layout / effort S]** In 'Church and clergy' the W-2 pick ('Ministerial wages - the Forms W-2 with no Social Security or Medicare wages (boxes 3 and 5 blank)') takes one column with a 3-line label and an empty-state sentence below it, beside two amount boxes; the next rows then start at different heights.
  - Evidence: tiles/forms/incomes_1/se-tax-options-taxpayer.expanded.t1.png (y 737-845)
  - Recommendation: Full-width row for the pick list; amounts below it. (S2, S15)
- **[Low / prefill / effort S]** Good: carryovers and optional-method history are filled from earlier returns done here, with notes; ministerial W-2s are picked from entered statements (from code, partly seen in the blue note).
  - Evidence: us-tax-ui/src/app/forms/form-se-tax-options.component.ts:136-143 (line numbers within the class section)
  - Recommendation: Keep the data; state it as facts with 'change'. (S5)
- **[Medium / other / effort S]** Title 'Self-employment tax options' suggests choices for everyone who is self-employed; the content is mostly about clergy.
  - Evidence: tiles/forms/incomes_1/se-tax-options-taxpayer.default.t1.png (sidebar)
  - Recommendation: Rename; see proposed_name. (S1)
- **[Low / accessibility / effort S]** Help icons click-only (code reading); the checkbox list has no group label.
  - Evidence: us-tax-ui/src/app/forms/form-se-tax-options.component.ts:176-186
  - Recommendation: Real buttons; fieldset/legend for the pick list. (S25)

## Proposed form

1. **Does any of this apply?** - shown when: Form shown only with self-employment income, a church W-2 or a minister scenario
   - Do any of these describe you? Minister, member of a religious order or Christian Science practitioner / Employee of a church that does not pay Social Security tax / Approved religious exemption (Form 4029) / Covered by another country's social security / None of these
   - _'None of these' ends the form._
2. **Minister** - shown when: Minister ticked
   - Which of your Forms W-2 are for your work as a minister?
   - Does the church provide your home (a parsonage)? - Yes: what the home would rent for
   - Housing allowance the church set for you; amount you actually spent on the home
   - Meals and lodging provided for the church's convenience
   - Ministry costs you were not paid back for
   - Has the IRS approved your exemption on ministry earnings (Form 4361)?
   - _'Reasonable pay' behind an optional link._
3. **Church employee** - shown when: Ticked
   - Wages from the church (prefilled from the Form W-2 with boxes 3 and 5 empty)
4. **Exemption or foreign coverage** - shown when: Ticked
   - Has the IRS approved the Form 4029 exemption?
   - Is your self-employment covered by another country's social security under an agreement with the United States? - Yes: country
5. **Earn Social Security credits on low profit** - shown when: Shown as a one-line offer only when profit is under the method's limit
   - Pay self-employment tax on a higher amount than your profit, to earn Social Security credits?
   - $400 or more of self-employment earnings in at least 2 of the 3 years before 2026? (prefilled)
   - Earlier years you made this choice (prefilled)
   - _The app chooses farm or nonfarm from the business._
6. **Other / less common situations** - shown when: Closed
   - Part of your business profit that is notary public fees
   - Conservation Reserve Program payments while on Social Security benefits (only with such payments on Farm income)

## Label rewrites

| Current | Proposed | Why |
|---|---|---|
| Do any special self-employment tax situations apply to you? * | Do any of these describe you? (tick list) Minister, member of a religious order or Christian Science practitioner / Employee of a church that does not pay Social Security tax / Member of a religious group with an approved exemption (Form 4029) / Covered by another country's social security system / None of these | Says what 'special' means. |
| Wages from a church that opted out of Social Security and Medicare tax (not as a minister) | Wages from a church or church organization that does not withhold Social Security and Medicare tax | Plain; minister case handled by its own question. |
| Ministerial wages - the Forms W-2 with no Social Security or Medicare wages (boxes 3 and 5 blank) | Which of your Forms W-2 are for your work as a minister? | Question form; box detail in help. |
| The home's fair rental value (furnished, plus utilities) | What the home would rent for, furnished, including utilities | Plain. |
| Reasonable pay for the ministry work - only if known | Reasonable pay for your ministry work (optional) | Standard 'optional' mark. |
| Did the IRS approve your Form 4361 (exemption for ministry earnings)? | Has the IRS approved your request to be exempt from self-employment tax on ministry earnings (Form 4361)? | Meaning first, number second. |
| Did the IRS approve your Form 4029 (religious sect exemption)? | Has the IRS approved your religious group's exemption from Social Security and Medicare taxes (Form 4029)? | Same. |
| Net profit as a notary public (in your Business income) | Part of your business profit that is notary public fees | Says it is a part. |
| Use the nonfarm optional method? | Pay self-employment tax on a higher amount than your profit, to earn Social Security credits? | Says what the choice does. |
| Earlier years the nonfarm method was used (5 allowed in all) | In how many earlier years did you make this choice? (5 years allowed in total) | Question form. |
| Section 179 deduction carried over (last year's Form 4562 line 13) | Equipment write-off you could not use last year (from last year's Form 4562, line 13) | Plain; belongs on Depreciable assets. |

## Notes and help

| Current | Action | Proposed |
|---|---|---|
| Special cases that change your self-employment tax: church and clergy pay, notary fees, Conservation Reserve Program payments, exemptions, foreign agreements and the optional methods - most people answer No - and the business and farm amounts carried over from last year. | shorten | For ministers, church workers and a few other special cases. Most people can skip this. |
| An amount entered on the business or farm itself (Business income, Farm income) is used for it instead. | cut | (the carryover card leaves this form) |
| From your returns figured here: $400 or more of self-employment earnings in 0 of the last 3 years; the nonfarm method used in 0 earlier years. Years filed elsewhere aren't counted. | shorten | From your earlier returns here: self-employment earnings of $400 or more in 0 of the last 3 years. Add years you filed elsewhere. |
| No Form W-2 without Social Security or Medicare wages is entered for you - enter it under Statements. | keep | None of your Forms W-2 has boxes 3 and 5 empty. Add your church's Form W-2 under Statements. |

## Hide when not relevant

| What | Hide when | The app already knows from |
|---|---|---|
| The whole form | No Business income, Farm income, partnership self-employment earnings, church W-2 or minister scenario | business-income / farm-income gates; Schedule K-1 box 14; W-2 with boxes 3 and 5 empty; tax-scenarios-select |
| 'Carried over from last year' card | Always on this form | Owned by Business income (per business), Farm income, Depreciable assets / Prior-year carryovers |
| Farm optional method | No farm | farm-income form |
| Optional-method questions | Net profit above the method's ceiling | Computed profit of the businesses |
| Conservation Reserve Program question | No such payments entered | farm-income / farm-rental amounts |
| Notary profit | No business | business-income form |

## Ask once

| Question | Also asked on | Should live on |
|---|---|---|
| Business (Schedule C) loss carried over because of the at-risk rules | Business income ('Loss carried over from last year because of the at-risk rules') | Business income, per business |
| Farm (Schedule F) loss carried over because of the at-risk rules | Farm income (not checked in this batch) | Farm income |
| Section 179 deduction carried over | Depreciable assets / Prior-year carryovers (not checked in this batch) | Depreciable assets |
| Form 4361 approved | Business income ('Is this income from your ministry, covered by an approved Form 4361?') | This form |

## Fill in for the user

| Field | From | How shown |
|---|---|---|
| Church wages | Form W-2 with boxes 3 and 5 empty | Read-only line |
| 2-of-3-years test and earlier uses of the method | Earlier returns done here (already read) | Stated as facts with 'change' |
| Carryovers | Last year's return (already filled) | On the owning forms |

## Input speed

- Typical user: A self-employed person with none of these situations (the usual visitor) - estimate.
- Today: Reads a 30-word subtitle, answers 1 Yes/No, sees 3 empty amount boxes that look as if they need an answer; 1 screen.
- After: Never sees the form unless a trigger exists; a minister ticks one line and gets 7 questions.
- Biggest saving: Removing the form from the list for people it cannot apply to.

## Quick wins

- Rename the form and the gate card.
- Turn the gate into a tick list.
- Put the minister Yes/No before the church-wages amount.
- Hide the carryover card when the person has no business or farm.

## Bigger changes

- Remove the carryover card from this form.
- Trigger-based visibility.
- One plain optional-method question shown only when it can apply.

## Questions for the owner

- May the three carryovers live only on Business income / Farm income / Depreciable assets?
- Is 'Pay from a foreign government or international organization for work in the United States' better placed on Employment?

## Possible defects

- 'Carried over from last year' renders before the gate is answered and when it is No (by design in code: always:true) - reads as a required section.
- Country dropdown is bordered while neighbouring boxes are borderless (expanded.t2.png y 357-395).

## Suggestions for the standard

- Rule: a form's always-visible content must match its title; carryovers live with the thing carried.
- Rule: an election question states what the choice does and is offered only when the app can tell it is available.

## Tax wording to verify

- Optional methods have separate farm and nonfarm tests and limits (Schedule SE Part II); a single plain question must still let a person with both a farm and a business choose each.
- Pay from a foreign government for work in the U.S. is reported on Schedule SE by U.S. citizens (Schedule SE instructions) even though it is employee pay - do not move it without checking where the compute reads it.
- 'Church that does not pay Social Security tax' must match the Form 8274 election wording (church employee income of $108.28 or more).
- Form 4361 and Form 4029 wording must not suggest the user can claim the exemption without IRS approval.

## Not checked

- States with entered W-2s, prior-year notes and the retired-amounts note - from code only.
- yamls/se-tax-options-taxpayer.yaml not compared; help texts not read beyond the subtitle.
- Whether Prior-year carryovers already asks the same three amounts (other batch).

