# Other earned income

- Tab: taxpayer | Section: Incomes | Form id: `other-earned-income`
- Component: `us-tax-ui/src/app/forms/form-other-earned-income.component.html:1`
- Spouse copy: `other-earned-income-spouse` - Same component with person='spouse'; wording switches to 'your spouse'; page is 43 px taller (longer texts). Same four sections, same pills. No structural difference seen (default screenshot).
- Purpose: A few unusual kinds of pay that count as wages but are not in box 1 of a W-2: disability pension before retirement age, refunded excess 401(k) contributions, union strike pay, and wages from a foreign employer that gave no W-2.
- Who needs it: Almost nobody: each of the four topics is rare or very rare, and two of them are triggered only by a specific Form 1099-R code the app can see.
- Proposed name: **Other pay that counts as wages** - Strike pay, wages from a foreign employer with no W-2, and two cases we pick up from your Form 1099-R.
- Placement: split and merge: disability pension + returned contributions -> follow-ups on the Form 1099-R / Pensions form; strike pay + foreign employer wages -> an 'Other pay' part of Employment; higher plan limits -> Employment next to the W-2. If kept, hide unless triggered.

## Scores (1 poor - 5 good)

| Area | Score | Why |
|---|---|---|
| layout | 2 | First answerable control at 1,060 px (S3 asks for under 500); two grey empty boxes fill the first window; a 943 px money box; pills crowding the title. |
| language | 3 | Section texts are clear but long (300-450 characters each) and carry line numbers and codes: 'line 1h', 'code 8 or P', 'Schedule 1 (Additional Income and Adjustments to Income), line 8z', 'Pub. 525'. |
| sections | 2 | Four unrelated topics under a name that describes none of them; boxed sections inside a boxed section for the plan limits; help icon in the section header instead of at the question. |
| flow | 2 | No applicability question; statement-driven topics first (empty), the only real question third, the fully manual topic last. |
| speed | 3 | For the rare user it is quick (statements are read, amounts shown); for everyone else it is a page to read and leave. |
| relevance | 1 | Everything is shown to everyone; two sections are permanently empty unless a specific statement code exists - the app knows that. |
| consistency | 2 | Hand-built: 16 px browser radios, green 'Remove' with a bin icon, record cards, red zero pills, an indigo total bar, a second info icon in section headers. |

## Today

There is no gate. The page opens with three pills beside the title ('Forms W-2 (Wage and Tax Statement) on file: 1' green, 'Forms 1099-R on file: 0' and 'Forms 1099-MISC on file: 0' in red), a three-line subtitle, an indigo bar 'Your other earned income so far  $0', and then four unrelated boxed sections, all open. Two of them are grey empty states for every normal user: 'No Form 1099-R looks like a disability pension.' and 'No Form 1099-R looks like a return of excess contributions.', each under a paragraph of explanation and an 'Add a Form 1099-R' link. The first thing a user can actually answer - 'Did you receive strike or lockout benefits from a union in 2026?' - is at 1,060 px, more than one window down. The default page is 1,446 px tall to say 'nothing here'.

| Section | Opens when | Questions | Remark |
|---|---|---|---|
| Disability pension before minimum retirement age | always | 0 | a card per Form 1099-R that 'looks like' disability pay: owner, 'Were you younger than the plan's minimum retirement age ...?'; then a public-safety-officer premium block. Empty for most |
| Excess retirement contributions returned | always | 0 | a card per Form 1099-R with code 8 or P; one follow-up for prior-year excess. Empty for most |
| Strike or lockout benefits | always | 2 | Yes/No, then tick list of Forms 1099-MISC and a 943 px money box |
| Retirement-plan limits (optional) | W-2 box 12 shows a SIMPLE, 457(b) or 403(b) deferral | 8 | three nested boxed sub-sections; from code, not seen |
| Pay from a foreign employer with no Form W-2 | always | 3 | rows of employer name, country, amount; 'Up to 10 employers' |

Counts: sections 4, questions default 1, questions all open 5, help icons 4, notes 6, words all open 395, height default px 1446, height expanded px 1706, first question y px 1060

## Findings

- **[High / relevance / effort M]** No gate: every user sees four open sections, two of which say only 'No Form 1099-R looks like a disability pension.' and 'No Form 1099-R looks like a return of excess contributions.' under paragraphs explaining rules that do not apply to them.
  - Evidence: screens/incomes/other-earned-income.expanded.png y=420-990 (tile .00); us-tax-ui/src/app/forms/form-other-earned-income.component.html sections 1-2 (no *ngIf on the sections)
  - Recommendation: Show a section only when its trigger exists (a Form 1099-R with code 3; with code 8 or P). With no trigger the page is one short list: 'Did you have any of these in 2026?' - strike pay / foreign employer with no W-2 / none. (S5 S6 S7)
- **[High / layout / effort S]** The first control a user can answer is at y=1,060 px; the default page is 1,446 px (1.8 windows) with one question on it.
  - Evidence: data/metrics other-earned-income.default.json (firstY 1060.3, H 1446)
  - Recommendation: After the change above the whole default page fits in one window. (S3)
- **[Medium / other / effort S]** Three pills next to the title: 'Forms W-2 (Wage and Tax Statement) on file: 1' (green), 'Forms 1099-R on file: 0', 'Forms 1099-MISC on file: 0' (both red). Zero statements is normal, not an error; the pills squeeze the title row.
  - Evidence: screens/incomes/other-earned-income.expanded.png y=196
  - Recommendation: Remove; state statement facts inside the section they drive. (S9 S1)
- **[High / sections / effort L]** The name 'Other earned income' and the total bar 'Your other earned income so far $0 - Updates as the screen is filled in. It is added to your wages (Form 1040 (U.S. Individual Income Tax Return), line 1h) when the return is figured.' describe a tax line, not anything a person recognises; the four topics have nothing in common for the user.
  - Evidence: screens/incomes/other-earned-income.expanded.png y=350-400
  - Recommendation: Rename by content (see proposed_name) or dissolve: disability pension and returned contributions belong with the Form 1099-R / Pensions; strike pay and foreign-employer wages with Employment. (S1 S20)
- **[High / consistency / effort M]** 'Insurance premiums paid from the pension - retired public safety officer' (three questions and an amount, up to $3,000) appears here under the disability pension, and the same exclusion is asked on Pension withdrawals ('Health insurance paid from your pension').
  - Evidence: us-tax-ui/src/app/forms/form-other-earned-income.component.html psoExclusionTaxpayer block; pension form 'pso' section
  - Recommendation: One owner (Pensions). Here show the result only. (S8)
- **[High / consistency / effort M]** The disability question 'Were you younger than the plan's minimum retirement age when these payments were made?' duplicates Pension withdrawals' 'Did any of your pension payments come from a disability plan before you reached your employer's minimum retirement age?' and its 'Confirm your wages entry' card ('I confirm the disability pension payments ... are already entered in my wages section').
  - Evidence: us-tax-ui/src/app/forms/form-other-earned-income.component.html isBelowPlanMinimumRetirementAge; pension form classification / routing-confirmation
  - Recommendation: Ask once per Form 1099-R with code 3; the other screen reads the answer. Remove the confirmation card. (S8)
- **[Medium / language / effort M]** Explanations carry codes and line numbers: 'the Form 1099-R shows a corrective distribution (code 8 or P). It counts as wages for the year the excess was contributed. If the amount returned is less than the excess (a loss), enter the loss as a negative amount on Other incomes (Schedule 1 (Additional Income and Adjustments to Income), line 8z), described "Loss on Excess Deferral Distribution" (Pub. 525).'; 'Yes: wages (line 1h); No: pension income (lines 5a and 5b).'
  - Evidence: screens/incomes/other-earned-income.expanded.png y=787-850; us-tax-ui/src/app/forms/form-other-earned-income.component.html
  - Recommendation: Two lines per section at most; the loss instruction goes to help, or better, the app asks 'Was less returned than you over-contributed?' and makes that entry itself. (S21 S20 S26)
- **[Medium / layout / effort S]** Strike section: 16 px browser radios with 'Yes / No' set tight against the next label; the amount box 'Strike or lockout benefits received in 2026 that aren't on a Form 1099-MISC' is 943 px wide; a bare link 'Forms 1099-MISC' hangs under the hint.
  - Evidence: screens/incomes/other-earned-income.expanded.png y=1100-1250
  - Recommendation: Shared Yes/No control, 20-24 px before the next question, money 160 px, link with a verb ('Add a Form 1099-MISC'). (S15 S17 S19)
- **[Medium / consistency / effort S]** Foreign-employer rows: no row title, a green 'Remove' with a bin icon under the name box (red pill elsewhere), no confirmation seen, 'Add a foreign employer' as a green PrimeNG button; the country list is a 287 px select labelled 'Country where you worked'.
  - Evidence: screens/incomes/other-earned-income.expanded.png y=1370-1560 (tile .01)
  - Recommendation: Standard item card ('Employer 1 - <name>') with the standard Remove and Add. (S12 S24)
- **[Medium / relevance / effort M]** 'Pay from a foreign employer with no Form W-2' says 'If they are also on Foreign income, they are counted once.' - the user cannot tell on which of the two screens to enter foreign wages.
  - Evidence: screens/incomes/other-earned-income.expanded.png y=1389-1408 (tile .01 y=89-107)
  - Recommendation: One place for foreign wages (Foreign income); here only a link, or the reverse - not both. (S8)
- **[Low / sections / effort S]** 'Retirement-plan limits (optional)' holds three boxed sub-sections ('SIMPLE plan - the higher 2026 limit', '457(b) plan - the 3 years before retirement age', '403(b) plan - the 15-year rule'), section inside section, with dollar limits written in the text ('normally allows $17,000 in 2026. A higher $18,100 applies ...'). (from code, not seen)
  - Evidence: us-tax-ui/src/app/forms/form-other-earned-income.component.html retirement-elections-group
  - Recommendation: Plain sub-headings, no nested boxes; amounts from reference data; show each only for the matching W-2 box 12 code (already done). (S10)
- **[Low / accessibility / effort S]** Help 'i' icons sit in the section header beside Clear for three sections but at the question for the strike section; the red pills rely on colour alone.
  - Evidence: screens/incomes/other-earned-income.expanded.png y=453, 750, 1100
  - Recommendation: Help at the question, one position. (S14 S22)
- **[Low / prefill / effort S]** Good: Forms 1099-R are read and shown with box 1 / 2a / codes and a link, the owner is matched automatically, Forms 1099-MISC box 3 can be ticked as strike pay, and deferrals over the limit are figured from Forms W-2 with no question.
  - Evidence: us-tax-ui/src/app/forms/form-other-earned-income.component.html
  - Recommendation: Keep this statement-driven behaviour; it is why the empty sections can be hidden safely. (S9)

## Proposed form

1. **What we found on your statements** - shown when: a Form 1099-R has code 3, 8 or P (otherwise nothing is shown)
   - (code 3) '<Payer> paid you a disability pension of $X.' When you got it, were you younger than the plan's earliest retirement age?
   - (code 8 / P) '<Payer> refunded $X of contributions over the limit.' (code P only) Was it paid to you after April 15, 2026?
   - _Stated as facts with the statement linked; no explanation paragraphs._
2. **Anything else?** - shown when: always
   - Did you have either of these in 2026? - A union paid me strike or lockout benefits - I worked for an employer abroad that gave me no W-2 - Neither
   - _One tick list replaces two always-open sections. 'Neither' ends the page._
3. **Strike or lockout pay** - shown when: ticked
   - (Forms 1099-MISC with box 3 on file) Which of these show the strike pay? (tick)
   - Strike pay not on any Form 1099-MISC (amount)
4. **Employer abroad with no W-2** - shown when: ticked
   - Per employer card: employer name; country where you worked; wages in U.S. dollars
   - Add another employer
   - _If the user also claims the foreign earned income exclusion, say which screen owns the wages._
5. **Higher contribution limits** - shown when: W-2 box 12 shows a SIMPLE (S), 457(b) (G) or 403(b) (E) deferral
   - (SIMPLE) Did the employer have 25 or fewer employees, or choose the higher limit?
   - (457(b)) Are you using the special contribution for the 3 years before retirement age? -> unused room; government plan?
   - (403(b)) Are you using the 15-year rule? -> years of service, earlier increases, earlier deferrals
   - _Plain sub-headings; closed by default with 'Only if your plan allows a higher limit'._
6. **Result** - shown when: anything entered
   - 'Added to your wages from this page: $X'

## Label rewrites

| Current | Proposed | Why |
|---|---|---|
| Other earned income | Other pay that counts as wages | Sidebar/page name, if the form stays. |
| Disability pension before minimum retirement age | Disability pension before retirement age |  |
| Were you younger than the plan's minimum retirement age when these payments were made? | When you got these payments, were you younger than the earliest age the plan lets people retire (if not disabled)? | Explains 'minimum retirement age' in the question. |
| Excess retirement contributions returned | Refund of 401(k) or 403(b) contributions over the limit |  |
| Did you receive this distribution after April 15, 2026? | Was this refund paid to you after April 15, 2026? |  |
| Did you receive strike or lockout benefits from a union in 2026? | Did a union pay you strike or lockout benefits in 2026? |  |
| Strike or lockout benefits received in 2026 that aren't on a Form 1099-MISC | Strike or lockout pay not shown on any Form 1099-MISC |  |
| Pay from a foreign employer with no Form W-2 | Wages from an employer abroad that gave you no W-2 |  |
| Amount (U.S. dollars) | Wages in 2026, in U.S. dollars |  |
| Are you a retired public safety officer (law enforcement officer, firefighter, chaplain, or member of a rescue squad or ambulance crew)? | (asked on Pensions only) | Duplicate. |
| Basic 457(b) limit not used in earlier years | 457(b) contribution room you did not use in earlier years |  |
| Your other earned income so far | Added to your wages from this page |  |

## Notes and help

| Current | Action | Proposed |
|---|---|---|
| Tell us about pay for work in 2026 that isn't in box 1 of your Forms W-2: a disability pension before retirement age, excess retirement contributions returned, strike or lockout benefits, and pay from a foreign employer with no Form W-2. It is added to your wages (line 1h). Contributions over ... | shorten | A few unusual kinds of pay that count as wages but are not on a W-2. Most people have none. |
| A disability pension counts as wages until you reach the plan's minimum retirement age; after that it is pension income. The Forms 1099-R (Distributions From Pensions, Annuities, Retirement or Profit-Sharing Plans, IRAs, Insurance Contracts, etc.) that look like disability payments are listed below. | shorten | A disability pension counts as wages until you reach the plan's normal earliest retirement age. (shown only when a Form 1099-R has code 3) |
| When a 401(k), 403(b) or similar plan returns contributions that were more than the limit, the Form 1099-R shows a corrective distribution (code 8 or P). It counts as wages for the year the excess was contributed. If the amount returned is less than the excess (a loss) ... | shorten | Your plan refunded contributions over the limit. We add the refund to your wages for the right year. |
| Updates as the screen is filled in. It is added to your wages (Form 1040 (U.S. Individual Income Tax Return), line 1h) when the return is figured. | cut |  |
| Don't include amounts in box 3 of a Form 1099-MISC - tick those above. Cash and the value of goods count; a real gift doesn't. | keep | Count cash and the value of goods. Do not count a true gift. |
| Wages from an employer outside the United States that has no U.S. employer identification number and gave no Form W-2 (Wage and Tax Statement). Up to 10 employers. If they are also on Foreign income, they are counted once. | shorten | For an employer outside the U.S. with no U.S. tax number. |

## Hide when not relevant

| What | Hide when | The app already knows from |
|---|---|---|
| Disability pension section | no Form 1099-R with distribution code 3 for this person | Statements: Form 1099-R box 7 (disabilityRecords already built) |
| Returned contributions section | no Form 1099-R with code 8 or P | Statements (correctiveRecords already built) |
| Public safety officer premium block | always here | owned by Pension withdrawals |
| Retirement-plan limits | no SIMPLE / 457(b) / 403(b) code in W-2 box 12 | already done (hasAnyRetirementElection) |
| Whole form in the sidebar | no trigger statement, no saved data, and not chosen in 'Select tax scenarios' | Statements + tax-scenarios-select |
| Statement count pills | always | - |

## Ask once

| Question | Also asked on | Should live on |
|---|---|---|
| Disability pension before minimum retirement age | Pension withdrawals ('Disability payments before retirement age' + 'Confirm your wages entry') | One per Form 1099-R - recommended on the Pensions form (or the statement itself) |
| Retired public safety officer premium exclusion | Pension withdrawals ('Health insurance paid from your pension') | Pension withdrawals |
| Wages from a foreign employer | Foreign income (the note says 'counted once') | Foreign income when the exclusion is claimed; otherwise here |
| Strike benefits on a Form 1099-MISC box 3 | Other incomes (line 8z other income from 1099-MISC) | Here (already removes it from other income) |
| Loss on a returned excess contribution | Other incomes (user told to enter a negative amount described 'Loss on Excess Deferral Distribution') | Ask here; the app makes the entry |

## Fill in for the user

| Field | From | How shown |
|---|---|---|
| Disability / returned-contribution amounts | Form 1099-R boxes 1, 2a, 7 (already done) | Sentence with payer and amount, link to the statement |
| Whose statement | SSN match (already done) | Not asked unless unmatched |
| Strike pay | Form 1099-MISC box 3 (tick list exists) | Tick list with amounts |
| Deferrals over the limit | W-2 box 12 (already figured) | Line in the result |
| Country list default | none | - |

## Input speed

- Typical user: Ordinary wage earner with none of the four situations (the usual visitor)
- Today: Estimate: 0 fields, but ~330 words read over 1.8 windows to learn nothing applies; no clear 'done' signal
- After: Estimate: one click on 'Neither' (or the page is not listed at all)
- Biggest saving: Hiding statement-driven sections that have no statement.

## Quick wins

- Hide the two statement-driven sections when no matching Form 1099-R exists.
- Remove the three header pills.
- Remove the public-safety-officer block here (owned by Pensions).
- Money box at money width; shared Yes/No control.
- Help icon at the question, not in the section header.

## Bigger changes

- Dissolve the form into Pensions and Employment.
- One owner for the disability-pension decision.
- App-made entry for a loss on returned contributions.
- One home for foreign wages.

## Questions for the owner

- May this form be dissolved (its line 1h pieces asked where the user already is), keeping only a small 'Other pay' block on Employment?
- Which form should own the disability-pension question - Pensions, here, or the Form 1099-R statement screen?

## Possible defects

- The public safety officer exclusion can be entered on two forms (here and Pension withdrawals) - check which one compute uses and whether both can count.
- Disability pension can be answered on two forms with different granularity (per statement here, one Yes/No on Pensions) - answers can contradict.
- Internal field name receivedAfterApril15_2025 holds a 2026 question (not user-visible).
- Red pills for zero statements read as errors.

## Suggestions for the standard

- A rule: a statement-driven section is not rendered when no matching statement exists (no 'nothing found' boxes).
- A rule against forms named after a return line; a form is named for the user's situation.
- A 'pick any that apply / none' opener as the allowed form of S5 when a form covers two or three small topics.

## Tax wording to verify

- 'Earliest age the plan lets people retire' must mean the minimum retirement age as the Form 1040 instructions define it (the earliest age you could have received a pension if not disabled).
- A returned excess deferral is wages for the year of the deferral; earnings on it are taxed in the year paid - the short note must not blur this.
- Strike benefits are taxable unless a true gift - keep the exception.
- Limits ($17,000 / $18,100 SIMPLE, $49,000 457(b) special) should come from reference data and be checked against the 2026 figures.

## Not checked

- Disability and returned-contribution cards with data, the public-safety block, the retirement-plan limits section and the validation list: from code, not seen (test account has no Form 1099-R).
- Component scss (349 lines) not analysed line by line.
- Help texts not read.
- Remove on a foreign-employer row: confirmation not verified.
- words_all_open is an estimate (captured characters / 6).

