# Deductions section - personal input screens (review 2026-12-10)

Reviewer area: every personal input screen the sidebar files under **Deductions**, on the Family Head, spouse and dependent tabs.
Analysis only, **from source code - nothing here was seen live**. Data table: `data/deductions_screens.csv` (34 rows).

## Scope and method

- Sidebar list: `us-tax-ui/src/app/shell/shell.component.ts:1056-1130` (`deductionItems`), `:1186` (`dependentDeductionItems`),
  filter `:1616-1625`, order `:1462-1468` (`sortByLabel`, alphabetical).
- 34 screens, 31 components (one config-driven component, `form-own-business-credit`, serves 4 screens; Standard or itemized
  deductions is 1 shell + 9 part components in `forms/standard-deductions/`).
- For tax year 2026 the Family Head tab lists **33** screens (Homebuyer credit repayment is hidden by `lastYearOfForm`), the
  spouse tab **32** (no Noncash charity), a dependent tab **1** (Additional deductions).
- How I read them: a script pulled every template out of its component and reduced it to an outline (tags that matter, every
  `*ngIf` / `*ngFor`, every static text, every question passed to a shared yes/no or amount template). The outline keeps
  structure and wording but drops most attributes (help keys, input kind, ids), so attribute-level remarks were re-checked in
  the source by grep and are otherwise marked "verify". I read the outline of **all 31 components completely** (about 4,800 outline lines for about 6,600 template lines), plus the label lists kept in
  TypeScript for the data-driven screens (Form 8990, 8801, 4952, 8881, 8829 expenses, Form 1116 fields, the four
  `own-business-credit-config.ts` screens), every gate-question getter, and the local CSS of each component.
  I did **not** read the class logic (load / save / normalise) line by line, the 30 help files' full text, or the intake YAMLs
  beyond their file list.
- Counts in the CSV are static counts from the templates (one pass of each repeated block; data-driven lists added from the
  TypeScript arrays). "Reading words" is an estimate (labels + notes, one pass of each repeated block), good to about 20%.

Numbers used below:

| Measure | Value |
|---|---|
| Screens in the section (Family Head tab, 2026) | 33 |
| Screens whose sidebar label carries a form or schedule number | 29 of 33 |
| Screens that open with one whole-screen "does this apply" yes/no | 26 of 34 |
| Screens with no whole-screen gate | 8 (Standard or itemized, Additional deductions, QBI, Foreign tax credit, Retirement savings credit, Earned income credit, Suspended passive losses, Homebuyer repayment n/a) |
| Longest screen | Standard or itemized deductions: about 180 possible questions, about 2,100 words, 9 parts |
| Screens with 40+ possible questions | 8 (Standard or itemized 182, Fuel tax 72, Carbon oxide 58, Home energy 52, Advanced manufacturing 51, Education 48, Home office 42; Form 8990 36 is close) |
| Label / title lines that carry a form line, box, column or Part reference | about 150, in 22 files |
| Screens using the shared bottom bar with Reset and "Saved. Still to answer ..." | 34 of 34 |
| Screens with Prev / Next | 0 of 34 |

---

## A. Finding the right screen

### DE-1 Thirty-three deduction and credit screens in one alphabetical list
- **Screen(s):** whole Deductions section - `shell.component.ts:1056-1130`, order `:1450` + `:1462-1468`.
- **Kind:** UX | **Severity:** High
- **What the user sees:** one flat list sorted by label. It starts "Additional deductions (Schedule 1-A)", "Advanced
  manufacturing production credit (Form 7207)", "Alternative fuel vehicle refueling credit (Form 8911)", "Business interest
  limit (Form 8990)", "Carbon oxide sequestration credit (Form 8933)", "Clean hydrogen production credit (Form 7210)" ...
  The one screen nearly every filer needs, "Standard or itemized deductions", is item 32 of 33. "Earned income credit" is 13th,
  "Education credits" 14th.
- **Why it hurts:** an ordinary filer must read 33 titles, most of them about things they have never heard of, to find the two
  or three that matter. Alphabetical order puts industrial credits first and the standard deduction last. Nothing says which
  screens are done, needed or irrelevant.
- **Suggested direction:** order by how common the item is and group it: (1) Standard or itemized, (2) common credits (earned
  income, education, retirement savings, health insurance marketplace, child-related links), (3) home and car, (4) investments
  and foreign, (5) own business, (6) "Rare - only if you know you need it" collapsed. Mark each item Not started / Does not
  apply / Done.
- **How many screens share it:** 33.

### DE-2 Industrial and business-only credits are offered to every filer
- **Screen(s):** `clean-hydrogen-credit-*`, `carbon-oxide-sequestration-credit-*`, `advanced-manufacturing-credit-*`,
  `research-credit-*`, `empowerment-zone-credit-*`, `disabled-access-credit-*`, `small-employer-health-credit-*`,
  `small-employer-plan-credit-*`, `fuel-tax-credit-*`, `form-8990*`, `general-business-credit-*`, `bond-credit-*`,
  `electric-vehicle-credit-*`, `prior-min-tax-credit-*`, `passive-activity-carryforward-*`, `home-office-actual-*`,
  `se-deductions-*` (shell `:1062-1110`).
- **Kind:** UX | **Severity:** High
- **What the user sees:** "Carbon oxide sequestration credit (Form 8933)", "Clean hydrogen production credit (Form 7210)",
  "Advanced manufacturing production credit (Form 7207)" sit beside "Education credits" for a wage earner with one Form W-2.
- **Why it hurts:** 17 of 33 items can only apply to someone with a business, a farm, a Schedule K-1 or an industrial
  facility. The app already knows whether a Business income / Farm income screen has an entry or a K-1 is on file (the
  screens themselves read it: e.g. `form-own-business-credit` lists the person's businesses, `form-home-office-actual` warns
  "No Schedule C business is entered ... yet").
- **Suggested direction:** show the business group only when a business, farm or K-1 exists (or behind one "I have a
  business" switch on Get started / tax scenarios); keep a "Show all" link for the rare case.
- **How many screens share it:** 17.

### DE-3 Sidebar labels are form numbers and tax terms
- **Screen(s):** 29 of 33 labels (shell `:1057-1129`).
- **Kind:** Language | **Severity:** Medium
- **What the user sees:** "Additional deductions (Schedule 1-A)", "Suspended passive losses (Form 8582)", "Business interest
  limit (Form 8990)", "Prior-year minimum tax credit (Form 8801)", "Premium tax credit (Form 8962)", "General business credit
  (Form 3800)", "Qualified business income deduction".
- **Why it hurts:** the owner's rule is that users do not know form numbers. "Additional deductions" hides the four things
  people do search for (tips, overtime, car loan interest, seniors). "Premium tax credit" hides "health insurance from
  HealthCare.gov". The form number lengthens every label; several wrap in the sidebar at 1366 px (from label length, not seen
  live).
- **Suggested direction:** name by the life event, drop the number from the menu (keep it in the screen subtitle or help):
  "Tips, overtime, car loan interest, age 65+" / "Marketplace health insurance (Form 1095-A)" / "Losses from earlier years
  (rentals and partnerships)" / "College and tuition" / "Giving things to charity (not cash)".
- **How many screens share it:** 29.

### DE-4 Two "vehicle credit" screens and three "homebuyer / mortgage" screens with look-alike names
- **Screen(s):** `clean-car-credit-*` "Clean vehicle credit (Form 8936)" and `electric-vehicle-credit-*` "Electric vehicle
  credit (Form 8834)" (shell `:1085-1092`); `mortgage-interest-credit-*`, `carryforward-homebuyer-credit-*`, `form-5405-*`.
- **Kind:** UX / Language | **Severity:** Medium
- **What the user sees:** a person who bought an electric car sees both "Clean vehicle credit" and "Electric vehicle credit".
  The second is a leftover passive-activity credit for pre-2023 vehicles; its only question is "Does Form 8582-CR allow you a
  qualified electric vehicle passive activity credit for 2026?" (`form-electric-vehicle-credit.component.ts:147`).
- **Why it hurts:** the natural click is the wrong screen. The screen does send the user back ("A vehicle placed in service
  after 2022 goes on Clean vehicle credit") but only after the confusion.
- **Suggested direction:** fold the Form 8834 leftover and the District of Columbia carryover into one "Credits carried over
  from earlier years" screen (see DE-12); keep one vehicle entry point.
- **How many screens share it:** 5.

### DE-5 Credits are split across three sidebar sections
- **Screen(s):** Deductions holds 24 credit screens; "Child Tax Credit settings", "Credits after disallowance", "Other payments
  / credits" are in `applicationItems` (shell `:1132-1158`); child and dependent care and adoption are under Incomes.
- **Kind:** Consistency | **Severity:** Medium
- **What the user sees:** a section called "Deductions" that is mostly credits, while the child credit is elsewhere.
- **Why it hurts:** the section name does not say credits are inside; a parent looking for the child credit will not find it
  beside the earned income credit.
- **Suggested direction:** rename to "Deductions and credits" and bring the credit screens together, or link across.
- **How many screens share it:** section-wide.

### DE-6 No Prev / Next between deduction screens
- **Screen(s):** all 34 - the bar is `<form-actions [showReset]="true">`; Prev / Next come from
  `FormNavigationService.personalOrder` (`service/form-navigation.service.ts:26-36`), which the shell fills only with Get
  started + Personal ids (`shell.component.ts:2754-2764`).
- **Kind:** UX / Consistency | **Severity:** Medium
- **What the user sees:** Reset and Save at the bottom, nothing else. After saving, the user goes back to the 33-item list.
- **Why it hurts:** Personal screens flow with Next; Deductions is a dead end after each save. It also weakens any "guided
  flow" the owner wants.
- **Suggested direction:** give the section its own order (relevant screens only) so Next walks it, ending in a short
  "Deductions and credits - what we found" summary.
- **How many screens share it:** 34.

---

## B. Length and relevance

### DE-7 Standard or itemized deductions shows every itemized part to everyone
- **Screen(s):** `standard-deductions-taxpayer` - `form-standard-deductions.component.ts:72-103` (`showScheduleA` = election is
  not "STANDARD", `:161-163`), parts `standard-deductions/sd-*.component.ts`.
- **Kind:** UX | **Severity:** High
- **What the user sees:** first control "Deduction" with "Auto - the larger of standard or itemized" / "Standard deduction" /
  "Itemize (Schedule A)" (`sd-standard.component.ts:96-99`). With blank or Auto the screen stacks nine boxes: Standard
  deduction, Medical and dental expenses (lines 1-4), Taxes paid (lines 5-7), Home mortgage interest (lines 8-10), Gifts to
  charity (lines 11-15), Casualty and theft losses (line 16), Other itemized deductions (line 17), Income repaid this year
  (claim of right), and more for some filers. Each itemized box has its own yes/no. That is 12 questions before anything is
  typed and about 180 possible.
- **Why it hurts:** most filers take the standard deduction ($16,100 / $32,200 for 2026). A renter with no mortgage, no big
  medical bills and ordinary state tax answers seven "Did you pay ...?" questions that cannot change the return. The app
  already has state tax withheld (Forms W-2), mortgage interest (Form 1098) and the filing status, so it can often tell that
  itemizing cannot win.
- **Suggested direction:** start with a plain summary line: "Your standard deduction is $X. From your statements we see $Y
  of itemized deductions so far." Then one question: "Did you have any of these in 2026: a home mortgage, large medical
  bills, big gifts to charity, a disaster loss?" Only a Yes (or statements already above the standard amount) opens the
  itemized parts. Keep "Itemize anyway" as a link. Never show Schedule A line numbers in section titles.
- **How many screens share it:** 1 (the most used screen in the section).

### DE-8 Screens with no "does this apply to me" gate
- **Screen(s):** `qbi-deduction-*` (`form-qbi-deduction.component.ts:62-230`), `foreign-tax-credit-*`
  (`form-foreign-tax-credit.component.ts:80-390`), `savings-credit-*` (`form-savings-credit.component.ts:47-206`),
  `passive-activity-carryforward-*` (`:103-346`), `earned-income-credit-*` (`:58-290`).
- **Kind:** UX | **Severity:** High
- **What the user sees:**
  - QBI: with no business, the screen says "No business, Schedule K-1 or Form 1099-DIV with qualified REIT dividends is
    entered for you" and then still asks "Is there a qualified business net loss carried forward from 2025?", "Is there a
    REIT dividend / PTP net loss carried forward from 2025?" and shows three amount boxes under "Amounts not on any statement
    (rare)".
  - Foreign tax credit: with no foreign tax, the screen says so and still shows "Paid or accrued" ("Do you credit foreign
    taxes when they accrue, instead of when paid?") and "Foreign income and tax not on a statement" with "Adjusted basis of
    all your investment assets".
  - Retirement savings credit: six inputs open for everyone (student question, ABLE, other plan contributions, three
    distribution years).
  - Suspended passive losses: "K-1 rental real estate", "Amount at risk", "Your basis in a partnership", "Your stock basis in
    an S corporation" all show to a person with no Schedule K-1 (the last two only to say "No Schedule K-1 ... is entered").
- **Why it hurts:** the user reads tax words about things that do not exist on their return and cannot tell whether an answer
  is expected. Save then says "Saved. Still to answer ..." on a screen that never applied.
- **Suggested direction:** when the app's own check finds nothing (no business, no foreign tax on statements, income above
  the credit's limit, no K-1), collapse the screen to one line - "Nothing here applies to you so far" - with one "I have
  something that isn't on a statement" link that opens the manual part.
- **How many screens share it:** 5.

### DE-9 Screens that could be answered by income, age or statements still ask from zero
- **Screen(s) and what is already known:**
  - `earned-income-credit-*`: income and investment income are on the return; above the limit the whole screen is moot. The
    screen says "The return's income, statements and other screens decide most of the rules" but does not say the result.
  - `savings-credit-*`: adjusted gross income above the top limit means no credit; age and "can be claimed as a dependent"
    are already read and shown - but the boxes stay open when `cantTake` is true ("... can't take the credit, so ...
    contributions don't count").
  - `elderly-disabled-credit-*`: shown to a 30-year-old; the age line reads "under 65 ... the credit then needs a retirement
    on disability". The credit also has income limits, and the income is known from the return.
  - `education-credits-*`: on a married-filing-separately return the screen correctly shows only "Education credits can't be
    claimed on a married filing separately return" - the right pattern, used on 1 screen.
  - `premium-tax-credit-*`: a Form 1095-A on file answers the gate; the gate is still asked ("Was anyone in your tax family
    enrolled ...?") while Bond credit and Elderly credit do answer theirs ("We answered Yes because a Form 1097-BTC is
    entered").
  - `clean-car-credit-*` and `energy-credit-*`: see DE-10.
- **Kind:** UX | **Severity:** Medium
- **Why it hurts:** the house checklist (item 20) says answers the app can work out are filled in; only 3 screens do it for
  their gate (Bond credit, Elderly or disabled, Home office).
- **Suggested direction:** one shared rule: every gate is pre-answered when a statement or another screen decides it, with
  the standard note ("We answered Yes because ..."); every screen whose credit is ruled out by a known fact shows the reason
  and hides its inputs.
- **How many screens share it:** 6.

### DE-10 Credits that have ended for 2026 still present full entry screens
- **Screen(s):** `clean-car-credit-*` (`form-clean-car-credit.component.ts:73-270`), `energy-credit-*`
  (`form-energy-credit.component.ts:77-382`), `alt-fuel-credit-*` (`:59-210`).
- **Kind:** UX / Trust | **Severity:** High
- **What the user sees:**
  - Clean vehicle: gate "Did you buy a new, used or commercial clean vehicle (electric, plug-in hybrid or fuel cell) and start
    using it in 2026?" and directly under it, to everyone: "No credit is allowed for a vehicle acquired (contract signed and a
    payment made) after September 30, 2025." A Yes opens about 30 questions per vehicle.
  - Home energy: sidebar says "Home energy credits (Form 5695)"; the 2026 gate is really "Do you have a residential clean
    energy credit carried over from 2025 (your 2025 Form 5695 line 16)?", and when Yes without costs: "The residential clean
    energy credit and the energy efficient home improvement credit ended for costs paid after 2025."
  - Alternative fuel refueling: "Placed in service outside 2026 or after June 30, 2026: no credit on this return."
- **Why it hurts:** the menu promises a credit that most 2026 buyers cannot get. A person who put in solar in 2026 opens "Home
  energy credits", is asked about a carryover, and has to work out alone that their purchase earns nothing.
- **Suggested direction:** ask the deciding date first ("When did you sign the contract and make the first payment?") and
  stop with a clear, kind message when it is past the cutoff; rename the 2026 energy item to what it is ("Solar credit left
  over from 2025"); say on the menu item when a credit has ended.
- **How many screens share it:** 3.

### DE-11 The same fact is asked or typed on two screens
- **Kind:** UX | **Severity:** Medium
- **Cases found (from code):**
  1. Noncash gifts: amounts typed on Standard or itemized deductions ("Gifts of property (clothing, household goods)",
     "Appreciated property held over a year (value)", `sd-charity.component.ts:63-75`) **and** each gift again on Noncash
     charity (`form-form-8283.component.ts:41-300`); the 8283 screen then warns when the two disagree (`listWarning`).
  2. Donated vehicles: a "Vehicle n" row on Standard or itemized (`sd-charity`) and an "Is it a car or other motor vehicle, a
     boat or an airplane?" gift on Noncash charity.
  3. Home mortgage interest: Standard or itemized; Mortgage interest credit ("Interest paid on the certified mortgage (Form
     1098 box 1)"); Home office ("Deductible mortgage interest ..." row plus "Are the full mortgage interest and real estate
     taxes also entered on Standard or itemized deductions?").
  4. Foreign taxes: "Foreign income taxes" on Standard or itemized (`sd-taxes.component.ts`) and the whole Foreign tax credit
     screen; a warning appears only after both are filled.
  5. Home office carryover: asked at screen level ("Operating expenses not deducted last year (line 25)") and again inside
     each office ("Carried over from last year for this office").
  6. "Credit denied before": Education credits and Earned income credit each ask why / year / "Since then ... Form 8862", and a
     third screen (Credits after disallowance) fills Form 8862.
  7. Vehicle identity (VIN, dates): Additional deductions (car loan), Clean vehicle credit, Noncash charity - three different
     VIN inputs with three different placeholders ("17 characters", "17 letters and digits", "Not needed with the Form
     1098-C").
  8. School name / EIN / address on Education credits although the Form 1098-T on file has them (the screen does fill them
     when it can: "Filled in from the Form 1098-T. Check it.").
- **Why it hurts:** double typing, and a real risk of the two numbers disagreeing.
- **Suggested direction:** one owner per fact; the other screen shows the value with a link (the pattern Earned income credit
  already uses for dependents). For gifts: enter each gift once, and let the deductions screen total them.
- **How many screens share it:** 9.

### DE-12 Tiny screens that could be merged; huge screens that should be split
- **Kind:** UX | **Severity:** Medium
- **Merge candidates (all are "an amount carried over from last year", most auto-imported):** District of Columbia homebuyer
  credit (2 inputs), Electric vehicle credit (3), General business credit carryovers (1 list), Prior-year minimum tax credit,
  the carryover parts of Mortgage interest credit, Home energy (2026), QBI losses, Investment interest, Suspended passive
  losses. One "Carried over from earlier years" screen, pre-filled when last year's return was done here, would remove 4-5
  menu items.
- **Merge candidates (same subject):** the 4 own-business credit screens + Small employer retirement plan credits into one
  "Credits for my business" screen with a tick-list first.
- **Split candidates:** Additional deductions holds three unrelated deductions (tips, overtime, car loan) plus a senior note -
  three short screens or three collapsed panels; Standard or itemized (DE-7); Education credits per student (list of
  students, then one student at a time).
- **How many screens share it:** about 14.

### DE-13 Rare cases sit in the main flow at full size
- **Screen(s) / text:**
  - Standard or itemized: "Theft from an investment" (Ponzi scheme, "Rev. Proc. 2009-20 safe harbor") is always visible under
    Casualty (`sd-casualty.component.ts:140-165`); "Income repaid this year (claim of right)" is a top-level section for
    everyone; "Deductions tied to one kind of income (territory income excluded)".
  - Foreign tax credit: "Is this income from U.S. produced inventory sold outside the United States and treated as foreign
    source under section 904(b)(6)?" inside every country card (`:275`); "PTEP group of the distribution".
  - Premium tax credit: "Policy shared with another return (Part IV)", "Married in 2026 (Part V)", QSEHRA.
  - Home office: "Did you start building this home, or sign a binding contract to buy or build it, before May 13, 1993?".
- **Kind:** UX | **Severity:** Medium
- **Why it hurts:** each adds reading for the 99% it does not concern, and makes the screen look harder than it is.
- **Suggested direction:** one collapsed "Less common situations" panel per screen (the checklist already names this
  pattern in item 15), closed by default, with a count when something inside is filled.
- **How many screens share it:** 6.

---

## C. Hierarchy

### DE-14 Section titles are form parts, not topics
- **Screen(s):** Standard or itemized (7 titles with "(lines n-n)"), Premium tax credit ("Policy shared with another return
  (Part IV)", "Married in 2026 (Part V)", "Dependents who must file a return (line 2b)"), Small employer plan ("Startup costs
  (Part I, section 1)", "Employer contributions (Part I, section 2)", "Automatic enrollment (Part II)"), Research credit
  ("Items A and B", "Qualified research expenses (Section F)", "Other information (Section E)"), Small employer health
  ("Lines A-C", "Employees (Worksheets 1-4)"), Form 8990 ("Partnerships and S corporations (Schedules A and B)"), Mortgage
  interest credit ("Interest paid in 2026 (line 1)", "Credit carried forward from earlier years (lines 4-6)"), QBI
  ("Cooperative patron (Form 8995-A Schedule D)"), Fuel tax ("The business (Part I)", "The credit (line 17)"), Form 8283
  ("Partial interests and conditions (Section B, Part II)").
- **Kind:** Language / UX | **Severity:** Medium
- **Why it hurts:** "Lines A-C" tells the user nothing. Line numbers help only someone holding the paper form.
- **Suggested direction:** topic titles only ("About the coverage", "Your employees"); move the line reference into help or a
  small grey tag shown only in a "show form lines" mode.
- **How many screens share it:** 10 screens, about 30 titles.

### DE-15 The first section is titled "The credit" or repeats the screen title
- **Screen(s):** "The credit" - Fuel tax, Clean hydrogen, Carbon oxide, Advanced manufacturing, Mortgage interest credit, the 4
  own-business screens (9); "The credits" - Small employer plan; "Claiming the credit" - Clean vehicle, Alternative fuel, Bond
  credit, Prior-year minimum tax, Elderly or disabled (5); same as the screen title - "Education credits", "Home energy
  credits", "Investment interest", "Noncash gifts", "Self-employed deductions"; "The limit" - Form 8990.
- **Kind:** UI / Consistency | **Severity:** Low
- **What the user sees:** a boxed section with a heading and a Clear button that holds exactly one yes/no question.
- **Why it hurts:** a one-question section with its own title and Clear is a box around a question; three names for the same
  thing across screens. 26 screens spend their first box this way.
- **Suggested direction:** the gate is not a section: show it un-boxed under the subtitle, same wording pattern everywhere
  ("Did you ... in 2026?"), no Clear (Reset covers it).
- **How many screens share it:** 26.

### DE-16 Four different sub-heading styles, and sub-headings used as form-part labels
- **Screen(s) and markup:** `<h5 class="sub-title">` (Form 8283, Form 8990, Home office, Education, Home energy, Form 5405 - 6
  files); `<p class="sub-title">` (Clean hydrogen, Carbon oxide, Advanced manufacturing - 3 files, 13 uses); `<h4
  class="section-title sub">` (Standard or itemized, "Theft from an investment"); `<h6 class="card-title">` (Small employer
  plan); `<p class="line-title">` (Fuel tax, territory part).
- **Kind:** Consistency / A11y | **Severity:** Low
- **Why it hurts:** the same level looks and reads differently per screen; a paragraph styled as a heading is invisible to a
  screen reader's heading list; an `h6` directly under an `h4` skips a level.
- **Suggested direction:** one shared sub-heading element and class, in `styles.scss`.
- **How many screens share it:** 12.

### DE-17 Repeated items are built five ways
- **Screen(s):** a full `<section class="section" *ngFor>` per item (Additional deductions vehicles, Form 8283 gifts, Home
  office, Education students, Clean hydrogen / Carbon oxide / Advanced manufacturing facilities, Fuel tax fuels - 8 screens);
  `div.row-card` inside a section (Clean vehicle, Alternative fuel, Bond, Mortgage interest, Premium tax credit, QBI, Foreign
  tax, Earned income, Home energy, Small employer plan, Standard or itemized - 11); `section.section.row-card` (Suspended
  passive losses); own classes `carry-card` (General business credit), `bi-item` (Form 8990), `vessel` (Advanced
  manufacturing), `ob-row-item` (own-business x4); a bare grid row with a Remove cell (Self-employed long-term-care persons,
  Advanced manufacturing minerals).
- **Kind:** Consistency / UI | **Severity:** Medium
- **What the user sees:** on one screen each car is a large white box with a heading rule; on the next each car is a small
  card inside a box; on a third the rows have no border at all.
- **Why it hurts:** the user cannot learn one "this is a list, add another here" pattern; nesting depth differs (Foreign tax
  credit: section > category card > country card).
- **Suggested direction:** one shared repeated-item component: titled card, Remove at top right, "Add ..." button under the
  last card, collapsed summary line when there are more than two.
- **How many screens share it:** 24.

### DE-18 Deep nesting on a few screens
- **Screen(s):** Standard or itemized (conditional depth 8 counting the shell; e.g. Taxes > sales tax > IRS tables > lived all
  year > local tax > rate), Carbon oxide (underground gas > production well > attest > engineer letter; additional equipment >
  80/20 rule > pipeline), Education (student > school n > foreign address), own-business component (7 template levels because
  it is config-driven), Foreign tax (category > country > PTEP).
- **Kind:** UX | **Severity:** Low
- **Why it hurts:** a fourth-level follow-up appears far from the answer that caused it when rows wrap; the user loses the
  thread.
- **Suggested direction:** indent or bracket follow-ups under their parent question (a left rule), and cap visible depth at
  three by moving deeper chains into a small dialog or a "Less common" panel.
- **How many screens share it:** 5.

---

## D. Flow

### DE-19 Amounts before the yes/no that decides them, rare before common
- **Screen(s) / examples:**
  - Mortgage interest credit: three eligibility yes/no come first (good), but "Was the mortgage interest paid to a related
    person?" (rare, disqualifying) is third, after the user has thought about the certificate.
  - Clean vehicle: VIN, make, model, year, two dates are asked before the three questions that most often end the credit
    ("Did you get the seller's report?", acquired after the cutoff).
  - Alternative fuel: description, address, latitude, longitude, dates, cost - then "Was it placed in service in an eligible
    census tract?" whose No means "Property outside an eligible census tract gets no credit."
  - Home energy (Insulation, doors and windows): asks three qualifying yes/no first - the right order; use it as the model.
  - Standard or itemized > Home mortgage interest: the first control after Yes is a checkbox "This is a reverse mortgage"
    (rare) before "interest paid".
  - Standard or itemized > Casualty: the second question is "Was it declared by your state's governor only ...?" and later
    "Is it a 2027 disaster loss you choose to deduct on this return (Form 4684 Section D)?" sit among everyday inputs.
  - Additional deductions > Tips: the second and third questions are "Is the occupation on the IRS list of occupations that
    customarily received tips (IRS.gov/TippedOccupations)?" and a specified-service question that lists health, law,
    accounting ... - the user must leave the app to check a list the app could show.
- **Kind:** UX | **Severity:** Medium
- **Why it hurts:** the user types details that a later answer throws away.
- **Suggested direction:** on every credit: knock-out questions first, then identity, then amounts, then rare options.
- **How many screens share it:** 6.

### DE-20 The user is sent to another screen and back
- **Screen(s) / text:** Home office "No Schedule C business is entered for you yet - add it on Business income first."; own
  business credits "None entered yet - add it on ..."; Suspended passive losses "A carried loss belongs to its activity -
  enter the Schedule K-1 first, under Statements."; Premium tax credit "No Form 1095-A ... is entered. Enter each one you
  received under Form 1095-A - the credit can't be figured without it."; Education "Enter the rest under Form 1098-T";
  Standard or itemized "Add your state on the Address screen - the tables are looked up by it."; Self-employed "Enter the S
  corporation's Form W-2 under Statements first."; Mortgage interest credit "Left blank, the home mortgage interest on
  Deductions is used - none is entered there yet."
- **Kind:** UX | **Severity:** Medium
- **What works:** most of these use `<form-link>` with a save-first and a "Back to ..." label (61 `form-link` uses in the
  section) - good.
- **Why it still hurts:** the screen order does not prevent it: Deductions screens can be opened before the Incomes /
  Statements they depend on, and three of the notes name a screen without a link (Home office "add it on Business income
  first" is plain text at `form-home-office-actual.component.ts` gate warning; Investment interest "add it on Rental & royalty
  income / Business income or Farm income"; Clean vehicle "on the Standard deduction screen" - which is also the wrong name:
  the screen is "Standard or itemized deductions").
- **Suggested direction:** list prerequisites at the top of a screen as one checklist line with links; in a guided flow, order
  screens so prerequisites come first; link every screen name.
- **How many screens share it:** 9 (3 with unlinked names).

### DE-21 Dead ends after a disqualifying answer
- **Screen(s):** Clean vehicle (11 "No credit ..." warnings), Alternative fuel (7), Education (12 warnings), Home energy (6),
  Additional deductions (9), Mortgage interest credit ("No mortgage interest credit is allowed: ...").
- **Kind:** UX | **Severity:** Medium
- **What the user sees:** an amber sentence under the question, e.g. "No credit without the seller's report - ask the dealer
  for it.", "Used property gets no credit.", "Property outside an eligible census tract gets no credit." The rest of the
  item's questions stay open below it.
- **Why it hurts:** the user keeps filling boxes for an item that earns nothing, and nothing says "you can stop here".
  Mortgage interest credit does it right: once not eligible the later sections are hidden (`showCore && !notEligible`).
- **Suggested direction:** after a knock-out answer, collapse the item to its title + the reason + "Change my answer"; show a
  summary verdict per item ("Vehicle 1: no credit - bought after September 30, 2025").
- **How many screens share it:** 5.

### DE-22 Spouse copies behave in four different ways
- **Screen(s):** (a) a one-line pointer and no inputs on a joint return - Premium tax credit, Fuel tax credit, Earned income
  credit; (b) a "supplement" that asks only for what is not on the Family Head's screen - Education ("Did your spouse pay for
  students in 2026 that aren't on ...'s Education credits screen?"), Home energy, Mortgage interest ("Interest your spouse
  paid on the certified mortgage, not in the Family Head's amount"), District of Columbia credit, Clean vehicle ("... whose
  seller's report is in your spouse's name?"); (c) a full second copy - most business credits, Form 8990, Additional
  deductions; (d) spouse-only personal facts - Standard or itemized.
- **Kind:** Consistency / UX | **Severity:** Medium
- **Why it hurts:** on the spouse tab the same-named screen may be empty, partial or full; the pointer screens still occupy a
  sidebar slot; pointer text differs ("goes on the Family Head's ... screen" / "is figured once, for both of you, on" / "is
  claimed once, for both of you, on"). In (b) the user must know what is "not in the Family Head's amount".
- **Suggested direction:** household-level deductions and credits belong in one place for a joint return (one screen, a "whose
  is it" picker per item where the law needs it); hide pointer-only items from the spouse menu.
- **How many screens share it:** 32 spouse copies.

---

## E. Field level

### DE-23 Labels that are form lines or tax jargon - the 30 worst, with a rewrite
Kind: Language | Severity: High for the first 12 (the user cannot answer), Medium for the rest. From code.

| # | Screen (file:line) | Label today | Plain rewrite |
|---|---|---|---|
| 1 | Prior-year minimum tax credit (`form-prior-min-tax-credit.component.ts:300-304`) | "Part III line 28", "Part III line 35", "Part III line 42" | Replace the five boxes with: "Did your 2025 return have capital gains or qualified dividends?" and read the figures from last year's return or upload; if typed, "Amount on line 28 of your 2025 Form 8801, Part III" with a picture of where it is |
| 2 | same (`:288`) | "2025 Form 6251 lines 1b and 2e combined" | "From your 2025 alternative minimum tax form (Form 6251): line 1b plus line 2e" |
| 3 | Electric vehicle credit (`form-electric-vehicle-credit.component.ts:147`) | "Does Form 8582-CR allow you a qualified electric vehicle passive activity credit for 2026?" | "Do you have an unused electric vehicle credit from a business or rental you don't run yourself, for a vehicle bought before 2023?" |
| 4 | same (`:80`) | "Or: credit allowed for 2026 on Form 8582-CR, if figured yourself (Form 8834 line 1)" | "Amount you can use this year, if you already worked it out" |
| 5 | Form 8990 (`form-form-8990.component.ts:305-307`) | "Are you limited - average yearly gross receipts over $32 million for the 3 prior years, or a tax shelter?" | "Did your business take in more than $32 million a year on average over the last 3 years?" (tax shelter as a second, rare question) |
| 6 | same (`:32`) | "Tentative taxable income (line 7)" | "Business income before interest" - or figure it; do not ask |
| 7 | QBI (`form-qbi-deduction.component.ts:121`) | "UBIA of qualified property" | "Original cost of the business's equipment and buildings (from the K-1 statement, 'UBIA')" |
| 8 | same (`:128`) | "Specified service trade or business?" | "Is this a service business such as health, law, accounting, consulting or finance? (the K-1 statement says 'SSTB')" |
| 9 | same (`:141`) | "Aggregation group (optional)" | "Combine with other businesses? Give them the same name here (rare)" - in Less common |
| 10 | same (`:159`) | "Is there a REIT dividend / PTP net loss carried forward from 2025?" | "Did you have a loss from real estate funds (REITs) or publicly traded partnerships left over from 2025?" |
| 11 | Premium tax credit (`form-premium-tax-credit.component.ts:116`) | "Poverty table (line 4)" | "Where did you live?" with 48 states and DC / Alaska / Hawaii - or take it from the address |
| 12 | same (`:188`) | "Monthly self-only premium of the second lowest cost silver plan (SLCSP)" | "Monthly price of the benchmark plan for one person (look it up at HealthCare.gov, 'second lowest cost silver plan')" |
| 13 | same (`:135`) | "Is anyone enrolled lawfully present in the United States and not eligible for Medicaid because of immigration status? (Since 2026 this no longer changes the credit.)" | Remove the question (the label says it changes nothing) |
| 14 | same (`:273`) | "Benchmark premium for your own coverage family, monthly (Allocation Situation 2; optional)" | "Monthly benchmark plan price for just the people on your return (optional)" |
| 15 | Foreign tax credit (`form-foreign-tax-credit.component.ts:275`) | "Is this income from U.S. produced inventory sold outside the United States and treated as foreign source under section 904(b)(6)?" | Move to Less common: "Is this income from selling goods you made in the U.S. to buyers abroad?" |
| 16 | same (`:192`) | "Adjusted basis of all your investment assets" | "What you paid for all your investments (only needed if you deduct investment interest)" - show only then |
| 17 | same (`:180`) | "Do you credit foreign taxes when they accrue, instead of when paid?" | "Count foreign tax in the year you paid it (most people) or the year it was owed?" with "Paid" preselected |
| 18 | same (`:236`) | "2025 excess limit for this category (if that return wasn't prepared here)" | "Unused room for foreign tax credit from 2025 (from your 2025 Form 1116)" |
| 19 | Suspended passive losses (`form-passive-activity-carryforward.component.ts:430`) | "Is any of your investment in a passive K-1 activity not at risk?" | "Is there money in one of these businesses that you could not lose - for example a loan you don't have to repay yourself?" |
| 20 | same (`:201`) | "...: treat the deduction for half of the self-employment tax from this partnership as a passive deduction (Form 8582)?" | Decide it from the K-1; if a choice remains, put it in Less common with an example |
| 21 | same (`:250`) | "Qualified part of that loss allowed this year (Form 8995 line 3) - optional" | Less common: "Part of that loss that came from the business's regular operations" |
| 22 | Investment interest (`form-interest-expense.component.ts:285`) | "Net capital gain part of that gain" | "Of that gain, the part taxed at the lower capital gains rates (leave blank - we work it out)" |
| 23 | same (`:117`) | "Do you want to include qualified dividends or net capital gain in investment income?" | "Give up the lower tax rate on some dividends or gains so more interest can be deducted this year? (We show which is better.)" |
| 24 | Additional deductions (`form-additional-deductions.component.html:55`) | "Were the tips earned in (or working for) a business in health, law, accounting, actuarial science, performing arts, consul..." | "What kind of business were the tips from?" pick list; the app decides |
| 25 | same (`:159`) | "Did you receive qualified overtime pay in 2026 (overtime the FLSA requires)?" | "Were you paid extra for overtime in 2026 (for example time-and-a-half)?" |
| 26 | same (`:141`) | "Net income of the business the tips came from (limits its tips)" | Figure it from Business income (the note already says "figured for you"); remove the box |
| 27 | Standard or itemized (`sd-other.component.ts:68`) | "Did you report income of someone who died (IRD) on which federal estate tax was paid?" | "Did you inherit income (such as a retirement account) from an estate that paid federal estate tax?" |
| 28 | same (`sd-casualty.component.ts:152`) | "A Ponzi-type scheme using the Rev. Proc. 2009-20 safe harbor?" | "Was it a Ponzi scheme, and do you want the IRS's simplified way to claim it?" |
| 29 | same (`sd-taxes.component.ts:61`, `:127`) | "Deduct state and local" + "Income taxes / General sales taxes"; "Other nontaxable income" | "Which is larger for you: state income tax or sales tax? (We compare for you.)"; "Income you got that isn't taxed (for the sales tax table), such as ..." |
| 30 | Home office (`form-home-office-actual.component.ts:165`, `:206`) | "Gain from the business use of the home, less other losses"; "Smaller of the home's adjusted basis or value" | Less common; "What the home cost you (plus improvements), or what it was worth when you started using it for work - whichever is less" |

Runners-up (same disease): "QMID (i)" / "QMID (ii)" and "Electrical panels and circuits (enabling property)" (Home energy
`:218`, `:237`); "Form 3468, Part II - line 1a" ... 45 options (General business credit `:29-72`); "Incremental cost" with
placeholder "Blank: $7,500" (Clean vehicle `:191`); "2026 excluded income added to AGI (lines 1b-1d)" (`:101`); "Interest on
the covered loan, if figured yourself" (Mortgage interest credit `:150`); "Outstanding principal (BAB: interest payable)" (Bond
credit); "Is its placed-in-service date set by the 80/20 rule?" (Carbon oxide `:207`); "Other line 17 deductions" + "What it
is" (`sd-other.component.ts:34`); "Other plan contributions not on a Form W-2" (Retirement savings `:118`); "Schedule A line
13g (can ... be claimed as a dependent?)" shown as a note on Clean vehicle (`:229` - the reference is to Form 8936 Schedule A,
which a reader will take for the itemized deductions schedule).

### DE-24 "(line n)" is part of the visible label on about 150 fields and titles
- **Screen(s):** Form 8990 (26 label lines), own-business config (23), Home energy (19), Home office (15), Small employer plan
  (8), Form 8283 (6), Fuel tax (6), Mortgage interest (6), Standard or itemized parts (26 incl. section titles and the K-1
  box), Premium tax (3), QBI (3), Prior-year minimum tax (3 + the bare-line labels), Bond (2), Clean vehicle (1).
- **Kind:** Language | **Severity:** Medium
- **What the user sees:** "Solar electric property (line 1)", "Operating expenses not deducted last year (line 25)", "Tax family
  size (line 1)", "Certificate credit rate (line 2)".
- **Why it hurts:** checklist item 1 keeps line numbers out of subtitles; here they are in the labels. They help a preparer and
  are noise for the target user; they also go stale when the IRS renumbers a form (the code base has several records of that).
- **Suggested direction:** drop them from labels; show them in the help popup ("This goes on Form 5695 line 1").
- **How many screens share it:** 22 files / 20 screens.

### DE-25 Yes/No labels that are not questions, and gates that ask for a decision instead of a fact
- **Screen(s) / text:** Research credit: "Elect the reduced credit under section 280C? (item A)", "A member of a controlled
  group or business under common control? (item B)", "An eligible small business (average annual gross receipts of $50
  million or less for the 3 prior years)?", "Qualified research expenses in each of the 3 prior years?"; Small employer
  health rows: "Seasonal, 120 or fewer days?", "Enrolled in the coverage you provided?"; Casualty rows: "Owned more than a
  year?", "A 2027 disaster loss you choose to deduct on this return?"; facility screens: "Elect to have this facility's credit
  paid to you (elective payment)?"; Foreign tax: "Claim the credit without Form 1116?", "Use the simplified method from this
  year on?"; gates: "Are you claiming an education credit ...?", "Do you want to claim the credit for the elderly or
  disabled?".
- **Kind:** Language | **Severity:** Medium
- **Why it hurts:** fragments read like form captions; "are you claiming" asks the user for the conclusion the app should
  reach; elections are offered with no hint of which answer is better (checklist item 20: the compute should say when an
  election lowers the tax).
- **Suggested direction:** full questions about facts ("Did you pay college tuition in 2026?"); for each election show the
  recommended answer and what it changes in dollars.
- **How many screens share it:** 9.

### DE-26 Money has no currency sign; years, months and counts share one plain number box
- **Screen(s):** all. Money boxes are `p-inputNumber mode="decimal"` with placeholder "0.00" and no "$" (0 uses of
  `mode="currency"` or a prefix in the section). Percent boxes do carry a "%" suffix everywhere I checked (the shared amount
  templates and `sd-amount kind="percent"`) - consistent, good - but four labels repeat the unit in words as well ("Business
  or investment use %", "Credit rate %", "... paid (%)") while the others do not.
- **Kind:** UI | **Severity:** Low
- **What the user sees:** a money box and a count box look the same until typed in ("Gallons", "Nights", "Miles driven for
  medical care", "Full-time employees in 2025", "Tax family size (line 1)" beside dollar amounts in the same row). Years are
  typed into number boxes ("Tax year it arose", "Year of the IRS final decision", "Model year", "Year of birth") - some with a
  "YYYY" placeholder, some with none, one as a pick list ("Year you reported the income"). Months: "Months lived with ... in
  the United States" has placeholder "0-12"; "Its months in 2026" has "12".
- **Why it hurts:** in a three-column row mixing dollars, a count and a percent, only the percent says what it is.
- **Suggested direction:** three shared inputs - money (leading $, right-aligned), percent (trailing %), whole number with a
  unit word (" nights", " gallons") - and one way to ask for a year (a pick list of the allowed years).
- **How many screens share it:** 34 for the missing "$"; year input varies on 7 screens.

### DE-27 Placeholders carry rules the user needs after typing
- **Screen(s) / text:** "Blank: $7,500" and "Required" (Clean vehicle incremental cost), "Figured from the return", "Blank:
  half" (Self-employed Marketplace share), "Blank: all of it" (Home office), "All of box 1a" (Foreign tax), "Same as carried
  over", "Figured from Schedule D" (Investment interest), "Blank = last year's return here" (Foreign tax), "Same as this year"
  (two selects), "Not needed with the Form 1098-C" (Form 8283 VIN), "Only for a payment or transfer election" (Alternative
  fuel), "Both of us (50/50)" (who paid).
- **Kind:** UI / A11y | **Severity:** Low
- **Why it hurts:** a placeholder vanishes on the first keystroke and is low-contrast; it is the only place the "leave blank
  and we do X" rule is written.
- **Suggested direction:** put the rule in a short hint line under the box (or show the figured value as read-only text with
  "Change"); keep placeholders for format examples only.
- **How many screens share it:** 9.

### DE-28 Values taken from statements: three good patterns, not used everywhere, and worded differently
- **Good:** "Counted for you:" + a list with links (Retirement savings); "Added for you:" (Foreign tax); "counted
  automatically" (Additional deductions tips); "Filled in from the Form 1098-T. Check it."; "We answered Yes because a Form
  1097-BTC is entered"; "(matched by name)".
- **Inconsistent wording for the same idea (from code):** "Counted for you" / "Added for you" / "counted automatically" /
  "added for you" / "is added for you" / "figured for you" / "brought in for you" / "The credit is figured from" / "Already
  counted" (QBI section title) / "Left blank, the ... is used" / "When last year's return was done here and these are blank,
  they are filled from its Form 8396".
- **Missing:** carryover boxes on 8 screens say they will be filled from last year's return *if blank* but never show the
  imported amount (Mortgage interest, DC credit, QBI, Prior-year minimum tax, Home energy, Standard or itemized charity
  carryover, Investment interest, General business credit); only Suspended passive losses shows it ("... $X not allowed ...
  on your 2025 return here. It is used because the box is blank."). Standard or itemized does not show the mortgage interest
  or state tax totals it adds from Forms 1098 / W-2 next to the boxes ("State and local income tax withheld on your Forms
  W-2, W-2G and 1099 is added for you." - no amount).
- **Kind:** UX / Trust | **Severity:** Medium
- **Why it hurts:** "is added for you" without the number forces trust and invites double entry; "leave blank to import" is a
  hidden rule.
- **Suggested direction:** one shared "From your statements" block: the amount, where it came from (links), and "Add an
  amount that isn't on a statement"; show imported carryovers as a filled, tagged value.
- **How many screens share it:** 14.

### DE-29 One help entry shared by many different fields
- **Screen(s):** Carbon oxide (`help: 'industrial'` on 8 questions, `'equipment'` on 8, `'notSupported'` on 4), Advanced
  manufacturing (`'facility'` x5, `'units'` on every unit line, `'vessels'` x4), Home office (`'carryover'` x4, `'casualty'`
  x5), Additional deductions (`'vehicle'` x3, `'deductedElsewhere'` x3, `'refinanced'` x3), Home energy (`'partI'` x4),
  Prior-year minimum tax, Education (`'institution'` on every school field), Form 5405 (`'partIII'` x3), QBI (`'manual'` x3,
  `'patron'` x2).
- **Kind:** UX | **Severity:** Low
- **What the user sees:** the info icon beside "Latitude" and the one beside "EPA e-GGRT ID number(s), if available" open the
  same popup; the popup cannot be about the field that was clicked.
- **Why it hurts:** help that does not answer "what do I type in *this* box" trains users to stop clicking it. (Help icons
  themselves are present in the shared yes/no and amount templates of the screens I spot-checked - Premium tax credit, Fuel
  tax, Small employer plan, Suspended passive losses, Education, Home energy, Form 8283. I did not verify icon presence
  question by question.)
- **Suggested direction:** one help per question, opening at that question's paragraph; where a plain label needs no help,
  no icon.
- **How many screens share it:** 9.

### DE-30 No required marks and no examples on the fields that need them
- **Screen(s):** all - 0 required markers in the section (only two unrelated `required` strings). Save reports "Saved. Still
  to answer: ..." (all 34) - good, but it is the only signal and it disappears.
- **Kind:** UX | **Severity:** Medium
- **What the user sees:** optional and needed boxes look the same; "optional" is written in some labels ("Value just before
  (optional)", "Aggregation group (optional)", "(if any)", "if known") and not in others.
- **Suggested direction:** mark the few needed fields, or mark the optional ones consistently with one tag; keep the "Still to
  answer" list visible at the top of the screen until it is empty, each entry a link to its question.
- **How many screens share it:** 34.

---

## F. Language

### DE-31 Notes written for a preparer
- **Screen(s) / text:**
  - Form 8990: "From each Schedule K-1 that reports section 163(j) excess items. Only that partnership's own excess taxable
    income and excess business interest income free its excess business interest expense."
  - Suspended passive losses: "Enter each activity's loss not allowed in 2025 - Form 8582 Part VII, column (c), of the 2025
    worksheets."
  - QBI: "For each Schedule K-1 enter the figures from its Statement A (section 199A). Businesses may be combined above the
    threshold by giving them the same aggregation group."
  - Fuel tax: "Not prepared here: lines 6-8, 13, 15 and 16 (claims by registered ultimate vendors, credit card issuers,
    emulsion blenders and exporters of dyed fuels, each with an IRS registration number) and the reduced bus rate (type of use
    5) on lines 11 and 14."
  - Standard or itemized: "Your Form 1098 box 2 shows more than $750,000 of mortgage principal. Only the average balance for
    the year decides whether part of the interest is not deductible (Pub. 936, Part II): enter the December 31 balance (it is
    averaged with box 2) or the average."; the territory note ("Most deductions are divided by the share of your income the
    U.S. taxes ...").
  - Form 8283: "Valued at $500 or less, it is listed in Form 8283 Section B Part III (Taxpayer (Donor) Statement) - sign that
    statement before you file."
  - Education: "Form 8863 has room for two schools; the IRS asks for an additional page 2, completed only through line 22,
    for the others."
  - Premium tax credit subtitle and Clean vehicle "The 2026 modified AGI is figured from the return".
- **Kind:** Language | **Severity:** Medium
- **Why it hurts:** "section 163(j) excess items", "modified AGI", "Statement A", "Part VII, column (c)" are not words an
  ordinary filer has. Several notes describe how the form is laid out, which the user never needs.
- **Suggested direction:** notes say what to do and what happens, in one sentence; form mechanics move to help. Add a small
  shared glossary for the unavoidable terms (basis, carryover, passive, adjusted gross income) reachable from any label.
- **How many screens share it:** 12.

### DE-32 Internal or leftover wording shown to users
- **Screen(s) / text:** "(an older entry - better listed above)", "(an older entry - counted as cash)", "Your share, if
  already figured (an older entry)", "Total foreign tax (an older entry - better split above)" (Standard or itemized, Foreign
  tax); "Saved before as one line: ... It is in the street box - split it into the parts." (Home energy); "Saved as ... Pick
  who the student is" (Education); "Answers saved here for 2026 are not used. Reset clears them." (Form 5405); "Family Head"
  as a radio option and in "the Family Head's amount"; "the application doesn't prepare them" (hydrogen / carbon, Form 7220);
  "(not found - pick again)", "(no longer entered)", "(no Schedule K-1 this year)".
- **Kind:** Language | **Severity:** Low (the product is not in production, so "older entry" boxes should not exist at all)
- **Suggested direction:** remove the legacy boxes now (no production data to keep); replace "Family Head" in sentences with
  the person's name, which the screens already have.
- **How many screens share it:** 8.

### DE-33 Different words for the same thing across screens
- **Carried amounts:** "carried over from" (Home energy, Investment interest, Home office), "carried forward" (QBI, Mortgage
  interest, DC credit, Prior-year minimum tax), "carryover" (Standard or itemized charity), "carryforward" (Form 8990),
  "Unused credit(s)" (DC credit title, General business credit), "Suspended" (sidebar: "Suspended passive losses"), "not
  allowed last year" (Electric vehicle), "not deducted last year" (Home office).
- **Last year:** "2025" (computed) on most; "last year" / "last year's return" on Home office, Electric vehicle, several
  notes; "earlier years" - the checklist (item 19) asks for years, not relative terms.
- **The screen about itemizing is named four ways in links:** "Standard or itemized deductions", "Standard deduction"
  (Education, Clean vehicle), "Deductions" (Mortgage interest credit x2), "Schedule A" (Foreign tax radio "Deduct them on
  Schedule A").
- **The other person:** "the Family Head's", "{name}'s", "you / your spouse", "the filer" ("Owner's name, if not the filer").
- **Kind:** Consistency / Language | **Severity:** Low
- **How many screens share it:** 15.

---

## G. UI from code (not seen live)

### DE-34 Every screen redefines the same grid under its own class name
- **Screen(s):** 30 components each declare `.form-view .row.<xx>-row { grid-template-columns: repeat(3, minmax(0, 1fr)) }`
  with a private prefix (`ad-row`, `nc-row`, `bi-row`, `sd-row`, `ho-row`, `ec-row` (used by two screens), `hb-row`, `pl-row`,
  `gbc-row`, `cfe-row`, `ii-row`, `mtc-row`, `cv-row`, `af-row`, `bc-row`, `ev-row`, `ftc-row` (two screens), `ch-row` (three
  screens), `sp-row`, `ob-row`, `mic-row`, `dc-row`, `ptc-row`, `qbi-row`, `sc-row`, `eic-row`).
- **Differences that leak out:** 3 columns on 25 components, **2 columns** on 5 (Clean hydrogen, Carbon oxide, Advanced
  manufacturing, Small employer plan, own-business x4); row bottom margin `0.85rem` on 20 and none on 10 (Additional
  deductions, Form 8283, Form 8990, Self-employed, Home office, Education, Home energy, Form 5405, Suspended passive losses,
  General business credit, Foreign tax, Retirement savings, Earned income); Elderly adds `margin-top: 0.5rem`; the shared
  default (`styles.scss:255`) is `repeat(auto-fit, minmax(240px, 1fr))` with a `1.1rem 1.5rem` gap while Standard or itemized
  uses `gap: 0 1rem`.
- **Kind:** UI / Consistency | **Severity:** Medium
- **What the user sees:** a fixed three-column grid means a lone amount takes one third of the row and long labels wrap to 2-4
  lines above a short box (e.g. "Average balance for the year (blank: averaged with Form 1098 box 2)", "Share of the
  Marketplace premium for this business, if both of you are self-employed"), pushing boxes in the same row out of line
  unless the row aligns to the bottom (it aligns `start`). Vertical gaps between rows differ from screen to screen.
- **Suggested direction:** one shared row utility (`row-3`, `row-2`, `row-1`) in `styles.scss`; label above box with a fixed
  two-line label area or bottom alignment; a full-width variant for long questions.
- **How many screens share it:** 30 components.

### DE-35 Note, warning and list styles are local copies with different colours
- **Screen(s):** four note classes are in use - `pointer-note` (12 components, defined locally, `#475569`),
  `section-instructions` (shared, `styles.scss:248`, colour `#94a3b8`, 0.85rem; 26 components), `auto-answer-note` (15),
  `field-warning` (12, local, `#b45309`) - plus `section-instructions warn` (6), `warning-note` (Fuel tax), `info-note`
  (medical part). The same kind of sentence ("X is added for you", "enter it on Y") is a `pointer-note` on one screen and a
  `section-instructions` on the next.
- **Kind:** UI / A11y / Consistency | **Severity:** Medium
- **What the user sees:** instruction text in light grey `#94a3b8` on white on 26 components - about 2.6:1 contrast, below the
  4.5:1 needed for 13.6 px text - and darker slate on the other 12; amber warnings in two markups.
- **Also local in each file:** `.radio-group`, `.radio-option`, `.row-card`, `.section-remove`, `.toolbar-button`,
  `.section-actions`, `.statement-rows` (the whole app: `.radio-group` is defined in 93 form components, `.toolbar-button` in
  56, `.row-card` in 30).
- **Suggested direction:** move these into `styles.scss` as four named blocks - hint, "from your statements", notice, warning -
  with icons and AA contrast; delete the local copies.
- **How many screens share it:** 31 components.

### DE-36 Deviations from shared controls
| Deviation | Screens | Count |
|---|---|---|
| Native `<input type="checkbox">` instead of `p-checkbox` | General business credit ("A passive activity credit (Form 8582-CR)"), Premium tax credit month boxes (24 boxes) | 2 |
| Month pickers built two ways | Self-employed (`p-checkbox` grid, 6 columns, 3 groups) vs Premium tax credit (native boxes with 3-letter labels) | 2 |
| Free-text `<textarea>` for a list of addresses ("one address per line") | Home energy (2) | 1 |
| Date typed as text | none found - all 20 date fields use `<app-date-input>` | 0 (good) |
| Add button class | `toolbar-button` everywhere except own-business (`btn-secondary`) | 4 screens differ |
| Remove button | `section-remove` (red outline pill) on 21 components; `toolbar-button remove` (General business credit); a grey `section-clear` pill labelled "Remove" (own-business x4); "Remove vessel" (Advanced manufacturing) | 6 screens differ |
| Remove without confirmation | own-business rows (`form-own-business-credit.component.ts:269`), Form 8990 partnerships / S corporations (`form-form-8990.component.ts:254`), Advanced manufacturing minerals and vessels (inline `splice` in the template) | 6 screens |
| Row without its own Clear | Form 8990 rows, Mortgage interest "other certificates", Standard or itemized row-cards, General business credit, Self-employed LTC rows | 5 |
| Section without Clear | "Forms 1097-BTC", "Bonds without a Form 1097-BTC", "Vehicles", "Refueling property", "Foreign income and tax not on a statement", "Other mortgage credit certificates", "Your basis in a partnership", "Your stock basis in an S corporation", the territory section, "Without a qualifying child" | 10 sections on 8 screens |
| SSN / EIN inputs | `appTin` on 10 components; Earned income credit child SSN uses `appDigitFormat` instead; own-business "EIN for employment taxes" is a plain text box (config `kind: 'text'`) | 2 differ |
| Show/hide eye on an SSN | Education, Earned income, hydrogen / carbon / manufacturing owner TIN have it; Premium tax "Other taxpayer's SSN", Standard or itemized "Seller's SSN or EIN" and investment-theft operator TIN, Alternative fuel "Owner's TIN" - not seen in the outline | 3-4 differ (verify) |
| Latitude / longitude | three implementations (Alternative fuel `coordinate` template, hydrogen inline, carbon / manufacturing `number` template) | 4 screens |
| Select placeholder | "Select" on most; "Select or type" (Form 8283), "Choose a business", "Choose the county", "The business's county", "Select the Part IV line", none (Premium tax region, Standard "Deduction") | 7 variants |

- **Kind:** Consistency / UI | **Severity:** Medium (Remove without confirmation: High for data loss on 6 screens)

### DE-37 Section box inside section box, and grey-on-white density
- **Screen(s):** Suspended passive losses renders `section.section.row-card` inside a `section.section` (a full card inside a
  card); Foreign tax nests `row-card` > `row-card country-card`; Additional deductions renders each vehicle as a sibling
  top-level section after an empty "Car loan interest" section that holds only the yes/no.
- **Kind:** UI | **Severity:** Low
- **What the user sees (from the CSS):** sections are white cards with a 1 px border, 1 rem radius, 1.25/1.5 rem padding and
  1.5 rem between them; inner cards have 0.6 rem radius and 0.75/0.9 rem padding - two radii and two paddings on one screen;
  labels are 0.8 rem (12.8 px) semibold slate.
- **Suggested direction:** one card level; inner items separated by a rule or a tinted header strip rather than a second
  border; body label at 14 px.
- **How many screens share it:** 3 for nesting; label size is section-wide.

### DE-38 Screen header is consistent - keep it
- 34 of 34 screens use `form-card` > `form-header` `<h3>Title (person)</h3>` > `<p class="instructions">` subtitle >
  `status-banner` > `form-view` > shared `form-actions`. No screen has its own Save bar, a wizard, a year tag or a "Ctrl+S"
  hint. All confirm before Clear, Reset and (except DE-36) Remove.
- One wording slip: screen title "Small employer health insurance **premiums** credit (Form 8941)"
  (`own-business-credit-config.ts:113`) vs sidebar "Small employer health insurance credit (Form 8941)" (shell `:1110`); and
  screen titles drop the form number the sidebar shows, except the four own-business screens, which keep it.
- **Kind:** Consistency | **Severity:** Low

---

## H. Actions

### DE-39 "Saved. Still to answer ..." fires on screens the user answered No to, and Clear sits on one-question sections
- **Screen(s):** all 34 use save-partial with a "Still to answer" list (good). From the Electric vehicle component
  (`:206-216`): an untouched gate yields "Saved. Still to answer: whether there is a released credit." The same shape is in
  every gated screen.
- **Kind:** UX | **Severity:** Low
- **Why it hurts:** on 20+ rare screens the honest state is "does not apply"; a warning-toned "Still to answer" on Carbon
  oxide sequestration teaches the user to ignore the warning. There is no "This doesn't apply to me" one-click that marks the
  screen done.
- **Also:** success "Saved" clears itself after 2.2 s; the warning stays - fine, but the list is prose joined by ";" rather
  than links to the questions.
- **Suggested direction:** an untouched optional screen is not "to answer"; offer "Doesn't apply" on the menu item; make the
  list clickable.
- **How many screens share it:** 34.

### DE-40 Reset, Clear, row Clear and Remove - four destructive actions close together
- **Screen(s):** every repeated card that has both ("Clear" grey pill + "Remove" red pill side by side in the card header) -
  Additional deductions vehicles, Form 8283, Home office, Education, Home energy items, Clean vehicle, Alternative fuel, Bond,
  Premium tax, Foreign tax (category and country), Earned income, facility screens (16 screens); plus section Clear above and
  Reset below.
- **Kind:** UX | **Severity:** Low
- **Why it hurts:** "Clear" (empty this card but keep it) vs "Remove" (delete the card) is a fine distinction with two small
  adjacent pills; all four actions say "cannot be undone".
- **Suggested direction:** keep Remove on cards; drop per-card Clear (removing and adding again does the same); keep one
  section-level Clear only where a section has more than three inputs; offer Undo for a few seconds instead of a blocking
  confirm.
- **How many screens share it:** 16.

---

## I. Per-screen mini-review (34 screens)

Counts are (possible questions / shown on first open / reading words, from the CSV).

1. **Additional deductions (Schedule 1-A)** - `additional-deductions-taxpayer / -spouse / -dependent`,
   `form-additional-deductions.component.html:1-330` (32 / 3 / ~740)
   - Three separate deductions and a senior note on one screen; the name says none of them.
   - Tips part can show three statement lists (Forms W-2, Forms 1099 with mixed codes, Forms 1099 marked as tips), each row
     with its own input ("Of the $X code TP tips from ..., the part received in the tipped occupation(s)").
   - The user is asked to check an IRS web list ("IRS.gov/TippedOccupations") and to classify the business as a "specified
     service" one.
   - Overtime asks the user to type "Qualified overtime on Form W-2 (box 12, code TT)" although the note says the Forms W-2
     are on file - the tips part reads code TP itself; overtime should too.
   - Car loan: six yes/no conditions per vehicle; good live verdict text (`vehicleExcluded`).
   - "Who can take them" section has no questions - only notes; shown first, before anything is asked.
2. **Noncash charity (Form 8283)** - `form-8283`, `form-form-8283.component.ts:41-304` (31 / 1 / ~460)
   - Clear gate; good per-gift verdict note and live Section A / B routing.
   - Each gift: 11 always-asked boxes in one grid, then up to 13 more; "Section B, Part II" block has six text boxes with line
     numbers.
   - Totals must also be typed on Standard or itemized deductions (DE-11).
   - "How you got it" / "How the value was found" are editable selects ("Select or type") - a control used nowhere else in
     the section.
   - Family Head tab only; a spouse's gifts are entered there via "Given by".
3. **Business interest limit (Form 8990)** - `form-8990`, `form-8990-spouse`, `form-form-8990.component.ts:80-198` (36 / 1 / ~310)
   - Gate packs two tests and the phrase "Are you limited".
   - After Yes: 22 boxes that are the form lines, in three sections; several could be read from the return (taxable income,
     QBI deduction, depreciation) - the checklist notes why some stay typed, but the screen does not say which.
   - Partnership rows typed by hand (name, EIN) though Schedules K-1 are on file.
   - Row Remove has no confirmation.
4. **Self-employed health insurance and retirement plans** - `se-deductions-*`, `form-se-deductions.component.ts:80-245` (20 / 1 / ~280)
   - Best sidebar label in the section (plain words, no form number).
   - "Months with an employer plan" shows three 12-month tick grids to everyone; ask "Could you have joined an employer's
     health plan in any month?" first.
   - S corporation question appears before the common premium amount.
   - Retirement plans: three clear boxes; no hint of the limit or that it is figured.
5. **Home office (Form 8829)** - `home-office-actual-*`, `form-home-office-actual.component.ts:87-263` (42 / 1 / ~370)
   - Gate is auto-answered with a note (good) but asks the user to know "actual expenses (not the simplified method)".
   - Expense grid (label / Direct / Indirect) is the right control; column heads "Direct - the office only", "Indirect - the
     whole home" are clear; mortgage interest direct box is disabled with no visible reason.
   - Carryover asked twice (DE-11); line numbers in 15 labels.
   - 1993 binding-contract and "qualified production property" questions are conditionally shown - good.
6. **Education credits (Form 8863)** - `education-credits-*`, `form-education-credits.component.ts:100-470` (48 / 1 / ~720)
   - Good: students picked from household people; SSN read, not typed; 1098-T matched and shown; MFS stop message; age for the
     refundable part read from the date of birth.
   - Long: school name, EIN, street, city, state, ZIP, two 1098-T yes/no per school, per student - most of it on the 1098-T.
   - "Credit" select makes the user choose between American opportunity and lifetime learning; the four AOTC questions
     decide it - ask those and choose for them (the screen already offers "Use the lifetime learning credit").
   - "Credit denied before" section is open to everyone at the bottom.
   - Gate asks "Are you claiming an education credit ...?".
7. **Home energy credits (Form 5695)** - `energy-credit-*`, `form-energy-credit.component.ts:77-382` (52 / 1 / ~560)
   - 2026 reality (carryover only) is hidden behind the old name; see DE-10.
   - When costs do count (older years): sensible topic sections ("Insulation, doors and windows"), knock-out questions first.
   - "QMID" appears in 3 places with only "4 letters or digits" as explanation; "enabling property".
   - Address block built from a parts list; free-text "one address per line" boxes for extra homes.
8. **Homebuyer credit repayment (Form 5405)** - `form-5405-*`, `form-form-5405.component.ts:41-150` (9 / 0 / ~160)
   - Not listed for 2026 (correct). For older years it explains the end of the repayment plainly.
   - If it is ever opened for 2026 it shows "Answers saved here for 2026 are not used. Reset clears them." - internal wording.
9. **Suspended passive losses (Form 8582)** - `passive-activity-carryforward-*`,
   `form-passive-activity-carryforward.component.ts:103-346` (18 / 3 / ~350)
   - Nine sections; only the first is gated. Four more appear only from K-1 facts (good), but "K-1 rental real estate",
     "Amount at risk" and two "basis" sections show to everyone.
   - Sidebar name ("Suspended passive losses") covers only the first of five subjects on the screen (also at-risk, basis,
     disposals, self-employment tax).
   - Good: activities come from the K-1s; last year's at-risk amount is shown with "It is used because the box is blank."
   - Heavy jargon: "at risk", "basis", "fully taxable transaction to an unrelated party".
10. **General business credit (Form 3800)** - `general-business-credit-*`, `form-general-business-credit.component.ts:111-189` (4 / 1 / ~80)
    - Really "unused business credits from earlier years"; name it so.
    - Credit select lists 45 form numbers with no credit names.
    - Own card (`carry-card`), own Remove style, native checkbox.
11. **Credit for the elderly or disabled (Schedule R)** - `elderly-disabled-credit-*`, `form-elderly-disabled-credit.component.ts:42-186` (9 / 1 / ~230)
    - Good: age line from the date of birth with a link; gate auto-answered with reason; disability questions hidden for 65+.
    - Shown to every age and income; gate asks "Do you want to claim ...".
    - Spouse copy note: "answer Yes there too, or your spouse's answers here aren't used" - a trap the app should close itself.
12. **Investment interest (Form 4952)** - `investment-interest-expense-deduction(-spouse)`, `form-interest-expense.component.ts:55-181` (19 / 1 / ~300)
    - Clear gate in plain words.
    - One very long note (about 70 words) explains what happens when two boxes are left blank.
    - The election is asked without advice; "Where the deduction goes" asks three allocation questions most people answer No.
    - Form id lacks the `-taxpayer` suffix the other 30 use (code hygiene, affects link building).
13. **Prior-year minimum tax credit (Form 8801)** - `prior-min-tax-credit-*`, `form-prior-min-tax-credit.component.ts:46-160` (24 / 1 / ~200)
    - Gate is fine; everything after it is a transcription task from last year's Form 6251 / 8801 with bare line labels.
    - Should be fed by last year's return here or the uploaded last-year return; today only line 26 is imported.
    - Section "Capital gains and foreign income in 2025" asks three yes/no about last year's forms.
14. **Clean vehicle credit (Form 8936)** - `clean-car-credit-*`, `form-clean-car-credit.component.ts:73-270` (30 / 1 / ~450)
    - Cutoff note contradicts the invitation to enter (DE-10).
    - "Income limit" section appears with two "modified AGI" boxes before the vehicle.
    - First field per vehicle is a select "New, previously owned or commercial" - good routing; commercial path (GVWR,
      section 179, incremental cost) belongs on a business screen.
    - 11 inline "no credit" warnings but the card stays open (DE-21).
15. **Alternative fuel vehicle refueling credit (Form 8911)** - `alt-fuel-credit-*`, `form-alt-fuel-credit.component.ts:59-210` (22 / 1 / ~200)
    - Good plain gate ("an electric vehicle charger ...").
    - Latitude / longitude and an 11-digit census tract GEOID asked of a homeowner, with no lookup link in the label.
    - The credit amount from a K-1 is the first box after the gate, before any property.
    - Business-only fields correctly hidden until business use % > 0.
16. **Credit for tax credit bonds (Form 8912)** - `bond-credit-*`, `form-bond-credit.component.ts:87-262` (18 / 1 / ~240)
    - Good: gate answered from statements; statements listed with links; figured credit shown ("Left blank, the credit is ...").
    - Rare; "CREB", "BAB" unexplained in labels; bond dates x4 in one grid.
17. **Electric vehicle credit (Form 8834)** - `electric-vehicle-credit-*`, `form-electric-vehicle-credit.component.ts:34-91` (3 / 1 / ~50)
    - See DE-4; candidate to merge into a carryovers screen.
    - Two alternative boxes joined by "Or:" in a label.
18. **Fuel tax credit (Form 4136)** - `fuel-tax-credit-*`, `form-fuel-tax-credit.component.ts:98-279` (72 / 1 / ~480)
    - Best gate wording in the business group (gives three examples); the home-kerosene path is short.
    - Business path shows every fuel line with rate and "type of use" - a pick "Which fuels did you use?" first would cut it.
    - Activity "tabs" are toolbar buttons - a pattern used nowhere else.
    - The "Not prepared here" note is unreadable for the audience.
19. **Clean hydrogen production credit (Form 7210)** - `clean-hydrogen-credit-*`, `form-clean-hydrogen-credit.component.ts:69-251` (20 / 1 / ~200)
    - Clear for a producer; should not be in an ordinary filer's menu (DE-2).
    - Two-column grid, unlike the three-column norm; shows a running "Credit (Form 7210 line 12): $..." (good).
20. **Carbon oxide sequestration credit (Form 8933)** - `carbon-oxide-sequestration-credit-*`, `:86-313` (58 / 1 / ~420)
    - About 55 questions in one facility card under six paragraph sub-headings; needs collapsible parts.
    - Four "Other situations" questions share the help key `notSupported` - a Yes presumably means the app cannot do it; the
      question should say so.
21. **Advanced manufacturing production credit (Form 7207)** - `advanced-manufacturing-credit-*`, `:67-246` (51 / 1 / ~420)
    - Every component line of the form as a box with unit and rate in the label.
    - Minerals and vessels rows are removed without confirmation; "Remove vessel" wording differs.
22. **Small employer retirement plan credits (Form 8881)** - `small-employer-plan-credit-*`, `:100-246` (22 / 1 / ~310)
    - Good pattern: one gate, then one yes/no per credit part that reveals its fields; running totals shown.
    - "2026 is which year of the startup costs credit" - awkward; ask "What year did the plan start?".
    - Section titles carry "(Part I, section 1)".
23. **Credit for increasing research activities (Form 6765)** - `research-credit-*`, `form-own-business-credit.component.ts:37-185` + config `:170-224` (21 / 1 / ~330)
    - Section titles "Items A and B", "Other information (Section E)".
    - Yes/no fragments instead of questions; "Which credit" select between methods with no advice.
24. **Disabled access credit (Form 8826)** - `disabled-access-credit-*`, config `:65-84` (6 / 1 / ~70)
    - Short and plain; one of the few screens an ordinary small-business owner could finish unaided.
25. **Empowerment zone employment credit (Form 8844)** - `empowerment-zone-credit-*`, config `:86-111` (7 / 1 / ~70)
    - Employee rows; Remove is a grey "Clear"-styled pill with no confirmation.
26. **Small employer health insurance credit (Form 8941)** - `small-employer-health-credit-*`, config `:113-168` (19 / 1 / ~200)
    - Title mismatch with the sidebar (DE-38); first section "Lines A-C".
    - Employee row has up to 10 columns in a 3-column grid, including two yes/no radios inside the grid.
27. **Mortgage interest credit (Form 8396)** - `mortgage-interest-credit-*`, `form-mortgage-interest-credit.component.ts:54-256` (27 / 1 / ~320)
    - Good: eligibility first; later sections hidden when not eligible; interest falls back to the deductions screen.
    - Carryforward labels are line references to last year's form ("2023 credit (line 16 of the 2025 Form 8396)").
    - "Other mortgage credit certificates" has an 80-word note.
28. **District of Columbia homebuyer credit (Form 8859)** - `carryforward-homebuyer-credit-*`, `:34-84` (2 / 1 / ~40)
    - One yes/no and one amount; auto-imported when last year was done here. Merge (DE-12).
29. **Premium tax credit (Form 8962)** - `premium-tax-credit-*`, `form-premium-tax-credit.component.ts:55-361` (25 / 1 / ~370)
    - Good: figured from Forms 1095-A with links; family size falls back to a figured value with a reason.
    - The gate should be answered by a Form 1095-A on file.
    - "Tax family", "Poverty table (line 4)", "SLCSP", "QSEHRA", "Allocation n" with three percent boxes.
    - A question whose own label says it no longer matters (remove).
    - "Married in 2026 (Part V)": the first yes/no shows only when statements exist, the second always - odd order.
30. **Qualified business income deduction** - `qbi-deduction-*`, `form-qbi-deduction.component.ts:62-230` (9 / 5 / ~280)
    - Good opening idea ("Already counted" with links) - but the title is internal; say "We work this out from: ...".
    - No gate; carryforward questions and "rare" manual boxes always open.
    - Per-K-1 boxes ask for "UBIA", "W-2 wages", SSTB - figures on the K-1's statement that the K-1 screen could hold.
31. **Standard or itemized deductions** - `standard-deductions-*`, shell `:72-103` + 9 parts (182 / 12 / ~2,090)
    - See DE-7. Structure inside each part is sound (yes/no gate, then amounts), and `sd-amount` / `sd-yes-no` are the only
      truly shared field components in the section - the model for the others.
    - Charity: 11 amount boxes by legal category ("Cash gifts to a private foundation (30% limit)", "Property put to an
      unrelated use (value)") before the common case is even separated from the rare.
    - Casualty: first item's fields sit loose in the section while items 2+ are cards - item 1 should be a card too.
    - "Deductions tied to one kind of income (territory income excluded)" and "Who paid - separate returns" are whole
      sections for narrow cases.
    - Section titles carry Schedule A line ranges; the K-1 section is titled "Schedule K-1 (Form 1041) box 11 code B".
    - Spouse copy is short (4-6 questions) - appropriate.
32. **Foreign tax credit (Form 1116)** - `foreign-tax-credit-*`, `form-foreign-tax-credit.component.ts:80-390` (34 / 3 / ~540)
    - Good: statements listed first with amounts and links; the simple case ("Claiming without Form 1116") is detected.
    - That simple case still asks two election questions in legal wording; for small amounts on statements the app could just
      apply it and say so.
    - Manual part: category cards > country cards > 6 income + 5 tax boxes twice (U.S. dollars and foreign currency) + date.
    - "The credit against the alternative minimum tax" asks a three-way history question of everyone with a choice.
33. **Retirement savings credit (Form 8880)** - `savings-credit-*`, `form-savings-credit.component.ts:47-206` (11 / 6 / ~190)
    - Best statement reuse in the section ("Counted for you:" with each W-2 line and the IRA figure).
    - No gate and no income check; inputs stay open when the person cannot take the credit.
    - "In 2027, before the return is filed" - clear; "Other plan contributions not on a Form W-2" - vague.
34. **Earned income credit** - `earned-income-credit-*`, `form-earned-income-credit.component.ts:58-290` (17 / 2 / ~320)
    - Model screen: children read from Dependents with a per-child verdict ("counted" / "not counted - reason"); age, home
      and dependent status shown as lines with links instead of questions.
    - Still no verdict for the credit itself, and shown to filers whose income rules it out.
    - "Add a child not on Dependents" opens 6 boxes + 5 yes/no - rare; fine as an add-on.
    - Dependent link is a custom `button.dep-link` rather than `form-link`.

---

## Top 10

1. **DE-1** 33 screens in one alphabetical list; the standard deduction is 32nd, industrial credits come first.
2. **DE-7** Standard or itemized shows all itemized parts (about 180 possible questions, 12 on first open) to people the
   standard deduction clearly fits.
3. **DE-2** 17 business / industrial screens are offered to every filer although the app knows whether a business or K-1 exists.
4. **DE-10** Clean vehicle, Home energy and Alternative fuel still present full entry for credits that ended (or mostly ended)
   for 2026.
5. **DE-23 / DE-24** Labels that are form lines or jargon ("Part III line 28", "UBIA of qualified property", "Poverty table
   (line 4)"); about 150 labels and titles carry a line / box / Part reference.
6. **DE-8 / DE-9** Five screens have no gate and six ignore facts the app has (income, age, statements) that settle the answer.
7. **DE-11** The same fact typed on two or three screens (noncash gifts, mortgage interest, foreign tax, vehicle details,
   "credit denied before").
8. **DE-28 / DE-21** Statement and carryover amounts are "added for you" without showing the number (11 wordings for the
   same idea), and a disqualifying answer leaves the rest of the item open on 5 screens.
9. **DE-17 / DE-34 / DE-35 / DE-36** Built consistently at the frame level, inconsistently inside: five repeated-item
   patterns, 30 private copies of the grid (2 vs 3 columns, two row gaps), four note styles (one at about 2.6:1 contrast),
   Remove without confirmation on 6 screens.
10. **DE-6 / DE-22** No Prev / Next in the section, and spouse copies come in four different shapes (pointer, supplement, full,
    personal-only).

## Proposed "ideal template" for a deduction or credit screen (in words)

1. **Menu item**: a life-event name without a form number ("College and tuition"), with a state: Not started / Doesn't apply
   / Needs an answer / Done, and - once computed - the dollar result.
2. **Title and one-sentence subtitle**: what it is worth and who gets it ("Up to $2,500 per student for college costs you
   paid in 2026"). The form name appears once, small, at the end.
3. **What we already know** (only when there is something): a tinted block listing the facts read from statements, other
   screens and last year's return, each with its amount and a link - "Form 1098-T from State University: $9,200 tuition",
   "You were 67 at the end of 2026", "Carried over from your 2025 return: $340". Always the same block, the same heading,
   the same wording.
4. **Early verdict when the facts already decide it**: "This credit isn't available on a separate return" / "Your income is
   above the limit for this credit" - then no inputs, only "Why?" help and "Something is wrong with this" to open the inputs.
5. **One gate question**, un-boxed, about a fact not a wish ("Did you pay college tuition in 2026?"), pre-answered when a
   statement proves it, with the reason shown. No = the screen is done and marked "Doesn't apply".
6. **Knock-out questions next**, each a full yes/no question; a disqualifying answer collapses the item with the reason and
   a "Change" link.
7. **The item(s)**: for anything repeatable, one shared card pattern - title line that summarises the item, Remove at top
   right (with Undo), details in two or three topic groups with plain titles; identity first, then amounts. "Add another
   ..." under the last card. More than two cards collapse to summary lines.
8. **Fields**: label above control, one line where possible, no form line numbers; shared money ($), percent (%), number /
   year, date, SSN / EIN controls; hint text under the box for "leave blank and we ..." rules; one help icon per question
   that explains that question; "optional" tag on optional fields.
9. **Less common situations**: one collapsed panel at the bottom for rare options, elections and special rules, with a
   count badge when anything inside is filled. Elections show the recommended choice and its dollar effect.
10. **Carried from earlier years**: shown as a filled value tagged "from your 2025 return", editable; asked only when there
    is no earlier return here.
11. **Result line**: once enough is answered, "Estimated credit: $1,840" or a per-item verdict, using the calculation's own
    rules.
12. **Bottom bar**: the shared bar - Prev, Reset, Save, Next - where Next goes to the next *relevant* screen; "Still to
    answer" shown as a persistent, clickable list at the top, and never for a screen that does not apply.
13. **Spouses**: on a joint return, one screen for the household with a "Whose?" picker per item where the law needs it; no
    pointer-only screens in the spouse menu.

## What I did not cover

- Nothing was viewed in the browser: real wrapping, alignment, heights, contrast as rendered, the sidebar at 1366 / 1440 /
  1920 px, focus order and keyboard use are **not verified** (contrast and wrapping remarks are from CSS values and label
  lengths).
- Help popup texts (`data/*-help.ts`, about 30 files): only subtitles of five screens were read; help quality, length and
  accuracy are not reviewed. The "question without help" remarks in DE-29 come from the template calls, not from the help
  files.
- Class logic: load, save, `normalizeForSave`, auto-answer rules, `missingAnswers` lists - read only for a handful of screens
  (Electric vehicle fully; gate getters and remove handlers on the rest). Whether each hidden answer is cleared, and whether
  every question is read by the calculation, is not checked.
- Intake YAMLs in `C:/us-tax/yamls/`: only the file list was looked at; no YAML-to-screen comparison.
- Tax correctness of any rule, limit or date quoted on the screens (the cutoffs in DE-10 are quoted from the screens, not
  checked against IRS text).
- The dependent tab's copy of Additional deductions was read as part of the shared template only (its car-loan-only branch).
- Screens outside the Deductions list even when related: Child Tax Credit settings, Credits after disallowance, Other
  payments / credits, Child and dependent care, Adoption, HSA, Income adjustments.
- Counts in the CSV are static and approximate (see Method); data-driven screens (Fuel tax, Advanced manufacturing, the four
  own-business screens) were counted from their TypeScript lists, partly by estimate.
