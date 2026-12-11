# Other incomes

- Tab: taxpayer | Section: Incomes | Form id: `other-incomes-taxpayer`
- Component: `us-tax-ui/src/app/forms/form-other-incomes-taxpayer.component.ts:42 (template 42-291; sections and labels in us-tax-ui/src/app/utils/other-incomes-screen.ts:78-192; help data/other-incomes-help.ts)`
- Spouse copy: `other-incomes-spouse` - A separate component file (form-other-incomes-spouse.component.ts) that is a line-for-line copy with 'your spouse' wording; it leaves out the farming-loss carryback question and the last-year net operating loss note (kept on the family head's copy). Screenshot screens/spouse/other-incomes-spouse.expanded.png looked at: same layout; with both statement questions answered Yes it shows five Yes/No in 'Your spouse's statements'. Two files means the copies can drift.
- Purpose: Income that has no screen of its own: unemployment, a state tax refund, gambling winnings, prizes, jury pay, cancelled debt, alimony from an old divorce, and similar.
- Who needs it: People with unemployment pay, a state refund after itemizing, gambling or prize winnings, jury pay or a cancelled debt. Common as a whole (unemployment and state refunds), but each line on it is occasional to very rare.
- Proposed name: **Other income** - Unemployment, winnings, prizes, jury pay, cancelled debt and other income that has no screen of its own.
- Placement: stay in Incomes as 'Other income', placed last in the list; split the cancelled-debt (Form 982) block into its own step that opens only with a Form 1099-C.

## Scores (1 poor - 5 good)

| Area | Score | Why |
|---|---|---|
| layout | 3 | Regular cards; but instructions in pale grey, link-buttons larger than the questions, one two-column card among three-column ones, a misaligned Amount box. |
| language | 2 | Labels are built around 'not on an entered Form ...' and end in '(line 8b)'; the less-common button is a list of six form numbers; 'NCTI (net CFC tested income)'. |
| sections | 2 | Two of seven cards ask nothing about income (statement bookkeeping, routing); 'Refunds, alimony and unemployment' and 'Gambling, prizes and other income' are grab-bags. |
| flow | 2 | Bookkeeping and routing come before any income; net operating loss sits between unemployment and gambling. |
| speed | 2 | Up to 7 Yes/No before the first amount; 26 amount boxes to scan although statements already supply most figures. |
| relevance | 2 | Net operating loss, farming carryback, Form 4797 / Schedule E overrides and ten rare lines are open to everyone; cancelled debt and 529 blocks are correctly tied to statements. |
| consistency | 3 | Shared look; family-head and spouse are two copied files; grey instruction style differs from notes on sibling screens. |

## Today

A 40-word gate naming eight kinds of income and four form numbers. Yes opens seven cards: Your statements (three links and up to five Yes/No about whether forms were received and entered), Self-employment and foreign companies (two Yes/No that only produce links to other screens), Refunds/alimony/unemployment (10 fields), Net operating loss, Gambling/prizes/other income (12 amounts), a button 'Show less common amounts (Forms 2555, 8853, 8889, 5471, 8992, 461; 529, Coverdell and ABLE accounts)', and Other income not listed (line 8z). 20 of the labels end in a Schedule 1 line number and most amounts are worded as 'not on an entered statement'. The captured page is 2,605-2,968 px (3.2-3.7 screens).

| Section | Opens when | Questions | Remark |
|---|---|---|---|
| Other income | always | 1 | 40-word gate with '*'. |
| Your statements | gate = Yes | 5 | 'Did you get a Form 1099-G ...?', 'Have you entered it under Statements?', the same for 1099-C, then 'Have you entered every Form 1099-G, 1099-C, W-2G and 1099-MISC you got? *'. Bookkeeping, not tax facts. |
| Self-employment and foreign companies | gate = Yes | 2 | Routing questions; answers are used only to show a link. |
| Refunds, alimony and unemployment | gate = Yes | 10 | Also holds 'Other gains or losses from a Form 4797 not entered in this app (line 4)' and a Schedule E override. |
| Net operating loss | gate = Yes | 2 | Two-column row (460 px boxes) unlike the three-column rows around it; farming carryback election asked of everyone. |
| Gambling, prizes and other income | gate = Yes | 12 | 12 amounts, common (jury pay) beside very rare (nonqualified 457 plan, wages while incarcerated). |
| Cancelled debt | a Form 1099-C on file or 'Did you get a Form 1099-C' = Yes | 27 | From code, not seen: the Form 982 questions. |
| Amounts from other forms (less common) / 529, Coverdell and ABLE accounts | the 'Show less common amounts' button, or a Form 1099-Q / 1099-QA on file | 27 | From code, not seen. |
| Other income not listed (line 8z) | gate = Yes | 3 | Item cards with Clear and Remove; Amount box sits 14 px lower than Description. |

Counts: sections 7, questions default 28, questions all open 34, help icons 35, notes 8, words all open 635, height default px 2605, height expanded px 2968, first question y px 363

## Findings

- **[Medium / layout / effort M]** The white page card is 1,057 px wide and the form inside it 993 px, with no maximum width; a Yes/No question's help icon sits at the far right edge, up to 940 px away from the question it explains.
  - Evidence: data/metrics (card.w 1057, formView.w 993, maxWidth none); tiles/forms/incomes_1/other-incomes-taxpayer.default.t1.png, expanded.t2.png, t3.png
  - Recommendation: Put the content in one reading column of about 800 px and place the help icon directly after the label text. (S2, S14)
- **[Medium / consistency / effort M]** Text and amount boxes are pale grey fills with no border (298 px wide whatever goes in them), while dropdowns and the date button have a 1 px border and white fill - two kits on one screen. Yes/No is a pair of small radio buttons.
  - Evidence: data/metrics (control borderWidth 0px); tiles/forms/incomes_1/other-incomes-taxpayer.default.t1.png, expanded.t2.png, t3.png
  - Recommendation: Use one box style (1 px border, white, 40 px) for text, amount, select and date; size money boxes to about 160 px; make Yes/No the two-button choice. (S15, S16, S17)
- **[Medium / layout / effort M]** Reset and Save sit at the very end of the page (not sticky); on the long state the user must scroll to the bottom to save, and nothing shows where they are. 'Reset' (wipes the whole screen) is the same size as Save and sits where 'Back' would be expected.
  - Evidence: tiles/forms/incomes_1/other-incomes-taxpayer.default.t1.png, expanded.t2.png, t3.png; form-actions bar
  - Recommendation: Sticky footer with Back / Save / Save and continue; move 'Reset this screen' into a quiet overflow action with its confirmation. (S4, S24)
- **[High / relevance / effort S]** 'Your statements' asks up to five Yes/No: 'Did you get a Form 1099-G (unemployment or a state tax refund)?', 'Have you entered it under Statements?', 'Did you get a Form 1099-C (Cancellation of Debt)?', 'Have you entered it under Statements?', 'Have you entered every Form 1099-G, 1099-C, W-2G and 1099-MISC you got? *'. The app can see which statements exist.
  - Evidence: tiles/forms/incomes_1/other-incomes-taxpayer.default.t1.png (y 640-800); screens/spouse/other-incomes-spouse.expanded.png; us-tax-ui/src/app/forms/form-other-incomes-taxpayer.component.ts:138-146, 562-564
  - Recommendation: Replace with one line: 'On file: 1 Form 1099-G, 0 Forms 1099-C, 0 Forms W-2G. Missing one? Add a statement.' No Yes/No. (S5, S8, S26)
- **[High / relevance / effort S]** 'Self-employment and foreign companies' asks 'Are you self-employed (running a business or farm, not as an employee)?' and 'Do you own part of a corporation organized outside the U.S.?'; a Yes only prints 'Enter it on Business income or Farm income' / 'answer it on Other tax items'.
  - Evidence: tiles/forms/incomes_1/other-incomes-taxpayer.default.t1.png (y 903-1040); us-tax-ui/src/app/forms/form-other-incomes-taxpayer.component.ts:155-191
  - Recommendation: Delete the card; those facts are owned by Business income, Farm income and Other tax items. (S8, S7)
- **[High / language / effort M]** Gate: 'Did you get other income in 2026 - a state tax refund, unemployment, gambling winnings, prizes, a cancelled debt, jury duty pay, alimony or other Schedule 1 income (including Forms 1099-G, 1099-C, W-2G or 1099-MISC)? *' - 40 words.
  - Evidence: tiles/forms/incomes_1/other-incomes-taxpayer.default.t1.png (y 385-402)
  - Recommendation: State what is on file, then a tick list of the common kinds with 'None of these'. (S5, S14)
- **[High / language / effort M]** 20 labels end in a line reference and many are negatives about the app's own state: 'Unemployment not on an entered Form 1099-G (line 7)', 'Gambling winnings - total, only if more than the Forms W-2G (line 8b)', 'Other gains or losses from a Form 4797 not entered in this app (line 4)', 'Rental, royalty, partnership, S corporation, estate and trust income from a Schedule E not figured here (line 5)'.
  - Evidence: us-tax-ui/src/app/utils/other-incomes-screen.ts:83-119; tiles/forms/incomes_1/other-incomes-taxpayer.expanded.t2.png
  - Recommendation: Show the statement total as a read-only line, then 'Any more not on a form?'; line numbers to muted text; remove the two 'not entered in this app' override boxes or move them to less common. (S9, S14, S20)
- **[Medium / reveal / effort S]** The button 'Show less common amounts (Forms 2555, 8853, 8889, 5471, 8992, 461; 529, Coverdell and ABLE accounts)' names six form numbers; it sits between two cards and looks like a section.
  - Evidence: tiles/forms/incomes_1/other-incomes-taxpayer.expanded.t2.png (y 1118)
  - Recommendation: One closed disclosure at the end: 'Other / less common income'; plain names inside. (S6, S20)
- **[Medium / relevance / effort S]** 'Net operating loss' (with 'If 2026 ends with a net operating loss from farming: carry it forward only, instead of back 2 years?') is open for everyone, between unemployment and gambling.
  - Evidence: tiles/forms/incomes_1/other-incomes-taxpayer.expanded.t2.png (y 371-480)
  - Recommendation: Less common; fill the carried loss from last year's return when it was done here (the note already reads it); show the farming question only when a farm exists. (S7, S6)
- **[Medium / flow / effort M]** 'Gambling, prizes and other income' lists 12 amounts with no order of likelihood: Jury duty pay and Alaska Permanent Fund dividends beside 'Pension from a nonqualified or nongovernmental 457 plan not on a Form W-2 (line 8t)' and 'Wages while incarcerated not on a Form W-2 (line 8u)'.
  - Evidence: tiles/forms/incomes_1/other-incomes-taxpayer.expanded.t2.png (y 601-1046)
  - Recommendation: Tick list of the 6 common kinds; the rest under less common. (S11, S6)
- **[Medium / layout / effort S]** Section instructions are pale grey 13 px text ('Leave blank what is already on an entered statement; type only what isn't.', 'A loss carried to this year from an earlier year. Enter it as a positive amount; it reduces income.') - the lowest-contrast text on the page carries the key instruction; the 'Add a Form 1099-G ->' links are 16 px bold green, larger than the questions.
  - Evidence: tiles/forms/incomes_1/other-incomes-taxpayer.default.t1.png (y 574, 605, 1170)
  - Recommendation: Notes in body colour at 4.5:1; 'Add a statement' as one secondary button. (S22, S21)
- **[Low / layout / effort S]** 'Net operating loss' uses a two-column row (460 px boxes) while every other card uses three columns of 298 px; in 'Other income not listed' the Amount label and box sit 14 px lower than Description.
  - Evidence: tiles/forms/incomes_1/other-incomes-taxpayer.expanded.t2.png (y 432-480, 1312-1361); data/metrics (widths 298x20, 443x2, 460x1)
  - Recommendation: One grid; align the row. (S2, S15)
- **[Low / sections / effort S]** 'Other income not listed (line 8z)' puts each item in a white card inside the section card, titled 'Item 1', with Clear and Remove; the tick box 'A refund of state or local property or sales tax, or foreign tax, itemized in an earlier year' reads as part of every item.
  - Evidence: tiles/forms/incomes_1/other-incomes-taxpayer.expanded.t2.png (y 1255-1400), t3.png
  - Recommendation: Plain rows (description + amount + remove); ask the tax-refund question once, as its own line in less common. (S10, S12)
- **[Low / prefill / effort S]** Good: the state refund note works from last year's answers ('You took the standard deduction in 2025, so the $150.00 refund isn't taxable. Change it on Refund and amount owed'), statements are listed with links, box 11 and inmate-wage overlaps are warned about (from code; the refund note was not in the capture).
  - Evidence: us-tax-ui/src/app/forms/form-other-incomes-taxpayer.component.ts:147-152, 225-232
  - Recommendation: Keep; move these facts to the top as the opening summary. (S5, S9)
- **[Low / validation / effort S]** Save message uses program wording: 'Saved. Still to answer before the return can be computed: ... the amount of line 8z item 1'.
  - Evidence: us-tax-ui/src/app/forms/form-other-incomes-taxpayer.component.ts:569-570
  - Recommendation: 'the amount for "Bartering income"'. (S23, S20)
- **[Low / other / effort S]** Name: 'Other incomes' (plural) in the sidebar and title; the gate card is titled 'Other income'.
  - Evidence: tiles/forms/incomes_1/other-incomes-taxpayer.default.t1.png
  - Recommendation: 'Other income' everywhere. (S1, S20)

## Proposed form

1. **What we already have** - shown when: Always
   - Read-only lines from statements: 'Unemployment $4,200 - Form 1099-G, State of Ohio', 'State tax refund $150 - not taxable, you took the standard deduction in 2025 (change)', 'Gambling winnings $1,200 - Form W-2G'
   - Missing a form? Add a statement (one button)
   - _Replaces the 'Your statements' card and its five Yes/No._
2. **Anything else?** - shown when: Always
   - Did you get any of these in 2026 that are not on a form above? Unemployment pay / Gambling or lottery winnings / A prize or award / Jury duty pay / Alimony under a divorce from before 2019 / Hobby income / Something else / None of these
   - _One tick list instead of the 40-word gate._
3. **The items you ticked** - shown when: Each ticked item
   - Unemployment: amount; Did you pay any 2026 unemployment back in 2026? (amount)
   - Gambling: all winnings for 2026 if more than the forms show
   - Prize or award: amount
   - Jury duty pay: amount; Did you hand it over to your employer?
   - Alimony received: amount; date of the original agreement; changed after 2018 to say it is not income?
   - Hobby income: amount
   - Something else: description + amount rows
   - _Running line: 'Other income so far: $X'._
4. **Cancelled debt** - shown when: A Form 1099-C is on file, or ticked under less common
   - Did you owe more than everything you owned was worth just before? (amounts)
   - Was it cancelled in a bankruptcy case?
   - Was it the mortgage on your main home? (follow-ups)
   - Farm debt? Business real estate mortgage? (follow-ups)
   - _The basis-reduction questions of Form 982 behind 'More details the IRS asks for'._
5. **Education and disability savings accounts** - shown when: A Form 1099-Q or 1099-QA is on file
   - Qualified education expenses paid in 2026
   - Tax-free scholarships and grants
   - Rolled over or put back within 60 days
   - One student at a time (only with forms for more than one student)
   - _Coverdell and ABLE excess-contribution fields behind a link._
6. **Other / less common income** - shown when: Closed
   - A business loss carried from an earlier year (net operating loss) - filled from last year's return
   - Alaska Permanent Fund dividend; taxable scholarship; stock option income not on a W-2; deferred-pay plan payments; wages while incarcerated; digital assets received as income; renting out personal property; Olympic prize money
   - Form 1099-K amount that is not income
   - Contributions to a government unemployment program; unemployment from earlier years paid back
   - Amounts normally taken from other screens (foreign exclusion, HSA, Archer MSA, foreign corporation income, excess business loss) - 'use my own number'
   - Refund of property, sales or foreign tax deducted in an earlier year

## Label rewrites

| Current | Proposed | Why |
|---|---|---|
| Did you get other income in 2026 - a state tax refund, unemployment, gambling winnings, prizes, a cancelled debt, jury duty pay, alimony or other Schedule 1 income (including Forms 1099-G, 1099-C, W-2G or 1099-MISC)? * | Did you get any of these in 2026? (tick list) Unemployment pay / Gambling or lottery winnings / A prize or award / Jury duty pay / A debt that was cancelled or forgiven / Alimony under a divorce from before 2019 / Something else / None of these | Answerable at a glance. |
| Taxable state and local income tax refunds (line 1) - leave blank to have it figured | State or local tax refund that is taxable (leave blank - we work it out from last year's return) | No line number, no 'figured'. |
| Unemployment not on an entered Form 1099-G (line 7) | Unemployment pay that is not on a Form 1099-G you entered | Plain order. |
| Gambling winnings - total, only if more than the Forms W-2G (line 8b) | All your gambling winnings for 2026, if more than your Forms W-2G show | Reads as a sentence. |
| Income from an activity not for profit, a hobby (line 8j) | Hobby income | Short. |
| Nonstatutory stock options not on a Form W-2 (line 8k) | Income from stock options that is not on your Form W-2 | Drops the code word. |
| Pension from a nonqualified or nongovernmental 457 plan not on a Form W-2 (line 8t) | Payments from an employer's deferred-pay plan that are not on a Form W-2 | Plain; exact plan types in help. |
| Form 1099-K amount reported in error or for personal items sold at a loss (not income) | Amount on a Form 1099-K that is not income (sent by mistake, or personal items sold at a loss) | Leads with what it is. |
| Just before the debt was cancelled, was everything owed more than everything owned was worth (insolvent)? | Just before the debt was cancelled, did you owe more than everything you owned was worth? | Second person. |
| NCTI (net CFC tested income) from a controlled foreign corporation, Form 8992 (line 8o) | Income from a foreign corporation you control, from Form 8992 | Acronyms to help. |
| Show less common amounts (Forms 2555, 8853, 8889, 5471, 8992, 461; 529, Coverdell and ABLE accounts) | Other / less common income | Standard disclosure name. |
| If 2026 ends with a net operating loss from farming: carry it forward only, instead of back 2 years? | If your farm ends 2026 with an overall loss: use it in future years only, instead of against the last 2 years? | Plain. |
| Have you entered every Form 1099-G, 1099-C, W-2G and 1099-MISC you got? * | (remove - show the count on file and an 'Add a statement' button) | Bookkeeping question. |

## Notes and help

| Current | Action | Proposed |
|---|---|---|
| Tell us about other income you got in 2026 - a state tax refund, unemployment, gambling winnings, prizes, a cancelled debt, jury duty pay, alimony and more. It goes on Schedule 1 (Additional Income and Adjustments to Income), and its total on Form 1040 line 8. | shorten | Income that has no screen of its own - unemployment, winnings, prizes, jury pay, cancelled debt and similar. |
| Add each Form 1099-G, 1099-C, W-2G and 1099-MISC you got under Statements. The amounts below are used from them and are not typed again. | shorten | We use the amounts on the forms you entered under Statements. Type here only what is not on a form. |
| Leave blank what is already on an entered statement; type only what isn't. | merge | (covered by the line above; say it once at the top) |
| Gambling on entered Forms W-2G and prizes on Forms 1099-MISC are already counted; type only what isn't. | merge | Show 'From your Forms W-2G: $X' as a read-only line. |
| Form 1099-C box 2 is used unless you enter a total. Exclusions are claimed with the questions below (Form 982). | shorten | Cancelled debt is usually taxable. Answer these to see if yours can be left out. |

## Hide when not relevant

| What | Hide when | The app already knows from |
|---|---|---|
| 'Did you get a Form 1099-G/1099-C?' and 'Have you entered it?' questions | Always - replace with counts | Statements on file (own.count already used) |
| 'Are you self-employed ...?' | Always | Business income / Farm income gates |
| 'Do you own part of a corporation organized outside the U.S.?' | Always here | Other tax items |
| Farming-loss carryback question | No farm on Farm income | farm-income form |
| Net operating loss amount | No loss carried from last year and not opened | Prior-year return (nolNote already reads it) |
| Cancelled debt block | No Form 1099-C and not ticked (already applied) | Statements |
| 529 / Coverdell / ABLE block | No Form 1099-Q / 1099-QA (already applied) | Statements |
| Amounts from other forms (2555, 8853, 8889) | The owning screen is filled in | foreign income, HSA, MSA forms |

## Ask once

| Question | Also asked on | Should live on |
|---|---|---|
| Are you self-employed (running a business or farm, not as an employee)? | Business income; Farm income | Those forms |
| Do you own part of a corporation organized outside the U.S.? | Other tax items | Other tax items |
| Wages while incarcerated | Employment | Employment |
| Jury duty pay | Income adjustments ('Jury duty pay given to the employer') | Here, with the follow-up 'Did you hand it to your employer?' |
| Olympic and Paralympic medals and prize money | Income adjustments (line 24c) | Here once; the app applies the offset |
| Did you itemize deductions on your 2025 return? | Refund and amount owed (per the note) | Last year 1040 / prior-year screen; show read-only here |
| Foreign exclusion, HSA and Archer MSA amounts | Foreign income, HSA, Archer MSA / LTC | Their own screens |

## Fill in for the user

| Field | From | How shown |
|---|---|---|
| Unemployment, state refund | Form 1099-G boxes 1 and 2 (already used) | Read-only lines at the top |
| Gambling winnings | Forms W-2G (already used) | Read-only line |
| Prizes | Form 1099-MISC box 3 (already used) | Read-only line |
| Cancelled debt | Form 1099-C box 2 (already used) | Read-only line opening the cancelled-debt block |
| Taxable part of the state refund | Last year's itemize / standard answer (already used) | Sentence with a change link |
| Net operating loss carried in | Last year's return computed here (already read for the note) | Filled, marked 'from your 2025 return' |

## Input speed

- Typical user: Someone who was unemployed for part of the year and has one Form 1099-G entered (estimate).
- Today: 1 gate click, 3 Yes/No about statements, 2 routing Yes/No, then 26 amount boxes to read and leave blank; 3.2 screens.
- After: Sees 'Unemployment $4,200 from your Form 1099-G', ticks 'None of these', saves: 1 click, half a screen (estimate).
- Biggest saving: Dropping 5 bookkeeping and routing questions and not showing 26 boxes that are meant to stay empty.

## Quick wins

- Delete the 'Self-employment and foreign companies' card.
- Replace the statement Yes/No questions with counts and one 'Add a statement' button.
- Rename to 'Other income'; rename the less-common button.
- Move line numbers out of labels.
- Darken the instruction text; align the Amount box; make Net operating loss three-column or move it.

## Bigger changes

- Summary-first layout: what statements already give, then a tick list.
- Less-common disclosure for 15 rare lines and the override boxes.
- Merge the two component files (family head / spouse) into one, as sibling forms do.

## Questions for the owner

- May the 'have you entered every form' confirmation be dropped (it is a compute blocker today: 'whether every Form 1099-G, 1099-C, W-2G and 1099-MISC is entered')?
- Keep the 'use my own number' override boxes for amounts owned by other screens, or remove them?

## Possible defects

- 'Amount' label and box in an 'Other income not listed' item sit about 14 px lower than 'Description' (expanded.t2.png y 1312 vs 1326).
- Save warning 'the amount of line 8z item 1' leaks a line number (line 569).
- Two separately maintained copies of the component (taxpayer / spouse).

## Suggestions for the standard

- Rule: never ask whether a statement was received or entered - show what is on file and offer 'Add a statement'.
- Rule: an input that exists only to override another screen's result ('use my own number') lives under less common and names the owning screen.
- Rule for catch-all forms: summary of known facts first, then a tick list, then only the ticked blocks.

## Tax wording to verify

- Dropping the 'entered every form' confirmation removes a completeness check the compute relies on; decide what replaces it.
- Jury pay handed to an employer is both income (line 8h) and an adjustment (line 24a); asking once must still produce both lines.
- 'Deferred-pay plan' for nonqualified / nongovernmental section 457 plans is a paraphrase - keep the exact plan types in help.
- Insolvency wording must match Form 982 / Pub. 4681 (liabilities exceed the fair market value of assets immediately before the cancellation).

## Not checked

- Cancelled debt, 'Amounts from other forms', 529 / Coverdell / ABLE blocks, box 8 refund rows, refund and loss notes - from code, not seen.
- default.t2 and expanded.t1 tiles not opened (same content as the tiles viewed).
- yamls/8-other-incomes-taxpayer.yaml not compared; help texts not read beyond the subtitle.

