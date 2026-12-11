# Deductions section - visual pass (review 2026-12-10)

Area: every input screen the sidebar files under **Deductions** - family-head tab 33 screens (default + expanded), 32 spouse-tab
captures (default), the dependent's Additional deductions. Analysis only, from the captured PNGs and `data/metrics/*.json`.
This pass checks what `findings/deductions.md` (code review) reported "from code, not seen live" - see section A.

**How it was done.** A script (`tiles/deductions/agg.py`) read the 101 metrics files of the area (33 x 2 family head, 32 spouse,
2 dependent, plus nothing at other widths) and tabulated sections, controls, notes, buttons and headings. A second script
(`tiles/deductions/tile.py`) cut the PNGs: full-size tiles (1085 x 1450) for Standard or itemized, Clean vehicle, Foreign tax
credit, QBI and Earned income credit; side-by-side pairs (shown at about 0.72 scale) for the other tall screens; 2 x 3 contact
sheets for the one-window screens. What was and was not opened is listed at the end.

Numbers are CSS pixels at 1440 x 900 unless stated. Contrast ratios are computed from the colours in the metrics against the
white card (`#ffffff`). "x" positions are measured from the left edge of the content column.

Severity counts: **High 4, Medium 16, Low 8** (28 findings).

---

## A. The five code-review items, checked

| Code-review claim (`deductions.md`) | Verdict | Evidence |
|---|---|---|
| DE-17 Five repeated-row patterns | **Confirmed - six are visible**, see VD-1 | screenshots named in VD-1 |
| DE-34 30 private grids, 2 vs 3 columns | **Confirmed as rendered**: 3-column boxes on 25 screens, 2-column on 8 (4 of them mix both); 18 distinct box widths, see VD-2 | `distinct.controlWidths` of 33 expanded files |
| DE-34 "long labels push boxes out of line because the row aligns `start`" | **Confirmed, and common**, see VD-3 | Clean vehicle, Standard or itemized, Foreign tax and 14 more |
| DE-35 Four note styles | **Confirmed - seven looks are on screen** (two of them are unstyled text), see VD-5 and VD-6 | `help.notes[]` of 101 files |
| DE-35 Instruction text `#94a3b8` on white, about 2.6:1 | **Confirmed: `rgb(148,163,184)`, 13.6 px, measured 2.56:1**, 88 note instances in the 101 captures, on 18 family-head screens (25 screen ids with spouse copies), see VD-4 | same |
| DE-34 Standard or itemized uses a tighter grid | Confirmed: its boxes are 304 px (others 298) and its sections sit 24 px apart (others 48), see VD-8 | `sectionGaps` |
| DE-36 Remove button variants | Confirmed and worse than described: on 4 screens the buttons have **no styling at all**, see VD-7 | `buttons[]` |
| DE-37 Section box inside section box | Confirmed on Suspended passive losses (2 nested boxes with the outer box's exact style) and Foreign tax (3 levels), see VD-11 | `sections[].depth` |
| DE-3 "several labels wrap in the sidebar" | Confirmed: 12 of 33 wrap at 1440, and the icon is left alone on the line above, see VD-27 | `general-business-credit-taxpayer.expanded.png` |
| DE-38 Header is consistent | Confirmed (33 of 33 identical positions), with two reservations, see VD-9 and VD-26 | `headings[0]`, `actionsBar` |
| Capture note 16 "cut-off dropdown text" | Confirmed on 2 screens here, see VD-19 | `layoutIssues.truncatedSamples` |

Not confirmable from the captures: wrapping of labels by count (the `labelLines` metric says 1 for every control, which the
screenshots contradict - the metric is unreliable; I counted wrapped labels by eye on the screens I opened).

---

## B. Patterns (boxes, gaps, alignment)

### VD-1 A repeated item is drawn six different ways
- **Screen(s):** 24 screens. (a) a whole top-level section per item, heading 15.7 px with Clear + Remove - Additional deductions
  "Vehicle 1" (`additional-deductions-taxpayer.expanded.png`), Noncash charity "Gift 1/2" (`form-8283.expanded.png`), Home office
  "Home office 1/2", Education "Student 1/2", Advanced manufacturing / Carbon oxide / Clean hydrogen "Facility 1";
  (b) a small card inside a section, heading 13.6 px - Clean vehicle "Vehicle 1", Alternative fuel "Property 1", Bond "Bond 1",
  Premium tax "Allocation 1", Earned income "Child 1", Foreign tax "Income 1", Small employer plan "Employee 1", Standard or
  itemized "Vehicle 1 / Item 2 / Casualty 2"; (c) a full-size section box inside a section - Suspended passive losses
  "Partnership 1", "S corporation 1"; (d) rows divided only by a hairline with a bold caption - Business interest limit
  "Partnership 1", "S corporation 1" (`form-8990.expanded.png`); (e) bare grid rows with a Remove pill in the last cell or under
  the row - Self-employed "Covered person", Advanced manufacturing minerals and vessels, Empowerment zone and Small employer
  health employees; (f) a thin bordered strip with no caption - General business credit.
- **Kind:** Consistency / UI | **Severity:** Medium
- **What the user sees:** the item title is 15.7 px in (a) and (c), 13.6 px in (b), 13.3 px black in (d), absent in (e) and (f).
  Left edge of the item's first box: 57 px in (a), 72 in (b), 82 in (c), 88 in the Foreign tax country card. Remove sits at top
  right in (a)(b)(c), at the right of the caption as a grey system button in (d), inline after the row in (e) ("Remove vessel"
  sits beside the New / Retrofitted radios), bottom right in (f). In (b) the cards of Standard or itemized have Remove only; the
  cards of Clean vehicle, Bond, Foreign tax have Clear + Remove.
- **Why it hurts:** "this is one of several, add another below" has to be re-learned on each screen; the same car is a big box on
  one screen and a small card on the next.
- **Suggested direction:** one item card: 13.6-14 px title that names the item, Remove at top right, "Add ..." directly under the
  last card, same inner padding everywhere. Pattern (b) is the most used (11 screens) and the most compact - make it the rule.
- **How many screens share it:** 24 (a: 7, b: 11, c: 1, d: 1, e: 4, f: 1; some screens use two).

### VD-2 Box width comes from the grid, never from the content: 18 widths, and 2 or 3 columns by screen
- **Screen(s):** all 33. Money / text boxes measured: 298 px (25 screens, the 3-column norm), 304 / 293 / 264 / 253 (Standard or
  itemized only), 288 and 248 (inside cards on Clean vehicle, Alternative fuel, Bond, Earned income, Premium tax), 278 and 238
  (Foreign tax country card), 282 (Suspended passive losses), 287 (Home office expense table), 290 (General business credit),
  460 / 420 / 442 (2-column screens), 943 (full width).
  2-column, 460 px boxes: Advanced manufacturing (34 boxes), Clean hydrogen (13), Carbon oxide (15, mixed with nine 298 px
  boxes on the same screen), Research credit (13), Disabled access (4), Small employer plan (10), Small employer health (5,
  mixed with eight 298 px), Empowerment zone (1, mixed).
- **Kind:** UI / Consistency | **Severity:** Medium
- **What the user sees:** a ZIP code, a model year ("YYYY"), "Months lived with you" ("0-12"), a count of employees ("0") and a
  17-character VIN all get the same 288-304 px box as a street address or a dollar amount (`standard-deductions-taxpayer.expanded.png`
  "ZIP code of the property"; `clean-car-credit-taxpayer.expanded.png` "Model year"). On the 2-column screens a whole-number box
  such as "Employees paid $5,000 or more in 2025" is 460 px wide and the right half of the screen is empty for the full height
  (`small-employer-plan-credit-taxpayer.expanded.png`, `research-credit-taxpayer.expanded.png`: one column of 460 px boxes, about
  485 px of blank card beside it).
- **Why it hurts:** width is the cheapest hint of what to type; here it says nothing. The 2-column screens are also about twice
  as tall as they need to be (Research credit 2,529 px for 20 controls; Small employer plan 2,687 px for 18).
- **Suggested direction:** three or four fixed widths by content (short number / year / ZIP about 120 px, money about 180,
  text about 300, full width for descriptions), on one shared grid.
- **How many screens share it:** 33 (8 use the 2-column variant).

### VD-3 A label that wraps to two lines drops its box 17 px below its neighbours
- **Screen(s):** seen on 17 screens. Clean vehicle: "2026 excluded income added to AGI (lines 1b-1d)" - its box starts at 680 px
  where the box beside it starts at 663; "Date of the binding written contract (signed and paid)" - 1105 vs 1088
  (`clean-car-credit-taxpayer.expanded.png`). Standard or itemized: "Changes for a disability (ramps, grab bars, lifts)", "Real
  estate taxes (not a home sold or bought this year)", "Appreciated property held over a year (value)", "Expenses paid
  (attendant care, adaptive equipment)" and 6 more. Foreign tax: "Withheld on distributions of previously taxed earnings
  (PTEP)" (4 times in the capture), "2025 excess limit for this category (if that return wasn't prepared here)". Also Additional
  deductions, Business interest limit (10 of 22 labels wrap), Home office, Education, Investment interest, Bond, Premium tax,
  Self-employed, Suspended passive losses, Noncash charity, Electric vehicle, District of Columbia credit, QBI, Carbon oxide.
- **Kind:** UI (alignment) | **Severity:** Medium
- **What the user sees:** a row of three boxes where one sits lower than the other two; its help icon also moves down 8 px to
  stay centred on the two-line label, so the icons in the row are not level either.
- **Why it hurts:** the row stops reading as a row; with 12.8 px labels in a 298 px column, any label over about 42 characters
  wraps, and the average label here is 41 characters.
- **Suggested direction:** align grid cells to the bottom (boxes share a baseline), or reserve two label lines; better, shorten
  labels and move the bracketed rule into a hint line under the box.
- **How many screens share it:** 17 seen (likely more among the tiles not opened).

### VD-4 The explanatory sentence is the faintest thing on the screen: 2.56:1
- **Screen(s):** 18 family-head screens carry `section-instructions` notes at `rgb(148,163,184)`, 13.6 px: Standard or itemized
  (12 notes expanded), Foreign tax (7), Earned income (6), Savings (4), QBI (3), Investment interest (3), Clean vehicle (2),
  Bond (2), Elderly or disabled (2 incl. `age-note`), Fuel tax (2), Premium tax (2), Prior-year minimum tax (2), Carbon oxide,
  Clean hydrogen, District of Columbia credit, Electric vehicle, General business credit, Mortgage interest credit (1 each);
  plus 7 spouse copies and Standard or itemized (spouse).
- **Kind:** A11y / UI | **Severity:** High
- **What the user sees:** pale grey text that carries the decisive facts - "No credit is allowed for a vehicle acquired (contract
  signed and a payment made) after September 30, 2025." (`clean-car-credit-taxpayer.default.png`); "State and local income tax
  withheld on your Forms W-2, W-2G and 1099 is added for you."; the three-line reverse-mortgage explanation, 915 px wide, about
  150 characters a line; "A qualified disaster loss: $500 is subtracted, with no 10% of income reduction."; "You are under 65 at
  the end of 2026 (from the date of birth)."; "Not prepared here: lines 6-8, 13, 15 and 16 ..." on Fuel tax.
- **Why it hurts:** 2.56:1 fails the 4.5:1 minimum for small text by a wide margin; on a laptop screen in daylight it is hard to
  read at all. The hierarchy is upside down: labels are 7.58:1, the screen subtitle 4.76:1, and the rule that decides whether to
  continue is 2.56:1.
- **Suggested direction:** notes at the label colour (`#475569`, 7.58:1) or the subtitle colour at least; keep a paler tone for
  nothing that must be read.
- **How many screens share it:** 18 family-head screens, 88 note instances in the captures (25 screen ids with spouse copies).

### VD-5 Seven looks for a note, and the same kind of sentence changes look from screen to screen
- **Screen(s) and measured styles:**

| Look | Size / colour / contrast | Screens (family head) |
|---|---|---|
| Screen subtitle `instructions` | 14.7 px `#64748b` 4.76:1 | 33 |
| `section-instructions` | 13.6 px `#94a3b8` 2.56:1 | 18 (VD-4) |
| `pointer-note` | 13.6 px `#475569` 7.58:1 | 7: Additional deductions, Education, Noncash charity, Business interest limit, Home office, Suspended passive losses, Self-employed |
| `field-warning` and `section-instructions warn` (amber) | 13.6 px `#b45309` 5.02:1 | 11 |
| `auto-answer-note`, styled | 12.8 px `#475569` | 1: Earned income ("Not counted: no social security number.") |
| `auto-answer-note` / `pointer-note`, **unstyled** | 16 px black, 16 px margins | 9, see VD-6 |
| Bulleted list in body text | 14.4 px near-black | Additional deductions, Earned income, Savings |

- **Kind:** Consistency / UI | **Severity:** Medium
- **What the user sees:** "X goes on screen Y" is dark slate on Home office ("The simplified method ... is chosen on Business
  income (Schedule C)") and pale grey on Electric vehicle ("A vehicle placed in service after 2022 goes on Clean vehicle
  credit") and Standard or itemized ("Interest on money borrowed to invest goes on Investment interest expense"). "Nothing is
  entered for you" is pale on Foreign tax, QBI and Bond, dark on Suspended passive losses, amber on Premium tax and Home
  office. Amber is used both for "you get no credit" and for "enter a statement first".
- **Why it hurts:** colour stops meaning anything; the user cannot tell a warning from a hint.
- **Suggested direction:** four named blocks only - hint, "from your statements", notice (needs action), result - each with one
  colour, one size and an icon.
- **How many screens share it:** 33.

### VD-6 Running totals and some hints render as unstyled 16 px black text
- **Screen(s):** Business interest limit ("Treated as paid this year (column h): $0; carried to next year (column i): $0.",
  "Lines 4, 15, 16 and 26 are figured from these rows (Schedules A and B).") - `form-8990.expanded.png`; Fuel tax ("Fuel tax
  credit: $0.00 - Form 4136 line 17, on Schedule 3 line 12."); Advanced manufacturing, Carbon oxide, Clean hydrogen ("Credit
  (Form 7207 line 8a): $0"); Small employer plan (3 notes, one 165 characters); Small employer health ("Line 1: 1 employees;
  line 2: 1 full-time equivalents; ..." - 16 px and bold); Empowerment zone ("Counted: $0", "Line 1, qualified zone wages:
  $0"); Investment interest ("None entered yet - add it on Rental & royalty income, or enter the part there yourself." squeezed
  into a 298 px column under a dropdown, 3 lines).
- **Kind:** UI / Consistency | **Severity:** Medium
- **What the user sees:** text 25% larger and much blacker than every label and note around it (16 px black against 12.8 px
  slate labels), with browser-default 16 px paragraph margins. From the metrics: class `auto-answer-note` or `pointer-note`
  with computed 16 px / `rgb(0,0,0)` - the class has no style on these screens.
- **Why it hurts:** it looks like an error or a leftover; yet these are the most useful lines on the screen (the result).
- **Suggested direction:** one "result" block (tinted background, amount right-aligned or bold) used by every screen that shows a
  running credit; never a bare paragraph.
- **How many screens share it:** 9 (14 notes).

### VD-7 Four screens show raw browser buttons and two show raw checkboxes
- **Screen(s):** Business interest limit - "Remove" (x2), "Add a partnership", "Add an S corporation" (`form-8990.expanded.png`);
  General business credit - "Remove" (x2), "Add a credit" (`general-business-credit-taxpayer.expanded.png`); Empowerment zone
  and Small employer health - "Add an employee". Native checkboxes: General business credit "A passive activity credit (Form
  8582-CR)" and Premium tax credit, 12 month boxes at 13 x 13 px.
- **Kind:** UI (broken styling) | **Severity:** High
- **What the user sees:** grey `#f0f0f0` rectangles, 21 px high, square corners, 2 px black outset border, 13.3 px Arial -
  beside the app's own 31 px white rounded "Add ..." buttons and red "Remove" pills on the other 29 screens. The 13 px native
  checkboxes compare with 20 px app checkboxes on Self-employed (36 month boxes) and Noncash charity.
- **Why it hurts:** it reads as a page that failed to load its styles; trust drops on screens that already ask for hard numbers.
  A 21 px high target is also small for a destructive action.
- **Suggested direction:** the Add / Remove / checkbox styles must come from the shared stylesheet, not from each screen.
- **How many screens share it:** 4 for buttons (9 buttons), 2 for checkboxes (14 boxes).

### VD-8 The gap between sections is 48 px on 32 screens and 24 px on one - and 48 is more than twice any gap inside a section
- **Screen(s):** 48 px (47.9-48.1) on every multi-section screen except Standard or itemized deductions, which is 24 px (7 gaps).
  Education has one 103 px gap (the "Add a student" button floats between two sections). Inside a section: title to first
  question about 20 px, label to box 5.6 px, label to Yes/No row 11.2 px, Yes/No row to the next question about 15 px, box to
  the next label in a stack 15-19 px, grid row to grid row 36 px.
- **Kind:** UI (rhythm) | **Severity:** Medium
- **What the user sees:** on Foreign tax credit (default) five boxes, four of them holding one line or one question, separated by
  48 px of grey-white: 1,330 px for 4 controls (`foreign-tax-credit-taxpayer.default.png`). On Suspended passive losses
  (default) 1,340 px for 3 controls. The one screen that is too long (Standard or itemized) is the only one with the tighter
  24 px.
- **Why it hurts:** the 48 px comes from two rules adding up (a 24 px flex gap plus a 24 px top margin), not from a decision;
  it doubles the scroll on short screens and makes one-question sections look like separate pages.
- **Suggested direction:** one value - 24 px between sections, 16 px between questions, 6 px label to control, 12 px control to
  its hint - and nothing else.
- **How many screens share it:** 32 at 48 px, 1 at 24 px.

### VD-9 Title, rule and subtitle: 50 px above the subtitle, 20 px below it, and up to four lines of it
- **Screen(s):** all 33 + spouse copies. Title 21.6 px at y 125-152; hairline at about y 173; subtitle starts at y 202.6; first
  section 20 px after the subtitle. Subtitle length: 2 lines (40 px) on 17 screens, 3 lines (60 px) on 13, 4 lines (80 px) on
  Empowerment zone and Suspended passive losses.
- **Kind:** UI (density) | **Severity:** Medium
- **What the user sees:** at 1440 x 900 the first thing the user can answer starts at y 346 on a 2-line screen and y 386 on a
  4-line screen - 38-43% of the window is top bar (57 px), person-tab row (72 px), card padding, title, rule and subtitle. The
  hairline separates the title from its own explanation, and the subtitle (14.7 px, 993 px wide, about 160 characters a line)
  is the longest line on the page.
- **Why it hurts:** on the 26 one-question screens the window is: 345 px of header, a 138 px box, a button bar, and 300 px of
  nothing. At 1366 x 768 the header share rises to about half.
- **Suggested direction:** title and subtitle as one block (8 px apart, no rule between), subtitle capped at two lines and about
  90 characters a line, the rest in help.
- **How many screens share it:** 33.

### VD-10 Twenty-six screens open as a titled box with a Clear button around a single Yes/No
- **Screen(s):** 26 of 33 default captures have exactly one section and one control (all except Standard or itemized, Additional
  deductions, Earned income, Foreign tax, QBI, Savings, Suspended passive losses). Sheets `tiles/deductions/sheet_fh_01-06.png`.
- **Kind:** UI | **Severity:** Low
- **What the user sees:** a 993 x 138 px bordered box holding a heading ("The credit" on 9 screens, "Claiming the credit" on 5,
  the screen title again on 5), a "Clear" pill, one question and two radios; 20 px padding above, about 44 px of empty space
  under the radios. Inside Standard or itemized the same shape repeats 6 times in a column (Medical, Taxes, Mortgage, Charity,
  Other, Income repaid), 138 px each - `standard-deductions-taxpayer.default.png`.
- **Why it hurts:** frame, heading and Clear add 100 px and three things to read around one question; the bottom padding is
  twice the top padding, so the question looks pushed up.
- **Suggested direction:** the gate question sits un-boxed under the subtitle; on Standard or itemized the six gates become one
  list of rows (question left, Yes / No right), which would cut the default screen from 2,036 px to about one window.
- **How many screens share it:** 26 (+ 6 repeats inside Standard or itemized).

### VD-11 Boxes inside boxes inside boxes, each with its own left edge
- **Screen(s):** Foreign tax credit - section (x 57) > "Income 1" card (x 72) > "Country 1" card (x 88), 7 distinct left edges
  and 4 box widths (298 / 288 / 278 / 238) on one screen (`foreign-tax-credit-taxpayer.expanded.png`). Suspended passive losses -
  "Partnership 1" and "S corporation 1" are drawn with the outer section's exact style (16 px radius, 20 / 24 px padding, 15.7 px
  title) inside "Your basis in a partnership", x 82. Standard or itemized - cards at x 72 inside sections at x 57, 6 left edges.
  Premium tax credit - 16 distinct left edges (12 of them the month boxes).
- **Kind:** UI (alignment) | **Severity:** Medium
- **What the user sees:** three nested rounded rectangles, each 15-16 px further in, each with its own Clear / Remove pair -
  on Foreign tax four pills are stacked within 130 px ("Clear" "Remove" for the income, "Clear" "Remove" for the country).
- **Why it hurts:** the eye has no single left line to run down; the nesting spends 62 px of width and says little.
- **Suggested direction:** one level of card; the inner level as a table row or a tinted header strip; never two rounded borders
  in a row.
- **How many screens share it:** 3 for nesting; 11 screens have 4 or more left edges.

### VD-12 Text and money boxes have no visible edge; dropdowns do - two different controls side by side
- **Screen(s):** all. 477 text / money boxes: 41 px high, 8 px radius, **transparent border**, fill `rgb(249,250,251)`, 14.4 px
  text. 50 dropdowns: 39 px high (36 px for the 4 "Select or type" ones on Noncash charity), 6 px radius, 1 px `#cbd5e1`
  border, white fill, 16 px text. Date fields: a borderless grey box joined to a white, bordered 40 px calendar button.
- **Kind:** UI / A11y | **Severity:** High
- **What the user sees:** the fill is 1.05:1 against the white card, so an empty box with no placeholder is close to invisible -
  66 such boxes in the captures, 25 of them on Education credits (school name, street, city, province, postal code), 6 on Home
  office ("Area used for the business", "Total area of the home", "Days used for daycare"), 6 on Advanced manufacturing; see
  `education-credits-taxpayer.expanded.png`. In a row "Select | 0.00 | 0.00" the dropdown is outlined, 2 px shorter, with larger
  text, and the two boxes are ghost rectangles (`clean-car-credit-taxpayer.expanded.png` "Vehicle 1" row 1).
- **Why it hurts:** a user scanning for "where do I type" finds the dropdowns and misses the boxes; the edge of an input must
  reach 3:1 to count as visible. The disabled box on Home office ("Indirect only", `#e2e8f0`) is the *most* visible box on its
  screen.
- **Suggested direction:** one field style for box, dropdown and date: same height (40), same radius, same 1 px border at 3:1 or
  better, same text size.
- **How many screens share it:** 33.

### VD-13 Stair-step rows: one box, then two-thirds of the row empty
- **Screen(s):** Standard or itemized - Medical: a row of 3, then "Long-term care insurance premiums - for you" alone, then
  "Lodging away from home for medical care" alone, then a row of 2; Home mortgage: 2 single rows, then 2 rows of 2; Taxes: two
  date boxes stacked singly (`standard-deductions-taxpayer.expanded.png`). Noncash charity ("If the charity paid you for it"
  alone), Self-employed ("Long-term care premiums for you" alone), Foreign tax ("Adjusted basis of all your investment assets"
  alone above the cards), Alternative fuel, Investment interest, Bond, Home office, Advanced manufacturing (5 half-rows).
- **Kind:** UI (alignment) | **Severity:** Low
- **What the user sees:** a ragged right edge - rows of 3, 1, 1, 2 - with no visible reason for the grouping (the single boxes
  are the ones that have a hidden per-person twin or a conditional neighbour).
- **Why it hurts:** the shape suggests groups that do not exist and lengthens the screen (Medical: 4 rows for 7 boxes).
- **Suggested direction:** fill rows left to right; when a field must stand alone, make it a deliberate full-width row with its
  hint beside it.
- **How many screens share it:** 10.

### VD-14 Places where two things touch: 1 px between a box and the next question
- **Screen(s):** Earned income credit - the row "Year of birth / Relationship to you / Months lived with you" ends 1 px (metric)
  above the label "Was the child permanently and totally disabled at any time in 2026?"; the dropdown "Why was it reduced or
  denied?" ends 1 px above "Since then, was Form 8862 filed and the credit allowed?" (`earned-income-credit-taxpayer.expanded.png`).
  Foreign tax credit - in every country card the row ending "Losses from other foreign sources" is 1 px above "Is this income
  from U.S. produced inventory ..."; the box "Adjusted basis of all your investment assets" ends about 3 px above the top
  border of the "Income 1" card. Advanced manufacturing - "Sales price" box 3 px above the New / Retrofitted radios.
  Elsewhere the same transition is 13-15 px (Education, Home office, Noncash charity, Suspended passive losses) or 36 px.
- **Kind:** UI (rhythm) | **Severity:** Medium
- **What the user sees:** a question label sitting directly under an input, closer to the box above (1-9 px to the eye) than to
  its own radios (11 px) - it reads as a caption of the box above.
- **Suggested direction:** the grid row needs the same bottom margin on every screen (it is `0.85rem` on 20 components and none
  on 10, per the code review); see VD-8 for the single scale.
- **How many screens share it:** 3 at 1-3 px; 5 more at 13 px where neighbours use 36 px.

### VD-15 The help icon is up to 600 px from the question it explains, and missing without pattern
- **Screen(s):** all screens with full-width Yes/No questions. In a grid cell the icon is at the cell's right edge (x 345-360,
  about 20-200 px after the label). On a full-width question it is at the section's right edge (x 990-1006): after "Were you
  blind at the end of the year?" (label ends near x 305) it is about 700 px away; on Clean vehicle "Did you get the seller's
  report for this vehicle?" about 620 px.
- **Kind:** UI (alignment) | **Severity:** Medium
- **What the user sees:** a column of icons down the far right edge of the card that the eye does not connect to the questions
  on the left; at 1920 px wide the distance grows further. In three note lines the icon is glued to the last letter with no
  space ("...(from the date of birth).(i)", "Identification ->(i)" on Additional deductions).
  Icons are also absent with no visible rule: Standard or itemized has 93 icons for 106 controls (none on "ZIP code of the
  property", "Date acquired", "Did you own the property more than a year?", "Is it a collectible ...?", the "Form 1098-C"
  dropdown); Foreign tax 28 for 43 (none on the 20 "Withheld on ..." boxes); Home office 31 for 65; Business interest limit 20
  for 28 (none on the partnership rows); Small employer health 8 for 18; Earned income has none on First name, Last name, Year
  of birth.
- **Suggested direction:** icon directly after the label text, 6 px gap, on every question or on none that is self-explanatory -
  decided per question, not per template.
- **How many screens share it:** 33 for the distance; 7 with gaps in coverage.

### VD-16 Empty section shells and sections that hold only a sentence
- **Screen(s):** Fuel tax credit (expanded, with "only claim is home kerosene" answered Yes): five boxes that contain a title and a
  Clear pill and nothing else - "Gasoline (line 1)", "Aviation gasoline (line 2)", "Kerosene used in aviation (line 5)",
  "Alternative fuel (line 11)", "Diesel-water fuel emulsion (line 14)", each 76 px high, 48 px apart
  (`fuel-tax-credit-taxpayer.expanded.png`). Note-only boxes: Additional deductions "Senior deduction" and "Who can take them"
  (100 px each, the first two things on the screen), Bond "Forms 1097-BTC", Foreign tax "Foreign tax on your statements", QBI
  "Already counted" (166 px), Earned income "Without a qualifying child", Fuel tax "The credit (line 17)".
- **Kind:** UI / UX | **Severity:** High for Fuel tax (looks broken), Low for the note-only boxes
- **What the user sees:** on Fuel tax, 620 px of empty titled boxes with live Clear buttons. On QBI and Bond the note-only box
  has a help icon in the top-right corner where every other box has Clear.
- **Suggested direction:** a section with nothing to show is not rendered; "what we already know" is one tinted block at the top
  of the screen, not a white section box.
- **How many screens share it:** 1 with empty shells (5 shells); 6 with note-only boxes (7 boxes).

### VD-17 "Clear" and "Remove" pills: 22 px high, 12 px text, 8 px apart
- **Screen(s):** 123 "Clear" pills on 33 screens, 28 red "Remove" pills on 17. Each 22.4 px high, 12 px text, 56 and 72.7 px
  wide, 8 px between them. The Save / Reset buttons are 42 px, the "Add ..." buttons 31 px.
- **Kind:** UI / A11y | **Severity:** Medium
- **What the user sees:** the two destructive actions are the smallest targets on the screen and sit side by side at the top
  right of every item card; "Clear" has the same shape and place at section level (clears a whole section) and at card level
  (clears one item). 13 sections have no Clear at all (list in the code review, confirmed: "Vehicles", "Refueling property",
  "Bonds without a Form 1097-BTC", "Foreign income and tax not on a statement", the two basis sections and the 7 note-only boxes).
- **Suggested direction:** minimum 32 px high; one destructive action per card (Remove), section Clear only where it saves real
  work; keep them apart.
- **How many screens share it:** 33.

### VD-18 Sub-headings inside an item come in five sizes and colours
- **Screen(s):** measured - `h5.sub-title` 13.6 px / 600 / `#334155` (Education "School", "Second school", "School 3"; Home office
  "Expenses", "Depreciation of the home"); `h5.sub-title` 13.3 px / 700 / black with 22 px margins (Business interest limit
  "Partnership 1" - the same class, unstyled); `h4.section-title.sub` 15.2 px with a rule to the right (Standard or itemized
  "Theft from an investment"); `h6.card-title` 14.4 px (Small employer plan "Employee 1"). Seen, not in the heading metric
  (they are paragraphs): about 16 px dark text on Advanced manufacturing ("Solar energy components - units sold (line 1)",
  7 of them), Carbon oxide ("The carbon capture equipment", 8), Clean hydrogen, Fuel tax ("4a. Nontaxable use taxed at $.244 -
  $.243 a gallon").
  A sixth case: on Foreign tax the two group captions "Foreign tax in U.S. dollars" and "The same tax in the foreign currency"
  are pale 2.56:1 note text above two identical sets of five boxes.
- **Kind:** Consistency / UI | **Severity:** Medium
- **What the user sees:** on the facility screens the sub-heading (16 px) is *larger* than the section title above it (15.7 px)
  and than the item title of a card (13.6 px); on Foreign tax the only thing telling dollars from foreign currency is the
  faintest text on the page. On Education "School 3" has its Remove pill on a line of its own under the caption, at the left,
  where every other Remove is at the right of the caption.
- **Suggested direction:** three levels, fixed: screen title 21.6, section 16, sub-section 14 semibold slate; nothing else.
- **How many screens share it:** 9.

### VD-19 Text that does not fit its box
- **Screen(s):** Standard or itemized deductions - the first control on the most used screen shows "Auto - the larger of standard
  o..." in a 304 px dropdown (`standard-deductions-taxpayer.default.png`); the same at 1366 (`data/overflow_1366.csv`). Premium
  tax credit - "The 48 states and DC (from t..." in a 298 px dropdown under the label "Poverty table (line 4)".
- **Kind:** UI (clipping) | **Severity:** Medium
- **Why it hurts:** the cut-off words are the ones that say what the option does ("or itemized", "from the address").
- **Suggested direction:** shorter option text ("Auto - whichever is larger"), or a wider box for these two; a 3-option choice
  that matters this much is better as three radio rows with a line of explanation each.
- **How many screens share it:** 2.

### VD-20 Yes/No stacks: 15 px between questions, 11 px inside one, and long runs with no grouping
- **Screen(s):** Additional deductions "Vehicle 1" (6 Yes/No in a row), Carbon oxide (14 Yes/No), Education (21), Standard or
  itemized Casualty (8 in "Casualty 2" alone), Earned income "Child 1" (5), Research credit, Mortgage interest credit (4).
- **Kind:** UI (rhythm) | **Severity:** Low
- **What the user sees:** label, 11 px, radio row (20 px), 15 px, next label ... The gap between two questions (15 px) is nearly
  the gap inside one (11 px), so a run of six reads as twelve evenly spaced lines; the answered state is a green ring on "Yes"
  with "No" unchanged, so answered and unanswered rows look alike at a glance. On the capture every answer is Yes; several
  amber consequences then appear 5.6 px under the radios with no icon.
- **Suggested direction:** question and its answer on one row (question left, Yes / No segmented control right) in runs of three
  or more; 20-24 px between questions; a filled chip for the chosen answer.
- **How many screens share it:** 12.

### VD-21 Links inside notes are green at 2.54:1
- **Screen(s):** 13 screens, 27 links in the captures: Standard or itemized ("Investment interest expense ->"), Earned income
  (4), Additional deductions (4), Education, Savings, Elderly or disabled, QBI, Home office, Self-employed, Noncash charity,
  Bond, Premium tax, Suspended passive losses; and the spouse pointer on Premium tax (spouse).
- **Kind:** A11y / UI | **Severity:** Medium
- **What the user sees:** `rgb(16,185,129)` bold underlined text with an arrow, 13.6 px, inside pale grey (2.56:1) or amber notes.
  Green is also the colour of a selected radio and a ticked checkbox, so green means both "chosen" and "go elsewhere"; the
  Save button is indigo, the brand colour, which the links do not use.
- **Suggested direction:** links in the brand indigo (`#3538CD`, already used for Save) or a green dark enough for 4.5:1.
- **How many screens share it:** 13.

### VD-22 Month pickers built three ways
- **Screen(s):** Self-employed - 3 groups of 12 app checkboxes (20 px) in a 6-column grid across the full 943 px, 159 px per
  column for a 3-letter word (`se-deductions-taxpayer.expanded.png`); Premium tax "Months with no credit" - 12 native 13 px
  checkboxes in one line, 63 px apart; Premium tax "Start month" / "Stop month" - two dropdowns.
- **Kind:** Consistency | **Severity:** Low
- **Suggested direction:** one month strip (12 small toggles in a row, with "All" / "None").
- **How many screens share it:** 2.

### VD-23 Home office expense table: the only label-beside-box layout, with 6 px rows
- **Screen(s):** Home office (`home-office-actual-taxpayer.expanded.png`), per office: 9 rows of label (left, 345 px) + "Direct"
  box + "Indirect" box (287 px each), rows about 47 px apart (6 px between boxes); column captions 11-12 px above the first row.
- **Kind:** UI | **Severity:** Low
- **What the user sees:** a compact table that works well - the best-fitting layout in the section for a list of amounts - but
  it is the only place labels sit beside boxes; the two-line labels ("Deductible mortgage interest and mortgage insurance
  premiums (line 10)") are not centred on their row; the greyed "Indirect only" cell is the darkest box on the screen.
- **Suggested direction:** keep it and make it the shared pattern for any list of 5+ amounts (Standard or itemized charity,
  Business interest limit, Research credit expenses, the facility unit lists); right-align the amounts.
- **How many screens share it:** 1 (candidate standard for about 8).

### VD-24 Placeholders are doing three jobs and numbers are left-aligned
- **Screen(s):** all. Seen: format ("YYYY-MM-DD", "###-##-####", "17 letters and digits" vs "17 characters" on Additional
  deductions), zero value ("0.00" for money, "0" for counts, "0%" for percents), rule ("Figured from the return", "Figured if
  left blank" on 12 of 22 boxes of Business interest limit, "Blank: all of it", "Blank = last year's return here", "Same as
  carried over", "Indirect only"), example ("e.g. Harbor Thrift Shop", "DR-4834-FL"), and nothing (66 boxes, VD-12).
- **Kind:** UI | **Severity:** Low
- **What the user sees:** every amount starts at the left edge of a 298 px box, so a column of amounts cannot be compared by
  eye; no "$" anywhere; "0.00" placeholder and a typed 0.00 differ only in grey level. On Business interest limit the boxes
  that are computed and the boxes that must be typed differ only by placeholder wording.
- **Suggested direction:** money right-aligned with a leading "$"; computed values shown as read-only text with "Change", not as
  an empty box with a sentence in it.
- **How many screens share it:** 33.

### VD-25 "Add ..." buttons float outside the thing they add to
- **Screen(s):** Additional deductions - "Add a vehicle" sits between the last vehicle section and the button bar, outside any
  box, 29 px under the section and 45 px above the rule; Education - "Add a student" between "Student 2" and "Credit reduced or
  denied before" (the 103 px gap in VD-8); Noncash charity "Add a gift", Home office "Add a home office", the three facility
  screens "Add a facility" - same. On the card-pattern screens the button is inside the section, 11 px under the last card
  (Clean vehicle, Bond, Foreign tax "Add a country" inside the income card and "Add income" outside it, 64 px apart, same look).
- **Kind:** UI / Consistency | **Severity:** Low
- **Suggested direction:** always inside the list's section, directly under the last item, with the item noun.
- **How many screens share it:** 7 floating, 11 inside.

### VD-26 Spouse and dependent captures: same frame, three small breaks
- **Screen(s):** 32 spouse screens (`tiles/deductions/sheet_sp_01-05.png`), dependent Additional deductions.
- **Kind:** Consistency | **Severity:** Low
- **What the user sees:** (1) the title suffix is the person's name on the family-head tab ("Clean vehicle credit (E2E)") and the
  word "(spouse)" in lower case on the spouse tab, "(Sample)" on the dependent tab; with the four own-business screens it
  doubles up: "Credit for increasing research activities (Form 6765) (spouse)". (2) Premium tax credit (spouse) is a card with
  one pale 2.56:1 sentence in a box and **no Reset / Save bar** - the only screen in the section without it; the card ends
  360 px up the window. (3) Subtitles on the spouse copies run to 3 lines on 9 of 32 because "your spouse" is added to an
  already long text. Section boxes, gaps, buttons and radios match the family-head tab exactly (48 px gaps, 138 px gate box).
  The dependent screen opens with a note-only box "On Sample's own return" in dark `pointer-note` text - the same content is
  pale on other screens.
- **Suggested direction:** a pointer-only screen should not be a screen (code review DE-22); name suffix always the person's
  first name; form numbers out of titles.
- **How many screens share it:** 33.

### VD-27 Sidebar: 12 of 33 Deductions labels wrap, leaving the icon alone on its own line
- **Screen(s):** sidebar as visible in `clean-car-credit-taxpayer.default.png` and `general-business-credit-taxpayer.expanded.png`.
- **Kind:** UI | **Severity:** Medium
- **What the user sees:** for a label that fits ("Earned income credit") the icon sits left of the text; for one that does not
  ("Advanced manufacturing production credit (Form 7207)", "Alternative fuel vehicle refueling credit (Form 8911)", "Carbon
  oxide sequestration credit (Form 8933)", "Clean hydrogen production credit (Form 7210)", "Credit for increasing research
  activities (Form 6765)", "Credit for the elderly or disabled (Schedule R)", "District of Columbia homebuyer credit (Form
  8859)", "Empowerment zone employment credit (Form 8844)", "Prior-year minimum tax credit (Form 8801)", "Self-employed health
  insurance and retirement plans", "Small employer health insurance credit (Form 8941)", "Small employer retirement plan credits
  (Form 8881)") the icon is on a line by itself and the text starts under it, flush left, on two lines. Item heights are then
  32 px or 67 px, so the list has no rhythm and the left text edge jumps by 21 px.
- **Why it hurts:** the list of 33 is already hard to scan (code review DE-1); the ragged icons make it harder.
- **Suggested direction:** icon in a fixed column, text wrapping beside it; shorter labels without the form number.
- **How many screens share it:** 12 of 33 items (not counted for the spouse tab).

### VD-28 Required, error and empty states are not visible anywhere in the captures
- **Screen(s):** all 101 metrics files: `requiredControls` 0; no error-styled control; "disabled or read-only" 2 (Home office).
- **Kind:** UI / UX | **Severity:** Medium
- **What the user sees:** no mark tells a needed box from an optional one ("optional" appears in 3 labels on Standard or
  itemized, "(if any)" in 5 elsewhere); a disqualifying answer shows an amber sentence 5.6 px under the radios with no icon and
  no change to the boxes below (Clean vehicle "No credit for a vehicle resold within 30 days ...", Alternative fuel "Property
  used mostly outside the United States gets no credit.", Earned income "Then you can't take the credit." - the rest of the
  screen stays open). Empty lists are a pale sentence in a box (VD-16).
- **Note:** the captures typed nothing and saved nothing, so field-level error styling and the "Saved. Still to answer ..."
  banner were not seen; this finding is about what is absent in the default and gate-expanded states.
- **How many screens share it:** 33.

---

## C. The five screens asked for

**Standard or itemized deductions** (`standard-deductions-taxpayer.default.png` 2,036 px = 2.5 windows; `.expanded.png` 6,675 px
= 8.3 windows, 106 controls, 26 Yes/No, 93 help icons, 13 notes)
- First control is clipped: "Auto - the larger of standard o..." (VD-19). It is a 304 px dropdown for the one decision the
  screen is named after.
- Default state is a column of 8 boxes; 6 of them are the 138 px single-question shape (VD-10). The eighth, Casualty, already
  shows a sub-section "Theft from an investment" with a money box to everyone.
- Only screen with 24 px section gaps and 304 px boxes (VD-8, VD-2); 6 left edges; cards at x 72 hold 293 px boxes.
- 12 pale 2.56:1 notes, including the 3-line reverse-mortgage paragraph (about 150 characters a line) and the two that say
  amounts are "added for you" (VD-4).
- Stair-step rows in Medical, Taxes and Home mortgage (VD-13); at least 10 wrapped labels that drop their box (VD-3).
- Casualty: the first casualty's 12 boxes lie loose in the section, then "Item 2" and "Casualty 2" are cards; "Casualty 2"
  alone is 750 px with 8 Yes/No. Cards here have Remove but no Clear, unlike cards elsewhere.
- "Add a vehicle" is followed 24 px lower by an amber sentence and then a pale one: three note colours in 70 px.

**Clean vehicle credit** (`clean-car-credit-taxpayer.default.png` 856 px; `.expanded.png` 1,578 px, 15 controls)
- The sentence that ends the credit for most buyers is pale 2.56:1 text under the radios (VD-4), while the subtitle above says
  the same thing at 4.76:1 - said twice, neither prominent.
- "Income limit": second box label wraps, box 17 px lower (VD-3); its placeholder "Figured from the return" makes it look filled.
- "Vehicle 1" card: row 1 is dropdown + two ghost boxes (VD-12); the two date fields are out of line (1105 vs 1088); "Model year"
  and VIN are both 288 px.
- Three Yes/No in a row with help icons about 620 px to the right (VD-15); the amber "No credit for a vehicle resold ..." sits
  12 px above the card's bottom border, and the card stays fully open.
- 5 left edges, 3 box widths (288 / 298 / 248) on a 15-control screen.

**Foreign tax credit** (`foreign-tax-credit-taxpayer.default.png` 1,330 px for 4 controls; `.expanded.png` 2,866 px, 43 controls)
- Default: 5 boxes, 48 px apart, one of them a single pale sentence (VD-8, VD-16). 1.6 windows to show 2 radio questions, one
  money box and one 3-option radio.
- Expanded: three nested rounded boxes, 7 left edges, 4 box widths, two Clear / Remove pairs 130 px apart (VD-11).
- Two 1-3 px collisions per country card (VD-14).
- Each country shows the same five labels twice; the only difference is a pale caption ("Foreign tax in U.S. dollars" / "The
  same tax in the foreign currency") (VD-18). 20 of the 43 controls have no help icon.
- "Add a country" and "Add income" are identical buttons 64 px apart, one inside the card and one outside.
- The 3-option radio at the bottom fits on one line at 1440 (876 px); it will wrap at 1366 - not seen.

**Qualified business income deduction** (`qbi-deduction-taxpayer.default.png` 1,045 px; `.expanded.png` 1,233 px, 7 controls)
- Subtitle is 3 lines; then "Already counted", a 166 px box holding two pale paragraphs and a green link, with a help icon where
  Clear sits on the boxes below (VD-16).
- "Losses carried forward from 2025": two Yes/No, each followed by a single 298 px box whose label wraps ("Loss carried forward
  (enter as a positive amount)") - two-thirds of the row empty both times; then a pale closing note.
- "Amounts not on any statement (rare)": the tidiest row in the five screens - three boxes, one-line labels, icons level.
- Whole screen: 3 boxes at 48 px gaps for 7 controls; it would fit one window at 24 px.

**Earned income credit** (`earned-income-credit-taxpayer.default.png` 1,190 px; `.expanded.png` 1,915 px, 15 controls)
- Six pale 2.56:1 notes carry the actual status ("Age test met: ...", "Whether someone can claim you as a dependent isn't
  answered yet ...") with green 2.54:1 links inside them (VD-4, VD-21) - the screen's best idea in its weakest type.
- The per-child verdict "Not counted: no social security number." is 12.8 px slate at the bottom of the card, 12 px above the
  border - easy to miss; it deserves the result style (VD-6).
- "Child 1" card: SSN label is 2 px lower than the two beside it (it shares the line with the eye icon); two 1 px collisions
  (VD-14); five Yes/No in a run (VD-20); First name / Last name / Year of birth have no help icon.
- "Add a child not on Dependents" has a help icon beside the button - the only button in the section with one.
- "Then you can't take the credit." in amber, and everything below stays open (VD-28).

---

## D. Per-screen notes (family-head tab)

Height = expanded page height at 1440 x 900 (window shows 809 px). Seen = expanded PNG opened; Metrics = numbers only.

1. **Additional deductions** (2,535 px) Seen - two note-only boxes open the screen; Tips mixes amber, dark note, bullet list and
   a box in 130 px; vehicle is its own section and "Add a vehicle" floats (VD-25); 6 Yes/No run (VD-20).
2. **Advanced manufacturing** (3,160 px) Seen top half - 34 boxes at 460 px for unit counts; 7 paragraph sub-headings larger than
   the section title (VD-18); "Remove vessel" pill beside radios; minerals row has Remove above the second column's label.
3. **Alternative fuel refueling** (1,518 px) Seen - card pattern, clean; Latitude and Longitude split across two rows (row 1 col 3,
   row 2 col 1); amber no-credit line with card still open.
4. **Business interest limit** (2,412 px) Seen - raw buttons (VD-7), 16 px black notes (VD-6), rows without cards or help icons,
   10 of 22 labels wrap, 12 "Figured if left blank" placeholders (VD-24). Worst-looking screen in the section.
5. **Carbon oxide** (3,049 px) Seen top half - mixes 2-column (460) and 3-column (298) rows in one card; 14 Yes/No; 8 paragraph
   sub-headings.
6. **Clean hydrogen** (1,659 px) Metrics - 2-column, 13 boxes at 460 px, one 16 px black result line.
7. **Clean vehicle** - section C.
8. **Research credit** (2,529 px) Seen - a single column of 460 px boxes, right half blank for 2,000 px (VD-2); title "... (Form
   6765) (E2E)"; section titles "Items A and B".
9. **Tax credit bonds** (1,366 px) Seen - tidy card; note-only box with a help icon in the Clear position; 3 of 12 labels wrap.
10. **Elderly or disabled** (1,231 px) Metrics + default seen - pale age note with a green link is the first line of the box.
11. **Disabled access** (1,219 px) Metrics - 4 boxes at 460 px in 4 sections 48 px apart: 1.5 windows for 5 controls.
12. **District of Columbia credit** (856 px) Seen - one box, wrapped label, pale closing note; fits a window.
13. **Earned income credit** - section C.
14. **Education credits** (4,226 px) Seen top half - 25 boxes with no placeholder and no edge (VD-12); address block of 5
    equal 298 px boxes incl. Postal code; "School 3" Remove on its own line (VD-18); 103 px gap (VD-8).
15. **Electric vehicle** (856 px) Seen - two boxes joined only by the word "Or:" at the start of the second label; both labels wrap.
16. **Empowerment zone** (1,076 px) Seen - 4-line subtitle; raw "Add an employee" button; "Counted: $0" and "Line 1, qualified
    zone wages: $0" in 16 px black, the second bold; a grey "Remove" pill (not red) at bottom right of the row.
17. **Foreign tax credit** - section C.
18. **Fuel tax credit** (1,893 px) Seen - five empty titled boxes (VD-16); 16 px black result line; sub-heading "4a. Nontaxable use
    taxed at $.244 - $.243 a gallon" larger than labels; gate label wraps to 2 lines.
19. **General business credit** (888 px) Seen - raw Remove / Add buttons and native checkboxes (VD-7); rows have no title.
20. **Home energy** (856 px) Seen - one box and a 2-line amber note; fits a window (the capture opens only the 2026 carryover path).
21. **Home office** (3,171 px) Seen - expense table (VD-23); amber and dark notes stacked under the gate; three boxes with no
    placeholder; disabled cell darker than live ones.
22. **Investment interest** (2,145 px) Seen - 16 px black hint wrapped in a 298 px column (VD-6); 3 pale notes; otherwise regular.
23. **Mortgage interest credit** (856 px) Seen (first three questions) - four Yes/No stacked; the capture's all-Yes answers hide
    the rest, so the amounts part was not seen.
24. **Noncash charity** (1,958 px) Seen - a checkbox with a 2-line label sits in a grid cell at box height beside two dropdowns
    that are 36 px (others 39); "Add a gift" floats.
25. **Premium tax credit** (1,615 px) Seen - clipped dropdown (VD-19); native 13 px month boxes (VD-22); the amber "No Form 1095-A"
    note holds a green link; 2-line question whose own text says it no longer matters.
26. **Prior-year minimum tax** (1,886 px) Metrics + default seen - 16 boxes at 298 px, one pale note under the gate.
27. **QBI** - section C.
28. **Retirement savings credit** (1,086 px) Metrics + default seen - 4 pale notes and a bullet list; 5 boxes at 298 px.
29. **Self-employed** (1,879 px) Seen - 36 month checkboxes across the full width (VD-22); "Covered person" row with an inline
    Remove pill; single-box rows (VD-13).
30. **Small employer health** (2,013 px) Seen - title carries "(Form 8941)"; section "Lines A-C"; two Yes/No inside grid cells
    beside a money box; raw "Add an employee"; bold 16 px black summary line.
31. **Small employer plan** (2,687 px) Seen - single column of 460 px boxes; three 16 px black paragraphs (VD-6); card "Employee 1"
    with a Yes/No in the second column.
32. **Standard or itemized** - section C.
33. **Suspended passive losses** (1,996 px) Seen - 4-line subtitle; section inside section (VD-11); 3-of-3 labels wrap in the
    Partnership row; dark notes with green links.

---

## E. The dominant pattern, stated precisely (so it can become the standard)

What 30+ of the 33 screens already share, measured:

- **Frame:** white card, 12 px radius, 32 px padding, soft shadow, 1,057 px wide at 1440. Title `h3` 21.6 px / 700 Sora
  `#0f172a`, "Name (person)". Hairline. Subtitle 14.7 px `#64748b`. Sections stacked. Bottom bar after a hairline: "Reset" left
  (white, 1 px `#d0d5dd`, 42 px high, 8 px radius, 15.2 px / 600), "Save" right (`#eef4ff` fill, `#3538cd` text, same size).
  33 of 33 - keep.
- **Section:** white box, 1 px `#e5e7eb` border, 16 px radius, padding 20 / 24; title `h4` 15.7 px / 700 Sora `#0f172a`;
  "Clear" pill at the top right (22 px high, 12 px / 600 `#475569`, 1 px `#d7dee7`, full radius). 125 section titles, one style.
- **Question:** label above control, 12.8 px / 600 DM Sans `#475569`; 5.6 px to a box, 11.2 px to a radio row; help icon
  15.2 px `#64748b` at the right end of the label's row.
- **Box:** 41 px high, 8 px radius, no border, `#f9fafb` fill, 14.4 px text, 13.6 px left padding; 298 px wide in a 3-column
  grid with 24 px column gaps; 36 px between grid rows.
- **Dropdown:** 39 px high, 6 px radius, 1 px `#cbd5e1`, white, 16 px text.
- **Yes/No:** two 20 px circles in a row, 24 px apart, option text 12.8 px; chosen = green ring.
- **Item card (most common form, 11 screens):** 1 px border, smaller radius, about 15 px padding, 13.6 px title, "Clear" grey and
  "Remove" red pills (22 px) at top right, "Add a ..." button under it (31 px high, white, 1 px `#d7dee7`, 8 px radius,
  13.3 px / 600).
- **Note:** 13.6 px, in one of three colours (VD-5).

To make it a standard, change five numbers and remove the exceptions: section gap 48 -> 24; question gap 15 -> 20; one field
style for box and dropdown with a visible edge; note colour 2.56:1 -> at least 4.5:1; pills 22 -> 32 px. Then delete the
variants in VD-1, VD-2, VD-5, VD-6, VD-7, VD-18.

---

## F. The 10 worst screens (visual)

1. **Business interest limit (Form 8990)** - raw buttons, 16 px black notes, cardless rows, 10 wrapped labels, 12 rule-placeholders.
2. **Standard or itemized deductions** - 8.3 windows, clipped first control, 12 pale notes, stair-step rows, loose first casualty.
3. **Foreign tax credit** - three nested boxes, 7 left edges, 1 px collisions, pale captions as the only grouping, 1.6 windows by default for 4 controls.
4. **Fuel tax credit** - five empty titled boxes with Clear buttons, 16 px black result line.
5. **General business credit** - raw Remove / Add buttons and native checkboxes on a 9-control screen.
6. **Small employer retirement plan credits** - one 460 px column, half the card blank for 2,600 px, three unstyled paragraphs.
7. **Education credits** - 5.2 windows, 25 edgeless empty boxes, 21 Yes/No, 103 px stray gap, odd Remove on "School 3".
8. **Advanced manufacturing / Carbon oxide** (same build) - 460 px boxes for counts, sub-headings larger than section titles, mixed 2 and 3 columns.
9. **Small employer health / Empowerment zone** (same build) - raw Add button, bold black summary, grey Remove, form number in the title.
10. **Premium tax credit** - clipped dropdown, 13 px native month boxes, 16 left edges; its spouse copy has no button bar.

## G. Top 10 issues

1. **VD-4** Explanatory text at 2.56:1 on 18 screens (88 note instances), including the sentences that decide whether to continue.
2. **VD-12** Text and money boxes have no edge (1.05:1 fill); 66 empty boxes are near-invisible; dropdowns look like a different control.
3. **VD-7** Unstyled browser buttons on 4 screens and native checkboxes on 2.
4. **VD-16** Fuel tax shows five empty titled boxes; 7 more boxes hold only a sentence.
5. **VD-8 / VD-9 / VD-10** 48 px between sections, 345-385 px of header, and a titled box around one question on 26 screens - most of the first window is frame.
6. **VD-2** 18 box widths set by the grid, none by content; 8 screens in a 2-column grid that leaves half the card blank.
7. **VD-3 / VD-13 / VD-14** Rows out of line: wrapped labels drop boxes 17 px on 17 screens, stair-step rows on 10, 1 px collisions on 3.
8. **VD-1 / VD-11 / VD-18** Six ways to draw a repeated item, up to three nested boxes, five sub-heading styles.
9. **VD-5 / VD-6 / VD-21** Seven note looks, results in unstyled 16 px black, green links at 2.54:1.
10. **VD-15 / VD-17** Help icons up to 700 px from their question and missing without pattern; destructive pills 22 px high, 8 px apart.

## Missing (noticed in this area)

- A visible **result**: no screen shows "your deduction / credit is $X" in a designed place; where a figure exists it is an
  unstyled line (VD-6).
- A **status on the menu item and on the screen** (not started / does not apply / needs an answer / done).
- **Required / optional marking**, and any **inline error look** in the default and expanded states (VD-28).
- A **collapsed state** for items and for answered sections - every card is always fully open, which is what makes the long
  screens long.
- A **"from your statements" block** with amounts; today it is pale prose.
- **Units** on boxes ($, %, count) and right-aligned amounts.

## What I did not look at

- **Opened at full or near-full size:** the 5 priority screens (all tiles, default and expanded); expanded top tiles of Additional
  deductions, Advanced manufacturing, Alternative fuel, Business interest limit, Bond, Carbon oxide, Education, Empowerment
  zone, Noncash charity, Fuel tax, General business credit (original PNG), Home office, Investment interest, Suspended passive
  losses, Premium tax, Research, Self-employed, Small employer health, Small employer plan; all 33 family-head defaults and all
  32 spouse defaults on contact sheets (top 560 px, 0.72 scale).
- **Not opened, metrics only:** expanded PNGs of Clean hydrogen, Disabled access, Elderly or disabled, Prior-year minimum tax,
  Retirement savings; the lower halves (second tiles) of Advanced manufacturing, Carbon oxide, Education and Home office; the
  dependent's expanded Additional deductions; the lower part of 6 spouse screens taller than one window (Earned income, Foreign
  tax, QBI, Savings, Suspended passive losses) and of the default tiles of Additional deductions, QBI, Savings, Suspended
  passive losses (their expanded state was seen instead).
- **Other widths:** the 1366 and 1920 captures of Standard or itemized were not opened; for 1366 I used `data/overflow_1366.csv`
  only (no sideways scroll, same clipped dropdowns). Wrapping of the 3-option radio rows and of labels at 1366 is not verified.
- **States the capture could not produce:** typed values, saved data, lists with many items, sections opened by a dropdown choice
  (e.g. the commercial path of Clean vehicle, the per-fuel lines of Fuel tax beyond kerosene, Mortgage interest credit after the
  eligibility questions, Home energy cost sections), error and "Saved. Still to answer" banners, hover, focus, help popups.
- **Wrapped-label counts** are by eye on opened screens; the `labelLines` metric reports 1 for every control and was not used.
- **Placeholder colour contrast** is not in the metrics and was not measured. Sub-heading sizes on the facility screens and Fuel
  tax are estimated from the screenshots (they are paragraphs, absent from `headings[]`).
- `data/consistency_outliers.md` was not read; section-wide comparisons here are within Deductions only.
