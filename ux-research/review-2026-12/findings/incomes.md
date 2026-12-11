# Incomes section - personal input screens (review 2026-12-10)

Reviewer scope: every personal input screen listed under **Incomes** in the sidebar, on the Family Head, spouse and
dependent tabs. Source only (no browser, no build). Everything below is **from code, not seen live** unless it says otherwise.

## How this was done, and its limits

- Sidebar list: `us-tax-ui/src/app/shell/shell.component.ts:976-1054` (`incomeItems`) and `:1169-1180`
  (`dependentIncomeItems`); filter `getIncomeItemsForSelection()` `:1592`; order `sortByLabel()` `:1462`.
- 79 sidebar entries (37 Family Head, 34 spouse, 8 dependent) are served by **51 component files** (16 screens exist as
  separate taxpayer and spouse files; 19 are one file used for both; 5 dependent entries reuse a Family Head file).
- Each template was pulled out of its component and parsed by a script: sections, headings, questions (distinct
  `ngModel` bindings and template-outlet questions), `*ngIf` depth, `*ngFor` blocks, notes, help icons, words. One row per
  sidebar entry is in `data/incomes_screens.csv`.
- I then read a text skeleton (every heading, label, note, condition, button) of every template. For the three largest
  (Adoption 981 lines, IRA 1,396, Pension 1,351) I read a condensed outline (headings, questions, conditions) rather than
  every note. Spouse copies were read as a diff against the Family Head copy. No template was read as raw HTML end to end.
- **Counting caveat.** 30 of the 51 components build their questions from field lists in TypeScript (`*ngFor` over
  `fields`). For those, "questions in template" in the CSV is low by design; the column `field_defs_in_ts_approx` gives
  the count of field definitions found in the code (a regex count, good to about +/-10%). Word counts exclude labels built
  in code and all help-popup text.
- Template line references are given as `file:first-last line of the template block`.

Totals across the 51 components: 37,855 words of on-screen text when everything is open, 822 help icons, 161 notes of 40
words or more. Verdicts: 20 long, 14 confusing, 2 inconsistent, 15 ok.

---

## A. Finding the screen (sidebar)

### IN-1 The Incomes list is 37 items in A-Z order, and a third of them are not income
Screen(s): sidebar, all tabs (`shell.component.ts:976-1054`, `:1449`, `:1462`) | Kind: UX | Severity: High
What the user sees: 37 links on the Family Head tab, sorted by label, so the list opens with "Adoption expenses",
"Archer MSA / LTC (Form 8853)", "Business casualties and thefts (Form 4684)" ... and "Employment" is 11th. The spouse tab
has 34, a dependent 8.
Why it hurts: the commonest screens (Employment, Interest, Dividends, Social Security) are buried between screens almost
nobody needs (Form 8611, Form 8828, Tax treaty positions, Farm income averaging). At 1366x768 the list cannot fit without
scrolling. At least 13 of the 37 are not income at all: Child and dependent care (a credit), Adoption expenses (a
credit), Income adjustments (deductions), HSA, Archer MSA / LTC, Other tax items, Low-income housing credit recapture,
Mortgage subsidy recapture, Household employees (a tax the user pays as an employer), Self-employment tax options,
Depreciable assets, Combat pay (a credit choice), Tax treaty positions.
Suggested direction: order by how common the screen is, group into 4-5 headed groups (Work, Savings and investments,
Retirement, Business / farm / rental, Rare), and show a screen only when a short "what applies to you" checklist or a
statement on file says it is relevant. Move the non-income screens to Deductions / Credits / Taxes.
Shared by: all 79 entries.

### IN-2 15 of 37 sidebar labels carry a form number; 6 screen titles do not match their sidebar label
Screen(s): sidebar labels vs `<h3>` titles | Kind: Language / Consistency | Severity: Medium
What the user sees: "Installment sales (Form 6252)", "Business income (Schedule C)", "Farm income (Schedule F)", "Farm
income averaging (Schedule J)", "Farm rental (Form 4835)", "Depreciable assets (Form 4562)", "Business property sales
(Form 4797)", "Like-kind exchanges (Form 8824)", "Business casualties and thefts (Form 4684)", "HSA (Form 8889)",
"Archer MSA / LTC (Form 8853)", "Tax treaty positions (Form 8833)", "Low-income housing credit recapture (Form 8611)",
"Mortgage subsidy recapture (Form 8828)", "Household employees (Schedule H)". The screen title then drops the number
("Business income (Ali)"). Other mismatches: sidebar "Employment" -> title "Employment income"; "Tips" -> "Tip income";
"Combat pay" -> "Combat pay election"; "Adoption expenses" -> "Adoption expenses and benefits"; "Child's int. &
dividends" -> "Child's interest and dividends"; Dividend income links to "Capital gains and losses" while the sidebar says
"Capital gain/loss". Abbreviations: "LTC", "int.", "Kiddie income".
Why it hurts: these users do not know form numbers, and a title that differs from the link they clicked makes them check
they are in the right place.
Suggested direction: one plain name per screen, used in the sidebar, the title, every link and the "Back to ..." label;
form numbers only in help.
Shared by: 15 labels with numbers, 6 title mismatches, 3 abbreviations.

---

## B. Length and relevance

### IN-3 Rare material is open for everyone once the first Yes is given
Screen(s): Dividend income, Interest income, IRA income, Capital gain/loss, Rental & royalty income, Depreciable
assets, Employment, Adoption expenses, Other earned income, Other tax items, Self-employment tax options | Kind: UX |
Severity: High
What the user sees (examples):
- Dividend income (`form-dividend-income-taxpayer.component.ts:108-602`): after Yes, 8 sections; 5 are rare and always
  open - "Dividends not on a Form 1099-DIV", "Dividends received for someone else (nominee)", "Dividends from an employee
  stock ownership plan (ESOP)", "Dividends that aren't qualified", and for K-1 holders "Schedule K-1 dividends from
  previously taxed earnings (PTEP)". Their own notes say "Most people leave these blank" and "Rarely needed".
- Interest income (`form-interest-income-taxpayer.component.ts:158-1062`): "Interest not on a statement" opens with
  "Interest-free or low-interest loan you made to a person (amount owed)"; "Seller-financed mortgage interest", "Savings
  bond interest used for education" and "Foreign accounts and trusts" are open for every saver.
- Employment (`form-employment-taxpayer.component.ts:81-555`): every wage earner is shown "Pay from a nonqualified
  deferred compensation plan or nongovernmental section 457 plan included in Form W-2 (Wage and Tax Statement) box 1 when
  box 11 is blank (optional)", then household-work, incarceration and "Chapter 11 bankruptcy" questions.
- Rental (`form-rental-income.component.ts:253-453`): "Residual interests in REMICs" is open even after answering No
  to the gate; its note says "Most people have none."
- Depreciable assets (`form-depreciation-asset.component.ts:168-366`): "Amortized costs" is outside the gate.
- Capital gain/loss: "Return of capital and liquidating distributions" and "Less common situations" are always open
  after Yes.
- Adoption (`form-adoption-expenses.component.html`): section "Married filing separately" with two questions that each
  begin "Only if married filing separately:" is shown to every filer (Child and dependent care hides the same kind of
  section with `isMfs`).
Why it hurts: the owner's rule is that a user must not see questions that are not relevant. A person with one bank
account and one Form 1099-INT scrolls past about 40 questions on Interest income.
Suggested direction: one closed "Less common situations" checklist per screen ("Tick any that apply"), each tick opening
its block; hide blocks the app can rule out (filing status, age, no K-1, no Form 1099-OID).
Shared by: 11 screens (17 components).

### IN-4 Two screens have no gate and are bundles of unrelated rare topics
Screen(s): `other-earned-income` (`form-other-earned-income.component.html:1-529`), `16-tax-*` Other tax items
(`form-line16-tax.component.ts:191-293`) | Kind: UX | Severity: High
What the user sees: Other earned income opens straight into "Disability pension before minimum retirement age", "Excess
retirement contributions returned", "Strike or lockout benefits", "Pay from a foreign employer with no Form W-2" - four
topics with nothing in common but the Form 1040 line they land on (1h). Two of them show empty states ("No Form 1099-R
looks like a disability pension.", "No Form 1099-R looks like a return of excess contributions."). Other tax items shows
8 section headers at once (code shows about 77 field definitions): "Paying back an education credit", "Farmland sold to a
farmer (Form 1062)", section 962, Form 8960 lines and "Line 13z - any other taxes".
Why it hurts: the screen names say nothing ("other"), so the user must open and read each to learn it does not apply.
Suggested direction: dissolve both. Disability pension and returned contributions belong with the Form 1099-R they come
from (Pension withdrawals); strike pay and foreign-employer pay are two tick-boxes on Employment. Other tax items becomes a
short checklist of plain situations, each leading to its own small block.
Shared by: 2 screens (3 sidebar entries each tab).

### IN-5 The same fact is asked on two screens
Screen(s): see list | Kind: UX / Trust | Severity: High
What the user sees:
1. Disability pension before retirement age: Other earned income ("Were you younger than the plan's minimum retirement age
   when these payments were made?") and Pension withdrawals ("Did any of your pension payments come from a disability plan
   before you reached your employer's minimum retirement age?" followed by "I confirm the disability pension payments
   before retirement age are already entered in my wages section").
2. Retired public safety officer insurance premiums: Other earned income ("Premiums paid directly from the pension in
   2026") and Pension withdrawals ("Total qualifying health, accident, or long-term care insurance premiums paid from
   your pension this year").
3. HSA and Archer MSA amounts: Income adjustments and the HSA / Archer MSA screens. The notes admit it: "When HSA is
   filled in, its Form 8889 ... figure is used instead of this amount."
4. Lived-in-your-home: twice on Medicaid waiver payments - per payer row ("Did this person live in your home with you?")
   and again under "About the program" ("Did the person cared for live in your home under the plan of care?").
5. "Are you self-employed (running a business or farm, not as an employee)?" on Other incomes, although Business income
   and Farm income each open with that very question.
6. Foreign-employer pay: Other earned income and Foreign income ("If they are also on Foreign income, they are counted
   once").
7. Combat pay: the Combat pay screen and Child and dependent care ("Your nontaxable combat pay to count for the credit
   only (Form W-2 box 12 code Q)").
8. Depreciation: typed on Business income / Farm income and figured on Depreciable assets ("Assets entered on
   Depreciable assets for this business replace the depreciation typed here").
9. Net unrealized appreciation of employer stock: Pension withdrawals, Capital gain/loss and Lump-sum distributions.
10. Wages while incarcerated: Employment and Other incomes (a warning there says "... is already on the Employment
    screen").
Why it hurts: the user cannot tell which answer counts, and several notes exist only to explain the overlap.
Suggested direction: one owner screen per fact; the other screen shows the answer as a read-only line with a link.
Shared by: 10 overlaps touching 14 screens.

### IN-6 Questions the app can already answer
Screen(s): Pension withdrawals, IRA income, Adoption, Social Security, Other earned income, Tips, 7 statement screens |
Kind: UX | Severity: Medium
What the user sees:
- Age from the date of birth: "Did you receive any pension or annuity payments before you turned 59 1/2?", "Your age when
  your first payment was due" (asked right after "Date your first pension payment was due"), Adoption "Born before 2009
  (18 or older at the end of 2026) AND unable to care for themselves?" directly under a typed "Year of birth".
- Filing status: Adoption's three "Only if married filing separately:" questions; Social Security handles this well
  ("comes from your answer on the Filing status screen").
- Statements on file ("bookkeeping" questions): "Did you get a Form SSA-1099?" then "Have you entered it under
  Statements?" (Social Security, Family Head copy only); "Have you entered at least one Form 1099-R for an IRA?" then
  "Have you entered every Form 1099-R you received for an IRA?"; "Did you receive a pension statement from any
  retirement plan that is not an IRA?"; "Have you entered every Form 1099-DIV you received?"; the same on Interest,
  Capital gain/loss and Other incomes. 7 screens.
- "Does this amount look correct?" Yes/No under every statement total on Dividend income and Interest income, and on
  Employment (incarceration wages) and Adoption (Form W-2 code T): 4 screens. A "No" only tells the user to go and fix
  the statement.
- Tips: "Allocated tips (W-2 box 8)", "Social security wages (W-2 box 3)", "Social security tips (W-2 box 7)" are
  editable boxes filled from the Form W-2 (the checklist says show, don't copy).
- Other earned income: "Whose Form 1099-R is this?".
Why it hurts: each is a click and a moment of doubt ("did I?"); the confirmation radios add up to 8 extra answers on an
Interest screen with statements.
Suggested direction: drop "did you get / have you entered" in favour of one closing line ("2 Forms 1099-INT are entered.
Anything missing? Add a statement"); remove "look correct?" radios (the linked rows already let the user open the
statement); work out ages.
Shared by: about 12 screens.

### IN-7 Screens that could be merged, split or hidden
Screen(s): see list | Kind: UX | Severity: Medium
- Merge: Other earned income -> Employment and Pension (IN-4). Farm rental -> a property type on Rental & royalty.
  Combat pay -> a card on Employment (it has one radio and is empty unless a Form W-2 shows code Q). Lump-sum
  distributions -> a follow-up inside Pension withdrawals when a Form 1099-R shows code A (the screen already detects it).
  HSA / Archer MSA amounts out of Income adjustments.
- Split: Capital gain/loss (keep stock, fund and home sales; move "Futures and other section 1256 contracts, straddles
  (Form 6781)" and Qualified Opportunity Fund rows behind a rare-case entry). Other tax items (IN-4). Pension
  withdrawals: the after-tax-contribution arithmetic (three blocks) into its own step.
- Hide unless triggered: Low-income housing credit recapture, Mortgage subsidy recapture, Tax treaty positions, Farm
  income averaging, Self-employment tax options, Depreciable assets, Business property sales, Like-kind exchanges,
  Business casualties, Installment sales, Income earned in a US territory - 11 screens that today sit in every user's
  list.
Shared by: about 18 screens.

---

## C. Hierarchy

### IN-8 Heading levels mean different things on different screens
Screen(s): all | Kind: UI / Consistency | Severity: Medium
What the user sees (from the markup):
- The first section repeats the screen title on about 18 components (H3 "Farm income (Ali)" then section "Farm income";
  same on Business income, Rental, Dividend, Interest, Social Security, Installment sales, Like-kind, Depreciable
  assets, Household employees, Pension, Income adjustments ...).
- The first section is titled "Screening" on Medicaid waiver payments (both copies) and Child and dependent care - a
  program word.
- Uncollected Social Security prints the gate **question as the section heading** (`<h4>`), with a 120-word bullet list
  under it, and replaces the block with "You answered No ... [Change my answer]" afterwards. No other screen does this.
- Tips: the gate question sits outside any section, with no heading and no Clear.
- Sub-topics are plain bold text, not headings, on Employment ("Household employee wages without a Form W-2",
  "Incarceration wages"), Tips ("Other tip details", "Any of these less common situations apply?") and Other earned
  income ("Insurance premiums paid from the pension - retired public safety officer"). Employment therefore has 19
  questions in 2 real sections.
- H5 is a sub-section title on some screens (Business income "Income", "Expenses") and the title of a repeated row card
  on others (Capital gain/loss "Sale 1", Foreign income "Trip 1", Archer MSA); H6 is the row-card title on Business
  income, Farm income, Other tax items, Depreciable assets, Dividend income. Adoption uses H5 and H6 for a "Counts toward
  the credit / Does NOT count" explainer.
- Sections with one question: Chapter 11 bankruptcy (Employment), "Federal income tax withheld" and "Contributions paid
  late" (Household employees), "Itemized deductions" and "Support" (Kiddie income), "Multiple exceptions" (IRA), each of
  Pension's "Rollovers", "Disability payments before retirement age", "Confirm your wages entry".
- Pension withdrawals is 17 sections for 75 questions (a wizard converted step-for-step); Employment is 2 sections for 19.
Why it hurts: the user cannot learn one visual grammar; a screen reader gets a different outline per screen.
Suggested direction: fix three levels - Section (card with title + Clear), Group (small caps sub-title inside a card),
Item card (one repeated entry, title = its name, with Clear / Remove). Never use a heading for a question; never title a
section "Screening" or with the screen's own name ("Do you have any?" is enough as the first card).
Shared by: all 51 components; the specific deviations above cover about 30.

### IN-9 Up to five levels of nesting inside one entry
Screen(s): Business income, Farm income, Like-kind exchanges, Adoption, Depreciable assets, Business property sales |
Kind: UX | Severity: Medium
What the user sees: Business income: business card -> group ("Expenses") -> vehicle card -> conditional question ->
follow-up. Like-kind: exchange -> group -> "Does any of these apply?" -> "Exchange groups - optional" -> group row.
`*ngIf` depth reaches 5 on six screens (CSV column `deepest_nesting_ngif`).
Why it hurts: cards inside cards inside cards lose the user's place, and each level has its own Clear / Remove pair.
Suggested direction: an entry (a business, a property) opens as its own page or drawer with tabs or steps (About, Income,
Expenses, Vehicles, Home office) instead of one long nested card.
Shared by: 6 screens.

---

## D. Flow and order

### IN-10 Rare or blocking questions come before common ones
Screen(s): Interest, Employment, Kiddie income, IRA, Pension, Depreciable assets, Other incomes | Kind: UX |
Severity: Medium
What the user sees:
- Interest income's first question is "Are you reporting interest earned in a business or self-employment activity?";
  the real gate ("Did you have any interest income in 2026?") only appears after it is not Yes.
- Employment: wage question -> missing-W-2 question -> the deferred-compensation amount (IN-3) -> household work.
- Kiddie income opens with "Was at least one of <child>'s parents alive at the end of 2026?", then a "Foreign accounts
  and trusts" section, then the support question that actually decides most cases.
- IRA income: after the statements block the first four questions are rollover, gift to charity, HSA funding and "Does
  your return require any other special IRA notation?" - the plain case (took money out, it is all taxable) has no
  question at all and must wade through all four.
- Pension: two statement questions and a disability question before anything about the payments.
- Depreciable assets: "Elect to group the assets placed in service in 2026 into general asset accounts?" and "Your share
  of the section 179 limit (%)" are asked before the first asset.
- Other incomes: statements, then self-employment and "Do you own part of a corporation organized outside the U.S.?",
  then the common items.
Suggested direction: order every screen as - what we already have (statements) -> the common amounts -> yes/no for each
less common situation -> rare. Routing questions ("is this really business income?") become a one-line pointer note.
Shared by: 7 screens.

### IN-11 The user is sent away to make the screen work
Screen(s): Combat pay, Lump-sum distributions, Employment, Other earned income, Other incomes, Depreciable assets,
Farm income averaging, Self-employment tax options | Kind: UX | Severity: Medium
What the user sees: Combat pay with no code Q on file: "No nontaxable combat pay was found ... check that it is entered
in box 12 with code Q on the Form W-2, then come back to this screen." Lump-sum: "No Form 1099-R ... is entered with your
SSN. Enter it on Form 1099-R first." Employment: "Before continuing this form, add a Form 4852 (Substitute for Form W-2)
for each missing W-2, then come back here." Other incomes (Form 1099-G box 8): "Add the business on Business income or the
farm on Farm income first." Farm income averaging: "enter the farms on Farm income (Schedule F) first."
What is good: every such note is a `<form-link>` that saves the screen and offers "Back to ..." (195 links in these
templates).
Why it hurts: the order of work is discovered by hitting a wall. In today's list order (IN-1) Statements comes first,
but nothing tells the user that Farm income must precede Farm income averaging or Business income must precede
Depreciable assets.
Suggested direction: order the list by dependency, and do not list a screen until what it needs exists (or show it
disabled with one line saying what to enter first).
Shared by: 8 screens.

### IN-12 Dead ends and "the return will not compute" warnings inside the form
Screen(s): Medicaid waiver (5 notes per copy), Tips (2), Uncollected Social Security (1), Interest (1) | Kind: Language
/ Trust | Severity: Medium
What the user sees: "You can save this form without it, but the return will not compute until the EIN is provided - the
IRS rejects e-filed returns with blank EINs on Form 4137."; "This combination will block the return from computing."
followed by "Do ONE of the following:" and four options; Medicaid: "The return will be blocked when computed if any of
them are in Form W-2 box 1, or if you choose to count them as earned income."
Why it hurts: "compute" is our word, and the threat arrives as a paragraph in the middle of a row. Medicaid's "Self-
employment check" Yes answer stops the whole screen with a paragraph about "Part V, Other Expenses, written as 'Notice
2014-7'".
Suggested direction: one short line at the field ("Needed before we can finish your return") and the full list in the
save message / a to-do list.
Shared by: 4 screens (7 components), 15 notes.

---

## E. Field level

### IN-13 Labels written in tax-code language - the 30 worst, with a rewrite
Screen(s): see table | Kind: Language | Severity: High
Quoted from the templates and field lists. Rewrites are suggestions for tone, not checked against the IRS text.

| # | Screen | Label today | Plain rewrite |
|---|---|---|---|
| 1 | Employment | "Pay from a nonqualified deferred compensation plan or nongovernmental section 457 plan included in Form W-2 (Wage and Tax Statement) box 1 when box 11 is blank (optional)" | "Deferred pay from an earlier year that your employer included in your wages (rare - your employer can tell you)" |
| 2 | Employment | "How the income and withholding on Forms W-2 (Wage and Tax Statement) and Forms 1099 (information returns such as 1099-NEC) were allocated (for the attached statement)" | "Explain how you split your income and tax withheld between yourself and the bankruptcy estate" |
| 3 | Lump-sum | "Do you want to use Form 4972 (Tax on Lump-Sum Distributions) for a lump-sum distribution from a retirement plan?" | "Did you get your whole retirement plan balance in one payment, for someone born before January 2, 1936?" |
| 4 | Lump-sum | "1. Was this a distribution of a plan participant's entire balance from all of an employer's qualified plans of one kind (pension, profit-sharing or stock bonus)?" | "Was this the person's whole balance in all of that employer's plans of the same kind?" |
| 5 | Pension | "Has your tax professional or a specific IRS instruction told you to add a special note next to your pension income?" | Remove from the main flow; offer under rare cases as "Add a note the IRS asked for" |
| 6 | Pension | "Exception number (01-24, or 99 if more than one) or a brief reason" | A pick list: "Why doesn't the 10% extra tax apply?" with the reasons in words |
| 7 | Pension | "Pre-computed tax-free ratio (optional)" | "Tax-free percentage, if the plan gave you one" |
| 8 | Pension | "Was you a public-safety employee or private-sector firefighter?" | "Were you a public-safety employee or a private-sector firefighter?" (grammar) |
| 9 | Pension | "I confirm the disability pension payments before retirement age are already entered in my wages section" | Remove (IN-5); the app knows |
| 10 | IRA | "Does your return require any other special IRA notation?" | Remove from the main flow (as 5) |
| 11 | IRA | "Do more than one of the IRA exceptions (rollover, charitable gift, HSA transfer, or basis) apply on this return?" | Work it out from the answers above |
| 12 | IRA | "Is the only combination the IRA basis situation plus exactly one other exception?" | Work it out |
| 13 | IRA | "Total nondeductible IRA contributions carried over from all prior years (your IRA basis)" | "Money you put into traditional IRAs in earlier years and did not deduct" |
| 14 | IRA | "Repayments made this year of this year's distributions treated as rollovers (optional)" | "Money you took out this year and put back within 60 days" |
| 15 | Interest | "Did you buy an original issue discount bond for more than its adjusted issue price, and are you reducing the OID by the premium?" | "Did you pay extra for a discount bond, and want that extra taken off its interest?" |
| 16 | Interest | "Have you chosen to report bond market discount as interest each year, instead of when the bond is sold?" | Keep, under rare cases, with "Most people: No" as the default text |
| 17 | Dividend | "Schedule K-1 dividends from PTEP (Schedule K-3, Part V)" | "Dividends on a Schedule K-1 that were already taxed in an earlier year" |
| 18 | Dividend | "Dividends from a surrogate foreign corporation (inversion)" | "Dividends from a U.S. company that moved abroad (the payer will have told you)" |
| 19 | Medicaid | "Qualified Medicaid waiver payments" with placeholder "Qualified amount under Notice 2014-7" | "Payments for caring for someone who lives in your home (not taxed)" |
| 20 | Medicaid | "Source type *" | "Which form did this payer send you?" |
| 21 | Uncollected | "Reason code *" (A, C, G, H) | "Why do you count as an employee?" with the four reasons in words |
| 22 | Business income | "Net section 481(a) adjustment on Form 3115 (negative if it lowers income)" | "Adjustment from changing your accounting method" (rare cases) |
| 23 | Business income | "Is all of your investment in this business at risk?" | "Could you lose all the money you put into this business? (Yes for most owners)" |
| 24 | Depreciable assets | "Convention" | "When in the year did you start using it?" or work it out from the date |
| 25 | Depreciable assets | "Section 179 expense elected" | "Amount to deduct in full this year instead of over time" |
| 26 | Like-kind | "Depreciation on section 1245 parts - optional" | "Depreciation on equipment and fixtures included in the property (optional)" |
| 27 | Installment sales | "Other recapture (sections 1252, 1254, 1255, or left from a sale before June 7, 1984) - rare" | Hide behind a rare-case tick |
| 28 | Mortgage subsidy | "Did you pay part of the gain to a QSML government lender (a qualifying subordinate mortgage loan or grant)?" | "Did you share part of your gain with a government lender that gave you a second loan or grant?" |
| 29 | Tax treaty | "Internal Revenue Code provision(s) overruled or modified (line 2)" | "Which U.S. tax rule does the treaty change?" |
| 30 | Self-employment tax options | "Do any special self-employment tax situations apply to you?" | A tick list of the situations in words (minister, church employee, optional method, ...) |

More of the same kind, not rewritten: "Adjusted qualifying income (line 16)", "Federally subsidized amount (line 19)",
"Unused accelerated amount, if any (line 9)", "Did the decrease put the qualified basis below the minimum set-aside (the
20-50, 40-60 or average income test)?", "Limitation on benefits provision(s) relied on, if any (line 4)", "A - mixed
straddle election", "Dealer in section 1256 contracts?", "CCC loans reported under election", "Amount (263A as
negative)", "Short-term cost or other basis (box 1e)", "Basic 457(b) limit not used in earlier years", "Amount at risk
(Form 6198)", "Passive loss from this business not allowed in 2025 (Form 8582)".
Shared by: about 25 of the 35 distinct screens have at least one such label.

### IN-14 Gate questions of 30 to 45 words
Screen(s): Capital gain/loss, Installment sales, Archer MSA / LTC, Like-kind exchanges, Income adjustments, Child and
dependent care, Adoption, Uncollected Social Security | Kind: Language | Severity: Medium
What the user sees: "Did you sell investments or other property, get capital gain distributions, have a capital loss
carried over, or still hold a Qualified Opportunity Fund investment made in 2018-2025, in 2026?"; "Did you have an Archer
MSA or Medicare Advantage MSA with money going in or out in 2026, or get long-term care or accelerated death benefits paid
by the day or period?"; "Did you trade business or investment real property for other real property (a section 1031
exchange) in 2026, or with a related party in 2024 or 2025?".
Why it hurts: a Yes/No that needs three readings; the rare tail (Qualified Opportunity Fund, related party) decides the
length.
Suggested direction: a tick list ("Tick what happened in 2026") - each line short; ticking any one opens the screen.
Good models already in the code: "Did you run a farm in 2026?", "Did you earn pay for work done in a foreign country in
2026?", "Did you pay a household employee in 2026?".
Shared by: 8 screens.

### IN-15 Money, percent, count and year boxes are built four different ways
Screen(s): all | Kind: UI / Consistency | Severity: Medium
What the user sees (from the attributes):
- Money: `mode="decimal"` with placeholder "0.00" on most screens; `mode="currency" currency="USD"` (shows a $ sign) on
  Adoption (10 boxes), Pension (5), Medicaid (4), Other earned income (1), Uncollected Social Security (1) - 8
  components. So the same amount shows "$1,200.00" on one screen and "1,200.00" on the next.
- Placeholders: "0.00" (dominant); instructions as placeholders on Tips ("Enter total cash/charge tips", "Enter tips
  reported", "Enter W-2 box 3") and Medicaid ("Qualified amount under Notice 2014-7", "Leave blank if none"); examples
  with a dollar sign on Uncollected ("e.g., $12,500.00") and Other earned income ("e.g., $2,400"); none on Child's
  interest and dividends.
- Years typed in a number box: Social Security "Year the payment is for", Pension "Year you left the employer that
  maintains this plan", Adoption "Year of birth" (text, "YYYY") and "Year the adoption became final" (native number).
- Percent: a number box with "%" only in the label ("Interest rate charged (%), 0 if none", "State experience rate (%),
  if one was given", "Your share of the section 179 limit (%)" with placeholder "50%").
- Unit missing from the label: "Amount", "Wages *", "Cost or basis", "Period (months)" is the only one that states it.
Suggested direction: one money component (always with the $ prefix or never), one percent, one whole-number, one year
select; placeholders never carry instructions.
Shared by: 8 components deviate on currency mode; about 10 on placeholders.

### IN-16 Two kinds of date field
Screen(s): Employment (1 field, both copies), Interest (2), IRA (5), Pension (7) | Kind: UI / Consistency | Severity:
Medium
What the user sees: 30 native browser date inputs (`type="date"`) in 8 components - "Date the chapter 11 case began",
"Date the loan was made", "Date you received the money that was rolled over", "Date your first pension payment was due",
"The survivor's date of birth" ... - against the shared `<app-date-input>` in 23 components (39 uses).
Why it hurts: different look, different typing behaviour, and the survivor's date of birth gets no show/hide eye
(checklist item 14).
Suggested direction: the shared date control everywhere.
Shared by: 8 components.

### IN-17 Control choice
Screen(s): several | Kind: UX | Severity: Low
- Check-boxes that hide a Yes/No with consequences: Pension "Less common situations" (three long check-box sentences:
  "Health insurance premiums paid from my pension - I am a retired public safety officer ..."), Interest "Foreign
  accounts and trusts" ("Check all that apply" for two legal questions that Kiddie income asks as Yes/No), Tips
  ("I received tips from a government employer subject only to Medicare tax (1.45%)").
- A radio labelled with a sentence instead of a question: Pension "I confirm ..." and IRA "I have prepared the statement
  explaining the recharacterization / returned contribution to attach to my return".
- Selects for 2-5 options where radios are used elsewhere: Household employees "Family member?", Medicaid "Source type",
  Social Security "Whose benefits" / "That year's filing status" (the same screen uses 5 radios for "Filing status on the
  2025 return").
- Free text where a pick list exists: Pension / IRA exception number; Interest "Country or countries where the foreign
  accounts are" (Foreign income uses a country select).
- Addresses as one box: "Address of the home (line 1)" placeholder "Street, city, state, ZIP", "Provider address",
  "Buyer's address" (a textarea), "Employer's address", "Payor's address".
Shared by: about 10 screens.

### IN-18 Required marks without a system
Screen(s): all | Kind: UI | Severity: Low
What the user sees: a trailing " *" on the gate question only on the 19 shared-file screens (Farm income, Rental ...);
stars on row fields on the hand-built screens (Tips "Employer name *", Child care "First name *", "Social security
number *"); a star that appears only when a rule applies (Tips EIN, Medicaid "Qualified amount included in W-2 box 1");
no star anywhere on about 13 components. I found no legend explaining the star in these templates. Inline errors
("Select Yes or No.", "Enter the first name.") exist on about 20 components and almost nowhere on the list-driven ones. Since Save is
always allowed (save partial), the star's meaning is unclear.
Suggested direction: drop stars; show "Still to answer" in one place after Save (the shared bar already supports it).
Shared by: all.

### IN-19 What comes from statements is shown in five different ways
Screen(s): see list | Kind: Consistency | Severity: Medium
What the user sees:
1. Italic blue line "We answered Yes because a Form SSA-1099 ... is entered" (`auto-answer-note`, 57 uses in 28
   components) - the house pattern.
2. A linked list of statements under the gate (Business income, Farm income, HSA, Archer MSA, Other incomes, Capital
   gain/loss, Social Security, Farm rental, Child's interest and dividends).
3. Header pills "Forms W-2 (Wage and Tax Statement) on file: 2" (Employment, Tips, Medicaid, Uncollected, Other earned
   income, Child care - plus "Forms 1099-R on file" and "Forms 1099-MISC on file" on Other earned income).
4. A "picker" panel with "Bring into form" buttons (Tips "Available Forms W-2", Medicaid "Available statements", Child
   care "These dependents are on the return"), versus "Use this Form W-2" (Foreign income), "Use this Form 1099-S"
   (Business property sales), "Fill from your Forms 1099-DIV" (Capital gain/loss), "Fill from a Form 1099-NEC or
   1099-MISC" as a select (Uncollected).
5. Grey summary tables / running totals: IRA ("imported-summary"), Interest ("Estimated taxable interest ... Progress 3
   of 7 sections"), Pension, Medicaid ("Totals across all payers so far"), Uncollected ("What this adds to the return"),
   Adoption (estimate banner), Other earned income (header total). Seven screens show a running result; 28 show none.
Why it hurts: the user must relearn where "what you already told us" lives on each screen; "Bring into form" and
"picker" are program words.
Suggested direction: one "From your statements" card at the top of every screen (rows with links, one "Add a statement"
button, one "Use" action per row) and one optional "So far" total in the same place on every screen.
Shared by: all screens that read statements (about 25).

---

## F. Language

### IN-20 Notes that are paragraphs
Screen(s): IRA (18 / 17 notes of 40+ words in the two copies), Pension (14 / 6), Medicaid (14 / 13), Employment (9 / 9),
Adoption (5), Interest (5 / 3), Other earned income (5), Uncollected (5 / 5), Dividend (3), Child care (3), Tips (3),
Territory (3) | Kind: Language | Severity: Medium
What the user sees (two examples):
- Installment sales, under the gate (about 90 words): "One sale each below. Business or rental property is reported on
  Form 4797 (the depreciation is recaptured there); investment or personal property on Schedule D. A sale entered here
  with no gain isn't filed on Form 6252 - it is reported in full on Form 8949 or Form 4797 automatically. A sale reported
  in full in the year of the sale, or publicly traded stock, goes on Capital gain/loss (investments) or Business property
  sales instead."
- Rental (about 70 words): "In the first year the election is made, attach a statement to the original return declaring
  that you are a qualifying taxpayer for the year and are making the election under section 469(c)(7)(A). It applies to
  that year and all later years. ..."
Totals: 161 notes of 40 words or more; 37,855 on-screen words across the 51 components; IRA alone about 3,100 words,
Pension 3,260, Medicaid 1,540, Interest 1,530, Adoption 1,500.
Why it hurts: the checklist already says explanations belong behind the help icon; these screens have both (822 help
icons) so the user reads the rule twice or not at all.
Suggested direction: a note is at most two lines and only says what the user must do or what we did for them; everything
else moves to help.
Shared by: 12 screens above the threshold of 3 long notes.

### IN-21 Form numbers, line numbers and program words in on-screen text
Screen(s): all | Kind: Language | Severity: Medium
What the user sees: 622 mentions of "Form NNNN" / "Schedule X" in the 51 templates (IRA 39, Interest 38, Dividend 32,
Employment 32, Child care 32), not counting labels built in code. Line numbers in labels: "Holding period percentage
(line 20)", "Treaty country (line 1a)", "Short-term loss carried over (worksheet line 8)", "2025 Form 2441, line 3",
"Excess contributions for 2026 ... (line 57)". Section titles that are form names: "Form 4972", "Form 8814 election",
"Line 13z - any other taxes", "Section 1043 sale (Part IV)", "Section 179 and bonus", "Line 2 Worksheet". Button: "Show
less common amounts (Forms 2555, 8853, 8889, 5471, 8992, 461; 529, Coverdell and ABLE accounts)". The house rule to
spell out the title makes it heavier: "Form 1099-R (Distributions From Pensions, Annuities, Retirement or Profit-Sharing
Plans, IRAs, Insurance Contracts, etc.)" appears in full inside running sentences on Lump-sum and Other earned income.
Program words shown to users: "Screening", "Bring into form", "picker" ("Amounts brought in from the picker default to
..."), "Source type", "Reason code", "notation", "annotation", "write-in", "exempt portion", "Note to self ... Free-text
scratchpad", "Step i:", "(guidance only)", "matched by name", "Progress 3 of 7 sections", "Heads up:", "Good to know:".
Suggested direction: name the paper the user holds ("your pension statement (Form 1099-R)") once per screen; no line
numbers in labels except where the user copies a figure from last year's return; a banned-words list for reviews.
Shared by: all 51 components.

### IN-22 The dependent's Employment screen speaks to "you"
Screen(s): `employment-dependent` (`form-employment-taxpayer.component.ts:81-555`) | Kind: Language | Severity: High
What the user sees: the title is "Employment income (<dependent's name>)", but the template has no person-aware wording
at all (0 uses of the `who` helper): the section is "Your wages" and the questions read "Did you receive any wages
(including household employee wages) during the tax year?", "Are you missing one or more Forms W-2 ...?", "Did the person
paying you control what you did and how you did it?", "Is this employer your spouse, your parent (you were under 21) or
your child ...".
Why it hurts: a parent on the child's tab is asked about their own wages; the answer feeds the child's return. The same
file is the Family Head screen, so the wording is right there. (Tips, Medicaid waiver and Uncollected Social Security,
which are also shared with the dependent tab, do use the helper.) Also "during the tax year" instead of the year, against
the checklist.
Suggested direction: word it from who the screen is about, as the other three shared screens do.
Shared by: 1 screen (the spouse copy is a separate file and is worded for the spouse).

### IN-23 Taxpayer and spouse copies have drifted apart
Screen(s): the 16 screens kept as two files | Kind: Consistency | Severity: Medium
What the user sees: differences beyond "you" / "your spouse" (changed template lines between the two files: Pension
2,023, IRA 1,794, Medicaid 667, Social Security 581, Interest 251, Employment 135, Tips 50):
- Social Security: the Family Head copy asks "Did you get a Form SSA-1099?" / "Have you entered it under Statements?"
  (and the same for Form RRB-1099); the spouse copy has neither, and has 8 sections against 5.
- Pension gate: "... during 2026?" (Family Head) vs "... this year?" (spouse); the disability question says "minimum
  retirement age" on one and "normal retirement age" on the other; 14 long notes vs 6.
- Employment: section "Your wages" vs "Spouse wages".
- Medicaid: "(leave blank if the Form W-2 doesn't show this code)" vs "(... the W-2 ...)".
- Interest: the spouse copy has no "Savings bond interest used for education" block (may be intended - one per return -
  but nothing on the spouse screen says where it went).
- Spouse copies of Employment and Medicaid disable every field with `canEdit`; the Family Head copies have no such state.
Why it hurts: a couple filling both tabs sees two different products; every wording fix has to be made twice and half
are missed. The 19 screens that are one file with a `person` / `ownerDisplayName` input do not have this problem.
Suggested direction: one component per screen, person passed in (already the pattern for 19 screens).
Shared by: 16 screens (32 components).

---

## G. UI from code

### IN-24 Two generations of screens that look and behave differently
Screen(s): all | Kind: UI / Consistency | Severity: High
What the code shows:
- **Hand-built generation** (16 components: Adoption, Child care, Employment x2, Tips x2, Medicaid x2, Uncollected x2,
  Interest x2, IRA x2, Pension x2, Other earned income): 226 to 456 lines of local CSS each, their own boxes and colours:
  header pills, running-total bars, "attribution" banners, picker panels, empty-state boxes, advisory / warning / info
  note classes, accordion firms (Uncollected), collapsible child cards with summary lines and "section-badge" ticks
  (Adoption), a validation banner and post-save guidance (Adoption), an error summary list (Medicaid, Other earned income).
- **List-driven generation** (30 components): 11 to 31 lines of local CSS, three note styles (`auto-answer-note`,
  `pointer-note`, `warning-note` / `field-warning`), white row cards, plain "toolbar-button" Add buttons.
- In between: Dividend (99 lines), Combat pay (132).
- Add buttons: PrimeNG `pButton` with a label in 12 components (Child care 7, Tips 4, IRA 4, Medicaid 3, Interest 2,
  Other earned income 2, Pension 1) vs a plain `<button class="toolbar-button">` in 31. Remove inside a row is a PrimeNG
  button on IRA and Other earned income and a red pill elsewhere.
- Duplicate Add buttons: Tips ("Add another employer" under the list and "Add employer" at the bottom), Child care ("Add
  another person" / "Add person", "Add another provider" / "Add provider"), Medicaid ("Add a payer" / "Add another
  payer").
- Inline `style="..."` attributes: Adoption 10, Child care 4, Other earned income 4, IRA 3, Tips 1.
Why it hurts: the owner's rule is one design; here the commonest screens (Employment, Interest, IRA, Pension) are the
ones that differ most from the rest.
Suggested direction: rebuild the 16 on the shared section / group / item-card parts and delete their local CSS; decide
once whether a screen has a "so far" total (IN-19).
Shared by: 16 components deviate from the dominant (30-component) pattern.

### IN-25 No design tokens: colours, spacing and repeated rules are copied per component
Screen(s): all 51 | Kind: UI | Severity: Medium
What the code shows: 0 CSS variables in 49 of 51 local style blocks (2 use one); 2 to 43 distinct hard-coded hex
colours per component; 24 distinct background colours across the set (white 76 uses, slate-50 `#f8fafc` 46, amber
`#fffbeb` 29, red `#fef2f2` 29, blue `#eff6ff` 26, orange `#fff7ed` 18, two greens 29, plus cyan, sky, indigo, pink,
violet tints). The list-driven screens each paste the same rules (`.radio-group`, `.radio-option`, `.section-remove`,
`.toolbar-button`, `.pointer-note`, `.auto-answer-note`, `.warning-note`; `.row { margin-bottom: 0.75rem; }` appears 25
times word for word) although a comment says "the section, field, label and input look comes from the shared .form-view
styles". Row cards exist in two specs (radius 0.75rem / padding 0.9rem 1rem in 14 components; radius 0.5rem / padding
0.75rem in 3).
Why it hurts: a brand or spacing change (the owner says brand and colours may change) means editing 51 files; tints
multiply (amber, orange and yellow all mean "warning").
Suggested direction: move the shared rules to `styles.scss`, define tokens (surface, border, note-info, note-warn,
note-error, gap-question, gap-section), allow no hex in component styles.
Shared by: 51 components.

### IN-26 Grid and widths
Screen(s): list-driven screens and the hand-built ones | Kind: UI | Severity: Low (from code, not seen live)
What the code shows: fields sit in `.row` grids; the list-driven screens use a 3-column `prop-row` so every field gets
the same width - a ZIP, a percentage and "Explain the position and the facts it is based on" start equal unless marked
`wide` / `span2` (used 8 and 7 times in all). The hand-built screens use `class="row"` / `col` pairs (2 columns, 248
`col` uses) and Pension / IRA a `field-grid`. Long labels (IN-13, IN-14) wrap to 3-4 lines in a third-width column at
1366 px, pushing their input out of line with its neighbours. Tinted "grey box" panels are used as visual grouping on
the hand-built screens (IRA summary, Medicaid picker, Uncollected preview) and white cards on the rest.
Suggested direction: one-column question flow for Yes/No and long labels; two or three columns only for short, related
amounts; width by expected content (ZIP 5 characters, EIN 10, money 12, name 30).
Shared by: all; needs a live check at the three target sizes.

### IN-27 "Less common" content is hidden five different ways
Screen(s): IRA, Child care, Adoption, Other incomes, Interest, Combat pay, Capital gain/loss, Dividend, Pension |
Kind: Consistency | Severity: Medium
What the user sees: a text toggle button (IRA, one switch that reveals fields scattered through three sections);
"More than three people" / "Less common situations" arrow toggles (Child care, three of them; Adoption); a button
"Show less common amounts (Forms 2555, ...)" (Other incomes); a browser `<details>` disclosure ("Interest from these
bonds reported in earlier years? (most people skip this)" on Interest; the glossary on Combat pay); an always-open
section titled "Less common situations" (Capital gain/loss); always-open sections with "Rarely needed" in the note
(Dividend); and a check-box list that reveals later sections (Pension).
Suggested direction: one component - a closed "Less common situations" card listing the situations as ticks (IN-3).
Shared by: 9 screens.

---

## H. Actions

### IN-28 Bottom bar is uniform; row actions are not
Screen(s): all | Kind: Consistency | Severity: Low
What is good: all 51 components end with the shared `<form-actions [showReset]="true">` bar; none has its own Save.
Every `<section>` has a Clear in its header (269 section-clear uses).
Deviations:
- Remove without Clear on repeated rows: Employment household employer, Interest seller-financed buyer, Foreign income
  trip, Pension "pension" stream, Other earned income foreign employer, IRA inherited-IRA and Roth-conversion rows,
  Low-income housing worksheet year, Like-kind "Remove group". Elsewhere rows have both.
- Empty lists: "No employers added yet:" + button (Tips), "No firms added yet. Use the "Add firm" button below to add a
  firm." (Uncollected), "No people added yet. Pick from the list above (if any), or add one manually:" (Child care), and
  nothing at all on the list-driven screens (a Yes shows only "Add a business").
- Uncollected Social Security wires the bar differently (`[submit]="false" (save)="onSubmit()"`); three components pass
  `[formId]` to the bar and 48 do not (effect not checked).
- Whether Remove asks for confirmation was not checked (it is in component code, not the template).
- Add-button wording: "Add employer" / "Add an employer" / "Add another employer" / "Add a household employee" / "Add
  firm" / "Add a payer".
Suggested direction: one item-card component: title, Clear, Remove (with confirm), and "Add a <thing>" / "Add another
<thing>" in one fixed place with an empty-state line.
Shared by: 9 screens deviate on Clear / Remove; 4 on empty states.

---

## I. Per-screen mini-reviews

Counts are from `data/incomes_screens.csv` (Family Head copy). "Fields" for list-driven screens is the approximate number
of field definitions in code.

**Employment** (`form-employment-taxpayer.component.ts:81-555`; spouse file; dependent reuses the Family Head file)
- 19 questions in 2 sections, 1 always visible; auto-answers Yes from Forms W-2 - good.
- Dependent tab is worded "you" (IN-22).
- Third item on screen is the deferred-compensation amount (IN-3); household work, incarceration and bankruptcy follow
  for every wage earner - four rare topics, none behind a "less common" door.
- Three different long notes for "no Form W-2 yet", depending on Form 1099-NEC counts; each names 2-3 forms.
- Error text exposes routing: "Please answer this question - required to determine whether wages route through line 1a
  or 1b."
- Native date input; only 2 real sections; Remove-only rows.

**Tips** (`form-tip-income-taxpayer.component.ts:84-502`)
- Gate outside any section (no heading, no Clear).
- 18 fields per employer; W-2 boxes shown as editable copies (IN-6).
- Placeholders are instructions (IN-15); two Add buttons.
- "Describe your records (optional)" textarea "not filed with your return" - a field the return does not use.
- Good: "Pre-filled from Form W-2: <employer>. ... correct the W-2" with a link to that statement.

**Medicaid waiver payments** (`form-medicaid-waiver-taxpayer.component.ts:105-672`)
- About 1,540 words, 14 long notes; sections "Screening", "Self-employment check", "About the program", "Federal
  per-person cap", "Earned-income election" - titles describe our logic, not the user's situation.
- "Notice 2014-7" appears in a placeholder, in option text and in six notes.
- Lived-in-your-home asked twice (IN-5); "Note to self (optional)" field with the hint "Free-text scratchpad".
- Five "will not compute" notes (IN-12).
- "Federal per-person cap" explains the 10 / 5 limit before asking "Did you care for more than one person?" - ask first.

**Uncollected Social Security** (`form-uncollected-ss-medicare-taxpayer.component.ts:77-443`)
- Own pattern: question as heading, block replaced by "You answered No ..." (IN-8); accordion firms once there are 3.
- "Reason code" select with letters A, C, G, H and conditional notes of up to 100 words per code.
- Good idea, heavy execution: "What this adds to the return" preview with a line-by-line Form 8919 breakdown.
- Sidebar name "Uncollected Social Security" will not mean anything to the person it is for ("paid as a contractor but
  really an employee" would).

**Combat pay** (`form-combat-pay-taxpayer.component.ts:32-140`)
- One radio; about 430 words around it; four H4 headings in one section.
- Empty for everyone without code Q, yet always in the list (IN-7).
- Good: figures the return both ways and warns when the choice differs ("Heads up: the comparison above recommended ...").

**Child and dependent care** (`form-childcare-expenses.component.html:1-969`)
- 53+ questions, 2 always visible; a credit screen living under Incomes.
- "Screening" section title; three separate reveal toggles; duplicate Add buttons.
- Dependents on the return can be picked ("Add as person you cared for") - good - but name and SSN boxes are then
  editable copies.
- Less common block asks 7 figures from last year's Form 2441 by line number, twice on a joint return.
- "Is this person over age 12 AND unable to care for themselves ...? For a child under 13, answer No" - the age is known
  for a picked dependent.

**Adoption expenses** (`form-adoption-expenses.component.html:1-980`)
- The most custom screen: 456 lines of CSS, section "done" badges, collapsible children, estimate banner, "recompute"
  badge, validation banner, post-save guidance - none of which exist elsewhere.
- MFS questions shown to all (IN-3); "Born before 2009 ... AND ..." after a typed year of birth (IN-6).
- Money boxes in currency mode (IN-15); 10 inline styles.
- A credit screen under Incomes.

**Other earned income** (`form-other-earned-income.component.html:1-529`)
- No gate; four unrelated topics (IN-4); two open with empty states.
- Shows three "on file" pills and a running total in the header.
- Box 7 code legend printed inline as seven fragments ("3 disability, 1 early distribution, ...").
- "Retirement-plan limits (optional)" appears only when the Forms W-2 show the codes - a good, statement-driven gate.

**Interest income** (`form-interest-income-taxpayer.component.ts:158-1062`; spouse file 702 lines)
- 56 questions (43 on the spouse copy), 1 always visible; first question is the rare business-interest one (IN-10).
- "Interest adjustments" reveals 17 controls at once behind one Yes - bond premium on taxable, Treasury, tax-exempt and
  discount bonds, three "earlier returns" amounts.
- The savings-bond education block is a whole form (students, schools, costs, worksheet) inside this screen.
- "Check all that apply" for the foreign account questions; FBAR guidance paragraph.
- Header shows "Progress N of M sections" - the only screen with a progress count.

**Dividend income** (`form-dividend-income-taxpayer.component.ts:108-602`)
- 30 questions; common path is short (gate, statements, "entered every Form 1099-DIV?").
- 5 rare sections always open (IN-3); per-box "Does this amount look correct?".
- Two near-identical amount trios ("Dividends with no Form 1099-DIV at all" / "Other dividends not on an entered Form
  1099-DIV"), each with "Of that, qualified dividends" and "Who paid them (names for Schedule B)".
- Holding-period card ("Ex-dividend date", "Risk of loss reduced from (a put, a short sale - blank if none)") is expert
  territory.

**IRA income** (`form-ira-income-taxpayer.component.ts:63-1458`; spouse file)
- 77 questions, about 3,100 words, 18 long notes: the longest screen in the section.
- "IRA tax basis and conversions" is shown even after answering No to the gate (contributions can matter without a
  withdrawal) - the reason is not said on screen.
- One "less common" switch reveals fields in three different sections; a separate "Multiple exceptions" section asks the
  user to classify their own answers (IN-13 rows 11-12).
- "Does your return require any other special IRA notation?" / "What text should appear on the return?".
- 5 native date inputs; grey summary table of statements unique to this screen.
- "Trump account excess contributions (Form 5329 Part X)" section with "(line 57)", "(line 59)" labels.

**Pension withdrawals** (`form-pension-annuity-income-taxpayer.component.ts:138-1488`; spouse file)
- 17 sections, 75 questions, none visible before the gate; sections appear one after another as answers are given, so the
  page grows under the user (wizard converted to reveal).
- After-tax contributions are asked in three places: per pension ("After-tax contributions (cost) on the starting date"),
  "Your cost basis in the pension", and "General Rule (older or nonqualified annuities)".
- "Confirm your wages entry" and "Special notes on your pension income" sections (IN-13 rows 5, 9).
- Grammar: "Was you a public-safety employee ...".
- 7 native date inputs; "Your age on that date" asked next to the date.

**Social Security benefits** (`form-social-security-benefits-taxpayer.component.ts:88-543`; spouse file)
- The best model: auto-answered gate with the reason, statements listed with amounts and links, plain labels ("Back
  payment by year", "Amount for that year").
- Still asks "Did you get a Form SSA-1099?" / "entered it?" when none is on file (IN-6); spouse copy differs (IN-23).
- Back-payment rows: 9 last-year figures each; labels helpfully name the line ("line 9 minus line 6b").
- "Year the payment is for" is a number box.

**Capital gain/loss** (`form-capital-gain-loss-taxpayer.component.ts:44-385`; spouse file identical in structure;
dependent reuses the Family Head file)
- 10 sections + 9 repeated lists, about 63 fields; 38-word gate (IN-14).
- Good: "Home and land sales (Form 1099-S)" appears only when a Form 1099-S is on file, with "N of M Forms 1099-S have no
  sale below with the same address yet".
- Straddles, section 1256 contracts and Qualified Opportunity Fund rows share the screen (IN-7).
- H5 is both a sub-section and each row's title.
- "Totals from a Form 1099-B you haven't entered (rare)" invites skipping the statement.

**Installment sales** (`form-installment-sales.component.ts:162-279`)
- 37-word gate, 90-word routing note (IN-20); about 41 fields per sale; "recapture" in four labels.
- Good: carries last year's sales forward ("Add the 2 sales still being paid from 2025").

**Other incomes** (`form-other-incomes-taxpayer.component.ts:42-291`; spouse file)
- Schedule 1 as a list; good statement block with "Add a Form 1099-G / 1099-C / W-2G" links.
- Asks self-employment again (IN-5); form-number button (IN-21).
- "Other income not listed (line 8z)" card has a check-box "A refund of state or local property or sales tax, or foreign
  tax, itemized in an earlier year" with no question label of its own.

**Rental & royalty income** (`form-rental-income.component.ts:253-453`)
- About 77 fields per property, including mineral depletion ("Units paid for in the year", "Which mineral?" with 22%
  rates in the option text).
- REMIC section open to all (IN-3); a statute citation in a note (IN-20).
- Three pointer notes per property sending the user to Depreciable assets, Standard or itemized deductions and Business
  property sales.

**Business income** (`form-business-income.component.ts:246-565`)
- About 110 fields per business; groups with H5, vehicles / other expenses / home-office periods as H6 cards.
- Good: "Add cost of goods sold" appears as a button ("Only for a business that makes, buys or sells goods").
- Three "Which Form ... are income of this business?" tick lists (1099-MISC, 1099-C, W-2G) each with an explanatory
  paragraph about Schedule 1 line numbers.
- At-risk, passive-loss and section 481(a) questions sit in the same card as name and address.

**Farm income / Farm income averaging / Farm rental** (`form-farm-income.component.ts:194-435`,
`form-farm-income-averaging.component.ts:109-191`, `form-farm-rental.component.ts:135-271`)
- Farm income: about 60 fields; cash and accrual sets; "CCC loans reported under election", "Amount (263A as negative)".
- Good: mileage is figured and shown ("Car and truck (line 10): ... business miles x 72.5 cents").
- Averaging: gate is the form name; must enter farms first (IN-11).
- Farm rental: could be a property type on Rental (IN-7).

**Self-employment tax options** (`form-se-tax-options.component.ts:124-211`)
- Gate cannot be answered without help (IN-13 row 30); one section shows whatever the answer.
- Holds last year's carryovers ("Section 179 deduction carried over (last year's Form 4562 line 13)") - not "options".

**Depreciable assets** (`form-depreciation-asset.component.ts:168-366`)
- About 39 fields per asset; "Convention", "Listed property", "Qualified improvement property" as labels.
- Two elections asked before the first asset (IN-10); "Amortized costs" outside the gate.
- Good: last year's assets carry over with one button.

**Business property sales / Like-kind exchanges / Business casualties** (`form-business-property-sales.component.ts:157-293`,
`form-like-kind-exchanges.component.ts:226-408`, `form-business-casualties.component.ts:179-281`)
- Good: each offers to start from a disposed asset or a Form 1099-S ("Add the sale of this asset").
- Those pick-lists are shown before / regardless of the gate answer on Business property sales and Like-kind.
- Labels are section numbers (IN-13 rows 26-27); "Not figured here: ..." footnotes cite revenue procedures.
- Business property sales ends with "Net section 1231 losses of 2021-2025 on returns not prepared here, not yet
  recaptured".

**Income adjustments** (`form-income-adjustments.component.ts:250-482`; dependent variant)
- Deductions, not income; about 90 fields in 11 sections behind one 33-word gate.
- Good: answers Yes to the retirement-plan question from Form W-2 box 13 and says so.
- HSA / Archer MSA overlap notes (IN-5); limits stated as notes ("Only $2,500 of student loan interest can be deducted").
- Dependent variant shows only the IRA part, plus a "Trump account (Form 5329 Parts X and XI)" section with a 75-word
  note.

**HSA / Archer MSA / LTC** (`form-hsa.component.ts:123-242`, `form-msa-ltc.component.ts:126-259`)
- HSA: plain gate, statements with links, a 12-select month chart only when coverage changed - reasonable.
- Archer MSA: one gate for three products (IN-14); "LTC" in the name.
- Both are deductions / taxes under Incomes.

**Foreign income / Income earned in a US territory / Tax treaty positions**
(`form-foreign-earned-income.component.ts:165-330`, `form-possession-residence-exclusion.component.ts:156-353`,
`form-treaty-positions.component.ts:44-169`)
- Foreign income: best gate wording in the section; live checks ("At least 330 full days are needed"); trips list with
  Remove only.
- Territory: plain gate; three notes of 50-80 words on who files where.
- Treaty: Form 8833 line labels (IN-13 row 29); a rare screen in everyone's list.

**Lump-sum distributions** (`form-lump-sum-distribution.component.ts:110-275`)
- Gate asks for a form by number (IN-13 row 3); questions numbered as form lines.
- A bullet list of six "Distributions that can't use Form 4972" printed on the screen.
- Good: reads the date of birth and says "... not before January 2, 1936, so line 4 can't be Yes".

**Other tax items / Low-income housing credit recapture / Mortgage subsidy recapture / Household employees**
(`form-line16-tax.component.ts:191-293`, `form-form-8611.component.ts:39-231`, `form-form-8828.component.ts:35-202`,
`form-household-employees.component.ts:52-354`)
- All four are taxes, not income.
- Other tax items: no gate, 8 open sections (IN-4).
- 8611 / 8828: labels are the form's lines; both show to every household.
- Household employees: clear gate and per-employee cards with a computed note per employee; the unemployment-tax block
  ("Were all wages that are taxable for FUTA tax also taxable for the state's unemployment tax?") is the hard part.

**Kiddie income / Child's int. & dividends** (dependent tab; `form-kiddie-income-taxpayer.component.ts:53-175`,
`form-child-interest-dividends.component.ts:61-179`)
- Names: "Kiddie income" is slang and "int." an abbreviation.
- Kiddie: rare first question, foreign-accounts section second (IN-10); good age checks from the dependent's record.
- Child's interest: "Do you elect to report ..." and section "Form 8814 election"; good statement list with "Type an
  amount only to replace the statements for that line".
- The two screens are alternatives to each other and say so only in a note at the bottom of each.

---

## Top 10

1. **IN-1** 37-item alphabetical Incomes list with at least 13 non-income screens; common screens buried.
2. **IN-3** Rare sections open for everyone after the first Yes (11 screens).
3. **IN-13** Labels in tax-code language (30 rewritten; about 25 screens affected).
4. **IN-24** Two generations of screens: 16 hand-built components look and behave unlike the other 30.
5. **IN-5** Ten facts asked on two screens.
6. **IN-4** Other earned income and Other tax items: no gate, unrelated topics.
7. **IN-22** The dependent's Employment screen asks about "you".
8. **IN-20 / IN-21** 161 paragraph-length notes and 622 form-number mentions on screen.
9. **IN-6** Questions the app can answer (ages, filing status, "did you enter it", "does this look correct").
10. **IN-23** 16 screens kept as separate taxpayer and spouse files that have drifted.

Counts by severity: High 7 (IN-1, 3, 4, 5, 13, 22, 24); Medium 17 (IN-2, 6, 7, 8, 9, 10, 11, 12, 14, 15, 16, 19, 20, 21,
23, 25, 27); Low 4 (IN-17, 18, 26, 28). 28 findings.

---

## A proposed "ideal template" for an income screen (in words)

1. **Title row**: the plain screen name and whose it is ("Interest - Ali"). One sentence under it saying what the screen
   is for. No pills, no form numbers.
2. **Card 1 - "What we already have"**: the person's statements that feed this screen, one row each (payer, amount, link
   to open it), with a single "Add a statement" button and one line of total. If there are none: "Nothing entered yet for
   Ali." This card replaces count pills, pickers, "did you get / did you enter" questions and "look correct?" radios.
3. **Card 2 - the gate**, only when card 1 is empty: one short Yes/No in everyday words ("Did Ali earn any interest in
   2026?"). When statements exist the answer is Yes and the card shows one italic line saying why. A No ends the screen:
   nothing else is rendered below except the bottom bar.
4. **Card 3 - the common amounts**: at most five or six fields, statement figures shown as read-only lines, typed fields
   only for what no statement carries. One column for questions; two or three columns only for short related amounts.
   Money boxes all the same (right-aligned, same prefix rule), dates all the shared control, percentages with a % suffix.
5. **Repeated things** (employers, properties, businesses): a compact list of item cards, each titled with its own name,
   showing 2-3 key figures when closed, opening to groups (About / Income / Expenses ...). Each card has Clear and Remove
   in the same place; one "Add a <thing>" button under the list with an empty-state line. Last year's items offered as
   "Bring back from 2025".
6. **Card 4 - "Less common situations"**, closed by default: a tick list in plain words ("I received dividends that
   belong to someone else", "I sold stock soon after buying it"). Ticking one opens its small block right there. Items
   the app can rule out (filing status, age, no such statement) are not listed.
7. **Notes**: at most two lines, only (a) what we filled in and from where, (b) what the user must do, with a link, or
   (c) a warning about their own entry. Rules and definitions live behind the one help icon per question. No form or
   line numbers in labels; the paper form is named once where the user has to look at it.
8. **"So far" line** (optional, same place on every screen): "Taxable interest so far: $1,240".
9. **Bottom bar**: the shared Prev / Reset / Save / Next. After Save: "Saved." or "Saved. Still to answer: ..." listing
   the open items as links - no stars, no "will not compute" paragraphs inside the form.
10. **One component per screen** for Family Head, spouse and dependent, worded from who it is about.

---

## What I did not cover

- Nothing was seen in a browser: real spacing, wrapping at 1366 / 1440 / 1920, focus order, colours and contrast are
  inferred from markup and CSS only.
- Help-popup text (the `*-help.ts` files) was not read; only its presence was counted.
- The intake YAMLs in `C:/us-tax/yamls/` were not compared with the screens (section order, `showIf`).
- For the 30 list-driven screens I read the template skeleton and sampled the field lists for labels; I did not read
  every field definition or every `showIf` rule, so "always visible vs gated" for those screens is the template's view
  only, and the field counts are approximate.
- Adoption, IRA and Pension were read as outlines (headings, questions, conditions), not note by note; spouse copies by
  diff of headings and question labels only.
- Component logic was not reviewed: whether Remove confirms, what Reset keeps, save-partial messages, validation rules,
  whether a typed value overrides a statement.
- Whether each question is read by the calculation (checklist item 21) was not checked.
- Accessibility beyond heading structure (label `for`, aria, keyboard) was not audited.
- The Statements, Deductions, Personal and Tax Return sections are other reviewers' areas; cross-section overlaps are
  noted only where an Incomes screen names them.
