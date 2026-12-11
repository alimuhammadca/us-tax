# Visual pass - Personal screens (family head, spouse), dependent-tab input screens, new-dependent draft

Reviewer: visual pass, phase 2 (2026-12-10). Analysis only. Everything below was **seen in the screenshots** and measured from
`data/metrics/*.json` unless a line says otherwise. Tiles used for tall pages: `tiles/visual_personal/` (script `slice.py`,
numbers table `tab.py`). All positions are at 1440x900 (content column 1,057 px wide, visible height 809 px).

## Scope: 25 screens

| Group | Screens (form id) | States looked at |
|---|---|---|
| Family head, Personal (6) | `filing-status`, `identification-taxpayer`, `address-taxpayer`, `digital-assets-taxpayer`, `presidential-election-campaign-taxpayer`, `third-party-designee-taxpayer` | default + expanded (3 are pixel-identical in both states) |
| Spouse, Personal (6) | `filing-status-spouse`, `identification-spouse`, `address-spouse`, `digital-assets-spouse`, `presidential-election-campaign-spouse`, `third-party-designee-spouse` | default; expanded for Identification |
| Dependent tab (12) | `dependent`, `own-children-dependent`, `employment-dependent`, `tips-dependent`, `capital-gain-loss-dependent`, `child-interest-dividends`, `income-adjustments-dependent`, `kiddie-income-dependent`, `medicaid-waiver-dependent`, `uncollected-ss-medicare-dependent`, `additional-deductions-dependent`, `estimated-tax-payments-dependent` | default + expanded |
| Draft (1) | `draft__dependent` ("Dependent (new)") | default (1440) |

Comparison sample (10 Incomes / Deductions input screens, family-head tab): Interest income, Dividend income, Social Security
benefits, IRA income, Other incomes, Capital gain/loss, Standard or itemized deductions, Education credits, Child and dependent
care, HSA. Six were looked at as pictures (Dividend, Social Security, Standard or itemized, Education, Child care, HSA); the other
four by their numbers plus the dependent copy of Capital gain/loss.

---

## A. Verification of items flagged "from code, not seen live"

| # | Flagged item (source) | Verdict | What the screenshot shows |
|---|---|---|---|
| 1 | Section title and Clear hidden on Identification and Address (PE-10) | **Confirmed** on 3 screens | `identification-taxpayer.default.png`, `identification-spouse.expanded.png`, `address-taxpayer.default.png`: no "Taxpayer identity" / "Spouse identity" / "Home address" heading and no Clear anywhere. The metrics still find the section in the page with `title` set and `hasClear: true`, so both exist and are hidden. The fields sit straight on the white page card with no section box (section padding 0, border 0, transparent). `address-spouse` has no title and no Clear either, but there it is simply not in the page. |
| 2 | Grey "File as married filing separately" panel under the Save bar (PE-34) | **Confirmed** | `filing-status.default.png`: the Prev / Save / Next bar ends at y=487; a grey panel starts 16 px lower (y=503, 206 px high, background `#f9fafb`, border 1px `#d1d5db`, radius 8). Heading "File as married filing separately (MFS)?" 16 px, four lines of 14 px text (498 characters), then a centred solid green button "Generate separate returns for both spouses" (358x39, `#10b981`). It shows with no filing status chosen and no spouse on the account. |
| 3 | Year-first date entry (PE-14) | **Confirmed** | Placeholder "YYYY-MM-DD" on every date box seen: Identification x2 (2 each), Dependent (2), draft (2), Own children, Estimated tax payments, Additional deductions ("Date the loan was taken out"), Capital gain/loss ("Date sold", "Date the hedge was closed"). One more variant: Employment (dependent), Chapter 11 section, uses the browser's own date box showing "yyyy-mm-dd" in lower case with a black calendar glyph at the far right of a 993 px box. |
| 4 | Masked SSN / bank fields (PE-13) | **SSN and date of birth confirmed; bank fields not in this area** | `identification-taxpayer.default.png`: the saved SSN shows as 11 dots and the metrics record the box as `input:password`; the saved date of birth shows as 10 dots. `dependent__dependent.default.png`: date of birth shows as 9-10 dots. Each has an eye icon 28 px left of the help icon. Routing / account numbers are on Refund and amount owed, outside this area - not checked. |
| 5 | Dependent Employment says "Your wages" under a dependent's name (IN, line 472) | **Confirmed** | `dependent__employment-dependent.default.png`: title "Employment income (Sample)", intro "Tell us about pay Sample received...", then section "Your wages" and the question "Did you receive any wages (including household employee wages) during the tax year? *". Expanded: every question stays in "you" ("Are you missing one or more Forms W-2...", "Did the person paying you control what you did...", "Were you a debtor in a chapter 11 bankruptcy case..."). |
| 6 | "Delete selected" beside the Add buttons (PE-8) | **Confirmed** | Every screenshot: "Add spouse" (122 px), "Add dependent" (142 px), "Delete selected" (144 px) in one row, all 31 px high, 8 px apart. Delete is red text `#d92d20` on `#fffbfa` with a pink border; faded on the family-head tab; fully enabled on the spouse tab, the dependent tab **and the unsaved draft** (where no tab is selected). |

---

## B. How far the Personal screens deviate from the rest

### The pattern the sample follows (9 of 10 sampled Incomes / Deductions screens)

| Property | Value on the sample | Sample screens that differ |
|---|---|---|
| Screen title | `Name (person)`, 21.6 px / 700, `#0f172a`, margins 21.6 / 21.6, top at y=125, thin rule under it | none |
| Intro note | 14.7 px, `#64748b`, 20 px below the rule, 20 px before the first section | none |
| Section | white box, 1px `#e5e7eb` border, radius 16, padding 20 / 24, title 15.7 px / 700 | Child and dependent care (no box, title 16 px black) |
| Gap between sections | 48 px | Standard or itemized (24), Child care (0-12) |
| Section Clear | pill, 56x22, 1px border, 12 px text | none |
| Label | 12.8 px / 600 `#475569`, above the box, 5.6 px gap (11.2 px above a radio row) | Child care (16 px, 0 gap) |
| Text / money box | 41 px high, radius 8, grey fill `#f9fafb`, no visible border, 14.4 px text; 3 across at 298 px or 2 across at 460 px | Child care (993 px full width), HSA (4 across at 218) |
| Dropdown | 39 px high, radius 6, white, 1px `#cbd5e1`, 16 px text | none (it is the same mismatch everywhere) |
| Yes/No | 20 px ring, green when chosen, 24 px between options | Interest, Dividend, IRA, Child care use the small 13 px blue browser radio (4 of 10) |
| Help icon | 15.2 px grey `#64748b`, at the far right of the row | none |
| Bottom bar | "Reset" left, "Save" right | none |

### Scorecard: the 25 screens in this area against that pattern

| Property | FH Personal (6) | Spouse Personal (6) | Dependent tab + draft (13) |
|---|---|---|---|
| Title names the person | 0 / 6 | 0 / 6 | 13 / 13 |
| Title size, colour, spacing | 2 / 6 (Filing status, Designee) | 4 / 6 | 13 / 13 |
| Intro note 14.7 px `#64748b` | 0 / 6 | 1 / 6 (Digital assets) | 12 / 13 (Tips has none in default) |
| Fields inside a bordered section box with a visible title | 3 / 6 | 2 / 6 | 11 / 13 (Tips screening box and Uncollected differ) |
| Pill Clear | 0 / 6 | 2 / 6 | 11 / 13 |
| 20 px green Yes/No | 0 of 5 with radios | 0 of 4 with radios | 10 / 13 (Tips, Medicaid waiver, Uncollected use browser radios) |
| Grey 15.2 px help icon | 0 / 6 | 2 / 6 | 13 / 13 |
| Reset + Save bar | 0 / 6 (Prev / Save / Next) | 0 / 6 | 13 / 13 |
| Label-to-box gap 5.6 px | 0 / 6 | 0 / 6 | 13 / 13 |

**In one sentence:** the dependent-tab screens are the same family as Incomes and Deductions (10 of 13 match on every row);
the 12 family-head and spouse Personal screens match on **no** screen - not one of the twelve passes more than 4 of the 9
rows, and Identification x2 and Address (FH) pass none. Inside the Personal section itself there are four different looks
(VP-1). The only two things all 25 screens share with the sample are the outer page card (padding 32, radius 12) and the
borderless grey text box.

---

## C. Patterns

### VP-1 Four different looks inside a six-item section
- **Screen(s):** all 12 FH / spouse Personal screens.
- **Kind:** UI / Consistency | **Severity:** High
- **What the user sees:** stepping down the sidebar (Address, Digital assets, Filing status, Identification, Presidential, Designee) the page changes shape at every click:
  - **Look 1 - flat** (Identification x2, Address FH; `address-spouse` for the header only): title at y=103 with no rule, colour `#111111`, sub-line 4 px under it at 14.4 px `#7b8087`; no section box; fields from x=32; labels 17.6 px above the boxes; rows 95 px apart; small blue browser radios; green help icons.
  - **Look 2 - small title** (Digital assets FH, Presidential FH): title 18.7 px pure black at y=122, no rule; note 15.2 px `#6b7280`; section box; Clear as plain grey text (no pill); question at 12.8 px; small blue radios; green help icon.
  - **Look 3 - standard header, own body** (Filing status FH + spouse, Digital assets spouse, Presidential spouse): title 21.6 px at y=125 with rule; note at 15.2 px (Filing status) or 14.7 px (Digital assets spouse); pill Clear on the two spouse screens, text Clear on Filing status FH; unstyled radios stacked on two lines on the two spouse screens.
  - **Look 4 - no section box** (Third party designee x2): Title Case "Third Party Designee", then a 16 px bold "Third party designee" line, a 14.4 px dark paragraph, a 16 px question, labels at 14 px, 13.6 px help icons, three boxes 13.6 px apart.
- **Numbers:** first control starts at y=211 (Look 1), y=320 (Look 2), y=340 (Look 3), y=307 (Look 4). Three title styles, four intro-note styles (14.4 `#7b8087`, 15.2 `#6b7280`, 14.7 `#64748b`, 14.4 `#475569`), three help-icon styles (16 px green on 7 screens, 15.2 px grey on 2, 13.6 px grey on 2), three Clear treatments (text, pill, hidden / absent).
- **Why it hurts:** these are the first screens a new user fills. The title jumps 22 px up and down and the content jumps 130 px between neighbouring items, so the eye has to re-find the first question every time. It reads as six screens by six authors.
- **Suggested direction:** rebuild all 12 on the section-box pattern in part F; no screen keeps its own styles.
- **Shared by:** 12 of 12.

### VP-2 Section title and Clear are in the page but invisible on Identification and Address
- **Screen(s):** `identification-taxpayer`, `identification-spouse`, `address-taxpayer`.
- **Kind:** UI / Consistency | **Severity:** Medium
- **What the user sees:** 11 fields (Identification) or 10 (Address) with no grouping heading and no way to clear them. The 11 Identification fields mix three topics with no break: name / numbers / dates / occupation, then three unrelated Yes/No questions ("Not valid for employment", citizenship, combat zone).
- **Why it hurts:** every other screen in the app lets the user clear a section; the two most-typed screens do not. With no box and no heading, the three rare-case questions look as important as the name.
- **Suggested direction:** show the box, the title and Clear; split Identification into "Name and numbers" and "Special situations".
- **Shared by:** 3 screens.

### VP-3 Text boxes are almost invisible; dropdowns and date buttons are not
- **Screen(s):** every screen in the area with a text or money box (15 of 25) - app-wide.
- **Kind:** UI / A11y | **Severity:** High
- **What the user sees:** a text or money box is a `#f9fafb` rectangle with a transparent border on a white card - a contrast of about 1.04 to 1. On `dependent__dependent.default.png` the empty "Middle initial" and "Last name" boxes can only be found by their labels. Right next to them a dropdown has a white fill, a 1px `#cbd5e1` border and a chevron, and a date box has a bordered white calendar button welded to a borderless grey box. Placeholder text is about `#9ca3af` on `#f9fafb` (about 2.4 to 1).
- **Numbers:** text box 41 px high, radius 8, 14.4 px text; dropdown 39 px high, radius 6, 16 px text. In a row of three ("Social security number", "Date of birth", "Relationship to you" on Dependent) the dropdown's top edge is 3 px higher than the two boxes (y=403.9 against 406.9) and its text is 1.6 px larger.
- **Why it hurts:** "shapes and sizes of the boxes" is the owner's stated concern. Users cannot see where to click, a filled box and an empty box look alike, and two control types in the same row do not line up.
- **Suggested direction:** one field recipe for input, dropdown and date: white fill, 1px `#cbd5e1` border, 40 px high, radius 8, 14.4 px text, placeholder no lighter than `#6b7280`.
- **Shared by:** all input screens (app-wide); 15 of 25 here.

### VP-4 Box widths follow the grid, not the content
- **Screen(s):** Identification x2, Address FH, Dependent, draft, Own children, Third party designee, Estimated tax payments, Kiddie income, Tips.
- **Kind:** UI | **Severity:** Medium
- **What the user sees (measured):**
  - Identification: "Occupation" 993 px; "Identity Protection PIN" (6 digits) 487 px; SSN (11 characters) 487 px; first name 381, middle initial (1 letter) 191, last name 381.
  - Address: "ZIP code" (5 digits) 318 px - the same as City and State; "Apartment number" 487 px (as wide as the street box); "County (optional)" 993 px; "Phone number" 487 px.
  - Dependent / draft / Own children: every box 298 px - "Months lived with you" (0-12), SSN, first name. The middle initial is as wide as the last name (on Identification it is half).
  - Third party designee: PIN (5 digits) 322 px.
  - Tips: every money box is 460 or 943 px wide; Kiddie income money boxes 460; Estimated tax payments money boxes 298.
  - Money boxes in this area therefore come in 4 widths (298, 460, 885, 943) plus 181 on the dependent Employment bankruptcy block.
- **Why it hurts:** width is the cheapest hint of what to type. A 993 px box for "Analyst" and a 318 px box for "12207" give no hint, and long boxes make short answers look lost.
- **Suggested direction:** a small set of widths by content: 1-2 characters 72 px, ZIP / PIN / months 120, SSN / date / money 180, names / city 300, street 480; never full width for a single-line answer.
- **Shared by:** 10 of 25.

### VP-5 Vertical rhythm: 95 px rows on one screen, 66 px on the next, and boxes touching the next label
- **Screen(s):** Identification x2, Address FH (loose); Dependent, draft, Tips, Dividend-style rows on other dependent screens (tight).
- **Kind:** UI | **Severity:** High
- **What the user sees (measured):**
  - Identification / Address FH: label 17.6 px above its box; 54.5 px from the bottom of a box to the top of the next box; a full row every 95.4 px. Yes/No rows 75.5 px apart with the radios 12 px under a 16 px-tall label.
  - Dependent / draft: label 5.6 px above its box; the "First name" box ends at y=381 and the "Social security number" label starts at about y=384 - **3 px**. The row below ("Was Sample a U.S. citizen...") starts 12 px under the boxes. Rows 66 px apart, Yes/No questions 62 px apart.
  - Same screen, between sections: **48 px** of grey-white gap, plus about 44 px of empty space inside the bottom of each section box. So the space between two related questions (3-12 px) is a fraction of the space between a box edge and nothing.
  - Tips (dependent, expanded): "Employer name" box bottom to "Total cash and charge tips received" label about 9 px; sub-heading "Allocated tips (W-2 box 8)" then the label with the same words 2 px under it.
  - Last question to button bar: 20 px padding + rule everywhere (consistent). Title to first section: 131 px on the standard screens (title 21.6 + margins + rule + note), 73 px on Identification.
- **Why it hurts:** on Dependent the label visually belongs to the box above it as much as to its own, so "Social security number" reads as a caption for "First name". On Identification the opposite: a third of the height is air and the screen needs a scroll for 11 fields (899 px page, 809 px window).
- **Suggested direction:** one rhythm everywhere: label 6 px above box; 20 px between questions; 32 px between sections; 12 px under the last question in a section.
- **Shared by:** 6 screens clearly; the 3-px collision is on Dependent, draft and Tips.

### VP-6 Yes/No controls: three looks, two of them unfinished
- **Screen(s):** see counts.
- **Kind:** UI / Consistency | **Severity:** Medium
- **What the user sees:**
  - 20 px ring, thick green ring when chosen, options 24 px apart: Dependent, draft, Own children, Employment, Capital gain/loss, Child's interest, Income adjustments, Kiddie income, Additional deductions, Estimated tax payments (10 screens).
  - 13 px blue browser radio, options in a row: Identification x2, Address FH, Digital assets FH, Presidential FH, Designee x2, Tips, Uncollected (9 screens).
  - 13 px browser radio with **no layout at all**: Digital assets (spouse) and Presidential (spouse) stack "Yes" and "No" on two lines 21 px apart with the text touching the circle; Medicaid waiver (dependent) puts them on one line as "(o)Yes ( )No" with one space between the options.
  - Dependent Employment: the unanswered "Yes" / "No" words are drawn in a very pale grey (they look disabled) while every other screen draws them dark; after answering, the chosen "Yes" is still pale next to a green ring.
- **Why it hurts:** the commonest control in the app looks different on neighbouring screens, and on three screens it looks broken. Pale option text reads as "you cannot answer this".
- **Suggested direction:** one Yes/No component (two 40 px-high pill buttons or the 20 px ring), dark text, used on all 22 screens with radios.
- **Shared by:** 22 of 25 (3 screens have no radios).

### VP-7 Three different bottom bars, and the Personal one has no Reset
- **Screen(s):** FH + spouse Personal (Prev / Save / Next on 10; Prev / Save on Designee x2); dependent tab (Reset / Save on 13, including the two dependent Personal screens).
- **Kind:** UX / Consistency | **Severity:** Medium
- **What the user sees:** all buttons 110x42, radius 8. "Prev" outlined navy at the left; "Save" pale indigo `#eef4ff` with indigo text; "Next" solid navy `#23305a`. On the dependent tab "Reset" (grey outline, circular-arrow icon) takes Prev's place and there is no Next. On Designee, Save jumps 118 px to the right into Next's place. "Dependent" and "Own children" sit under a sidebar heading called Personal but have no Prev / Next.
- **Why it hurts:** the palest button is the one that keeps the user's work; the darkest one leaves the screen. The user learns "bottom right = Next" on five screens and then presses Save on the sixth without meaning to, or looks for Next on the dependent's screen and finds none.
- **Suggested direction:** one bar everywhere: Back (left), Save and continue (right, solid); Reset moves into the section header beside Clear or into a menu.
- **Shared by:** 25 of 25 (three variants).

### VP-8 The title does not say whose screen it is on the 12 Personal screens
- **Screen(s):** all FH and spouse Personal screens.
- **Kind:** UX / Consistency | **Severity:** Medium
- **What the user sees:** "Identification", "Address", "Filing status", "Digital assets", "Presidential election campaign", "Third Party Designee" - the same words on the family-head tab and the spouse tab. The only cue is the dark pill on a 28 px-high tab ("E2E" / "Spouse"). All 13 dependent screens and all 10 sampled Incomes / Deductions screens say "(Sample)" / "(E2E)".
- **Also:** the word "Personal" is shown three times before the content (top bar 24 px, sidebar section, and the section's own title one more time for the item); on Filing status the words "Filing status" appear four times in 230 px (sidebar, screen title, section title, field label).
- **Suggested direction:** "Identification - Dana" on every screen; drop the section title when it only repeats the screen title.
- **Shared by:** 12 of 12; the repeated section title also on Digital assets x2, Presidential spouse, Income adjustments (dependent).

### VP-9 Help icon at the far edge, one per question, in three sizes and two colours
- **Screen(s):** all 25.
- **Kind:** UI | **Severity:** Low
- **What the user sees:** for a full-width question the icon sits at the right edge of the section, up to 940 px from the end of a short label ("Is Sample blind?" ... icon). In a three-column row it sits at the right end of each 298 px column, so a row shows three icons, and on SSN / date-of-birth rows an eye icon sits 28 px left of it. Dependent has 19 help icons in default and 22 expanded; Identification 11; Tips expanded 37. Colours: green `#059669` 16 px on 7 Personal screens (about 3.8 to 1 on white), grey `#64748b` 15.2 px elsewhere, 13.6 px on Designee.
- **Why it hurts:** the icon is not visually attached to the question it explains; a column of identical icons down the right edge is noise.
- **Suggested direction:** icon directly after the label text, one colour and size, and only where there is something to explain.
- **Shared by:** 25 of 25.

### VP-10 Statement counters on the dependent tab disagree with each other
- **Screen(s):** `employment-dependent`, `medicaid-waiver-dependent`, `tips-dependent`, `uncollected-ss-medicare-dependent`.
- **Kind:** Trust | **Severity:** High
- **What the user sees:** on the same dependent ("Sample", who has no statements): Employment income shows a red chip "Forms W-2 (Wage and Tax Statement) on file: 0" and the blue note "No Form W-2 ... is on file yet"; Medicaid waiver payments and Tip income show a green chip "Forms W-2 (Wage and Tax Statement) on file: 1"; Uncollected Social Security shows "Forms W-2 ... on file: 1" and "Social security wages on Forms W-2: $1,000". The one W-2 with $1,000 on this account belongs to the family head.
- **Why it hurts:** a parent is told their child has a W-2 with $1,000 of wages. Either three screens count the wrong person's statements or one does; the user cannot tell which. Cause not traced (analysis only) - needs a code check of what those three chips count on a dependent tab.
- **Also (look):** the chip sits right of the title on three screens and under the title, left, as two grey / blue chips on Uncollected; red-for-zero makes "no W-2" look like an error on a child's screen where it is the normal case.
- **Shared by:** 4 of the 12 dependent screens.

### VP-11 "You" and "your" under a dependent's name
- **Screen(s):** `employment-dependent` (whole screen), `tips-dependent` (checkbox lines "I received tips from a government employer...", "I received non-cash tips..."), `child-interest-dividends` and `kiddie-income-dependent` (correctly mix "Sample" and "you" = the parent, which makes the Employment screen more confusing by contrast).
- **Kind:** Language / Trust | **Severity:** High
- **What the user sees:** "Employment income (Sample)" > "Your wages" > "Did you receive any wages (including household employee wages) during the tax year? *" > "Were you a debtor in a chapter 11 bankruptcy case during 2026?" On Child's interest "you" means the parent ("Did Sample live with you..."); on Employment "you" means the child.
- **Why it hurts:** the parent answers for themselves on the child's screen. The same word means two different people on two screens of the same tab.
- **Suggested direction:** dependent screens always use the dependent's name; "you" always means the person signed in.
- **Shared by:** 2 screens wrong, 10 right.

### VP-12 Messages in four colours with no icon or box
- **Screen(s):** Dependent (expanded), Child's interest and dividends, Employment (dependent), Medicaid waiver (dependent), Filing status (spouse), Presidential (spouse).
- **Kind:** UI / A11y | **Severity:** Medium
- **What the user sees:**
  - Dependent expanded: a red 12.8 px sentence under the Marriage answer ("A married person who files a joint return ... can't be claimed as a dependent. This application doesn't support this case."), the same sentence again in dark text in the "Credit" box 110 px lower, a second red sentence in the Trump account box, and a fourth line "This application doesn't prepare a return for a married dependent." floating between the last section and the button bar, outside any box, at the page-card edge (x=32, the sections' text starts at x=57).
  - Child's interest: an orange line "Sample's dependent record has no SSN, so Sample's statements can't be matched. Add it on the dependent's record." between the section title and the first question - colour only, no icon, no link to the record.
  - Employment: light-blue info panels (border, icon, 14.4 px blue text with green underlined links inside blue text).
  - Medicaid waiver: an amber panel with a 1px amber border, bold lead-in, 24 px padding.
  - Filing status (spouse): a pale green-grey banner with an info icon inside a section box inside the page card - three nested rectangles for one sentence.
  - Presidential (spouse): section note in `#94a3b8` at 13.6 px - 2.6 to 1 on white.
- **Why it hurts:** the user cannot learn "red text = must fix, blue box = tip". The blocking message on Dependent is the smallest text on the screen and appears three times in three styles.
- **Suggested direction:** three message types only (blocking, warning, tip), each one box style with an icon, shown once next to the answer that causes it.
- **Shared by:** 6 of 25.

### VP-13 The first window is mostly chrome
- **Screen(s):** every standard-header screen (19 of 25).
- **Kind:** UI | **Severity:** Medium
- **What the user sees:** top bar 57 px, person-tab row to y=129, page-card padding 32, title at y=183-210 (screen coordinates), rule, a 2-3 line grey note, then the section title; the first answerable control starts about 410-420 px down the screen (Dependent first box at 419, Employment first radio at 414). At 900 px high that is 46% of the window; at 768 px high about 54%. The sidebar takes a further 320 px (22% of 1440, 23% of 1366). On six one-question screens (Digital assets x2, Presidential x2, Designee default x2) the whole content is one question in a 1,057 px-wide card, with 400-450 px of empty grey below.
- **Why it hurts:** the one thing the user came to do starts halfway down, and a single Yes/No is stretched across a line 940 px long with its help icon at the far end.
- **Suggested direction:** cap the content column at about 760 px, tighten the header to title + one line, and merge the one-question screens (see PE-11).
- **Shared by:** 19 of 25; one-question emptiness on 6.

### VP-14 Ragged rows when one label wraps
- **Screen(s):** draft, Own children, Third party designee, Additional deductions (dependent), Income adjustments (dependent), Kiddie income, Capital gain/loss (dependent).
- **Kind:** UI | **Severity:** Low
- **What the user sees:** labels sit above the boxes and the boxes are top-aligned to the label, so when one label in a row takes two lines its box drops 17 px below its neighbours. Own children: "Months lived with Sample in the United States in 2026" box at y=418.5, the other two at 401.5. Draft: "Months this dependent lived with you in 2026" and "Date of death, if this dependent died in 2026" both wrap (they fit on one line once the name replaces "this dependent"). Additional deductions: "Interest deducted on Schedule E (rental, royalty, partnership, S corporation)" pushes the middle box down. Designee: the "Phone number outside the U.S." tick box hangs under the middle box only, so the three-box row has an uneven bottom.
- **Suggested direction:** align the boxes of a row to the bottom; keep labels to one line at 298 px (about 38 characters) or give the long one a wider column.
- **Shared by:** 7 of 25.

### VP-15 "Add" and "Remove" look different on each list
- **Screen(s):** Own children, Estimated tax payments (dependent), Tips (dependent), Additional deductions (dependent), Capital gain/loss (dependent).
- **Kind:** Consistency | **Severity:** Low
- **What the user sees:** Own children: bordered button "Add a child" (13.3 px, 31 px high) under the box; red-text pill "Remove" beside "Clear". Estimated tax payments: a green underlined 16 px link "Add another payment" with the grey note touching it underneath (0 px gap); "Remove" pill floats at the right of an un-boxed row labelled "Other payments". Tips: "Remove" is plain red text with no pill. Capital gain/loss: bordered "Add a sale". Three green underlined links "Add a Form 1099-B ->" in the same screen mean "go to another screen", so green underlined text means both "add a row here" and "leave this screen".
- **Suggested direction:** one "+ Add ..." button under the list, one Remove style in the item header; green arrow links only for leaving the screen.
- **Shared by:** 5 of 25.

---

## D. Per-screen notes

**Filing status (FH)** `personal/filing-status.default.png`
- One dropdown 943 px wide for a six-item list; "Select filing status" at 16 px is larger than the 12.8 px label and the 15.2 px note above it.
- The grey MFS panel below the buttons (A2) is taller (206 px) than the whole form above it (142 px) and carries the only saturated-green button on the screen, so the eye lands there, not on the dropdown.
- Clear is plain grey text here; pill on the spouse copy.

**Identification (FH, spouse)** `personal/identification-taxpayer.default.png`, `spouse/identification-spouse.expanded.png`
- Page is 899 px for 11 fields: scrolls at every laptop size; the button bar is below the fold at 1440x900 by 90 px.
- Row 1 columns 381 / 191 / 381 with 20 px gutters; rows 2-3 two columns of 487; so the left edges of the right-hand boxes fall at x=433, 539 and 644 - three different column starts in four rows.
- Date boxes are 447 px + a 40 px calendar button, the only bordered element on the screen.
- Saved SSN and date of birth are dots; "E2E", "Tester" and "Analyst" are plain. Spouse labels all start "Spouse's ..." (8 times), pushing the different words to the right.

**Address (FH)** `personal/address-taxpayer.default.png`
- Opens with two radio questions side by side ("Is this a foreign address? *" with options "US address / Foreign address", and "Was your main home in the United States for more than half of 2026? *") before the street; a Yes/No-shaped question whose answers are not Yes/No.
- City / State / ZIP all 318 px; State is the only white bordered control in the row and is 2 px shorter.
- Email and phone are on this screen under the title "Address".

**Address (spouse)** `spouse/address-spouse.default.png`
- Tick box "Same as the Family Head's address" then a grey read-only box with a small-caps "FAMILY HEAD'S ADDRESS" caption (the only small-caps caption in the area apart from two sub-heads on HSA / Capital gain). Reads clearly. No section title, no Clear; Save and Next are offered with nothing changed.

**Digital assets (FH / spouse)** `personal/digital-assets-taxpayer.default.png`, `spouse/digital-assets-spouse.default.png`
- Same question, two looks: FH title 18.7 px black, radios in a row, text Clear, green icon; spouse title 21.6 px, radios stacked and touching their text, pill Clear, grey icon.
- The questions differ too: FH "...receive, sell, exchange, or otherwise dispose of any digital asset (such as cryptocurrency or an NFT)?"; spouse "...a digital asset (or a financial interest in a digital asset)?".

**Presidential election campaign (FH / spouse)**
- FH section title "Presidential Election Campaign Fund" (Title Case), spouse "Presidential election campaign". FH question 12.8 px; spouse question 16 px, preceded by a pale `#94a3b8` line that repeats it ("Indicate whether your spouse wants $3 to go...").

**Third party designee (FH / spouse)** `personal/third-party-designee-taxpayer.expanded.png`
- No section box, so it is the only Personal screen whose content sits on the bare card under a rule; question at 16 px regular weight (other screens 12.8 px semibold).
- Three boxes 322 px wide, 13.6 px apart (20-24 px elsewhere). PIN placeholder "#####" with an eye icon and a help icon; name placeholder "Full name"; phone placeholder is a UK number ("e.g. +44 20 7946 0958") once "outside the U.S." is ticked.
- No Next: the section ends here with nothing saying where to go.

**Filing status (spouse)** `spouse/filing-status-spouse.default.png`
- No input at all: an intro paragraph and a banner say the same thing twice ("...set on the Family Head tab..." / "Set the Family Head's filing status first."), then Prev / Save / Next. Save has nothing to save.

**Dependent (saved)** `dependent/dependent__dependent.default.png` / `.expanded.png`
- 2,234 px default (2.8 windows), 8 section boxes, 18 questions already showing, 19 help icons, 6 Clear pills.
- "Was Sample a U.S. citizen, U.S. national or U.S. resident alien in 2026?" (three options) is followed directly by "Is Sample a U.S. citizen, U.S. national or qualified alien?" (Yes/No) - two near-identical lines 62 px apart.
- "Where Sample lived": two boxes in a three-column grid, third column empty; "Months..." placeholder "0-12" in a 298 px box.
- "Credit" is a section box with no control: a sentence listing what is still missing, separated by semicolons. Useful content, but it looks like a question that lost its answer.
- Last gap before "Sample's own tax return" is 24 px; all other gaps 48 px. That box holds the only button inside a section ("Prepare Sample's own return", 215x31) and a note in pale grey.
- Section title "Trump account (Form 4547)" and question "Make the Trump account election for Sample (Form 4547)?" - form number twice, no plain explanation visible.

**Dependent (new, draft)** `dependent/draft__dependent.default.png`
- No tab is highlighted: "E2E" and "Spouse" are both plain text and there is no tab for the person being added; "Add dependent" is drawn pressed (grey fill, darker border). The only sign of where the user is is the title "Dependent (new)".
- "Delete selected" is live although nothing is selected.
- "this dependent" replaces the name in every label and section title; two labels wrap because of it (VP-14); the intro reads "...whether this dependent is your dependent and which credit this dependent gives you".
- 1,960 px before a single answer; the "Credit" box lists seven missing items on an empty form.

**Own children** `dependent/dependent__own-children-dependent.expanded.png`
- Cleanest list item in the area: one box "Child 1" with Clear + Remove pills, 3 + 3 fields, two Yes/No, "Add a child" below. Only fault is the dropped third box (VP-14) and no required marks at all.
- Default state is an intro line and "Add a child" only - a good empty state.

**Employment (dependent)** `dependent/dependent__employment-dependent.expanded.png`
- "You" wording (VP-11); pale option text (VP-6); W-2 count 0 while sibling screens say 1 (VP-10).
- "Chapter 11 bankruptcy" starts directly under the first section's bottom edge (0 px gap measured) with no box: heading at x=32 (card edge) while everything above starts at x=57; labels 16 px; "Yes / No" row touches "Date the chapter 11 case began" (0 px); one money box sits under its label (181 px wide) and the next sits to the right of its label on the same line; a 993x81 text area with a 12.8 px note under it.
- Sub-headings "Household employee wages without a Form W-2 (Wage and Tax Statement)" and "Incarceration wages" are 15.2 px bold with the first question 2-3 px under them.

**Tips (dependent)** `dependent/dependent__tips-dependent.expanded.png`
- 3,667 px; the capture opened two employers and the second is a full repeat of the first (about 1,050 px each).
- Money placeholders are sentences ("Enter total cash/charge tips", "Enter tips reported", "Enter W-2 box 3") where every other screen shows "0.00".
- A grey panel "Any of these less common situations apply?" nests three tick boxes, each revealing a label and a box indented a further 24 px (left edges at 57, 74, 78 and 98 px - four indents in one section).
- Sub-heading and label identical: "Allocated tips (W-2 box 8)" / "Allocated tips (W-2 box 8)".
- A 16 px black note with an inline info icon ("These tips stay on Form 1040, line 1c...") is larger than the questions around it.

**Capital gain/loss (dependent)** `dependent/dependent__capital-gain-loss-dependent.expanded.png`
- 7,117 px (8.8 windows). "Sample's statements" asks four pairs "Did Sample get a Form ...?" / "Has Sample entered it under Statements?" plus a ninth summary question - nine Yes/No rows, 62 px apart, each with a far-right help icon.
- Sale row mixes a dropdown (white, bordered), a tick box, two dates, three money boxes and two Yes/No in a 3-column grid; the Yes/No questions inside the grid wrap to three lines at 298 px.
- Small-caps sub-head "TOTALS FROM A FORM 1099-B YOU HAVEN'T ENTERED (RARE)" with a rule - a fourth heading style.

**Child's interest and dividends** `dependent/dependent__child-interest-dividends.expanded.png`
- Title is the long form "Child's interest and dividends (Sample)"; the sidebar says "Child's int. & dividends". First section is titled "Form 8814 election".
- Orange unboxed warning (VP-12). Money labels carry line numbers "(line 1a)", "(line 2b)".

**Income adjustments (dependent)**
- Three tidy boxes; the note under the first question is dark 12.8 px text ("On Sample's own return only the IRA deduction ... is asked here") - useful, but styled like a label.
- "Trump account (Form 5329 Parts X and XI)" as a section title; three money labels of two lines each.

**Kiddie income** `dependent/dependent__kiddie-income-dependent.default.png`
- 1,406 px with 4 sections showing by default and nothing gating them; title "Kiddie income", section "Kiddie tax".
- A closing sentence with a link sits outside any box between the last section and the bar ("Instead, you may be able to report Sample's interest and dividends on your own return: Child's int. & dividends -> ...").
- Money boxes 460 px here, 298 px on the neighbouring screens.

**Medicaid waiver (dependent)**
- Section titled "Screening" (a program word). Radios unstyled (VP-6). Amber panel is the heaviest object on the screen.

**Uncollected Social Security (dependent)**
- Own layout: two chips under the title, then the note, then a tinted panel (`#f8fafc`, border `#cbd5e1`, radius 9.6, padding 16 / 20) whose heading is the question itself at 16.8 px bold over two lines, a three-bullet list, a paragraph with nested brackets "(Schedule C (Profit or Loss From Business))", and radios with sentence-long options. No section title, no Clear.
- Intro says "Tell us if a firm paid them ... when Sample was really its employee" - "them" and "Sample" in one sentence.

**Additional deductions (dependent)**
- First box "On Sample's own return" is text only, then "Car loan interest" with one question, then "Vehicle 1" with 6 Yes/No in a row down the page (62 px each) and a 3-box row.
- An instruction line "If a defective vehicle was replaced under a state lemon law, enter the replacement vehicle's VIN." sits between two rows in label-grey with no box of its own.

**Estimated tax payments (dependent)**
- Four money boxes stacked one per row at 298 px with 645 px empty to their right; further down four "Withheld ..." boxes are laid three per row + one. Same kind of data, two layouts on one screen.
- Three-option radio with long options ("Other withholding (Forms 1099-R, other Forms 1099, Forms W-2G)") fits on one line at 1440; not checked at 1366.

---

## E. Missing

- **A place for the person's name on screen.** Personal screens never show whose data it is except the tab pill (VP-8).
- **A tab for the dependent being added.** The draft has no tab, so "where am I" and "how do I cancel" have no answer; the only exits are the sidebar and "Delete selected".
- **Remove-this-person on the person's own screen** (Dependent, spouse Identification) instead of a shared "Delete selected".
- **A required-fields legend and a visible "saved" state.** Stars appear on 5 of 11 Identification fields with no legend; Dependent shows stars on 4 fields while its "Credit" box lists 4-7 answers that are in fact needed.
- **Read-back of masked values.** A saved SSN shows as 11 dots with no last-four hint, so the user cannot confirm what was saved without pressing the eye.
- **Progress within the section.** Six Personal items, no "2 of 6", no tick on finished items in the sidebar (sidebar icons do not change).
- **A summary of the household.** Nothing shows "You, spouse, 1 dependent" with completeness; the dependent's "Credit" sentence is the closest thing and is buried in the fifth box.
- **Empty-state guidance on the spouse Filing status and spouse Address screens** - they are stops with nothing to do; a guided flow would skip them.

---

## F. The dominant pattern in this area, precisely (candidate standard)

Taken from the 10 dependent-tab screens that agree with 9 of the 10 sampled Incomes / Deductions screens:

- **Page card:** white, radius 12, padding 32, shadow `rgba(15,23,42,.05) 0 1px 3px`; content width 993 px inside it.
- **Title:** Sora 21.6 px / 700, `#0f172a`, text `Screen name (Person)`, 21.6 px margins, a 1px `#e4e7ec` rule under it. Optional status chip at the right of the title line (pill, 12-13 px).
- **Intro note:** DM Sans 14.7 px, `#64748b`, 1-3 lines, 20 px above the first section.
- **Section:** white box, 1px `#e5e7eb`, radius 16, padding 20 / 24; title Sora 15.7 px / 700 `#0f172a` at the left; "Clear" pill at the right (56x22, 1px `#d7dee7`, 12 px, `#475569`); list items add a red-text "Remove" pill beside it. 48 px between sections.
- **Question:** label above, DM Sans 12.8 px / 600 `#475569`; 5.6 px to a text box, 11.2 px to a radio row; help icon 15.2 px `#64748b` at the right end of the row / column.
- **Text and money boxes:** 41 px high, radius 8, fill `#f9fafb`, transparent border, 14.4 px text, placeholder "0.00" for money; three per row at 298 px with 24 px gutters (left edges at 57 / 379 / 702 px from the content edge) or two per row at 460 px.
- **Dropdown:** 39 px high, radius 6, white, 1px `#cbd5e1`, 16 px text. **Date:** text box 258 px + 40 px bordered calendar button, placeholder YYYY-MM-DD.
- **Yes/No:** 20 px rings in a row, 24 px apart, 5.6 px green ring when chosen, 12.8 px semibold option text; about 62 px from one question to the next.
- **Bottom bar:** 1px `#e4e7ec` rule, 20 px padding; "Reset" left (white, 1px `#d0d5dd`, icon), "Save" right (`#eef4ff` fill, `#3538cd` text); both 110x42, radius 8, 15.2 px.

What should change before it becomes the standard (from the findings above): visible borders on text boxes and one height / radius / text size for all three control types (VP-3); content-sized widths (VP-4); 20 px between questions instead of 3-12 (VP-5); 32 px instead of 48 between sections; help icon next to the label (VP-9); MM/DD/YYYY dates (A3); a primary-looking Save (VP-7); content column capped near 760 px (VP-13).

---

## G. The 10 worst screens in this area (look and layout)

1. **Employment (dependent), expanded** - wrong person in every question, pale radios, an un-boxed second section with four alignment faults, W-2 count that disagrees with three sibling screens.
2. **Dependent (saved / expanded)** - 2,234-2,438 px, labels 3 px from the box above, 48 px gaps between boxes, duplicated citizenship question, the same blocking message three times in three styles.
3. **Dependent (new, draft)** - no tab, live "Delete selected", "this dependent" in every label, 1,960 px before the first answer.
4. **Identification (FH and spouse)** - hidden title and Clear, no section box, 95 px rows, 993 px Occupation box, three column starts, scrolls for 11 fields.
5. **Tips (dependent), expanded** - four indents, sentence placeholders, full-width money boxes, duplicate sub-heading / label, 16 px note louder than the questions.
6. **Filing status (FH)** - grey panel with a green button under the Save bar outweighs the one field the screen exists for.
7. **Digital assets (spouse) and Presidential (spouse)** - unstyled stacked radios; differ from their family-head twins in title size, Clear, icon and wording.
8. **Third party designee (FH and spouse)** - own look in every measure (no box, 16 px question, 14 px labels, 13.6 px icons, 13.6 px gutters), no Next.
9. **Address (FH)** - hidden title and Clear, ZIP as wide as City, County 993 px, two side-by-side radio questions as the opening row.
10. **Uncollected Social Security (dependent)** - unique tinted panel, question as a heading, wrong W-2 chips, nested brackets.

## H. Top 10 issues

1. **VP-10** Statement counters on the dependent tab disagree (0 on one screen, 1 and "$1,000" on three) - High.
2. **VP-11 / A5** The dependent's Employment screen asks about "you" - High.
3. **VP-1** Four different looks across the 12 Personal screens; none matches the rest of the app - High.
4. **VP-3** Text boxes have no visible edge (1.04 to 1) while dropdowns and date buttons do - High.
5. **VP-5** Label 3 px from the box above on Dependent / draft / Tips; 95 px rows on Identification / Address - High.
6. **A2 / VP-7** Filing status ends with a grey panel and a green button below the Save bar; three bottom-bar variants and the palest button is Save - Medium.
7. **VP-2 / A1** Section title and Clear present but invisible on Identification x2 and Address - Medium.
8. **VP-6** Three Yes/No looks; stacked or run-together radios on three screens; pale option text on Employment - Medium.
9. **VP-4** Box widths ignore content (ZIP 318, PIN 487, Occupation 993, months 298) - Medium.
10. **VP-12** Blocking, warning and tip messages in four unrelated styles; the blocking one is the smallest text and is repeated three times - Medium.

Counts: 15 pattern findings - High 5 (VP-1, 3, 5, 10, 11), Medium 7 (VP-2, 4, 6, 7, 8, 12, 13), Low 3 (VP-9, 14, 15). All six flagged items checked: 5 confirmed in full, 1 confirmed in part (masking confirmed for SSN and date of birth; bank fields are outside this area).

## I. What I did not look at

- 1366x768 and 1920x1080 captures (only `filing-status` and `identification-taxpayer` have them in `viewports/`, plus the draft); all numbers are from 1440x900. Wrapping of the long radio options and three-column rows at 1366 is not checked.
- The middle tiles of the two longest dependent screens: Capital gain/loss (looked at tiles 0 and 2 of 6) and Tips (tiles 0-1 of 4); the second pages of Additional deductions, Child's interest and the draft's expanded state were judged from metrics only.
- `identification-spouse.default`, `address-spouse.expanded`, `filing-status-spouse.expanded` and other states that are byte-identical or near-identical to the one viewed.
- The dependent's statement screens and "Select statements" (frozen layout, another reviewer's area); the "Last year 1040" screen (listed under Get started in this capture).
- Refund and amount owed (bank fields), so that half of the masking item is unverified here.
- Hover, focus, error and saved-data states: the captures have none for these screens apart from the red messages produced by answering every gate Yes. Colour contrast figures are computed from the measured colours, not sampled from pixels; the pale Yes/No text on Employment is judged by eye.
- Why the W-2 chips disagree (VP-10) and what "Delete selected" does on a draft - both need a code check.
- Four of the ten comparison screens (Interest, IRA, Other incomes, Capital gain/loss FH) were compared by numbers, not by picture.
