# Adoption expenses

- Tab: taxpayer | Section: Incomes | Form id: `adoption-expenses`
- Component: `C:/us-tax/us-tax-ui/src/app/forms/form-adoption-expenses.component.html:1`
- Spouse copy: `adoption-expenses-spouse` - Same component with 'your spouse' wording ('Did your spouse adopt or try to adopt a child ...??'). On a joint return there is one adoption credit for the couple, yet both tabs offer the whole form; nothing on either copy says which one to use or that the other exists. Default screenshot seen: identical layout.
- Purpose: Tell us about a child you adopted or tried to adopt and what you or your employer paid, so we can work out the adoption credit and how much employer help stays tax-free.
- Who needs it: Only families adopting a child or receiving employer adoption benefits in the year (or carrying an unused credit). Rare - well under 1 in 1,000 returns (estimate).
- Proposed name: **Adoption** - What you and your employer paid to adopt - for the adoption credit of up to $17,670 per child.
- Placement: move to Deductions and credits (it is a credit, not income), one per return; listed only when relevant.

## Scores (1 poor - 5 good)

| Area | Score | Why |
|---|---|---|
| layout | 2 | First question is at y = 500, just at the limit, pushed down by pills, a long purpose text and an amber notice; child card mixes 2- and 3-column rows, card inside card inside card, labels touching the controls above. |
| language | 3 | Mostly plain questions with good in-place explanations; but 'Identifying number (SSN, ATIN or ITIN)', 'Qualified expenses already used in earlier years (last Form 8839, lines 3 + 6)', '(shown because of the Yes above)' and a '??' at the end of the gate. |
| sections | 2 | A section named after a filing status, shown to all; three card levels; 'Adoption credit summary' holds only a carryforward; totals and W-2 checks are separate cards. |
| flow | 2 | Gate > child > money is right. But the married-filing-separately card comes second, 'Are you claiming the adoption credit for this child?' is asked after six eligibility questions, and the prior-years box precedes this year's expenses. |
| speed | 3 | Dependents can be picked to fill the name; employer benefits are read from Form W-2 and split across children; an estimate is shown - the best feedback in the batch. A typical one-child user types about 6 fields. |
| relevance | 2 | 'Only if married filing separately' questions shown to every status; age question asked after the year of birth is typed; whole form in everyone's list; two copies on a joint return. |
| consistency | 1 | The most custom screen in the section: 456 lines of own CSS, '?' help buttons, browser radios, currency-mode boxes, unstyled 'Add child' button, bare red 'Remove', badges, a recompute pill - none shared. |

## Today

The first link in every user's Incomes list. The page has its own look: two coloured pills under the title ('Forms W-2 ... on file: 1' in green, 'Employer adoption benefits in Form W-2 box 12, code T: 0' in red), a 55-word purpose text, an amber 'Recompute the tax return after saving ...' pill, then the gate at y = 500. Yes opens 'Married filing separately' (two questions shown to everyone), 'Child information' with collapsible child cards of about 14 controls plus two grey inner panels, 'Adoption credit summary', and others on conditions. It shows an estimate ('Estimated adoption credit for this child: 17,670') and a limit meter, which no sibling form does. 2,849 px all-open with one child.

| Section | Opens when | Questions | Remark |
|---|---|---|---|
| Adoption activity | always | 1 | Gate with a green 'Complete' badge. |
| Employer adoption benefits on Forms W-2 | gate = Yes and W-2 box 12 code T > 0 | 1 | 'Does this total look correct?' |
| Married filing separately | gate = Yes (any filing status) | 2 | Both start 'Only if married filing separately:'. |
| Child information | gate = Yes | 0 | Intro note + child cards + 'Add child'. |
| Child 1 (card) | added by default | 10 | Names, year of birth, ID number, 18+/disabled, stepchild tick, special needs, foreign, final, claim credit. |
| Child 1 > Adoption credit details for this child | claiming the credit = Yes | 4 | Grey panel inside the child card; expander, estimate bar, limit meter. |
| Child 1 > Employer adoption benefits for this child | always in the child card | 1 | Second grey panel; 1 more box when W-2 benefits exist. |
| Employer adoption assistance program | a special-needs child final this year | 1 |  |
| Adoption credit summary | gate = Yes | 1 | Carryforward; year split and 2 more 'Only if married filing separately' questions when > 0. |
| Employer benefit totals / Less common situations | W-2 benefits exist / foreign adoption final this year | 3 | From code, not seen. |

Counts: sections 5, questions default 1, questions all open 21, help icons 22, notes 9, words all open 650, height default px 856, height expanded px 2849, first question y px 500

## Findings

- **[High / relevance / effort S]** Card 'Married filing separately' with 'Only if married filing separately: did an eligible child live with you for more than half of 2026?' and 'Only if married filing separately: did you pay over half the cost of keeping up your home for 2026?' is shown to every filer; the same prefix appears again on the carryforward question.
  - Evidence: adoption-expenses.expanded tile 01; html (section sc112)
  - Recommendation: Show these only when Filing status is married filing separately; for everyone else show nothing. (S7,S8)
- **[High / consistency / effort L]** The page uses its own kit: '?' in a circle for help (22 of them) where others use 'i'; 16 px blue browser radios; an unstyled grey browser button 'Add child'; bare red text 'Remove'; a native number box with a black border for 'Year the adoption became final'; money boxes with no visible box in the grey panels.
  - Evidence: tiles 01-02; findings/visual_incomes.md:43-53
  - Recommendation: Rebuild on the shared kit and the standard controls. (S1,S12,S16,S17)
- **[Medium / sections / effort M]** Three levels of boxes: section card 'Child information' > card 'Child 1' > grey panels 'Adoption credit details for this child' and 'Employer adoption benefits for this child' > blue expander bar and green estimate bar.
  - Evidence: tile 01-02
  - Recommendation: Child as the item card; 'What you paid' and 'What your employer paid' as plain sub-headings inside it; estimate as one result line. (S10,S12,S13)
- **[Medium / layout / effort S]** Above the gate: a green pill 'Forms W-2 (Wage and Tax Statement) on file: 1', a red pill 'Employer adoption benefits in Form W-2 box 12, code T: 0', a 55-word purpose text and an amber pill 'Recompute the tax return after saving to see your updated adoption credit.' The gate is at y = 500.
  - Evidence: tile 01
  - Recommendation: Purpose in one sentence; no pills before the gate. Show the employer amount inside the form, only when it is more than zero; a zero is not an error and must not be red. (S1,S3,S21,S22)
- **[Medium / relevance / effort S]** 'Born before 2009 (18 or older at the end of 2026) AND unable to care for themselves?' is asked for every child right after 'Year of birth'.
  - Evidence: tile 01; html child card
  - Recommendation: Ask only when the year of birth typed (or the picked dependent's date of birth) makes the child 18 or older: 'Is <name> unable to care for themselves?' (S7,S8)
- **[Medium / flow / effort M]** 'Are you claiming the adoption credit for this child?' comes after special needs / foreign / final-year questions and opens the expense boxes. Most users came to this form to claim the credit.
  - Evidence: tile 02; html
  - Recommendation: Ask first, per child: 'What did you pay for this adoption?' and 'Did an employer pay any of it?'; derive 'claiming' from an amount entered. Keep an explicit opt-out under less common. (S5,S11)
- **[Medium / flow / effort S]** In the expense panel the first box is 'Qualified expenses already used in earlier years (last Form 8839, lines 3 + 6)', before 'Qualified adoption expenses paid in 2026'.
  - Evidence: tile 02
  - Recommendation: This year first; earlier years after, behind 'Did you claim a credit for this child in an earlier year?' and prefilled from last year's return when done here. (S11,S26)
- **[Low / language / effort S]** Gate label ends in '??' as measured ('... pay qualified adoption expenses in 2026??') because the help button's text is a '?' placed in the label row; a screen reader reads both.
  - Evidence: data/metrics adoption-expenses.default.json longest_label; html :17-19
  - Recommendation: Use the shared help icon with an aria-label ('Help for ...'). (S22)
- **[Medium / language / effort S]** 'Identifying number (SSN, ATIN or ITIN)', 'Child with special needs?', '(shown because of the Yes above)', 'Done — collapse this child', 'Net qualified expenses used for the credit ... Computed automatically: gross expenses − employer reimbursement, never less than zero.'
  - Evidence: tile 01-02
  - Recommendation: See label_rewrites. 'Special needs' has a narrow legal meaning (a state decided the child will not be adopted without help) and needs that in the label. (S14,S20)
- **[Medium / validation / effort M]** After a save a green box says 'Saved. Next, click Compute return in the top bar to see the adoption credit (the refundable part on Form 1040 (U.S. Individual Income Tax Return) line 30) and any taxable employer benefits on line 1f.'; an amber 'Recompute ...' pill sits at the top whenever the return is stale.
  - Evidence: html :7-8, :398-402
  - Recommendation: One shared pattern for 'saved, what next' on every form; no line numbers. (S24)
- **[Low / speed / effort M]** Good and worth keeping: 'Fill in from the dependents on the return: <name>' buttons, 'Estimated adoption credit for this child: 17,670', the 'Use of the $17,670 limit for this child' meter, and the collapsed child summary with 'Edit'.
  - Evidence: tile 01-02; html :99-102, :225-233, :94-97
  - Recommendation: Make these the standard patterns (prefill from dependents, result line, collapsed item summary) and restyle them to the kit; add '$' to the amounts. (S12,S13,S26)
- **[Low / defect / effort S]** Amounts in the estimate and totals show without a currency sign ('17,670', '0'), while the limit text uses '$17,670' and the meter '$X of $Y used'.
  - Evidence: tile 02
  - Recommendation: One money format everywhere. (S15)
- **[High / relevance / effort M]** On a joint return the form exists on both the family-head and spouse tabs; the credit is one per return and a child must not be entered twice.
  - Evidence: shell.component.ts:558-559, :989-990; spouse default screenshot
  - Recommendation: One adoption form per return (on the family-head tab, or household level), with 'Which of you got employer benefits?' answered from the Forms W-2. (S8)
- **[Low / language / effort S]** Intro note in 'Child information': 'One entry per child you adopted, tried to adopt, or got employer adoption benefits for in 2026, up to six. Form 8839 (Qualified Adoption Expenses) has room for three children; we attach more forms for the others. Several attempts to adopt one U.S. child go on one entry ?.'
  - Evidence: tile 01
  - Recommendation: 'Add each child.' The six-child limit and the attempts rule go to help / appear only when reached. (S21)
- **[Medium / layout / effort M]** Inside the child card the rows change grid: two columns (names; year / ID), then three (18+ question, stepchild tick, special needs), with a checkbox in the middle of a row of radios and labels 0-4 px under the previous control.
  - Evidence: tile 01
  - Recommendation: Single column of questions with 20-24 px between them. (S2,S19)
- **[Low / accessibility / effort S]** The collapse arrow is a bare '▼' character button; 'Remove' is red text without a button shape; the 'Complete' / 'Verified' badges are colour plus tick only.
  - Evidence: tile 01; html :86-93
  - Recommendation: Labelled buttons with standard shapes; badge text is fine, keep the words. (S12,S22,S25)

## Proposed form

1. **Adoption in 2026** - shown when: always when listed (listed only when ticked as a scenario, a Form W-2 shows box 12 code T, or last year had an unused credit)
   - In 2026, did you adopt a child, try to, pay adoption costs, or get help with them from an employer?
   - _If Form W-2 shows code T: 'Your Form W-2 from <employer> shows $X of adoption help, so this applies.'_
2. **The children** - shown when: Yes
   - Item card per child (collapsed summary: name, status, estimated credit)
   - Pick from the dependents on your return, or add a child
   - Name; year of birth; Social Security number (prefilled for a picked dependent)
   - _Add a child at the bottom._
3. **About this adoption** - shown when: inside a child
   - Is the adoption final? Yes, in 2026 / Yes, earlier (year) / Not yet
   - Was <name> living outside the U.S. when the adoption began?
   - Is <name> your spouse's child?
   - Did a state decide <name> has special needs?
   - (18 or older only) Is <name> unable to care for themselves?
   - _Messages replace rules: 'Full $17,670 credit applies' / 'Nothing can be claimed until the adoption is final'._
4. **What you paid** - shown when: inside a child, unless the answers above rule the credit out
   - Adoption costs you paid in 2026
   - Adoption costs paid in 2025 not claimed yet
   - Of those, how much did an employer pay or pay back?
   - Did you claim costs or get employer help for this child in an earlier year? > amounts
   - _Result line: 'Estimated credit for <name>: $X' and the limit meter._
5. **Help from an employer** - shown when: a Form W-2 shows box 12 code T
   - Employer adoption help on your Forms W-2: $X (from <employers>) - change on the statement
   - How much of it was for each child? (split evenly by default)
   - (special-needs child final in 2026) Does the employer have a written adoption assistance plan?
   - _Total check inline: 'Assigned $X of $Y'._
6. **Unused credit from earlier years** - shown when: 'Do you have adoption credit left over from earlier years?' = Yes (prefilled from last year's return)
   - Amount
   - How much from each year
7. **Filing separately** - shown when: Filing status = married filing separately
   - Did the child live with you more than half of 2026?
   - Did you pay more than half the cost of keeping up your home?
   - (with a carryforward) Were you married in the year those costs first counted? > Was a joint return filed?
   - _Living-apart answer shown read-only from Filing status._
8. **Less common situations** - shown when: closed disclosure
   - You own more than 2% of an S corporation that paid adoption help
   - Someone other than your spouse also paid to adopt the same child (agreed share)
   - Foreign adoption final in 2026: employer help taxed in earlier years
   - More than six children
   - Do not claim the credit for a child

## Label rewrites

| Current | Proposed | Why |
|---|---|---|
| Did you adopt or try to adopt a child, get adoption benefits from an employer, or pay qualified adoption expenses in 2026? | In 2026, did you adopt a child, try to, pay adoption costs, or get help with them from an employer? | Shorter; 'qualified' explained later. |
| Identifying number (SSN, ATIN or ITIN) | Child's Social Security number (or adoption / individual taxpayer ID number) | Abbreviations spelled out. |
| Born before 2009 (18 or older at the end of 2026) AND unable to care for themselves? | Is <name> unable to care for themselves? (asked only when 18 or older) | Age is known. |
| I adopted my spouse's child (stepparent adoption) | Is <name> your spouse's child? (no credit for adopting a stepchild) | Yes/No with the consequence. |
| Child with special needs? | Did a state decide <name> has special needs (cannot be placed without adoption help)? | Legal meaning; not a medical question. |
| Was the adoption legally final in 2026 or earlier? | Is the adoption final? - Yes, in 2026 / Yes, in an earlier year / Not yet | One question instead of Yes/No plus a year box. |
| Are you claiming the adoption credit for this child? | (derive; keep 'Do not claim the credit for this child' under less common) | Most users want it. |
| Qualified adoption expenses paid in 2026 | Adoption costs you paid in 2026 (fees, court and lawyer costs, travel) | Says what counts. |
| Qualified adoption expenses paid in 2025 and not used yet (any earlier year for a foreign adoption final in 2026) | Adoption costs paid in 2025 that you have not claimed yet | Foreign-adoption variant shown only for a foreign child. |
| Amount an employer paid or reimbursed (to subtract) | Of those costs, how much did an employer pay or pay back? | Question. |
| Qualified expenses already used in earlier years (last Form 8839, lines 3 + 6) | Costs for this child already claimed in earlier years | Lines go to help. |
| Credit carried forward from prior years | Unused adoption credit from earlier years | Plain. |
| Does your employer (or the spouse's employer) have a written qualified adoption assistance program? | Does your employer (or your spouse's) have a written adoption assistance plan? | Shorter. |
| Done — collapse this child | Done | Mechanics not needed. |

## Notes and help

| Current | Action | Proposed |
|---|---|---|
| Tell us about adopting, or trying to adopt, a child in 2026: what you paid, and any adoption benefits from an employer. It can give a credit of up to $17,670 per child, part of it refundable, and lets employer benefits stay out of income. Have each child's identifying number and the adoption receipts at hand. | shorten | What you and your employer paid to adopt a child. It can give a credit of up to $17,670 per child. |
| Recompute the tax return after saving to see your updated adoption credit. | cut | Use the shared 'return needs updating' signal in the top bar. |
| On a separate return the exclusion and the credit need all three: living apart from the other spouse for the last 6 months of 2026 (asked on Filing status), the child living in the home more than half the year, and paying over half the cost of keeping up the home. | keep | Shown only to married-filing-separately filers: 'Filing separately, you can claim this only if all three are true: ...' with the Filing status answer shown read-only. |
| Final in 2026: expenses paid in 2025 and 2026 count on this return; final earlier: only 2026 payments. For a special-needs child the deemed maximum credit applies only in the finality year. | move to help | Drive the boxes shown instead of explaining the rule. |
| Foreign adoption not yet final. For a foreign adoption, the credit and the exclusion of employer benefits can't be taken until the adoption is legally final. Employer adoption benefits received for this child in 2026 stay taxable (Form 1040 line 1f); ... | shorten | A foreign adoption counts only once it is final. Nothing can be claimed for <name> this year; employer help is taxed for now. |
| What counts as a qualified adoption expense? (expander with two lists) | keep | Keep as help next to the cost box. |
| Saved. Next, click Compute return in the top bar to see the adoption credit (the refundable part on Form 1040 (U.S. Individual Income Tax Return) line 30) and any taxable employer benefits on line 1f. | shorten | Saved. Estimated credit $X. Update your return to see the final amount. |

## Hide when not relevant

| What | Hide when | The app already knows from |
|---|---|---|
| Whole form (sidebar item) | Scenario not ticked, no Form W-2 box 12 code T, no carryforward from last year | tax-scenarios-select; Form W-2 statements (w2AdoptionTotal already read); prior-year return |
| Spouse-tab copy | Joint return (one form per return) | filing-status |
| 'Married filing separately' card and the two carryforward questions | Filing status is not married filing separately | filing-status (the form already links to it) |
| 18-or-older / unable to care question | Child is under 18 at the end of 2026 | year of birth on this form; dependent's date of birth |
| Employer benefit boxes, totals card, S-corporation question | No Form W-2 with box 12 code T (already so for some) | Form W-2 statements |
| Expense boxes | Stepchild = Yes, or foreign adoption not final | this form |
| Red zero pill 'Employer adoption benefits ... code T: 0' and the W-2 count pill | Always above the gate; show the amount only when > 0 | Form W-2 statements |

## Ask once

| Question | Also asked on | Should live on |
|---|---|---|
| Child's name, year of birth, SSN | Dependent form (already offered as 'Fill in from the dependents') | Dependent; here read-only for a picked dependent |
| Lived apart from spouse for the last 6 months (married filing separately) | Filing status (already linked, not re-asked - good) | Filing status |
| Paid over half the cost of keeping up the home; child lived with you more than half the year | Filing status / head-of-household questions; Earned income credit; Child and dependent care (married-filing-separately exception) | Filing status, once per household |
| Employer adoption benefits total - 'Does this total look correct?' | Form W-2 statement; the same confirm pattern is on Employment and Child and dependent care | The statement; drop the confirm question |
| The whole form on both spouse tabs | adoption-expenses and adoption-expenses-spouse | One per return |

## Fill in for the user

| Field | From | How shown |
|---|---|---|
| Child name, year of birth, SSN | Dependents on the return (already offered) | Picked, shown read-only with 'change on Dependent' |
| Employer adoption help | Form W-2 box 12 code T (already read and split evenly) | 'From your Form W-2, <employer>' |
| Unused credit from earlier years, by year | Last year's return when done here (carryforward bridge exists for other credits) | Amount with source |
| Costs already claimed in earlier years | Last year's Form 8839 in the app | Amount with source |

## Input speed

- Typical user: A couple filing jointly whose U.S. adoption of one child became final in 2026, no employer help (estimate)
- Today: 1 gate click; 2 'Only if married filing separately' questions to skip; pick dependent or type 4 fields; 6 yes/no / ticks; 1 year; 2-3 amounts; about 3 screens (estimate)
- After: 1 gate click, pick the child, 3 answers, 1-2 amounts; about 1.5 screens (estimate)
- Biggest saving: Dropping questions that the filing status and the child's age already answer.

## Quick wins

- Hide the three 'Only if married filing separately' questions unless filing separately.
- Hide the 18+ question for children under 18.
- Remove the pills and the amber notice above the gate; never show a zero in red.
- Put this year's costs before earlier years.
- Add '$' to the estimate and totals.
- Style 'Add child' and 'Remove' as the shared buttons.

## Bigger changes

- Rebuild on the shared kit and the three-level hierarchy.
- One adoption form per return.
- Costs-first flow with the 'claiming' question derived.
- Promote the dependent picker, estimate line and collapsed summary into the standard.

## Questions for the owner

- On a joint return should adoption be entered once for the household (recommended) rather than on each spouse's tab?
- May 'Are you claiming the adoption credit for this child?' be derived from costs entered, with an opt-out under less common?
- Keep the on-screen credit estimate? It is the only form in the section that shows one; users will expect it elsewhere.

## Possible defects

- Sidebar says 'Adoption expenses', page title says 'Adoption expenses and benefits'.
- Gate label measured as ending '??' (help button text inside the label row).
- The same child can be entered on both the family-head and spouse copies on a joint return; not checked whether the return then counts the child twice.
- Zero employer benefits is styled as an error (red pill) before the user has answered anything.
- 'Employer adoption benefits for this child in earlier years' is shown in every child card even with no employer benefits anywhere (tile 02).

## Suggestions for the standard

- Add 'pick from people already on the return' as the required start of any per-child or per-person list (extends S8/S12).
- Add a standard result / estimate line and a standard 'limit used' meter (S13).
- Add a rule for household-level forms: one per return, never one per spouse tab.
- Add: counts and zero amounts are neutral, never red (S22).

## Tax wording to verify

- 'Special needs' for the adoption credit is a state determination for a U.S. child, not a medical or disability description; the rewritten label must keep that.
- Timing rules differ for domestic (costs count the year after they are paid until final) and foreign adoptions (nothing until final); the simplified 'costs paid in 2025 not claimed yet' must not let 2026 costs of a non-final domestic adoption be claimed this year.
- Deriving 'claiming the credit' from an amount must not claim it where the taxpayer chooses the employer exclusion only or shares the limit with another person.
- Refundable part and limit ($17,670 for 2026 as shown on screen) come from the app's constants; do not hard-code in text.

## Not checked

- Employer W-2 card, benefit totals, less common situations, validation banner and saved guidance: from code, not seen (test account has no code T amount).
- Tile 03 (end of page) spot-checked only.
- Help modal texts not read one by one.
- yamls/1f-adoption-expenses.yaml not compared field by field.
- Whether two copies on a joint return double-count was not tested (no backend check).

