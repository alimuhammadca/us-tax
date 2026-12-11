# Prior-year minimum tax credit (Form 8801)

- Tab: taxpayer | Section: Deductions | Form id: `prior-min-tax-credit-taxpayer`
- Component: `us-tax-ui/src/app/forms/form-prior-min-tax-credit.component.ts:46`
- Spouse copy: `prior-min-tax-credit-spouse` - On a joint return the spouse copy is a different, one-question screen: section 'Foreign earned income exclusion', question 'Did your spouse exclude foreign earned income or housing on a 2025 Form 2555 (Foreign Earned Income)?' and one amount, under the note 'On a joint return there is one minimum tax credit for both of you, figured on the Family Head's screen. This screen adds only your spouse's 2025 foreign earned income exclusion, if any.' On separate returns it is the full form. It is listed on the spouse tab for every joint couple although it matters only when the Family Head claims the credit and the spouse filed Form 2555 for 2025.
- Purpose: If you had to pay the alternative minimum tax last year, part of it may come back as a credit this year; this form collects last year's figures to work that out.
- Who needs it: Very rare: people who paid alternative minimum tax for 2025 because of timing items (most often exercising incentive stock options) or who carry an unused minimum tax credit from before. Nearly all will have a preparer's or software's 2025 Form 6251 / Form 8801 in hand.
- Proposed name: **Credit for last year's minimum tax** - If you paid alternative minimum tax last year, part of it can come back as a credit this year.
- Placement: stay in Deductions (credits) but only when last year's return shows alternative minimum tax or a carried credit; otherwise under a collapsed 'Less common / from last year' group. Consider one 'Carried over from last year' hub that owns this, General business credit carryforwards, Mortgage interest credit carryforwards and the District of Columbia homebuyer credit.

## Scores (1 poor - 5 good)

| Area | Score | Why |
|---|---|---|
| layout | 3 | Opens short with the question in the first window; the 3-column grid is tidy, but content is 993 px wide, boxes are borderless grey and labels of 1-2 lines push boxes out of line. |
| language | 1 | Labels are line numbers of three different 2025 forms ('Part III line 28', 'Minimum tax credit NOL deduction (line 3)', 'Minimum tax foreign tax credit on exclusion items (line 12)'); a non-expert cannot fill a single box without last year's forms and cannot tell which form each line is on. |
| sections | 3 | Four sections that follow the source documents reasonably; one single-question card; the third section mixes three unrelated conditions. |
| flow | 3 | Gate first, then amounts; but the credit carried over (the one figure many users have) is second, and three yes/no about last year's return are asked although last year's return can answer them. |
| speed | 1 | Up to 15 amounts retyped from last year's forms; only one is imported. This is the form in the batch with the largest avoidable typing. |
| relevance | 3 | Single clear gate and conditional reveals inside; but the sidebar item is shown to everyone, and the spouse copy shows for every joint couple. |
| consistency | 3 | Uses the shared look, shared help and Clear; 'Same as this year' as a select placeholder for a default, and line-number labels, are outliers. |

## Today

The page opens with a three-line purpose paragraph and one boxed yes/no at y=366 ('Did you pay alternative minimum tax for 2025, or have a minimum tax credit carried forward to 2026?'), with a grey note about last year's line 26 under it. Yes opens three more cards: '2025 alternative minimum tax' (a filing-status select showing 'Same as this year' and six amounts copied from last year's Form 6251 and worksheets), 'Credit carried over' (two amounts) and 'Capital gains and foreign income in 2025' (three yes/no, each revealing more boxes - including five labelled only 'Part III line 28', 'Part III line 29 (2025 Schedule D line 19)', 'Part III line 30 limit (Schedule D Tax Worksheet line 10)', 'Part III line 35', 'Part III line 42'). All open it is 1,886 px with up to 20 controls; every one is a transcription from last year's paperwork, and nothing is brought in automatically except line 26 when last year's return was done here.

| Section | Opens when | Questions | Remark |
|---|---|---|---|
| Claiming the credit | always | 1 | One yes/no in a card with Clear, plus a pale note about the 2025 Form 8801 line 26. |
| 2025 alternative minimum tax | gate = Yes | 7 | Select + 6 amounts in a 3-column grid; labels are line references ('2025 Form 6251 lines 1b and 2e combined'). |
| Credit carried over | gate = Yes | 2 | Line 26 carryforward (auto-imported when blank) and an electric vehicle credit line that is almost never used. |
| Capital gains and foreign income in 2025 | gate = Yes | 10 | Three yes/no about last year's return; reveals 1 + 5 + 1 amounts. The five 'Part III line NN' labels are the weakest on the page. |

Counts: sections 4, questions default 1, questions all open 20, help icons 20, notes 3, words all open 300, height default px 856, height expanded px 1886, first question y px 366

## Findings

- **[High / prefill / effort L]** Everything after the gate is copied by hand from last year's return: '2025 Form 6251 lines 1b and 2e combined', 'Exclusion items (Form 8801 line 2)', 'Minimum tax credit NOL deduction (line 3)', 'Minimum tax foreign tax credit on exclusion items (line 12)', '2025 Form 6251 line 10 (regular tax)', '2025 Form 6251 line 11 (alternative minimum tax)', five 'Part III' lines. Only 'Credit carried forward from 2025 (2025 Form 8801 line 26)' is brought in when the 2025 return was done here.
  - Evidence: prior-min-tax-credit-taxpayer.expanded.p01/p02 tiles; component :288-304; note at :62-64
  - Recommendation: When the 2025 return was done here, fill every figure from it and show the form as a read-only summary with 'change'. When it was not, read them from the uploaded 2025 return (Form 6251 / Schedule D pages), and only then fall back to typing. (S9, S26, S8)
- **[High / relevance / effort M]** The app usually knows the gate answer: if last year's return here had no alternative minimum tax and no Form 8801 carryforward, the answer to 'Did you pay alternative minimum tax for 2025, or have a minimum tax credit carried forward to 2026?' is No; if it had, Yes. The question is still asked from zero, and the form is in every filer's sidebar.
  - Evidence: prior-min-tax-credit-taxpayer.default.png; component gate :60-65; shell.component.ts:1081
  - Recommendation: List the form only when last year's return (here or uploaded) shows alternative minimum tax or a carried credit, or the user says so in a 'less common' checklist; otherwise answer the gate and say why. (S5, S7)
- **[High / language / effort M]** Five boxes are labelled only 'Part III line 28', 'Part III line 29 (2025 Schedule D line 19)', 'Part III line 30 limit (Schedule D Tax Worksheet line 10)', 'Part III line 35', 'Part III line 42' - they do not even say Part III of which form (it is this year's Form 8801, filled with last year's capital-gain figures).
  - Evidence: prior-min-tax-credit-taxpayer.expanded.p02 tile; component :300-304
  - Recommendation: Do not ask these when last year's return is available. If typed, say what each is and where it is on the 2025 paper (see label_rewrites), and group them under 'From your 2025 capital gains worksheet'. (S14, S20)
- **[High / language / effort S]** The other labels mix two forms without saying which paper to look at: '(line 3)', '(line 12)', '(line 20)' are lines of this year's Form 8801, while 'line 10' and 'line 11' are lines of the 2025 Form 6251. Abbreviations 'NOL' and 'exclusion items' are not explained on the page.
  - Evidence: component :288-298
  - Recommendation: Label by meaning and by the paper the user holds: 'Your 2025 alternative minimum tax (2025 Form 6251, line 11)'. Put values that are worked out (exclusion items, NOL, foreign tax credit on exclusion items) behind 'Less common' with defaults of 0. (S14, S6)
- **[Medium / flow / effort M]** 'Capital gains and foreign income in 2025' asks three yes/no about last year's return: 'Did you file Form 2555 (Foreign Earned Income) for 2025?', 'Did the 2025 return have qualified dividends, capital gain distributions on Form 1040 line 7a, or a gain on both Schedule D lines 15 and 16?', 'Did you file Form 1040-NR (U.S. Nonresident Alien Income Tax Return) for 2025?'. Form 2555 and Form 1040-NR are rare and sit either side of the common one.
  - Evidence: prior-min-tax-credit-taxpayer.expanded.p01/p02 tiles; component :103-118
  - Recommendation: Answer all three from last year's return when available. Otherwise ask the capital-gains question first in plain words, and put Form 2555 and Form 1040-NR in 'Less common situations'. (S11, S6, S8)
- **[Low / prefill / effort S]** '2025 filing status' is a select whose empty state reads 'Same as this year' - a default shown as a placeholder, with a clear (x) control; the filing status of the 2025 return is known when that return was done or uploaded here.
  - Evidence: prior-min-tax-credit-taxpayer.expanded.p01 tile (y~683); component :78-85
  - Recommendation: Show 'Your 2025 filing status: Single (same as this year) - change' as a read-only line; open the select only on 'change'. (S8, S18)
- **[Medium / other / effort M]** No outcome: after 15 amounts the user is not told the credit for 2026 or what carries on, although the purpose text promises 'the credit for 2026 and what carries on are figured'.
  - Evidence: template :46-160 has no result line
  - Recommendation: Show 'Minimum tax credit for 2026: $X; carried to 2027: $Y' after compute, and explain when the credit is $0 because alternative minimum tax applies again this year. (S13)
- **[Low / reveal / effort S]** 'Electric vehicle credit not allowed for 2025 (line 20)' is a permanent box beside the common carryforward; it concerns a credit for vehicles bought before 2023 and is almost always empty.
  - Evidence: prior-min-tax-credit-taxpayer.expanded.p01 tile (y~1045-1115); component :295-298
  - Recommendation: Move to 'Less common situations'. (S6)
- **[Medium / language / effort S]** The purpose paragraph is 60 words ('Alternative minimum tax paid for 2025 because of timing items (like depreciation or stock options) can come back as a credit in a later year when the regular tax is higher...') and the note under the gate, in pale grey, talks about 'that box' before any box is visible: 'If your 2025 return was done here, the credit it carried forward (2025 Form 8801 line 26) is brought in when that box is blank.'
  - Evidence: prior-min-tax-credit-taxpayer.expanded.p01 tile (y~262-310, y~466)
  - Recommendation: One sentence of purpose. Replace the note with the fact itself: 'From your 2025 return: $1,250 carried forward' (or nothing when there is none). (S21, S22, S9)
- **[Low / validation / effort S]** '2025 Form 6251 lines 1b and 2e combined' asks the user to add two lines themselves (and it may be negative); no check relates the amounts to each other (for example a 2025 minimum tax entered with no regular tax); an empty box and a zero look the same ('0.00' placeholder).
  - Evidence: component :288 (negative: true), no cross-checks (from code)
  - Recommendation: Ask the two lines separately and add them; say '(can be negative)' under the box. (S26, S23)
- **[Medium / consistency / effort M]** Spouse copy on a joint return is a different one-question screen under the same sidebar name, with 'Family Head's screen' in the note; it appears for every joint couple.
  - Evidence: metrics prior-min-tax-credit-spouse.default.json; component :57, :66-68
  - Recommendation: Fold the spouse's Form 2555 question into the main form (asked for both spouses there) and remove the spouse copy on joint returns. (S7, S8, S20)
- **[Low / consistency / effort M]** Frame: content 993 px wide, 298 px borderless money boxes without $, small radios, static Reset / Save at the bottom, 48 px between cards.
  - Evidence: metrics prior-min-tax-credit-taxpayer.expanded.json (controlWidths 298 x16; actionsBar static)
  - Recommendation: Standard page frame and field kit. (S2, S4, S15, S16, S17)

## Proposed form

1. **What we know from 2025** - shown when: The 2025 return was done here or uploaded
   - Read-only verdict: 'Your 2025 return had $4,300 of alternative minimum tax and no unused credit. We have filled in the figures below.' or 'Your 2025 return had no alternative minimum tax - nothing to do here.'
   - _With last year known, the form is a summary: 0 questions for most users._
2. **Did this apply to you?** - shown when: 2025 is not known to the app
   - Did your 2025 return include alternative minimum tax (Form 6251), or an unused minimum tax credit (Form 8801)?
   - Offer: 'Upload your 2025 return and we will read the figures'
   - _The one opening question. No = done._
3. **Unused credit from earlier years** - shown when: Step 2 = Yes (or known)
   - Unused minimum tax credit from earlier years (2025 Form 8801, line 26)
   - _First, because it is the one number many users have and it alone can produce a credit._
4. **Your 2025 alternative minimum tax** - shown when: Step 2 = Yes and 2025 Form 6251 showed tax on line 11
   - Your 2025 alternative minimum tax (2025 Form 6251, line 11)
   - Your 2025 regular tax (line 10)
   - Line 1b
   - Line 2e
   - Your 2025 filing status (read-only 'same as this year - change')
   - _Order follows the 2025 Form 6251 from the bottom line up only if testing shows users look for the tax first; otherwise strict form order 1b, 2e, 10, 11 (S11: follow the paper)._
5. **2025 capital gains** - shown when: Step 4 shown
   - Did your 2025 return have qualified dividends or long-term capital gains?
   - If Yes: the five figures from the 2025 capital gains tax worksheet, each named with its 2025 source line
   - _Answered automatically when last year is known._
6. **Less common situations (closed)** - shown when: User opens it
   - Part of the 2025 minimum tax from items that never come back (exclusion items), if you worked it out
   - Business loss from other years used on your 2025 minimum tax
   - Foreign tax credit used against your 2025 minimum tax
   - Did you (or your spouse) exclude foreign income on a 2025 Form 2555? - amount for each
   - Did you file as a nonresident (Form 1040-NR) for 2025? - gain on U.S. real estate
   - Old electric vehicle credit not used in 2025
   - _Spouse's Form 2555 amount is asked here on a joint return, replacing the spouse copy._
7. **Result** - shown when: After compute
   - 'Minimum tax credit for 2026: $X. Carried to 2027: $Y.'
   - _S13._

## Label rewrites

| Current | Proposed | Why |
|---|---|---|
| Did you pay alternative minimum tax for 2025, or have a minimum tax credit carried forward to 2026? | Did your 2025 return include alternative minimum tax (Form 6251), or an unused minimum tax credit (Form 8801)? | Names the papers to look for; pre-answered when last year is known. |
| 2025 Form 6251 lines 1b and 2e combined | From your 2025 Form 6251: line 1b / line 2e (two boxes; we add them) | No arithmetic for the user. |
| 2025 Form 6251 line 10 (regular tax) | Your 2025 regular tax (2025 Form 6251, line 10) | Meaning first, reference after. |
| 2025 Form 6251 line 11 (alternative minimum tax) | Your 2025 alternative minimum tax (2025 Form 6251, line 11) | Same. |
| Exclusion items (Form 8801 line 2) | Part of your 2025 minimum tax that never comes back, such as state taxes or the standard deduction (worked out for you when your 2025 return is here) | Explains 'exclusion items'. |
| Minimum tax credit NOL deduction (line 3) | (Less common) Business loss from other years used on your 2025 minimum tax | Spells out NOL; rare. |
| Minimum tax foreign tax credit on exclusion items (line 12) | (Less common) Foreign tax credit used against your 2025 minimum tax | Rare; plain. |
| Credit carried forward from 2025 (2025 Form 8801 line 26) | Unused minimum tax credit from earlier years (2025 Form 8801, line 26) | Says what it is; pre-filled when known. |
| Electric vehicle credit not allowed for 2025 (line 20) | (Less common) Old electric vehicle credit you could not use in 2025 | Rare. |
| Did the 2025 return have qualified dividends, capital gain distributions on Form 1040 line 7a, or a gain on both Schedule D lines 15 and 16? | Did your 2025 return have qualified dividends or long-term capital gains? | Plain; line detail in help. |
| Part III line 28 / Part III line 29 (2025 Schedule D line 19) / Part III line 30 limit (Schedule D Tax Worksheet line 10) / Part III line 35 / Part III line 42 | From your 2025 capital gains tax worksheet: qualified dividends and net long-term gain / gain from depreciated real estate (Schedule D, line 19) / ... (each with its 2025 source line) | Tells the user which paper and what the number is. Exact wording needs the Form 8801 Part III instructions. |
| 2025 Form 2555 exclusions (worksheet line 2c) | Foreign income and housing you excluded on your 2025 Form 2555 | Plain. |
| Net gain on U.S. real property interests (2025 Form 1040-NR) | (Less common) Gain from selling U.S. real estate while a nonresident in 2025 | Rare; plain. |

## Notes and help

| Current | Action | Proposed |
|---|---|---|
| Alternative minimum tax paid for 2025 because of timing items (like depreciation or stock options) can come back as a credit in a later year when the regular tax is higher. If you paid alternative minimum tax for 2025 or have a minimum tax credit carried forward, enter the 2025 figures here; the credit for 2026 and what carries on are figured. | shorten | If you paid alternative minimum tax last year (often after exercising stock options), part of it can come back as a credit this year. |
| If your 2025 return was done here, the credit it carried forward (2025 Form 8801 line 26) is brought in when that box is blank. | merge | Show the value: 'From your 2025 return: $X carried forward.' |
| From your 2025 Form 6251 (Alternative Minimum Tax-Individuals) and its worksheets. | keep | Copy these from your 2025 Form 6251 (Alternative Minimum Tax). Upload your 2025 return and we will fill them in. |
| On a joint return there is one minimum tax credit for both of you, figured on the Family Head's screen. This screen adds only your spouse's 2025 foreign earned income exclusion, if any. | cut | (spouse copy removed on joint returns; the question moves to the main form) |

## Hide when not relevant

| What | Hide when | The app already knows from |
|---|---|---|
| Whole form (sidebar item) | Last year's return (here or uploaded) shows no alternative minimum tax and no Form 8801 carryforward; with no prior-year data, list it only under a 'less common' group | Prior-year return done here (carryforward bridge already imports Form 8801 line 26) / Last year 1040 upload (Personal section) |
| Gate question | The prior-year return answers it | same |
| Three yes/no about the 2025 return (Form 2555, capital gains, Form 1040-NR) | The 2025 return is known | prior-year return: Form 2555 present, qualified dividends / Schedule D, return type |
| '2025 filing status' select | 2025 filing status is known or unchanged | prior-year return / filing-status form |
| Spouse copy on a joint return | Always (moved into the main form); at minimum hide unless the Family Head's gate is Yes | filing status + this form's gate |
| Electric vehicle credit, NOL, foreign tax credit on exclusion items, Form 1040-NR | Until 'Less common situations' is opened | user choice |

## Ask once

| Question | Also asked on | Should live on |
|---|---|---|
| 2025 filing status | Last year's return upload / prior-year data; Retirement savings credit asks 'Did you and your spouse file a joint return for 2025?' | One 'last year' fact set (from the uploaded or prior return) |
| Did you file Form 2555 for 2025 / amount excluded | Asked on both the Family Head copy and the spouse copy | This form once, per person, or last year's return |
| Foreign tax credit against the alternative minimum tax in earlier years | Foreign tax credit screen ('Have you claimed a foreign tax credit against the alternative minimum tax on an earlier return?') | One AMT-history fact |
| Unused electric vehicle credit from before | Electric vehicle credit (Form 8834) screen | Form 8834 screen; shown here read-only |

## Fill in for the user

| Field | From | How shown |
|---|---|---|
| Credit carried forward (line 26) | 2025 return done here (already imported when blank) | Visible in the box with 'from your 2025 return - change' (today it is only promised in a note) |
| 2025 Form 6251 lines 1b, 2e, 10, 11; exclusion items; filing status | 2025 return done here, or uploaded 2025 return | Read-only summary with 'change' |
| Capital-gain figures for Part III | 2025 Schedule D / qualified dividends worksheet from the same source | Filled; section collapsed to one line 'Capital gains figures from 2025: filled in' |
| Form 2555 exclusion (each spouse) | 2025 Form 2555 from the same source | Filled |

## Input speed

- Typical user: Someone who exercised incentive stock options in 2025, paid alternative minimum tax, had capital gains, and did the 2025 return elsewhere (estimate).
- Today: Estimate: 4 clicks (gate + 3 yes/no) and 11-12 typed amounts hunted across the 2025 Form 6251, Schedule D and worksheets, on a 1,886 px page (2.1 screens); one of the amounts must be added by hand from two lines.
- After: Estimate: with the 2025 return uploaded or done here - 0 typed, 0-1 clicks (confirm). Without it - 2 clicks and 6-10 typed amounts, each label naming the 2025 line.
- Biggest saving: Reading last year's figures from last year's return instead of retyping them (up to 15 amounts).

## Quick wins

- Rename the five 'Part III line NN' labels so each says what the number is and where it is on the 2025 paper.
- Split 'lines 1b and 2e combined' into two boxes.
- Show the imported line 26 value instead of the note about 'that box'.
- Move the electric vehicle line, NOL and foreign-tax-credit lines to a closed 'Less common' group.
- Shorten the purpose paragraph to one sentence; darken the notes.
- Replace 'Family Head's screen' on the spouse copy.

## Bigger changes

- Fill the whole form from the 2025 return (done here or uploaded) and present it as a summary.
- Hide the sidebar item unless 2025 shows alternative minimum tax or a carried credit.
- Remove the joint-return spouse copy by asking each spouse's Form 2555 amount on the main form.
- Add the result line (credit this year / carried on).

## Questions for the owner

- Can the 'Last year 1040 upload' read Form 6251 and Schedule D figures, or only Form 1040 lines? That decides how much typing can be removed.
- May the form be hidden when last year's return here shows no alternative minimum tax?
- May the spouse copy be removed for joint returns?
- Are 'exclusion items (line 2)', 'NOL (line 3)' and 'line 12' ever worked out by the app from last year's Form 6251, or must they always be typed?

## Possible defects

- 'Part III line 28/35/42' labels do not name the form; '(line 3)', '(line 12)', '(line 20)' refer to this year's Form 8801 while neighbours refer to the 2025 Form 6251 - easy to copy from the wrong paper.
- Internal field names still carry older years (comment 'a 2024 Form 1040-NR', key names with 2024 semantics) - not user-visible, but a sign labels and help should be re-read for the 2026 year roll.
- The note mentions 'that box' before the box exists on screen (gate unanswered).
- The gate note is shown when the gate is unanswered or Yes but the amount it promises is not displayed anywhere until the user scrolls to 'Credit carried over' - and then only as an empty box (the note says it is brought in 'when that box is blank'; where the import happens was not traced).
- Spouse copy is listed for all joint couples although it only matters with a 2025 Form 2555.

## Suggestions for the standard

- Add a rule for 'copy from last year's return' forms: prefer import; when typed, every label = plain meaning + '(2025 Form X, line N)'; fields in the order of that paper.
- Add a rule that an imported value is shown in its field with its source, never described in a note.
- Add a rule against asking the user to add two lines together.

## Tax wording to verify

- The credit arises only from alternative minimum tax caused by deferral (timing) items, not exclusion items - the plain purpose line must not promise that all of last year's minimum tax comes back.
- The credit can be used only to the extent this year's regular tax exceeds this year's tentative minimum tax; in a year with alternative minimum tax again the credit is $0 and carries on - say this in the result line.
- Line references must match the 2025 Form 6251 and the 2026 Form 8801 exactly; verify numbers ('lines 1b and 2e', 'line 10', 'line 11', 'line 26') against the final 2026 Form 8801 instructions before rewording.
- The Part III figures follow the 2025 Qualified Dividends and Capital Gain Tax Worksheet or Schedule D Tax Worksheet, whichever the 2025 return used - the labels must offer both sources.
- The carryforward has no expiry.

## Not checked

- Help popups (1,841 words in data/prior-min-tax-credit-help.ts) were not read in full.
- Whether the prior-year upload can supply Form 6251 figures was not traced.
- Separate-return spouse copy (full form) not seen.
- yamls/8801-prior-min-tax-credit-taxpayer.yaml not compared field by field.
- Not run live; word count is an estimate (rendered characters / 6).

