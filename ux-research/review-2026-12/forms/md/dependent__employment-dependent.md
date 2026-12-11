# Employment

- Tab: dependent | Section: Incomes (dependent tab) | Form id: `employment-dependent`
- Component: `us-tax-ui/src/app/forms/form-employment-taxpayer.component.ts:81 (template 81-555; dependent inputs 795-796; link targets 1159-1168)`
- Purpose: Collects the few facts about your child's job pay that a Form W-2 does not show - pay for babysitting or yard work with no W-2, a missing W-2, and some rare cases.
- Who needs it: A dependent who files their own return and was paid for work - occasional (teenagers with a summer job). Most of them have one W-2 and nothing else to say here; the bankruptcy, prison-wage and deferred-pay parts are very rare for a dependent.
- Proposed name: **<name>'s job pay** - Only what Sample's W-2 doesn't show: pay with no W-2 and a few rare cases.
- Placement: stay under Incomes on the dependent's tab, listed only when the own return is on; consider merging Tips, Uncollected Social Security and Medicaid waiver into its 'Less common situations' for a dependent - four screens for one teenager's pay is too many.

## Scores (1 poor - 5 good)

| Area | Score | Why |
|---|---|---|
| layout | 2 | First question in the first window; then nested blue panels, sub-headings 2-3 px above their questions, an unboxed Chapter 11 block at a different left edge with 993 px boxes. |
| language | 1 | Every question says 'you / your' on the child's screen; '(Wage and Tax Statement)' is repeated after every 'Form W-2'; a 30-word money label about section 457 plans. |
| sections | 2 | One giant card holding four topics plus a loose fifth block; headings in three styles. |
| flow | 2 | Common case (one W-2, nothing else) still walks past missing-W-2, deferred pay, household work, prison and bankruptcy. |
| speed | 2 | 3-4 clicks to say 'nothing unusual' (estimate); zero typing in the common case. |
| relevance | 1 | Shown without an own return; bankruptcy, prison wages and nonqualified deferred compensation asked of a child; the age-based household rule asked though the age is known. |
| consistency | 2 | Pale radio labels, native date box and unboxed section differ from the other dependent screens; W-2 chip disagrees with sibling screens (0 here, 1 there). |

## Today

Reuses the family-head component form-employment-taxpayer with the dependent's id. The section-by-section analysis of the shared template is in the family-head file for the same component; this file concentrates on what differs for a dependent. Title ('Employment income (Sample)') and intro use the child's name, but everything below is still written to 'you': the card is 'Your wages' and the first question is 'Did you receive any wages (including household employee wages) during the tax year? *'. A red chip at the top right says 'Forms W-2 (Wage and Tax Statement) on file: 0'. After Yes the card grows to 827 px with blue information panels, a deferred-compensation money box, 'Household employee wages without a Form W-2', 'Incarceration wages', and an unboxed 'Chapter 11 bankruptcy' block with a browser-native date box. Yes / No option labels are pale grey.

| Section | Opens when | Questions | Remark |
|---|---|---|---|
| Your wages | always | 1 | gate; auto-answered Yes when a W-2 with the dependent's SSN is on file |
| (same card) missing W-2 + deferred compensation | wages = Yes | 2 | 'Are you missing one or more Forms W-2 ...' + a 30-word money label |
| Household employee wages without a Form W-2 | wages = Yes | 3 | up to 6 more per employer row after the three gates |
| Incarceration wages | wages = Yes | 1 | picker of W-2s / Forms 4852 |
| Chapter 11 bankruptcy | wages = Yes | 5 | no card; native date input |

Counts: sections 2, questions default 1, questions all open 12, help icons 8, notes 4, words all open 490, height default px 856, height expanded px 1626, first question y px 405

## Findings

- **[High / language / effort M]** The child's screen addresses the child as 'you' throughout: 'Your wages', 'Did you receive any wages (including household employee wages) during the tax year? *', 'Are you missing one or more Forms W-2 ... from your employers? *', 'Did the person paying you control what you did and how you did it?', 'Was any of your Forms W-2 ... for wages earned while incarcerated?', 'Were you a debtor in a chapter 11 bankruptcy case during 2026?'. On the neighbouring screens 'you' means the parent ('Did Sample live with you ...').
  - Evidence: dependent__employment-dependent.expanded.png y=352-1193; us-tax-ui/src/app/forms/form-employment-taxpayer.component.ts:102-158,201,220,243,395,515 (literal text; only the title :85 and subtitle :1375 use the name); findings/visual_personal.md VP-11
  - Recommendation: Every label through the same who-helper the Tips and Capital gain/loss screens use: 'Did Sample get paid for work in 2026?'. (S20)
- **[High / relevance / effort S]** This screen is for the dependent's OWN tax return, yet it is listed for every saved dependent - including one for whom no own return is being prepared. In the screenshots the sidebar's Tax Return section says 'Dependent is claimed on the parents' return' while this screen sits a few lines above it. 
  - Evidence: us-tax-ui/src/app/shell/shell.component.ts:1583-1634 (dependent lists depend only on dependentId); screenshots: sidebar of any dependent__*.expanded.png
  - Recommendation: Show it only after the user has said <name> needs their own return (the app already has that fact); otherwise leave it out of the sidebar and checklist. (S7 S5)
- **[High / relevance / effort S]** Questions that cannot reasonably apply to a dependent child are in the main flow: 'Pay from a nonqualified deferred compensation plan or nongovernmental section 457 plan included in Form W-2 ... box 1 when box 11 is blank (optional)', 'Incarceration wages', and a five-field 'Chapter 11 bankruptcy' block.
  - Evidence: us-tax-ui/src/app/forms/form-employment-taxpayer.component.ts:184-191,390-507,511-550
  - Recommendation: For a dependent, leave these out of the default view: one closed 'Less common situations' list; open one only if a matching W-2 fact exists (box 11 present). (S6 S7)
- **[Medium / relevance / effort M]** The household-work rows ask 'Is this employer your spouse, your parent (you were under 21) or your child - or you were under 18 at any time in 2026 and a student?' The app knows the dependent's date of birth and that the dependent is somebody's child; for a 15-year-old babysitter the answer is fixed.
  - Evidence: us-tax-ui/src/app/forms/form-employment-taxpayer.component.ts:331; date of birth on the dependent's record (/api/dependents)
  - Recommendation: Answer it from the age ('Sample was under 18 in 2026') and show it as a fact; ask only the family part when needed. (S5 S8 S26)
- **[High / defect / effort M]** Dead ends for a dependent: the notes send the user to 'Business income (Schedule C, Profit or Loss From Business)' and to 'Form 4852 (Substitute for Form W-2)' - 'Before continuing this form, add a Form 4852 ... for each missing W-2, then come back here' - but a dependent's tab has neither screen. The code knows it ('a dependent has no Form 4852 or Business income screen, and the note then shows the name without a link').
  - Evidence: us-tax-ui/src/app/forms/form-employment-taxpayer.component.ts:1159-1168 (linkTo returns null); notes :133,149-151,174-178,236,375,415; screenshot y=454-493 and 601-620 (bold names, no arrow)
  - Recommendation: On a dependent's tab either provide the target or change the sentence ('This app can't prepare a substitute W-2 for a dependent - ask the employer for the W-2'). (S23 S24)
- **[High / consistency / effort S]** The chip 'Forms W-2 (Wage and Tax Statement) on file: 0' is red, as if something were wrong, on a child's screen where no W-2 is the normal case; on Tips and Medicaid waiver the same chip for the same child says 1 (they count the household's W-2s). This screen counts correctly (W-2s with the dependent's SSN).
  - Evidence: dependent__employment-dependent.expanded.png x=1057-1368 y=197; us-tax-ui/src/app/forms/form-employment-taxpayer.component.ts:994-1003 vs form-tip-income-taxpayer.component.ts:942-946; findings/visual_personal.md VP-10
  - Recommendation: One counter rule on every dependent screen (the dependent's own statements only) and a neutral style for zero. (S9)
- **[Medium / layout / effort S]** 'Chapter 11 bankruptcy' starts directly under the wages card with no box and no gap, heading at the card edge (x=376) while everything above starts at x=401; labels are 16 px black instead of 12.8 px grey; the date box is the browser's own ('yyyy-mm-dd') 993 px wide; one money box is under its label and the next sits beside its label.
  - Evidence: dependent__employment-dependent.expanded.png y=1150-1390; findings/visual_personal.md 'Employment (dependent)'
  - Recommendation: Same card, label and date kit as the rest; for a dependent, behind 'Less common situations'. (S10 S16 S19)
- **[Medium / accessibility / effort S]** Yes / No option labels are pale grey on white (they look disabled even when chosen); required questions carry ' *' while the same kind of question two lines down does not.
  - Evidence: screenshot y=414, 555, 821 (pale 'Yes' / 'No'); findings/visual_personal.md VP-6
  - Recommendation: Option text at full contrast; one required marker rule. (S17 S18 S22)
- **[Medium / language / effort S]** 'Form W-2 (Wage and Tax Statement)' is spelled out in full 14 times on the open screen, including twice in one sentence; 'during the tax year' instead of 'in 2026'; error text 'Please answer this question - required to determine whether wages route through line 1a or 1b.'
  - Evidence: us-tax-ui/src/app/forms/form-employment-taxpayer.component.ts:88,109,149-151,158,196,214,243,258
  - Recommendation: Give the IRS title once (first mention), then 'W-2'; say the year; errors say what to do. (S20 S21 S23)
- **[Medium / flow / effort M]** Buttons are 'Reset' (left) and 'Save' (right) only. There is no Back / Next on a dependent's tab, the bar is not sticky, and after Save nothing says what is next for this child.
  - Evidence: screenshot bottom bar; us-tax-ui/src/app/shell/shell.component.ts:2757-2758 (the dependent tab's order is the single screen 'dependent')
  - Recommendation: Same sticky footer as every other input form: Back / Save / Save and continue, following the dependent tab's own short list. (S4 S24)

## Proposed form

1. **What we have** - shown when: always (screen exists only when Sample's own return is on)
   - (no question) 'Sample's W-2s: Acme Diner - $3,240 (view)' or 'No W-2 for Sample yet - add one'
   - If no W-2 is entered: Was Sample paid for any work in 2026? (Yes / No)
   - _With a W-2 on file the app already answers Yes (it does today) - show that as a fact, not as a pre-ticked question._
2. **Pay with no W-2** - shown when: wages = Yes
   - Was Sample paid for work in someone's home (babysitting, cleaning, yard work, care) without getting a W-2? (Yes / No)
   - _The most likely extra item for a teenager; everything else is under 'Less common'._
3. **Who paid Sample (repeats)** - shown when: step 2 = Yes
   - Name of the person who paid (optional)
   - How much they paid in 2026 (money)
   - Did they decide what Sample did and how? (Yes / No) - if No: 'this is self-employment; this app can't yet enter it for a dependent'
   - Is this person Sample's parent? (only when age is 18-20; under 18 nothing is asked)
   - _Card per payer with a running total 'Pay with no W-2 so far: $600'. The under-18 student rule is applied from the date of birth and shown as a fact._
4. **Less common situations** - shown when: closed disclosure
   - Sample is still waiting for a W-2 from an employer
   - A W-2 includes pay from a deferred compensation plan and box 11 is blank
   - Some of Sample's pay was earned in jail or prison
   - Sample was in a chapter 11 bankruptcy case in 2026
   - _Each opens its own follow-ups; none shown open for a dependent unless already answered._

## Label rewrites

| Current | Proposed | Why |
|---|---|---|
| Your wages | Sample's pay from work | Name, not 'your'. |
| Did you receive any wages (including household employee wages) during the tax year? * | Was Sample paid for any work in 2026 - a job, babysitting, yard work? | Name, year, plain examples. |
| Are you missing one or more Forms W-2 (Wage and Tax Statement) from your employers? * | Is Sample still waiting for a W-2 from any employer? | Shorter. |
| Household employee wages without a Form W-2 (Wage and Tax Statement) | Pay for work in someone's home with no W-2 | Plain heading. |
| Did you receive pay for household work (babysitter, nanny, caregiver/health aide, housekeeper, yard worker, etc.)? * | Was Sample paid for work in someone's home - babysitting, cleaning, yard work, care? | Name. |
| Did the person paying you control what you did and how you did it? | Did the person who paid Sample decide what Sample did and how? | Name. |
| Did every household employer give you a Form W-2 (Wage and Tax Statement) for this work? | Did Sample get a W-2 for all of this work? | Shorter. |
| Is this employer your spouse, your parent (you were under 21) or your child - or you were under 18 at any time in 2026 and a student? | (shown as a fact) 'Sample was under 18 in 2026, so no Social Security tax is due on this pay.' Ask only: 'Is this employer Sample's parent?' | The app knows the age. |
| Was any of your Forms W-2 (Wage and Tax Statement) or Forms 4852 (Substitute for Form W-2) for wages earned while incarcerated? | Was any of Sample's pay earned while in jail or prison? (less common) | Plain. |
| Were you a debtor in a chapter 11 bankruptcy case during 2026? | Was Sample in a chapter 11 bankruptcy case in 2026? (less common) | Name; marked rare. |
| Forms W-2 (Wage and Tax Statement) on file: 0 | Sample's W-2s entered: none yet - add one | Neutral, actionable. |

## Notes and help

| Current | Action | Proposed |
|---|---|---|
| No Form W-2 (Wage and Tax Statement) is on file yet. Enter your Form(s) W-2 (Wage and Tax Statement). If your employer has not sent a W-2, you may need to file a Form 4852 (Substitute for Form W-2) using your last pay stub. Complete a Form 4852 (Substitute for Form W-2). | shorten | Sample has no W-2 entered yet. Add Sample's W-2 (link). If the employer never sent one, ask them for it. |
| Before continuing this form, add a Form 4852 (Substitute for Form W-2) for each missing W-2, then come back here. The wages you enter on Form 4852 will appear in the incarceration-wages section below ... | cut | (a dependent's tab has no Form 4852 screen; say what the user can do instead) |
| Only when the employer left box 11 blank - ask the employer for the amount. It moves from Form 1040, line 1a to Schedule 1, line 8t. | move to help |  |
| For 2026, employers may not be required to issue a Form W-2 (Wage and Tax Statement) if wages were under $3000 (guidance only). | shorten | Someone who paid Sample less than $3,000 for work in their home usually doesn't have to give a W-2. |

## Hide when not relevant

| What | Hide when | The app already knows from |
|---|---|---|
| the whole screen | the app is not preparing this dependent's own return | MultiReturnService.returns() has no 'dependent_own' row for this dependent (form-dependent.component.ts:506 ownReturnOn; the sidebar already prints 'Dependent is claimed on the parents' return') |
| 'Is this employer your spouse, your parent ... or you were under 18 ... and a student?' | the dependent is under 18 at any time in the year (rule met) - show as fact | date of birth on the dependent's record |
| deferred compensation box | no W-2 of this dependent has box 11 blank with box 1 pay from such a plan (cannot be known) - keep under Less common | W-2 statements matched by the dependent's SSN |
| Incarceration wages, Chapter 11 bankruptcy | always for a dependent unless opened from 'Less common situations' | person kind = dependent |
| 'Did you receive any wages' question | a W-2 with the dependent's SSN is on file (answer is Yes; today it is auto-answered but still shown) | W-2 statements matched by SSN (us-tax-ui/src/app/forms/form-employment-taxpayer.component.ts:994-1003) |
| notes pointing to Form 4852 / Business income | dependent tab (targets do not exist) | us-tax-ui/src/app/forms/form-employment-taxpayer.component.ts:1159-1168 |

## Ask once

| Question | Also asked on | Should live on |
|---|---|---|
| Under 18 / student | dependent (date of birth, full-time student) | dependent |
| Uncollected Social Security routing (paid as a contractor) | uncollected-ss-medicare-dependent | keep one entry point: this screen sends the row there |

## Fill in for the user

| Field | From | How shown |
|---|---|---|
| Wages answer | the dependent's W-2s (already done) | fact line listing the W-2s |
| Under-18 student exception | date of birth + student answer on the Dependent form | fact line on the payer card |

## Input speed

- Typical user: A parent of a 17-year-old with one W-2 from a summer job, entering the teenager's own return (estimate).
- Today: 3-4 clicks with no new information (missing W-2? No; household work? No - required; plus scrolling past prison and bankruptcy), 2 windows; all wording addressed to 'you'.
- After: 0 clicks: a fact line 'Sample's W-2: $3,240' and Save and continue; 1 click only if there was babysitting pay (estimate).
- Biggest saving: Turning the gate into a fact line and moving four rare topics behind one disclosure.

## Quick wins

- Run every label through the who-helper (no 'you / your').
- Neutral W-2 chip; same counting rule as this screen on Tips / Medicaid / Uncollected.
- Fix the two dead-end notes for a dependent.
- Full-contrast Yes / No labels.
- Box the Chapter 11 block and use the shared date control.

## Bigger changes

- Fact-first layout ('What we have').
- Age-driven household rule.
- One 'Less common situations' disclosure; for a dependent fold Tips / Uncollected / Medicaid waiver into it.

## Questions for the owner

- Should a dependent's own return support a missing W-2 (Form 4852) and self-employment, or should the screen say plainly that it does not?
- May bankruptcy / prison / deferred-pay questions be left out of a dependent's default view?

## Possible defects

- Notes tell the user to add a Form 4852 or use Business income, which a dependent's tab does not have (text without a link).
- Whole screen worded to 'you' on a dependent's tab (confirmed in the screenshot).
- Listed when no own return is prepared.

## Suggestions for the standard

- Dependent tabs need a written wording rule: 'you' always means the signed-in parent; the dependent is always named. Shared components must take every pronoun from the who-helper - a lint for literal 'you / your / I' in shared templates would catch the misses.
- Add a relevance rule for whole screens: a screen that feeds a return that is not being prepared is not listed (applies to all own-return screens on a dependent's tab).
- Statement counters: one component, one rule (this person's statements), neutral when zero.

## Tax wording to verify

- The household-employee exceptions (employer is spouse / parent when the worker is under 21 / child; worker under 18 and a student) come from Pub. 926 - an age-based shortcut must keep the 'principal occupation is not household work / is a student' condition.
- 'Decide what Sample did and how' paraphrases the common-law control test; keep the IRS wording in help.
- Removing the missing-W-2 route for dependents changes what the return can report - owner decision, not a wording change.

## Not checked

- Not opened in a browser; keyboard order, focus and error states are from code only.
- Employer rows, the incarceration picker and the 1099-NEC notices were read in code; the capture shows them only partly.
- Help texts for the dependent (employmentHelpForDependent) not read.
- Second tile of the expanded screenshot (Chapter 11 lower half) viewed only at its top.

