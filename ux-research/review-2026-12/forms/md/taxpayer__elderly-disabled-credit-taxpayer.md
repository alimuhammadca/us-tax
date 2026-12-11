# Credit for the elderly or disabled (Schedule R)

- Tab: taxpayer | Section: Deductions | Form id: `elderly-disabled-credit-taxpayer`
- Component: `C:/us-tax/us-tax-ui/src/app/forms/form-elderly-disabled-credit.component.ts:42`
- Spouse copy: `elderly-disabled-credit-spouse` - Seen: screens/spouse/elderly-disabled-credit-spouse.default.png. Title '(spouse)'; first card is titled 'Your spouse on the joint return' (or 'Your spouse's own return' when filing separately); the gate is a different question - 'Did your spouse retire on permanent and total disability, or get a nontaxable pension, annuity or disability benefit in 2026?' (joint) or 'Does your spouse want to claim the credit ... on their own return?' (separate). On a joint return, when the Family Head has not answered Yes, a note says 'answer Yes there too, or your spouse's answers here aren't used'. With no spouse date of birth the age line reads 'No date of birth is entered for your spouse on Identification - it decides whether your spouse qualifies by age.'
- Purpose: A small credit for people aged 65 or over, or who retired early because of a permanent disability, and who have a low income.
- Who needs it: People 65 or older, or younger people retired on permanent and total disability, with low income and little nontaxable Social Security or pension. Rare - the income limits have not been raised for decades, so few returns get anything.
- Proposed name: **Credit for age 65+ or disability** - A small credit for low-income people who are 65 or older or who retired because of a permanent disability (Schedule R).
- Placement: stay, renamed, but listed only when relevant; make it one screen per return with a block per spouse (merge the spouse copy into it); reason: the two tabs depend on each other today.

## Scores (1 poor - 5 good)

| Area | Score | Why |
|---|---|---|
| layout | 3 | Short and uncluttered, but two notes are in the lightest grey (rgb 148,163,184 - about 2.6:1 on white, calculated), a card holds a single box, and there is no reading column. |
| language | 3 | Mostly plain questions in the second person; hard spots are 'permanent and total disability', 'mandatory retirement age', '(signed on line B)' and the ISO date in 'Born 1990-01-01'. |
| sections | 3 | Three cards for seven questions; the third card is one box that belongs with the result. |
| flow | 3 | Good order: age, claim, disability, pensions. The gate asks whether the user 'wants to claim' instead of asking the fact, and the spouse must be answered on another tab. |
| speed | 4 | Few clicks: a 65-year-old types at most one amount; age is never asked. |
| relevance | 2 | Shown to every age and every income; a 36-year-old with a salary is offered a credit for the elderly, and the app already has the date of birth and the income that rule it out. |
| consistency | 3 | Shared frame; this is one of the few screens that answers its own gate from known data (model for others); but the spouse copy uses a different gate, and the joint-return dependency between the two tabs is left to the user. |

## Today

The screen opens with a two-line paragraph that ends 'The credit is small and goes away as income rises.' The first card, 'Claiming the credit', shows a pale grey line built from the date of birth - 'Born 1990-01-01 (Identification): you were under 65 at the end of 2026 - the credit then needs a retirement on permanent and total disability.' - and the gate 'Do you want to claim the credit for the elderly or disabled?'. For someone 65 or older the gate is pre-answered with 'We answered Yes because the date of birth on Identification shows you were 65 or older ...'. Yes opens 'Retirement on disability' (only when under 65: four yes/no questions and one amount) and 'Nontaxable pensions and benefits' (one amount, with a note that Social Security is taken from another screen). Short page: 1,231 px.

| Section | Opens when | Questions | Remark |
|---|---|---|---|
| Claiming the credit | always | 1 | Age line from Identification (good), then a 'Do you want to claim' gate; auto-answered Yes for age 65+. |
| Retirement on disability | Gate Yes and under 65 | 5 | First question gates the other three and the amount (good). |
| Nontaxable pensions and benefits | Gate Yes | 1 | A card for one amount box. |

Counts: sections 3, questions default 1, questions all open 7, help icons 7, notes 3, words all open 190, height default px 856, height expanded px 1231, first question y px 375

## Findings

- **[High / relevance / effort M]** Offered to everyone. A filer born in 1990 sees 'Credit for the elderly or disabled (Schedule R)' in the menu and, inside, 'you were under 65 at the end of 2026 - the credit then needs a retirement on permanent and total disability.'
  - Evidence: shell.component.ts:1077-1078; tiles/forms/deductions_4/elderly-disabled-credit-taxpayer.expanded.1.png y 384
  - Recommendation: List the form only when someone on the return is 65 or older, or has said they are disabled / receive disability income. Otherwise leave it to a single line under 'Less common credits'. (S5, S7)
- **[High / relevance / effort M]** The subtitle admits 'The credit is small and goes away as income rises', but the screen never checks the income it already has. The Schedule R limits are low (for example adjusted gross income of $17,500 or more for a single person gives no credit - figure to be verified against the 2026 Schedule R), so most people who answer every question get $0 and are not told.
  - Evidence: elderlyDisabledSubtitle; no income check or result in the template
  - Recommendation: After computing, say it on the screen: 'Your income is above the limit for this credit ($17,500 for a single person), so there is nothing to claim' and hide the questions; or 'Credit: $...'. (S7, S13)
- **[Medium / language / effort S]** The gate asks a preference, not a fact: 'Do you want to claim the credit for the elderly or disabled?'. A non-expert cannot know whether they want it; the auto-answer note then says 'Change it if you don't want the credit figured.'
  - Evidence: gateQuestion :82-84; auto-answer-note :79
  - Recommendation: For 65+: no question - 'You were 65 or older at the end of 2026, so we check this credit for you.' For under 65: ask the fact, 'Did you retire because of a permanent and total disability?'. (S5, S14)
- **[Medium / flow / effort M]** On a joint return the spouse's facts live on the spouse tab under a different gate, and a note there warns 'answer Yes there too, or your spouse's answers here aren't used' (pointing back to the Family Head's screen). Two screens must agree for one credit.
  - Evidence: component :80-85; screens/spouse/elderly-disabled-credit-spouse.default.png; findings/deductions.md item 11
  - Recommendation: One screen per return with a block for each spouse ('You' / 'Your spouse <name>'), each showing its own age line; no cross-tab dependency. (S8)
- **[Medium / accessibility / effort S]** The age line and the Social Security note are pale grey 13.6 px text (rgb 148,163,184 on white, about 2.6:1 - calculated from the measured colour), yet the age line is the most important sentence on the page. The embedded links are bright green.
  - Evidence: metrics elderly-disabled-credit-taxpayer.expanded.json: notes 'section-instructions.age-note' and 'section-instructions' colour rgb(148,163,184); expanded.1.png y 384 and y 1048
  - Recommendation: Normal text colour for facts the app states about the user; reserve muted text (at 4.5:1 or better) for secondary hints. (S22)
- **[Low / language / effort S]** Date shown as 'Born 1990-01-01 (Identification):' - machine format, and a sentence that continues after a colon into 'the credit then needs a retirement on permanent and total disability'.
  - Evidence: component :48-52; expanded.1.png y 384
  - Recommendation: 'You were born on January 1, 1990, so you were under 65 at the end of 2026 (from Identification - change). The credit is then only for people who retired because of a permanent disability.' (S8, S15, S20)
- **[Medium / language / effort S]** 'Do you have a physician's statement from an earlier year saying the condition will never improve (signed on line B)?' - 'line B' refers to a line on the paper Schedule R the user cannot see. The No branch gives no on-screen instruction that a doctor's statement is needed this year (from code: none in the template; help not read in full).
  - Evidence: disabilityQuestions :343; expanded.1.png y 862
  - Recommendation: Ask 'Has a doctor signed a statement that your disability is permanent?' with choices: Yes, in an earlier year (it said the condition will not improve) / Yes, for 2026 / Not yet. For 'Not yet' say what to do: get the statement and keep it with your records. (S14, S23)
- **[Low / prefill / effort M]** 'Taxable disability income for 2026' is typed although disability pay before retirement age is usually on a Form 1099-R (code 3) or Form W-2 already entered; the note in the last card shows the pattern to follow ('Nontaxable Social Security is taken from Social security benefits; don't enter it here.').
  - Evidence: component :138-141, :152-154; expanded.1.png y 785, y 1048
  - Recommendation: Offer the amount from the statements on file with the source named; keep it editable. (S9, S26)
- **[Low / sections / effort S]** 'Nontaxable pensions and benefits' is a card with a title, a Clear button, a note and one box ('Nontaxable veterans' and other pensions, annuities or disability benefits'). 'Claiming the credit' is a card around one yes/no.
  - Evidence: metrics sections: 185.8 px and 167.2 px cards with 1 field each
  - Recommendation: Fold both into a single flow; cards only for the per-person blocks. (S10)
- **[Medium / other / effort M]** No result. After seven answers the user does not learn whether there is a credit or how much.
  - Evidence: template has no result element
  - Recommendation: A result line from the computed return: 'Credit for the elderly or disabled: $...' or the reason it is $0 (income above the limit; Social Security above the limit). (S13)

## Proposed form

1. **What we know** - shown when: Form listed only when someone on the return is 65+ or disability has been indicated
   - _Per person: 'You were born on <date> - 65 or older at the end of 2026' or 'under 65'. If the computed income is above the limit: 'Your income is above the limit for this credit - nothing to enter' and stop. Married filing separately and lived together: stop with the Filing status sentence._
2. **You** - shown when: Under 65
   - Did you retire because of a permanent and total disability?
   - Yes -> On January 1, 2026, were you younger than your employer's mandatory retirement age?
   - Yes -> Did you get taxed disability pay in 2026? -> how much (offered from statements)
   - Yes -> Has a doctor signed a statement that your disability is permanent? (earlier year / 2026 / not yet)
   - _65+: this block is just the age sentence - no questions._
3. **Your spouse <name>** - shown when: Joint return (or separate return, on the spouse's own leg)
   - Same block as step 2 for the spouse
   - _On the same screen; no second gate on another tab._
4. **Money that is not taxed** - shown when: At least one person qualifies by age or disability
   - Pension, annuity or disability money in 2026 that is not taxed - you
   - ... - your spouse
   - _Shows 'Social Security already counted: $...' read-only with a link._
5. **Result** - shown when: After Save / compute
   - _'Credit: $...' or the plain reason for $0. Sticky footer Back / Save / Save and continue._

## Label rewrites

| Current | Proposed | Why |
|---|---|---|
| Do you want to claim the credit for the elderly or disabled? | (65+: no question) / (under 65:) Did you retire because of a permanent and total disability? | Ask the fact, not the preference; the app can decide whether to claim. |
| Born 1990-01-01 (Identification): you were under 65 at the end of 2026 - the credit then needs a retirement on permanent and total disability. | You were born on January 1, 1990, so you were under 65 at the end of 2026 (from Identification - change). | Readable date; one idea per sentence. |
| Were you retired on permanent and total disability? | Did you retire because of a disability that is permanent and keeps you from working? | Explains the term (wording to be checked against the Schedule R definition). |
| Were you under the employer's mandatory retirement age on January 1, 2026? | On January 1, 2026, were you younger than the age at which your employer would have made you retire? | Plain. |
| Did you get taxable disability income for 2026? | Did you get disability pay in 2026 that is taxed (for example from your former employer's plan)? | Example helps. |
| Taxable disability income for 2026 | How much taxed disability pay did you get in 2026? | Question form. |
| Do you have a physician's statement from an earlier year saying the condition will never improve (signed on line B)? | Has a doctor signed a statement that your disability is permanent? (Yes, in an earlier year / Yes, for 2026 / Not yet) | Removes 'line B'; covers the No path. |
| Nontaxable veterans' and other pensions, annuities or disability benefits | Pension, annuity or disability money you got in 2026 that is not taxed (for example VA benefits). Do not include Social Security. | Plain; folds the note into the label. |
| Did your spouse retire on permanent and total disability, or get a nontaxable pension, annuity or disability benefit in 2026? | (On the single per-return screen:) Your spouse <name>: Did your spouse retire because of a permanent and total disability? | Two topics in one gate; replaced by a per-person block. |
| We answered Yes because the date of birth on Identification shows you were 65 or older at the end of 2026. Change it if you don't want the credit figured. | You were 65 or older at the end of 2026, so we check this credit for you. | No reason to offer 'do not figure' as a choice in the main path. |

## Notes and help

| Current | Action | Proposed |
|---|---|---|
| A credit for a person who was 65 or older at the end of 2026, or younger and retired on permanent and total disability. Your age comes from your date of birth on Identification; this screen asks the rest. The credit is small and goes away as income rises. | shorten | A small credit for people 65 or older, or retired on a permanent disability, with a low income. |
| Nontaxable Social Security is taken from Social security benefits; don't enter it here. | keep | We already count your Social Security from the Social Security benefits screen ($... so far). Do not add it here. |
| (spouse tab) ... Credit for the elderly or disabled screen - answer Yes there too, or your spouse's answers here aren't used. | cut | (Not needed with one screen per return. Until then: have the app apply the spouse's answers without the second Yes.) |
| On Filing status you said you and your spouse lived together during 2026, so the credit can't be taken on a separate return. | keep | Keep - good pattern (states the known fact and its source). When this is the case, hide the remaining questions. |

## Hide when not relevant

| What | Hide when | The app already knows from |
|---|---|---|
| The whole form (sidebar item) | Nobody on the return is 65 or older at year end and nobody has indicated a disability or disability income | dates of birth on identification-taxpayer / identification-spouse (already read: isSeniorAt); disability indicators - a Form 1099-R with distribution code 3, or a new household question |
| All questions | Adjusted gross income from the computed return is at or above the Schedule R limit for the filing status | TaxReturnService.computation() (Form 1040 line 11) + filing-status |
| All questions | Married filing separately and lived with spouse at any time in the year (message exists today; questions should close) | filing-status form (livedWithSpouse, already read) |
| 'Retirement on disability' block | The person is 65 or older (already done) | date of birth |
| Spouse block | No spouse on the return | filing-status |

## Ask once

| Question | Also asked on | Should live on |
|---|---|---|
| Date of birth / age 65 | Identification (owner) - read here, not re-asked (good) | Identification |
| Lived apart from spouse all year | Filing status (owner) - asked here only when unanswered there (good; better to send the user there) | Filing status |
| Nontaxable Social Security | Social security benefits (owner) - read here (good) | Social security benefits |
| Whether the credit is claimed (joint return) | Family Head tab and spouse tab, with a cross-tab warning | One screen per return |
| Disability status | Possibly other screens that ask about disability (earned income credit, dependent care - not checked) | One household fact, asked once |

## Fill in for the user

| Field | From | How shown |
|---|---|---|
| Age 65 or older | Identification date of birth | Sentence with source and 'change' (today: yes, in pale grey ISO format) |
| Taxed disability pay | Form 1099-R with code 3 / employer statements on file | Suggested amount with source, editable |
| Social Security already counted | Social security benefits screen / SSA-1099 | Read-only amount with link (today: a note without the amount) |
| Income check | Computed return | 'Your income is above / within the limit' |

## Input speed

- Typical user: A single 68-year-old with a small pension and Social Security
- Today: Estimate: opens the form, reads the age line, gate already answered Yes, types 0-1 amount, saves: about 1 typed field and 1 click, 1.5 windows. Does not learn whether any credit resulted.
- After: Estimate: 0-1 typed field, 1 click, 1 window - and an answer ('Credit: $...' or 'income above the limit').
- Biggest saving: Not the keystrokes (already few) but removing the screen for the under-65 majority and telling over-limit users at once that nothing is due.

## Quick wins

- Show the date of birth as 'January 1, 1990' and the age sentence in normal text colour.
- Replace '(signed on line B)' with plain wording and add the 'Not yet' path.
- For 65+, replace the pre-answered gate with a sentence.
- Show the Social Security amount already counted in the note.
- Fold the one-box card into the flow.

## Bigger changes

- List the form only for age 65+ or indicated disability.
- Income-limit check with a plain 'nothing to claim' message, and a result line.
- One screen per return with a block per spouse.
- Offer taxed disability pay from statements.

## Questions for the owner

- Should the app decide silently whether to claim this credit (always figure it when someone qualifies) so that no 'do you want to claim' question exists?
- Is there, or should there be, one household question 'Is anyone permanently disabled?' that this and other credits read?

## Possible defects

- Joint return: the spouse's answers are ignored unless the Family Head's gate is also Yes; the app tells the user to fix it ('answer Yes there too') instead of applying them (from the template text; compute not read).
- Age line and Social Security note fail contrast (about 2.6:1, calculated from rgb(148,163,184) on white).
- No on-screen guidance when the physician-statement question is answered No.
- Married filing separately and lived together: the screen says the credit can't be taken but, from the template, later sections still depend only on the gate (not verified live).

## Suggestions for the standard

- Hold this screen's age line up as the model for S5/S8 ('what we know, from where, change'), but in normal contrast and human date format.
- A rule that a form shows its outcome (credit amount or the reason for none) once the return is computed.
- A rule for credits the app can decide on its own: never ask 'Do you want to claim ...'.

## Tax wording to verify

- 'Permanent and total disability' has a specific Schedule R definition (cannot engage in any substantial gainful activity, condition expected to last at least 12 months or result in death); the plain wording must not widen it.
- The income limits quoted ($17,500 single) are from memory of the long-standing Schedule R limits; verify the 2026 figures for each filing status, and the separate nontaxable Social Security / pension limits, before using them to hide questions.
- The physician's statement rule (earlier-year statement that the condition will not improve vs a statement for this year; kept with records, not filed) must be worded from the Schedule R instructions.
- A person who died during the year counts as 65 only if 65 at death (the code handles this); the age sentence must follow the same rule.

## Not checked

- Help popups (10 items) not read; not seen rendered.
- The 65+ auto-answered state and the married-filing-separately state were read from code; the captures show an under-65 single filer and a spouse with no date of birth.
- How the return computes the credit and whether an over-limit income already produces any message.
- Word count is an estimate (rendered characters / 6); keyboard behaviour not tested; intake YAML (1040sr-elderly-disabled-credit-*.yaml) not compared line by line.

