# Personal section, Get started and person tabs - UI/UX findings (2026-12-10)

Reviewer area: the sidebar's **Personal** section on every person tab, the five **Get started** steps, adding / removing a
spouse and a dependent (person tabs), and the dependent-tab Personal screens. Two screens the task names that are **not** in
Personal today - **Refund and amount owed** (bank details) and **Estimated tax payments**, both under *Applications* - were
read for their field-level behaviour only.

**Method.** Source only (`us-tax-ui/src/app`), every template read; no browser, no build. `screens/` and `data/` were empty
when I worked, so nothing here was seen live. Where a statement depends on how CSS resolves at run time it says
**"from code, not seen live"**. Per-screen numbers are in `data/personal_screens.csv` (21 rows).

**What "Personal" holds today** (`shell/shell.component.ts:956-973`, `1582-1590`):

| Tab | Get started (in step order) | Personal (sidebar sorts by label) |
|---|---|---|
| Family Head | Last year 1040, Prior-year carryovers, Select tax scenarios, Select statements, Your checklist | Address, Digital assets, Filing status, Identification, Presidential election campaign, Third party designee |
| Spouse | the same five | the same six (spouse copies) |
| Dependent | none | Dependent, Own children (after the first save) |

There is no health-coverage, bank or estimated-payment screen in Personal. Health coverage is only the Premium tax credit
screen under Deductions (not reviewed here).

Counts used below: 9 "core" Personal components = Identification x2, Address x2, Filing status x2, Digital assets
(Family Head), Presidential election campaign (Family Head), Third party designee.

---

## A. Onboarding and order

### PE-1 The Personal screens are met in alphabetical order, so the name comes fourth
- **Screen(s):** all six Personal screens on the Family Head and Spouse tabs; `shell/shell.component.ts:1439` (`sortByLabel`), `:2754` and `:2764` (Prev/Next order), `:1462-1468`.
- **Kind:** UX | **Severity:** High
- **What the user sees:** after the last Get started step, **Next** opens *Address*, then *Digital assets*, then *Filing status*, then *Identification*, then *Presidential election campaign*, then *Third party designee*. The sidebar lists them in the same order. The checklist lists them in a third order (Identification, Address, Filing status, ... - it takes the unsorted list, `shell:509`).
- **Why it hurts:** a new user is asked "Is this a foreign address?" and a crypto question before being asked who they are. Filing status (which decides whether there is a spouse at all) sits between two unrelated screens. Sorting by label makes sense for 60 deduction screens; it is wrong for a six-step introduction. Sidebar/Prev-Next and the checklist also disagree with each other.
- **Suggested direction:** fixed, meaningful order for this section: About you (name, SSN, birth date) -> Marital / filing status -> Spouse -> Address -> Dependents -> the three Form 1040 tick-box questions together. Use the same order in the checklist.
- **Shared by:** 12 screens (6 x 2 tabs) + the checklist.

### PE-2 Filing status is a pick list of six IRS terms; the questions that would help come after the choice
- **Screen(s):** `filing-status`, `forms/form-filing-status-taxpayer.component.ts:109-126` (list), `:156-170` (marital question), `:655-662` (options), `:818-820` (`asksMaritalStatus`).
- **Kind:** UX / Language | **Severity:** High
- **What the user sees:** subtitle "Choose the filing status that applies to you on December 31, 2026 ... if more than one applies, pick the one that gives you the lowest tax." Then one box, "Filing status *", with: *Single; Married filing jointly; Married filing separately; Head of household; Qualifying surviving spouse; Married filing jointly (nonresident spouse treated as resident)*. Only after choosing Single or Head of household does "Were you married for 2026? *" appear, and its job is to raise an error: "Married people can't file as single. Choose married filing jointly or married filing separately (or head of household if you are considered unmarried)."
- **Why it hurts:** the app expects the user to already know what "Head of household" and "Qualifying surviving spouse" mean and which is cheapest. The facts that decide it (married on December 31? spouse died in 2024-2026? a child or relative living with you? paid over half the home's cost? lived apart July-December?) are asked late, in pieces, and used to contradict the user instead of to choose for them. This is a backwards dependency: the answer is asked before its inputs.
- **Suggested direction:** ask the 3-5 plain facts first, then show the status the app worked out ("You can file as Head of household - that gives a larger standard deduction than Single") with the alternatives and a "choose a different one" link. Keep the pick list as the override.
- **Shared by:** 1 screen, but it gates the whole return.

### PE-3 Being married is entered in four unconnected places
- **Screen(s):** person tabs `shell:383-390` (**Add spouse**), `filing-status` (pick list), `form-filing-status-taxpayer:128-149` (spouse name + SSN again for separate filers), `components/persistent-mfs-toggle-panel.component.ts:33-82` (second "file separately" control), `data/tax-scenarios.ts:54` (scenario "I'm married").
- **Kind:** UX | **Severity:** High
- **What the user sees:** (1) a tab-bar button "Add spouse"; (2) a filing-status list; (3) when "Married filing separately" is chosen, "Spouse's full name (Married filing separately only)" and "Spouse's SSN or ITIN (Married filing separately only)" - although the Spouse tab's Identification already holds both; (4) under the Save bar a grey box "File as married filing separately (MFS)?" with a button "Generate separate returns for both spouses"; (5) a scenario card "I'm married". From code, picking "Married filing jointly" does not open a Spouse tab (`showSpouseTab()` is true only when spouse data exists or Add spouse was pressed, `shell:2282`), and pressing Add spouse does not set a status.
- **Why it hurts:** one household fact, five entry points, none aware of the others. A joint filer who never notices "Add spouse" in the tab bar has nowhere to enter the spouse. A separate filer types the spouse's name and SSN twice. The grey panel is shown to a Single filer too (the code comment says so on purpose: "hosted unconditionally so users without a spouse see an informative backend error").
- **Suggested direction:** one question ("Were you married on December 31, 2026?") owns the fact; Yes creates the spouse, offers "one return together / two separate returns" with the compare result, and reads the spouse's name and SSN from the spouse's own screen. Remove the panel under the bar.
- **Shared by:** 5 places.

### PE-4 Minimum path for a single filer with one Form W-2: 16 required answers, about 26 questions on show, across 11 screens
- **Screen(s):** Get started x5 + Personal x6; required list `utils/personal-requirements.ts:43-74`.
- **Kind:** UX | **Severity:** Medium
- **What the user sees (from code):** required before the checklist says "Done": Identification 5 (first name, last name, SSN, date of birth, occupation), Address 6 (address type, main home in U.S., street, city, state, ZIP), Filing status 2 (status + "Were you married for 2026?"), Digital assets 1, Presidential election campaign 1, Third party designee 1 = **16**. Visible on those screens: 11 + 10 + 2 + 1 + 1 + 1 = **26** (plus the separate-returns panel). Before them: an upload-or-skip step, a 15-row carryover list, 107 scenario cards, 51 statement cards and the checklist. Each of the 6 Personal screens needs its own Save (see PE-9).
- **Why it hurts:** the ten extra questions are small, but the screen count is not: three of the six Personal screens hold a single yes/no (PE-11), and two Get started steps (carryovers, scenarios) have nothing for this user.
- **Suggested direction:** for the simple case aim at 3 screens: About you (name, SSN, birth date, occupation, address), Your situation (marital facts -> status), Final questions (digital assets, $3 fund, designee). Skip the carryover step unless last year's return shows a loss or credit carried forward.
- **Shared by:** every new user.

### PE-5 Step 2 of Get started is a 15-row list of specialist carryovers shown to everyone
- **Screen(s):** `prior-year-carryovers`, `forms/form-prior-year-carryovers.component.ts:43-88`, items `:136-206`.
- **Kind:** UX / Language | **Severity:** Medium
- **What the user sees:** "Losses carrying forward": "Net operating loss (NOL) carryforward", "Suspended at-risk business loss", "Qualified business (QBI) loss carryforward"; "Deductions carrying forward": "Business interest disallowed under §163(j)"; "Alternative Minimum Tax (AMT) carryovers": "AMT suspended passive loss" ... each with "From your 2025 Form 8582 (per rental property)" and a tick to "Mark ... reviewed". A progress bar says "0 of 15 reviewed". The page closes with a 70-word footnote about joint vs separate carryovers.
- **Why it hurts:** a wage earner has none of these, cannot tell that from the words, and is shown a progress bar implying 15 things to do. There is no "None of these apply to me". The step never gets its check mark in the steps bar (`get-started-steps.component.ts:87-95` has no case for it), so the bar shows it undone forever.
- **Suggested direction:** one opening question in plain words ("Did last year's return leave you with a loss, deduction or credit to use this year? Most people: No"), answered for the user when the uploaded or app-made 2025 return shows none. Open the list only on Yes.
- **Shared by:** 2 tabs.

### PE-6 The steps bar exists for five pages and then disappears; wording inside the steps disagrees
- **Screen(s):** `components/get-started-steps.component.ts:21-35`; `shell:425`; `forms/form-prior-year-1040.component.ts` (skipped state).
- **Kind:** UX / Consistency | **Severity:** Medium
- **What the user sees:** numbered pills "1 Last year 1040 - 2 Prior-year carryovers - 3 Select tax scenarios - 4 Select statements - 5 Your checklist". On reaching Address the bar is gone and nothing says where the user is in the whole job. After Skip on step 1 the message says "Next, select your tax scenarios" while the button under it reads "Continue to Prior-year carryovers". Step 1's sidebar name is "Last year 1040"; its heading is "Last year's Form 1040". Step 5 ("Your checklist") comes before the six Personal screens it lists as "Not started".
- **Why it hurts:** the only progress indicator covers the preparation, not the work. The labels are program words ("Select tax scenarios", "Select statements") rather than what the user is doing ("What happened this year", "Your tax papers").
- **Suggested direction:** one progress indicator for the whole return (About you -> Income -> Deductions -> Review -> File); rename the steps in user words; fix the Skip message.
- **Shared by:** 5 screens x 2 tabs.

### PE-7 Household facts asked more than once
- **Screen(s) and counts (from code):**
  - Married: Add spouse, filing status, "Were you married for 2026?", scenario "I'm married", separate-returns panel (5).
  - Spouse's name and SSN: spouse Identification + Filing status (MFS fields) (2).
  - Spouse's date of death: spouse Identification "Spouse's date of death (if your spouse has died)" + Filing status "Date your spouse died *" (2; a conflict message compares them, `form-filing-status-taxpayer:859-879`).
  - Main home in the United States: Address (Family Head), Address (Spouse), Dependent "Did X live with you in the United States for more than half of 2026?" (3).
  - Community property state: asked as a yes/no listing nine state codes although the Address screen holds the state (a hint is shown, the answer is not filled).
  - Citizenship: "Are you a U.S. citizen, U.S. national or qualified alien?" on each Identification, and two citizenship questions on each Dependent (PE-21).
  - Children: scenario "children under 17", Add dependent.
- **Kind:** UX | **Severity:** Medium
- **Why it hurts:** each repeat is a chance to disagree; the app then answers with a red conflict message ("The spouse's Identification shows a date of death of 2025-03-02, which doesn't match your answer above. Correct one of them.").
- **Suggested direction:** one owner screen per fact; the others show it as a read-only line with a link (checklist item 20).
- **Shared by:** 8 screens.

---

## B. Actions: Save, Next, Clear, Reset, remove

### PE-8 Removing a spouse or a dependent: a generic "Delete selected" button, vague confirmation, silent failure
- **Screen(s):** person tabs, `shell:394-402` (button), `:2465-2499` (`deleteSelected`).
- **Kind:** UX / Trust | **Severity:** High
- **What the user sees:** in the tab bar, next to "Add spouse" and "Add dependent", a red "Delete selected" with a bin icon. It is greyed on the Family Head tab with no reason given. On the Spouse tab it asks "Remove the spouse? This clears the spouse profile data." On a dependent: "Remove this dependent? This deletes the saved data." The button says Delete, the dialog says Remove, the consequence says clears / deletes.
- **Why it hurts:** "selected" does not name who. "The spouse profile data" does not say what happens to the spouse's Forms W-2, income screens and filing status (from code, only the legacy `spouse` record is blanked, `shell:2473`; I did not trace what else the server removes). If deleting a dependent fails, the error goes only to the console (`shell:2494-2497`) and the tab list is re-read - the user sees nothing. A destructive control sits in the same button group as the two add buttons.
- **Suggested direction:** put "Remove Dana from this return" on the person's own first screen (or a menu on the tab), name the person, list what will be deleted ("Dana's details, 2 statements and 3 answered screens"), and show an error when it fails.
- **Shared by:** every spouse and dependent tab.

### PE-9 Next does not save; the strongest button on the bar is the one that can lose work
- **Screen(s):** shared bar `components/form-actions.component.ts:26-56`, styles `:57-84`.
- **Kind:** UX | **Severity:** Medium
- **What the user sees:** left "Prev" (outlined), right "Save" (pale indigo `#EEF4FF`) and "Next" (solid navy `#23305A`). Pressing Next with unsaved answers raises "Leave without saving?" (Save / Leave / Stay).
- **Why it hurts:** on 6 one-or-few-question screens the natural action is "answer, Next". The app turns that into answer, Save, Next, or answer, Next, dialog, Save. The visual weight says Next is the main action, the behaviour says Save is.
- **Suggested direction:** Next (and Prev) save what is there and move on - the app already saves partial answers by design; keep the dialog only for the sidebar and tab switches, or drop it once everything autosaves. Label the buttons "Back" and "Save and continue".
- **Shared by:** every Personal screen (the bar is shared app-wide).

### PE-10 Clear and Reset are available on some Personal screens and not others
- **Screen(s):** counts from the templates.
  - Section **Clear** present and visible: Filing status, Digital assets x2, Presidential x2, Dependent (8 sections), Own children.
  - Section Clear in the template but **hidden by the component's own CSS** (`.section-header { display: none; }`): Identification (Family Head) `:286-288`, Identification (Spouse) `:316`, Address (Family Head) `:266` - from code, not seen live (the component rule has the same weight as the shared `.app-shell .section-header { display: flex }` and loads later). The section titles "Taxpayer identity", "Spouse identity" and "Home address" are hidden with it.
  - No Clear at all: Address (Spouse), Filing status (Spouse), Third party designee.
  - Screen **Reset**: only Dependent and Own children (and the two Applications screens). None of the 9 core components.
- **Kind:** Consistency | **Severity:** Medium
- **Why it hurts:** checklist item 15 ("Clear in every section, Reset on every screen") is met on 2 of 11 Personal components. A user who learned Reset on a deduction screen will not find it on the first screen of the app.
- **Suggested direction:** decide once whether small screens need Clear/Reset at all (for a 1-question screen they are noise); then make all Personal screens follow it.
- **Shared by:** 9 components.

### PE-11 Six one-question screens
- **Screen(s):** Digital assets, Presidential election campaign, Third party designee - on both tabs (third party designee shows 4 more boxes after Yes).
- **Kind:** UX | **Severity:** Medium
- **What the user sees:** a full screen - heading, subtitle, a section card titled the same as the heading ("Digital assets" / "Digital assets"), one Yes/No, a Clear button, Prev / Save / Next.
- **Why it hurts:** three screens, three saves and six clicks for three tick boxes that sit on page 1 and page 2 of Form 1040. On the Spouse tab the designee question only matters on a separate return but is always listed.
- **Suggested direction:** one "A few last questions" screen per person (or one for the household): digital assets, $3 fund, someone else may talk to the IRS. Show spouse rows only when they apply.
- **Shared by:** 6 screens.

### PE-12 The spouse's Filing status screen is usually an empty stop
- **Screen(s):** `filing-status-spouse`, `forms/form-filing-status-spouse.component.ts:43-132`.
- **Kind:** UX | **Severity:** Medium
- **What the user sees:** on a joint return: a lock icon and "Married filing jointly — set on the Family Head tab. The spouse is included on the joint return." When the Family Head is Single: "The spouse's filing status only applies when the Family Head files separately (Married filing separately or Head of household). Set the Family Head's filing status first." Save, Prev and Next are still there.
- **Why it hurts:** a sidebar item, a checklist row and a Prev/Next stop that asks nothing in the common case.
- **Suggested direction:** show it only when the spouse really chooses (separate returns); otherwise leave it out of the list and the walk.
- **Shared by:** 1 screen.

---

## C. Fields

### PE-13 Sensitive numbers are hidden from the first keystroke and never asked twice
- **Screen(s):** Identification x2 (`inputTypeFor`, `form-identification-taxpayer:683-689`), Filing status (spouse SSN, partner SSN), Dependent (`:110`), Refund and amount owed (routing and account numbers, `:351-363`), Estimated tax payments (former spouse SSN), Third party designee (PIN).
- **Kind:** UX / Trust | **Severity:** High
- **What the user sees (from code):** the box turns into a password box as soon as it holds one character (`type = value && !shown ? 'password' : 'text'`), so the SSN, IP PIN, routing number and account number show as dots while being typed unless the eye was clicked first. The date of birth is masked by CSS once filled. On Dependent and Refund the box hides itself again on leaving it (`(blur)="shown.x = false"`). No field is asked twice; the account number accepts "Up to 17 characters" of anything.
- **Why it hurts:** a mistyped SSN gets the e-filed return rejected; a mistyped account number sends the refund elsewhere. Typing blind with no second entry makes both more likely, in the name of privacy on the user's own laptop. A password-type box also invites the browser to offer "Save password?" for an SSN (`autocomplete="off"` is commonly ignored for password boxes).
- **Suggested direction:** show digits while the box has focus; mask on leaving (last 4 visible: "•••-••-6789"). Ask the bank account number twice and show the bank's name from the routing number. Use a text box with a masking style rather than `type="password"`.
- **Shared by:** 7 screens, 12 fields.

### PE-14 Dates are typed year first (YYYY-MM-DD)
- **Screen(s):** shared `components/date-input.component.ts:34` (placeholder "YYYY-MM-DD"); every date in my area: 2 on each Identification, 1 on Filing status, 2 on Dependent, 1 per own child, the estimated-payment dates.
- **Kind:** UX | **Severity:** High
- **What the user sees:** the first date the user meets (date of birth) wants "1985-03-14". Messages: "Enter the full date: year, month and day (for example 1985-03-14)." Conflict messages print raw values: "The spouse's Identification shows a date of death of 2025-03-02".
- **Why it hurts:** U.S. filers write month/day/year, and every IRS form and Social Security letter prints dates that way. Someone typing 03141985 gets a year of "0314" and an error about the year. The calendar button helps, but picking a 1985 birthday from a calendar that opens at 1980 is slow.
- **Suggested direction:** accept and show MM/DD/YYYY (three small boxes or one masked box) and keep storing YYYY-MM-DD; print dates in messages as "March 2, 2025".
- **Shared by:** all dated screens (app-wide control).

### PE-15 Address: the opening question, its options and its defaults
- **Screen(s):** `address-taxpayer` `forms/form-address-taxpayer.component.ts:58-95`, `address-spouse`.
- **Kind:** UX / Language | **Severity:** Medium
- **What the user sees:** "Is this a foreign address? *" answered not by Yes/No but by "US address" / "Foreign address", with nothing selected. No street, city or ZIP box exists until one is clicked. Next to it: "Was your main home in the United States for more than half of 2026? *" - also required, also with no default. Below: "County (optional)", "Email address", "Phone number" (the subtitle calls them "optional contact details" but does not say what they are used for). If Save is pressed early: "Complete the address location questions to continue." and "Complete the required address fields for the selected address type."
- **Why it hurts:** nearly every user lives in the U.S.; they must answer two questions before they may type their street. "This" has no referent. The error lines talk about "continuing" on a screen that saves anyway, and do not name a field.
- **Suggested direction:** show the U.S. address boxes straight away with a link "My address is outside the United States"; ask the "main home" question only when the address is foreign or a credit needs it (it is for the earned income and child credits); say why phone and email are asked.
- **Shared by:** 2 screens.

### PE-16 Rare cases are shown to everyone on Identification
- **Screen(s):** Identification x2, `form-identification-taxpayer.component.ts:148-235`.
- **Kind:** UX | **Severity:** Medium
- **What the user sees:** between date of birth and occupation: "Date of death (final return only)". Then three Yes/No with no default: "Does your Social Security card say "Not valid for employment"?", "Are you a U.S. citizen, U.S. national or qualified alien?", "Did you serve in a combat zone during 2026?".
- **Why it hurts:** 4 of the 11 questions on the app's first data screen apply to a small minority; a date-of-death box on "about you" is unsettling; "qualified alien" is a term almost nobody knows. None is required (they are not in the required list), so most people will wonder whether to answer.
- **Suggested direction:** one collapsed line "Less common situations (died during the year, card not valid for work, not a U.S. citizen, combat zone)" - or ask "Are you a U.S. citizen?" Yes/No and open the rest only on No.
- **Shared by:** 2 screens (and the same three on Dependent).

### PE-17 Required marks: no legend, and the star does not match what the app needs
- **Screen(s):** all.
- **Kind:** UX / Consistency | **Severity:** Medium
- **What the user sees:** "*" after some labels, nowhere explained. Mismatches (from code): Dependent stars first name, last name, SSN and relationship but not **date of birth**, although age decides every test on the screen; Third party designee stars nothing, yet name, phone and PIN are required after Yes (`personal-requirements.ts:35-41`); "Occupation *" is required although its own help says "It doesn't change your tax"; Filing status stars "Did you pay more than half the cost of keeping up your home for 2026? *" but it is not in the required list; "Claimed on" gets a star only in some cases.
- **Why it hurts:** the star is the user's only cue for "must I?". When it is wrong in both directions people either fill everything or trust nothing.
- **Suggested direction:** one rule ("needed to file" vs "optional" written out), driven from the same list the checklist uses.
- **Shared by:** 8 screens.

### PE-18 The same kind of field is built and worded several ways
- **Kind:** Consistency | **Severity:** Medium
- **SSN (6 fields):** labels "Social Security Number (SSN) or ITIN *" (Identification), "Social security number *" (Dependent), "Spouse's SSN or ITIN (Married filing separately only)", "Your partner's SSN", "their SSN" (Estimated tax payments), unlabeled grid cell on Own children; placeholders "###-##-####" (4) vs "123-45-6789" (2); directive `appDigitFormat="ssn"` (4) vs `appTin="individual"` (2); masked with an eye on 5, **not masked on Own children** (child's SSN and date of birth in plain text, against checklist item 14).
- **Phone (2 fields):** Address decides U.S. vs international from the address type; Third party designee has its own tick "Phone number outside the U.S.". A U.S. resident with a foreign mobile cannot enter it on Address.
- **Yes/No (3 builds):** native radios inside `<label class="radio-option">` (Identification, Address, Digital assets FH, Presidential FH); native radios with separate `<label for>` and `role="radiogroup"` (Filing status, Digital assets spouse, Presidential spouse, Designee); PrimeNG `p-radioButton` (Dependent, Own children, Refund, Estimated). Three looks for the same control (from code, not seen live).
- **Money and percent:** Filing status uses plain `<input type="number">` for 5 percent boxes and 5 dollar boxes ("Your partner's community wages"); Dependent and Refund use `p-inputNumber` with two decimals and "0.00".
- **State:** a 50+ item pick list without search on Address (the country list has search); a free 2-letter text box "State" ("e.g. MA") on the Dependent's Trump account address; the same section asks "Foreign country name" as free text where Address uses the country list.
- **Errors:** `.error` (most), `.hint-error` (Designee), `small.field-error` (Own children, Estimated).
- **Suggested direction:** one shared component each for SSN, date, phone, yes/no, money, percent, U.S. state, country, address block.
- **Shared by:** 12 screens.

### PE-19 Fields stretch to the card; widths do not hint at the content (from code, not seen live)
- **Screen(s):** all Personal screens. Shared rules `styles.scss:127-136` (card: `width: 100%; max-width: none`), `:255-262` (`.row` = `repeat(auto-fit, minmax(240px, 1fr))`).
- **Kind:** UI | **Severity:** Medium
- **What the user sees:** the white card takes the whole content area (about 990px at 1366, about 1060px at 1440, about 1540px at 1920 with the 320px sidebar). A row with one field gives that field the full width: "Occupation *" becomes one box as wide as the card; on Filing status every field is a bare `.field` (not in a `.row`), so the status list, "Share of the interest and dividends that is community income (%)" (3 digits) and "Your partner's community wages" each span the card. ZIP code (5 digits) is as wide as City. The first row of Identification is the one hand-tuned exception (`2fr 1fr 2fr`).
- **Why it hurts:** at 1920 a 3-digit percent box 1,400px wide looks broken and makes the eye travel; equal-width boxes remove the cue that ZIP is short and street is long. Component CSS asks for `max-width: 920px` on four screens (Filing status x2, Digital assets FH, Presidential FH) but the shared rule overrides it, so the intent and the result differ.
- **Suggested direction:** cap the reading/entry column (about 720-880px) on every input screen and size boxes by content (ZIP 8ch, state 14ch, percent 6ch, money 14ch, SSN 14ch, date 12ch).
- **Shared by:** 11 components.

### PE-20 The help icon is pushed to the far end of the field, and there is one on every box
- **Screen(s):** all; shared `.app-shell .label-row { justify-content: space-between }` (`styles.scss:277-282`).
- **Kind:** UI / A11y | **Severity:** Medium
- **What the user sees (from code):** label at the left edge of the column, (i) at the right edge - on a full-width field that is over a thousand pixels from the words it explains. Address has 16 icons, Identification 11, Filing status up to 27 - including "First name", "City", "Apartment number". In DOM order each icon (`tabindex="0"`) and each eye button comes **before** its input, so Tab from First name to Last name passes: help, input, help, input, help, input. Identification has 14 extra tab stops for 11 answers. The icons have `(click)` only; I found no key handler, so Enter/Space on a focused icon may do nothing.
- **Why it hurts:** the icons that matter ("qualified alien", "IP PIN") are lost among the ones that do not; keyboard entry of a name-and-address block takes twice the tabs.
- **Suggested direction:** icon directly after the label text; none on self-evident fields; take icons out of the tab order or put them after the input; make them real buttons.
- **Shared by:** 11 components, about 110 icons.

### PE-21 Dependent: about 56 possible questions in the order of the IRS tests
- **Screen(s):** `dependent`, `forms/form-dependent.component.ts:77-379`.
- **Kind:** UX | **Severity:** High
- **What the user sees:** ten section cards - "Name, number and relationship", "Where X lived", "Qualifying child", "Qualifying relative", "Another person who can claim X", "Marriage", "Which return claims X", "Credit", "Trump account (Form 4547)", then a panel "X's own tax return" and "2025 figures for X's underpayment penalty (Form 2210)". A new dependent shows 18 questions at once. The first section asks two near-identical questions one after the other: "Was X a U.S. citizen, U.S. national or U.S. resident alien in 2026?" (three options) and "Is X a U.S. citizen, U.S. national or qualified alien?" (Yes/No), then "Does X's Social Security card say "Not valid for employment"?". For a toddler the screen still asks "Is X blind?", "Did X provide over half of their own support for 2026?", "Was X married at the end of 2026?" and "Is X also the qualifying child of another person (other than your spouse on a joint return)?". The answer the parent wants - "Credit" - is section 8.
- **Why it hurts:** the commonest case (your own young child who lived with you all year) needs name, SSN, birth date and "lived with you all year: yes". Everything else is an exception path, yet the parent reads all of it, in statute vocabulary ("qualifying child", "qualifying relative", "multiple support agreement", "release the claim"). Section titles name IRS tests, not the user's situation. The own-return button and the last-year penalty figures are a different job (the child's own return) mixed into the same page.
- **Suggested direction:** lead with identity + "Did X live with you all of 2026?" + relationship; work out the child tests from age and show the verdict directly under ("X is your dependent and gives you the child tax credit"); open the exception questions only when an answer needs them (lived with you less than 7 months; age 19-23; relationship not a child); move Trump account, own return and Form 2210 figures to their own screens on the dependent's tab.
- **Shared by:** 1 screen, every family.

### PE-22 Dependent: dead ends and late feedback
- **Screen(s):** `form-dependent.component.ts:256-258`, `:283`, `:355-358`, status messages `:473-490`.
- **Kind:** UX / Language | **Severity:** Medium
- **What the user sees:** after "Does X file a joint return ...?" Yes, a red line: "A married person who files a joint return (other than only to get back tax withheld or estimated tax paid) can't be claimed as a dependent. This application doesn't support this case." Under the sections: "This application doesn't prepare a return for a married dependent." The verdict line before the answers are in: "Worked out from the answers above once they are complete - still to answer: ...". Save with no name: "Not saved yet: enter at least the name." The heading of a new record is "Dependent (new)" and the tab does not exist until the first save.
- **Why it hurts:** "doesn't support this case" is styled as the user's error and offers no next step (remove this person? carry on?). A person who is simply not a dependent is the right result, not an unsupported case.
- **Suggested direction:** say the result and the action: "X can't be claimed as a dependent on your return. You can remove X, or keep the record - it won't affect your tax."
- **Shared by:** 1 screen.

### PE-23 Filing status: 26 gated boxes in one section, three levels deep, with no sub-headings
- **Screen(s):** `form-filing-status-taxpayer.component.ts:128-446`.
- **Kind:** UX / UI | **Severity:** Medium
- **What the user sees (separate filer in a community property state):** spouse name, spouse SSN, "In 2026, when did you and your spouse live in the same home? *" (four long options), a legal-separation question, "Do you and your spouse live in a community property state (AZ, CA, ID, LA, NV, NM, TX, WA, WI)?", then five percent boxes ("Share of the wages, unemployment compensation and state income tax refunds that is community income (%) - usually 100", ...). A registered domestic partner gets nine more boxes (partner's name, SSN, wages, interest, dividends, self-employment income, withholding). All inside the one card "Filing status", as a single column, about 660 words when open.
- **Why it hurts:** three different subjects (who you are filing as; how you lived; how community income is split) share one heading. The split of income is an income topic that most people will not be able to answer on screen 3 of the app. The Yes/No about the state could be answered from the address.
- **Suggested direction:** keep Filing status to status and living facts; move the community-income split to its own screen (shown only when it applies, after income is entered, pre-set to the usual 100 / 0); fill the state answer from Address.
- **Shared by:** 1 screen.

### PE-24 Bank details (outside Personal): cannot be entered until a return has been computed
- **Screen(s):** `refund-and-amount-owed-*`, `forms/form-refund-and-amount-owed.component.ts:89-371` (sidebar: Applications).
- **Kind:** UX | **Severity:** High
- **What the user sees (from code):** the direct-deposit section sits inside `*ngIf="overpaid != null"` - it exists only when the last computed return shows a refund. Before the first compute the screen shows one question, and it is this: "If you claim the earned income credit, additional child tax credit, American opportunity credit or adoption credit, do you want the part of them that is refunded paid to you?" under the title "Refunded credits (Schedule 3-A)". Direct deposit and split refund are two sections that hide each other ("Do you want the refund deposited to one account?" / "Do you want the refund split among two or three accounts?"). Titles carry line numbers: "Direct deposit (lines 35b-35d)", "Applied to 2027 estimated tax (line 36)", "Split refund (Form 8888)". Routing error: "Enter the 9-digit routing number (the first two digits 01-12 or 21-32)." Account number: free text, masked while typed, entered once (PE-13). Nothing says where to find the two numbers on a check.
- **Why it hurts:** a user looking for "where do I put my bank account" will not look under Applications, and if they find the screen early the bank boxes are not there. The first question is the hardest sentence in my whole area and, for most people, has only one sensible answer.
- **Suggested direction:** a plain "How do you want your refund?" step at the end of the flow (and reachable any time): one account by default, "split it" as a link; numbers typed twice with a picture of a check; the Schedule 3-A question pre-answered Yes and tucked under "less common".
- **Shared by:** 2 screens.

---

## D. Language

### PE-25 "Family Head"
- **Screen(s):** tab label fallback (`shell:2519`), Address (Spouse) x3, Filing status (Spouse) x4, Third party designee, Prior-year carryovers ("Entered once for the household, on the Family Head tab"), Last year 1040 button ("Go to your Last year 1040"), the panel ("The head's return and the spouse's return").
- **Kind:** Language | **Severity:** Medium
- **What the user sees:** "Same as the Family Head's address", "Married filing jointly — set on the Family Head tab", "Set the Family Head's filing status first."
- **Why it hurts:** it is not an IRS term and not an everyday one, and it sits one word away from the filing status "Head of household", which means something else. The spouse reading "Family Head" may reasonably object. 12 uses in the screens I read.
- **Suggested direction:** use the person's first name everywhere once known ("Same as Alex's address"); before that, "you" and "your spouse".
- **Shared by:** 6 components.

### PE-26 The 30 labels most in need of rewriting
Quoted as shown (2026 stands for the tax year). Rewrites are directions, not final copy.

| # | Screen | Today | Plainer |
|---|---|---|---|
| 1 | Address | "Is this a foreign address? *" (US address / Foreign address) | "Where is your home?" (In the United States / Outside the United States) |
| 2 | Address | "Foreign province/state/county *" | "Province, state or region" |
| 3 | Address | "Was your main home in the United States for more than half of 2026? *" | "Did you live in the U.S. for more than half of 2026?" (ask only when needed) |
| 4 | Identification | "Identity Protection PIN (IP PIN)" | "IRS identity PIN - only if the IRS sent you a 6-digit PIN this year" |
| 5 | Identification | "Date of death (final return only)" | behind "This return is for someone who has died" |
| 6 | Identification | "Are you a U.S. citizen, U.S. national or qualified alien?" | "Are you a U.S. citizen?" then the rest only on No |
| 7 | Identification (Spouse) | "Spouse middle initial" / "Spouse's Occupation *" | "Middle initial" / "Occupation" under a heading with the spouse's name |
| 8 | Filing status | "Married filing jointly (nonresident spouse treated as resident)" | "Married filing jointly - my spouse is not a U.S. resident and we choose to treat them as one" |
| 9 | Filing status | "Spouse's full name (Married filing separately only)" | read it from the spouse's screen; otherwise "Your spouse's full name" |
| 10 | Filing status | "No: never married, divorced, legally separated under a final decree of divorce or separate maintenance, or widowed before 2026" | "No - single, divorced, legally separated, or widowed before 2026" |
| 11 | Filing status | "Are you legally separated under a written separation agreement or a decree of separate maintenance, and did you live in different households at the end of 2026?" | two questions: "Do you have a written separation agreement or court order?" / "Were you living apart on December 31, 2026?" |
| 12 | Filing status | "Do you and your spouse live in a community property state (AZ, CA, ID, LA, NV, NM, TX, WA, WI)?" | filled from the address: "You live in Texas, a community property state." |
| 13 | Filing status | "Share of the wages, unemployment compensation and state income tax refunds that is community income (%) - usually 100" | "How much of your pay belongs to both of you? (usually all of it)" |
| 14 | Filing status | "Share of the partnership, S corporation, estate and trust income (Schedules K-1) that is community income (%)" | "How much of your business and trust income (Schedule K-1) belongs to both of you?" |
| 15 | Filing status | "If you checked the HOH or QSS box, enter the child's name if the qualifying person is a child but not your dependent" | "Name of the child who lived with you, if you don't claim them as a dependent" |
| 16 | Filing status | "Name of spouse (Alien / dual-status spouse as a U.S. resident only)" | "Your spouse's name" |
| 17 | Filing status | "Did you pay more than half the cost of keeping up your home for 2026? *" | "Did you pay more than half of your household's costs (rent or mortgage, utilities, food) in 2026?" |
| 18 | Filing status | "Your partner's net self-employment income from community businesses" | "Your partner's profit from a business you both own under community property law" |
| 19 | Filing status panel | "File as married filing separately (MFS)?" / "Generate separate returns for both spouses" / "Go back to a single (joint) return" | "Compare filing together and filing separately" / "File two separate returns" / "File one return together" |
| 20 | Third party designee | "Third Party Designee" (heading), "Personal identification number (PIN)" | "Let someone else talk to the IRS about this return" / "A 5-digit number this person chooses (not your own PIN)" |
| 21 | Dependent | "Was X a U.S. citizen, U.S. national or U.S. resident alien in 2026?" + "Is X a U.S. citizen, U.S. national or qualified alien?" | one question "Is X a U.S. citizen?"; the finer choices only on No |
| 22 | Dependent | "Did the other parent release the claim to X to you (Form 8332, or the pages of a 1985-2008 decree or agreement)?" | "Did X's other parent sign a form letting you claim X? (Form 8332)" |
| 23 | Dependent | "Is X also the qualifying child of another person (other than your spouse on a joint return)?" | "Could someone else also claim X - for example the other parent or a grandparent X lived with?" |
| 24 | Dependent | "Does X file a joint return for 2026, other than only to get back tax withheld or estimated tax paid?" | "Is X filing a tax return together with their husband or wife?" (+ "only to get a refund" as a follow-up) |
| 25 | Dependent | "Do you claim X under a multiple support agreement (Form 2120)?" | "Do several people support X together, and have they agreed you claim X?" |
| 26 | Dependent | "Make the Trump account election for X (Form 4547)?" / "Ask for the $1,000 pilot program contribution for X (Form 4547 line 7)?" | "Open a Trump account for X?" / "Ask for the $1,000 government deposit for X?" |
| 27 | Dependent | "Claimed on" | "Whose return claims X?" |
| 28 | Dependent | section "2025 figures for X's underpayment penalty (Form 2210)" | "X's 2025 tax (only needed if X's own return owes a late-payment penalty)" |
| 29 | Own children | sidebar "Own children"; "Is the child permanently and totally disabled?" | "X's children"; "Is {child's name} permanently and totally disabled?" |
| 30 | Refund and amount owed | "If you claim the earned income credit, additional child tax credit, American opportunity credit or adoption credit, do you want the part of them that is refunded paid to you?" | "Do you want any refundable credits paid out to you? (Almost everyone: Yes)" |

Also: sidebar and step names "Prior-year carryovers" -> "Amounts carried over from 2025"; "Select tax scenarios" -> "What happened in 2026"; "Select statements" -> "Your tax papers"; tab action "Delete selected" -> "Remove {name}"; Estimated tax payments "If you paid 2026 estimated tax jointly with a spouse you divorced in 2026: their SSN" -> a Yes/No first; "From the 2025 return (its line 36)" -> "2025 refund you chose to apply to 2026".

### PE-27 Form numbers, line numbers and program words on the screen
- **Screen(s) and counts (in my area, on-screen text only, not help):** Dependent 9 ("Form 8332", "Form 2120", "Form 4547" x4, "Form 4547 line 7", "Form 4547 lines 5a-5i", "Form 2210", "Form 1040 line 11a"); Refund and amount owed 12+ ("Schedule 3-A", "line 36", "lines 35b-35d", "Form 8888", "Form 8379", "Schedule A line 17", "line 5d", "lines 8a-8c", "Form 2210 Part II", "box A/B/C", "Schedule AI line 4 / 28", "box E"); Prior-year carryovers 15 "From your 2025 Form ..." lines + "§163(j)"; Filing status "Schedules K-1", "Form 8958"; the panel "MFS", "AGI", "Tax Return picker", "primary return"; Identification subtitle "They go at the top of your Form 1040."
- **Kind:** Language | **Severity:** Medium
- **Why it hurts:** the owner's assumption is filers who "will not remember form numbers". Checklist item 1 already bans line numbers in subtitles; these are in labels and section titles.
- **Suggested direction:** user words on the screen, form and line in the help.
- **Shared by:** 6 screens.

### PE-28 Long notes that a different question would remove
- **Examples:** Filing status subtitle (38 words: "... if more than one applies, pick the one that gives you the lowest tax"); the panel paragraph (about 75 words on when separate filing wins); Head of household advisory (63 words, "This will be checked again when the tax return is generated."); Third party designee paragraph placed inside the title block (45 words); Prior-year carryovers footnote (70 words); Address (Spouse) subtitle ("By default the Family Head's address is used; uncheck the box below ..."); hint "Answer No if you are choosing to treat your spouse as a U.S. resident (that choice means filing jointly)."
- **Kind:** Language | **Severity:** Low
- **Why it hurts:** each explains a rule the user is then asked to apply themselves. If the app asked the facts and applied the rule (PE-2), most of these go.
- **Shared by:** 6 screens.

### PE-29 The two copies of a screen ask the question in different words
- **Screen(s):** Digital assets: Family Head "... did you receive, sell, exchange, or otherwise dispose of any digital asset (such as cryptocurrency or an NFT)? *" vs Spouse "... did your spouse receive, sell, exchange, or otherwise dispose of a digital asset (or a financial interest in a digital asset)? *". Presidential: the Spouse copy adds a line "Indicate whether your spouse wants $3 to go to the Presidential Election Campaign Fund." above the identical question; the Family Head copy titles its card "Presidential Election Campaign Fund" (Title Case) while the screen is "Presidential election campaign".
- **Kind:** Consistency | **Severity:** Low
- **Cause (from code):** two components per screen: `form-digital-assets-taxpayer` + `form-digital-assets`; `form-presidential-election-campaign-taxpayer` + `form-presidential-election-campaign` (the generic one already supports both people).
- **Suggested direction:** one component per screen, worded for the person.
- **Shared by:** 4 components.

---

## E. Trust and sensitive data

### PE-30 The app asks for the SSN, birth date and bank account without saying why or how they are kept
- **Screen(s):** Identification x2, Dependent, Refund and amount owed, Last year 1040.
- **Kind:** Trust | **Severity:** Medium
- **What the user sees:** Identification subtitle: "Enter your details exactly as they appear on your Social Security card. They go at the top of your Form 1040." Nothing on any screen I read says who can see the number, that it is stored protected, or why a phone number and email are wanted. The reasons exist, but behind the (i) icons. The upload step says "Upload the 2025 tax return you filed and we'll fill in your Personal information" - with no line about where the file goes, who or what reads it, and how to delete it (there is a "Remove" link after upload; what it removes - the file only, or the filled-in answers too - is not stated).
- **Why it hurts:** the SSN is the first hard thing the app asks. One reassuring line at that moment is worth more than a privacy page.
- **Suggested direction:** a short, true line beside the first SSN box and the upload box ("Used only for your return. Hidden on screen; shown only when you click the eye."), and plain wording on what Remove does.
- **Shared by:** 5 screens.

### PE-31 Accessible names built from field keys; radio groups without a group name
- **Screen(s):** Identification x2 (`toggleLabel`, `:673-675`): the eye buttons read "Show ssn", "Show identityProtectionPin", "Show dateOfBirth", "Show spouseSsn", "Show spouseDateOfBirth". Identification, Address, Digital assets (FH), Presidential (FH): question `<label>` has no `for` and the radio group has no `role="radiogroup"` / `aria-labelledby` (the Filing status build has both).
- **Kind:** A11y | **Severity:** Low
- **Suggested direction:** "Show Social Security number"; one yes/no component with the question as the group's name.
- **Shared by:** 6 components.

---

## F. UI from code

### PE-32 Nine core Personal components carry their own copy of the look
- **Screen(s) and counts (lines of component CSS / shared rules redefined):** Identification FH 167, Identification Spouse 167, Filing status FH 164, Address FH 151, Presidential FH 98, Digital assets FH 93, Filing status Spouse 50, Address Spouse 34 (one-line rules), Third party designee 17. Each redefines `.form-card`, `.section`, `.field`, `.label-row`, `.help-icon`, `.radio-group`, `.error`, most also `.row` and a dead `.actions` block (the old button bar, 35+ lines each, no longer in any template). The newer screens for comparison: Dependent 13 lines, Own children 14, Digital assets Spouse 0, Presidential Spouse 0.
- **Kind:** UI / Consistency | **Severity:** Medium
- **What differs (from code, not seen live):** three card recipes - padding 2rem / no border / slate shadow (Identification, Address) vs padding 1.25rem / 1px border / teal shadow `rgba(2,132,132,.04)` / max-width 920px (Filing status x2, Digital assets FH, Presidential FH) vs the shared one; a tinted section background (`color-mix(... primary 2%)`) on Filing status vs transparent on Identification; label weight 600 with text colour vs the shared 0.8rem grey; focus ring in teal `rgba(14,165,164,.12)` while the brand is indigo; help icon in primary colour vs the shared grey `#64748b`. Which rule wins depends on specificity per property, so the result is a per-screen mix. Checklist item 24 ("no local CSS that redoes the shared look") is met by 4 of 13 Personal components.
- **Suggested direction:** delete the local blocks; let `styles.scss` own card, section, field, label, radio, error.
- **Shared by:** 9 components, about 940 lines.

### PE-33 Headings and titles follow four patterns
- **Screen(s):** `<h3>Identification</h3>` / `Address` / `Filing status` / `Digital assets` / `Presidential election campaign` - no person, identical on both tabs (10 screens); `<h3>Third Party Designee</h3>` (Title Case, no subtitle paragraph); `<h3>Dependent ({{ name || 'new' }})</h3>`, `Own children (name)`, `Refund and amount owed (name)` (the checklist-item-8 pattern); `Last year's Form 1040` vs sidebar "Last year 1040". Section titles: `<h4 class="section-title">` (most), a `<div class="section-title">` wrapping a paragraph (Designee), none (Address Spouse, Filing status Spouse, Digital assets Spouse). Prior-year carryovers uses a second `<h3>` for each group under the page `<h3>`.
- **Kind:** Consistency / A11y | **Severity:** Low
- **Why it hurts:** on the Spouse tab the screen reads "Identification" - only the highlighted tab says whose. Heading levels skip or repeat.
- **Suggested direction:** "Screen name (person)" everywhere, sentence case, one h3 per screen, h4 for sections.
- **Shared by:** 13 components.

### PE-34 Grey boxes and odd blocks
- **Screen(s):** the separate-returns panel under Filing status (`background: #f9fafb; border: 1px solid #d1d5db`, PrimeNG icon buttons - the only `pButton`s in the six Personal screens; it sits *after* the Save bar, so the screen does not end with the bar); the locked line and info note on Filing status (Spouse); the "Family Head's address" preview box on Address (Spouse); Last year 1040 (62 hex colours in its own CSS, its own dropzone, banners and link buttons, a PrimeNG text button for Skip); Third party designee (no `form-view`, so no white section card and no shared field styles - checklist item 24).
- **Kind:** UI / Consistency | **Severity:** Low
- **Suggested direction:** one note style, one "read-only fact" style, bars always last.
- **Shared by:** 5 screens.

### PE-35 Feedback appears at the top; the button that causes it is at the bottom
- **Screen(s):** all - `<status-banner>` sits under the subtitle; Save is in the bar at the foot. I found no scroll-to or sticky behaviour in `components/status-banner.component.ts`.
- **Kind:** UX | **Severity:** Medium (from code, not seen live)
- **What the user sees:** on a long screen (Dependent, Filing status for a separate filer, Refund) pressing Save may show nothing in view: the "Saved. Still to answer: ..." or "Fix the answer shown in red, then save." line is above the fold. "Saved" clears itself after 3 seconds. Failure text is "Unable to save right now." / "Unable to load saved data." with no next step.
- **Suggested direction:** show the result next to the Save button (and keep the list of what is missing there, each item a link to its field).
- **Shared by:** all Personal screens.

### PE-36 Checklist rows name fields differently from the screens
- **Screen(s):** `your-checklist`; names from `utils/personal-requirements.ts`.
- **Kind:** Language / Consistency | **Severity:** Low
- **What the user sees:** "Still needed: Foreign address?, Main home in the U.S.?, Street address, City" (screen labels: "Is this a foreign address?", "Street address or P.O. box"); "Still needed: $3 to the fund?"; "Digital asset question"; "Married for the year"; "When you lived with your spouse". If a message has no text the row shows the internal code (`m.flag.message || m.flag.code`).
- **Suggested direction:** use the screen's own label and link to the field.
- **Shared by:** 1 screen.

### PE-37 Tax scenarios: 107 cards repeat questions the app owns elsewhere
- **Screen(s):** `tax-scenarios-select`; `data/tax-scenarios.ts` (107 scenarios in 12 categories: business 13, retirement 13, investments 11, family 10, life events 10, home 9, work 8, military/foreign 8, payments 8, deductions 7, education 5, health 5).
- **Kind:** UX | **Severity:** Medium
- **What the user sees:** "Tick everything that happened to you this year." Cards such as "I'm married" with the description "Married couples choose a joint return (usually cheaper, both spouses liable) or separate returns, which lose many credits and in community property states split community income 50/50." The card's source reference appears as a hover tooltip.
- **Why it hurts:** a good idea (it is the "what happened this year" interview) presented as a catalogue. Ticking "I'm married" neither adds the spouse nor sets a status - it only lists links. About 1,700 words if read through.
- **Suggested direction:** make this the first thing after "about you", start with the 8-10 commonest items, keep the rest behind search/"more", and let a tick do the obvious thing (add the spouse, add a dependent, add the Form W-2).
- **Shared by:** 2 tabs.

---

## Per-screen mini-reviews

**Last year 1040 (Get started 1)** - `form-prior-year-1040.component.ts:32-216`
- Good first step: one clear action, a Skip, a side-by-side "what we read / what we filled in" with Review links, and "We never replace information you already entered."
- Sidebar name "Last year 1040" vs heading "Last year's Form 1040" vs spouse heading "Your spouse's last year Form 1040" (grammar).
- Skipped state says "Next, select your tax scenarios" above a button "Continue to Prior-year carryovers".
- No statement on where the file goes or what "Remove" removes (PE-30).
- Own visual language (62 colours, own buttons); a PrimeNG text button for Skip.
- The amounts read ("From last year's numbers") are shown but the user is not told which later screens they will fill.

**Prior-year carryovers (Get started 2)** - `form-prior-year-carryovers.component.ts:43-88`
- 15 rows of specialist terms for every filer; no "none apply" (PE-5).
- "x of 15 reviewed" bar implies work; ticks are the user's own bookkeeping, not answers.
- Its step never gets a check mark in the steps bar.
- Link labels do not match sidebar names: "Other income" (sidebar: "Other incomes"), "Rental income" ("Rental & royalty income"), "QBI deduction", "Form 8990".
- Help uses a question-mark icon button here; every other screen uses the (i) icon.

**Select tax scenarios (Get started 3)** - `form-tax-scenarios-select.component.ts:23-102`
- 107 cards; search and category chips help; "Your scenarios" summary with chips to statements and forms is useful.
- Program name; should be the main interview, not a pick list (PE-37).
- Descriptions are long and written for readers who know tax ("both spouses liable", "split community income 50/50").
- No Save needed (each tick saves) - but nothing tells the user that.

**Select statements (Get started 4)** - `form-statements-select.component.ts:15-35`
- Simple card grid; "Only selected forms appear in the Statements list."
- Cards lead with form numbers ("Form 1099-NEC"); the plain name is the small line. Should be the other way round for this audience.
- No search, although there are 51 cards and the scenarios page has one.
- On a dependent tab it sits under Statements and has no Prev/Next bar.

**Your checklist (Get started 5)** - `form-your-checklist.component.ts:68-199`
- The best orientation screen in the area: four groups, status words, Start / Finish / Review buttons, "Messages from your return" with Fix links.
- It is step 5 of 5 but everything on it is "Not started" at that point; it is really the home page.
- Field names differ from the screens (PE-36); order differs from the sidebar (PE-1).
- "Everything on your checklist is done. You can compute your return." - "compute" is a program word.

**Identification (Family Head / Spouse)** - `form-identification-taxpayer.component.ts:26-243`, `-spouse:26-272`
- Clear, short; good format messages ("Enter all 9 digits (7 entered so far).").
- Section title and Clear hidden by the component's CSS (PE-10); no person in the heading; no Reset.
- 4 rare questions always visible (PE-16); typed SSN / PIN / birth date masked at once (PE-13); year-first dates (PE-14).
- Spouse labels inconsistent ("Spouse's first name", "Spouse middle initial", "Spouse's Occupation").
- "Occupation *" required though it does not affect the tax; placeholder "e.g. Software Engineer".
- Spouse copy: "Spouse's date of death (if your spouse has died)" always shown.

**Address (Family Head)** - `form-address-taxpayer.component.ts:43-235`
- Opening question / option mismatch, no default, no boxes until answered (PE-15).
- U.S. and foreign blocks are duplicated field sets; switching type keeps street and city, good.
- "Apartment number" for what the form calls "Apt. no."; "County (optional)" - the only label that says optional.
- State list has no search; ZIP message is good ("Enter the 5-digit ZIP code, or all 9 digits of a ZIP+4").
- Two generic red lines at the bottom of the card instead of per-field messages for street / city / state.

**Address (Spouse)** - `form-address-spouse.component.ts:50-253`
- Sensible "same address" default with a preview of the address.
- Ticking the box also hides the spouse's email and phone (they are inside the same `*ngIf` block - from code), so a spouse at the same address cannot give their own phone.
- No section title, no Clear; "Family Head" x3.
- "Was your spouse's main home in the United States ..." repeats the household fact (PE-7).

**Filing status (Family Head)** - `form-filing-status-taxpayer.component.ts:92-460`
- Expert pick list first, facts second (PE-2); 26 gated boxes in one card (PE-23).
- Conflict messages are well written, but they are the main guidance the screen gives.
- "In 2026, when did you and your spouse live in the same home?" - a good single question replacing two yes/no questions; its options are long.
- Community-income percentages and partner amounts belong with income, not here.
- Separate-returns panel under the bar, shown to everyone, in jargon (PE-3).
- `type="number"` boxes for money and percent (spinner arrows, no formatting).

**Filing status (Spouse)** - `form-filing-status-spouse.component.ts:43-132`
- Usually a locked line or an info note (PE-12).
- Speaks about "the spouse" in the third person on the spouse's own tab ("Did the spouse pay more than half the cost of keeping up their own home"), while the advisory says "lived apart from you".
- No section title, no Clear.

**Digital assets (both tabs)** - one required Yes/No; two components, two wordings (PE-29); the card title repeats the heading; a whole screen for one tick box (PE-11). Subtitle is good: "Form 1040 asks everyone ... It must be answered Yes or No."

**Presidential election campaign (both tabs)** - one Yes/No; good subtitle ("Your tax or refund won't change."); two components; Spouse copy has an extra line and an inline style; card title in Title Case.

**Third party designee (both tabs)** - `form-third-party-designee.component.ts:26-116`
- Built outside the shared look (no `form-view`, no section card, own field grid, `.hint-error`).
- Heading in Title Case; no subtitle; the explanation sits inside the title block and ends "This authorization ends no later than April 15, 2028."
- "Personal identification number (PIN)" is not explained on screen - easy to confuse with the IP PIN from Identification.
- Phone has its own "outside the U.S." tick (differs from Address).
- Enter is suppressed on this form only (`(keydown.enter)="prevent($event)"`) - on every other Personal screen Enter saves.
- No stars on the three boxes that become required after Yes.

**Dependent** - `form-dependent.component.ts:66-437`
- The most developed screen: named questions ("Was Dana ..."), verdict worked out, born-or-died note, "Saved. Still to answer: ..." list.
- Too long and in IRS order (PE-21); duplicate citizenship questions; verdict at the bottom.
- Dead-end wording for a married dependent (PE-22).
- Trump account: 14 more boxes incl. a free-text State and Country; four form references in labels.
- "X's own tax return" button and 14 last-year figures are another job on the same page.
- No Prev/Next (the tab's walk is only this screen, `shell:2758`), so the bar shows Reset and Save alone.

**Own children (Dependent tab)** - `form-dependent-own-children.component.ts:64-141`
- Name is unclear in the sidebar ("Own children" - whose?). Heading "Own children (Dana)" is better.
- Child SSN and birth date not masked (PE-18); SSN placeholder "123-45-6789".
- Cards titled "Child 1", "Child 2" even after a name is typed; Yes/No labels say "the child".
- Only "months lived together" has help; "Relationship" pick list unexplained.
- Has Clear + Remove per card and Reset - follows the newer pattern.

**Refund and amount owed (Applications)** - bank boxes exist only after a compute; first question is the Schedule 3-A one; line numbers in titles; account number once, masked (PE-24, PE-13). The lower half (last year's tax, penalty waiver, annualized income, farming) is specialist material on the same page as "where do I want my refund".

**Estimated tax payments (Applications)** - clear rows per period, "Use $X for all four periods" shortcut, statement amounts listed as "added ... don't enter it again" with links. Weak spots: "Former spouse" one-question section; labels with line numbers ("its line 36"); dates year-first.

**Person tabs (add / remove)** - `shell:351-403`
- Tabs show first names once known, else "Family Head", "Spouse", "Dependent 1".
- "Add spouse" and "Add dependent" live only here - nothing on Filing status or in the scenarios leads to them.
- Add dependent opens a draft with only the Personal section; the tab appears after the first save.
- "Delete selected" (PE-8).
- Switching to a person always opens Identification (`selectPerson`, `shell:2286-2296`), not the screen the user was on for that person.

---

## Top 10

1. **PE-2** Filing status expects the user to know the IRS status names; ask the facts first and propose the status.
2. **PE-1** Personal screens run in alphabetical order (Address, Digital assets, Filing status, Identification ...).
3. **PE-3** Being married is entered in five unconnected places; "Married filing jointly" does not create the spouse.
4. **PE-13** SSN and bank numbers are hidden while typed and asked once.
5. **PE-21** Dependent: about 56 possible questions in statute order; the common child case needs four.
6. **PE-24** Bank details are under Applications and appear only after a return has been computed.
7. **PE-14** Dates are typed year-first.
8. **PE-8** "Delete selected": vague, next to the Add buttons, silent on failure.
9. **PE-5 / PE-11 / PE-12** Screens with nothing for most people: the carryover list, six one-question screens, the spouse's locked filing status.
10. **PE-32 / PE-10 / PE-18** Nine core components carry about 940 lines of their own CSS and three builds of the same controls; Clear, Reset, section titles and masking differ screen to screen.

Severity counts: High 8 (PE-1, 2, 3, 8, 13, 14, 21, 24) - Medium 23 - Low 6 (PE-28, 29, 31, 33, 34, 36). Total 37.

---

## An ideal first 10 minutes (in words)

**Minute 0-1.** The user signs in and sees one sentence - "Let's get your 2026 return started. About 10 minutes for the basics." - and one choice: "Upload last year's return (fastest)" or "Start from scratch". A line under the upload box says what happens to the file. If they upload, the app reads it while they carry on.

**Minute 1-3, About you.** One screen titled with nothing but "About you": first name, middle initial, last name; Social Security number (digits visible while typing, hidden on leaving, "Used only for your return" beside it); date of birth as month / day / year; occupation; then the home address, U.S. boxes already showing, state and ZIP sized to fit. "Less common situations" is a closed line at the bottom. The button says "Save and continue". Anything read from last year's return is already there with a small "from your 2025 return" mark.

**Minute 3-5, Your household.** "Were you married on December 31, 2026?" Yes opens three boxes for the spouse (name, SSN, birth date) and "Did you live together all year?". "Did anyone else live with you that you support - children, parents?" Yes adds a person with name, SSN, birth date, relationship and "lived with you all year?". Each child shows its result at once: "Mia is your dependent - child tax credit." Only an unusual answer opens more questions for that person.

**Minute 5-6, How you will file.** The app says what it worked out: "You'll file as Married filing jointly. That usually gives the lowest tax." or "You can file as Head of household - a larger standard deduction than Single." A link shows the other statuses and why they do or do not apply; a couple sees "Compare filing together and separately" for later, once income is in.

**Minute 6-8, What happened in 2026.** Ten large, plain choices (had a job, had a second job or side work, bank interest, investments or crypto, retirement income, bought or sold a home, paid for college, had a baby, health insurance from the Marketplace, something else - search). Each tick adds the papers the user will need to a short list: "You'll need: Form W-2 from each employer; Form 1099-INT from your bank."

**Minute 8-10, First paper in.** The app opens the first item on that list - "Add your Form W-2: upload a photo or type it in". When it is saved the user lands on a home page that replaces today's checklist: what is done, what is next, a running "refund so far" figure, and at the end of the list "Three quick questions (crypto, $3 campaign fund, who may talk to the IRS)" and "How do you want your refund?".

Throughout: one progress line for the whole return, the person's first name instead of "Family Head", no form numbers in labels, Back and "Save and continue" on every screen, and no screen that asks nothing.

---

## What I did not cover

- Nothing was seen in a browser: spacing, colours, wrapping at 1366 / 1440 / 1920, focus rings and which of two competing CSS rules wins are read from code. Items marked "from code, not seen live" need a screenshot check (especially PE-10's hidden section headers and PE-19's field widths).
- Help popup texts: read for Identification and the Filing status list only; the others (`data/address-help.ts`, `dependent-help.ts`, `filing-status-help.ts` beyond the first entry, `third-party-designee-help.ts`, `digital-assets-help.ts`, `presidential-election-help.ts`, `refund-help`) were not reviewed for length or accuracy.
- Intake YAMLs (`C:/us-tax/yamls/identification-*.yaml`, `address-*.yaml`, `filing-status*.yaml`, ...) were not compared with the screens.
- Backend: which missing Personal answers actually block the compute was not traced; "required" above means the UI's list (`utils/personal-requirements.ts`). What the server deletes when a spouse or dependent is removed was not traced.
- Refund and amount owed and Estimated tax payments: templates read, logic not; the lower (Form 2210) half of Refund was only skimmed. Premium tax credit (health coverage) not read.
- The dependent tab's Incomes / Deductions / Applications screens (Employment, Tips, Kiddie income, Child's int. & dividends ...) and the statement picker's catalogue content were out of my area.
- The legacy components still imported by the shell but not in any menu (`form-dependents`, old `spouse` / `you` forms) were not reviewed.
- The topbar (year, compute button), sign-in and the help modal component itself.
