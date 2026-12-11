# General business credit (Form 3800)

- Tab: taxpayer | Section: Deductions | Form id: `general-business-credit-taxpayer`
- Component: `us-tax-ui/src/app/forms/form-general-business-credit.component.ts:111`
- Spouse copy: `general-business-credit-spouse` - Identical screen with 'Does your spouse have general business credits from 2025 or earlier that haven't been used?' and 'your spouse' in the purpose paragraph. No other difference (from code and the spouse capture).
- Purpose: If a business credit from an earlier year was bigger than the tax it could reduce, the unused part is entered here so it can be used this year.
- Who needs it: Very rare: business owners, farmers or K-1 holders who had a business credit in an earlier year (research, work opportunity, small employer pension start-up and the like) that their tax could not absorb. Anyone affected will have last year's Form 3800 carryforward statement.
- Proposed name: **Unused business credits from earlier years** - A business credit that was bigger than your tax in an earlier year can be used now.
- Placement: merge into a single 'Carried over from earlier years' place (with the minimum tax credit, mortgage interest credit and District of Columbia homebuyer credit leftovers), or keep in a 'Business credits' group shown only to people with a business, farm or K-1 - renamed.

## Scores (1 poor - 5 good)

| Area | Score | Why |
|---|---|---|
| layout | 2 | Short page with the question in the first window, but two unstyled native buttons, a 13 px native checkbox, a 290 px box for a 4-digit year and full-width rows. |
| language | 2 | The name hides the purpose; the select's 70 options are form and line numbers without credit names; 'A passive activity credit (Form 8582-CR)' is unexplained on the page. |
| sections | 3 | One section, one gate, repeated rows - simple and right; the title is the clearest text on the page and should be the page's name. |
| flow | 3 | Gate then rows is fine; within a row the passive checkbox (rare) is as prominent as the amount. |
| speed | 2 | Few fields, but picking the credit means knowing its form number and scanning 70 entries; nothing is brought in from last year's return or from this year's credit screens. |
| relevance | 2 | One gate (good) but the item is listed for every filer under a name that sounds general. |
| consistency | 1 | The only screen in the batch with unstyled native buttons and a native checkbox; private row card, Remove placed bottom-right instead of in a card header, no row title, no Clear per row. |

## Today

The sidebar says 'General business credit (Form 3800)' but the screen is only about unused credits from earlier years. It opens with a three-line purpose paragraph and one boxed yes/no at y=366. Yes shows a pale note ('List each unused credit on its own line ... as in Part IV of Form 3800. Credits more than 20 years old can no longer be used.') and one bordered row per credit: a 'Credit' select, 'Tax year it arose' (a 290 px box with placeholder YYYY), 'Amount still unused', a native browser checkbox 'A passive activity credit (Form 8582-CR)' and a Remove button. The Remove and 'Add a credit' buttons render as unstyled grey browser buttons, unlike every other button on the site. The 'Credit' select lists about 70 entries by form number only ('Form 6765 - line 1c', 'Form 8881, Part I - line 1j', 'ESBC - line 4y (specified credit)'), with no credit names.

| Section | Opens when | Questions | Remark |
|---|---|---|---|
| Unused credits from 2025 and earlier | always (rows after gate = Yes) | 5 | Gate + repeated row of select, year, amount, checkbox. The capture shows two rows; the row card is a private style ('carry-card'). |

Counts: sections 1, questions default 1, questions all open 5, help icons 5, notes 2, words all open 155, height default px 856, height expanded px 888, first question y px 366

## Findings

- **[Medium / defect / effort S]** 'Remove' and 'Add a credit' appear as default grey browser buttons (square, system font), unlike the pill and outline buttons elsewhere. The component uses class 'toolbar-button' but, unlike its siblings, does not define that style.
  - Evidence: general-business-credit-taxpayer.expanded.png (y~602, y~736, y~783); component :179-182 and styles :190-204 (no .toolbar-button rule; siblings define it locally); findings/visual_deductions.md line 167
  - Recommendation: Use the shared Add / Remove button styles; better, move button styles into the shared stylesheet so a form cannot lose them. (S12, S16)
- **[High / language / effort M]** The 'Credit' select lists entries such as 'Form 3468, Part II - line 1a', 'Form 7207 - line 1b', 'Form 6765 - line 1c', 'Form 8826 - line 1e', 'Trans-Alaska pipeline liability - line 2n', 'ESBC - line 4y (specified credit)' - about 70 options, almost all a form number plus a Form 3800 line, none with the credit's name. The filter searches these labels only, so typing 'research' finds nothing.
  - Evidence: component :28-98 (CREDIT_LINES), :154-155 (filter by label)
  - Recommendation: Label each option with the credit's name first ('Research credit - Form 6765'), put the 10 most likely at the top (research, work opportunity, small employer pension start-up, disabled access, employer-provided child care, small employer health insurance, low-income housing, energy investment), the rest under 'Other credits', and let the search match names and numbers. (S14, S20, S11)
- **[High / language / effort S]** The sidebar and title say 'General business credit (Form 3800)', which reads like the place to claim any business credit this year. The screen handles only leftovers from earlier years; this year's credits are on other screens (research, disabled access, small employer ...).
  - Evidence: general-business-credit-taxpayer.default.png; findings/deductions.md item 10
  - Recommendation: Rename to 'Unused business credits from earlier years' and add one line: 'Business credits for 2026 are entered on their own screens.' (S1, S14)
- **[High / relevance / effort S]** Listed for every filer. A wage earner sees 'General business credit (Form 3800)' between 'Fuel tax credit' and 'Home energy credits'.
  - Evidence: shell.component.ts:1075; findings/deductions.md DE-2
  - Recommendation: Show only when the person has a business, farm or Schedule K-1, or last year's return carried a business credit; otherwise leave out. (S7)
- **[High / prefill / effort L]** Carryforwards are typed row by row ('the credit, the year it arose and the amount still unused - as in Part IV of Form 3800') although last year's return, when done here, holds exactly this list.
  - Evidence: component :140-142; no import in ngOnInit (from code); CLAUDE.md lists cross-year carryforward bridges (not checked whether Form 3800 is among them)
  - Recommendation: Bring the unused credits in from last year's return and show them as filled rows with 'from your 2025 return'; the gate then answers itself. (S5, S9, S26)
- **[Medium / consistency / effort S]** The passive-activity tick is a native 13 px browser checkbox ('A passive activity credit (Form 8582-CR)') while the rest of the app uses yes/no radios or PrimeNG controls; in the capture it is ticked (green native tick).
  - Evidence: general-business-credit-taxpayer.expanded.png (y~602); component :172-176; findings/deductions.md table line 673
  - Recommendation: Ask as the standard yes/no only when relevant ('Is this credit from a business you do not work in?'), under 'Less common' in the row. (S17, S6)
- **[Medium / sections / effort S]** Rows have no title, no number and no Clear; Remove sits at the bottom right of a thin-bordered box (6 px radius, 12 px padding) that differs from the 'row-card' used by sibling forms. With two rows it is hard to tell them apart.
  - Evidence: general-business-credit-taxpayer.expanded.png (two identical rows); component styles :200-203
  - Recommendation: Standard item card: title 'Credit 1 - Research credit, 2023', Remove in the header with confirmation, collapsed summary when done. (S12, S10)
- **[Low / layout / effort S]** 'Tax year it arose' is a 290 px box for four digits with placeholder 'YYYY'; 'Amount still unused' is 290 px, left-aligned, no $; the three boxes fill the card's width.
  - Evidence: metrics general-business-credit-taxpayer.expanded.json: controlWidths 290 x6
  - Recommendation: Year as a short select of the last 20 years (the only valid values), 160 px right-aligned $ box. (S15, S16, S2)
- **[Medium / validation / effort S]** The note says 'Credits more than 20 years old can no longer be used', but the year box accepts 1980 onward; nothing on the page reacts to an expired year, a missing credit kind or a year with no amount until after Save.
  - Evidence: component :162-163 ([min]=1980), note :141-142 (from code, not seen live)
  - Recommendation: Limit the year to the valid window; when a row is incomplete, say which part on leaving the row. (S23)
- **[Medium / other / effort M]** No feedback on what happens to the amounts: how much of the unused credit this year's tax allows and what carries on to 2027; no total of the rows.
  - Evidence: template :111-189 has no total or result line
  - Recommendation: Show 'Unused credits entered: $X' under the rows and, after compute, 'Used in 2026: $Y. Carried to 2027: $Z.' (S13)
- **[Low / language / effort S]** Purpose paragraph is 55 words and three lines; the instruction note under the gate is pale grey and refers to 'Part IV of Form 3800'.
  - Evidence: general-business-credit-taxpayer.expanded.png (y~262-312, y~466-484)
  - Recommendation: One sentence of purpose; the note becomes 'Add one line for each credit and year. You can find them on the carryforward statement with last year's Form 3800.' (S21, S22)
- **[Low / other / effort S]** Missing: a carryback. The screen covers credits carried forward only; an unused 2026 credit can generally be carried back one year first. Nothing tells the user what the app does with a 2026 credit that cannot be used.
  - Evidence: screen scope (component header comment: 'the carryforward of unused non-passive business credits')
  - Recommendation: State in the result line what happens to an unused 2026 credit ('carried to 2027'), and note in help that carrying it back to 2025 needs an amended 2025 return, which the app does not prepare. (S13, S21)

## Proposed form

1. **From last year** - shown when: The 2025 return was done here or uploaded
   - Read-only rows: 'Research credit - from 2023 - $1,800 not used yet (from your 2025 return)' with 'change'
   - Or: 'Your 2025 return left no unused business credits.'
   - _No question in this case._
2. **Opening question** - shown when: 2025 is not known to the app
   - Do you have a business tax credit from 2025 or earlier that you could not fully use?
   - _No = done._
3. **Credit 1 (item card, repeatable)** - shown when: Step 2 = Yes, or the user adds to the imported list
   - Which credit is it? (named list, common first, searchable by name or form number)
   - Which year is the credit from? (list of the last 20 years)
   - Amount not used yet
   - Less common: Is this credit from a business or rental you do not take part in running?
   - _Card title 'Research credit - 2023'; Remove in the header with confirmation; 'Add another credit' at the bottom._
4. **Total and result** - shown when: One or more rows
   - 'Unused credits entered: $X'
   - After compute: 'Used in 2026: $Y. Carried to 2027: $Z.'
   - _S13._

## Label rewrites

| Current | Proposed | Why |
|---|---|---|
| General business credit (Form 3800) | Unused business credits from earlier years | Says what the screen does. |
| Do you have general business credits from 2025 or earlier that haven't been used? | Do you have a business tax credit from 2025 or earlier that you could not fully use? | Drops 'general business credits'. |
| Credit | Which credit is it? | Question form; options named by credit. |
| Form 6765 - line 1c | Research credit (Form 6765) | Name first; the Form 3800 line is not needed by the user. |
| Form 8881, Part I - line 1j | Small employer retirement plan start-up credit (Form 8881) | Same. |
| Form 5884 - line 4b (specified credit) | Work opportunity credit (Form 5884) | Same; 'specified credit' is internal. |
| ESBC - line 4y (specified credit) | Eligible small business credits from before 2011 (rare) | Unreadable abbreviation - confirm the meaning with the Form 3800 instructions. |
| Tax year it arose | Which year is the credit from? | Plain. |
| Amount still unused | Amount not used yet | Slightly plainer; keep. |
| A passive activity credit (Form 8582-CR) | Is this credit from a business or rental you do not take part in running? (Yes / No) | Explains 'passive'; standard control. |
| Add a credit | Add another credit | Standard Add wording; styled button. |

## Notes and help

| Current | Action | Proposed |
|---|---|---|
| Business credits - such as the research, work opportunity or small employer pension plan start-up credit - that were more than the tax they could be used against carry forward for up to 20 years. If you have business credits from 2025 or earlier that haven't been used, enter them here; the part the 2026 tax allows is used and the rest carries on to the next year. | shorten | A business credit that was bigger than your tax in an earlier year can be used now. Business credits for 2026 itself are entered on their own screens. |
| List each unused credit on its own line - the credit, the year it arose and the amount still unused - as in Part IV of Form 3800. Credits more than 20 years old can no longer be used. | shorten | One line per credit and year. Look for the carryforward statement with last year's Form 3800. |

## Hide when not relevant

| What | Hide when | The app already knows from |
|---|---|---|
| Whole form (sidebar item) | No business, no farm, no Schedule K-1 this year AND last year's return carried no business credit | Business income / Farm income screens; K-1 statements; prior-year return |
| Opening question | Last year's return is known (rows imported or stated as none) | prior-year return (Form 3800 carryforward) |
| Passive-activity question | Until opened under 'Less common' in the row; show at once when the person has passive K-1 activities | K-1 statements / Suspended passive losses screen |
| Years older than 20 years | Always (not offered in the year list) | tax year constant |
| Expired or repealed credit kinds (for example pre-2005 / pre-2007 / pre-2008 forms outside the 20-year window) | The credit's last possible year is more than 20 years before the tax year | static list + tax year |

## Ask once

| Question | Also asked on | Should live on |
|---|---|---|
| Unused credit from earlier years, by credit | Electric vehicle credit (Form 8834) asks for its own unused amount; Prior-year minimum tax credit has 'Electric vehicle credit not allowed for 2025'; own-business credit screens may hold this year's amounts of the same credits | This screen for all business-credit leftovers; the others link here |
| Is the credit from a passive activity? | Suspended passive losses / K-1 screens define which activities are passive | K-1 / activity entry |

## Fill in for the user

| Field | From | How shown |
|---|---|---|
| All rows (credit, year, amount) | Last year's return done here, or the uploaded 2025 return's Form 3800 carryforward | Filled rows marked 'from your 2025 return - change' |
| Credit kind | This year's business credit screens the person has used (research, disabled access, small employer) | Those kinds listed first in the select |
| Year | Default to last year for a new row | Pre-selected 2025, changeable (safe default: most carryforwards are from the latest year - confirm with the owner) |

## Input speed

- Typical user: A sole proprietor with one unused research or pension start-up credit from 2025, return done elsewhere last year (estimate).
- Today: Estimate: 1 click on the gate, then open a 70-entry list and find the right form number (needs the paper Form 3800), type a year and an amount: about 4 clicks, 2 typed values, plus reading 150 words.
- After: Estimate: with last year here - 0 clicks, 0 typed (rows shown). Otherwise 3 clicks (gate, credit by name, year from a list) and 1 typed amount.
- Biggest saving: Importing last year's unused credits; second, naming the credits in the list instead of form and line numbers.

## Quick wins

- Style 'Remove' and 'Add a credit' like the other forms' buttons.
- Rename the sidebar item and title to 'Unused business credits from earlier years'.
- Add credit names to the select options and let the filter match them.
- Replace the native checkbox with the standard yes/no.
- Restrict the year to the last 20 years; shrink the year box.
- Add a one-line pointer: 'Business credits for 2026 are entered on their own screens.'

## Bigger changes

- Import unused credits from last year's return and answer the gate from it.
- Standard item card per credit with title, header Remove and collapsed summary.
- Hide the item for filers with no business, farm or K-1 and no prior-year carryforward.
- Result line: used this year / carried on.

## Questions for the owner

- Is a Form 3800 carryforward among the cross-year imports today? If not, should it be added?
- May the select be reduced to the credits an individual can realistically hold, with the rest behind 'Other credits'?
- Is one-year carryback of an unused 2026 credit out of scope (needs an amended 2025 return)? The screen should say what the app does.
- Should all 'left over from last year' amounts be collected in one screen?

## Possible defects

- Unstyled native buttons: 'Remove' and 'Add a credit' (no .toolbar-button style in this component).
- Native checkbox for the passive-activity flag; in the 'expanded' capture it is ticked, which would mark the credit passive - check that nothing ticks it by default (code default is false).
- Select filter matches form numbers only; a search by credit name returns nothing.
- Year box accepts 1980 onward although credits older than 20 years cannot be used.
- Removing an empty row needs no confirmation (fine), but a row cannot be cleared without removing it, unlike sibling cards.

## Suggestions for the standard

- Move Add / Remove / Clear button styles into the shared stylesheet; forbid native unstyled buttons and native checkboxes on input forms.
- Add a rule for long option lists: name first, code second; common options first; search by both.
- Add a rule for year fields: a select of valid years, not a free number box, when the valid range is small.

## Tax wording to verify

- Unused general business credits are generally carried back 1 year and forward 20 years; some credits and older years follow different periods - do not state '20 years' as universal without checking the Form 3800 instructions for the credit kinds offered.
- Credits are used in a fixed order (oldest first, carryforwards before current-year credits); a result line must not suggest the user chooses.
- 'Specified credits' and eligible small business credits can offset alternative minimum tax; if the option labels drop '(specified credit)', the distinction must stay in the data and in help.
- Passive activity credits are limited by Form 8582-CR before they reach Form 3800 - the plain yes/no must keep that consequence in help.
- Credit names must match the IRS form titles exactly in the option list (for example 'Credit for Small Employer Pension Plan Startup Costs, Auto-Enrollment, and Military Spouse Participation', Form 8881).

## Not checked

- Whether last year's Form 3800 carryforward is already imported at compute time was not traced in the backend.
- The select's open list and filter were not seen live - from code.
- Help popups (937 words) not read in full.
- yamls/3800-general-business-credit-taxpayer.yaml not compared field by field.
- Word count is an estimate (rendered characters / 6).

