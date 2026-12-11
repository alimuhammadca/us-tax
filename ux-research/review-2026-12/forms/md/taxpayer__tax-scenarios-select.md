# Select tax scenarios

- Tab: taxpayer | Section: Get started | Form id: `tax-scenarios-select`
- Component: `C:/us-tax/us-tax-ui/src/app/forms/form-tax-scenarios-select.component.ts:18 (catalog data/tax-scenarios.ts; shell.component.ts:507, sidebar item :1575)`
- Spouse copy: `tax-scenarios-select (same id; shell passes personKind='spouse')` - Same 106 cards and the same saved ticks (household-level). Only the form links in 'Your scenarios' switch to the spouse's copies. A spouse therefore sees 'I'm married' and 'I have children under 17' already ticked by the other person with no indication who ticked them. From code, not seen.
- Purpose: Tell the app what happened in your life and money this year, so it can show you only the documents and screens you need.
- Who needs it: Everyone - this is the one screen that should decide what the rest of the app shows. Common (all users).
- Proposed name: **What happened in 2026** - Tick what applies; we show only the screens and documents you need.
- Placement: stay in Get started but move before any expert step, directly after 'About you and your household'; merge Select statements into its result - reason: this is the app's relevance engine and must come before anything it should filter

## Scores (1 poor - 5 good)

| Area | Score | Why |
|---|---|---|
| layout | 2 | Three columns of ragged cards (heights 60-170 px) across the full 993 px card: the eye cannot scan down a column because rows are aligned by the tallest card. 7.6 screens. The first card starts 511 px below the top bar (571 px in the screenshot) - past the S3 line - after search, counter and three rows of pills. |
| language | 3 | The bold first-person lines are the best wording in the app ('I sold stocks, bonds, ETFs or mutual funds'). The grey descriptions undo it: 'Advance premium tax credit must be reconciled with your actual income, which can mean a refund or repayment (Form 1095-A, Form 8962)'. 108 notes, 13,496 characters, at 12 px. |
| sections | 3 | Twelve groups with sensible names and working filter pills. No ordering by how common a situation is: 'I paid a nanny, housekeeper or other household employee' sits in the first group; 'I worked as an employee' is the 11th card. |
| flow | 2 | It comes after carryovers and before statements, which is right in principle. But its result is only advice: a summary box and a later warning at Compute. The follow-up screens re-ask the same things with their own Yes/No gates. |
| speed | 2 | A simple filer must scroll 7.6 screens and read (or skip) 106 cards to tick three. No 'simple return' shortcut, no pre-ticks from the uploaded return or from statements already entered. |
| relevance | 2 | The screen exists to create relevance but does not: nothing in the sidebar, Incomes or Deductions is hidden because of it. Cards that cannot apply are still shown (military cards to everyone; 'My spouse is not a U.S. citizen' to single people). |
| consistency | 2 | Checkbox cards here vs Yes/No radios on every input form; private page styles; 13 px native checkboxes; the card tooltip shows a book reference ('Ch. 1 (1.1-1.6); Ch. 14 (14.3)'). |

## Today

Step 3 of Get started. Title 'Select tax scenarios', a grey note ('Tick everything that happened to you this year...'), a search box, '0 selected', and 13 filter pills with counters ('Family & household 0/10'). Below, twelve groups of small checkbox cards in three columns - 106 cards, each a bold first-person line ('I'm unmarried and paid most of the costs of a home for a child or relative') over 2-6 lines of 12 px grey tax explanation full of form numbers. The page is 6,121 px tall at 1440 (7.6 screens; 8.2 screens at 1366). After ticking, a pale box 'Your scenarios' appears above the groups listing each tick with pills for its statements (white) and forms (navy). Ticking does not hide or show anything in the sidebar: the notes in code say 'Nothing is hidden'.

| Section | Opens when | Questions | Remark |
|---|---|---|---|
| Search + filter pills | always | 0 | 13 pills with x/y counters; 'All 0/106'. |
| Your scenarios | at least one card ticked | 0 | Summary box with statement and form pills; pushes the first card from y=571 to y=900 with 4 ticks. |
| Family & household | always | 10 | Includes 'I'm married', 'I have children under 17' - facts the Personal screens and person tabs also own. |
| Jobs & wages | always | 8 |  |
| Investments & savings | always | 11 |  |
| Retirement & Social Security | always | 13 |  |
| Home & real estate | always | 8 |  |
| Deductions & charitable giving | always | 7 |  |
| Health care | always | 5 |  |
| Education | always | 5 |  |
| Self-employment & business | always | 13 |  |
| Life events & other income | always | 10 |  |
| Tax payments, credits & filing | always | 8 | Ends with a grey note: 'Need to fix a return you already filed? This app does not prepare amended returns (Form 1040-X)...' |
| Military & international | always | 8 |  |

Counts: sections 12, questions default 106, questions all open 106, help icons 0, notes 108, words all open 3200, height default px 6121, height expanded px 6592, first question y px 511

## Findings

- **[High / relevance / effort L]** Ticking scenarios changes nothing the user can see in the rest of the app except the Statements list: all ~35 Incomes, ~33 Deductions and 9 Applications links stay in the sidebar, and each of those forms opens with its own applicability question again.
  - Evidence: tiles/forms/start_personal/tax-scenarios-select.with-4-ticked.t1.png (sidebar unchanged); component comment lines 13-17 'Nothing is hidden'
  - Recommendation: Make these answers the single source of 'what applies': the sidebar, the checklist and each form's first gate read them. A form reached from a ticked situation opens already answered 'Yes'. (S5, S7, S8)
- **[High / layout / effort M]** 106 cards in a 3-column grid, 6,121 px tall (8.2 screens at 1366 px). Rows take the height of their tallest card, so a 2-line card sits beside a 7-line one and gaps open inside columns.
  - Evidence: data/metrics/tax-scenarios-select.default.json mainScrollHeight 6121; .w1366 6600; vertical gaps 92-169 px
  - Recommendation: Show one group at a time (a short interview of 12 group pages, or an accordion with only the first group open), in one reading column with one line per situation; long explanations move to help. (S2, S6, S21)
- **[High / language / effort M]** Every card carries a tax-rule description at 12 px grey, e.g. 'A dependent's wages and tips are their own income, reported on their own return - not yours. A single dependent must file if earned income was over $16,100 (2026 Form 1040 instructions, Chart B), or less when they also had investment income.' 108 notes, about 2,200 words (estimate) nobody needs in order to tick a box.
  - Evidence: tile t1; metrics noteCount 108, noteTotalChars 13496, fontSize 12px x106
  - Recommendation: Keep the bold line; cut the description to at most one short plain line saying what to tick it for ('daycare, after-school care, day camp'). Move rules, limits and form numbers to help. (S14, S21, S22)
- **[High / flow / effort M]** No fast path. A single employee with one W-2 must pass 106 cards. 'I worked as an employee' is the 11th card; nothing is pre-ticked although a Form W-2 is already selected by default and the uploaded 1040 shows which lines had amounts.
  - Evidence: tile t1; statements sidebar already shows 'Form W-2'
  - Recommendation: Start with the 8-10 most common situations as one short list ('Most people tick one or more of these'), then 'Anything else?' opening the groups. Pre-tick from last year's return and from statements already entered, saying why. (S5, S11, S26)
- **[High / relevance / effort M]** Household facts are asked here as checkboxes and again elsewhere: 'I'm married' (Filing status; Add spouse), 'I have children under 17' / 'I support a parent, older child or other relative' (Add dependent; Dependent screen), 'I served in a combat zone' (Identification asks 'Did you serve in a combat zone during 2026?'), crypto card vs the Digital assets question, 'I'm in the U.S. Armed Forces'. Ticking 'I'm married' does not add a spouse; ticking children does not add a dependent.
  - Evidence: catalog ids married / children-under-17 (data/tax-scenarios.ts:54-64); personal.md PE-37; form-identification-taxpayer.component.ts:226
  - Recommendation: Ask who is in the household once, before this screen (marital status, children, other dependents), creating the people. Remove those cards here, or show them read-only ('Married - from About you'). (S8)
- **[Medium / defect / effort S]** Hovering a card shows a tooltip with an internal book reference such as 'Ch. 1 (1.1-1.6); Ch. 14 (14.3)' (title attribute bound to bookRef, J.K. Lasser chapter numbers).
  - Evidence: form-tax-scenarios-select.component.ts:82 [title]="s.bookRef"
  - Recommendation: Remove the tooltip from the user interface. (S20)
- **[Medium / flow / effort M]** Unticking a card keeps the statements it added ('they may already hold entries') and says nothing; ticking silently adds statements to another screen. The only explanation is 12.5 px grey under the summary: 'Statements are added to Select statements and the Statements section of the sidebar; forms open where they live.'
  - Evidence: component toggle() lines 213-226; note line 75
  - Recommendation: Say what each tick did at the moment it happens ('Added to your documents: Form 1099-B') and, on untick, remove the still-empty documents it added. (S24)
- **[Medium / layout / effort S]** The 'Your scenarios' box grows above the list as cards are ticked: with 4 ticks the first card moves from y=571 to y=900 (off the first window at 1366x768 and 1440x900); each tick shifts the card the user just clicked.
  - Evidence: tax-scenarios-select.with-4-ticked.t1.png: Family & household heading at y=852
  - Recommendation: Do not insert content above the thing being clicked. Show the running result in a fixed side summary or only at the end ('You ticked 4 - here is your list'). (S3, S13)
- **[Medium / language / effort S]** Title and label are system words: 'Select tax scenarios', 'Your scenarios', '0 selected', pills '0/10'. 'Scenario' is not how people describe their year.
  - Evidence: screenshot
  - Recommendation: Title: 'What happened in 2026?'. Counter: '3 ticked'. Drop the x/y fractions (they read as a score to complete). (S1, S20)
- **[Medium / language / effort S]** Person wording: all cards say 'I', the note says 'you', and on a joint return it is unclear whether 'I received unemployment benefits' covers the spouse. The saved ticks are shared between the two tabs.
  - Evidence: component comment; shell.component.ts:1530 'household-level'
  - Recommendation: For married users say 'you or your spouse' in the intro and ask 'who?' only where it matters later (on the form). (S20)
- **[Medium / consistency / effort S]** Summary pills mix three things with two looks: white pills for statements ('Form 1099-G - Certain Government Payments'), navy pills for both input forms ('Filing status', 'Other incomes') and read-only return forms ('Form 8958', 'Form 8949', 'Schedule D'). A user clicking 'Schedule D' lands on a blank preview.
  - Evidence: with-4-ticked.t1.png; scenarioFormLinks includes tax-return-* ids
  - Recommendation: List only things the user must do (documents to enter, questions to answer). Return forms that will be produced are information for the end, not navigation here. (S7, S20)
- **[Medium / relevance / effort S]** Dated or dead-end cards are shown to all: clean-vehicle card whose own text says the credit applied only to vehicles 'acquired ... by September 30, 2025'; the 2008 homebuyer-style items; a grey note inside 'Tax payments, credits & filing' about amended returns the app does not do.
  - Evidence: metrics longest label (clean vehicle); tile t5
  - Recommendation: Hide cards for credits that cannot apply to 2026; move 'we don't do amended returns' to help/FAQ. (S7)
- **[Medium / accessibility / effort S]** Descriptions are #7B8087 at 12 px (about 4.0:1); checkboxes are 16 px native; the pills are buttons with aria-pressed (good); search is type=search with a label (good).
  - Evidence: component styles .card-description; metrics
  - Recommendation: Minimum 14 px and 4.5:1 for any text the user must read; larger hit area is already given by the label - keep that. (S22)
- **[Low / validation / effort S]** Saving is per click to the server; failure shows 'Unable to save your scenarios right now.' at the top of a 6,000 px page while the user is far below, and the checkbox stays ticked.
  - Evidence: component lines 29, 213-226
  - Recommendation: Show save failures next to the card clicked and revert the tick. (S23)
- **[Medium / other / effort S]** Missing: an explicit 'None of the others / that's everything' finish, and a statement of what happens next. The page ends with Prev / Next like any other.
  - Evidence: tile t5
  - Recommendation: End with a summary: 'Based on this you need: 2 documents, 3 short screens' and one button 'Show my checklist'. (S13, S24)

## Proposed form

1. **What we already know** - shown when: a 2025 return was uploaded or carried over, or statements exist
   - (read-only) From your 2025 return you had: wages, interest, a mortgage ... Pre-ticked below - untick anything that did not happen in 2026.
   - _S5: say what is known. Household facts (married, children) shown as read-only chips from About you._
2. **The most common** - shown when: always
   - I had a job (Form W-2)
   - I had interest or dividends
   - I sold shares, funds or crypto
   - I was unemployed for part of the year
   - I own my home / pay a mortgage
   - I paid for childcare
   - I paid tuition or student loan interest
   - I had health insurance from the Marketplace
   - I did freelance, gig or contract work
   - I received retirement income or Social Security
   - _One column, one line each, 40 px rows, whole row clickable. Order by frequency. No descriptions unless needed to decide._
3. **Anything else?** - shown when: always, after step 2
   - Open a topic to see more: Work / Investments / Retirement / Home and property / Giving and deductions / Health / Education / Business or self-employment / Other events / Tax already paid / Military or living abroad
   - _Each topic is a closed row with a count of what is ticked inside; opening it shows 5-13 one-line items. Search stays at the top for users who know their word ('crypto')._
4. **Less common in each topic** - shown when: inside an opened topic, behind 'Show less common'
   - e.g. Retirement: inherited IRA, lump-sum distribution, Roth conversion, excess contribution...
   - _S6: rare items never open by default._
5. **Your list** - shown when: bottom of page, always visible summary
   - You ticked 4. You will need: 2 documents (Form W-2, Form 1099-B) and 3 short screens. - Show my checklist
   - _Replaces the 'Your scenarios' box that grows above the list. 'That's everything' confirms and ticks the step._

## Label rewrites

| Current | Proposed | Why |
|---|---|---|
| Select tax scenarios | What happened in 2026? | Plain; matches how the cards are written. |
| Tick everything that happened to you this year. We'll add the statements you'll need and point you to the forms to fill in. You can change this at any time. | Tick what applies to you (or your spouse) in 2026. We'll show only the screens and documents you need. You can change this later. | States the benefit; 'statements' and 'forms' are app words. |
| Your scenarios | You ticked | Plain. |
| 0 selected / All 0/106 | Nothing ticked yet / All | Fractions look like a quota. |
| I'm unmarried and paid most of the costs of a home for a child or relative | I'm not married and I pay most of the cost of the home my child or a relative lives in | Shorter clauses; present tense. |
| I worked and had low to moderate income | My income from work was under about $68,000 | 'Low to moderate' is not checkable; give the top figure (verify the 2026 Earned Income Credit limit). |
| My child had interest, dividends or other investment income | My child had more than $1,350 of interest, dividends or other investment income | Gives the threshold that matters (verify 2026 figure). |
| I have business, rental or pass-through income that may qualify for the 20% deduction | (remove - work it out from business and rental answers) | Users cannot know this; the app can. |
| I have rental or passive losses I could not deduct in past years | (move to 'Left over from last year') | Duplicate of the carryover question. |
| Tax payments, credits & filing | Tax already paid and filing extras | Clearer group name. |
| Life events & other income | Other things that happened | Plain. |
| Statements are added to Select statements and the Statements section of the sidebar; forms open where they live. | (cut - replaced by the end-of-page summary) | Describes app plumbing. |

## Notes and help

| Current | Action | Proposed |
|---|---|---|
| Married couples choose a joint return (usually cheaper, both spouses liable) or separate returns, which lose many credits and in community property states split community income 50/50. | cut | (card removed - marital status is asked on About you) |
| Each qualifying child under 17 can bring a Child Tax Credit, part of it refundable (Schedule 8812). | cut | (card removed - children are added as people) |
| Daycare, after-school or adult-day care costs can earn the Child and Dependent Care Credit, and employer dependent-care benefits must be reconciled (Form 2441). | shorten | Daycare, after-school care, day camp, or care for an adult who can't look after themselves. |
| Tips are taxable; unreported tips owe Social Security and Medicare tax (Form 4137), and for 2026 qualified tips may be deductible up to $25,000 (Schedule 1-A). | move to help | Card line: 'Cash or card tips at work.' Help keeps the rule and the $25,000 figure. |
| Exercising or vesting creates wage income or AMT adjustments, and selling the shares is a capital transaction (Forms 3921, 3922, 1099-B, 8949). | move to help | Card line: 'Shares or options from your job that vested, or that you exercised or sold.' |
| Advance premium tax credit must be reconciled with your actual income, which can mean a refund or repayment (Form 1095-A, Form 8962). | shorten | HealthCare.gov or a state exchange. You will have Form 1095-A. |
| Need to fix a return you already filed? This app does not prepare amended returns (Form 1040-X). Please contact an accountant or tax professional. | move to help | FAQ entry: 'Can I change a return I already filed?' |
| Typical 3-6 line descriptions on the other ~95 cards | shorten | One line of examples at most (under 12 words), 14 px, 4.5:1; rules and form numbers in a help popover per card. |

## Hide when not relevant

| What | Hide when | The app already knows from |
|---|---|---|
| 'I'm married', 'My spouse is not a U.S. citizen or resident', spouse-related cards | Marital status already answered (show as read-only fact); spouse cards hidden when not married | filing-status form (marriedForYear / filingStatus); spouse tab present |
| Child cards ('I have children under 17', 'My child had interest...', childcare, 'I had a baby or adopted a child' as a way to add a child) | No dependents and user said none | PersonalDataService.listDependents(); dependents' dates of birth |
| Retirement cards about required withdrawals, Social Security retirement | User (and spouse) under about 59 with no 1099-R / SSA-1099 statement | identification date of birth; statements on file |
| Military group (3 cards) | Shown only after 'I'm in the U.S. Armed Forces' is ticked | this screen's own answer |
| 'I served in a combat zone' | Asked once - here or on Identification, not both | identification-taxpayer servedInCombatZone |
| Clean vehicle / ended credits | Credit cannot apply to tax year 2026 | ReferenceData / tax-year constants |
| Cards whose statement is already entered | Never hide - pre-tick and say 'because you entered a Form 1099-B' | StatementDataService.getEntrySummaries |
| Sidebar links in Incomes / Deductions / Applications | Their situation is not ticked and the form holds no data (with a 'Show all forms' switch) | catalog formIds per scenario + saved form data |

## Ask once

| Question | Also asked on | Should live on |
|---|---|---|
| Are you married? | Filing status ('Were you married for 2026?'), Add spouse button, last-year upload | About you / marital status question; scenarios show it read-only |
| Do you have children / other dependents? | Add dependent, Dependent screen, Child Tax Credit settings | Household step (add people) |
| Did you serve in a combat zone? | Identification ('Did you serve in a combat zone during 2026?'), Combat pay form | Combat pay form gate, pre-answered from this tick |
| Did you have crypto / digital assets? | Digital assets (Personal) and Form 1099-DA statement | Digital assets question; pre-answered Yes from this tick |
| Which documents do you have? | Select statements (next step) | Derived from these ticks; Select statements becomes 'add another document' |
| Each income/deduction form's first Yes/No gate | About 70 forms in Incomes and Deductions | This screen; the form opens pre-answered |

## Fill in for the user

| Field | From | How shown |
|---|---|---|
| Ticks for wages, interest, dividends, capital gains, IRA/pension, Social Security, business, rental, itemised deductions | Lines with amounts and schedules attached in the uploaded 2025 Form 1040 | Pre-ticked with a small 'from your 2025 return' tag; one sentence at the top inviting the user to untick |
| Ticks matching statements already entered or uploaded | Statement entries with data (W-2, 1099-INT, 1098 ...) | Pre-ticked, tag 'you entered a Form 1098' |
| Married / children / dependents | Filing status, spouse tab, dependents list | Read-only chips at the top with 'change' links |

## Input speed

- Typical user: Single employee with one W-2 and a savings account
- Today: Scrolls 7.6 screens (about 3,200 words on the page - estimate) to tick 2 cards; 0 typed, 2 clicks plus heavy scrolling
- After: One screen of 10 common items, 2 clicks, 'That's everything' (1 click); nothing typed
- Biggest saving: A first list of the ten common situations plus pre-ticks; groups and rare items stay closed.

## Quick wins

- Remove the bookRef tooltip.
- Rename to 'What happened in 2026?' and drop the x/y counters.
- Move the 'Your scenarios' box to the bottom (or a side summary) so ticks do not move the list.
- Put a short 'Most common' group of ten first.
- Remove 'I'm married' and child cards or show them as facts from Personal.
- Cut each description to one line; raise to 14 px and darker grey.
- Do not link return forms (Form 8949, Schedule D) as things to do.

## Bigger changes

- Make the answers drive the sidebar, the checklist and the first gate of every form.
- One-topic-at-a-time layout with rare items closed.
- Pre-tick from last year's return and from statements.
- Household step before this page that creates spouse and dependents.

## Questions for the owner

- May unticked situations hide their forms from the sidebar (with a 'Show all forms' switch), or must every form stay listed?
- Should the 106 situations be reduced (several are sub-cases of one form) or kept and layered as common / less common?
- Is one shared set of ticks for both spouses intended, or should each tick record who it is about?
- Should unticking remove an empty statement that the tick added?

## Possible defects

- Card tooltip exposes book chapter references (title = bookRef).
- Ticking 'I'm married' or 'I have children under 17' adds no spouse or dependent; the links 'spouse' / 'dependent' in formIds have no sidebar label on the family-head tab so they silently drop out of 'Your scenarios' (scenarioFormLinks keeps only ids with a label) - the married row in the capture shows only 'Filing status' and 'Form 8958'.
- Clean-vehicle card is offered for 2026 although its own text limits the credit to vehicles acquired by September 30, 2025.
- Save failure leaves the checkbox visually ticked while the error shows at the top of the page (from code).

## Suggestions for the standard

- Add a rule for the situation picker: its answers are the single source for S5/S7 on every other form.
- Add a rule for long choice lists: one column, one line per item, common first, at most about 12 visible before a disclosure.
- Add a rule: content must not be inserted above the control the user just used.

## Tax wording to verify

- Any income threshold put into a card label (Earned Income Credit ceiling, child's investment income floor) must be the 2026 figure from IRS sources and depends on filing status and number of children - prefer 'about' wording or leave figures to help.
- 'I'm not married' for head of household must keep the 'considered unmarried' route (married but lived apart for the last six months) reachable.
- Removing a card must not remove the route to its form; rare situations still need a path (search or 'Show all forms').
- Pre-ticks from last year's return are suggestions only; the 2026 facts decide.

## Not checked

- All 106 descriptions were not read one by one for tax accuracy; tiles 1, 3 and 5 of the default capture and tile 1 of the ticked capture were viewed.
- Search behaviour and empty-search message: from code, not seen.
- Spouse and dependent variants: from code, not seen.
- Words total is an estimate from the measured character count (19,442 characters).
- first_question_y_px is measured from the top of the content area (below the 57 px top bar), like data/metrics; y values quoted in findings from screenshots include the top bar.

